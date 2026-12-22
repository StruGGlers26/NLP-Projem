"""Altın (elle etiketlenmiş) Türkçe test kümesini BIO biçimine çevirir.

data/tr/altin_etiketler.json: {belge_id: [[terim_yüzeyi, tür], ...]}
Her terimin metindeki tüm geçişleri (token sınırına oturan birebir eşleşmeler) etiketlenir;
uzun terimler önce yerleştirilir, çakışmalar atlanır.
"""
from __future__ import annotations

import json

from tr_corpus import TR, load_docs
from tr_silver import save_jsonl
from tr_text import split_sentences, tokenize

GOLD_ANN = TR / "altin_etiketler.json"


def load_gold_docs() -> tuple[list, dict]:
    ann = {k: v for k, v in json.loads(GOLD_ANN.read_text(encoding="utf-8")).items() if not k.startswith("_")}
    docs = {d.id: d for d in load_docs("test") if d.id in ann}
    missing = set(ann) - set(docs)
    if missing:
        raise SystemExit(f"Test kümesinde bulunamayan belgeler: {missing}")
    return [docs[i] for i in ann], ann


def label_sentence(tokens: list[str], terms: list[tuple[list[str], str]]) -> tuple[list[str], set]:
    tags = ["O"] * len(tokens)
    used = set()
    for k, (ttoks, typ) in enumerate(terms):
        n = len(ttoks)
        for i in range(len(tokens) - n + 1):
            if tokens[i:i + n] == ttoks and all(t == "O" for t in tags[i:i + n]):
                tags[i] = f"B-{typ}"
                tags[i + 1:i + n] = [f"I-{typ}"] * (n - 1)
                used.add(k)
    return tags, used


def build_gold() -> list[dict]:
    docs, ann = load_gold_docs()
    rows, unmatched = [], []
    for d in docs:
        terms = sorted(((([t for t, _, _ in tokenize(s)]), typ) for s, typ in ann[d.id]), key=lambda x: -len(x[0]))
        used_all = set()
        for k, (_, sent) in enumerate(split_sentences(d.text)):
            toks = [t for t, _, _ in tokenize(sent)]
            tags, used = label_sentence(toks, terms)
            used_all |= used
            rows.append({"id": f"{d.id}_{k}", "doc": d.id, "tokens": toks, "tags": tags})
        unmatched += [(d.id, " ".join(terms[k][0])) for k in range(len(terms)) if k not in used_all]
    return rows, unmatched, docs


if __name__ == "__main__":
    from collections import Counter

    rows, unmatched, docs = build_gold()
    # Altın küme ikiye bölünür: her 3 özetten 1'i doğrulama (ayar), kalanı test (yalnızca son ölçüm)
    dev_ids = {d.id for k, d in enumerate(docs) if k % 3 == 0}
    save_jsonl([r for r in rows if r["doc"] in dev_ids], TR / "gold_dev.jsonl")
    save_jsonl([r for r in rows if r["doc"] not in dev_ids], TR / "gold_test.jsonl")
    for name, sel in [("altın dev", lambda r: r["doc"] in dev_ids), ("altın test", lambda r: r["doc"] not in dev_ids)]:
        part = [r for r in rows if sel(r)]
        n = sum(t.startswith("B-") for r in part for t in r["tags"])
        print(f"  {name}: {len({r['doc'] for r in part})} özet, {len(part)} cümle, {n} terim")
    from anahtar import clean_keywords
    (TR / "altin_metinler.json").write_text(json.dumps(
        [{"id": d.id, "areas": d.areas, "title": d.title, "text": d.text, "keywords": clean_keywords(d)} for d in docs],
        ensure_ascii=False, indent=1), encoding="utf-8")

    # Arayüz için örnek makaleler: test dergilerinden 200 makale (başlık, özet, yazar anahtar kelimeleri)
    import random
    pool = [d for d in load_docs("test") if 60 <= len(d.text.split()) <= 250 and clean_keywords(d)]
    random.Random(7).shuffle(pool)
    gold_ids = {d.id for d in docs}
    sample = [d for d in pool if d.id not in gold_ids][:200]
    (TR / "ornek_makaleler.json").write_text(json.dumps(
        [{"id": d.id, "areas": d.areas, "title": d.title, "text": d.text, "keywords": clean_keywords(d)} for d in sample],
        ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"Arayüz örnekleri: {len(sample)} makale → data/tr/ornek_makaleler.json")
    ents = Counter(t[2:] for r in rows for t in r["tags"] if t.startswith("B-"))
    print(f"Altın test: {len(docs)} belge, {len(rows)} cümle, {sum(len(r['tokens']) for r in rows)} token, "
          f"terimler {dict(ents)} (toplam {sum(ents.values())})")
    if unmatched:
        print("Metinde bulunamayan terimler:")
        for doc, t in unmatched:
            print("  ", doc, "|", t)
