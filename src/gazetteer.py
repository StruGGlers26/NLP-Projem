"""Yöntem 1 — Türkçe terim sözlüğü (gazetteer) ile işaretleme.

Sözlük, eğitim dergilerindeki makalelerin YAZAR ANAHTAR KELİMELERİNDEN kurulur ve her terime tür atanır
(tohum sözlük + baş-sözcük kuralları + sınıflandırıcı; bkz. tr_silver.KeywordTyper).
Metinde soldan sağa en uzun eşleşme aranır. Türkçe çekim ekleri için son sözcük ekli biçimiyle de eşleşir:
"yapay sinir ağları" sözlükte ise "yapay sinir ağlarının" da bulunur.

Filtreler:
  * min_count — bir terimin sözlüğe girmesi için kaç farklı makalede anahtar kelime olması gerektiği.
  * min_ratio — TEK KELİMELİK terimler için "etiketlenme oranı": kelimenin anahtar kelime olarak verildiği
    makale sayısı / kelimenin özetlerde geçtiği makale sayısı. "grafen" (17/30) tutulur, "tespit" (8/5000) elenir.
"""
from __future__ import annotations

from collections import Counter, defaultdict

from tr_corpus import norm_kw
from tr_text import stem_match, tokenize, tr_lower

STOP = {"ve", "ile", "bir", "bu", "da", "de", "için", "olarak", "veya", "gibi", "en", "çok", "daha"}


def single_word_doc_freq(words: set[str], texts) -> Counter:
    """Her tek kelime için, (ekli biçimleri dahil) geçtiği özet sayısı."""
    type_df: Counter = Counter()
    for t in texts:
        type_df.update({tr_lower(w) for w, _, _ in tokenize(t)})
    by_pre = defaultdict(list)
    for ty, c in type_df.items():
        by_pre[ty[:3]].append((ty, c))
    out = Counter()
    for w in words:
        # her özette en fazla bir kez sayılması için, eşleşen biçimlerden en sık olanı alt sınır olarak kullanılır
        out[w] = max((c for ty, c in by_pre.get(w[:3], []) if stem_match(w, ty)), default=0)
    return out


class Gazetteer:
    def __init__(self, min_count: int = 1, min_ratio: float = 0.0, min_chars: int = 3):
        self.min_count = min_count
        self.min_ratio = min_ratio
        self.min_chars = min_chars
        self.counts: Counter = Counter()
        self.types: dict[str, str] = {}
        self.ratio: dict[str, float] = {}
        self._index: dict[str, list[tuple[list[str], str]]] = {}

    def fit(self, keyword_lists, typer, texts=None) -> "Gazetteer":
        """keyword_lists: her makale için yazar anahtar kelimeleri; texts: (isteğe bağlı) özetler — oran filtresi için."""
        self.counts = Counter(k for kws in keyword_lists for k in {norm_kw(x) for x in kws})
        self.types = {k: typer.type_of(k)[0] for k in self.counts}
        self.ratio = {}
        if texts is not None:
            singles = {k for k in self.counts if " " not in k and self.types[k] != "Diğer"}
            df = single_word_doc_freq(singles, texts)
            self.ratio = {k: self.counts[k] / max(df[k], self.counts[k]) for k in singles}
        self._build()
        return self

    def set_filters(self, min_count: int, min_ratio: float | None = None) -> "Gazetteer":
        self.min_count = min_count
        if min_ratio is not None:
            self.min_ratio = min_ratio
        self._build()
        return self

    def _build(self) -> None:
        idx = defaultdict(list)
        for k, c in self.counts.items():
            typ = self.types.get(k, "Diğer")
            if c < self.min_count or typ == "Diğer" or len(k) < self.min_chars:
                continue
            if self.min_ratio and self.ratio.get(k, 1.0) < self.min_ratio:
                continue
            toks = [tr_lower(t) for t, _, _ in tokenize(k)]
            if not toks or all(t in STOP or not t.isalnum() for t in toks):
                continue
            idx[toks[0] if len(toks) > 1 else toks[0][:3]].append((toks, typ))
        for v in idx.values():
            v.sort(key=lambda x: -len(x[0]))
        self._index = dict(idx)

    def __len__(self) -> int:
        return sum(len(v) for v in self._index.values())

    def _candidates(self, low_tok: str):
        out = list(self._index.get(low_tok, []))
        out += [c for c in self._index.get(low_tok[:3], []) if len(c[0]) == 1]
        return sorted(out, key=lambda x: -len(x[0]))

    def tag(self, tokens: list[str]) -> list[str]:
        low = [tr_lower(t) for t in tokens]
        tags = ["O"] * len(tokens)
        i = 0
        while i < len(tokens):
            for kw, typ in self._candidates(low[i]):
                n = len(kw)
                if i + n > len(tokens):
                    continue
                if all(low[i + j] == kw[j] for j in range(n - 1)) and stem_match(kw[-1], tokens[i + n - 1]):
                    tags[i] = f"B-{typ}"
                    for j in range(i + 1, i + n):
                        tags[j] = f"I-{typ}"
                    i += n
                    break
            else:
                i += 1
        return tags

    def predict(self, sentences: list[dict]) -> list[list[str]]:
        return [self.tag(s["tokens"]) for s in sentences]
