"""Tam makale: PDF'ten (ya da yapıştırılan metinden) metin çıkarma, temizleme ve bölümlere ayırma.

Akış:
  PDF → sayfa sayfa satırlar → sayfa başlık/altlıklarını ve sayfa numaralarını at →
  bölüm başlıklarını bul (Öz, Anahtar Kelimeler, Giriş, Yöntem, Bulgular, Sonuç, Kaynaklar …) →
  ayıkla: yazarın anahtar kelimeleri (sonuca karışmasın, karşılaştırma için saklanır), İngilizce kısımlar
  (Abstract, Keywords, Extended Abstract), kaynakça, teşekkür/etik beyanlar →
  kalan bölümler: satır sonu tirelerini birleştir, paragrafları tek satıra indir.

Yapıştırılan düz metin de aynı satır tabanlı işlemden geçer; böylece PDF ile metin aynı sonuca gitmelidir.
"""
from __future__ import annotations

import io
import re
from collections import Counter
from dataclasses import dataclass, field

from tr_text import normalize, tr_lower

# --------------------------------------------------------------------------- bölüm başlıkları
_NUM = r"(?:[0-9IVX]{1,4}(?:\.[0-9]{1,2})*\.?\s*)?"   # "1.", "2.1", "IV." gibi numaralar

SECTION_PATTERNS = [
    # (tür, ad, düzenli ifade)  — sıra önemli: önce özel olanlar
    ("drop", "İngilizce genişletilmiş özet", r"(extended abstract|genişletilmiş özet|geniş özet|summary)"),
    ("drop", "İngilizce özet", r"(abstract)"),
    ("abstract", "Özet", r"(öz|özet|türkçe öz)"),
    ("intro", "Giriş", r"(giriş|introduction|giriş ve amaç|giriş ve literatür)"),
    ("method", "Yöntem", r"(materyal ve yöntem(?:ler)?|malzeme ve yöntem(?:ler)?|yöntem(?:ler)?|metodoloji|"
                         r"araştırmanın yöntemi|deneysel çalışma(?:lar)?|deneysel yöntem|materyal ve metot|"
                         r"materials? and methods?|method(?:s|ology)?|yöntem ve bulgular)"),
    ("results", "Bulgular", r"(bulgular|bulgular ve tartışma|araştırma bulguları|sonuçlar ve tartışma|results"
                            r"(?: and discussion)?|deneysel sonuçlar|uygulama)"),
    ("discussion", "Tartışma", r"(tartışma|discussion)"),
    ("conclusion", "Sonuç", r"(sonuç|sonuçlar|sonuç ve öneriler|sonuç ve değerlendirme|tartışma ve sonuç|"
                            r"değerlendirme ve sonuç|conclusions?|sonuç ve tartışma)"),
    ("refs", "Kaynaklar", r"(kaynaklar|kaynakça|references|bibliography|yararlanılan kaynaklar)"),
    ("drop", "Beyanlar", r"(teşekkür|teşekkür ve bilgi notu|acknowledge?ments?|çıkar çatışması|"
                         r"çatışma beyanı|etik (?:kurul )?(?:onayı|beyan(?:ı)?|standartlar)|yazar katkıları?|"
                         r"araştırmacıların katkı oranı|destek ve teşekkür|finansman|conflicts? of interest|"
                         r"ethics(?: statement)?|author contributions?|ekler|appendix)"),
]
SECTION_RES = [(kind, name, re.compile(rf"^\s*{_NUM}{pat}\s*[:.]?\s*$", re.I)) for kind, name, pat in SECTION_PATTERNS]
# Anahtar kelimeler satırı çoğu zaman başlıkla aynı satırda başlar: "Anahtar Kelimeler: a, b, c"
KW_TR_RE = re.compile(r"^\s*(anahtar\s+(?:kelime|sözcük)ler(?:i)?|anahtar\s+kavramlar)\s*[:：.\-–]?\s*(.*)$", re.I)
KW_EN_RE = re.compile(r"^\s*(key\s*-?\s*words?|index terms)\s*[:：.\-–]?\s*(.*)$", re.I)
JEL_RE = re.compile(r"^\s*(jel\s+(?:kodları|codes?|classification)|jel)\s*[:：]", re.I)
# Genel numaralı başlık: "3. Deneysel Düzenek", "2.1. Veri Seti" (kısa, nokta ile bitmeyen)
GENERIC_HEAD_RE = re.compile(r"^\s*([0-9]{1,2}(?:\.[0-9]{1,2})*)\.?\s+([A-ZÇĞİÖŞÜ][^.!?]{2,70})$")
_UPPER = "A-ZÇĞİÖŞÜ"
PAGE_NUM_RE = re.compile(r"^\s*(?:sayfa\s*)?\d{1,4}\s*(?:/\s*\d{1,4})?\s*$", re.I)
EN_HINT_RE = re.compile(r"\b(the|and|of|in|this|study|was|were|with|for|is|are|on)\b", re.I)
# Başlık metinle aynı satırda: "Öz: Bu araştırma …", "Abstract: This study …"
INLINE_HEAD_RE = re.compile(r"^\s*(öz|özet|abstract|extended abstract|genişletilmiş özet)"
                            r"(?:\s*[:：]\s*|\s+(?=[A-ZÇĞİÖŞÜ][a-zçğıöşü]))(\S.*)$", re.I)
# İki sütunlu künye: "Makale Bilgisi ÖZET", "Article Info ABSTRACT"
INFO_HEAD_RE = re.compile(r"^\s*(?:makale bilgisi|makale bilgileri|article info(?:rmation)?)\s+(öz|özet|abstract)\s*$", re.I)
_MONTHS = "ocak|şubat|mart|nisan|mayıs|haziran|temmuz|ağustos|eylül|ekim|kasım|aralık"
DATE_RE = re.compile(rf"\b\d{{1,2}}\s+({_MONTHS})\b|\b\d{{1,2}}[./]\d{{1,2}}[./]\d{{4}}\b", re.I)
# Kenar sütunu / künye satırları (bölüm metnine karışmasın): tarih, kurum, iletişim, editör
META_LINE_RE = re.compile(r"(geliş tarihi|kabul tarihi|yayın tarihi|yayımlanma|gönderim|gönderilme|makale geçmişi|"
                          r"received|accepted|published|orcid|e-?posta|e-?mail|@|editör|editor|sorumlu yazar|"
                          r"corresponding|doi\b|issn|https?://)", re.I)
# Metin içinde başlayan beyan blokları: "Yazar Katkıları: …", "Çıkar Çatışması Bildirimi: …", "Yapay Zeka Bildirimi: …"
DECL_INLINE_RE = re.compile(r"^\s*(yazar(ların)? katkı\w*|araştırmacı(ların)? katkı\w*|çıkar çatışması\w*|"
                            r"yapay zek[aâ] (bildirimi|beyanı|kullanımı)|etik (kurul )?(onayı|beyanı|bildirimi|izni)|"
                            r"finansman|fon bilgisi|destek bilgisi|teşekkür|credit author\w*)[^:]{0,30}:", re.I)
# Dipnot atıfları: "18 Seyyid … Tahran 1402, s. 178-185.", "Bk. Ad Soyad, “Başlık”, … Dergisi, 65, (2024)"
_CITE_MARKS = [re.compile(p, re.I) for p in (r"[“”]", r"\bs\.\s*\d", r"\(\d{4}\)", r"\b(dergisi|journal)\b",
                                             r"\b(yayınları|yayınevi|press)\b", r"\bbkz?\.", r"\b(vd\.|et al\.)",
                                             r"\b(istanbul|İstanbul|ankara|izmir|tahran|london|new york)\s*:\s")]
FOOTNOTE_START_RE = re.compile(r"^\s*(\d{1,3}\s?[A-ZÇĞİÖŞÜ“\"]|bkz?\.)", re.I)


def _cite_score(s: str) -> int:
    return sum(1 for rx in _CITE_MARKS if rx.search(s))


AFFIL_RE = re.compile(r"(üniversitesi|university|fakültesi|faculty|bölümü|department|enstitüsü|institute|"
                      r"anabilim dalı|yüksekokulu)", re.I)


@dataclass
class Section:
    kind: str            # abstract, intro, method, results, discussion, conclusion, body
    name: str            # gösterim adı
    text: str = ""


@dataclass
class Article:
    title: str = ""
    sections: list[Section] = field(default_factory=list)
    author_keywords: list[str] = field(default_factory=list)
    removed: list[str] = field(default_factory=list)   # ayıklanan kısımlar (bilgi amaçlı)
    pages: int = 0
    warnings: list[str] = field(default_factory=list)

    @property
    def body(self) -> str:
        return "\n\n".join(s.text for s in self.sections if s.text)

    def abstract(self) -> str:
        return " ".join(s.text for s in self.sections if s.kind == "abstract")

    def to_json(self) -> dict:
        return {"title": self.title, "author_keywords": self.author_keywords, "removed": self.removed,
                "pages": self.pages, "warnings": self.warnings,
                "sections": [{"kind": s.kind, "name": s.name, "chars": len(s.text)} for s in self.sections]}


# --------------------------------------------------------------------------- PDF → satırlar
def pdf_pages(data: bytes) -> list[list[str]]:
    from pypdf import PdfReader
    reader = PdfReader(io.BytesIO(data))
    pages = []
    for p in reader.pages:
        try:
            t = p.extract_text() or ""
        except Exception:  # bozuk sayfa
            t = ""
        pages.append([normalize(l) for l in t.splitlines()])
    return pages


def _line_sig(line: str) -> str:
    # sayfa başlığı/altlığı karşılaştırması için: rakamları ve boşlukları at
    return re.sub(r"[\d\s]+", "", tr_lower(line))[:60]


def strip_headers(pages: list[list[str]]) -> list[str]:
    """Birden çok sayfanın ilk/son 3 satırında tekrarlanan satırları (dergi adı, cilt-sayı, yazar adları,
    DOI) ve sayfa numaralarını atar; sayfaları tek satır listesinde birleştirir."""
    edge = Counter()
    for lines in pages:
        nonempty = [l for l in lines if l.strip()]
        for l in set(nonempty[:3] + nonempty[-3:]):
            if l.strip():
                edge[_line_sig(l)] += 1
    n = len(pages)
    repeated = {s for s, c in edge.items() if s and c >= max(2, 0.3 * n)}
    # PDF'ten okuma sırası bozuk olabilir: sayfa başlığı sayfanın ortasına düşer. Kısa bir satır sayfaların
    # üçte birinden fazlasında aynen geçiyorsa (sayfa no. hariç) nerede olursa olsun başlık/altlık sayılır.
    anywhere = Counter()
    for lines in pages:
        for sg in {_line_sig(l) for l in lines if l.strip() and len(l.strip()) < 120}:
            anywhere[sg] += 1
    repeated_any = {s for s, c in anywhere.items() if len(s) >= 10 and c >= max(3, 0.3 * n)}
    out = []
    for p, lines in enumerate(pages):
        nonempty_idx = [i for i, l in enumerate(lines) if l.strip()]
        edges = set(nonempty_idx[:3] + nonempty_idx[-3:])
        for i, l in enumerate(lines):
            if not l.strip():
                out.append("")
                continue
            if PAGE_NUM_RE.match(l):
                continue
            sg = _line_sig(l)
            # ilk sayfa hariç: sayfa başlığı çoğu zaman makalenin başlığıdır, 1. sayfadaki asıl başlık kalmalı
            title_like = p == 0 and len(l.split()) >= 4 and not _HEADER_HINT.search(l)
            if (i in edges and sg in repeated and not title_like) or (p > 0 and len(l.strip()) < 120 and sg in repeated_any):
                continue
            out.append(l)
        out.append("")  # sayfa sonu = paragraf sonu olabilir
    return out


# --------------------------------------------------------------------------- satırlar → bölümler
def _classify(line: str):
    s = line.strip()
    if not s or len(s) > 90:
        return None
    for kind, name, rx in SECTION_RES:
        if rx.match(s):
            return kind, name
    return None


def _join_lines(lines: list[str]) -> str:
    """Satır sonu tirelerini birleştirir, satırları paragraflara toplar (boş satır = paragraf sonu)."""
    paras, cur = [], ""
    for l in lines:
        l = l.strip()
        if not l:
            if cur:
                paras.append(cur)
                cur = ""
            continue
        if not cur:
            cur = l
        elif re.search(r"[A-Za-zÇĞİÖŞÜçğıöşü]-$", cur) and l[:1].islower():
            cur = cur[:-1] + l          # "yön-\ntemi" → "yöntemi"
        else:
            cur = cur + " " + l
    if cur:
        paras.append(cur)
    text = "\n\n".join(paras)
    text = re.sub(r"[ \t]+", " ", text)
    return text.strip()


def _split_keywords(s: str) -> list[str]:
    s = re.sub(r"([A-Za-zÇĞİÖŞÜçğıöşü])-\s+([a-zçğıöşü])", r"\1\2", s)   # "Fabrika- sı" → "Fabrikası"
    s = re.split(r"\b(?:abstract|keywords?|jel)\b", s, flags=re.I)[0]
    parts = re.split(r"\s*[;,·•]\s*|\s+-\s+|\s+–\s+", s.strip().rstrip("."))
    return [p.strip(" .") for p in parts if 1 < len(p.strip(" .")) <= 80]


def _looks_english_par(text: str) -> bool:
    words = re.findall(r"[A-Za-zÇĞİÖŞÜçğıöşü]+", text)
    if len(words) < 15:
        return False
    en = len(EN_HINT_RE.findall(text))
    tr = len(re.findall(r"[çğıöşüÇĞİÖŞÜ]", text))
    ratio = en / len(words)
    # Türkçe özel adlar (Merâgî, Çelebi…) geçen İngilizce paragraflar da yakalansın
    return (ratio > 0.08 and tr / max(1, len(text)) < 0.01) or (ratio > 0.12 and tr / max(1, len(text)) < 0.03)


def _expand_inline(lines: list[str]) -> list[str]:
    """"Öz: metin" → ["Öz", "metin"]; "Makale Bilgisi ÖZET" → ["ÖZET"]."""
    out = []
    # satır başındaki süs işaretleri ("■Özet", "▪ Anahtar Kelimeler:") başlık tanımayı engellemesin
    lines = [re.sub(r"^\s*[■□▪▫●○◆◇►▶◼◾❖➢✓]+\s*", "", l) for l in lines]
    for i, l in enumerate(lines):
        # "Anahtar" / "Kelimeler: …" iki satıra bölünmüş
        if l.strip().lower() == "anahtar" and i + 1 < len(lines) and re.match(r"\s*(kelime|sözcük)", lines[i + 1], re.I):
            lines[i + 1] = "Anahtar " + lines[i + 1].strip()
            continue
        m = INLINE_HEAD_RE.match(l)
        if m:
            out += [m.group(1), m.group(2)]
            continue
        m = INFO_HEAD_RE.match(l)
        out.append(m.group(1) if m else l)
    return out


def parse_lines(lines: list[str], pages: int = 0) -> Article:
    lines = _expand_inline(lines)
    art = Article(pages=pages)
    head_lines: list[str] = []         # ilk bölüm başlığından önceki satırlar (başlık, yazarlar, kurumlar)
    between_lines: list[str] = []      # anahtar kelimelerle sonraki başlık arası (bazı dergilerde başlık burada)
    cur: Section | None = None
    buf: list[str] = []
    mode = "head"                      # head | section | drop | kw_tr | kw_en | refs
    kw_buf: list[str] = []
    drop_en = False                    # atılan kısım İngilizce özet/anahtar kelimeler mi (Beyanlar değil)
    n_foot = 0                         # atılan dipnot/atıf satırı sayısı

    def flush():
        nonlocal buf
        if cur is not None and mode == "section":
            txt = _join_lines(buf)
            if txt:
                cur.text = (cur.text + "\n\n" + txt).strip() if cur.text else txt
        buf = []

    for line in lines:
        s = line.strip()
        m_kw = KW_TR_RE.match(s) if s else None
        m_en = KW_EN_RE.match(s) if s else None
        cls = _classify(s) if s else None
        if mode == "refs":
            continue
        if s and mode in ("section", "between") and DECL_INLINE_RE.match(s):
            flush()
            art.removed.append("Beyanlar")
            mode, drop_en = "drop", False
            continue
        if m_kw:
            flush()
            mode, kw_buf = "kw_tr", [m_kw.group(2)]
            continue
        if m_en or (s and JEL_RE.match(s)):
            flush()
            if mode == "kw_tr":
                art.author_keywords += _split_keywords(" ".join(kw_buf))
            mode, drop_en = "drop", True
            art.removed.append("İngilizce anahtar kelimeler" if m_en else "JEL kodları")
            continue
        if mode == "kw_tr":
            # anahtar kelimeler bir-iki satır sürer: önceki satır virgülle bitiyorsa ya da satır küçük harfle
            # başlıyorsa devam eder; boş satır, yeni başlık ya da yeni cümle (İngilizce başlık vb.) bitirir
            prev = " ".join(kw_buf).strip()
            cont = s and not cls and len(prev) < 400 and (not prev or prev.endswith((",", ";", "-")) or s[:1].islower())
            if cont:
                kw_buf.append(s)
                continue
            art.author_keywords += _split_keywords(" ".join(kw_buf))
            # iki sütunlu düzende anahtar kelimeler özet metninden ÖNCE gelir: özet bölümü yeni açıldıysa
            # (henüz neredeyse boşsa) metne devam et; değilse sonraki kısım (İngilizce başlık vb.) atlanır
            if cur is not None and cur.kind == "abstract" and len(cur.text) < 200 and not cls:
                mode = "section"
            else:
                mode = "between"
        if cls and cls[0] == "abstract" and any(x.kind == "abstract" and x.text for x in art.sections) \
                and mode == "section":
            cls = None   # gövdede tek başına kalan "Öz" satırı ikinci bir özet başlatmasın
        if cls:
            kind, name = cls
            flush()
            if kind == "refs":
                art.removed.append("Kaynaklar")
                mode = "refs"
                continue
            if kind == "drop":
                art.removed.append(name)
                mode, drop_en = "drop", name.startswith("İngilizce")
                continue
            cur = Section(kind, name)
            art.sections.append(cur)
            mode = "section"
            continue
        g = GENERIC_HEAD_RE.match(s) if s and not DATE_RE.search(s) and not AFFIL_RE.search(s) else None
        if g and "." not in g.group(1) and not re.match(r"^\s*\d+\.", s) and not g.group(2).isupper():
            g = None   # "1 Sakarya Üniversitesi…" (kurum dipnotu), "91 Millî Saraylar S:31" (sayfa başlığı)
        if g and mode in ("section", "between", "drop") and not s.endswith((",", ";")):
            flush()
            cur = Section("body", s)
            art.sections.append(cur)
            mode = "section"
            continue
        if mode == "head":
            head_lines.append(line)
        elif mode == "between":
            # anahtar kelimelerden sonra, yeni başlıktan önce gelen metin (ör. İngilizce başlık) atılır
            between_lines.append(line)
        elif mode == "drop" and drop_en and s and len(s) > 50 and len(_TR_CHARS.findall(s)) >= 3 \
                and not EN_HINT_RE.search(s) and not re.match(r"^[*∗†\d]", s) \
                and not (AFFIL_RE.search(s) or META_LINE_RE.search(s) or re.search(r"\(\d{4}\)", s)):
            # İngilizce özetten sonra başlıksız başlayan Türkçe gövde metni: atma, "Metin" bölümü aç
            cur = Section("body", "Metin")
            art.sections.append(cur)
            mode = "section"
            buf.append(line)
        elif mode == "section":
            if s and len(s) < 80 and (META_LINE_RE.search(s) or DATE_RE.search(s)):
                continue   # kenar sütunundan karışan künye satırı
            if s and len(s) < 45 and AFFIL_RE.search(s):
                continue   # kenar sütunundaki kurum bilgisi ("Artvin Çoruh Üniversitesi,")
            if s:
                cs = _cite_score(s)
                if (FOOTNOTE_START_RE.match(s) and cs >= 1) or cs >= 3:
                    n_foot += 1
                    continue   # dipnottaki kaynak bilgisi (dergi, yayınevi, sayfa) anahtar kelime adayı üretmesin
            buf.append(line)
        # mode == "drop": atlanır
    if mode == "kw_tr":
        art.author_keywords += _split_keywords(" ".join(kw_buf))
    flush()

    # Başlık hiç bulunamadıysa (bölüm başlığı yok): tüm metin tek bölüm
    if not art.sections:
        body = _join_lines(head_lines)
        art.sections = [Section("body", "Metin", body)]
        art.warnings.append("Bölüm başlıkları bulunamadı; metnin tamamı tek parça olarak değerlendirildi.")
        head_lines = []
    art.title = guess_title(head_lines) or guess_title(between_lines)
    if n_foot:
        art.removed.append(f"Dipnot atıfları ({n_foot} satır)")

    # İngilizce paragrafları ayıkla (başlıksız gelen İngilizce özet vb.)
    for sec in art.sections:
        paras = sec.text.split("\n\n")
        keep = [p for p in paras if not _looks_english_par(p)]
        if len(keep) < len(paras):
            art.removed.append(f"İngilizce paragraf ({sec.name})")
            sec.text = "\n\n".join(keep)
    # başlıksız açılan kısa "Metin" parçaları çoğunlukla dipnot/atıf artığıdır
    art.sections = [s for s in art.sections if s.text.strip() and not (s.name == "Metin" and len(s.text) < 1000
                                                                       and len(art.sections) > 1)]
    # tekrarlı anahtar kelimeleri ayıkla
    seen, kws = set(), []
    for k in art.author_keywords:
        if tr_lower(k) not in seen:
            seen.add(tr_lower(k))
            kws.append(k)
    art.author_keywords = kws
    if not any(s.kind == "abstract" for s in art.sections):
        orphan = _orphan_abstract(lines)
        if orphan:
            # aynı metin başka bir bölüme düştüyse oradan çıkar (iki kez sayılmasın)
            for sec in art.sections:
                sec.text = sec.text.replace(orphan, "").strip()
            art.sections = [s for s in art.sections if s.text]
            art.sections.insert(0, Section("abstract", "Özet", orphan))
            art.warnings.append("Özet başlığı metinle eşleştirilemedi; giriş öncesindeki ilk Türkçe paragraf özet sayıldı.")
        else:
            art.warnings.append("Özet bölümü bulunamadı.")
    return art


def _orphan_abstract(lines: list[str]) -> str:
    """Özet başlığı ile metni ayrı düşmüşse (kayan kutu düzenleri): girişten önceki ilk uzun Türkçe düzyazı
    bloğu (≥ 60 kelime; İngilizce, atıf ve künye değil). Düzyazı satırı: ≥ 50 karakter; bloğun son satırı
    kısa olabilir ama nokta ile bitmelidir."""
    end = len(lines)
    for i, l in enumerate(lines):
        c = _classify(l.strip()) if l.strip() else None
        if c and c[0] in ("intro", "method"):
            end = i
            break
    end = min(end, max(200, len(lines) // 4))
    blocks, cur = [], []
    for l in lines[:end]:
        s = l.strip()
        if KW_TR_RE.match(s) or KW_EN_RE.match(s):   # anahtar kelime satırı özete karışmasın: bloğu bitir
            if cur:
                blocks.append(cur)
                cur = []
            continue
        if len(s) >= 50 and not META_LINE_RE.search(s[:40]):
            cur.append(s)
            continue
        if cur and s.endswith(".") and len(s) < 50:
            cur.append(s)
        if cur:
            blocks.append(cur)
            cur = []
    if cur:
        blocks.append(cur)
    for b in blocks:
        text = _join_lines(b).replace("\n\n", " ")
        if (len(text.split()) >= 60 and not _looks_english_par(text) and _TR_CHARS.search(text)
                and _cite_score(text) <= 3 and not KW_TR_RE.match(b[0])):
            return text
    return ""


_TITLE_SKIP = re.compile(r"(@|doi|orcid|üniversitesi|university|fakültesi|faculty|bölümü|department|dergisi|journal|"
                         r"\bjel\b|noncommercial|attribution|international license|sayfa aralığı|page range|"
                         r"cilt\b|volume|\bsayı\b|issue|issn|received|accepted|geliş tarihi|kabul tarihi|yayın tarihi|"
                         r"yayın yılı|revizyon|revision|submitted|başvuru\s*\||"
                         r"araştırma makalesi|research article|^derleme\b|\breview\b|makale bilgisi|article info|"
                         r"http|www\.|copyright|©|e-?mail|sorumlu yazar|corresponding|yayınlanma|"
                         r"\batıf|citation|cite this|cite as|tarihi?\s*[:/(|]|lisans|licen[sc]|"
                         r"creative commons|enstitü|anabilim|yüksekokul|konservatuvar|bakanlığı|ministry|"
                         r"^[^:]{0,40},\s*türkiye\s*$|publisher|yayıncı|makale türü|article type|"
                         r"published|online yayın|açık erişim|open access|yazışma adresi|correspondence|intihal|plagiarism|"
                         r"en az iki hakem|kitap incelemesi|book review|süreç\s*/|iletişim\s*/|"
                         r"araştırm\s?a makales[iı]|^(studies|journal|archives|annals|bulletin)\b|\b(studies|araştırmaları dergisi)$)", re.I)
_TR_CHARS = re.compile(r"[çğıöşüÇĞİÖŞÜ]")


def _has_lower_word(s: str) -> bool:
    return any(w.isalpha() and w.islower() for w in re.findall(r"[A-Za-zÇĞİÖŞÜçğıöşü]+", s))


def _is_author_line(s: str) -> bool:
    """"Hatice Kübra ÇOBAN  Kasım KARAMAN", "Ayşe YILMAZ1, Mehmet KAYA2": küçük harfli kelime yok,
    BÜYÜK harfli soyadı ve Büyük harfle başlayan ad birlikte; iki nokta yok."""
    if ":" in s or _has_lower_word(s):
        return False
    words = re.findall(r"[A-Za-zÇĞİÖŞÜçğıöşü]+", s)
    caps = [w for w in words if len(w) >= 3 and w.isupper()]
    titles = [w for w in words if w[:1].isupper() and not w.isupper()]
    if any(len(w) >= 10 for w in titles):   # "Değerlendirilmesi", "Verilerinin": ad değil, başlık kelimesi
        return False
    return bool(caps and titles) or bool(re.search(r"[A-Za-zÇĞİÖŞÜçğıöşü]\s?\d(?:,|\s|$)", s))


_CITE_START = re.compile(r"(\batıf|citation|cite as|cite this|kaynak göster)", re.I)
# başlıksız künye satırı: 'Aydın, B. (2026) "Makalenin adı …'
_AUTHOR_YEAR = re.compile(r"^[A-ZÇĞİÖŞÜ][^\s,()]+,\s+[A-ZÇĞİÖŞÜ][^()]{0,60}\(\d{4}")
_CITE_END = re.compile(r"(\d+\s*[-–]\s*\d+\.?|doi\.org/\S+|\.)\s*$")


def _is_english_line(s: str) -> bool:
    if len(s.split()) < 3:
        return False
    bare = re.sub(r"[“\"][^”\"]*[”\"]", " ", s)      # tırnaktaki yabancı eser adı satırı İngilizce yapmaz
    if re.search(r"(?<!['’])\b(of|and|the|in|for|with|from)\b", bare, re.I) and \
            not re.search(r"\b(ve|ile|bir|için|olarak|üzerine|üzerinde|açısından)\b", bare, re.I):
        return True       # İ/ı karışmış İngilizce başlık da ("Mythologıcal Fıgures In …")
    en, tr = len(EN_HINT_RE.findall(s)), len(_TR_CHARS.findall(s))
    # "… The Case of the Türkiye–Georgia Border": Türkçe harf yalnızca özel adda
    return (en >= 1 and tr == 0) or (en >= 2 and tr <= 2)


def guess_title(head_lines: list[str]) -> str:
    """İlk bölümden önceki satırlarda Türkçe başlığı tahmin et: dergi/yazar/kurum satırlarını atla,
    art arda gelen uygun satırları birleştir; İngilizce başlığı alma."""
    blocks, cur = [], []
    in_cite = False
    for l in head_lines:
        s = l.strip()
        # atıf satırı birkaç satır sürer ("Atıf: Yazar (2026). Başlığın ilk kısmı" / "devamı. Dergi, 390-422.")
        if _CITE_START.search(s) and not _CITE_END.search(s):
            in_cite = True
        elif in_cite:
            in_cite = bool(s) and not _CITE_END.search(s)
            if cur:
                blocks.append(" ".join(cur))
                cur = []
            continue
        # başlık satırı sonunda dipnot işareti olabilir ("… Cam Tavan1", "… Örneği∗"): yazar satırından
        # ayırmak için küçük harfli bir kelime (ve, ile, üzerine…) içermesine bakılır
        s_clean = re.sub(r"(?<=[A-Za-zÇĞİÖŞÜçğıöşü])[\d*∗†]+\s*$", "", s) if _has_lower_word(s) else s
        ok = (s and len(s) >= 4 and not _AUTHOR_YEAR.match(s) and not _TITLE_SKIP.search(s) and not re.match(r"^\d\s", s)
              and sum(c.isalpha() for c in s) / max(1, len(s)) > 0.6
              and not re.search(r"[*∗¹²³†]", s_clean) and not _is_author_line(s_clean)
              and not _is_english_line(s)
              # blok küçük harfli bir cümle parçasıyla başlayamaz ("kapsamında yürütülmüş olup …")
              and (cur or not s[:1].islower() or re.match(r"[a-zşı]{2}-[A-ZÇĞİÖŞÜ]", s)))
        if ok:
            cur.append(s_clean)
        elif cur:
            blocks.append(" ".join(cur))
            cur = []
    if cur:
        blocks.append(" ".join(cur))
    # cümle ortasından kalan parça ("edilmiştir. Başlıcaları şunlardır:") başlık olamaz
    blocks = [b for b in blocks if 15 <= len(b) <= 300 and (not b[:1].islower() or re.match(r"[a-zşı]{2}-[A-ZÇĞİÖŞÜ]", b))]
    tr = [b for b in blocks if (_TR_CHARS.search(b) or not EN_HINT_RE.search(b)) and len(b) >= 25]
    # dergi adları kısadır ("Osmanlı Bilimi Araştırmaları"): en az 5 kelimelik ilk Türkçe blok tercih edilir
    long_tr = [b for b in tr if len(b.split()) >= 5]
    pick = (long_tr or tr or blocks or [""])[0]
    return re.sub(r"\s+", " ", pick).strip()


# --------------------------------------------------------------------------- giriş noktaları
MAX_PDF_BYTES = 30 * 1024 * 1024


def from_pdf(data: bytes) -> Article:
    pages = pdf_pages(data)
    lines = strip_headers(pages)
    art = parse_lines(lines, pages=len(pages))
    chars = sum(len(l) for p in pages for l in p)
    if chars < 200 * max(1, len(pages)) * 0.2:
        art.warnings.append("PDF'te çok az metin var; taranmış (resim) bir PDF olabilir. Metin tanınamadı.")
    return art


_HEADER_HINT = re.compile(r"(dergi|journal|cilt|vol\.|volume|sayı|issue|doi|issn|e-issn|http|www\.|©|sayfa|page)",
                          re.I)


def from_text(text: str) -> Article:
    """Yapıştırılan tam metin. Sayfa bilgisi olmadığı için sayfa başlık/altlıkları şöyle ayıklanır:
    metinde birden çok kez aynen geçen kısa satırlar (dergi adı, cilt-sayı, DOI, yazar adları) ve
    tek başına sayı olan satırlar (sayfa numaraları)."""
    lines = normalize(text).splitlines()
    sig = Counter(_line_sig(l) for l in lines if l.strip() and len(l.strip()) < 150)
    out, first_seen = [], set()
    for l in lines:
        s = l.strip()
        if s and PAGE_NUM_RE.match(s):
            continue
        sg = _line_sig(l)
        if s and len(s) < 150 and sig[sg] >= 2 and (_HEADER_HINT.search(s) or sig[sg] >= 3):
            # ilk geçiş kalır: sayfa başlığı çoğu zaman makalenin başlığıdır (PDF'te 1. sayfanın korunması gibi)
            if sg in first_seen or _HEADER_HINT.search(s):
                continue
            first_seen.add(sg)
        out.append(l)
    return parse_lines(out)


# ----------------------------------------------------------------------------- "Başlık + özet" kutusu
_KW_INLINE = re.compile(r"(?:^|(?<=[\s.]))(?:anahtar\s+(?:kelime|sözcük|kavram)(?:ler|lar)?(?:i)?)\s*[:：\-–]\s*", re.I)
_ABS_HEAD = re.compile(r"^\s*[■□▪●•]*\s*(?:öz|özet)\s*(?:[:：.\-–]\s*|\n\s*)", re.I)
_EN_PART = re.compile(r"(?:^|\n)\s*(?:abstract|summary|key\s*-?\s*words?|jel)\b\s*(?:[:：]|\n|$)", re.I)


def join_hyphens(text: str) -> str:
    """PDF'ten kopyalanınca satır sonunda bölünen kelimeleri birleştirir ("çalış-⏎mada" → "çalışmada").
    Gerçek tireli yazımlar derlem sözlüğüyle ayırt edilir ("yağış-⏎akış" → "yağış-akış")."""
    import anahtar
    vocab = anahtar.VOCAB or {}

    def fix(m):
        a, gap, b = m.groups()
        la, lb = tr_lower(a), tr_lower(b)
        joined = vocab.get(la + lb, 0) >= 3
        if "\n" not in gap:
            return a + b if joined else m.group()
        if not joined and vocab.get(la, 0) >= 3 and vocab.get(lb, 0) >= 3:
            return a + "-" + b
        return a + b
    text = re.sub("[\u00ad\u200b\u200c\u200d\ufeff]", "", text)
    return re.sub(r"([^\W\d_]+)-([ \t]*\n\s*|[ \t]+)([a-zçğıöşü][^\W\d_]*)", fix, text)


def clean_abstract_input(text: str) -> tuple[str, list[str]]:
    """Yapıştırılan özetten analiz edilecek metni ve (varsa) yazarın anahtar kelimelerini ayırır.
    "Anahtar Kelimeler: …" satırı analizde kalırsa yazarın cevabı sonuca sızar."""
    text = join_hyphens(normalize(text).replace("\r\n", "\n")).strip()
    kws: list[str] = []
    m = _KW_INLINE.search(text)
    if m:
        rest = text[m.end():]
        # kelime listesi paragraf sonuna ya da İngilizce bölüme kadar sürer
        stop = re.search(r"\n\s*\n|\n\s*(?:öz|özet|giriş|abstract|summary|key\s*-?\s*words?|jel|1\.?\s)\b", rest, re.I)
        lst, tail = (rest[: stop.start()], rest[stop.start():]) if stop else (rest, "")
        if len(lst) <= 600:
            kws = _split_keywords(lst.replace("\n", " "))
            text = (text[: m.start()].rstrip() + "\n" + tail.strip()).strip()
    text = _ABS_HEAD.sub("", text, count=1)
    en = _EN_PART.search(text)
    if en and len(text[: en.start()].split()) >= 30:
        text = text[: en.start()].rstrip()
    return text, kws
