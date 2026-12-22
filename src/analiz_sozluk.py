"""Analiz: sözlük filtrelerinin (min_count, tek kelime oran filtresi) altın kümelerdeki etkisi.

Model seçimi altın DOĞRULAMA kümesinde yapılır; test sütunu yalnızca rapordaki tartışma içindir.
"""
from evaluate import evaluate
from gazetteer import Gazetteer
from postprocess import predict_docs
from tr_corpus import ROOT, TR, load_docs
from tr_silver import KeywordTyper, load_jsonl, load_seed

typer = KeywordTyper(load_seed())
dev = load_jsonl(TR / "gold_dev.jsonl")
test = load_jsonl(TR / "gold_test.jsonl")
docs = load_docs("train")
gaz = Gazetteer().fit([d.keywords for d in docs], typer, [d.text for d in docs])
lines = ["| min_count | min_ratio (tek kelime) | Sözlük boyutu | Altın dev tür F1 | Altın test sınır F1 | Altın test tür F1 |",
         "|---|---|---|---|---|---|"]
for mc in [1, 2, 3, 5, 10]:
    for mr in [0.0, 0.1]:
        gaz.set_filters(mc, mr)
        d = evaluate([r["tags"] for r in dev], predict_docs(gaz, dev))
        t = evaluate([r["tags"] for r in test], predict_docs(gaz, test))
        lines.append(f"| {mc} | {mr} | {len(gaz)} | {d['strict']['F1']:.3f} | {t['boundary']['F1']:.3f} | {t['strict']['F1']:.3f} |")
out = "\n".join(lines)
(ROOT / "results" / "sozluk_boyutu_analizi.md").write_text("# Sözlük filtresi analizi\n\n" + out + "\n", encoding="utf-8")
print(out)
