"""python bio2.py <etiket: eski|yogun> <gövde özniteliği: 0|1>"""
import sys, pickle, time, random
from bio1 import *
import crf_tagger
from crf_tagger import CRFTagger
from run_experiments import subsample
from tr_silver import merge_tags
lab, st = sys.argv[1], sys.argv[2] == "1"; name = f"{lab}_{int(st)}"; t0 = time.time()
silver = load_jsonl(TR / "silver_train.jsonl")
if lab == "yogun":
    g = StemGaz.__new__(StemGaz); g.__dict__.update(pickle.load(open(SCR / "gaz_govde.pkl", "rb"))); g.set_filters(1, 0.05)
    for r in silver: r["tags"] = merge_tags(r["tags"], g.tag(r["tokens"]))
train = subsample(silver)
def feats(toks, g=None):
    F = sent2features(toks, g)
    if st:
        s = [A.stem(t) for t in toks]
        for i, f in enumerate(F):
            f["stem"] = s[i]; f["ek"] = tr_lower(toks[i])[len(s[i]):] if tr_lower(toks[i]).startswith(s[i]) else "~"
            if i: f["-1:stem"] = s[i-1]; f["stem|-1"] = s[i-1] + "|" + s[i]
            if i + 1 < len(toks): f["+1:stem"] = s[i+1]; f["stem|+1"] = s[i] + "|" + s[i+1]
    return F
print(name, len(train), "cümle", sum(t[0] == "B" for r in train for t in r["tags"]), "terim", flush=True)
m = CRFTagger(c1=0.3, c2=0.1, max_iter=100); m.model.fit([feats(r["tokens"]) for r in train], [r["tags"] for r in train])
pickle.dump(m, open(SCR / f"crf_{name}.pkl", "wb")); m.feats = feats
print(f"eğitim {(time.time()-t0)/60:.1f} dk", flush=True)
for b in (1, 0.3, 0.15, 0.08, 0.04, 0.02, 0.01): show(f"{name} O×{b}", Biased(m, b))
