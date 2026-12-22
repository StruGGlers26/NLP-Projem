"""Türkçe deneyler:
  1) Terim sözlüğü (yazar anahtar kelimelerinden, türlü)
  2) CRF dizi etiketleyici (yoğun gümüş veriyle eğitilmiş)
  3) Hibrit: CRF + sözlük öznitelikleri
Tüm yöntemlere aynı belge içi tutarlılık son işlemi uygulanır (postprocess.py); etkisi ayrıca raporlanır.
Sözlük/CRF ayarları ALTIN DOĞRULAMA kümesinde (10 özet) seçilir; CRF'nin "terim değil" eğilimi (o_bias) buna 18 ek
özet eklenerek (28 özet) ayarlanır. Son ölçüm ALTIN TEST kümesindedir (20 özet).
Önce:  python tr_silver.py, python tr_gold.py, python ek_etiketler.py
Yalnızca o_bias ayarı ve test (eğitmeden, ~1 dk):  python run_experiments.py --egitme
"""
from __future__ import annotations

import json
import pickle
import random
import sys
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


O_BIASES = [1.0, 0.5, 0.3, 0.15, 0.08, 0.04, 0.02, 0.01, 0.005]


def tune_o_bias(model, dev_all) -> list[dict]:
    """CRF'nin O eğilimini ayar özetlerinde seçer ve modele yazar (yeniden eğitim gerekmez)."""
    rows = []
    for b in O_BIASES:
        model.o_bias = b
        e = evaluate(gold(dev_all), predict_docs(model, dev_all))
        rows.append({"o_bias": b, "P": e["strict"]["P"], "R": e["strict"]["R"], "dev_strict_F1": e["strict"]["F1"]})
    model.o_bias = max(rows, key=lambda x: x["dev_strict_F1"])["o_bias"]
    return rows


def train_models(tune_dev, silver):
    RES.mkdir(exist_ok=True)
    MODELS.mkdir(exist_ok=True)
    t0 = time.time()
    typer = KeywordTyper(load_seed())
    tdocs = load_docs("train")
    doc_kws = {d.id: d.keywords for d in tdocs}
    doc_txt = {d.id: d.text for d in tdocs}
    dev = tune_dev
    train = subsample(silver)
    log(f"gümüş eğitim {len(train)} cümle (tümü {len(silver)}), altın dev {len(dev)} cümle")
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
    settings = {"min_count": best_mc[0], "min_ratio": best_mc[1], "c1": c1, "c2": c2, "train_sentences": len(train),
                "lexicon_size": len(gaz), "train_minutes": round((time.time() - t0) / 60, 1)}
    return gaz, crf, hyb, tuning, settings


def main() -> None:
    dev = load_jsonl(TR / "gold_dev.jsonl")
    dev_all = dev + load_jsonl(TR / "ek_ayar.jsonl")
    test = load_jsonl(TR / "gold_test.jsonl")
    if "--egitme" in sys.argv:
        gaz, crf, hyb = (pickle.load(open(MODELS / f"{k}.pkl", "rb")) for k in ("gazetteer", "crf", "hybrid"))
        old = json.loads((RES / "results.json").read_text(encoding="utf-8"))
        tuning, settings = old["tuning"], old["settings"]
    else:
        gaz, crf, hyb, tuning, settings = train_models(dev, load_jsonl(TR / "silver_train.jsonl"))
    n_dev_docs = len({r["doc"] for r in dev_all})
    for key, m in [("crf_o_bias", crf), ("hybrid_o_bias", hyb)]:
        tuning[key] = tune_o_bias(m, dev_all)
        log(f"  {key}: " + "  ".join(f"{x['o_bias']}→{x['dev_strict_F1']:.3f}" for x in tuning[key]) + f"  seçilen {m.o_bias}")

    # ---------------------------------------------------------------- Altın test
    systems = {"1. Terim sözlüğü": gaz, "2. CRF dizi etiketleyici": crf, "3. Hibrit (CRF + sözlük)": hyb}
    results, report, ablation = {}, [], {}
    for name, model in systems.items():
        raw = evaluate(gold(test), predict_docs(model, test, post=False))
        pred = predict_docs(model, test)
        r = evaluate(gold(test), pred)
        results[name] = r
        ablation[name] = {"son_islem_yok": raw, "son_islem": r}
        if hasattr(model, "o_bias"):
            chosen, model.o_bias = model.o_bias, 1.0
            ablation[name]["o_bias_yok"] = evaluate(gold(test), predict_docs(model, test))
            model.o_bias = chosen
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
    bias = ["| Yöntem | o_bias | Dengelemesiz P / R / tür F1 | Dengelemeli P / R / tür F1 |", "|---|---|---|---|"]
    for name, a in ablation.items():
        if "o_bias_yok" in a:
            x, y = a["o_bias_yok"]["strict"], a["son_islem"]["strict"]
            bias.append(f"| {name} | {systems[name].o_bias} | {x['P']:.3f} / {x['R']:.3f} / {x['F1']:.3f} | "
                        f"{y['P']:.3f} / {y['R']:.3f} / **{y['F1']:.3f}** |")
    md = ["# Türkçe altın test sonuçları", "",
          f"Altın test: {len({r['doc'] for r in test})} özet, {len(test)} cümle, {n_gold} terim "
          "(eğitimde görülmemiş dergiler; ayarlarda kullanılmadı).",
          f"Eğitim: {settings['train_sentences']} yoğun gümüş etiketli cümle. Sözlük: {len(gaz)} terim "
          f"(min_count={settings['min_count']}, tek kelimede min_ratio={settings['min_ratio']}). "
          f"CRF: c1={settings['c1']}, c2={settings['c2']}. Ayar + eğitim süresi: {settings['train_minutes']} dk.",
          "", "## Özet", "", *summary, "", "## \"Terim değil\" eğiliminin dengelenmesi (o_bias)", "",
          f"Eğitim etiketleri eksik olduğundan CRF az terim işaretler. O olasılığı o_bias ile çarpılır; değer {n_dev_docs} ayar "
          "özetinde seçildi, yeniden eğitim gerekmez.", "", *bias, "",
          "## Belge içi tutarlılık son işleminin etkisi", "", *abl,
          "", "## Ayrıntılar", "", "\n\n".join(report)]
    (RES / "results.md").write_text("\n".join(md), encoding="utf-8")
    (RES / "results.json").write_text(json.dumps({
        "test": results, "ablation": ablation, "tuning": tuning,
        "settings": {**settings, "test_docs": len({r['doc'] for r in test}), "o_bias_dev_docs": n_dev_docs,
                     "o_bias": {"crf": crf.o_bias, "hybrid": hyb.o_bias}}},
        indent=2, ensure_ascii=False), encoding="utf-8")
    log(f"Sonuçlar: results/results.md ")


if __name__ == "__main__":
    main()
