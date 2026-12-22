"""Uygulamanın kullandığı modelleri TÜM alanlardaki makalelerle eğitir (fen + sosyal + sağlık …).

    cd src
    python egit_tum_alan.py                    # bütün adımlar
    python egit_tum_alan.py istatistik ranker  # yalnız seçilen adımlar (sıra: istatistik, ranker, onerici, bio)
    python egit_tum_alan.py --deneme           # küçük örnekle hızlı deneme; models/deneme klasörüne yazar

Önce run_experiments.py (fen BIO modelleri) ve run_keywords.py (models/fen) çalışmış olmalı.

  istatistik  138 bin eğitim makalesinden kelime/ifade sayımları          → models/anahtar_istatistik.pkl
  ranker      ~10 bin dev makalesiyle sıralayıcı (gömmesiz)               → models/anahtar_siralayici.pkl
  onerici     metinde geçmeyen öneriler (gömme modeli gerekir)            → models/anahtar_metin_disi.pkl
  bio         fen dışı metinler için terim sözlüğü + CRF + alan seçici    → models/bio_diger.pkl
"""
from __future__ import annotations

import argparse
import gc
import multiprocessing as mp
import pickle
import random
import re
import time
from collections import Counter
from pathlib import Path

import numpy as np

import anahtar as A
from run_keywords import new_hgb
from tr_corpus import ROOT, TR, in_domain, load_docs
from tr_silver import EN_HINT, HEAD_RULES, KeywordTyper, doc_to_sentences, load_jsonl, load_seed
from tr_text import tr_lower

FEN = ROOT / "models" / "fen"
COUNT_SCALE = 0.2        # eşikler 13,5 bin makaleye göre ayarlı; 138 bin makalenin kelime sayımları buna indirgenir
NO_EMB = [i for i, f in enumerate(A.FEATURES) if not f.startswith("emb")]
JOBS = 4
_G: dict = {}


def log(*x):
    print(time.strftime("%H:%M:%S"), *x, flush=True)


def save(obj, path: Path):
    with open(path, "wb") as f:
        pickle.dump(obj, f, protocol=5)
    log("kaydedildi:", path.name, f"{path.stat().st_size / 2 ** 20:.1f} MB")


def load(path: Path):
    with open(path, "rb") as f:
        return pickle.load(f)


# ------------------------------------------------------------------ 1) derlem istatistikleri
def _df_init(vocab, known):
    A.set_vocab(vocab)
    A.KNOWN.clear()
    A.KNOWN.update(known)


def _df_part(pairs):
    c = Counter()
    for text, title in pairs:
        c.update(A.extract_candidates(text, title).keys())
    return {k: v for k, v in c.items() if v > 1 or len(k) <= 2}     # parçada tek geçen uzun ifadeler atılır (bellek)


def statistics(out: Path, n: int | None):
    docs = load_docs("train", domain_only=False)
    if n:
        docs = random.Random(0).sample(docs, n)
    old = load(FEN / "anahtar_istatistik.pkl")
    full = A.build_vocab(d.title + " " + d.text for d in docs)
    vocab = {w: max(int(c * COUNT_SCALE), old.vocab.get(w, 0)) for w, c in full.items()}
    vocab = Counter({w: c for w, c in vocab.items() if c >= 3})
    A.set_vocab(vocab)
    st = A.CorpusStats()
    st.vocab, st.N, st.en_words = vocab, len(docs), old.en_words
    for d in docs:
        st.kw.update({A.keyword_key(k) for k in d.keywords})
    st.kw.pop((), None)
    st.fit_surfaces(docs)
    st.known = st.known_phrases()
    log(len(docs), "makale,", len(st.kw), "ayrı anahtar kelime,", len(st.known), "uzun / 've'li ifade")
    pairs, parts, df = [(d.text, d.title) for d in docs], 24, Counter()
    del docs, full
    gc.collect()
    with mp.Pool(JOBS, _df_init, (vocab, st.known)) as pool:
        for i, c in enumerate(pool.imap(_df_part, [pairs[i::parts] for i in range(parts)])):
            df.update(c)
            if i % 6 == 5:
                df = Counter({k: v for k, v in df.items() if v > 1 + i // 12 or k in st.kw})
    st.df = Counter({k: v for k, v in df.items() if v >= 5 or k in st.kw})
    st.kw = Counter({k: v for k, v in st.kw.items() if v >= 2 or len(k) <= 3})
    st.kw_surface = {k: s.strip(" .;,:") for k, s in st.kw_surface.items() if st.kw.get(k, 0) >= 2}
    save(st, out / "anahtar_istatistik.pkl")


# ------------------------------------------------------------------ 2) sıralayıcı
def _feat_init(path):
    _G.update(st=load(path), ty=KeywordTyper(load_seed()))


def _features(d):
    c = A.extract_candidates(d.text, d.title)
    gold = {A.keyword_key(k) for k in A.clean_keywords(d)} - {()}
    if not c or not gold:
        return None
    ps = A.prescore(c, _G["st"])
    pool = sorted(ps, key=lambda k: -ps[k])[:40]
    keys, X = A.doc_features({k: c[k] for k in pool}, _G["st"], None, _G["ty"])
    return [[r[i] for i in NO_EMB] for r in X], [k in gold for k in keys]


def ranker(out: Path, n: int | None):
    docs = load_docs("dev", domain_only=False)
    if n:
        docs = random.Random(0).sample(docs, n)
    with mp.Pool(JOBS, _feat_init, (out / "anahtar_istatistik.pkl",)) as pool:
        rows = [r for r in pool.imap(_features, docs, chunksize=40) if r]
    X = np.array([x for r in rows for x in r[0]], float)
    y = np.array([t for r in rows for t in r[1]], int)
    m = (new_hgb().fit(X, y), [A.FEATURES[i] for i in NO_EMB])
    log("sıralayıcı:", len(rows), "makale,", len(y), "aday")
    save({"ranker": m, "ranker_no_emb": m, "pool": 40}, out / "anahtar_siralayici.pkl")


# ------------------------------------------------------------------ 3) metinde geçmeyen öneriler
def suggester(out: Path, n: int | None):
    st, old = load(out / "anahtar_istatistik.pkl"), load(FEN / "anahtar_metin_disi.pkl")
    ex = A.KeywordExtractor(out, typer=KeywordTyper(load_seed()), use_embeddings=False)      # yalnız is_english için
    ab, em = A.AbsentSuggester(st, min_count=12), A.Embedder()
    items = list(zip(ab.keys, ab.surfaces))[:n and 4 * n]
    log(len(items), "sözlük ifadesi gömülüyor")
    vocab = {k: (s, v) for (k, s), v in zip(items, em.encode_phrases([s for _, s in items]))}
    for s, v in list(zip(old.surfaces, old.vecs))[:n and 4 * n]:        # fen sözlüğü korunur
        k = A.keyword_key(s)
        if k and k not in vocab:
            vocab[k] = (s, v)
            st.kw[k] = max(st.kw.get(k, 0), 2)
            st.kw_surface.setdefault(k, s)
    vocab = {k: x for k, x in vocab.items()
             if not re.search(r"[()]|^yönetim ve |ontolojiler", x[0]) and not ex.is_english(x[0])}
    ab.keys, ab.surfaces = list(vocab), [s for s, _ in vocab.values()]
    ab.vecs = np.array([v for _, v in vocab.values()], np.float32)
    docs = load_docs("dev", domain_only=False)
    random.Random(3).shuffle(docs)
    docs = ([d for d in docs if in_domain(d.areas)][:(n or 900) // 2] + [d for d in docs if not in_domain(d.areas)][:n or 800])
    log(len(docs), "makale gömülüyor")
    vecs = em.encode_docs([(d.title + ". " if d.title else "") + d.text for d in docs])
    Z, g = [], []
    for d, v in zip(docs, vecs):
        c = A.extract_candidates(d.text, d.title)
        keys, X = ab.candidates(v, c, st)
        gold = {A.keyword_key(k) for k in A.clean_keywords(d)} - set(c)
        Z += list(X)
        g += [k in gold for k in keys]
    ab.ranker = new_hgb().fit(np.array(Z, float), np.array(g, int))
    ab.vecs = ab.vecs.astype(np.float16)
    save(ab, out / "anahtar_metin_disi.pkl")
    save(st, out / "anahtar_istatistik.pkl")


# ------------------------------------------------------------------ 4) terim işaretleme (fen dışı metinler)
def fast_typer(keywords) -> KeywordTyper:
    """Tür sınıflandırıcısını yüz binlerce ifade için toplu çalıştırır; sonuç tek tek çağırmakla aynıdır."""
    from tr_corpus import norm_kw
    ty = KeywordTyper(load_seed())
    one, cache, rest = ty.type_of, {}, []
    for k in {norm_kw(k) for k in keywords}:
        english = EN_HINT.search(k) and not re.search(r"[çğıöşü]", k)
        if k in ty.seed or english or any(rx.search(k) for rx, _ in HEAD_RULES):
            cache[k] = one(k)
        else:
            rest.append(k)
    for i in range(0, len(rest), 20000):
        part = rest[i:i + 20000]
        cache.update(zip(part, ((str(t), "sınıflandırıcı") for t in ty.clf.predict(part))))
    ty.type_of = lambda k: cache.get(norm_kw(k)) or one(k)
    return ty


def bio(out: Path, n: int | None):
    from crf_tagger import CRFTagger
    from gazetteer import Gazetteer
    from run_experiments import subsample
    from sklearn.feature_extraction.text import HashingVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    docs = load_docs("train", domain_only=False)
    if n:
        docs = random.Random(0).sample(docs, 4 * n)
    ty = fast_typer(k for d in docs for k in d.keywords)
    gz = Gazetteer().fit([d.keywords for d in docs], ty, [d.text for d in docs])
    gz.set_filters(5, 0.1)
    log("sözlük kuruldu")
    random.Random(4).shuffle(docs)
    sci = [d for d in docs if in_domain(d.areas)]
    other = [d for d in docs if d.areas and not in_domain(d.areas)]
    sci, other = sci[:n or 8000], other[:n or 16000]
    clf = make_pipeline(HashingVectorizer(n_features=2 ** 16, alternate_sign=False, analyzer="char_wb", ngram_range=(4, 5), dtype="float32"),
                        LogisticRegression(max_iter=300, C=20, class_weight="balanced"))
    clf.fit([tr_lower(d.title + ". " + d.text) for d in sci + other], [1] * len(sci) + [0] * len(other))
    log("alan seçici eğitildi")
    silver = load_jsonl(TR / "silver_train.jsonl")[:n] + [s for d in other[:n or 4000] for s in doc_to_sentences(d, ty, gz)]
    crf = CRFTagger(c1=0.1, c2=0.05).fit(subsample(silver))
    log("CRF eğitildi:", len(silver), "cümle")
    gz.set_filters(5, 0.2)
    keep = {k for k, c in gz.counts.items() if c >= 5 and gz.types.get(k) != "Diğer" and gz.ratio.get(k, 1) >= 0.2}
    gz.counts = Counter({k: gz.counts[k] for k in keep})         # kullanılmayan kayıtlar dosyayı büyütmesin
    gz.types, gz.ratio = {k: gz.types[k] for k in keep}, {k: v for k, v in gz.ratio.items() if k in keep}
    gz._build()
    save({"alan": clf, "gazetteer": gz, "crf": crf}, out / "bio_diger.pkl")


STEPS = {"istatistik": statistics, "ranker": ranker, "onerici": suggester, "bio": bio}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("adim", nargs="*", help=" / ".join(STEPS))
    ap.add_argument("--deneme", action="store_true", help="küçük örnek; models/deneme klasörüne yazar")
    args = ap.parse_args()
    if set(args.adim) - set(STEPS):
        ap.error("adımlar: " + ", ".join(STEPS))
    out = ROOT / "models" / ("deneme" if args.deneme else "")
    out.mkdir(parents=True, exist_ok=True)
    for name, fn in STEPS.items():
        if not args.adim or name in args.adim:
            log("===", name)
            fn(out, 300 if args.deneme else None)


if __name__ == "__main__":
    main()
