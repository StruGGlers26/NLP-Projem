"""Aynı eğitim düzeni, iki kaynak klasörü: python dene_kok.py eski|yeni
Çıktı: belge → ilk 10 önerinin YAZILIŞI (dev: 5 katlı çapraz doğrulama, test: tüm dev ile eğitim)."""
import sys, pickle, random, time
from pathlib import Path
import numpy as np
which = sys.argv[1]
MAIN = Path(r"C:\Users\ACER-PC\Desktop\NLP Proje")
BACK = MAIN / "yedek_v2_tam_makale"
SCR = Path(__file__).parent
sys.path.insert(0, str((BACK if which == "eski" else MAIN) / "src"))
import tr_corpus
tr_corpus.RAW = MAIN / "data/tr/raw"
import anahtar as A, run_keywords as R
from tr_silver import KeywordTyper, load_seed
assert str(BACK if which == "eski" else MAIN / "src") in A.__file__
t0 = time.time(); log = lambda m: print(f"{time.time()-t0:5.0f}s", m, flush=True)
typer = KeywordTyper(load_seed())
stats = A.CorpusStats().fit(tr_corpus.load_docs("train")); stats.prune(2); log("istatistik")
dev = tr_corpus.load_docs("dev"); test = tr_corpus.load_docs("test")
random.Random(42).shuffle(test); test = test[:R.N_TEST]
doc_cache = pickle.load(open(BACK / "data/tr/belge_gomme_onbellek.pkl", "rb"))
old_cache = pickle.load(open(BACK / "data/tr/gomme_onbellek.pkl", "rb")) if which == "eski" else None
SURF = SCR / "yuzey_onbellek.pkl"
surf = pickle.load(open(SURF, "rb")) if SURF.exists() else {}
prep = {}
def build(docs):
    out, need = [], []
    for d in docs:
        c = A.extract_candidates(d.text, d.title)
        if not c: continue
        ps = A.prescore(c, stats)
        pool = [k for k, _ in sorted(ps.items(), key=lambda x: -x[1])[:R.POOL]]
        s = surf.setdefault(d.id, {})
        if which == "eski":
            for k, v in old_cache.get(d.id, {}).items():
                if k in c: s[c[k].surface] = v
        need += [(d.id, c[k].surface) for k in pool if c[k].surface not in s]
        out.append((d, c, pool))
    log(f"{len(out)} belge, eksik gömme {len(need)}")
    if need:
        emb = A.Embedder(); u = sorted({p for _, p in need}); V = {}
        for i in range(0, len(u), 2048):
            V.update(zip(u[i:i+2048], emb.encode_phrases(u[i:i+2048]))); log(f"  {min(i+2048,len(u))}/{len(u)}")
        for did, p in need: surf[did][p] = float(V[p] @ doc_cache[did].astype(np.float32))
        pickle.dump(surf, open(SURF, "wb"))
    res = []
    for d, c, pool in out:
        keys, X = A.doc_features({k: c[k] for k in pool}, stats, {k: surf[d.id][c[k].surface] for k in pool}, typer)
        g = {A.keyword_key(k) for k in A.clean_keywords(d)} - {()}
        res.append((d, c, keys, np.array(X, float), np.array([int(k in g) for k in keys])))
    return res
D, T = build(dev), build(test)
pickle.dump(surf, open(SURF, "wb"))
def top(clf, it):
    d, c, keys, X, _ = it
    return [c[k].surface for k in A.select_top(zip(keys, clf.predict_proba(X)[:, 1]), 10)]
fit = lambda items: R.new_hgb().fit(np.vstack([i[3] for i in items]), np.concatenate([i[4] for i in items]))
order = list(range(len(D))); random.Random(0).shuffle(order); dev_top = {}
for f in range(5):
    tr = [D[i] for j, i in enumerate(order) if j % 5 != f]; clf = fit(tr)
    for j, i in enumerate(order):
        if j % 5 == f: dev_top[D[i][0].id] = top(clf, D[i])
clf = fit(D); test_top = {it[0].id: top(clf, it) for it in T}
pickle.dump({"dev": dev_top, "test": test_top}, open(SCR / f"oneri_{which}.pkl", "wb")); log("bitti")
