"""Anahtar kelime çıkarma: aday üretme + puanlama + sıralama.

Bir makalenin (başlık + özet) anahtar kelimelerini bulmak için:
  1) ADAY ÜRETME   : metindeki 1–4 kelimelik ifadeler (durak kelimeyle başlamayan/bitmeyen, fiil olmayan).
                     Türkçe ekler köke indirgenir: "yapay sinir ağlarının" ve "yapay sinir ağları" aynı aday.
  2) ÖZNİTELİKLER  : - Sıklık (TF) ve nadirlik (IDF, 13.574 DergiPark özetinden) → TF-IDF
                     - Konum: başlıkta mı, ilk kez nerede geçiyor, metne ne kadar yayılmış
                     - Anahtar kelime olma eğilimi: bu ifade geçtiği makalelerde ne sıklıkla anahtar kelime seçilmiş
                     - Anlam/tema uyumu: ifadenin vektörü ile makalenin vektörü arasındaki benzerlik
                       (Türkçe bilimsel metin gömme modeli, isteğe bağlı)
                     - Uzunluk, kısaltma mı, terim türü (Süreç/Görev/Malzeme)
  3) SIRALAMA      : öznitelikleri, yazarların gerçekten seçtiği anahtar kelimelerden öğrenen bir model
                     (gradient boosting) birleştirir.
"""
from __future__ import annotations

import math
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field

from tr_text import split_sentences, tokenize, tr_lower

# ----------------------------------------------------------------------------- Türkçe durak kelimeler
STOP = set("""
acaba ama ancak artık aslında az bazı belki ben beri bile bir biri birkaç birçok biz bu buna bunda bundan bunlar
bunları bunların bunu bunun burada çok çünkü da daha de defa diğer diye dolayı edilen eden edilmiş eğer en fakat
gibi göre hem hep hepsi her hiç için ile ise işte kadar ki kim mı mi mu mü nasıl ne neden nerde nerede nereye niçin
o olan olarak oldu olduğu olduğunu olmak olması olup olur on ona ondan onlar onları onların onu onun öyle pek rağmen
sadece şey şu şuna şunda şundan şunu tarafından tüm ve veya ya yani yapılan yapılmış yine üzere üzerinde arasında
ayrıca böylece sonra önce iki üç dört beş altı yedi sekiz dokuz yüz bin ilk son yeni farklı çeşitli önemli genel
yüksek düşük büyük küçük fazla ise kullanılan kullanılarak elde edilen ortaya bulunan sahip olan tespit belirlenen
özellikle oldukça arasındaki ilgili mevcut temel sonucunda kapsamında amacıyla bakımından açısından yönelik dair
karşı ait göstermiştir gösterilmiştir bulunmuştur belirlenmiştir incelenmiştir değerlendirilmiştir sağlanmıştır
çalışma çalışmada çalışmanın çalışmalar çalışmalarda bu sonuç sonuçlar sonuçları sonuçlarına amaç amacı amaçlanmıştır
yöntem yöntemi yöntemler yöntemleri veri veriler verileri araştırma araştırmada araştırmanın literatür
değer değeri değerleri değerler oran oranı oranında durum durumu şekilde şekli sırasıyla toplam adet yıl yılında
""".split())

# Bunlar tek başına anahtar kelime olamaz ama bir ifadenin parçası olabilir ("veri madenciliği", "yeni medya", "acil durum")
SOFT_STOP = set("""
veri veriler verileri yeni genel yüksek düşük büyük küçük ilk son temel araştırma araştırmanın çalışma çalışmalar sonuç sonuçları
yöntem yöntemi yöntemler yöntemleri değer değeri değerleri değerler oran oranı durum durumu önemli farklı toplam yıl amaç amacı
ortaya mevcut iki üç dört beş altı yedi sekiz dokuz yüz bin literatür ben biz şekli
""".split())
_CIRC = str.maketrans("âîû", "aiu")      # İslâm = İslam, hikâye = hikaye (anahtar karşılaştırmasında)
KNOWN: set = set()      # içinde "ve" geçen ya da 4 kelimeden uzun olup derlemde yazarların kullandığı ifadeler


# Yalnızca arayüzde uygulanan son filtre (deney sonuçlarını etkilemez): ifadenin başında/sonunda olamayacak edatlar
POSTPOSITIONS = set("""
üzerine hakkında ilişkin yönelik dair göre doğru karşın itibaren boyunca sırasında ötürü dolayı rağmen
beraber birlikte kadar gibi için ile ve veya ya da de ki olarak üzerinden aracılığıyla yoluyla sayesinde
""".split())

VERB_END = re.compile(r"(mıştır|miştir|muştur|müştür|maktadır|mektedir|ılmıştır|ilmiştir|edilmiştir|"
                      r"mıştı|mişti|lıdır|lidir|ludur|lüdür|acaktır|ecektir|abilir|ebilir|"
                      r"ılır|ilir|ulur|ülür|mıştır|nmış|nmiş|lmış|lmiş|yarak|yerek|ılarak|ilerek|"
                      r"dığı|diği|duğu|düğü|tığı|tiği|dığını|diğini|maktadır|mektedir|ğını|ğini|"
                      # edilgen geçmiş / şimdiki zaman: ölçüldü, yapıldı, kullanıyoruz
                      # (-dik/-tik eklenmez: manyetik, genetik, istatistik, periyodik gibi terimleri de keser)
                      r"ıldı|ildi|uldu|üldü|ıyor|iyor|uyor|üyor|ıyoruz|iyoruz|uyoruz|üyoruz)$")

_UNFINISHED_VERB = re.compile(r"(makta|mekte)$")   # "bulunmakta", "gösterilmekte" öneri olamaz

# ----------------------------------------------------------------------------- hafif Türkçe kök bulucu
_SUFFIXES = sorted("""
lerinin larının lerinde larında lerinden larından lerine larına lerini larını leriyle larıyla lerin ların
ının inin unun ünün nın nin nun nün ları leri ndan nden ndaki ndeki daki deki taki teki
dan den tan ten yla yle ıyla iyle uyla üyle la le da de ta te ya ye na ne
lar ler sı si su sü ın in un ün ı i u ü a e
""".split(), key=len, reverse=True)
_HARDEN = {"b": "p", "c": "ç", "d": "t", "ğ": "k"}
_VOWELS = set("aeıioöuü")


VOCAB: Counter | None = None   # derlemdeki kelime sıklıkları (belirsiz ayırmaları çözmek için)
_STEM_CACHE: dict[str, str] = {}


def set_vocab(vocab: Counter | None) -> None:
    global VOCAB
    VOCAB = vocab
    _STEM_CACHE.clear()


def _in_vocab(w: str) -> bool:
    return VOCAB is not None and VOCAB.get(w, 0) >= 3


def stem(word: str) -> str:
    """Hafif ek atıcı: çoğul, iyelik ve hâl eklerini en fazla 3 adımda atar.
    Bir adımda birden çok ayırma mümkünse ("beto+nun" / "beton+un"), derlemde kelime olarak geçen
    en kısa kökü seçer; hiçbiri kelime değilse durur. Derlem sözlüğü yoksa en uzun ek kuralını uygular.
    Amaç dilbilgisel doğruluk değil, aynı kelimenin farklı çekimlerini aynı anahtara indirmektir."""
    w0 = tr_lower(word).translate(_CIRC)
    if w0 in _STEM_CACHE:
        return _STEM_CACHE[w0]
    w = w0
    if w.isalpha():
        for _ in range(3):
            if len(w) <= 2:
                break
            options = []
            for suf in _SUFFIXES:
                if w.endswith(suf) and len(w) - len(suf) >= 2:
                    # kaynaştırma ünsüzüyle (n-, y-, s-) başlayan ekler yalnızca ünlüden sonra gelir
                    if suf[0] in "nys" and w[-len(suf) - 1] not in _VOWELS:
                        continue
                    options.append(w[: -len(suf)])
            if not options:
                break
            if VOCAB is not None:
                good = [o for o in options if _in_vocab(o)]
                if not good:
                    break
                w = min(good, key=len)
            else:
                w = options[0]  # en uzun ek
    if w and w[-1] in _HARDEN:  # ünsüz yumuşamasını geri al: kitab→kitap, ağac→ağaç (iki tarafta tutarlı)
        w = w[:-1] + _HARDEN[w[-1]]
    _STEM_CACHE[w0] = w
    return w


# Gösterim için atılabilecek hâl ekleri (iyelik ekleri tamlamanın parçası olduğu için korunur: "derleme yöntemi")
_CASE = sorted("""
larda lerde lardan lerden lara lere ları leri nda nde ndan nden na ne nı ni nu nü yı yi yu yü ya ye
da de ta te dan den tan ten ın in un ün nın nin nun nün yla yle ıyla iyle uyla üyle
""".split(), key=len, reverse=True)


# Tamlamanın son kelimesinde iyelik eki (-ı/-i/-sı/-ları) tamlamanın parçasıdır ("zemin etkileri"); yalnızca
# iyelikten SONRA gelen hâl ekleri atılır — bunlar araya "n" alır: etkileri-nin, periyodu-nun, oranları-nda.
_CASE_COMPOUND = sorted("nın nin nun nün nda nde ndan nden na ne nı ni nu nü yla yle".split(), key=len, reverse=True)


def strip_case(word: str, compound: bool = False) -> str:
    """Son kelimeden bir hâl ekini at; kalan biçim derlemde yeterince sık geçiyorsa (doğrulama) kabul et.
    Tek kelimede 'ları/leri' iyelik de olabileceğinden 'lar/ler' bırakılır; tamlamada (compound) iyelik korunur."""
    if VOCAB is None or not word.isalpha() or word.isupper():
        return word
    low = tr_lower(word).translate(_CIRC)
    if compound:
        for suf in _CASE_COMPOUND:
            # ekten önce ünlü olmalı (iyelik ekinin ünlüsü): periyodu+nun, etkileri+nin
            if low.endswith(suf) and len(low) - len(suf) >= 3 and low[-len(suf) - 1] in _VOWELS:
                base = low[: -len(suf)]
                if VOCAB.get(base, 0) >= 3:
                    return word[: len(base)]
        return _strip_sure_case(word)
    for suf in _CASE:
        if low.endswith(suf) and len(low) - len(suf) >= 3:
            base = low[: -len(suf)]
            if suf in ("ları", "leri"):
                base = low[:-1]  # araştırmaları → araştırmalar
            if VOCAB.get(base, 0) >= 5:
                return word[: len(base)] if word[:1].isupper() else base
    return _strip_sure_case(word)


_SURE_CASE = re.compile(r"(?:(?<=ları)|(?<=leri))(?:nın|nin|nda|nde|ndan|nden|na|ne|nı|ni)$"      # atasözleri-nin
                        r"|(?:(?<=lar)|(?<=ler))(?:da|de|dan|den|ın|in|a|e)$")                     # türküler-de


def _strip_sure_case(word: str) -> str:
    """Derlemde az geçen kelimelerde de kesin olan hâl ekleri: çoğul ekinden sonra gelenler ve "koca-nın" türü."""
    low = tr_lower(word)
    m = _SURE_CASE.search(low)
    if m and m.start() >= 5:
        return word[: m.start()]
    if re.search(r"[aeıioöuü]n[ıiuü]n$", low) and len(low) >= 7:
        from govde import root
        if root(low) == low[:-3]:
            return word[:-3]
    return word


_LABEL_RE = re.compile(r"\b([A-ZÇĞİÖŞÜ]{1,4})-?(\d{1,2})\b")


def group_labels(text: str) -> set[str]:
    """Deney grubu / örnek adları: aynı harf önekiyle en az iki farklı numara geçiyorsa (SO1, SO2; K1, K2, K3)
    bunlar etiket sayılır. CO2, H2O gibi formüller tek numarayla geçtiği için etkilenmez."""
    nums = defaultdict(set)
    for m in _LABEL_RE.finditer(text):
        nums[m.group(1)].add(m.group(2))
    return {tr_lower(m.group(1) + m.group(2)) for m in _LABEL_RE.finditer(text) if len(nums[m.group(1)]) >= 2}


def build_vocab(texts) -> Counter:
    v = Counter()
    for t in texts:
        v.update(tr_lower(w).translate(_CIRC) for w, _, _ in tokenize(t) if w.isalpha())
    return v


def phrase_key(words) -> tuple:
    return tuple(stem(w) for w in words)


def keyword_key(kw: str) -> tuple:
    return phrase_key([t for t, _, _ in _merge_hyphens(tokenize(kw)) if any(c.isalnum() for c in t)])


_EN_WORD = re.compile(r"(tion|sion|ing|ure|ures|ness|ment|ments|ity|ies|ics|ous|ive|ed|ers|ship|ism|ance|ence|th|sh|w|q|x)$"
                      r"|^(the|of|and|for|in|on|with)$")


def _looks_english(kw: str) -> bool:
    """Yalnızca ASCII harfli ve kelimelerinden biri İngilizce yapıda (-tion, -ing, -ures, of, and ...)."""
    if not kw.isascii() or re.search(r"[çğıöşüÇĞİÖŞÜ]", kw):
        return False
    words = re.findall(r"[A-Za-z]+", kw.lower())
    return any(_EN_WORD.search(w) for w in words) or any(w in ("the", "of", "and", "for", "with") for w in words)


def clean_keywords(doc) -> list[str]:
    """Yazarın Türkçe anahtar kelimeleri: İngilizce kopyalar ve tekrarlar çıkarılır.
    (Bazı yazarlar Türkçe listeye İngilizce karşılıkları da koymuştur: 'Erosion', 'Pastures'.)"""
    en = {tr_lower(k) for k in getattr(doc, "keywords_en", [])}
    low_text = tr_lower(doc.title + " " + doc.text)
    out, seen = [], set()
    for k in doc.keywords:
        lk = tr_lower(k)
        if lk not in low_text and (lk in en or _looks_english(k)):
            continue
        key = keyword_key(k)
        if key and key not in seen:
            seen.add(key)
            out.append(k)
    return out


# ----------------------------------------------------------------------------- aday üretme
def _merge_special(toks):
    """Kesme işaretli Arapça adlar ve rakamla başlayan terimler tek kelimedir: Kur'an, Dârü'l-fünûn, 3D, 5G."""
    out, i = [], 0
    while i < len(toks):
        t, b, e = toks[i]
        nxt = toks[i + 1:i + 4]
        adj = lambda j: i + j < len(toks) and toks[i + j][1] == toks[i + j - 1][2]
        if len(nxt) >= 2 and nxt[0][0] in "'’" and adj(1) and adj(2):
            w = tr_lower(nxt[1][0])
            if (tr_lower(t) == "kur" and w.startswith(("an", "ân"))) or \
                    (w in ("l", "n", "r", "s", "ş", "d", "t", "z") and len(nxt) == 3 and nxt[2][0] == "-" and adj(3)):
                suf = "an" if tr_lower(t) == "kur" else nxt[1][0]
                out.append((t + "'" + suf, b, nxt[1][2]))
                i += 3
                continue
        if t.isdigit() and len(t) <= 2 and nxt and adj(1) and nxt[0][0].isalpha() and nxt[0][0].isupper() and len(nxt[0][0]) <= 2:
            out.append((t + nxt[0][0], b, nxt[0][2]))
            i += 2
            continue
        out.append((t, b, e))
        i += 1
    return out


def _merge_hyphens(toks):
    """'data - centric' gibi boşluksuz tire ile ayrılmış parçaları tek kelime yap (CNN-LSTM, Ti-6Al-4V)."""
    toks = _merge_special(toks)
    out = []
    for t in toks:
        if out and (t[0] == "-" or out[-1][0].endswith("-")) and out[-1][2] == t[1]:
            p = out.pop()
            out.append((p[0] + t[0], p[1], t[2]))
        else:
            out.append(t)
    return out


def _ok_word(w: str) -> bool:
    lw = tr_lower(w)
    return (any(c.isalpha() for c in w) and (lw not in STOP or lw in SOFT_STOP) and len(w) >= 2
            and not w.startswith("-") and not w.endswith("-"))


def _first_letter(w: str) -> bool:
    """"Z kuşağı", "C vitamini": tek büyük harf ifadenin yalnızca ilk kelimesi olabilir."""
    return len(w) == 1 and w.isalpha() and w.isupper()


@dataclass
class Candidate:
    key: tuple
    surfaces: Counter = field(default_factory=Counter)
    tf: int = 0
    first_pos: float = 1.0
    last_pos: float = 0.0
    in_title: bool = False
    first_sent: int = 99
    sents: set = field(default_factory=set)
    occ: list = field(default_factory=list)  # (başlıkta_mı, başlangıç, bitiş) karakter ofsetleri

    body_surfaces: Counter = field(default_factory=Counter)  # yalnızca özet metnindeki biçimler
    capwords: set = field(default_factory=set)

    @property
    def surface(self) -> str:
        # öznitelikler ve gömme için: en sık biçim; eşitlikte en kısa (en az ekli) biçim
        return min(self.surfaces.items(), key=lambda x: (-x[1], len(x[0])))[0]

    def display(self, kw_surface: dict | None = None) -> str:
        """Gösterim biçimi (sözlük biçimi):
        1) ifade derlemde anahtar kelime olarak geçmişse yazarların en sık kullandığı yazım ("yapay sinir ağları");
        2) değilse özetteki en kısa biçim, son kelimesindeki hâl eki derlem sözlüğüyle doğrulanarak atılır
           ("bilimsel araştırmalarda" → "bilimsel araştırmalar", "yöntemlerini" → "yöntemleri").
        Büyük harf: kısaltmalar (CNN) ve cümle ortasında da büyük yazılan özel adlar (DergiPark) korunur."""
        pool = self.body_surfaces or self.surfaces
        orig = min(pool.items(), key=lambda x: (len(x[0]), -x[1]))[0].split()  # metindeki yazım (büyük harf bilgisi)
        # yazar yazımı, metindeki biçimle uyumluysa kullanılır: her kelime çifti birbirinin başı olmalı
        # ("koyun sütü" ~ "koyunlarının sütü", "süt yağı" ~ "sütünde yağ" kabul;
        #  yazar listesindeki "periyod" ~ metindeki "periyotları" ret)
        def _compat(a, s):
            a, s = tr_lower(a), tr_lower(s)
            return s.startswith(a) or a.startswith(s)
        author = kw_surface.get(self.key) if kw_surface else None
        if author and len(author.split()) == len(orig) and any(
                all(_compat(a, s) for a, s in zip(author.split(), form.split())) for form in pool):
            words = author.split()
        else:
            words = orig[:-1] + [strip_case(orig[-1], compound=len(orig) > 1)]
        shouting = len(orig) > 1 and all(w.isupper() for w in orig if any(c.isalpha() for c in w))
        out = []
        for w, o in zip(words, orig):
            keep = not shouting and ((o.isupper() and len(o) <= 6) or o in self.capwords
                                     or any(ch.isupper() for ch in o[1:]))
            if not keep:
                out.append(tr_lower(w))
            elif o.isupper() and len(o) > 1:
                out.append(o)           # kısaltma metindeki gibi kalır (DHMİ)
            elif tr_lower(w) == tr_lower(o) or w.isupper() or any(ch.isupper() for ch in w[1:]):
                out.append(o if tr_lower(w) == tr_lower(o) else w)
            else:
                lw = tr_lower(w)
                out.append(("İ" if lw[0] == "i" else "I" if lw[0] == "ı" else lw[0].upper()) + lw[1:])
        return " ".join(out)

    @property
    def n(self) -> int:
        return len(self.key)


def extract_candidates(text: str, title: str = "", max_n: int = 4) -> dict[tuple, Candidate]:
    parts = ([(True, 0, title)] if title.strip() else []) + [(False, o, s) for o, s in split_sentences(text)]
    total = max(1, sum(len(tokenize(s)) for _, _, s in parts))
    cands: dict[tuple, Candidate] = {}
    pos = 0
    for si, (is_title, off, sent) in enumerate(parts):
        toks = _merge_hyphens(tokenize(sent))
        words = [t for t, _, _ in toks]
        for i in range(len(words)):
            # kesme işaretinden sonraki ek ('un, 'da) aday başlatamaz
            if i > 0 and words[i - 1] in ("'", "’"):
                continue
            broken = False
            for n in range(1, (6 if KNOWN else max_n) + 1):
                if i + n > len(words):
                    break
                seg = words[i:i + n]
                if not any(c.isalnum() for c in seg[-1]):
                    break
                if not _ok_word(seg[-1]) and not (n == 1 and _first_letter(seg[0]) and not (i and words[i - 1][-1:] in "0123456789°%")):
                    broken = True
                if broken or n > max_n:      # içinde "ve" olan / uzun ifade: yalnız yazarların kullandığı biliniyorsa
                    if n < 3 or not _ok_word(seg[0]) or phrase_key(seg) not in KNOWN:
                        continue
                elif n == 1 and (_first_letter(seg[0]) or tr_lower(seg[0]) in SOFT_STOP):
                    continue
                elif all(tr_lower(w) in SOFT_STOP for w in seg):
                    continue
                if VERB_END.search(tr_lower(seg[-1])):
                    continue
                if all(w.replace(",", "").replace(".", "").isdigit() for w in seg):
                    continue
                key = phrase_key(seg)
                c = cands.get(key)
                if c is None:
                    c = cands[key] = Candidate(key)
                c.surfaces[" ".join(seg)] += 1
                if not is_title:
                    c.body_surfaces[" ".join(seg)] += 1
                    # cümle ortasında büyük harfle yazılan kelimeler özel addır (DergiPark, Türkiye, Google Scholar)
                    c.capwords.update(w for j, w in enumerate(seg) if i + j > 0 and w[:1].isupper())
                c.tf += 1
                rel = (pos + i) / total
                c.first_pos = min(c.first_pos, rel)
                c.last_pos = max(c.last_pos, rel)
                c.in_title |= is_title
                c.first_sent = min(c.first_sent, si)
                c.sents.add(si)
                c.occ.append((is_title, off + toks[i][1], off + toks[i + n - 1][2]))
        pos += len(words)
    return cands


# ----------------------------------------------------------------------------- derlem istatistikleri
class CorpusStats:
    """IDF ve 'anahtar kelime olma eğilimi' (keyphraseness) — eğitim dergilerindeki makalelerden."""

    def __init__(self):
        self.N = 0
        self.df: Counter = Counter()
        self.kw: Counter = Counter()
        self.vocab: Counter = Counter()

    def fit(self, docs) -> "CorpusStats":
        docs = list(docs)
        self.vocab = build_vocab(d.title + " " + d.text for d in docs)
        set_vocab(self.vocab)
        for d in docs:
            self.N += 1
            self.df.update(extract_candidates(d.text, d.title).keys())
            self.kw.update({keyword_key(k) for k in d.keywords})
        self.fit_surfaces(docs)
        return self

    def fit_surfaces(self, docs) -> "CorpusStats":
        """Her anahtar kelime için yazarların en sık kullandığı yazım ("Yapay Sinir Ağları") — gösterim için."""
        forms: dict[tuple, Counter] = defaultdict(Counter)
        for d in docs:
            for k in d.keywords:
                forms[keyword_key(k)][k.strip(" .;,:")] += 1
        self.kw_surface = {key: c.most_common(1)[0][0] for key, c in forms.items() if key}
        # İngilizce anahtar kelimelerdeki kelimeler (önerilerden İngilizceyi ayıklamak için)
        self.en_words = {tr_lower(w) for d in docs for k in getattr(d, "keywords_en", []) for w in k.split()
                         if w.isascii() and w.isalpha() and len(w) > 2}
        return self

    def known_phrases(self, min_kw: int = 3) -> set:
        hard = {stem(w) for w in STOP - SOFT_STOP}
        return {k for k, n in self.kw.items() if n >= min_kw and 3 <= len(k) <= 6 and (len(k) > 4 or any(w in hard for w in k))}

    def __setstate__(self, state):
        # dosyadan yüklenince kök bulucunun derlem sözlüğünü etkinleştir
        self.__dict__.update(state)
        set_vocab(self.vocab)
        KNOWN.clear()
        KNOWN.update(getattr(self, "known", ()))

    def prune(self, min_df: int = 2) -> "CorpusStats":
        """Belleği ve dosya boyutunu küçült: tek makalede geçen ifadeleri at (IDF'leri zaten en yüksektir)."""
        self.df = Counter({k: v for k, v in self.df.items() if v >= min_df or k in self.kw})
        self.vocab = Counter({k: v for k, v in self.vocab.items() if v >= 3})
        return self

    def idf(self, key) -> float:
        return math.log((self.N + 1) / (self.df.get(key, 0) + 1)) + 1

    def keyphraseness(self, key) -> float:
        return self.kw.get(key, 0) / (self.df.get(key, 0) + 2)


# ----------------------------------------------------------------------------- öznitelikler
FEATURES = ["tf", "log_tf", "idf", "tfidf", "first_pos", "spread", "in_title", "first_sent", "n_sents",
            "n_words", "n_chars", "is_acronym", "is_capital", "kw_count", "keyphraseness", "log_df",
            "sub_tf", "super_tf", "emb_sim", "emb_rank", "type_S", "type_G", "type_M"]


def doc_features(cands: dict, stats: CorpusStats, emb_sims: dict | None = None, typer=None) -> tuple[list, list]:
    keys = list(cands)
    tfs = {k: cands[k].tf for k in keys}
    # sub_tf: adayın içerdiği daha kısa adayların en yüksek sıklığı; super_tf: adayı içeren daha uzun adayların
    sub_tf, super_tf = defaultdict(int), defaultdict(int)
    for k in keys:
        for i in range(len(k)):
            for j in range(i + 1, len(k) + 1):
                part = k[i:j]
                if part != k and part in tfs:
                    sub_tf[k] = max(sub_tf[k], tfs[part])
                    super_tf[part] = max(super_tf[part], tfs[k])
    ranked_emb = {}
    if emb_sims:
        for r, k in enumerate(sorted(emb_sims, key=lambda k: -emb_sims[k])):
            ranked_emb[k] = r
    rows = []
    for k in keys:
        c = cands[k]
        s = c.surface
        idf = stats.idf(k)
        sub, sup = sub_tf[k], super_tf[k]
        typ = typer.type_of(s)[0] if typer is not None else "Diğer"
        rows.append([
            c.tf, math.log1p(c.tf), idf, c.tf * idf, c.first_pos, c.last_pos - c.first_pos, float(c.in_title),
            c.first_sent, len(c.sents), c.n, len(s), float(s.isupper() and len(s) > 1),
            float(s[:1].isupper()), stats.kw.get(k, 0), stats.keyphraseness(k), math.log1p(stats.df.get(k, 0)),
            sub, sup,
            emb_sims.get(k, float("nan")) if emb_sims else float("nan"),
            ranked_emb.get(k, float("nan")) if emb_sims else float("nan"),
            float(typ == "Süreç"), float(typ == "Görev"), float(typ == "Malzeme"),
        ])
    return keys, rows


def prescore(cands: dict, stats: CorpusStats) -> dict:
    """Ön eleme puanı: TF-IDF × (1 + anahtar kelime olma eğilimi) (+ başlık bonusu)."""
    return {k: c.tf * stats.idf(k) * (1 + 5 * stats.keyphraseness(k)) * (1.5 if c.in_title else 1.0)
            for k, c in cands.items()}


def partial_match(a: tuple, b: tuple) -> bool:
    """Kısmi eşleşme: biri diğerinin içinde ardışık olarak geçiyor ("kaynakta ikili" ⊂ "kaynakta ikili ayırma");
    kısa ifade uzun olanın en az yarısını kapsamalı (4 kelimelik öneri ⊃ 1 kelime sayılmaz)."""
    if not a or not b:
        return False
    if a == b:
        return True
    small, big = (a, b) if len(a) < len(b) else (b, a)
    n = len(small)
    if 2 * n < len(big):
        return False
    return any(big[i:i + n] == small for i in range(len(big) - n + 1))


def prf_partial_at_k(pred_keys, gold_keys, k):
    """Kesinlik: ilk k önerinin kaçı bir yazar kelimesiyle kısmen eşleşiyor; duyarlılık: yazar kelimelerinin kaçı
    ilk k öneriden biriyle kısmen eşleşiyor (bkz. partial_match)."""
    p = list(pred_keys)[:k]
    P = sum(any(partial_match(x, g) for g in gold_keys) for x in p) / k
    R = sum(any(partial_match(x, g) for x in p) for g in gold_keys) / len(gold_keys) if gold_keys else 0
    return P, R, (2 * P * R / (P + R) if P + R else 0)


def select_top(keys_scores, k: int = 10) -> list:
    """Puana göre sırala; daha üstte seçilmiş bir adayın parçası olan (ya da onu içeren) adayı atla."""
    out = []
    for key, _ in sorted(keys_scores, key=lambda x: -x[1]):
        if any(_contains(o, key) or _contains(key, o) for o in out):
            continue
        out.append(key)
        if len(out) == k:
            break
    return out


def _contains(big: tuple, small: tuple) -> bool:
    n = len(small)
    return n < len(big) and any(big[i:i + n] == small for i in range(len(big) - n + 1))


# ----------------------------------------------------------------------------- kullanım (arayüz / demo)
class KeywordExtractor:
    """Eğitilmiş sıralayıcıyla bir makalenin anahtar kelimelerini çıkarır.
    Gömme modeli yüklenemezse otomatik olarak gömmesiz sıralayıcıya geçer."""

    def __init__(self, models_dir, typer=None, use_embeddings: bool = True):
        import pickle
        with open(models_dir / "anahtar_istatistik.pkl", "rb") as f:
            self.stats: CorpusStats = pickle.load(f)
        with open(models_dir / "anahtar_siralayici.pkl", "rb") as f:
            m = pickle.load(f)
        self.pool = m["pool"]
        self.typer = typer
        self.embedder = None
        self.absent: AbsentSuggester | None = None
        self.ranker = m["ranker_no_emb"]
        self._emb_files = (m["ranker"], models_dir / "anahtar_metin_disi.pkl")
        if use_embeddings:
            self.load_embeddings()

    def load_embeddings(self) -> bool:
        """Ek öneriler için gömme modelini yükler (ilk seferde ~1 GB indirir); arka planda çağrılabilir.
        Olmazsa uygulama ek önerisiz çalışmayı sürdürür."""
        import pickle
        ranker, path = self._emb_files
        try:
            embedder, absent = Embedder(), None
            if path.exists():
                with open(path, "rb") as f:
                    absent = pickle.load(f)
        except Exception as exc:
            print("Ek öneri modeli yüklenemedi (internet yok ya da indirme yarıda kaldı). Anahtar kelime bulma bundan"
                  " etkilenmez; yalnız 'Ek öneriler' gösterilmez. Ayrıntı:", str(exc).splitlines()[0][:200], flush=True)
            return False
        self.absent, self.ranker, self.embedder = absent, ranker, embedder   # hepsi hazır olunca devreye girer
        return True

    def is_english(self, phrase: str) -> bool:
        """İngilizce ifade mi? İçindeki bir kelime hem İngilizce biçimliyse (-tion, -ing, -ment…) hem yazarların
        İngilizce listelerinde geçiyor hem de Türkçe özetlerde nadirse ("deep learning", "selection").
        Yalnızca listede geçmesi yetmez: o listelere "nitrifikasyon", "silo", "ergonomi" gibi Türkçe kelimeler de
        karışmış; eski kural bunları eliyor ve F1@5'i yaklaşık 0,01 düşürüyordu. Kısaltmalar (GIS, CNN) etkilenmez."""
        en = getattr(self.stats, "en_words", None)
        vocab = self.stats.vocab
        for w in phrase.split():
            lw = tr_lower(w)
            if w.isupper() or not lw.isalpha() or not lw.isascii():
                continue
            if _looks_english(w) and (not en or (lw in en and vocab.get(lw, 0) < 50)):
                return True
        return False

    def _rank(self, cands: dict, text: str, title: str, pool_size: int | None = None, feat_cands: dict | None = None,
              detail: dict | None = None):
        """Adayları öğrenen sıralayıcıyla puanlar → ({anahtar: olasılık}, sims, belge vektörü).
        feat_cands: öznitelikler için kullanılacak (ölçeklenmiş) aday nesneleri; yoksa cands.
        detail: verilirse {anahtar: öznitelik satırı} ve None → ortanca satır yazılır (açıklama için, bkz. _why)."""
        import numpy as np
        fc = feat_cands or cands
        ps = prescore(fc, self.stats)
        pool = [key for key, _ in sorted(ps.items(), key=lambda x: -x[1])[: pool_size or self.pool]]
        sims, doc_vec = None, None
        if self.embedder is not None:
            doc_vec = self.embedder.encode_docs([(title + ". " if title else "") + text])[0]
            if any(f.startswith("emb") for f in self.ranker[1]):
                sims = dict(zip(pool, self.embedder.sims("", [cands[x].surface for x in pool], doc_vec=doc_vec)))
        keys, X = doc_features({x: fc[x] for x in pool}, self.stats, sims, self.typer)
        clf, feats = self.ranker
        idx = [FEATURES.index(f) for f in feats]
        M = np.array([[r[i] for i in idx] for r in X], dtype=float)
        p = clf.predict_proba(M)[:, 1]
        if detail is not None:
            for key, row in zip(keys, M):
                detail.setdefault(key, row)
            detail.setdefault(None, np.median(M, axis=0))
        # gösterim filtreleri: edatla başlayan/biten ifadeler ("metodolojisi üzerine"), deney grubu adları
        # ("SO1 grubu", "SO2") ve İngilizce ifadeler önerilmez
        labels = group_labels(title + " " + text)
        score = {key: float(v) for key, v in zip(keys, p)
                 if tr_lower(cands[key].surface.split()[0]) not in POSTPOSITIONS
                 and tr_lower(cands[key].surface.split()[-1]) not in POSTPOSITIONS
                 and not any(w in labels for w in key)
                 and not _UNFINISHED_VERB.search(tr_lower(cands[key].surface))
                 and not self.is_english(cands[key].surface)}
        return score, sims, doc_vec

    WHY_GROUPS = {"title": ("in_title",),
                  "freq": ("tf", "log_tf", "tfidf", "spread", "n_sents", "sub_tf", "super_tf"),
                  "corpus": ("idf", "kw_count", "keyphraseness", "log_df"),
                  "place": ("first_pos", "first_sent")}

    def _why(self, items: list, detail: dict) -> list[dict]:
        """Önerilerin gerekçesi. items: [(anahtar, aile, gövdedeki geçiş sayısı)].
        effect: sıralayıcının puanına gerçek katkı — o bilgi grubu metindeki sıradan (ortanca) bir adayınkiyle
        değiştirildiğinde log-olasılık oranı ne kadar düşüyor. Tahminî bir hikâye değil, modele sorularak bulunur."""
        import numpy as np
        clf, feats = self.ranker
        groups = [(g, [feats.index(f) for f in fs if f in feats]) for g, fs in self.WHY_GROUPS.items()]
        rows, at = [], []
        for n, (key, group, _) in enumerate(items):
            row = next((detail[x] for x in (key, *group) if x in detail), None)
            if row is None:
                continue
            rows.append(row)
            at.append((n, None))
            for g, ix in groups:
                alt = row.copy()
                alt[ix] = detail[None][ix]
                rows.append(alt)
                at.append((n, g))
        out = [{"kw_count": max((self.stats.kw.get(x, 0) for x in (key, *group)), default=0), "n_docs": self.stats.N,
                "effect": {}} for key, group, _ in items]
        if rows:
            p = np.clip(clf.predict_proba(np.array(rows))[:, 1], 1e-6, 1 - 1e-6)
            lo, base = np.log(p / (1 - p)), 0.0
            for (n, g), v in zip(at, lo):
                if g is None:
                    base = v
                else:
                    out[n]["effect"][g] = round(float(base - v), 2)
        for w, (_, _, body_tf) in zip(out, items):
            if body_tf is not None:
                w["body_tf"] = body_tf
                w["effect"]["body"] = round(math.log(1 + self.BODY_TF_W * math.log1p(body_tf)), 2)
        return out

    COMPLETE_MIN = 0.8   # derlemde ifadenin ucu en az bu oranda aynı kelimeyle sürüyorsa tamamlanır

    def _complete(self, key: tuple, cands: dict) -> tuple:
        """Yarım kalmış ifadeyi tamamlar: "tarımsal katma" → "tarımsal katma değer".
        Koşullar: metinde HER geçişinde aynı kelime izliyor (ya da önüne geliyor) VE derlemde de ifadenin ucu
        genellikle o kelimeyle birlikte kullanılıyor. ("termal konfor" → "termal konfor şartları" olmaz.)"""
        df = self.stats.df
        while len(key) < 4:
            n, tf = len(key), cands[key].tf
            found = None
            for e, c in cands.items():
                if len(e) != n + 1 or c.tf < tf:
                    continue
                if e[:n] == key:
                    pairs = [(key[i:], e[i:]) for i in range(n)]
                elif e[1:] == key:
                    pairs = [(key[:i], e[: i + 1]) for i in range(1, n + 1)]
                else:
                    continue
                if any(df.get(a, 0) >= 5 and df.get(b, 0) >= self.COMPLETE_MIN * df[a] for a, b in pairs):
                    found = e
                    break
            if found is None:
                break
            key = found
        return key

    DROP_CLIPPED = True

    @staticmethod
    def _clipped(occ: list, taken: list) -> bool:
        """Her geçişi, seçilmiş bir ifadenin ortasından başlıyor ya da ortasında bitiyorsa kırpık parçadır:
        "insan fiilleri" seçiliyken "fiilleri konusu". İç içe ifadeler (biri diğerinin tamamını içeren) sayılmaz."""
        def cut(t, a, b):
            return any(t == t2 and (a2 < a < b2 < b or a < a2 < b < b2) for t2, a2, b2 in taken)
        return bool(taken) and all(cut(*o) for o in occ)

    NESTED_MIN = 0.2   # iç içe iki ifade ("etik" / "etik öznellik") ikisi de güçlüyse kalır; zayıf olan bu oranın altındaysa elenir

    def _choose(self, cands: dict, score: dict, k: int) -> list[tuple]:
        """En yüksek puanlı k ifade → [(anahtar, birleşik aday, aile anahtarları)].
        Aynı kelimenin çekimleri (deyim, deyimler, deyimlerin) tek öneride birleşir: sırayı en yüksek puanlı biçim,
        gösterimi en yalın biçim belirler; geçiş sayıları toplanır. İç içe ifadelerden yalnızca ilki kalır."""
        import dataclasses
        from govde import root_key
        fam: dict[tuple, list] = defaultdict(list)
        roots = {key: root_key(cands[key].surface) or key for key in score}
        for key in score:
            fam[roots[key]].append(key)
        out, used, shown, taken = [], [], set(), []
        for key in sorted(score, key=lambda x: -score[x]):
            group = fam[roots[key]]
            full = self._complete(key, cands)
            if full != key:
                rk = root_key(cands[full].surface) or full
                group = [full] + [x for x in fam.get(rk, []) if x != full]
            else:
                rk = roots[key]
            if any(rk == u or full == o or (score[key] < self.NESTED_MIN * sc_o and (
                    _contains(u, rk) or _contains(rk, u) or _contains(o, full) or _contains(full, o)))
                   for u, o, sc_o in used):
                continue
            if self.DROP_CLIPPED and self._clipped([o for x in group for o in cands[x].occ], taken):
                continue
            rep = min(group, key=lambda x: (len(cands[x].surface), -score.get(x, 0)))
            members = [cands[x] for x in group]
            merged = dataclasses.replace(
                cands[rep], tf=sum(m.tf for m in members), in_title=any(m.in_title for m in members),
                occ=sorted({o for m in members for o in m.occ}))
            name = root_key(merged.display(getattr(self.stats, "kw_surface", None)))
            if name in shown:      # anahtarları farklı ama ekranda aynı görünecek ("türküler" / "Türküler")
                continue
            shown.add(name)
            out.append((rep, merged, group, score[key]))
            used.append((rk, full, score[key]))
            taken += merged.occ
            if len(out) == k:
                break
        return out

    def extract(self, text: str, title: str = "", k: int = 10, k_absent: int = 5) -> dict:
        """{'present': metinde geçen anahtar kelimeler, 'absent': metinde geçmeyen öneriler}"""
        cands = extract_candidates(text, title)
        if not cands:
            return {"present": [], "absent": []}
        detail: dict = {}
        score, sims, doc_vec = self._rank(cands, text, title, detail=detail)
        out, chosen = [], self._choose(cands, score, k)
        why = self._why([(max(g, key=lambda x: score.get(x, 0)), g, None) for _, _, g, _ in chosen], detail)
        for (key, c, _, sc), w in zip(chosen, why):
            typ = self.typer.type_of(c.surface)[0] if self.typer is not None else "Diğer"
            out.append({"keyword": c.display(getattr(self.stats, "kw_surface", None)), "score": round(float(sc), 4), "type": typ, "tf": c.tf,
                        "in_title": c.in_title, "similarity": round(float(sims[key]), 3) if sims and key in sims else None,
                        "key": list(key), "why": w,
                        "spans": [{"start": s, "end": e} for t, s, e in c.occ if not t]})
        absent = []
        if self.absent is not None and doc_vec is not None and k_absent > 0:
            sugg = [s for s in self.absent.suggest(doc_vec, cands, self.stats, k_absent + 10)
                    if not self.is_english(self.stats.kw_surface[s[0]])][:k_absent]
            for key, sc, sim in sugg:
                surf = tr_lower(self.stats.kw_surface[key]) if not self.stats.kw_surface[key].isupper() else self.stats.kw_surface[key]
                absent.append({"keyword": surf, "score": round(sc, 4), "similarity": round(sim, 3),
                               "kw_count": self.stats.kw.get(key, 0), "key": list(key)})
        present, absent = self._promote_in_text(out, absent, text, title, k)
        return {"present": present, "absent": absent}

    ABSENT_MIN = 0.05   # bundan emin olunmayan ek öneri gösterilmez (konu dışı öneriler: tarih makalesine "3b baskı")

    def _promote_in_text(self, present, absent, text, title, k, zone=None, ranges=None):
        """"Metinde geçmeyen" önerilerden, aslında başka bir çekimle metinde geçenleri ayıklar
        (ör. metinde "biyoreaktörde" ve "biyoreaktörün" var, öneri "biyoreaktör").
        Başlık/özette geçen ve ana listedeki hiçbir ifadeyle çakışmayanlar ilk 10'un sonuna alınır: dev kümesinde bunların
        %32'si, 10. sıradaki önerinin ise %1,6'sı doğru. Çakışanlar ek önerilerde kalır, in_text ile işaretlenir.
        İlk 10'un sonuna konur ki 5 / 10 / 15'lik listeler birbirinin başlangıcı olsun.
        zone: metnin özet aralığı (tam makale); None = metnin tamamı."""
        from govde import occurrences, root_key, rooted_tokens
        absent = [a for a in absent if a["score"] >= self.ABSENT_MIN]
        if not absent:
            return present, absent
        toks, head = rooted_tokens(text), rooted_tokens(title)
        taken = [root_key(x["keyword"]) for x in present[:10]]
        moved, rest = [], []
        for a in absent:
            rk = root_key(a["keyword"])
            spans = [{"start": x, "end": y} for x, y in occurrences(a["keyword"], toks)]
            in_title = bool(occurrences(a["keyword"], head))
            a["in_text"] = bool(spans) or in_title
            in_abs = in_title or any(zone is None or zone[0] <= x["start"] < zone[1] for x in spans)
            if k < 10 or not in_abs or any(_contains(u, rk) or _contains(rk, u) or u == rk for u in taken):
                rest.append(a)
                continue
            taken.append(rk)
            row = {"keyword": a["keyword"], "type": self.typer.type_of(a["keyword"])[0] if self.typer is not None else "Diğer",
                   "tf": len(spans) + in_title, "in_title": in_title, "similarity": a["similarity"], "key": a["key"], "spans": spans,
                   "why": {"kw_count": a["kw_count"], "n_docs": self.stats.N, "effect": {}, "similar": True}}
            if ranges is not None:
                row["sections"] = list(dict.fromkeys(sec.name for x in spans for b, e, sec in ranges if b <= x["start"] < e))
                row["in_abstract"] = True
            moved.append(row)
        if moved:
            cut = min(len(present), 10 - len(moved))
            for row in moved:
                row["score"] = present[cut - 1]["score"] if cut else 0.0
            new = [root_key(x["keyword"]) for x in moved]
            tail = [x for x in present[cut:] if not any(rk == u or _contains(u, rk) or _contains(rk, u)
                                                        for rk in [root_key(x["keyword"])] for u in new)]
            present = (present[:cut] + moved + tail)[:k]
        return present, rest


    # ------------------------------------------------------------------ tam makale
    FULL_POOL = 50
    ARTICLE_POOL = 400      # tam makalede özetin bütün adayları puanlanır: özette bir kez geçen ifadeyi gövde öne çıkarabilir
    # tam metin puanlaması (özet sıralayıcısının puanı × gövde kanıtı)
    # ağırlıklar ayrı bir 20 PDF'lik kümede seçildi, başka 20 PDF'te test edildi (src/tam_metin_ayarla.py)
    BODY_TF_W = 0.5         # gövdedeki geçiş sayısının etkisi: × (1 + w·log(1+tf))
    BODY_SEC_W = 0.0        # geçtiği gövde bölümü sayısının etkisi: × (1 + w·min(bölüm, 4))
    BODY_ONLY_MIN_TF, BODY_ONLY_MIN_SEC, BODY_ONLY_W = 4, 1, 0.25   # özette olmayan ifade için eşikler

    def extract_article(self, art, k: int = 10, k_absent: int = 5) -> dict:
        """Tam makale (tam_metin.Article) için anahtar kelimeler.

        Özet bulunduysa: temel puan, özet modundaki (özetlerle eğitilmiş, ölçülmüş) sıralayıcının puanıdır;
        tam metin bu puanı yeniden sıralamak için kullanılır — ifade gövdede ne kadar sık ve kaç farklı
        bölümde geçiyor. Özette hiç geçmeyen bir ifade ancak gövdede sık (≥4) ve en az 3 bölümde geçiyorsa,
        düşürülmüş puanla listeye girebilir. Böylece tek bir dipnotta, tabloda ya da kaynakta geçen ama derlemde
        sık anahtar kelime olan ifadeler (ör. bir dergi adındaki "Sosyal Bilimler") öne çıkamaz.
        Özet yoksa: tam metin adayları, sıklıkları özet ölçeğine indirgenerek doğrudan sıralayıcıya verilir."""
        abs_text = art.abstract()
        if abs_text and len(tokenize(abs_text)) >= 40:
            return self._article_anchored(art, k, k_absent)
        return self._article_scaled(art, k, k_absent)

    def _article_ranges(self, art):
        ranges, pos = [], 0
        for s in art.sections:
            if not s.text:
                continue
            ranges.append((pos, pos + len(s.text), s))
            pos += len(s.text) + 2
        return ranges

    def _article_out(self, cands, score, info, k, detail, boosted=True):
        """boosted: puan gövdedeki geçiş sayısıyla çarpıldı mı (özete dayalı puanlama)"""
        out, chosen = [], self._choose(cands, score, k)
        tops = [max(g, key=lambda x: score.get(x, 0)) for _, _, g, _ in chosen]
        why = self._why([(t, g, info[t][2] if boosted else None) for t, (_, _, g, _) in zip(tops, chosen)], detail)
        for (key, c, group, sc), w in zip(chosen, why):
            names = list(dict.fromkeys(x for g in group for x in info[g][0]))
            in_abs = any(info[g][1] for g in group)
            typ = self.typer.type_of(c.surface)[0] if self.typer is not None else "Diğer"
            out.append({"keyword": c.display(getattr(self.stats, "kw_surface", None)),
                        "score": round(float(sc), 4), "type": typ, "tf": c.tf, "in_title": c.in_title,
                        "sections": names, "in_abstract": in_abs, "key": list(key), "why": w,
                        "spans": [{"start": s, "end": e} for t, s, e in c.occ if not t]})
        return out

    def _article_absent(self, cands, doc_vec, k_absent):
        absent = []
        if self.absent is not None and doc_vec is not None and k_absent > 0:
            sugg = [s for s in self.absent.suggest(doc_vec, cands, self.stats, k_absent + 10)
                    if not self.is_english(self.stats.kw_surface[s[0]])][:k_absent]
            for key, sc, sim in sugg:
                ks = self.stats.kw_surface[key]
                absent.append({"keyword": ks if ks.isupper() else tr_lower(ks), "score": round(sc, 4),
                               "similarity": round(sim, 3), "kw_count": self.stats.kw.get(key, 0), "key": list(key)})
        return absent

    def _article_info(self, art, cands, ranges):
        """aday → (geçtiği bölüm adları, başlık/özette mi, gövde geçiş sayısı, gövde bölüm sayısı)"""
        def sec_of(off):
            for a, b, s in ranges:
                if a <= off < b:
                    return s
            return None
        info = {}
        for key, c in cands.items():
            secs = [sec_of(o[1]) for o in c.occ if not o[0]]
            names = []
            for s in secs:
                if s and s.name not in names:
                    names.append(s.name)
            body_secs = [s for s in secs if s and s.kind != "abstract"]
            in_abs = c.in_title or any(s and s.kind == "abstract" for s in secs)
            info[key] = (names, in_abs, len(body_secs), len({id(s) for s in body_secs}))
        return info

    def _article_anchored(self, art, k, k_absent):
        import math
        body, title, abs_text = art.body, art.title, art.abstract()
        ranges = self._article_ranges(art)
        cands = extract_candidates(body, title)
        info = self._article_info(art, cands, ranges)
        # 1) özet modu: başlık + özet üzerinde sıralayıcı
        detail: dict = {}
        a_cands = extract_candidates(abs_text, title)
        a_score, _, doc_vec = self._rank(a_cands, abs_text, title, pool_size=self.ARTICLE_POOL, detail=detail)
        score = {}
        for key, p in a_score.items():
            if key not in cands:
                continue
            _, _, btf, nsec = info[key]
            score[key] = p * (1 + self.BODY_TF_W * math.log1p(btf)) * (1 + self.BODY_SEC_W * min(nsec, 4))
        # 2) özette olmayan ama makale boyunca tekrar eden ifadeler
        if self.BODY_ONLY_W > 0:
            full = self._article_scaled(art, self.FULL_POOL, 0, raw=True, cands=cands, info=info, detail=detail)
            for key, v in full.items():
                _, in_abs, btf, nsec = info[key]
                if key not in score and btf >= self.BODY_ONLY_MIN_TF and nsec >= self.BODY_ONLY_MIN_SEC:
                    score[key] = v * self.BODY_ONLY_W * (1 + self.BODY_TF_W * math.log1p(btf)) \
                                 * (1 + self.BODY_SEC_W * min(nsec, 4))
        zone = next(((a, b) for a, b, sec in ranges if sec.kind == "abstract"), (0, 0))
        present, absent = self._promote_in_text(self._article_out(cands, score, info, k, detail),
                                                self._article_absent(cands, doc_vec, k_absent), body, title, k, zone, ranges)
        return {"present": present,
                "absent": absent,
                "sections": [{"name": s.name, "kind": s.kind, "start": a, "end": b} for a, b, s in ranges]}

    def _article_scaled(self, art, k: int = 10, k_absent: int = 5, raw=False, cands=None, info=None, detail=None):
        """Özet yoksa: tam metin adaylarının sıklık/cümle öznitelikleri özet ölçeğine indirgenir
        (ölçek = özet uzunluğu / metin uzunluğu) ve sıralayıcıya verilir."""
        import dataclasses
        body, title = art.body, art.title
        ranges = self._article_ranges(art)
        if cands is None:
            cands = extract_candidates(body, title)
        if not cands:
            return {} if raw else {"present": [], "absent": [], "sections": []}
        if info is None:
            info = self._article_info(art, cands, ranges)
        n_tok = max(1, len(tokenize(body)))
        abs_text = art.abstract()
        n_abs = len(tokenize(abs_text)) if abs_text else 200
        scale = min(1.0, max(n_abs, 120) / n_tok)
        n_sent_abs = max(1, len(split_sentences(abs_text))) if abs_text else 8
        norm = {}
        for key, c in cands.items():
            n_sents = max(1, round(len(c.sents) * scale))
            norm[key] = dataclasses.replace(
                c, tf=max(1.0, c.tf * scale) if c.tf > 1 else 1.0,
                sents=set(range(n_sents)), first_sent=int(c.first_pos * n_sent_abs))
        ctx = abs_text or body[:2000]
        detail = {} if detail is None else detail
        p, _, doc_vec = self._rank(cands, ctx, title, pool_size=self.FULL_POOL, feat_cands=norm, detail=detail)
        if raw:
            return p
        score = {}
        for key, v in p.items():
            names, in_abs, btf, nsec = info[key]
            if not in_abs and btf < 2:
                continue   # tek geçiş (dipnot, tablo, kaynak) anahtar kelime sayılmaz
            score[key] = v * (1 + 0.15 * min(len(names) - 1, 4)) * (1.0 if in_abs else 0.8)
        zone = next(((a, b) for a, b, sec in ranges if sec.kind == "abstract"), (0, 0))
        present, absent = self._promote_in_text(self._article_out(cands, score, info, k, detail, boosted=False),
                                                self._article_absent(cands, doc_vec, k_absent), body, title, k, zone, ranges)
        return {"present": present,
                "absent": absent,
                "sections": [{"name": s.name, "kind": s.kind, "start": a, "end": b} for a, b, s in ranges]}


# ----------------------------------------------------------------------------- gömme (anlam benzerliği)
class Embedder:
    MODEL = "musapeker/tr-en-sci-e5-base"

    def __init__(self, device: str = "cpu"):
        from sentence_transformers import SentenceTransformer
        self.model = SentenceTransformer(self.MODEL, device=device)

    def encode_docs(self, texts: list[str]):
        return self.model.encode(["passage: " + t[:2000] for t in texts], batch_size=16, normalize_embeddings=True)

    def encode_phrases(self, phrases: list[str]):
        return self.model.encode(["query: " + p for p in phrases], batch_size=128, normalize_embeddings=True)

    def sims(self, doc_text: str, phrases: list[str], doc_vec=None) -> list[float]:
        if not phrases:
            return []
        d = self.encode_docs([doc_text])[0] if doc_vec is None else doc_vec
        return (self.encode_phrases(phrases) @ d).ravel().astype(float).tolist()


# ----------------------------------------------------------------------------- metinde geçmeyen anahtar kelimeler
ABSENT_FEATURES = ["sim", "sim_rank", "sim_gap", "log_kw", "keyphraseness", "lex_overlap", "sub_present",
                   "n_words"]


class AbsentSuggester:
    """Özette geçmeyen ama makaleye uygun anahtar kelimeleri önerir.

    Aday kümesi: eğitim makalelerinde en az `min_count` kez yazar anahtar kelimesi olmuş ifadeler (sözlük).
    Her ifadenin gömmesi bir kez hesaplanır; makalenin gömmesine en yakın `top_m` ifade aday olur ve
    öğrenen bir sıralayıcı (anlam benzerliği + sözlük sıklığı + metinle kelime örtüşmesi) bunları sıralar."""

    def __init__(self, stats: CorpusStats, min_count: int = 2, top_m: int = 100):
        self.keys = [k for k, v in stats.kw.items() if v >= min_count and k in stats.kw_surface]
        self.surfaces = [stats.kw_surface[k] for k in self.keys]
        self.top_m = top_m
        self.vecs = None
        self.ranker = None

    def fit_vectors(self, embedder: Embedder) -> "AbsentSuggester":
        import numpy as np
        self.vecs = np.asarray(embedder.encode_phrases(self.surfaces), dtype=np.float32)
        return self

    def candidates(self, doc_vec, cands: dict, stats: CorpusStats) -> tuple[list, list]:
        """(anahtarlar, öznitelik satırları) — metinde aday olarak geçen ifadeler hariç."""
        import numpy as np
        sims = self.vecs @ np.asarray(doc_vec, dtype=np.float32)
        order = np.argsort(-sims)[: self.top_m + len(cands)]
        doc_words = {w for k in cands for w in k}
        top_sim = float(sims[order[0]])
        keys, rows, r = [], [], 0
        for i in order:
            k = self.keys[i]
            if k in cands:
                continue
            sub = max((j - s for s in range(len(k)) for j in range(s + 1, len(k) + 1) if k[s:j] in cands), default=0)
            keys.append(k)
            rows.append([float(sims[i]), r, top_sim - float(sims[i]), math.log1p(stats.kw.get(k, 0)),
                         stats.keyphraseness(k), sum(w in doc_words for w in k) / len(k), sub / len(k), len(k)])
            r += 1
            if r == self.top_m:
                break
        return keys, rows

    def suggest(self, doc_vec, cands: dict, stats: CorpusStats, k: int = 5) -> list[tuple]:
        import numpy as np
        keys, rows = self.candidates(doc_vec, cands, stats)
        if not keys:
            return []
        p = self.ranker.predict_proba(np.array(rows, dtype=float))[:, 1]
        sim = dict(zip(keys, (r[0] for r in rows)))
        top = select_top(zip(keys, p), k)
        score = dict(zip(keys, p))
        return [(key, float(score[key]), sim[key]) for key in top]
