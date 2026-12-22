"""Gövde bulucu denetimi: elle yazılmış kelime çiftleri (anahtar.stem).

    cd src
    python govde_testi.py

AYNI: aynı kelimenin çekimleri aynı gövdeye inmeli.  FARKLI: ayrı kelimeler birbirine karışmamalı.
"""
from __future__ import annotations

import pickle

import anahtar
from tr_corpus import ROOT

SAME = """
veri veriler verilerin verisi verinin|gıda gıdalar gıdanın gıdada|hava havanın havada|yapı yapılar yapısı yapıların yapının
ağ ağı ağları ağların ağlarının|yağ yağı yağlar yağların|madde maddeler maddenin maddesi|ısı ısının ısısı
konu konusu konular konuda|kitap kitabı kitaplar kitabın|ağaç ağacı ağaçlar|renk rengi renkler|toprak toprağı toprakta toprağın toprağa
yöntem yöntemi yöntemler yöntemleri yönteminin yöntemiyle|model modeli modelin modelleri modellerinden|alan alanı alanlar alandan alanında
dioksin dioksinler|arıtım arıtımı arıtımında|kirlilik kirliliği kirliliğin kirliliğinin|güvenlik güvenliği güvenliğini
dayanıklılık dayanıklılığı|beton betonun betonda betonlar|su suyu suda suların|bina binalar binaların binada|makine makineler makinenin
elektrokatalizör elektrokatalizörün elektrokatalizörler|kaynaklanabilirlik kaynaklanabilirliği|direnç direnci dirençleri
öğrenme öğrenmesi öğrenmenin|sınıflandırma sınıflandırması sınıflandırmada|enerji enerjisi enerjinin|bitki bitkiler bitkisi bitkilerinin
etki etkisi etkileri etkilerinin|algoritma algoritması algoritmalar algoritmalarından|sayı sayısı sayılar|hız hızı hızın|oran oranı oranının oranlarda
kaza kazalar kazası|ülke ülkeler ülkenin|özellik özelliği özellikler özelliklerindeki|kanun kanunu kanunun|hata hatası hatalar
"""
DIFFERENT = """
veri ver|gıda gı|hava hav|yapı yap|ağ ak|yağ yak|sağlık sağ|gözlük göz|orman ormanlık|bilgi bilgisayar|özel özellik|kitap kitaplık
konu kon|alan al|bina bin|ana an|kaza kaz|makine mak|bağ bak|dağ dak|derin der
"""


def groups(block: str) -> list[list[str]]:
    return [g.split() for line in block.strip().splitlines() for g in line.split("|")]


def check() -> tuple[int, int, list[str]]:
    ok = total = 0
    errors = []
    for g in groups(SAME):
        for w in g[1:]:
            total += 1
            if anahtar.stem(w) == anahtar.stem(g[0]):
                ok += 1
            else:
                errors.append(f"aynı olmalı: {g[0]}→{anahtar.stem(g[0])}  {w}→{anahtar.stem(w)}")
    for a, b in groups(DIFFERENT):
        total += 1
        if anahtar.stem(a) != anahtar.stem(b):
            ok += 1
        else:
            errors.append(f"farklı olmalı: {a}, {b} → {anahtar.stem(a)}")
    return ok, total, errors


if __name__ == "__main__":
    with open(ROOT / "models" / "anahtar_istatistik.pkl", "rb") as f:
        pickle.load(f)          # derlem sözlüğünü etkinleştirir
    ok, total, errors = check()
    print(f"{ok}/{total} doğru")
    print("\n".join("  " + e for e in errors))
