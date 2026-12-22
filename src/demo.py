"""Eğitilmiş modelle Türkçe bir makale metnindeki terimleri terminalde işaretler.

Kullanım:
    python demo.py "Bu çalışmada yapay sinir ağları ile beton basınç dayanımı tahmini yapılmıştır."
    python demo.py --file ozet.txt --model gazetteer
Model seçenekleri: hybrid (varsayılan), crf, gazetteer.  Önce run_experiments.py çalıştırılmalıdır.
"""
from __future__ import annotations

import argparse
from collections import defaultdict

from bio_alan import load_bio, model_for
from evaluate import TYPES, bio_to_spans
from postprocess import doc_consistency
from tr_corpus import ROOT
from tr_text import normalize, split_sentences, tokenize

COLORS = {"Malzeme": "\033[94m", "Süreç": "\033[92m", "Görev": "\033[93m"}
RESET = "\033[0m"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("text", nargs="?")
    ap.add_argument("--file")
    ap.add_argument("--model", default="hybrid", choices=["hybrid", "crf", "gazetteer"])
    args = ap.parse_args()
    text = open(args.file, encoding="utf-8").read() if args.file else args.text
    if not text:
        ap.error("Metin ya da --file verin.")
    model = model_for(load_bio(ROOT / "models")[args.model], text)

    found = defaultdict(set)
    words = [[t for t, _, _ in tokenize(s)] for _, s in split_sentences(normalize(text))]
    words = [w for w in words if w]
    all_tags = doc_consistency(words, [model.tag(w) for w in words])
    for toks, tags in zip(words, all_tags):
        spans = {b: (e, t) for _, b, e, t in bio_to_spans(tags)}
        out, i = [], 0
        while i < len(toks):
            if i in spans:
                e, t = spans[i]
                term = " ".join(toks[i:e])
                found[t].add(term)
                out.append(f"{COLORS[t]}[{term}]{t[0]}{RESET}")
                i = e
            else:
                out.append(toks[i])
                i += 1
        print(" ".join(out))
    print("\nBulunan terimler (dizin):")
    for t in TYPES:
        print(f"  {COLORS[t]}{t:<8}{RESET}: {', '.join(sorted(found[t])) or '-'}")


if __name__ == "__main__":
    main()
