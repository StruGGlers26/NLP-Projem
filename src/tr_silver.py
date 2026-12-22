"""Gümüş (otomatik) etiketli Türkçe eğitim verisi üretimi — uzaktan denetim (distant supervision).

Fikir: DergiPark'ta her makalenin yazarı kendi anahtar kelimelerini vermiştir. Bu kelimeler özette
aranır; bulunan geçişler terim olarak etiketlenir. Türkçe çekim ekleri yüzünden birebir arama yetmez:
"yapay sinir ağları" → "yapay sinir ağlarının", "kitap" → "kitabı" gibi biçimler de eşleştirilir.

Tür ataması:
  1) Elle etiketlenmiş tohum tür sözlüğü (data/tr/tur_sozlugu.tsv)
  2) Türkçe baş-sözcük kuralları (son sözcük: "...yöntemi"→Süreç, "...tespiti"→Görev, ...)
  3) Geri kalanlar için tohum sözlükten öğrenen karakter n-gram sınıflandırıcı
"Diğer" türündeki anahtar kelimeler terim sayılmaz.
"""
from __future__ import annotations

import json
import random
import re
from collections import Counter

from tr_corpus import TR, Doc, load_docs, norm_kw
from tr_text import split_sentences, stem_match, tokenize, tr_lower

TYPES = ["Süreç", "Görev", "Malzeme"]
SEED_PATH = TR / "tur_sozlugu.tsv"

# Türkçede tamlamanın türünü genellikle son sözcük (baş) belirler.
HEAD_RULES = [
    (re.compile(r"(yöntem|metod|metot|algoritma|model|analiz|teknik|ağ|ağlar|öğrenme|öğrenim|sistem|"
                r"yaklaşım|işlem|süreç|proses|simülasyon|testi|deney|sentez|kaplama|imalat|"
                r"programlama|dönüşüm|filtre|regresyon|kontrol)\w*$"), "Süreç"),
    (re.compile(r"(tespit|tahmin|sınıflandırma|tanıma|seçim|yönetim|problem|planlama|tasarımı|"
                r"izleme|teşhis|tanı|belirleme|giderim|arıtım|optimizasyonu|kestirim|bölütleme|segmentasyon)\w*$"), "Görev"),
    (re.compile(r"(malzeme|kompozit|beton|çelik|alaşım|oksit|asit|lif|elyaf|atık|kül|toz|film|"
                r"polimer|reçine|levha|yağ|veri seti|veri kümesi|nanopartikül|parçacık|"
                r"tuz|bileşik|çözelti|katkı|agrega|harç)\w*$"), "Malzeme"),
]
EN_HINT = re.compile(r"\b(the|of|and|learning|analysis|method|network|system|data|model)\b")


def load_seed() -> dict[str, str]:
    seed = {}
    for line in SEED_PATH.read_text(encoding="utf-8").splitlines():
        if line.startswith("#") or "\t" not in line:
            continue
        term, typ = line.rsplit("\t", 1)
        seed[norm_kw(term)] = typ.strip()
    return seed


class KeywordTyper:
    """Anahtar kelimeye tür atar: tohum sözlük → baş-sözcük kuralı → sınıflandırıcı."""

    def __init__(self, seed: dict[str, str]):
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.linear_model import LogisticRegression
        from sklearn.pipeline import make_pipeline

        self.seed = seed
        terms = list(seed)
        self.clf = make_pipeline(
            TfidfVectorizer(analyzer=self._feats, lowercase=False),
            LogisticRegression(max_iter=2000, class_weight="balanced"),
        )
        self.clf.fit(terms, [seed[t] for t in terms])

    @staticmethod
    def _feats(term: str) -> list[str]:
        words = term.split()
        head = words[-1] if words else term
        f = [f"head={head}", f"head5={head[:5]}", f"n={min(len(words), 4)}"]
        f += [f"w={w[:6]}" for w in words]
        h = f"<{head}>"
        f += [f"h3={h[i:i + 3]}" for i in range(len(h) - 2)]
        f += [f"h4={h[i:i + 4]}" for i in range(len(h) - 3)]
        return f

    def type_of(self, kw: str) -> tuple[str, str]:
        k = norm_kw(kw)
        if k in self.seed:
            return self.seed[k], "sözlük"
        if EN_HINT.search(k) and not re.search(r"[çğıöşü]", k):
            return "Diğer", "ingilizce"
        for rx, typ in HEAD_RULES:
            if rx.search(k):
                return typ, "kural"
        return str(self.clf.predict([k])[0]), "sınıflandırıcı"


def match_keywords(tokens: list[str], keywords: list[tuple[list[str], str]]) -> list[str]:
    """Anahtar kelimeleri (en uzun önce) token dizisinde arar; çakışmasız BIO etiketleri döndürür.
    Son sözcük dışındaki sözcükler birebir (küçük harf), son sözcük ekli biçimiyle de eşleşebilir."""
    tags = ["O"] * len(tokens)
    low = [tr_lower(t) for t in tokens]
    for kw_toks, typ in sorted(keywords, key=lambda x: -len(x[0])):
        n = len(kw_toks)
        for i in range(len(tokens) - n + 1):
            if any(tags[j] != "O" for j in range(i, i + n)):
                continue
            if all(low[i + j] == kw_toks[j] for j in range(n - 1)) and stem_match(kw_toks[-1], tokens[i + n - 1]):
                tags[i] = f"B-{typ}"
                for j in range(i + 1, i + n):
                    tags[j] = f"I-{typ}"
    return tags


def merge_tags(base: list[str], extra: list[str]) -> list[str]:
    """extra'daki terimleri, yalnızca base'de tamamen etiketsiz olan bölgelere ekler."""
    from evaluate import bio_to_spans

    out = list(base)
    for _, b, e, typ in bio_to_spans(extra):
        if all(t == "O" for t in out[b:e]):
            out[b] = f"B-{typ}"
            out[b + 1:e] = [f"I-{typ}"] * (e - b - 1)
    return out


def doc_to_sentences(doc: Doc, typer: KeywordTyper, lex_gaz=None) -> list[dict]:
    kws = []
    for kw in doc.keywords:
        typ, _ = typer.type_of(kw)
        if typ == "Diğer":
            continue
        # "coğrafi bilgi sistemleri (cbs)" → iki ayrı anahtar kelime
        for part in re.split(r"\s*[()]\s*", kw):
            toks = [tr_lower(t) for t, _, _ in tokenize(part)]
            if toks and not (len(toks) == 1 and len(toks[0]) < 2):
                kws.append((toks, typ))
    out = []
    for k, (_, sent) in enumerate(split_sentences(doc.text)):
        toks = [t for t, _, _ in tokenize(sent)]
        if toks:
            tags = match_keywords(toks, kws)
            if lex_gaz is not None:  # yoğun etiket: genel sözlükteki terimleri de ekle
                tags = merge_tags(tags, lex_gaz.tag(toks))
            out.append({"id": f"{doc.id}_{k}", "doc": doc.id, "tokens": toks, "tags": tags})
    return out


def build(split: str, typer: KeywordTyper, max_docs: int | None = None, seed: int = 13, lex_gaz=None) -> list[dict]:
    docs = load_docs(split)
    random.Random(seed).shuffle(docs)
    if max_docs:
        docs = docs[:max_docs]
    sents = [s for d in docs for s in doc_to_sentences(d, typer, lex_gaz)]
    return sents


def save_jsonl(rows: list[dict], path) -> None:
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def load_jsonl(path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def build_typed_lexicon(typer: KeywordTyper, min_count: int = 1) -> dict:
    """Eğitim kümesindeki TÜM yazar anahtar kelimelerinden türlü terim sözlüğü (sözlük yöntemi için)."""
    docs = load_docs("train")
    cnt = Counter(norm_kw(k) for d in docs for k in d.keywords)
    lex, how = {}, Counter()
    for k, c in cnt.items():
        if c < min_count or len(k) < 2:
            continue
        typ, src = typer.type_of(k)
        how[src] += 1
        if typ != "Diğer":
            lex[k] = {"type": typ, "count": c, "source": src}
    return lex, how


if __name__ == "__main__":
    import sys

    n_train = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
    typer = KeywordTyper(load_seed())
    lex, how = build_typed_lexicon(typer)
    (TR / "terim_sozlugu.json").write_text(json.dumps(lex, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"Türlü terim sözlüğü: {len(lex)} terim  (tür kaynağı: {dict(how)})")
    print("  türler:", Counter(v["type"] for v in lex.values()))

    # Yoğun gümüş etiket: makalenin kendi anahtar kelimeleri + en az 2 makalede anahtar kelime olmuş tüm terimler
    from gazetteer import Gazetteer
    tdocs = load_docs("train")
    lex_gaz = Gazetteer(min_count=2, min_ratio=0.1).fit([d.keywords for d in tdocs], typer, [d.text for d in tdocs])
    print(f"Etiketleme sözlüğü (min_count=2, tek kelimede oran>=0.1): {len(lex_gaz)} terim")
    for split, n in [("train", n_train)]:
        rows = build(split, typer, n, lex_gaz=lex_gaz)
        save_jsonl(rows, TR / f"silver_{split}.jsonl")
        ents = Counter(t[2:] for r in rows for t in r["tags"] if t.startswith("B-"))
        with_ent = sum(any(t != "O" for t in r["tags"]) for r in rows)
        print(f"{split}: {len(rows)} cümle, {sum(len(r['tokens']) for r in rows)} token, "
              f"terimli cümle {with_ent}, terimler {dict(ents)}")
