"""Tam makale değerlendirmesi: bir klasördeki PDF'lerde "başlık + özet" ile "tam makale" modlarını karşılaştırır.

Doğru cevap her PDF'in kendi "Anahtar Kelimeler" satırıdır (analizden önce metinden çıkarılır).
Ayrıca her PDF'i bir de "yapıştırılmış metin" olarak işler ve iki yolun aynı sonucu verip vermediğini (tutarlılık) ölçer.

    cd src
    python pdf_degerlendir.py ..\\data\\pdf_test          # klasördeki tüm *.pdf
    python pdf_degerlendir.py ..\\data\\pdf_test --no-embeddings

Çıktı: results/tam_metin_sonuclari.md (data/pdf_test için; başka klasörler tam_metin_sonuclari_<klasör>.md)
"""
from __future__ import annotations

import argparse
import io
import sys
from pathlib import Path

import numpy as np

import tam_metin
from anahtar import KeywordExtractor, extract_candidates, keyword_key, prf_partial_at_k
from tr_corpus import ROOT
from tr_silver import KeywordTyper, load_seed


def prf(pred: list[tuple], gold: set, k: int):
    p = pred[:k]
    tp = len(set(p) & gold)
    P, R = tp / k, (tp / len(gold) if gold else 0)
    return P, R, (2 * P * R / (P + R) if P + R else 0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--no-embeddings", action="store_true")
    args = ap.parse_args()
    pdfs = sorted(Path(args.folder).glob("*.pdf"))
    if not pdfs:
        sys.exit(f"{args.folder} içinde PDF yok.")
    from pypdf import PdfReader
    ex = KeywordExtractor(ROOT / "models", typer=KeywordTyper(load_seed()), use_embeddings=not args.no_embeddings)
    rows, agg = [], {"abs": [], "full": []}
    cov = {"abs": [], "full": []}
    same = []
    for f in pdfs:
        data = f.read_bytes()
        art = tam_metin.from_pdf(data)
        gold = {keyword_key(k) for k in art.author_keywords} - {()}
        if not gold:
            rows.append(f"| {f.name} | — | yazar anahtar kelimesi bulunamadı | | | |")
            continue
        # 1) yalnızca başlık + özet
        abs_text = art.abstract()
        r_abs = ex.extract(abs_text, art.title, k=10, k_absent=0)["present"] if abs_text else []
        # 2) tam makale
        r_full = ex.extract_article(art, k=10, k_absent=0)["present"]
        p_abs = [tuple(x["key"]) for x in r_abs]
        p_full = [tuple(x["key"]) for x in r_full]
        for name, pred in (("abs", p_abs), ("full", p_full)):
            agg[name].append(prf(pred, gold, 5) + prf(pred, gold, 10)
                             + prf_partial_at_k(pred, gold, 5) + prf_partial_at_k(pred, gold, 10))
        cov["abs"].append(len(gold & set(extract_candidates(abs_text, art.title))) / len(gold) if abs_text else 0)
        cov["full"].append(len(gold & set(extract_candidates(art.body, art.title))) / len(gold))
        # 3) tutarlılık: aynı PDF'in ham metni yapıştırılmış gibi
        raw = "\n".join((p.extract_text() or "") for p in PdfReader(io.BytesIO(data)).pages)
        p_txt = [tuple(x["key"]) for x in ex.extract_article(tam_metin.from_text(raw), k=10, k_absent=0)["present"]]
        same.append(len(set(p_txt) & set(p_full)) / max(1, len(p_full)))
        hit = lambda pred: sum(1 for g in gold if g in pred[:10])
        rows.append(f"| {f.name[:40]} | {len(gold)} | {hit(p_abs)} | {hit(p_full)} | {same[-1]:.0%} | "
                    f"{', '.join(s.name for s in art.sections)} |")
        print(f"{f.name}: yazar {len(gold)}, özet {hit(p_abs)}, tam {hit(p_full)}, tutarlılık {same[-1]:.0%}", flush=True)

    def mean(v, i):
        return float(np.mean([x[i] for x in v])) if v else 0.0
    n = len(agg["full"])
    md = ["# Tam makale değerlendirmesi", "",
          f"{n} PDF (yazar anahtar kelimesi okunabilenler). Doğru cevap: PDF'teki “Anahtar Kelimeler” satırı "
          "(analizden önce metinden çıkarıldı). Tam eşleşme, Türkçe ekler atılarak.", "",
          "| Mod | P@5 | R@5 | F1@5 | P@10 | R@10 | F1@10 | Yazar kelimelerinin metinde geçme oranı |",
          "|---|---|---|---|---|---|---|---|"]
    for name, label in (("abs", "Başlık + özet"), ("full", "Tam makale")):
        md.append(f"| {label} | " + " | ".join(f"{mean(agg[name], i):.3f}" for i in range(6))
                  + f" | {float(np.mean(cov[name])) if cov[name] else 0:.1%} |")
    md += ["", "**Kısmi eşleşme** (ek bilgi; ana ölçü yukarıdaki tam eşleşme): biri diğerinin içinde ardışık geçiyor ve "
           "kısa olan uzun olanın en az yarısını kapsıyor (“Tarım Sektörü” ↔ “tarım sektörü”, “Popüler Kültür” ↔ "
           "“popüler kültür ürünleri” sayılır; 4 kelimelik öneri ⊃ 1 kelime sayılmaz). 922 makalelik testteki "
           "kısmi sütunlarla aynı kural.", "",
           "| Mod | kP@5 | kR@5 | kF1@5 | kP@10 | kR@10 | kF1@10 |", "|---|---|---|---|---|---|---|"]
    for name, label in (("abs", "Başlık + özet"), ("full", "Tam makale")):
        md.append(f"| {label} | " + " | ".join(f"{mean(agg[name], i):.3f}" for i in range(6, 12)) + " |")
    md += ["", f"PDF ↔ yapıştırılmış metin tutarlılığı (ilk 10 önerinin ortak oranı): **{float(np.mean(same)) if same else 0:.0%}**",
           "", "| PDF | Yazar kelimesi | İlk 10'da (özet) | İlk 10'da (tam makale) | Tutarlılık | Bulunan bölümler |",
           "|---|---|---|---|---|---|", *rows]
    name = Path(args.folder).resolve().name
    out = ROOT / "results" / ("tam_metin_sonuclari.md" if name == "pdf_test" else f"tam_metin_sonuclari_{name}.md")
    out.write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md[:16]))
    print(f"\nKaydedildi: {out}")


if __name__ == "__main__":
    main()
