"""Dikkatli gövde bulucu: iki yazılışın aynı kelimenin çekimi olup olmadığına karar verir.

Sıralayıcı, eğitildiği hafif kök bulucuyu (anahtar.stem) kullanmaya devam eder: bunu sıralamada kullanmak test
puanını artırmadı (deneme_govde_bio/DENEME_NOTU.md). Burada yalnızca sonuçları tutarlı göstermek için kullanılır:
"deyim / deyimler / deyimlerin" tek öneri olur, bir terimin çekimli geçişleri de işaretlenir.
"""
from __future__ import annotations

import re

import anahtar
from tr_text import stem_match, tokenize, tr_lower

_SUFFIXES = sorted("""
lerinin larının lerinde larında lerinden larından lerine larına lerini larını leriyle larıyla lerin ların
ının inin unun ünün nın nin nun nün ları leri ndan nden nda nde ndaki ndeki daki deki taki teki
ında inde unda ünde ından inden undan ünden ına ine una üne ını ini unu ünü
sında sinde sunda sünde sından sinden sundan sünden sına sine suna süne sını sini sunu sünü sının sinin sunun sünün
dan den tan ten yla yle ıyla iyle uyla üyle la le da de ta te ya ye na ne yı yi yu yü nı ni nu nü
lar ler sı si su sü ın in un ün ı i u ü a e
""".split(), key=len, reverse=True)
# derlemde hiç geçmeyen köklerde yalnızca bunlar atılır (tek harfli ekler belirsizdir)
_SAFE_SUFFIXES = [x for x in _SUFFIXES if len(x) >= 3]
_HARDEN = {"b": "p", "c": "ç", "d": "t", "ğ": "k"}
_VOWELS = set("aeıioöuü")
_BACK = set("aıou")
# iki harfli gerçek kökler; diğer iki harfli kalıntılar (gıda→gı, hata→ha, bina→bi) kabul edilmez
_SHORT_ROOTS = set("ağ su iş el ev ay un ot et at öz il ek uç iz ad ok yaş".split())


_CACHE: dict[str, str] = {}
_CACHE_VOCAB: object = None


def _freq(w: str) -> int:
    return anahtar.VOCAB.get(w, 0) if anahtar.VOCAB is not None else 0


def _is_base(w: str) -> bool:
    """w'nin kendisi çoğul eki alabiliyorsa (veri+ler, gıda+lar, madde+ler) kelimenin yalın hâlidir; kesilmez.
    Çekimli biçimler çoğul eki alamaz ("yöntemi+ler", "modelde+ler" derlemde geçmez)."""
    if w.endswith(("lar", "ler")):
        return False
    last = next((c for c in reversed(w) if c in _VOWELS), None)
    # oran eşiği yazım hatalarını eler ("sayısılar" birkaç kez geçebilir)
    return last is not None and _freq(w + ("lar" if last in _BACK else "ler")) >= max(3, 0.005 * _freq(w))


def _harmonic(base: str, suf: str) -> bool:
    b = next((c for c in reversed(base) if c in _VOWELS), None)
    v = next((c for c in suf if c in _VOWELS), None)
    return b is not None and (b in _BACK) == (v in _BACK)


def root(word: str) -> str:
    """Hafif ek atıcı: çoğul, iyelik ve hâl eklerini adım adım atar; yapım eklerine (-lık, -lı, -ma) dokunmaz.

    Kararı derlem sözlüğü verir:
      * kelime çoğul eki alabiliyorsa zaten yalındır, kesilmez (veri, gıda, yapı, konu);
      * ek atıldığında kalan biçim derlemde yeterince sık geçmeli; birden çok ayırma varsa en kısa ek atılır
        (kanunun → kanun, "kan+unun" değil), kalan ekler sonraki adımda;
      * ünsüz yumuşaması yalnızca ek atılınca ve derlem destekliyorsa geri alınır (kitabı→kitap; ama ağı→ağ);
      * derlemde hiç bulunmayan kelimelerde yalnızca ünlü uyumuna uyan uzun ekler atılır (dioksinler→dioksin).
    Amaç dilbilgisel çözümleme değil, aynı kelimenin farklı çekimlerini aynı anahtara indirmektir."""
    global _CACHE_VOCAB
    if _CACHE_VOCAB is not anahtar.VOCAB:      # derlem sözlüğü değiştiyse önbelleği boşalt
        _CACHE_VOCAB = anahtar.VOCAB
        _CACHE.clear()
    w0 = tr_lower(word).translate(anahtar._CIRC)
    if w0 in _CACHE:
        return _CACHE[w0]
    w = w0
    if w.isalpha():
        for _ in range(5):
            if len(w) <= 2 or _is_base(w):
                break
            best, d_to_t = None, None
            for suf in _SUFFIXES:
                base = w[: -len(suf)]
                if not w.endswith(suf) or len(base) < 2:
                    continue
                # kaynaştırma ünsüzüyle (n-, y-, s-) başlayan ekler yalnızca ünlüden sonra gelir
                if suf[0] in "nys" and base[-1] not in _VOWELS:
                    continue
                forms = [base]
                if suf[0] in _VOWELS and base[-1] in _HARDEN and not (base[-1] == "d" and len(base) < 4):
                    forms.append(base[:-1] + _HARDEN[base[-1]])
                elif suf[0] in _VOWELS and base.endswith("ng"):
                    forms.append(base[:-1] + "k")      # rengi → renk
                found = []
                for b in forms:
                    if len(b) == 2 and b not in _SHORT_ROOTS:
                        continue
                    f = _freq(b)
                    # kısa kökte rastlantı çok olur ("ver", "hav"): kelimenin kendisine göre de sık olmalı
                    need = max(3, (0.2 if len(b) <= 4 or len(suf) == 1 and suf in "ae" else 0.03) * _freq(w))
                    if f >= need or _is_base(b):
                        found.append((f, b))
                if found:
                    f, b = max(found)
                    if b[-1] == "t" and base[-1] == "d":   # d→t seyrektir (konuda = konu+da, "konut+a" değil): son çare
                        d_to_t = d_to_t or b
                        continue
                    # kısa ek önceliklidir; ama uzun ekin bıraktığı kök çok daha yaygınsa o seçilir
                    # (havanın → "havan+ın" değil "hava+nın")
                    if best is None or (len(b) > len(best) and _freq(best) < 10 * f) or \
                            (len(b) < len(best) and f >= 10 * _freq(best)):
                        best = b
            best = best or d_to_t
            if best is None:
                # sözlükte karşılığı yok: yalnızca seyrek kelimelerde, güvenli ekler
                if _freq(w) < 20:
                    for suf in _SAFE_SUFFIXES:
                        base = w[: -len(suf)]
                        if (w.endswith(suf) and len(base) >= 5 and _harmonic(base, suf)
                                and not (suf[0] in "nys" and base[-1] not in _VOWELS)
                                and not (suf[0] in _VOWELS and base[-1] in _VOWELS)):
                            best = base[:-1] + _HARDEN[base[-1]] if suf[0] in _VOWELS and base[-1] in "bcğ" else base
                            break
                    else:
                        if re.search(r"l[ıiuü]ğ[ıiuü]$", w):   # kaynaklanabilirliği → kaynaklanabilirlik
                            best = w[:-2] + "k"
                if best is None:
                    break
            w = best
    _CACHE[w0] = w
    return w


def root_key(phrase: str) -> tuple:
    """İfadenin gövde dizisi: "Yapay sinir ağlarının" → ("yapay", "sinir", "ağ")."""
    return tuple(root(t) for t, _, _ in tokenize(phrase) if any(c.isalnum() for c in t))


def rooted_tokens(text: str) -> list[tuple]:
    """[(küçük harfli kelime, gövde, başlangıç, bitiş)] — occurrences() için."""
    return [(tr_lower(t), root(t), b, e) for t, b, e in tokenize(text) if any(c.isalnum() for c in t)]


def occurrences(phrase: str, toks: list[tuple]) -> list[tuple[int, int]]:
    """İfadenin (herhangi bir çekimiyle) geçtiği yerler → [(başlangıç, bitiş)].
    Kelimeler gövdeleri aynıysa eşleşir; uzun ve derlemde nadir kelimelerde ("biyoreaktör" ↔ "biyoreaktörde")
    gövde bulunamayabildiği için "kelime + Türkçe ek" kuralı da kabul edilir."""
    words = [(tr_lower(t), root(t)) for t, _, _ in tokenize(phrase) if any(c.isalnum() for c in t)]

    def same(w, t):
        return w[1] == t[1] or (len(w[0]) >= 7 and t[0][:5] == w[0][:5] and stem_match(w[0], t[0]))
    n = len(words)
    return [(toks[i][2], toks[i + n - 1][3]) for i in range(len(toks) - n + 1)
            if all(same(w, toks[i + j]) for j, w in enumerate(words))] if n else []
