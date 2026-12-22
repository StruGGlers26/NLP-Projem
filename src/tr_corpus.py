"""DergiPark Türkçe özet derlemini yükler ve fen/mühendislik alanlarına süzer.

Kaynak: HuggingFace `musapeker/dergipark-tr-en-abstracts` (CC BY-NC-SA 4.0).
Yalnızca Türkçe alanlar kullanılır: abstract_tr, keywords_tr, areas_tr.
Bölmeler dergi bazındadır (train / dev / test dergileri birbirinden farklı).
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from tr_text import normalize, tr_lower

ROOT = Path(__file__).resolve().parent.parent
TR = ROOT / "data" / "tr"
RAW = TR / "raw"

# ScienceIE alanlarına (bilgisayar bilimi, malzeme bilimi, fizik) yakın Türkçe konu alanları
AREA_INCLUDE = re.compile(
    r"Mühendis|Bilgisayar|Yapay Zeka|Derin Öğrenme|Makine Öğren|Görüntü İşleme|Fizik|Kimya|Malzeme|"
    r"Yazılım|Bilgi Sistem|Elektronik|Nanotek|Enerji|Sinyal|Robot|Optik|Polimer|Metal|Veri Bilim|"
    r"Veri Madenciliği|Ağ |Siber|Kontrol|Akışkan|Termodinamik|Yarı İletken|Kompozit"
)
AREA_EXCLUDE = re.compile(r"Fiziksel Aktivite|Fizyoterapi|İş Bilgi|Sağlık|Tıp|Hemşire|Eğitim|Spor")


@dataclass
class Doc:
    id: str
    text: str
    keywords: list[str]
    areas: list[str] = field(default_factory=list)
    split: str = ""
    title: str = ""
    keywords_en: list[str] = field(default_factory=list)  # yalnızca Türkçe listedeki İngilizce kopyaları ayıklamak için


def in_domain(areas) -> bool:
    return any(AREA_INCLUDE.search(a) for a in areas) and not any(AREA_EXCLUDE.search(a) for a in areas)


def clean_abstract(t: str) -> str:
    import html

    t = normalize(html.unescape(html.unescape(t))).strip()
    t = re.sub(r"<[^>]{1,20}>", " ", t)  # <sub>, <i> gibi HTML etiketleri
    # "amaçlanmıştır.Gereç ve Yöntem:" → cümle sonundan sonra boşluk ekle
    t = re.sub(r"(?<=[a-zçğıöşü]{3}[.!?])(?=[A-ZÇĞİÖŞÜ][a-zçğıöşü])", " ", t)
    return re.sub(r"\s+", " ", t)


def load_docs(split: str, domain_only: bool = True) -> list[Doc]:
    import pandas as pd

    df = pd.read_parquet(RAW / f"{split}.parquet",
                         columns=["id", "title_tr", "abstract_tr", "keywords_tr", "keywords_en", "areas_tr"])
    docs = []
    for r in df.itertuples():
        areas = list(r.areas_tr)
        if domain_only and not in_domain(areas):
            continue
        kws = [normalize(k).strip() for k in r.keywords_tr if k and k.strip()]
        docs.append(Doc(r.id.rsplit("/", 1)[-1], clean_abstract(r.abstract_tr), kws, areas, split,
                        clean_abstract(r.title_tr or ""), [normalize(k).strip() for k in r.keywords_en if k]))
    return docs


def norm_kw(k: str) -> str:
    return re.sub(r"\s+", " ", tr_lower(normalize(k)).strip(" .;,"))
