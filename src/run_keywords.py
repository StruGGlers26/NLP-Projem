"""Anahtar kelime çıkarma deneyleri.

Ölçüm: yazarların verdiği Türkçe anahtar kelimeler (kök eşleştirmeli), P@5 / R@5 / F1@5 / F1@10.
  * Derlem istatistikleri (IDF, anahtar kelime olma eğilimi): eğitim dergilerindeki 13.574 makale
  * Öğrenen sıralayıcının eğitimi: doğrulama (dev) dergilerindeki makaleler
  * Test: test dergilerinden rastgele 1.000 makale (hiçbir aşamada kullanılmadı)

Karşılaştırılan yöntemler:
  1) TF-IDF                     — sık ama genelde seyrek ifadeler
  2) TextRank                   — kelime birliktelik ağında merkezî ifadeler
  3) YAKE                       — istatistiksel, denetimsiz (konum, sıklık, bağlam dağılımı)
  4) Sözlük eğilimi             — derlemde anahtar kelime seçilme oranı yüksek ifadeler
  5) Anlam benzerliği (KeyBERT) — makale ile anlamca en uyumlu ifadeler (Türkçe bilimsel gömme modeli)
  6) Öğrenen sıralayıcı         — tüm öznitelikler, gradient boosting (+ gömmesiz sürümü)
"""
from __future__ import annotations

import json
import math
import pickle
import random
import time
from collections import Counter, defaultdict

import numpy as np

from anahtar import (FEATURES, AbsentSuggester, CorpusStats, Embedder, clean_keywords, doc_features, extract_candidates,
                     keyword_key, partial_match, phrase_key, prescore, prf_partial_at_k, select_top, stem)
from tr_corpus import ROOT, TR, load_docs
from tr_silver import KeywordTyper, load_seed

RES, MODELS = ROOT / "results", ROOT / "models" / "fen"      # uygulama modelleri: egit_tum_alan.py
POOL = 40          # ön elemeden geçen aday sayısı (anlam benzerliği ve sıralayıcı bu havuzda çalışır)
N_TEST = 1000
EMB_CACHE = TR / "gomme_onbellek.pkl"
DOC_CACHE = TR / "belge_gomme_onbellek.pkl"


def new_hgb():
    from sklearn.ensemble import HistGradientBoostingClassifier
    return HistGradientBoostingClassifier(max_iter=300, learning_rate=0.05, max_leaf_nodes=31,
                                          l2_regularization=1.0, random_state=0)


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


# ----------------------------------------------------------------------------- yöntemler
def textrank(cands, text, title, window=3, iters=30, d=0.85):
    from tr_text import split_sentences, tokenize
    from anahtar import _ok_word
    words = []
    for s in ([title] if title else []) + [s for _, s in split_sentences(text)]:
        words += [stem(w) if _ok_word(w) else None for w, _, _ in tokenize(s)] + [None]
    nbr = defaultdict(set)
    for i, w in enumerate(words):
        if w is None:
            continue
        for j in range(i + 1, min(i + window, len(words))):
            if words[j] is not None and words[j] != w:
                nbr[w].add(words[j])
                nbr[words[j]].add(w)
    score = {w: 1.0 for w in nbr}
    for _ in range(iters):
        score = {w: (1 - d) + d * sum(score[v] / len(nbr[v]) for v in nbr[w]) for w in nbr}
    # ifade puanı = kelime puanlarının ortalaması (toplam, uzun ifadeleri haksız biçimde öne çıkarır)
    return {k: sum(score.get(w, 0) for w in k) / len(k) for k in cands}


def yake_rank(text, title, extractor):
    out = {}
    for rank, (kw, sc) in enumerate(extractor.extract_keywords((title + ". " if title else "") + text)):
        out.setdefault(keyword_key(kw), -rank)
    return out


# ----------------------------------------------------------------------------- ölçüm
def prf_at_k(pred_keys, gold_keys, k):
    p = pred_keys[:k]
    tp = len(set(p) & gold_keys)
    P = tp / k
    R = tp / len(gold_keys) if gold_keys else 0
    F = 2 * P * R / (P + R) if P + R else 0
    return P, R, F


_partial = partial_match   # kısmi eşleşme kuralı anahtar.py'de (arayüz ve PDF değerlendirmesi de aynı kuralı kullanır)


def evaluate_method(ranked: dict[str, list], gold: dict[str, set]) -> dict:
    res = {}
    for k in (5, 10):
        vals = np.array([prf_at_k(ranked[d], gold[d], k) for d in gold])
        res[f"P@{k}"], res[f"R@{k}"], res[f"F1@{k}"] = vals.mean(axis=0).tolist()
        pv = np.array([prf_partial_at_k(ranked[d], gold[d], k) for d in gold])
        res[f"kP@{k}"], res[f"kR@{k}"], res[f"kF1@{k}"] = pv.mean(axis=0).tolist()
    return res


# ----------------------------------------------------------------------------- hazırlık
def prepare(docs, stats, typer, embedder, cache, doc_cache=None):
    """Her belge için adaylar, havuz, gömme benzerlikleri ve öznitelik satırları.
    cache: belge → {aday: benzerlik}; doc_cache: belge → belge gömmesi (ikisi de diske kaydedilir)."""
    if embedder is not None and doc_cache is not None:
        todo = [d for d in docs if d.id not in doc_cache]
        for s in range(0, len(todo), 64):
            part = todo[s:s + 64]
            for d, v in zip(part, embedder.encode_docs([d.title + ". " + d.text for d in part])):
                doc_cache[d.id] = v.astype(np.float16)
        if todo:
            log(f"    {len(todo)} belge gömmesi hesaplandı")
    out = []
    for i, d in enumerate(docs):
        cands = extract_candidates(d.text, d.title)
        if not cands:
            continue
        ps = prescore(cands, stats)
        pool = [k for k, _ in sorted(ps.items(), key=lambda x: -x[1])[:POOL]]
        sims = cache.get(d.id)
        missing = [k for k in pool if sims is None or k not in sims]
        if missing and embedder is not None:
            vec = doc_cache[d.id].astype(np.float32) if doc_cache is not None and d.id in doc_cache else None
            vals = embedder.sims(d.title + ". " + d.text, [cands[k].surface for k in missing], doc_vec=vec)
            sims = {**(sims or {}), **dict(zip(missing, vals))}
            cache[d.id] = sims
        sims = {k: sims[k] for k in pool if sims and k in sims}
        pool_c = {k: cands[k] for k in pool}
        keys, X = doc_features(pool_c, stats, sims, typer)
        out.append({"doc": d, "cands": cands, "prescore": ps, "pool": keys, "X": X, "sims": sims,
                    "gold": {keyword_key(k) for k in clean_keywords(d)} - {()}})
        if (i + 1) % 200 == 0:
            log(f"    {i + 1}/{len(docs)} belge hazırlandı")
    return out


def absent_rows(items, suggester, stats, doc_cache):
    """Metin dışı öneri adayları: her belge için (anahtarlar, satırlar, metin dışı altın anahtarlar)."""
    out = []
    for it in items:
        keys, rows = suggester.candidates(doc_cache[it["doc"].id].astype(np.float32), it["cands"], stats)
        out.append((keys, rows, it["gold"] - set(it["cands"])))
    return out


def main():
    from sklearn.ensemble import HistGradientBoostingClassifier
    import yake

    RES.mkdir(exist_ok=True)
    MODELS.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    typer = KeywordTyper(load_seed())
    stats = CorpusStats().fit(load_docs("train"))
    stats.prune(min_df=2)
    log(f"derlem istatistikleri: {stats.N} makale, {len(stats.df)} aday ifade, {len(stats.kw)} anahtar kelime")

    cache = pickle.load(open(EMB_CACHE, "rb")) if EMB_CACHE.exists() else {}
    doc_cache = pickle.load(open(DOC_CACHE, "rb")) if DOC_CACHE.exists() else {}
    embedder = Embedder()
    dev_docs = load_docs("dev")
    test_docs = load_docs("test")
    random.Random(42).shuffle(test_docs)
    test_docs = test_docs[:N_TEST]
    log(f"sıralayıcı eğitimi: {len(dev_docs)} dev makalesi; test: {len(test_docs)} makale")
    dev = prepare(dev_docs, stats, typer, embedder, cache, doc_cache)
    pickle.dump(cache, open(EMB_CACHE, "wb"))
    pickle.dump(doc_cache, open(DOC_CACHE, "wb"))
    test = prepare(test_docs, stats, typer, embedder, cache, doc_cache)
    pickle.dump(cache, open(EMB_CACHE, "wb"))
    pickle.dump(doc_cache, open(DOC_CACHE, "wb"))
    log("adaylar ve gömmeler hazır")

    # ------------------------------------------------------------------ sıralayıcı eğitimi
    def xy(items, feats):
        idx = [FEATURES.index(f) for f in feats]
        X = np.array([[row[i] for i in idx] for it in items for row in it["X"]], dtype=float)
        y = np.array([int(k in it["gold"]) for it in items for k in it["pool"]])
        return X, y

    rankers = {}
    for name, feats in [("full", FEATURES), ("no_emb", [f for f in FEATURES if not f.startswith("emb")])]:
        X, y = xy(dev, feats)
        clf = new_hgb().fit(X, y)
        rankers[name] = (clf, feats)
        log(f"  sıralayıcı ({name}) eğitildi: {len(y)} aday, {y.sum()} pozitif")

    gold = {it["doc"].id: it["gold"] for it in test if it["gold"]}
    items = [it for it in test if it["gold"]]

    def rank_with(clf, feats, it):
        idx = [FEATURES.index(f) for f in feats]
        p = clf.predict_proba(np.array([[r[i] for i in idx] for r in it["X"]], dtype=float))[:, 1]
        return select_top(zip(it["pool"], p), 10)

    # ------------------------------------------------------------------ veri miktarı analizi (öğrenme eğrisi)
    curve = {}
    for n in sorted({min(n, len(dev)) for n in (150, 300, 600, len(dev))}):
        X, y = xy(dev[:n], FEATURES)
        clf = new_hgb().fit(X, y)
        r = evaluate_method({it["doc"].id: rank_with(clf, FEATURES, it) for it in items}, gold)
        curve[n] = {k: r[k] for k in ("F1@5", "F1@10", "kF1@5")}
        log(f"  öğrenme eğrisi: {n} makale → F1@5={r['F1@5']:.3f}")

    # ------------------------------------------------------------------ metinde geçmeyen anahtar kelimeler
    suggester = AbsentSuggester(stats, min_count=2, top_m=100).fit_vectors(embedder)
    log(f"metin dışı sözlük: {len(suggester.keys)} ifade gömüldü")
    dev_abs = absent_rows(dev, suggester, stats, doc_cache)
    Xa = np.array([r for keys, rows, _ in dev_abs for r in rows], dtype=float)
    ya = np.array([int(k in g) for keys, _, g in dev_abs for k in keys])
    suggester.ranker = new_hgb().fit(Xa, ya)
    log(f"  metin dışı sıralayıcı eğitildi: {len(ya)} aday, {ya.sum()} pozitif")
    test_abs = absent_rows(items, suggester, stats, doc_cache)
    absent_top = {}
    abs_res = {"Anlam benzerliği": [], "Öğrenen sıralayıcı": []}
    for it, (keys, rows, g_abs) in zip(items, test_abs):
        if not keys:
            absent_top[it["doc"].id] = []
            continue
        p = suggester.ranker.predict_proba(np.array(rows, dtype=float))[:, 1]
        top = select_top(zip(keys, p), 5)
        absent_top[it["doc"].id] = top
        if g_abs:
            for name, lst in [("Anlam benzerliği", select_top(zip(keys, (r[0] for r in rows)), 5)),
                              ("Öğrenen sıralayıcı", top)]:
                abs_res[name].append(prf_at_k(lst, g_abs, 5))
    abs_res = {n: dict(zip(("P@5", "R@5", "F1@5"), np.mean(v, axis=0).tolist())) for n, v in abs_res.items()}
    n_abs_docs = sum(1 for _, _, g in test_abs if g)
    reach = np.mean([len(g & set(keys)) / len(g) for keys, _, g in test_abs if g])
    for n, r in abs_res.items():
        log(f"TEST metin dışı ({n}): P@5={r['P@5']:.3f} R@5={r['R@5']:.3f}")
    # birleşik liste: metinden (k - a) + metin dışı a öneri
    combo = {}
    for k_total in (5, 10):
        for a in (0, 1, 2, 3):
            ranked_c = {}
            for it in items:
                pres = rank_with(*rankers["full"], it)[: k_total - a]
                extra = [x for x in absent_top[it["doc"].id] if x not in pres][:a]
                ranked_c[it["doc"].id] = (pres + extra + [()] * k_total)[:k_total]
            r = evaluate_method(ranked_c, gold)
            combo[f"{k_total - a}+{a}"] = {m: r[f"{m}@{k_total}"] for m in ("P", "R", "F1", "kF1")}
    for name, r in combo.items():
        log(f"  birleşik {name}: F1={r['F1']:.3f} R={r['R']:.3f}")

    # ------------------------------------------------------------------ test
    yk = yake.KeywordExtractor(lan="tr", n=3, top=20, dedupLim=0.8)
    ranked = defaultdict(dict)
    for it in items:
        d, c = it["doc"], it["cands"]
        did = d.id
        tfidf = {k: v.tf * stats.idf(k) for k, v in c.items()}
        ranked["1. TF-IDF"][did] = select_top(tfidf.items(), 10)
        ranked["2. TextRank"][did] = select_top(textrank(c, d.text, d.title).items(), 10)
        ranked["3. YAKE"][did] = select_top(yake_rank(d.text, d.title, yk).items(), 10)
        kp = {k: stats.keyphraseness(k) * math.log1p(v.tf) for k, v in c.items()}
        ranked["4. Sözlük eğilimi"][did] = select_top(kp.items(), 10)
        ranked["5. Anlam benzerliği (KeyBERT tarzı)"][did] = select_top(it["sims"].items(), 10)
        for name, label in [("no_emb", "6a. Öğrenen sıralayıcı (gömmesiz)"), ("full", "6b. Öğrenen sıralayıcı (tüm öznitelikler)")]:
            clf, feats = rankers[name]
            idx = [FEATURES.index(f) for f in feats]
            p = clf.predict_proba(np.array([[r[i] for i in idx] for r in it["X"]], dtype=float))[:, 1]
            ranked[label][did] = select_top(zip(it["pool"], p), 10)

    results = {name: evaluate_method(r, gold) for name, r in ranked.items()}
    # üst sınırlar
    present = np.mean([len(g & set(it["cands"])) / len(g) for it, g in ((it, it["gold"]) for it in items)])
    in_pool = np.mean([len(g & set(it["pool"])) / len(g) for it, g in ((it, it["gold"]) for it in items)])
    n_kw = np.mean([len(g) for g in gold.values()])
    minutes = (time.time() - t0) / 60

    for name, r in results.items():
        log(f"TEST {name}: F1@5={r['F1@5']:.3f}  F1@10={r['F1@10']:.3f}  P@5={r['P@5']:.3f}  R@10={r['R@10']:.3f}")

    # ------------------------------------------------------------------ kaydet
    with open(MODELS / "anahtar_siralayici.pkl", "wb") as f:
        pickle.dump({"ranker": rankers["full"], "ranker_no_emb": rankers["no_emb"], "pool": POOL}, f)
    with open(MODELS / "anahtar_istatistik.pkl", "wb") as f:
        pickle.dump(stats, f)
    suggester.vecs = suggester.vecs.astype(np.float16)  # dosya boyutunu yarıya indir
    with open(MODELS / "anahtar_metin_disi.pkl", "wb") as f:
        pickle.dump(suggester, f)
    imp = {}
    try:
        from sklearn.inspection import permutation_importance
        X, y = xy(dev, FEATURES)
        pi = permutation_importance(rankers["full"][0], X[:20000], y[:20000], n_repeats=3, random_state=0, scoring="average_precision")
        imp = dict(sorted(zip(FEATURES, pi.importances_mean.tolist()), key=lambda x: -x[1]))
    except Exception as e:  # önem analizi isteğe bağlı
        log(f"öznitelik önemi hesaplanamadı: {e}")

    tab = ["| Yöntem | P@5 | R@5 | **F1@5** | P@10 | R@10 | **F1@10** | Kısmi F1@5 | Kısmi F1@10 |",
           "|---|---|---|---|---|---|---|---|---|"]
    for name, r in results.items():
        tab.append(f"| {name} | {r['P@5']:.3f} | {r['R@5']:.3f} | **{r['F1@5']:.3f}** | {r['P@10']:.3f} | {r['R@10']:.3f} "
                   f"| **{r['F1@10']:.3f}** | {r['kF1@5']:.3f} | {r['kF1@10']:.3f} |")
    md = ["# Anahtar kelime çıkarma sonuçları", "",
          f"Test: test dergilerinden {len(items)} makale (başlık + özet), makale başına ortalama {n_kw:.1f} yazar anahtar kelimesi.",
          "Eşleşme: Türkçe ekler atılarak (kök eşleştirme). Sıralayıcı dev dergilerinde eğitildi; derlem istatistikleri eğitim dergilerinden.",
          "Kısmi eşleşme: öneri ile yazar kelimesinden biri diğerinin içinde geçiyorsa doğru sayılır "
          "(\"kaynakta ikili\" ↔ \"kaynakta ikili ayırma\") ve kısa olan uzun olanın en az yarısını kapsıyorsa.",
          "", *tab, "",
          "## Ulaşılabilir üst sınır", "",
          f"* Yazar anahtar kelimelerinin metinde (aday olarak) geçme oranı: **{present:.1%}** — metinden seçen hiçbir yöntem bunu aşamaz.",
          f"* Ön eleme havuzunda (ilk {POOL} aday) bulunma oranı: **{in_pool:.1%}** "
          "(havuzu 60/80'e çıkarmak üst sınırı ~2 puan artırıyor ama F1'i artırmıyor — ön deney)",
          "", "## Metinde geçmeyen anahtar kelimeler", "",
          f"Sözlük: eğitim makalelerinde en az 2 kez yazar anahtar kelimesi olmuş {len(suggester.keys)} ifade. "
          f"Metin dışı yazar kelimesi olan {n_abs_docs} test makalesinde, metin dışı yazar kelimelerine göre:", "",
          "| Yöntem | P@5 | R@5 |", "|---|---|---|",
          *[f"| {n} | {r['P@5']:.3f} | {r['R@5']:.3f} |" for n, r in abs_res.items()], "",
          f"Üst sınır: metin dışı yazar kelimelerinin {reach:.1%}'i ilk 100 benzer sözlük ifadesi arasında.", "",
          "Birleşik liste (metinden seçilen + metin dışı öneri), tüm yazar kelimelerine göre:", "",
          "| Liste | P | R | F1 | Kısmi F1 |", "|---|---|---|---|---|",
          *[f"| {n} | {r['P']:.3f} | {r['R']:.3f} | {r['F1']:.3f} | {r['kF1']:.3f} |" for n, r in combo.items()], "",
          "## Veri miktarı analizi (öğrenme eğrisi)", "",
          "| Eğitim makalesi | F1@5 | F1@10 | Kısmi F1@5 |", "|---|---|---|---|",
          *[f"| {n} | {r['F1@5']:.3f} | {r['F1@10']:.3f} | {r['kF1@5']:.3f} |" for n, r in curve.items()], "",
          "## Öğrenen sıralayıcıda en etkili öznitelikler", "",
          *[f"* `{k}`: {v:.4f}" for k, v in list(imp.items())[:10]],
          "", f"Toplam süre: {minutes:.1f} dk."]
    (RES / "anahtar_kelime_sonuclari.md").write_text("\n".join(md), encoding="utf-8")
    (RES / "anahtar_kelime_sonuclari.json").write_text(json.dumps(
        {"results": results, "present_upper_bound": present, "pool_upper_bound": in_pool,
         "absent": {"results": abs_res, "n_docs": n_abs_docs, "reach_top100": reach, "vocab": len(suggester.keys)},
         "combined": combo, "learning_curve": curve,
         "n_test": len(items), "feature_importance": imp, "minutes": round(minutes, 1)},
        indent=2, ensure_ascii=False, default=float), encoding="utf-8")
    log(f"Bitti ({minutes:.1f} dk): results/anahtar_kelime_sonuclari.md")


if __name__ == "__main__":
    main()
