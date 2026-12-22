"""Belge içi tutarlılık (son işlem) — tüm yöntemlere aynı şekilde uygulanır.

1) Kısaltma yayma: "araç rotalama problemi (ÇPARP)" kalıbında terim işaretlenmişse, parantez içindeki
   kısaltma aynı türü alır ve belgede geçtiği her yerde işaretlenir.
2) Terim yayma: bir ifade belgede bir yerde terim olarak işaretlendiyse, aynı ifadenin (küçük harfe
   duyarsız) diğer geçişleri de aynı türle işaretlenir.
Yalnızca etiketsiz (O) bölgelere yazılır; var olan etiketler değiştirilmez.
"""
from __future__ import annotations

import re
from collections import Counter, defaultdict

from evaluate import bio_to_spans
from tr_text import tr_lower

ABBR_RE = re.compile(r"^[A-ZÇĞİÖŞÜ][A-ZÇĞİÖŞÜa-zçğıöşü0-9]{1,9}$")


def _is_abbr(tok: str) -> bool:
    return bool(ABBR_RE.match(tok)) and sum(c.isupper() for c in tok) >= 2


def doc_consistency(token_lists: list[list[str]], tag_lists: list[list[str]], inflected: bool = True) -> list[list[str]]:
    """inflected: terimin çekimli geçişleri de (grafen → grafenin) gövde eşleştirmesiyle işaretlenir."""
    tags = [list(t) for t in tag_lists]
    surface_types: dict[tuple, Counter] = defaultdict(Counter)
    abbr_types: dict[str, Counter] = defaultdict(Counter)

    for toks, tg in zip(token_lists, tags):
        for _, b, e, typ in bio_to_spans(tg):
            surface_types[tuple(tr_lower(t) for t in toks[b:e])][typ] += 1
            # "<terim> ( KISALTMA )"
            if e + 2 < len(toks) and toks[e] == "(" and toks[e + 2] == ")" and _is_abbr(toks[e + 1]):
                abbr_types[toks[e + 1]][typ] += 1

    patterns = [(list(k), c.most_common(1)[0][0], False) for k, c in surface_types.items()]
    patterns += [([a], c.most_common(1)[0][0], True) for a, c in abbr_types.items()]
    patterns.sort(key=lambda x: -len(x[0]))

    norm = tr_lower
    if inflected:
        from govde import root
        norm = root
        roots: dict[tuple, Counter] = defaultdict(Counter)
        for k, c in surface_types.items():
            roots[tuple(root(t) for t in k)].update(c)
        patterns = [(list(k), c.most_common(1)[0][0], False) for k, c in roots.items()] + [x for x in patterns if x[2]]
        patterns.sort(key=lambda x: -len(x[0]))

    for toks, tg in zip(token_lists, tags):
        low = [norm(t) for t in toks]
        for pat, typ, exact_case in patterns:
            n = len(pat)
            for i in range(len(toks) - n + 1):
                seg = toks[i:i + n] if exact_case else low[i:i + n]
                if seg == pat and all(t == "O" for t in tg[i:i + n]):
                    # yarım kelime eşleşmesini önle: sonraki token aynı terimin devamı olmamalı
                    tg[i] = f"B-{typ}"
                    for j in range(i + 1, i + n):
                        tg[j] = f"I-{typ}"
    return tags


def predict_docs(model, rows: list[dict], post: bool = True) -> list[list[str]]:
    """rows: {'doc','tokens',...} cümleleri; belge bazında tahmin + (isteğe bağlı) son işlem."""
    pred = [model.tag(r["tokens"]) for r in rows]
    if not post:
        return pred
    by_doc: dict[str, list[int]] = defaultdict(list)
    for i, r in enumerate(rows):
        by_doc[r["doc"]].append(i)
    out = list(pred)
    for idx in by_doc.values():
        fixed = doc_consistency([rows[i]["tokens"] for i in idx], [pred[i] for i in idx])
        for i, t in zip(idx, fixed):
            out[i] = t
    return out
