"""Ek BIO ayar özetleri: test dergilerinden sabit tohumla (2026) seçilen 18 özetin terim etiketleri.

    cd src
    python ek_etiketler.py      # → data/tr/ek_etiketler.json, data/tr/ek_ayar.jsonl

Etiketleyen: Claude (TASLAK; modellerin çıktısı görülmeden yazıldı) — öğrenci tarafından gözden geçirilmelidir.
Yalnızca ayar/seçim için kullanılır; altın test kümesine (20 özet) dahil değildir.
Terimler metinde geçtiği biçimiyle yazılır, aynı biçimin bütün geçişleri etiketlenir.
"""
from __future__ import annotations

import json
from collections import Counter

from tr_corpus import TR, load_docs
from tr_gold import label_sentence
from tr_silver import save_jsonl
from tr_text import split_sentences, tokenize

S, G, M = "Süreç", "Görev", "Malzeme"
LABELS = {
    "1607204": {G: "bilgi yönetimi|bilgi paylaşımını",
                S: "Bilgi Yönetimi Olgunluk Modelleri|BYOM|Bilgi Yönetimi Olgunluk Modeli|Ü-BYOM"},
    "578817": {S: "deprem senaryosu|Analitik Hiyerarşi Yöntemi|AHY|Coğrafi Bilgi Sistemleriyle|CBS|heyelan|su baskını",
               G: "çok kriterli karar verme problemlerinin|yerleşime uygun alanların seçim problemi"},
    "396035": {M: "AnadoluKaraçamı|Pinus nigra|kozalak", S: "korelasyon analizi", G: "silvikültürel uygulamaları"},
    "1625172": {M: "İnsansız hava araçları|İHA|DJI Mavic 3T", G: "afet yönetiminde|stratejik planlamalara",
                S: "Analitik Hiyerarşi Süreci|AHP|Pisagor Bulanık TOPSIS yöntemleri"},
    "301718": {M: "Transglutaminaz|TG|glutamin|lisin|proteinlerin|proteinlerde|transferazdır|yarım yağlı Kaşar peyniri|Kaşar peyniri|"
                  "TG enzimi|TA.XT.plus tekstür cihazı",
               S: "çapraz bağlanmasıyla|Çapraz bağlama|fiziko-kimyasalanalizlerden|tekstür analizsonuçları|Olgunlaşma"},
    "958400": {G: "sağlık risk değerlendirmesi|sağlık risk değerlendirmesini", M: "içme suyu kaynaklarının|su örneklerine|Mg|HCO3|As",
               S: "Sağlık riski değerlendirme yöntemi"},
    "1825322": {S: "bibliyometrik yöntemlerle|Literatür taraması|Trend analizleri", G: "iş sağlığı ve güvenliği",
                M: "Web of Science veritabanından|RStudio|VOSviewer yazılımları|tarım makineleri|traktörler"},
    "454097": {M: "elektronik cihazlar|e-eşya|AEEE|tehlikeli maddeleriçeren|televizyon|buzdolabı|çamaşır makinesi|elektrikli süpürge",
               G: "geri dönüşüm|AEEE yönetimine|küme örtme problemi"},
    "466402": {M: "Tanacetum|Tanacetum parthenium|T. parthenium|T. argenteum|partenolit|tıbbi bitki|örtü tüyleri|enine ve yüzeysel kesitlerışık mikroskobu"},
    "358730": {M: "EEG işaretlerinde|EEG işaretinin|EEG işaretlerindeki|EEG işaretleri|Uyku iğcikleri|uyku iğcikleri|uyku iğciğinden",
               S: "yapay sinir ağları|yapay sinir ağı|morfolojik filtre|Uzman sistemler", G: "uyku skorlamalarında"},
    "225001": {S: "Empedans uyumlandırma|empedans uyumlandırma|adaptif kontrolü|mikroşerit teknolojisidir",
               M: "RF sistemlerde|RF sinyaller|mikrodenetleyici|Yükselteçler|uyumlandırma devreleri|Küçük sinyal yükselteçleri",
               G: "mikrodalga yükselteç tasarımı|yükselteç tasarımında|kablosuz haberleşme"},
    "1136530": {M: "Kendiliğinden yerleşen beton|KYB|Kendiliğinden yerleşen betonların|kendiliğinden yerleşen beton|mineral katkıların|"
                   "obsidiyen tozu|obsidiyen tozunun|obsidiyen|çimento|kendiliğinden yerleşen taze beton",
                S: "vibrasyon|yayılma|V-kutusu|L-kutusu|U-kutusu taze beton deneylerine|basınç dayanımı deneyi|standart kür"},
    "1769848": {M: "şenil kumaşların|Şenil kumaşların|şenil iplik|döşemelik kumaşlara",
                S: "bitim işlemleridir|bitim işlemi|bitim işlemleri|Aşınma direnci test"},
    "469466": {G: "Yarı-gözetimli verisınıflandırma|yarı-gözetimli veri sınıflandırma problemlerinin", M: "UCI veri kümesi|WEKA",
               S: "veri madenciliğinde|makine öğrenme|kolektif biryöntem|10 katlı çapraz geçerlilikölçütü"},
    "476045": {M: "çimento bulamacı emdirilmiş lifli beton|SIFCON|Yüksek dayanımlı betonlardanen|rijit kaplama|silis dumanı|beton kaplamaların|lif",
               S: "L16ortogonal dizi tekniği|Taguchiyöntemi|varyans analizi|ANOVA"},
    "377348": {M: "grafentabakaların|Grafen tabakalardikdörtgen|membran|Membranlar",
               S: "serbest titreşim analizleri|ayrık tekil konvolüsyonyöntemi|analitik yöntem|plakmodeli|membran modelinin"},
    "437376": {M: "iri taneli zeminlerde|iri taneli zeminin|iri tanelizemin|iri taneli zemin|atıkmalzemeler|atık lastik parçalarıyla|atık lastik|AL|TZ",
               S: "donma-çözülme|donma-çözülme deneyine|standart proktor enerjisi"},
    "1841978": {M: "yüksek fırın cüruflu|YFC|hibrit harçların|hibrit çimento harç|HAAC|Portland çimentosu|PÇ|sodyum metasilikat|Na2SiO3|"
                   "standart kum|distile su|süperakışkanlaştırıcı",
                S: "Optimal (Kombine) Tasarım|arzu edilebilirlik fonksiyonu|alkali ile aktive edilmiş", G: "çoklu optimizasyonu"},
}


def build() -> tuple[list[dict], list]:
    docs = {d.id: d for d in load_docs("test") if d.id in LABELS}
    rows, unmatched = [], []
    for did, by_type in LABELS.items():
        terms = [([t for t, _, _ in tokenize(s)], typ) for typ, names in by_type.items() for s in names.split("|")]
        terms.sort(key=lambda x: -len(x[0]))
        used = set()
        for k, (_, sent) in enumerate(split_sentences(docs[did].text)):
            toks = [t for t, _, _ in tokenize(sent)]
            tags, u = label_sentence(toks, terms)
            used |= u
            rows.append({"id": f"{did}_{k}", "doc": did, "tokens": toks, "tags": tags})
        unmatched += [(did, " ".join(terms[k][0])) for k in range(len(terms)) if k not in used]
    return rows, unmatched


if __name__ == "__main__":
    rows, unmatched = build()
    (TR / "ek_etiketler.json").write_text(json.dumps(
        {"_aciklama": __doc__.strip(), **{d: [[s, t] for t, v in bt.items() for s in v.split("|")] for d, bt in LABELS.items()}},
        ensure_ascii=False, indent=1), encoding="utf-8")
    save_jsonl(rows, TR / "ek_ayar.jsonl")
    n = Counter(t[2:] for r in rows for t in r["tags"] if t.startswith("B-"))
    print(f"{len(LABELS)} özet, {len(rows)} cümle, {sum(n.values())} terim {dict(n)}")
    print("metinde bulunamayan:", unmatched)
