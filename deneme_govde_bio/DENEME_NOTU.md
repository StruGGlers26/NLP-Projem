# Deneme: gövde bulucu ve BIO iyileştirmesi (19.12.2026) — benimsenmedi

Ayar kümelerinde iyi görünen değişiklikler test kümelerinde kazanç getirmedi; proje v2 hâline döndürüldü.
Bu klasördeki dosyalar uygulamada **kullanılmaz**, yalnızca kayıttır.

## 1. Gövde bulucu (`anahtar.py` içindeki yeni `stem`)
Yenilik: yalın kelimeleri korur (veri, gıda, yapı), ağ→ak hatasını giderir, tireli yazımları birleştirir.

| Ölçüm | Eski | Yeni |
|---|---|---|
| Elle yazılmış denetim listesi (`govde_testi.py`; geliştirirken de kullanıldı) | 96/131 | 130/131 |
| Yazar kelimelerinin metinde bulunması (1094 dev makalesi) | %66,6 | %69,8 |
| Dev F1@5, eski / yeni eşleştirme ölçütü | 0,301 / 0,302 | 0,303 / 0,307 |
| **Test F1@5 (922 makale), eski / yeni ölçüt** | **0,279 / 0,281** | **0,269 / 0,279** |

Öneriler yazılışlarından, iki gövde bulucuyla da puanlandı. Test farkı: eski ölçütle -0,010 (%95: -0,017…-0,003), yeni
ölçütle -0,003 (%95: -0,009…+0,004).

## 2. BIO / CRF (ayar: 10 + 18 özet, 367 terim; test: 20 özet, 251 terim)

| Deneme | Ayar tür F1 | Test tür F1 |
|---|---|---|
| Mevcut CRF | 0,279 | 0,257 |
| + "terim değil" eğilimini dengeleme (o_bias = 0,02) | 0,354 | 0,253 |
| Gövde öznitelikleri + dengeleme (en iyi) | 0,349 | ölçülmedi |
| Yoğun gümüş etiket + dengeleme (en iyi) | 0,343 | ölçülmedi |
| Hibrit: mevcut → dengelemeli | 0,282 → 0,343 | 0,248 → 0,230 |

Dengeleme testte daha çok terim buluyor (tür R 0,223 → 0,327; sınır F1 0,298 → 0,327) ama yanlış işaretler de artıyor
(tür P 0,303 → 0,207), tür F1 bu yüzden yükselmiyor.

`ek_etiketler.py`: 18 ek ayar özetinin etiketleri Claude'un taslağıdır, öğrenci tarafından gözden geçirilmemiştir.
