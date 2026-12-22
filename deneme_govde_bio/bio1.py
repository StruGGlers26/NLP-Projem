"""1. aşama (eğitimsiz): mevcut modeller, O-eğilimi ve gövde eşleştirmeli sözlük; yalnız ayar özetleri."""
import sys, pickle, time
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np
MAIN = Path(r"C:\Users\ACER-PC\Desktop\NLP Proje"); SCR = Path(__file__).parent
sys.path.insert(0, str(MAIN / "src"))
import anahtar as A
from gazetteer import Gazetteer, STOP
from evaluate import evaluate
from postprocess import predict_docs
from crf_tagger import sent2features
from tr_corpus import TR, load_docs, norm_kw
from tr_silver import load_jsonl, KeywordTyper, load_seed
from tr_text import tokenize, tr_lower
pickle.load(open(MAIN / "models/anahtar_istatistik.pkl", "rb"))
dev = load_jsonl(TR / "gold_dev.jsonl"); ek = load_jsonl(TR / "ek_ayar.jsonl"); ALL = dev + ek

class StemGaz(Gazetteer):
    """Bütün kelimeler gövdesiyle eşleşir ("kan" artık "kanal"ı, "lif" "lifting"i yakalamaz)."""
    def fit(self, kl, typer, texts=None):
        f = defaultdict(Counter); self.counts = Counter()
        for kws in kl:
            seen = set()
            for x in kws:
                k = norm_kw(x); key = tuple(A.stem(t) for t, _, _ in tokenize(k))
                if key: f[key][k] += 1; seen.add(key)
            self.counts.update(seen)
        self.types = {}
        for key, c in f.items():
            v = Counter()
            for k, n in c.most_common(3): v[typer.type_of(k)[0]] += n
            self.types[key] = v.most_common(1)[0][0]
        df = Counter()
        for t in texts or []: df.update({A.stem(w) for w, _, _ in tokenize(t)})
        self.ratio = {k: self.counts[k] / max(df[k[0]], self.counts[k]) for k in self.counts if len(k) == 1}
        self._build(); return self
    def _build(self):
        self._index = {k: self.types[k] for k, c in self.counts.items()
            if c >= self.min_count and self.types[k] != "Diğer" and sum(map(len, k)) >= self.min_chars
            and not (len(k) == 1 and self.ratio[k] < self.min_ratio) and not all(t in STOP or not t.isalnum() for t in k)}
        self._max = max((len(k) for k in self._index), default=1)
    def __len__(self): return len(self._index)
    def tag(self, toks):
        st = [A.stem(t) for t in toks]; tags = ["O"] * len(toks); i = 0
        while i < len(toks):
            for n in range(min(self._max, len(toks) - i), 0, -1):
                typ = self._index.get(tuple(st[i:i + n]))
                if typ:
                    tags[i] = "B-" + typ; tags[i + 1:i + n] = ["I-" + typ] * (n - 1); i += n; break
            else: i += 1
        return tags

class Biased:
    """CRF olasılıkları üzerinde BIO kurallı Viterbi; 'O' olasılığı beta ile çarpılır (beta<1: daha çok terim)."""
    def __init__(self, crf, beta): self.crf, self.beta = crf, beta
    def tag(self, toks):
        g = self.crf.gazetteer.tag(toks) if self.crf.gazetteer is not None else None
        feats = getattr(self.crf, "feats", sent2features)(toks, g)
        m = self.crf.model.predict_marginals_single(feats); L = self.crf.model.classes_
        P = np.log(np.array([[x[l] * (self.beta if l == "O" else 1) for l in L] for x in m]) + 1e-12)
        ok = np.array([[0 if b[0] != "I" or a[1:] == b[1:] and a != "O" else -1e9 for b in L] for a in L])
        s = P[0] + np.array([-1e9 if l[0] == "I" else 0 for l in L]); bp = []
        for t in range(1, len(P)):
            q = s[:, None] + ok; bp.append(q.argmax(0)); s = q.max(0) + P[t]
        y = [int(s.argmax())]
        for b in reversed(bp): y.append(int(b[y[-1]]))
        return [L[i] for i in reversed(y)]

def show(name, m):
    r = {n: evaluate([x["tags"] for x in rows], predict_docs(m, rows)) for n, rows in (("eski10", dev), ("ek18", ek), ("28", ALL))}
    a = r["28"]
    print(f"{name:42s} tür F1 28={a['strict']['F1']:.3f} (10={r['eski10']['strict']['F1']:.3f} 18={r['ek18']['strict']['F1']:.3f}) P={a['strict']['P']:.3f} R={a['strict']['R']:.3f} sınır={a['boundary']['F1']:.3f} kısmi={a['overlap']['F1']:.3f}", flush=True)
    return a["strict"]["F1"]

if __name__ == "__main__":
    M = {n: pickle.load(open(MAIN / f"yedek_v2_tam_makale/models/{n}.pkl", "rb")) for n in ("gazetteer", "crf", "hybrid")}
    for n, m in M.items(): show("mevcut " + n, m)
    for n in ("crf", "hybrid"):
        for b in (0.7, 0.5, 0.35, 0.25, 0.15, 0.08): show(f"{n} O×{b}", Biased(M[n], b))
    d = load_docs("train"); typer = KeywordTyper(load_seed())
    g = StemGaz().fit([x.keywords for x in d], typer, [x.text for x in d])
    pickle.dump(dict(g.__dict__), open(SCR / "gaz_govde.pkl", "wb"))
    for mc in (1, 2, 3):
        for mr in (0.02, 0.05, 0.1, 0.2): show(f"gövde sözlük mc={mc} mr={mr} ({len(g.set_filters(mc, mr))})", g)
