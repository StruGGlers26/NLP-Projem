"""Türkçe metin işleme yardımcıları.

* tr_lower       : Türkçeye uygun küçük harfe çevirme (I→ı, İ→i)
* tokenize       : karakter ofsetli tokenleştirme (kesme işaretli ekler ayrı token: "COVID-19'un" → COVID - 19 ' un)
* split_sentences: ofsetli cümle bölme (Türkçe büyük harfleri tanır)
* stem_match     : çekim eki toleranslı kelime eşleştirme ("ağı" ~ "ağının", "kitap" ~ "kitabı")
"""
from __future__ import annotations

import re
import unicodedata

_LOWER_MAP = str.maketrans({"I": "ı", "İ": "i"})
UPPER = "A-ZÇĞİÖŞÜÂÎÛ"

TOKEN_RE = re.compile(r"\d+(?:[.,]\d+)*|[^\W\d_]+(?:\d+)?|\w+|[^\w\s]", re.UNICODE)
SENT_END_RE = re.compile(rf"(?<=[.!?])\s+(?=[{UPPER}0-9(\"“])")
APOSTROPHES = {"'", "’", "‘", "`"}


# Eski Türkçe yazı tiplerinden çıkarılan PDF metinlerinde ş/Ş/İ yanlış eşlenir: "KüreselleĢme", "ġekil", "Ġklim".
# Bu üç harf Türkçede hiç kullanılmadığı için doğrudan düzeltilir.
_FONT_FIX = str.maketrans({"Ģ": "ş", "ġ": "Ş", "Ġ": "İ"})


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFC", text).translate(_FONT_FIX)
    return text.replace("’", "'").replace("‘", "'").replace("\u00a0", " ")


def tr_lower(s: str) -> str:
    return s.translate(_LOWER_MAP).lower()


def tokenize(text: str) -> list[tuple[str, int, int]]:
    return [(m.group(), m.start(), m.end()) for m in TOKEN_RE.finditer(text)]


def split_sentences(text: str) -> list[tuple[int, str]]:
    out, start = [], 0
    for m in SENT_END_RE.finditer(text):
        out.append((start, text[start:m.start()]))
        start = m.end()
    if start < len(text):
        out.append((start, text[start:]))
    return [(o, s) for o, s in out if s.strip()]


# Ünsüz yumuşaması: kitap→kitabı, ağaç→ağacı, kanat→kanadı, renk→rengi, ölçek→ölçeği
_SOFTEN = {"p": "b", "ç": "c", "t": "d", "k": "ğ"}
MAX_SUFFIX = 7


def stem_variants(word: str) -> set[str]:
    w = tr_lower(word)
    out = {w}
    if len(w) > 2 and w[-1] in _SOFTEN:
        out.add(w[:-1] + _SOFTEN[w[-1]])
        if w.endswith("nk"):
            out.add(w[:-1] + "g")
    return out


def stem_match(keyword_word: str, text_word: str, allow_suffix: bool = True) -> bool:
    """text_word, keyword_word'ün kendisi ya da ekli biçimi mi?"""
    t = tr_lower(text_word)
    k = tr_lower(keyword_word)
    if t == k:
        return True
    if not allow_suffix or len(k) < 3 or not k.isalpha():
        return False
    for v in stem_variants(k):
        if t.startswith(v) and 0 < len(t) - len(v) <= MAX_SUFFIX:
            return True
    return False
