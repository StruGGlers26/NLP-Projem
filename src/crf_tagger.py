"""Yöntem 2 — Hazır dizi etiketleyici: CRF (sklearn-crfsuite), Türkçeye uyarlanmış özniteliklerle.

Türkçe eklemeli bir dil olduğu için kelimenin kendisi yerine kök yaklaşımı (önek) ve ek dizisi (sonek)
öznitelikleri öne çıkar: "ağlarının" → önek "ağl", sonekler "ın", "nın", "ının". Kesme işaretinden sonra gelen
ek ("COVID-19'un") ve büyük harf/kısaltma bilgisi de kullanılır.

Yöntem 3 (hibrit): sözlüğün BIO çıktısı ek öznitelik olarak verilir. Eğitim verisi yazar anahtar
kelimelerinden üretildiği için, sızıntıyı önlemek amacıyla eğitim cümlelerinin sözlük öznitelikleri
o makaleyi GÖRMEMİŞ bir sözlükten üretilir (belge bazlı k-katlı jackknife).
"""
from __future__ import annotations

import re

import sklearn_crfsuite

from gazetteer import Gazetteer
from tr_text import APOSTROPHES, tr_lower

VOWELS = set("aeıioöuüâîû")


def shape(w: str) -> str:
    s = re.sub(r"[A-ZÇĞİÖŞÜ]", "X", w)
    s = re.sub(r"[a-zçğıöşüâîû]", "x", s)
    s = re.sub(r"\d", "d", s)
    return re.sub(r"(.)\1+", r"\1\1", s)


def word_feats(w: str, p: str) -> dict:
    lw = tr_lower(w)
    return {
        f"{p}w": lw,
        f"{p}pre4": lw[:4],
        f"{p}pre5": lw[:5],
        f"{p}suf3": lw[-3:],
        f"{p}shape": shape(w),
    }


def sent2features(tokens: list[str], gaz_tags: list[str] | None = None) -> list[dict]:
    n = len(tokens)
    feats = []
    for i, w in enumerate(tokens):
        lw = tr_lower(w)
        f = {
            "bias": 1.0,
            "len": min(len(w), 15),
            "pre3": lw[:3], "pre6": lw[:6],
            "suf2": lw[-2:], "suf4": lw[-4:], "suf5": lw[-5:],
            "istitle": w[:1].isupper() and w[1:].islower(),
            "isupper": w.isupper() and len(w) > 1,
            "hasdigit": any(c.isdigit() for c in w),
            "ispunct": not any(c.isalnum() for c in w),
            "hasHyphen": "-" in w,
            "nonTR_latin": bool(re.search(r"[qwx]", lw)),  # yabancı kökenli terim ipucu
            "lastvowel": next((c for c in reversed(lw) if c in VOWELS), "-"),
            "BOS": i == 0, "EOS": i == n - 1,
            "next_apos": i + 1 < n and tokens[i + 1] in APOSTROPHES,
            "in_paren": i > 0 and tokens[i - 1] == "(" and i + 1 < n and tokens[i + 1] == ")",
        }
        f.update(word_feats(w, ""))
        for off in (-2, -1, 1, 2):
            j = i + off
            if 0 <= j < n:
                f.update(word_feats(tokens[j], f"{off:+d}:"))
        if i > 0:
            f["bigram-1"] = tr_lower(tokens[i - 1]) + "|" + lw
        if i < n - 1:
            f["bigram+1"] = lw + "|" + tr_lower(tokens[i + 1])
        if gaz_tags is not None:
            g = gaz_tags[i]
            f["gaz"] = g
            f["gaz_type"] = g[2:] if g != "O" else "O"
            if i > 0:
                f["-1:gaz"] = gaz_tags[i - 1]
            if i < n - 1:
                f["+1:gaz"] = gaz_tags[i + 1]
        feats.append(f)
    return feats


def jackknife_gazetteer_tags(train: list[dict], doc_keywords: dict, typer, min_count: int, k: int = 5,
                             min_ratio: float = 0.0, doc_texts: dict | None = None):
    docs = sorted({s["doc"] for s in train})
    fold = {d: i % k for i, d in enumerate(docs)}
    out = [None] * len(train)
    for f in range(k):
        keep = [d for d in doc_keywords if fold.get(d, -1) != f]
        g = Gazetteer(min_count=min_count, min_ratio=min_ratio).fit(
            [doc_keywords[d] for d in keep], typer, [doc_texts[d] for d in keep] if doc_texts else None)
        for idx, s in enumerate(train):
            if fold[s["doc"]] == f:
                out[idx] = g.tag(s["tokens"])
    return out


class CRFTagger:
    def __init__(self, c1: float = 0.1, c2: float = 0.05, max_iter: int = 150, gazetteer: Gazetteer | None = None):
        self.gazetteer = gazetteer
        self.model = sklearn_crfsuite.CRF(algorithm="lbfgs", c1=c1, c2=c2, max_iterations=max_iter,
                                          all_possible_transitions=True)

    def fit(self, train: list[dict], gaz_tags=None) -> "CRFTagger":
        if gaz_tags is None:
            gaz_tags = [None] * len(train)
        X = [sent2features(s["tokens"], g) for s, g in zip(train, gaz_tags)]
        self.model.fit(X, [s["tags"] for s in train])
        return self

    def tag(self, tokens: list[str]) -> list[str]:
        g = self.gazetteer.tag(tokens) if self.gazetteer is not None else None
        return list(self.model.predict_single(sent2features(tokens, g)))

    def predict(self, sentences: list[dict]) -> list[list[str]]:
        return [self.tag(s["tokens"]) for s in sentences]
