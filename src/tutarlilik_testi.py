"""Tutarlılık testi: aynı makale farklı biçimlerde verildiğinde sonuç değişiyor mu, öneriler düzgün mü?

    cd src
    python tutarlilik_testi.py ozet        # 30 dev makalesi: biçim değişikliklerine dayanıklılık + öneri kusurları
    python tutarlilik_testi.py pdf         # data/pdf_test2: PDF ↔ metin ↔ farklı satır kırma + öneri kusurları
    python tutarlilik_testi.py bio         # terim işaretleme: aynı terim aynı türü alıyor mu

Test kümeleri kullanılmaz (dev dergileri ve ayar PDF'leri).
"""
from __future__ import annotations

import io
import random
import re
import sys
import textwrap
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import tam_metin
from anahtar import KeywordExtractor, clean_keywords, stem
from govde import root, root_key
from tr_corpus import ROOT, load_docs
from tr_silver import KeywordTyper, load_seed
from tr_text import normalize, tokenize, tr_lower


PART = (0, 1)   # hızlandırma: "python tutarlilik_testi.py pdf 1/2" yalnızca birinci yarıyı çalıştırır


def tr_upper(s: str) -> str:
    return s.replace("i", "İ").replace("ı", "I").upper()


def hyphenate(t: str, width: int = 70) -> str:
    """PDF'ten kopyalanmış gibi: satır sonunda kelimeyi böl."""
    out, line = [], ""
    for w in t.split():
        if len(line) + len(w) + 1 > width and len(w) >= 9:
            cut = len(w) // 2
            out.append(line + " " + w[:cut] + "-")
            line = w[cut:]
        elif len(line) + len(w) + 1 > width:
            out.append(line)
            line = w
        else:
            line = (line + " " + w).strip()
    return "\n".join(out + [line])


def overlap(a: list, b: list) -> float:
    return len(set(a) & set(b)) / max(1, len(set(a) | set(b)) if not a or not b else max(len(a), len(b)))


def words_of(text: str) -> list[str]:
    return [tr_lower(t) for t, _, _ in tokenize(text)]


def flaws(kws: list[dict], text: str) -> list[str]:
    """Tek bir sonuç listesindeki gözle görülür kusurlar."""
    out = []
    st = [stem(w) if w.isalnum() else w for w in words_of(text)]
    for k in kws:
        key = tuple(k["key"])
        n = len(key)
        nxt = Counter(st[i + n] if i + n < len(st) else "." for i in range(len(st) - n + 1) if tuple(st[i:i + n]) == key)
        total = sum(nxt.values())
        if total >= 2 and nxt.most_common(1)[0][1] == total and nxt.most_common(1)[0][0].isalpha() \
                and nxt.most_common(1)[0][0] not in ("ve", "ile", "için", "olarak", "bir", "veya", "bu"):
            out.append(f"yarım: {k['keyword']} (+{nxt.most_common(1)[0][0]})")
        if re.search(r"(nın|nin|nun|nün|ndan|nden|larında|lerinde|larda|lerde)$", tr_lower(k["keyword"])):
            out.append(f"ekli: {k['keyword']}")
    for i, a in enumerate(kws):
        for b in kws[i + 1:]:
            if root_key(a["keyword"]) == root_key(b["keyword"]):
                out.append(f"tekrar: {a['keyword']} ~ {b['keyword']}")
    return out


def report_flaws(all_flaws: list[str], n_kw: int) -> None:
    c = Counter(f.split(":")[0] for f in all_flaws)
    print(f"\nöneri kusurları ({n_kw} öneride): " + (", ".join(f"{k} {v}" for k, v in c.items()) or "yok"))
    for kind in c:
        print(f"  {kind}: " + " | ".join(f.split(": ", 1)[1] for f in all_flaws if f.startswith(kind))[:900])


def test_abstract(ex) -> None:
    docs = [d for d in load_docs("dev") if 80 <= len(d.text.split()) <= 260 and len(clean_keywords(d)) >= 3 and d.title]
    random.Random(11).shuffle(docs)
    docs = docs[:30][PART[0]::PART[1]]
    variants = {
        "aynı girdi iki kez": lambda d: (d.text, d.title),
        "satırlara bölünmüş": lambda d: (textwrap.fill(d.text, 80, break_on_hyphens=False, break_long_words=False), d.title),
        "satır sonunda tireli": lambda d: (hyphenate(d.text), d.title),
        "BÜYÜK HARFLİ başlık": lambda d: (d.text, tr_upper(d.title)),
        "ayrık harf kodlaması, çift boşluk": lambda d: (unicodedata.normalize("NFD", d.text).replace(" ", "  "), d.title),
        "'Öz' başlığı + Anahtar Kelimeler satırıyla": lambda d: (
            "Öz\n" + d.text + "\nAnahtar Kelimeler: " + ", ".join(d.keywords), d.title),
        "başlıksız": lambda d: (d.text, ""),
        "son cümlesi eksik": lambda d: (d.text.rstrip(". ").rsplit(". ", 1)[0] + ".", d.title),
    }
    res, worst, fl, n_kw = defaultdict(list), defaultdict(list), [], 0
    for d in docs:
        base = ex.extract(normalize(d.text), normalize(d.title), k=10, k_absent=5)["present"]
        fl += flaws(base, d.text)
        n_kw += len(base)
        bk = [tuple(x["key"]) for x in base]
        for name, f in variants.items():
            t, ti = f(d)
            p = [tuple(x["key"]) for x in ex.extract(tam_metin.clean_abstract_input(t)[0], normalize(ti), k=10, k_absent=5)["present"]]
            res[name].append((overlap(bk[:5], p[:5]), overlap(bk, p)))
            new = [" ".join(x) for x in p if x not in bk]
            if new:
                worst[name].append((res[name][-1][1], d.id, new[:4]))
    print(f"{len(docs)} makale — özgün girdiyle aynı kalan öneri oranı")
    for name, v in res.items():
        print(f"  {name:45s} ilk 5: %{100 * sum(x[0] for x in v) / len(v):.0f}   ilk 10: %{100 * sum(x[1] for x in v) / len(v):.0f}")
    for name in res:
        for w in sorted(worst[name])[:2]:
            print(f"    {name[:28]}: %{100 * w[0]:.0f} {w[1]} yeni: {w[2]}")
    report_flaws(fl, n_kw)


def test_pdf(ex) -> None:
    from pypdf import PdfReader
    rows, fl, n_kw = [], [], 0
    for f in sorted((ROOT / "data" / "pdf_test2").glob("*.pdf"))[PART[0]::PART[1]]:
        data = f.read_bytes()
        art = tam_metin.from_pdf(data)
        raw = normalize("\n".join((p.extract_text() or "") for p in PdfReader(io.BytesIO(data)).pages))
        base = ex.extract_article(art, k=10, k_absent=5)["present"]
        keys = [tuple(x["key"]) for x in base]
        a_txt = tam_metin.from_text(raw)
        p_txt = [tuple(x["key"]) for x in ex.extract_article(a_txt, k=10, k_absent=5)["present"]]
        p_abs = [tuple(x["key"]) for x in ex.extract(art.abstract(), art.title, k=10, k_absent=5)["present"]]
        rows.append((overlap(keys, p_txt), overlap(keys, p_abs), keys[:3] == p_txt[:3]))
        if rows[-1][0] < 1:
            print(f"  {f.stem}: PDF↔metin %{100 * rows[-1][0]:.0f} | başlık aynı: {art.title == a_txt.title} | "
                  f"özet uzunluğu {len(art.abstract())}/{len(a_txt.abstract())} | yalnız PDF: "
                  f"{[' '.join(k) for k in keys if k not in p_txt]} yalnız metin: {[' '.join(k) for k in p_txt if k not in keys]}")
        fl += flaws(base, art.body)
        n_kw += len(base)
    n = len(rows)
    print(f"{n} PDF: PDF↔metin %{100 * sum(r[0] for r in rows) / n:.0f}, tam makale↔özet %{100 * sum(r[1] for r in rows) / n:.0f}, "
          f"ilk 3 sırası aynı {sum(r[2] for r in rows)}/{n}")
    report_flaws(fl, n_kw)


def test_bio(ex) -> None:
    from app import tag_text
    from bio_alan import load_bio
    models = load_bio(ROOT / "models")
    docs = [d for d in load_docs("dev", domain_only=False) if 80 <= len(d.text.split()) <= 260]
    random.Random(11).shuffle(docs)
    for name, m in models.items():
        conf, part, n, ex_c, wrap = 0, 0, 0, [], []
        for d in docs[:60]:
            sp = tag_text(m, d.text)
            types = defaultdict(Counter)
            for s in sp:
                types[tuple(root(w) for w in words_of(s["text"]))][s["type"]] += 1
            n += len(types)
            for t, c in types.items():
                if len(c) > 1:
                    conf += 1
                    ex_c.append(" ".join(t) + str(dict(c)))
                st = [root(w) for w in words_of(d.text)]
                occ = sum(tuple(st[i:i + len(t)]) == t for i in range(len(st) - len(t) + 1))
                part += occ > sum(c.values())
            w = tag_text(m, textwrap.fill(d.text, 80, break_on_hyphens=False, break_long_words=False))
            a, b = ({(x["start"], x["type"]) for x in q} for q in (sp, w))
            wrap.append(len(a & b) / max(1, len(a | b)))
        print(f"{name}: {n} ayrı terim | aynı metinde iki tür alan {conf} | bazı geçişleri işaretsiz kalan {part} | "
              f"satır bölünce aynı kalan %{100 * sum(wrap) / len(wrap):.0f}")
        print("   ", ex_c[:8])


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "ozet"
    if len(sys.argv) > 2:
        a, b = map(int, sys.argv[2].split("/"))
        PART = (a - 1, b)
    extractor = KeywordExtractor(ROOT / "models", typer=KeywordTyper(load_seed()), use_embeddings=what != "bio")
    if extractor.embedder is not None:      # biçimler arasında değişmeyen ifadeler yeniden gömülmesin
        import numpy as np
        enc, seen = extractor.embedder.encode_phrases, {}

        def cached(phrases):
            new = [x for x in dict.fromkeys(phrases) if x not in seen]
            if new:
                seen.update(zip(new, enc(new)))
            return np.array([seen[x] for x in phrases])
        extractor.embedder.encode_phrases = cached
    {"ozet": test_abstract, "pdf": test_pdf, "bio": test_bio}[what](extractor)
