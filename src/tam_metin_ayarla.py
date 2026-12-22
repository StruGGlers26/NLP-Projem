"""Tam makale puanlama ağırlıklarını ayarla (bir PDF kümesinde) ve başka bir kümede test et.

    cd src
    python tam_metin_ayarla.py --ayar ..\\data\\pdf_test2 --test ..\\data\\pdf_test

Ayar kümesinde F1@5'i en yüksek yapan ağırlıklar seçilir; test kümesi seçimde hiç kullanılmaz.
Her makale için sıralayıcı puanları bir kez hesaplanır, ağırlıklar yalnızca yeniden birleştirilir.
Çıktı: results/tam_metin_ayar.md
"""
from __future__ import annotations

import argparse
import itertools
import math
from pathlib import Path

import numpy as np

import tam_metin
from anahtar import KeywordExtractor, extract_candidates, keyword_key, select_top, tokenize
from tr_corpus import ROOT
from tr_silver import KeywordTyper, load_seed

GRID = {"tf": [0, 0.15, 0.3, 0.5], "sec": [0, 0.1, 0.2, 0.3], "only": [0, 0.5]}
DEFAULT = (0.15, 0.10, 0.5)


def prepare(ex: KeywordExtractor, folder: str) -> list[dict]:
    docs = []
    for f in sorted(Path(folder).glob("*.pdf")):
        art = tam_metin.from_pdf(f.read_bytes())
        gold = {keyword_key(k) for k in art.author_keywords} - {()}
        abs_text = art.abstract()
        if not gold or not abs_text or len(tokenize(abs_text)) < 40:
            print(f"  atlandı: {f.name} (yazar kelimesi ya da özet yok)")
            continue
        ranges = ex._article_ranges(art)
        cands = extract_candidates(art.body, art.title)
        info = ex._article_info(art, cands, ranges)
        a_score, _, _ = ex._rank(extract_candidates(abs_text, art.title), abs_text, art.title)
        full = ex._article_scaled(art, ex.FULL_POOL, 0, raw=True, cands=cands, info=info)
        docs.append({"name": f.name, "gold": gold, "a": {k: v for k, v in a_score.items() if k in cands},
                     "full": full, "info": info})
    return docs


def combine(d, tw, sw, only, mt=4, ms=3):
    score = {}
    for key, p in d["a"].items():
        _, _, btf, nsec = d["info"][key]
        score[key] = p * (1 + tw * math.log1p(btf)) * (1 + sw * min(nsec, 4))
    if only > 0:
        for key, v in d["full"].items():
            _, _, btf, nsec = d["info"][key]
            if key not in score and btf >= mt and nsec >= ms:
                score[key] = v * only * (1 + tw * math.log1p(btf)) * (1 + sw * min(nsec, 4))
    return select_top(score.items(), 10)


def f1(pred, gold, k):
    tp = len(set(pred[:k]) & gold)
    P, R = tp / k, tp / len(gold)
    return 2 * P * R / (P + R) if tp else 0.0


def evaluate(docs, params):
    r5, r10 = [], []
    for d in docs:
        pred = combine(d, *params)
        r5.append(f1(pred, d["gold"], 5)); r10.append(f1(pred, d["gold"], 10))
    return float(np.mean(r5)), float(np.mean(r10))


def abstract_only(docs):
    return evaluate(docs, (0, 0, 0))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ayar", required=True)
    ap.add_argument("--test", required=True)
    args = ap.parse_args()
    ex = KeywordExtractor(ROOT / "models", typer=KeywordTyper(load_seed()), use_embeddings=True)
    print("Ayar kümesi hazırlanıyor…", flush=True)
    tune = prepare(ex, args.ayar)
    print("Test kümesi hazırlanıyor…", flush=True)
    test = prepare(ex, args.test)
    grid = list(itertools.product(GRID["tf"], GRID["sec"], GRID["only"]))
    res = sorted(((evaluate(tune, g), g) for g in grid), key=lambda x: (-x[0][0], -x[0][1]))
    best = res[0][1]
    rows = [("Yalnız başlık + özet", (0, 0, 0)), ("Önceden seçilen ağırlıklar", DEFAULT),
            (f"Ayar kümesinde seçilen (tf {best[0]}, bölüm {best[1]}, yalnız-gövde {best[2]})", best)]
    md = ["# Tam makale ağırlık ayarı", "",
          f"Ayar kümesi: {args.ayar} ({len(tune)} makale) · Test kümesi: {args.test} ({len(test)} makale). "
          "Ağırlıklar yalnızca ayar kümesinde seçildi; test kümesi seçimde kullanılmadı.", "",
          "| Puanlama | Ayar F1@5 | Ayar F1@10 | **Test F1@5** | **Test F1@10** |", "|---|---|---|---|---|"]
    for name, g in rows:
        a5, a10 = evaluate(tune, g)
        t5, t10 = evaluate(test, g)
        md.append(f"| {name} | {a5:.3f} | {a10:.3f} | **{t5:.3f}** | **{t10:.3f}** |")
    md += ["", "Ayar kümesindeki en iyi 5 ağırlık:", "", "| tf | bölüm | yalnız-gövde | F1@5 | F1@10 |", "|---|---|---|---|---|"]
    md += [f"| {g[0]} | {g[1]} | {g[2]} | {s[0]:.3f} | {s[1]:.3f} |" for s, g in res[:5]]
    out = ROOT / "results" / "tam_metin_ayar.md"
    out.write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
