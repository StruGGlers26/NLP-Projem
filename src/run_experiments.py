"""Türkçe deneyler:
  1) Terim sözlüğü (yazar anahtar kelimelerinden, türlü)
  2) CRF dizi etiketleyici (yoğun gümüş veriyle eğitilmiş)
  3) Hibrit: CRF + sözlük öznitelikleri
Tüm yöntemlere aynı belge içi tutarlılık son işlemi uygulanır (postprocess.py); etkisi ayrıca raporlanır.
Ayarlar elle etiketli ALTIN DOĞRULAMA kümesinde (10 özet) seçilir; son ölçüm ALTIN TEST kümesindedir (20 özet).
Önce:  python tr_silver.py   ve   python tr_gold.py
"""
from __future__ import annotations

import json
import pickle
import random
import time
from collections import Counter

from crf_tagger import CRFTagger, jackknife_gazetteer_tags
from evaluate import all_spans, evaluate, format_report
from gazetteer import Gazetteer
from postprocess import predict_docs
from tr_corpus import ROOT, TR, load_docs
from tr_silver import KeywordTyper, load_jsonl, load_seed

RES = ROOT / "results"
MODELS = ROOT / "models"


def log(msg: str) -> None:
    print(time.strftime("%H:%M:%S"), msg, flush=True)


def gold(rows):
    return [r["tags"] for r in rows]


def subsample(rows, ratio_empty=0.3, seed=7):
    """Terimli cümlelerin hepsi + terimli cümle sayısının %30'u kadar terimsiz cümle."""
    pos = [r for r in rows if any(t != "O" for t in r["tags"])]
    neg = [r for r in rows if all(t == "O" for t in r["tags"])]
    random.Random(seed).shuffle(neg)
    out = pos + neg[: int(len(pos) * ratio_empty)]
    random.Random(seed).shuffle(out)
    return out


def error_analysis(rows, pred, top=15) -> str:
    g, p = set(all_spans(gold(rows))), set(all_spans(pred))
    text = lambda sp: " ".join(rows[sp[0]]["tokens"][sp[1]:sp[2]])
    fp = Counter(f"{text(s)} [{s[3]}]" for s in p - g)
    fn = Counter(f"{text(s)} [{s[3]}]" for s in g - p)
    gb = {s[:3]: s[3] for s in g}
    conf = Counter(f"{gb[s[:3]]} → {s[3]}" for s in p if s[:3] in gb and gb[s[:3]] != s[3])
    return "\n".join([
        "**Yanlış pozitif örnekleri:** " + ", ".join(f"`{k}`" for k, _ in fp.most_common(top)),
        "", "**Kaçırılan örnekleri:** " + ", ".join(f"`{k}`" for k, _ in fn.most_common(top)),
        "", "**Tür karışıklıkları (sınır doğru, tür yanlış):** " + (", ".join(f"{k}: {v}" for k, v in conf.most_common()) or "yok"),
    ])


def main() -> None:
    RES.mkdir(exist_ok=True)
    MODELS.mkdir(exist_ok=True)
    t0 = time.time()
    typer = KeywordTyper(load_seed())
    tdocs = load_docs("train")
    doc_kws = {d.id: d.keywords for d in tdocs}
    doc_txt = {d.id: d.text for d in tdocs}
    silver = load_jsonl(TR / "silver_train.jsonl")
    dev = load_jsonl(TR / "gold_dev.jsonl")
    test = load_jsonl(TR / "gold_test.jsonl")
    train = subsample(silver)
    log(f"gümüş eğitim {len(train)} cümle (tümü {len(silver)}), altın dev {len(dev)} cümle, altın test {len(test)} cümle")
    dev_f1 = lambda m: evaluate(gold(dev), predict_docs(m, dev))["strict"]["F1"]
    tuning = {}

    # ---------------------------------------------------------------- 1) Sözlük
    gaz = Gazetteer().fit(doc_kws.values(), typer, doc_txt.values())
    rows, best_mc = [], None
    for mc in [1, 2, 3, 5]:
        for mr in [0.0, 0.05, 0.1, 0.2]:
            gaz.set_filters(mc, mr)
            f = dev_f1(gaz)
            rows.append({"min_count": mc, "min_ratio": mr, "size": len(gaz), "dev_strict_F1": f})
            log(f"  sözlük min_count={mc} min_ratio={mr} boyut={len(gaz)} dev tür F1={f:.3f}")
            if best_mc is None or f > best_mc[2]:
                best_mc = (mc, mr, f)
    gaz.set_filters(best_mc[0], best_mc[1])
    tuning["gazetteer"] = rows

    # ---------------------------------------------------------------- 2) CRF
    rows, best = [], None
    for c1, c2 in [(0.1, 0.05), (0.3, 0.1)]:
        m = CRFTagger(c1=c1, c2=c2).fit(train)
        f = dev_f1(m)
        rows.append({"c1": c1, "c2": c2, "dev_strict_F1": f})
        log(f"  CRF c1={c1} c2={c2} dev tür F1={f:.3f}")
        if best is None or f > best[1]:
            best = ((c1, c2), f, m)
    tuning["crf"] = rows
    (c1, c2), _, crf = best

    # ---------------------------------------------------------------- 3) Hibrit
    gtags = jackknife_gazetteer_tags(train, doc_kws, typer, best_mc[0], min_ratio=best_mc[1], doc_texts=doc_txt)
    hyb = CRFTagger(c1=c1, c2=c2, gazetteer=gaz).fit(train, gtags)
    log(f"  Hibrit dev tür F1={dev_f1(hyb):.3f}")
    train_minutes = (time.time() - t0) / 60

    # ---------------------------------------------------------------- Altın test
    systems = {"1. Terim sözlüğü": gaz, "2. CRF dizi etiketleyici": crf, "3. Hibrit (CRF + sözlük)": hyb}
    results, report, ablation = {}, [], {}
    for name, model in systems.items():
        raw = evaluate(gold(test), predict_docs(model, test, post=False))
        pred = predict_docs(model, test)
        r = evaluate(gold(test), pred)
        results[name] = r
        ablation[name] = {"son_islem_yok": raw, "son_islem": r}
        report.append(format_report(name, r) + "\n\n" + error_analysis(test, pred))
        with open(RES / f"test_tahmin_{name.split('.')[0]}.tsv", "w", encoding="utf-8") as f:
            for row, p in zip(test, pred):
                f.write(f"# {row['id']}\n" + "".join(f"{t}\t{g}\t{q}\n" for t, g, q in zip(row["tokens"], row["tags"], p)) + "\n")
        log(f"ALTIN TEST {name}: sınır F1={r['boundary']['F1']:.3f}  tür F1={r['strict']['F1']:.3f}  "
            f"(son işlemsiz tür F1={raw['strict']['F1']:.3f})")

    for key, model in [("gazetteer", gaz), ("crf", crf), ("hybrid", hyb)]:
        with open(MODELS / f"{key}.pkl", "wb") as f:
            pickle.dump(model, f)

    n_gold = len(all_spans(gold(test)))
    summary = ["| Yöntem | Sınır P | Sınır R | **Sınır F1** | Tür P | Tür R | **Tür F1** | Kısmi örtüşme F1 |",
               "|---|---|---|---|---|---|---|---|"]
    for name, r in results.items():
        b, s = r["boundary"], r["strict"]
        summary.append(f"| {name} | {b['P']:.3f} | {b['R']:.3f} | **{b['F1']:.3f}** | {s['P']:.3f} | {s['R']:.3f} | "
                       f"**{s['F1']:.3f}** | {r['overlap']['F1']:.3f} |")
    abl = ["| Yöntem | Son işlemsiz tür F1 | Son işlemli tür F1 |", "|---|---|---|"]
    for name, a in ablation.items():
        abl.append(f"| {name} | {a['son_islem_yok']['strict']['F1']:.3f} | {a['son_islem']['strict']['F1']:.3f} |")
    md = ["# Türkçe altın test sonuçları", "",
          f"Altın test: {len({r['doc'] for r in test})} özet, {len(test)} cümle, {n_gold} terim "
          "(elle etiketli, eğitimde görülmemiş dergiler; ayarlarda kullanılmadı).",
          f"Eğitim: {len(train)} yoğun gümüş etiketli cümle. Sözlük: {len(gaz)} terim "
          f"(min_count={best_mc[0]}, tek kelimede min_ratio={best_mc[1]}). "
          f"CRF: c1={c1}, c2={c2}. Ayar + eğitim süresi: {train_minutes:.1f} dk.",
          "", "## Özet", "", *summary, "", "## Belge içi tutarlılık son işleminin etkisi", "", *abl,
          "", "## Ayrıntılar", "", "\n\n".join(report)]
    (RES / "results.md").write_text("\n".join(md), encoding="utf-8")
    (RES / "results.json").write_text(json.dumps({
        "test": results, "ablation": ablation, "tuning": tuning,
        "settings": {"min_count": best_mc[0], "min_ratio": best_mc[1], "c1": c1, "c2": c2, "train_sentences": len(train),
                     "lexicon_size": len(gaz), "test_docs": len({r['doc'] for r in test}),
                     "train_minutes": round(train_minutes, 1)}},
        indent=2, ensure_ascii=False), encoding="utf-8")
    log(f"Sonuçlar: results/results.md (toplam {train_minutes:.1f} dk)")


if __name__ == "__main__":
    main()
