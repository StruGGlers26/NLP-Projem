"""Önerileri YAZILIŞLARINDAN, iki gövde bulucuyla da puanla (ölçüt değişmesi puanı etkilemesin)."""
import sys, pickle, importlib.util
from pathlib import Path
import numpy as np
MAIN = Path(r"C:\Users\ACER-PC\Desktop\NLP Proje"); SCR = Path(__file__).parent
split = sys.argv[1]
sys.path.insert(0, str(MAIN / "src"))
import tr_corpus
def load(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sys.modules[name] = m; sp.loader.exec_module(m); return m
new = load("an_new", MAIN / "src/anahtar.py"); old = load("an_old", MAIN / "yedek_v2_tam_makale/src/anahtar.py")
import anahtar
v = pickle.load(open(MAIN / "yedek_v2_tam_makale/models/anahtar_istatistik.pkl", "rb")).vocab
new.set_vocab(v); old.set_vocab(v)
P = {n: pickle.load(open(SCR / f"oneri_{n}.pkl", "rb"))[split] for n in ("eski", "yeni")}
docs = [d for d in tr_corpus.load_docs(split) if d.id in P["eski"] and d.id in P["yeni"]]
gold = {d.id: old.clean_keywords(d) for d in docs}; docs = [d for d in docs if gold[d.id]]
print(split, len(docs), "makale")
def f1(pred, g, key, k):
    G = {key(x) for x in g} - {()}; p = {key(x) for x in pred[:k]}; tp = len(p & G)
    return 2 * tp / (k + len(G)) if G else 0
rng = np.random.default_rng(0)
for label, m in (("eski ölçüt", old), ("yeni ölçüt", new)):
    for k in (5, 10):
        a = {n: np.array([f1(P[n][d.id], gold[d.id], m.keyword_key, k) for d in docs]) for n in P}
        diff = a["yeni"] - a["eski"]; bs = [diff[rng.integers(0, len(diff), len(diff))].mean() for _ in range(3000)]
        print(f"{label} F1@{k}: eski {a['eski'].mean():.4f}  yeni {a['yeni'].mean():.4f}  fark {diff.mean():+.4f}  %95 [{np.percentile(bs,2.5):+.4f}, {np.percentile(bs,97.5):+.4f}]")
