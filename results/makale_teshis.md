# Makale makale teşhis

Her PDF'te sistemin 10 önerisi yazarın kendi anahtar kelimeleriyle karşılaştırıldı. `src/teshis.py` ve `src/teshis_rapor.py` üretir.
✓ bulundu · ≈ kısmen (biri diğerinin içinde) · ✗ bulunamadı. Önce = yalnız fen makaleleriyle eğitilmiş hâl, sonra = bütün alanlarla eğitilmiş hâl.

## Özet

| Küme | Hâl | Yazar kelimesi | Bulundu | Kısmen | Bulunamadı | Ek öneride | Ek öneri/makale | F1@5 | F1@10 | Terim/özet (BIO) |
|---|---|---|---|---|---|---|---|---|---|---|
| Sizin PDF'leriniz (pdf_test) (22 makale) | önce | 94 | **33** | 26 | 35 | 0 | 5.0 | 0.286 | 0.213 | 3.2 |
| Sizin PDF'leriniz (pdf_test) (22 makale) | sonra | 94 | **49** | 17 | 28 | 0 | 1.4 | 0.395 | 0.313 | 10.5 |
| Daha önce indirilenler (pdf_test2) (20 makale) | önce | 102 | **39** | 25 | 38 | 0 | 5.0 | 0.295 | 0.264 | 2.8 |
| Daha önce indirilenler (pdf_test2) (20 makale) | sonra | 102 | **49** | 19 | 32 | 2 | 1.6 | 0.398 | 0.324 | 10.3 |
| Yeni rastgele (pdf_yeni) (40 makale) | önce | 182 | **70** | 37 | 75 | 0 | 5.0 | 0.311 | 0.245 | 3.3 |
| Yeni rastgele (pdf_yeni) (40 makale) | sonra | 182 | **101** | 18 | 63 | 0 | 1.1 | 0.431 | 0.341 | 9.8 |

## Bulunamayan ve kısmen bulunanların nedenleri

| Neden | Önce | Sonra |
|---|---|---|
| özette yok, yalnız gövdede | 73 | 49 |
| özette var ama ilk 40 aday havuzuna giremedi | 47 | 0 |
| iç içe | 39 | 19 |
| metinde yok | 27 | 24 |
| ek yapısı | 23 | 10 |
| sıralamada geride | 14 | 69 |
| aday olamıyor | 12 | 6 |
| gösterim süzgeci eledi | 1 | 0 |

## Sizin PDF'leriniz (pdf_test)

### 1. Siyasi İstikrar Açısından Erken Türk Devlet Geleneğinde Adalet Anlayışı ve Toplumsal Huzur

`10.16985-mtad.1898655-5762571.pdf` · 19 sayfa · özet 219 kelime

Durum: **iyi** — yazarın 6 kelimesinden 4 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 2. (önceki hâl: 4 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Türklerde hâkimiyet | ✗ | ≈ (Türkiye) | özette yok, yalnız gövdede (3 kez) |
| Türk devleti | ✓ 2. sıra | ✓ 4. sıra |  |
| kut | ✗ | ✗ | sıralamada geride (23. sıra) |
| töre | ✓ 6. sıra | ✓ 2. sıra |  |
| adalet | ✓ 1. sıra | ✓ 1. sıra |  |
| toplumsal huzur | ✓ 3. sıra | ✓ 6. sıra |  |

Öneriler: adalet · töre · İslam hukuku · Türk devletleri · Türkiye · toplumsal huzur · hukuk · siyasi istikrar · siyasal istikrar · Siyasetname

Ek öneriler: sosyal adalet

Terim işaretleme (hibrit): önce 1, şimdi 13 terim: Erken Türk devlet geleneğinde (S), Türk devlet (M), Türk devletlerinde (M), erken Türk devlet geleneğinde (S), erken dönemde (S), kut (S), siyasal düşüncesinde (M), tarihsel süreç (S), töre (M), töreye (M), yönetici (G), yöneticinin (G) …

### 2. Alzheimer, Gelir ve Sağlık Harcaması İlişkisi: Türkiye

`10.18657-yonveek.1855729-5568109.pdf` · 21 sayfa · özet 230 kelime

Durum: **iyi** — yazarın 3 kelimesinden 3 tanesi bulundu, 0 tanesi kısmen. (önceki hâl: 2 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Alzheimer | ≈ (Alzheimer hastalığı) | ✓ 3. sıra |  |
| Sağlık Harcamaları | ✓ 4. sıra | ✓ 2. sıra |  |
| Kişi Başına Gelir | ✓ 3. sıra | ✓ 5. sıra |  |

Öneriler: Alzheimer hastalığı · sağlık harcamaları · Alzheimer · kişi başına sağlık harcaması · kişi başına gelir · Türkiye · Alzheimer göstergesi · ARDL · Fourier ARDL · sağlık politikaları

Ek öneriler: sağlık yönetimi

Terim işaretleme (hibrit): önce 5, şimdi 19 terim: Fourier ARDL (M), Zaman serilerinin (M), birim kök testleri (M), birim kök testleriyle (M), ekonomik göstergelerle (M), eşbütünleşme (M), kişi başına gelir (S), kişi başına gelir düzeyiyle (S), kişi başına gelirdeki (S), makroekonomik etkilerine (M), prevalans (S), sağlık harcamaları (M) …

### 3. Algılanan Aşırı Vasıflılık ve İşten Ayrılma Niyeti İlişkisi Üzerinde İşe Adanmışlığın Düzenleyicilik Etkisi

`10.18657-yonveek.1859115-5583204.pdf` · 27 sayfa · özet 192 kelime

Durum: **iyi** — yazarın 3 kelimesinden 3 tanesi bulundu, 0 tanesi kısmen. (önceki hâl: 2 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Algılanan Aşırı Vasıflılık | ✓ 2. sıra | ✓ 2. sıra |  |
| İşe Adanmışlık | ≈ (adanmışlık) | ✓ 4. sıra |  |
| İşten Ayrılma Niyeti | ✓ 1. sıra | ✓ 1. sıra |  |

Öneriler: işten ayrılma niyeti · Algılanan aşırı vasıflılık · düzenleyicilik etkisi · işe adanmışlık · adanmışlık · işe adanma · işe yabancılaşma · basitlik · adanmışlığın düzenleyicilik etkisi · Geçerlilik

Terim işaretleme (hibrit): önce 1, şimdi 7 terim: Algılanan (S), algılanan (S), algısı (S), algısının (S), basitlik (M), hiyerarşik regresyon (S), işten ayrılma (S)

### 4. Turizm Öğrencilerinde Mesleki Kaygı ve Kariyer

`10.18657-yonveek.1865421-5612505.pdf` · 30 sayfa · özet 132 kelime

Durum: **orta** — yazarın 4 kelimesinden 2 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 2. (önceki hâl: 2 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Mesleki Kaygı | ✓ 3. sıra | ✓ 1. sıra |  |
| Gelecek Beklentisi | ✓ 4. sıra | ✗ | özette yok, yalnız gövdede (31 kez) |
| Turizm Öğrencileri | ≈ (turizm) | ✓ 2. sıra |  |
| Moderatör Etki | ≈ (moderatör) | ✗ | sıralamada geride (20. sıra) |

Öneriler: mesleki kaygı · turizm öğrencileri · turizm · kariyer · kariyer beklentisi · kaygı · gelecek kariyer beklenti · kariyer planlama · staj deneyimi · Demografik değişkenler

Ek öneriler: mesleki eğitim · sınav kaygısı · mesleki gelişim

Terim işaretleme (hibrit): önce 4, şimdi 8 terim: Trabzon (S), demografik değişkenlerin (M), kariyer planlama (G), kaygı (M), mesleki kaygı (M), mesleki kaygılarının (M), sınıf düzeyi (M), turizm öğrencilerinin (S)

### 5. Yem Bezelyesi [Pisum sativum ssp. arvense (L.) Poir.]'nin Çavdar (Secale cereale L.) ile Farklı Karışım Oranlarının Ot Verimi ve Kalitesi Üzerine Etkisinin Belirlenmesi

`10.19159-tutad.2044555-6466763.pdf` · 11 sayfa · özet 222 kelime

Durum: **orta** — yazarın 6 kelimesinden 2 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 4. (önceki hâl: 2 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Çavdar | ✓ 3. sıra | ✓ 3. sıra |  |
| yem bezelyesi | ✓ 1. sıra | ✓ 1. sıra |  |
| ham protein | ✗ | ✗ | sıralamada geride (31. sıra) |
| asit deterjanda çözünmeyen lif | ✗ | ✗ | sıralamada geride (160. sıra) |
| fosfor | ✗ | ✗ | sıralamada geride (38. sıra) |
| magnezyum | ✗ | ✗ | sıralamada geride (41. sıra) |

Öneriler: yem bezelyesi · ot verimi · çavdar · kuru ot verimi · verim · Pisum sativum ssp · Poir · NDF · Secale cereale · nispi yem değeri

Ek öneriler: tane verimi

Terim işaretleme (hibrit): önce 5, şimdi 5 terim: ADF (S), Doğu Anadolu (S), NDF (S), kuru ot verimi (G), çözünmeyen (S)

### 6. Sınır Ötesi Alışveriş Hareketliliğinin Yerel Halkın Algı ve Deneyimleri Üzerindeki Etkileri: Türkiye-Gürcistan

`10.21497-sefad.1934069-5930643.pdf` · 18 sayfa · özet 163 kelime

Durum: **orta** — yazarın 5 kelimesinden 2 tanesi bulundu, 2 tanesi kısmen; metinde olup bulunamayan 3. (önceki hâl: 0 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Sınırlar | ≈ (sınır ötesi) | ✓ 6. sıra |  |
| sınır ötesi alışveriş | ≈ (sınır ötesi) | ✓ 5. sıra |  |
| tüketim sınırı | ≈ (tüketim) | ≈ (tüketim) | sıralamada geride (87. sıra) |
| Kemalpaşa | ✗ | ✗ | sıralamada geride (43. sıra) |
| Türkiye-Gürcistan sınır bölgesi | ≈ (Türkiye-Gürcistan) | ≈ (Türkiye-Gürcistan) | özette yok, yalnız gövdede (3 kez) |

Öneriler: yerel halk · tüketim · Türkiye-Gürcistan · tüketici · sınır ötesi alışveriş · sınır · Artvin · mekân · algı · Türkiye

Ek öneriler: tüketici davranışı

Terim işaretleme (hibrit): önce 1, şimdi 7 terim: Artvin (M), Kemalpaşa (M), esnaf (M), mekânlarından (M), mekânı (M), mekânına (M), tüketici gruplarla (M)

### 7. Sahnede Eşitlik Arayışı: Senfoni Orkestralarında Toplumsal Cinsiyet Eşitsizliği ve Cam Tavan

`10.25064-mulkiye.1847081-5529618.pdf` · 35 sayfa · özet 231 kelime

Durum: **orta** — yazarın 5 kelimesinden 2 tanesi bulundu, 3 tanesi kısmen; metinde olup bulunamayan 3. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Toplumsal Cinsiyet Eşitsizliği | ≈ (toplumsal cinsiyet) | ✓ 5. sıra |  |
| Cam Tavan | ✓ 4. sıra | ✓ 3. sıra |  |
| Kadın Müzisyenler | ≈ (kadın) | ≈ (kadın) | sıralamada geride (90. sıra) |
| Kadın Şefler | ≈ (kadın) | ≈ (kadın) | özette yok, yalnız gövdede (24 kez) |
| Kadın Besteciler | ≈ (kadın) | ≈ (kadın) | sıralamada geride (41. sıra) |

Öneriler: toplumsal cinsiyet · orkestra · cam tavan · Senfoni Orkestrası · toplumsal cinsiyet eşitsizliği · senfoni · kadın · sanat · cinsiyet eşitsizliği · Türkiye

Terim işaretleme (hibrit): önce 0, şimdi 10 terim: Orkestralar (M), besteci (M), orkestra (M), orkestradan (M), orkestraların (M), orkestralarında (M), orkestrası (M), orkestrasında (M), orkestrasını (M), vakıflar (M)

### 8. Sanık Sandalyesinden Hakikat Kürsüsüne: Hikmet Kıvılcımlı'nın Legaliteyi İstismar'ında Parrhesia, Direniş ve Etik Öznellik

`10.25064-mulkiye.1975923-6133507.pdf` · 36 sayfa · özet 217 kelime

Durum: **iyi** — yazarın 5 kelimesinden 3 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 2. (önceki hâl: 2 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Parrhesia | ✓ 6. sıra | ✓ 1. sıra |  |
| Hikmet Kıvılcımlı | ≈ (Kıvılcımlı) | ✓ 9. sıra |  |
| Legaliteyi İstismar | ✓ 5. sıra | ✓ 6. sıra |  |
| Etik Öznellik | ≈ (etik) | ≈ (etik) | iç içe: 'etik' seçildiği için elendi |
| Siyasi Yargılama | ✗ | ✗ | özette yok, yalnız gövdede (6 kez) |

Öneriler: parrhesia · Kıvılcımlı · etik · Foucault · hakikat · Legaliteyi İstismar · öznellik · Hikmet · hikmet Kıvılcımlı · Marksizm

Ek öneriler: hukuk teorisi

Terim işaretleme (hibrit): önce 3, şimdi 10 terim: Foucault (M), Gramsci (M), Marksizm (M), Michel Foucault (M), iktidar (M), karşılaştırmalı okumanın (S), konumlandırması (G), misyon (S), çatışmadan (S), çatışmanın (S)

### 9. SINIF ÖĞRETMENİ ADAYLARININ GİRİŞİMCİLİK ÖZELLİKLERİNİN FARKLI DEĞİŞKENLER AÇISINDAN İNCELENMESİ

`10.37991-sosdus.2101402-6747737.pdf` · 33 sayfa · özet 176 kelime

Durum: **iyi** — yazarın 3 kelimesinden 3 tanesi bulundu, 0 tanesi kısmen. (önceki hâl: 2 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Girişimcilik | ✓ 1. sıra | ✓ 1. sıra |  |
| girişimcilik özellikleri | ≈ (girişimcilik) | ✓ 2. sıra |  |
| sınıf öğretmeni adayları | ✓ 2. sıra | ✓ 3. sıra |  |

Öneriler: girişimcilik · girişimcilik özellikleri · sınıf öğretmeni adayları · sınıf öğretmeni · öğretmen adayları · öğretmen yetiştirme · Duygusal zekâ · Eğitim Fakültesi · eğitim · Erciyes Üniversitesi

Ek öneriler: matematik öğretmen adayı · aday öğretmen · kadın girişimci · mesleki gelişim

Terim işaretleme (hibrit): önce 4, şimdi 10 terim: Eğitim Fakültesi (M), Sınıf Öğretmeni Adaylarının (S), demografik değişkenlere (M), eğitim fakültelerinde (M), sınıf öğretmeni adaylarının (S), sınıf öğretmeni adayı (S), tarama modeli (S), yüksek lisans tezinden (S), Öğretmen Adaylarına (M), öğretmen yetiştirme (G)

### 10. Z KUŞAĞI BİREYLERİN SOSYAL MEDYADA SOSYAL KİMLİK İNŞASI VE GELİŞMELERİ KAÇIRMA KORKUSU DENEYİMLERİ

`10.37991-sosdus.2102566-6753723.pdf` · 29 sayfa · özet 194 kelime

Durum: **iyi** — yazarın 5 kelimesinden 4 tanesi bulundu, 0 tanesi kısmen. (önceki hâl: 3 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Z Kuşağı | ✗ | ✓ 2. sıra |  |
| Sosyal Medya | ✓ 1. sıra | ✓ 1. sıra |  |
| Benlik Sunumu | ✓ 6. sıra | ✓ 3. sıra |  |
| FoMO | ✗ | ✗ | metinde yok |
| Kimlik İnşası | ✓ 9. sıra | ✓ 10. sıra |  |

Öneriler: sosyal medya · Z kuşağı · benlik sunumu · sosyal kimlik · Gelişmeleri Kaçırma Korkusu · sosyal kimlik inşa · GKK · korku · kimlik · kimlik inşası

Ek öneriler: sosyal medya bağımlılığı · sosyal kaygı

Terim işaretleme (hibrit): önce 8, şimdi 17 terim: Benlik Sunumu (M), Dijital çağın (S), Düzce (M), GKK (S), Sosyal Kimlik Kuramı (S), Z kuşağı (S), benlik sunumlarını (M), benlik sunumunun (M), gelişmeleri kaçırma korkusunu (S), kaygı (M), kuşağı (M), motivasyonlarıyla (S) …

### 11. Ses Eğitimi ve Diyafram Destekli Nefes Tekniklerinin Amatör Koro Üyelerinin Performans Gelişimine Etkisi: Kocaeli Örneği

`10.65692-jmfs.1859292-5584012.pdf` · 15 sayfa · özet 160 kelime

Durum: **orta** — yazarın 4 kelimesinden 1 tanesi bulundu, 2 tanesi kısmen; metinde olup bulunamayan 3. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Diyafram Destekli Nefes Teknikleri | ✗ | ✗ | sıralamada geride (28. sıra) |
| Ses Eğitimi | ✓ 2. sıra | ✓ 1. sıra |  |
| Koro Performansı | ≈ (koro) | ≈ (koro) | özette yok, yalnız gövdede (2 kez) |
| Amatör Türk Müziği Koroları | ✗ | ≈ (Türk müziği) | sıralamada geride (170. sıra) |

Öneriler: ses eğitimi · koro · korist · diyafram · amatör · amatör koro · koro eğitimi · Türk müziği · performans · içerik analizi

Terim işaretleme (hibrit): önce 2, şimdi 4 terim: içerik analizi (S), nefes yönetimi (G), nitel araştırma yöntemi (S), yarı yapılandırılmış görüşmeler (S)

### 12. Geleneksel Osmanlı Sahnesinde Trajik Bireyin Yapısal Sınırları

`10.65692-jmfs.1938737-5953449.pdf` · 12 sayfa · özet 164 kelime

Durum: **orta** — yazarın 5 kelimesinden 2 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 3. (önceki hâl: 0 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Osmanlı Sahne Sanatları | ✗ | ≈ (sahne sanatları) | özette yok, yalnız gövdede (8 kez) |
| Trajedi | ✗ | ✓ 8. sıra |  |
| Mizah | ✗ | ✓ 2. sıra |  |
| İbret | ✗ | ✗ | sıralamada geride (44. sıra) |
| Charles Taylor | ✗ | ✗ | sıralamada geride (20. sıra) |

Öneriler: Osmanlı · mizah · sahne sanatları · Namık Kemal · sosyal drama · arketip · trajik · trajedi · Osmanlı zihniyet · Şinasi

Ek öneriler: yaratıcı drama

Terim işaretleme (hibrit): önce 0, şimdi 16 terim: Aristotelesçi (M), Namık Kemal (M), Sosyal Drama (S), Tanzimat dönemiyle (S), antik Yunan (M), arketiplerin (M), mizah (S), mizahi (S), sahne sanatlarında (M), tarih yazımının (M), trajedi (M), trajedisinin (M) …

### 13. Hicaz Makamının Nazariyat Kaynakları ve Repertuvar Bağlamında İncelenmesi

`10.65692-jmfs.2036178-6424950.pdf` · 27 sayfa · özet 139 kelime

Durum: **orta** — yazarın 3 kelimesinden 1 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 1. (önceki hâl: 0 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Hicaz | ≈ (Hicaz makamını) | ✓ 3. sıra |  |
| Makam | ≈ (Hicaz makamını) | ≈ (Hicaz makamı) | iç içe: 'Hicaz makamı' seçildiği için elendi |
| Türk Müziği | ✗ | ✗ | metinde yok (kelimeleri ayrı ayrı var) |

Öneriler: Hicaz makamı · repertuvar · Hicaz · makamsal analiz · Türk mûsikîsi · nazariyat · geçki · mûsikî · perde düze · per

Ek öneriler: türk din mûsikîsi

Terim işaretleme (hibrit): önce 0, şimdi 10 terim: Türk mûsikîsi (M), makamsal (M), makamın (M), makamına (M), makamında (M), makamını (M), makamının (M), tarihsel gelişimi (G), tarihsel gelişimini (G), tarihsel süreç (S)

### 14. ÜSKÜDAR ÇINILI KÜLLIYESI'NIN YENIDEN KEŞFEDILEN BIR YAPISI

`10.66570-msdergisi.1938033-5949833.pdf` · 18 sayfa · özet 177 kelime

Durum: **orta** — yazarın 3 kelimesinden 1 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 2. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| İstanbul | ✗ | ✗ | sıralamada geride (14. sıra) |
| Üsküdar | ✓ 1. sıra | ✓ 1. sıra |  |
| Çinili Camii | ✗ | ✗ | sıralamada geride (42. sıra) |

Öneriler: Üsküdar · Osmanlı · yapı · kent morfolojisi · gecekondu · külliye · konut · Osmanlı kenti · imaret · Kösem Sultan

Ek öneriler: mimarlık tarihi

Terim işaretleme (hibrit): önce 3, şimdi 8 terim: 17. yüzyılın (M), 18. yüzyılın (M), algılanan (S), külliye peyzajlarının (M), mekânsal (M), mekânsal organizasyonunu (S), yeniden yapılandırmaktadır (G), Çinili Camii (M)

### 15. YILDIZ ÇİNİ VE PORSELEN FORMLARININ MİNYATÜR ÖLÇEKTE YENİDEN ÜRETİMİ: GELENEKSEL TEKNİKLER VE DİJİTAL YAKLAŞIM

`10.66570-msdergisi.2043469-6461474.pdf` · 16 sayfa · özet 244 kelime

Durum: **zayıf** — yazarın 6 kelimesinden 0 tanesi bulundu, 2 tanesi kısmen; metinde olup bulunamayan 6. (önceki hâl: 0 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Yıldız Çini ve Porselen Fabrikası | ✗ | ✗ | aday olamıyor: durak kelime (ve) |
| Minyatür Porselen | ≈ (porselen) | ≈ (porselen) | sıralamada geride (92. sıra) |
| 3D Modelleme | ✗ | ✗ | sıralamada geride (28. sıra) |
| Model Kalıp | ✗ | ✗ | ek yapısı: kök bulucu eşleştiremedi |
| Sütun Vazo | ✗ | ✗ | sıralamada geride (11. sıra) |
| Seramik Teknolojisi | ✗ | ≈ (seramik) | sıralamada geride (220. sıra) |

Öneriler: porselen · minyatür · Yıldız Çini · minyatür ölçeğe · sanat · Osmanlı · geleneksel · Çin · seramik · teknoloji

Ek öneriler: dijital dönüşüm

Terim işaretleme (hibrit): önce 7, şimdi 14 terim: 19. yüzyılın (M), Dijital modelleme (S), Porselen (M), Porselenleri (M), alçı (M), dijital üretim (G), görsel analiz (S), modelleme (S), porselen (M), porselen serisi (M), porselenler (M), seramik (M) …

### 16. Oğuz Atay'da Estetik Gerilimin Türler Arası Dönüşümü

`10.68813-akader.2026.158045-5788983.pdf` · 13 sayfa · özet 199 kelime

Durum: **orta** — yazarın 3 kelimesinden 1 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 2. (önceki hâl: 2 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Oğuz Atay | ≈ (Atay) | ✓ 1. sıra |  |
| Günlük | ✓ 9. sıra | ✗ | sıralamada geride (12. sıra) |
| Yazarlık | ✓ 3. sıra | ✗ | sıralamada geride (16. sıra) |

Öneriler: Oğuz Atay · Atay · özne · roman · poetika · estetik · yazma · üstkurmaca · otobiyografi · anlatı

Terim işaretleme (hibrit): önce 0, şimdi 10 terim: Foucault (M), Oğuz Atay (M), anlatıcı (M), benlik sunumunun (M), otobiyografi (M), poetik (S), roman (M), romanlarda (M), romanlarında (M), üstkurmacadan (S)

### 17. Dijital Kültür ve Eğitim

`acarindex-dijital-kultur-ve-egitim-1243817-1243817.pdf` · 30 sayfa · özet 141 kelime

Durum: **iyi** — yazarın 4 kelimesinden 3 tanesi bulundu, 0 tanesi kısmen. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Eğitim ve Teknoloji | ✗ | ✗ | metinde yok (kelimeleri ayrı ayrı var) |
| Dijital Kültür | ✓ 1. sıra | ✓ 1. sıra |  |
| Dijital Teknoloji | ✗ | ✓ 7. sıra |  |
| Eğitim Teknolojileri | ✗ | ✓ 9. sıra |  |

Öneriler: dijital kültür · içerik analizi · eğitim · Dijital Göçmenler · Dijital Yerliler · dijital oyun · dijital teknolojiler · teknoloji · Eğitim Teknolojileri · Türkiye

Ek öneriler: dijital iletişim · okul kültürü · çevrimiçi eğitim · dijital dönüşüm

Terim işaretleme (hibrit): önce 6, şimdi 6 terim: Doküman incelemesi (S), deneysel çalışmaların (S), dijital kültür (M), dijital kültürle (M), dijital kültürün (M), içerik analizi (S)

### 18. Havaalanı Acil Durum Tatbikatlarında ARFF Faaliyetleri: DHMİ Verilerinin SHT-ADP Çerçevesinde Değerlendirilmesi

`Havaalanı Acil Durum Tatbikatlarında ARFF Faaliyetleri_ DHMİ Verilerinin SHT-ADP Çerçevesinde Değerlendirilmesi[#2069738]-6591235.pdf` · 13 sayfa · özet 177 kelime

Durum: **orta** — yazarın 4 kelimesinden 1 tanesi bulundu, 3 tanesi kısmen; metinde olup bulunamayan 3. (önceki hâl: 0 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| ARFF Faaliyetleri | ≈ (ARFF) | ≈ (ARFF) | iç içe: 'ARFF' seçildiği için elendi |
| Havaalanı Acil Durumları | ≈ (havaalanı acil) | ✓ 5. sıra |  |
| Acil Durum Tatbikatları | ≈ (acil durum) | ≈ (acil durum) | iç içe: 'tatbikat' seçildiği için elendi |
| Tatbikat Planlaması | ≈ (tatbikat) | ≈ (tatbikat) | sıralamada geride (109. sıra) |

Öneriler: ARFF · DHMİ · tatbikat · SHT-ADP · havaalanı acil durum · yangın · acil durum · emniyet tedbir · havaalanı · havaalanı acil

Ek öneriler: afet yönetimi

Terim işaretleme (hibrit): önce 2, şimdi 5 terim: Acil Durum (M), acil durum (M), betimsel analizi (S), doküman incelemesi (S), sayısal ağırlığı (S)

### 19. Lise Öğrencilerinin Dijital Okuryazarlık, Dijital Bağımlılık ve Dijital İyi Oluş Düzeyleri Arasındaki İlişki

`Lise Öğrencilerinin Dijital Okuryazarlık, Dijital Bağımlılık ve Dijital İyi Oluş Düzeyleri Arasındaki İlişki[#2067403]-6579306.pdf` · 25 sayfa · özet 269 kelime

Durum: **iyi** — yazarın 3 kelimesinden 3 tanesi bulundu, 0 tanesi kısmen. (önceki hâl: 3 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Dijital bağımlılık | ✓ 1. sıra | ✓ 2. sıra |  |
| Dijital iyi oluş | ✓ 3. sıra | ✓ 1. sıra |  |
| Dijital okuryazarlık | ✓ 2. sıra | ✓ 3. sıra |  |

Öneriler: dijital iyi oluş · dijital bağımlılık · dijital okuryazarlık · lise öğrencileri · iyi oluş · bağımlılık · cinsiyet · internet · internet kullanımı · lise

Ek öneriler: sosyal medya bağımlılığı · dijital sağlık

Terim işaretleme (hibrit): önce 8, şimdi 19 terim: Dijital Bağımlılık (S), bağımlılığa (S), dijital bağımlılık (S), dijital bağımlılığın (M), dijital iyi oluş (M), dijital iyi oluş (S), dijital iyi oluşta (S), dijital iyi oluştaki (S), dijital iyi oluşu (M), dijital iyi oluşun (S), dijital iyi oluşunun (S), internet kullanım süresi (S) …

### 20. Türk Büyükelçilerinin Raporları ve Görüşleri Işığında Türk-Alman İlişkilerinin ve Türk Dış Politikasının Seyri (1930-1939)

`Türk Büyükelçilerinin Raporları ve Görüşleri Işığında Türk-Alman İlişkilerinin ve Türk Dış Politikasının Seyri (1930-1939)[#2020875]-6349618.pdf` · 14 sayfa · özet 271 kelime

Durum: **orta** — yazarın 6 kelimesinden 3 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 1. (önceki hâl: 0 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Türk-Alman İlişkileri | ✗ | ✓ 5. sıra |  |
| Türk Dış Politikası | ✗ | ✓ 3. sıra |  |
| Büyükelçi Raporları | ✗ | ✓ 10. sıra |  |
| Nasyonal Sosyalizm | ✗ | ✗ | metinde yok |
| Diplomatik Arşiv | ≈ (diplomatik) | ✗ | sıralamada geride (49. sıra) |
| Ekonomik Bağımlılık | ✗ | ✗ | metinde yok (kelimeleri ayrı ayrı var) |

Öneriler: Türkiye · Almanya · türk dış politikası · Büyükelçi · türk-alman ilişkileri · dış politika · Türk Büyükelçisi · Ankara · Berlin · büyükelçi raporları

Ek öneriler: ıı. dünya savaşı · ikinci dünya savaşı · alman dili

Terim işaretleme (hibrit): önce 0, şimdi 9 terim: Hamdi Arpağ (S), Hitler (M), algısına (S), algıyı (S), basını (S), basının (S), büyükelçi (S), büyükelçilerinin (S), denetime (G)

### 21. TÜRKİYE'DE TARIM, ORMAN ALANLARI VE ÇEVRE İLİŞKİSİ

`TÜRKİYE’DE TARIM, ORMAN ALANLARI VE ÇEVRE İLİŞKİSİ[#1270734]-3034428.pdf` · 10 sayfa · özet 202 kelime

Durum: **orta** — yazarın 5 kelimesinden 2 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 2. (önceki hâl: 2 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Tarım Sektörü | ≈ (tarım) | ≈ (tarım) | özette yok, yalnız gövdede (8 kez) |
| Ormanlık Alanlar | ✗ | ✗ | sıralamada geride (47. sıra) |
| Çevre Kirliliği | ✓ 4. sıra | ✓ 5. sıra |  |
| Zaman Serisi Analizleri | ✗ | ✗ | metinde yok (kelimeleri ayrı ayrı var) |
| Türkiye | ✓ 1. sıra | ✓ 8. sıra |  |

Öneriler: tarımsal katma değer · orman alanları · iktisadi büyüme · ekolojik ayak izi · çevre kirliliği · enerji tüketimi · çevre · Türkiye · tarım · ARDL

Ek öneriler: ormancılık politikası

Terim işaretleme (hibrit): önce 7, şimdi 17 terim: ARDL (M), DOLS (M), Emisyona (S), En Küçük Kareler (M), Eşbütünleşik Regresyon (S), Küreselleşme (S), emisyona (S), eşbütünleşme (M), iklim değişikliği (S), iktisadi büyüme (S), karbon emisyonunun (M), kentleşme (M) …

### 22. Üniversite Öğrencilerinde Yaşam Memnuniyetinin Yordayıcıları: Bilinçli Farkındalık ve Empati

`Üniversite Öğrencilerinde Yaşam Memnuniyetinin Yordayıcıları_ Bilinçli Farkındalık ve Empati[#1935005]-5934954.pdf` · 12 sayfa · özet 268 kelime

Durum: **iyi** — yazarın 3 kelimesinden 3 tanesi bulundu, 0 tanesi kısmen. (önceki hâl: 3 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Bilinçli farkındalık | ✓ 1. sıra | ✓ 1. sıra |  |
| Empati | ✓ 4. sıra | ✓ 3. sıra |  |
| Yaşam memnuniyeti | ✓ 2. sıra | ✓ 2. sıra |  |

Öneriler: bilinçli farkındalık · yaşam memnuniyeti · empati · üniversite öğrencileri · yaşam doyumu · veri Analizi · kadın · Empathy · Mindfulness · eğitim

Ek öneriler: yaşam tatmini

Terim işaretleme (hibrit): önce 7, şimdi 17 terim: Empathy (M), Empati (M), Life Satisfaction (M), University Students (M), empati (M), empatinin (M), empatiye (M), ilişkisel becerilerle (S), ilişkisel tarama (S), korelasyon analizi (S), nicel araştırma (M), veri toplama (S) …


## Daha önce indirilenler (pdf_test2)

### 1. Dârü'l-fünûn Özelinde Osmanlı'dan Cumhuriyet'e Yüksek Din Eğitiminin Kurumsal Dönüşümü

`dergipark-1715288.pdf` · 21 sayfa · özet 177 kelime

Durum: **orta** — yazarın 5 kelimesinden 2 tanesi bulundu, 2 tanesi kısmen; metinde olup bulunamayan 2. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Din Eğitimi | ✓ 5. sıra | ✓ 1. sıra |  |
| Dârü'l-fünûn | ≈ (Dârü) | ✓ 2. sıra |  |
| Dârü'l-fünûn Ulûm-i Âliye-i Dîniyye Şubesi | ✗ | ✗ | metinde yok (kelimeleri ayrı ayrı var) |
| Dârü'l-fünûn İlâhiyat Fakültesi | ≈ (İlâhiyat Fakültesi) | ≈ (Dârü'l-fünûn) | sıralamada geride (94. sıra) |
| Cumhuriyet Dönemi | ≈ (Cumhuriyet) | ≈ (Cumhuriyet) | iç içe: 'Cumhuriyet' seçildiği için elendi |

Öneriler: din eğitimi · Dârü'l-fünûn · yüksek din eğitimi · Osmanlı · kurumsal dönüşüm · İlahiyat Fakültesi · medrese · Dârü'l-fünûn özelinde · eğitim yönetimi · Cumhuriyet

Terim işaretleme (hibrit): önce 1, şimdi 13 terim: Cumhuriyet döneminde (S), doküman inceleme (G), erken Cumhuriyet dönemi (S), eğitim politikaları (M), eğitim politikalarının (M), eğitim reformları (S), eğitim yapılarının (M), kurumsal dönüşümüne (S), kurumsal dönüşümünü (S), kurumsallaşma (S), medrese (M), yapısal kırılmaları (S) …

### 2. INFLUENCER'IN İÇERİK VE KİTLE STRATEJİLERİ: TİKTOK ÜZERİNE BİR ARAŞTIRMA

`dergipark-1773917.pdf` · 30 sayfa · özet 192 kelime

Durum: **orta** — yazarın 5 kelimesinden 2 tanesi bulundu, 2 tanesi kısmen; metinde olup bulunamayan 2. (önceki hâl: 2 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| İletişim Çalışmaları | ≈ (iletişim) | ≈ (iletişim) | özette yok, yalnız gövdede (1 kez) |
| Tiktok | ✓ 1. sıra | ✓ 1. sıra |  |
| Fenomen İletişimi | ≈ (iletişim) | ≈ (iletişim) | metinde yok (kelimeleri ayrı ayrı var) |
| Etkileşim | ✗ | ✗ | özette yok, yalnız gövdede (39 kez) |
| Dijital PR | ✓ 5. sıra | ✓ 5. sıra |  |

Öneriler: TikTok · hikaye anlatıcılığı · influencer · iletişim · dijital PR · Influencer · dijital hikâye anlatıcılığı · diyalojik iletişim · marka · dijital hikâye

Ek öneriler: dijital pazarlama

Terim işaretleme (hibrit): önce 2, şimdi 14 terim: Marka (M), TikTok (M), algı (S), algısından (S), dinamik ekosisteminde (S), hedef kitle (M), hikâye (M), içerik entegrasyonu (S), içerik üretiminin (G), marka entegrasyon (S), markalama (M), nitel içerik analizi (S) …

### 3. NESÎMÎ'NİN FARSÇA DİVAN'INDA GEÇEN MİTOLOJİK ŞAHISLAR

`dergipark-1786085.pdf` · 19 sayfa · özet 138 kelime

Durum: **iyi** — yazarın 5 kelimesinden 4 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 1. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Türk İslâm Edebiyatı | ✗ | ✓ (ek) 2. sıra |  |
| Divan Edebiyatı | ≈ (Divan) | ≈ (Divan) | iç içe: 'Divan' seçildiği için elendi |
| Nesîmî | ✓ 1. sıra | ✓ 1. sıra |  |
| Farsça Divan | ≈ (Farsça) | ✓ 2. sıra |  |
| Mitolojik Şahıslar | ≈ (mitolojik) | ✓ 6. sıra |  |

Öneriler: Nesîmî · Farsça Divan · Hurûfîlik · Divan · şiir · Mitolojik Şahıslar · tasavvuf · Şahnâme · mitoloji · hz. ali

Ek öneriler: fars dili · türk islam edebiyatı

Terim işaretleme (hibrit): önce 0, şimdi 6 terim: Nesîmî (M), mitolojik (M), tasavvufî (G), tenkitli (M), çevirileri (M), şiirlerinde (M)

### 4. Hollanda Katoliklerinde İlköğretim Seviyesinde Din Eğitimi: Het Wespennest Okulu Örneği

`dergipark-1838509.pdf` · 19 sayfa · özet 180 kelime

Durum: **iyi** — yazarın 5 kelimesinden 4 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 1. (önceki hâl: 4 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Din Eğitimi | ✓ 1. sıra | ✓ 1. sıra |  |
| Katolik | ✓ 3. sıra | ✓ 4. sıra |  |
| Hollanda | ✓ 2. sıra | ✓ 2. sıra |  |
| İlköğretim | ≈ (ilköğretim seviyesi) | ✓ 9. sıra |  |
| Catechese | ✓ 6. sıra | ✗ | sıralamada geride (16. sıra) |

Öneriler: din eğitimi · Hollanda · okul · Katolik · Katolik Kilisesi · Het Wespennest okul · kilise · Nitel Araştırma · ilköğretim · vakıf

Ek öneriler: din öğretimi · yaygın din eğitimi

Terim işaretleme (hibrit): önce 14, şimdi 12 terim: Katolik okullarında (M), Kilisesi (M), Nitel araştırma yöntemi (S), Protestan (M), Yahudi (M), eğitim kurumlarının (S), eğitim kurumu (S), eğitim modeli (S), eğitim modelinin (S), kutlamaların (S), vakıflara (M), özel okullardan (M)

### 5. 2000'Lİ YILLARDA TÜRK MİLLİYETÇİLİĞİNİN DÖNÜŞÜM SEYRİ

`dergipark-1857216.pdf` · 24 sayfa · özet 140 kelime

Durum: **zayıf** — yazarın 4 kelimesinden 1 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 1. (önceki hâl: 0 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| İdeoloji | ✗ | ✗ | sıralamada geride (14. sıra) |
| Türk Milliyetçiliği | ≈ (yılların Türk milliyetçiliğinin) | ✓ 1. sıra |  |
| Milliyetçi Hareket Partisi | ✗ | ✗ | metinde yok |
| CB Hükümet Sistemi | ✗ | ✗ | metinde yok |

Öneriler: Türk milliyetçiliği · milliyetçilik · Türk muhafazakârlığı · merkezileşme · Avrupa Birliği · küreselleşme · osmanlı · Kürt sorunu · Cumhur İttifakı · AK Parti

Ek öneriler: nationalism

Terim işaretleme (hibrit): önce 3, şimdi 8 terim: Kürt sorununun (M), kaygı (M), küreselleşmenin (S), merkezileşme (M), siyasetinin (S), uzlaşmalar (S), vizyonunu (S), yapısal değişime (S)

### 6. Musa Eroğlu'nun Seslendirdiği Türkülerde Deyimlerin Kullanım Sıklığı ve Ortaklıkları

`dergipark-1924609.pdf` · 20 sayfa · özet 210 kelime

Durum: **iyi** — yazarın 5 kelimesinden 4 tanesi bulundu, 0 tanesi kısmen. (önceki hâl: 4 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Türkü | ✓ 3. sıra | ✓ 3. sıra |  |
| deyim | ✓ 1. sıra | ✓ 1. sıra |  |
| Musa Eroğlu | ✓ 2. sıra | ✓ 2. sıra |  |
| söz varlığı | ✓ 7. sıra | ✓ 5. sıra |  |
| kültür aktarımı | ✗ | ✗ | metinde yok (kelimeleri ayrı ayrı var) |

Öneriler: deyim · Musa Eroğlu · Türkiye · Albümin · söz varlığı · seslendirdiği türküler · halk müziği · göç · Türk halk müziği · Kullanım Sıklığı

Ek öneriler: atasözü

Terim işaretleme (hibrit): önce 1, şimdi 13 terim: Deyimler (M), Deyimlerin (M), Kuzum (M), Türk halk müziği (S), alfabetik kodlar (M), ağız (S), deyim (M), deyimin (M), deyiminin (M), deyimler (M), deyimleri (M), deyimlerin (M) …

### 7. Siyer İlminde Yeni Bir Anlatının İmkânı: Süleyman b. Tarhân'ın (öl. 143/760-61) Kitâbü Sîreti Rasûlillâh'ında Hz. Peygamber'in Mekke'den Çıkışı

`dergipark-1929532.pdf` · 19 sayfa · özet 247 kelime

Durum: **zayıf** — yazarın 5 kelimesinden 1 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 4. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| İslam Tarihi | ✗ | ✗ | sıralamada geride (13. sıra) |
| Süleyman b. Tarhân | ✗ | ✗ | ek yapısı: kök bulucu eşleştiremedi |
| Kitâbü Sîreti Rasûlillâh | ✓ 7. sıra | ✓ 7. sıra |  |
| Hicret | ✗ | ✗ | sıralamada geride (14. sıra) |
| Hz. Peygamber'in Mekke'den Çıkışı | ✗ | ✗ | aday olamıyor: 4 kelimeden uzun |

Öneriler: siyer · Tarhân · Mekke · peygamber · rivayet · Taberî · Kitâbü Sîreti Rasûlillâh · Sîret · İbn Hişâm · anlatı

Ek öneriler: hz. peygamber · dinler tarihi · hz. muhammed · hz. ömer · ibn sînâ

Terim işaretleme (hibrit): önce 2, şimdi 15 terim: Biatı (M), Manastırı (S), Mekke (M), Nitel araştırma yöntemlerinden (S), Taberî (S), biatları (M), doküman analizi (S), erken dönem (S), erken döneme (S), fıkıh (M), siyer (M), tenkidi (M) …

Uyarı: Özet başlığı metinle eşleştirilemedi; giriş öncesindeki ilk Türkçe paragraf özet sayıldı.

### 8. ÇOKLU HEKİM BAŞVURUSUNUN SAĞLIK SİSTEMİNE EKONOMİK ETKİLERİ

`dergipark-1929550.pdf` · 24 sayfa · özet 174 kelime

Durum: **iyi** — yazarın 3 kelimesinden 2 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 1. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Çoklu Hekim Başvurusu | ✓ 2. sıra | ✓ 5. sıra |  |
| Sağlık Harcamaları | ✗ | ≈ (sağlık) | özette yok, yalnız gövdede (24 kez) |
| Sağlık | ≈ (sağlık sistemleri) | ✓ 4. sıra |  |

Öneriler: sağlık sistemi · sağlık ekonomisi · sağlık okuryazarlığı · sağlık · çoklu hekim başvurusu · hekim · hasta güvenliği · çoklu hekim · iletişim · ekonomik etki

Ek öneriler: sağlık politikası

Terim işaretleme (hibrit): önce 0, şimdi 6 terim: birinci basamak (S), hasta güvenliğinin (G), ilaç etkileşimleri (M), sağlık kaynaklarının (M), sağlık sistemi (S), sağlık sistemine (S)

### 9. Arapça Üzerinden Türkçeye Geçen “Kandil” Kelimesinin Anlamsal Dönüşümü: Osmanlı-Türk Kültürel Bağlamında Bir İnceleme

`dergipark-1931100.pdf` · 24 sayfa · özet 239 kelime

Durum: **orta** — yazarın 6 kelimesinden 3 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 1. (önceki hâl: 2 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Arap dili ve belâgatı | ✗ | ✓ (ek) 1. sıra |  |
| “Kandil” | ✓ 2. sıra | ✓ 1. sıra |  |
| anlamsal değişim | ≈ (anlamsal) | ✗ | özette yok, yalnız gövdede (1 kez) |
| Osmanlı Türkçesi | ✓ 4. sıra | ✓ 7. sıra |  |
| kültürel dilbilim | ✗ | ✗ | metinde yok (kelimeleri ayrı ayrı var) |
| dinî söylem | ≈ (dinî) | ≈ (din) | metinde yok |

Öneriler: Kandil · Arapça · din · dönüşüm · Osmanlı · Türkçe · Osmanlı Türkçesi · kelime · anlam · kültürel bağlam

Ek öneriler: arap dili ve belagatı · kavramsal anlama

Terim işaretleme (hibrit): önce 3, şimdi 13 terim: Anlam değişimini (G), Arapça (M), Arapçadaki (M), Osmanlı dönemi (S), Türk kültüründe (M), anlam değişimini (G), anlam dönüşümünün (S), deyimleşme (M), karşılaştırmalı çalışmalara (S), kurumsallaşma (S), ritüel (M), tarihsel süreçte (S) …

### 10. Recez Şairi Accâc: Arap Edebiyatındaki Yeri ve Şiirlerinin Lügatlardaki İstişhâd Yönü

`dergipark-1931149.pdf` · 26 sayfa · özet 227 kelime

Durum: **orta** — yazarın 5 kelimesinden 2 tanesi bulundu, 3 tanesi kısmen; metinde olup bulunamayan 2. (önceki hâl: 2 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Arap Dili ve Belâgatı | ✗ | ≈ (Arap dili) | özette yok, yalnız gövdede (1 kez) |
| Arap Şiiri | ≈ (şiir) | ≈ (şiir) | özette yok, yalnız gövdede (6 kez) |
| Recez | ✓ 2. sıra | ✓ 8. sıra |  |
| Accâc | ✓ 3. sıra | ✓ 2. sıra |  |
| Lügavî İstişhâd | ≈ (istişhâd) | ≈ (istişhâd) | metinde yok |

Öneriler: istişhâd · Accâc · şiir · Arap Edebiyatı · şair · Arap dili · recez şairi · Recez · edebiyat · Arap

Ek öneriler: türk islam edebiyatı

Terim işaretleme (hibrit): önce 2, şimdi 14 terim: Arap edebiyatındaki (M), Asmaî (S), doküman analizine (S), kaside (M), lafızlar (M), lügat (M), lügatlarda (M), lügatlarındaki (M), nitel araştırma yöntemleri (S), İmruülkays (S), şerhlerini (M), şiirleri (M) …

### 11. II. Abdülhamid'in İslam Birliği Politikasının Nâsıreddin Şah İran'ındaki Yansımaları

`dergipark-1934761.pdf` · 25 sayfa · özet 175 kelime

Durum: **iyi** — yazarın 5 kelimesinden 5 tanesi bulundu, 0 tanesi kısmen. (önceki hâl: 4 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| İran | ✓ 4. sıra | ✓ 3. sıra |  |
| Osmanlı Devleti | ✗ | ✓ 5. sıra |  |
| İslam Birliği | ✓ 1. sıra | ✓ 1. sıra |  |
| Nâsıreddin Şah | ✓ 2. sıra | ✓ 2. sıra |  |
| Kaçarlar | ✓ 9. sıra | ✓ 4. sıra |  |

Öneriler: İslam Birliği · Nâsıreddin Şah · İran · Kaçar · Osmanlı devleti · Siyaset · Osmanlı · Şeyhürreis · İttihad-ı İslam · ıı. abdülhamid

Ek öneriler: abdülhamid ıı · ıı. meşrutiyet · islam tarihi

Terim işaretleme (hibrit): önce 1, şimdi 8 terim: Kaçar (M), Nâsıreddin Şah dönemindeki (S), Nâsıreddin Şah yönetiminin (G), Osmanlı Devleti (G), siyasete (S), siyasetini (S), tutum (M), İranlı (M)

### 12. Fıkhî Açıdan Evlilikte Kadın Eşle Zorla Cinsel Birlikteliğin Nitelikli Cinsel Saldırı Suçu Olarak Değerlendirilmesi

`dergipark-1941555.pdf` · 22 sayfa · özet 223 kelime

Durum: **iyi** — yazarın 6 kelimesinden 4 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 2. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| İslâm Hukuku | ✗ | ✓ 9. sıra |  |
| Fıkıh | ✗ | ✓ 10. sıra |  |
| Evlilik | ✗ | ✓ 3. sıra |  |
| Kadın | ≈ (kadın eş) | ✓ 5. sıra |  |
| Cinsel İlişki | ✓ 10. sıra | ✗ | sıralamada geride (29. sıra) |
| Cinsel | ≈ (zorla cinsel) | ≈ (cinsel saldırı) | sıralamada geride (32. sıra) |

Öneriler: cinsel saldırı · saldırı suçu · evlilik · zorla cinsel · kadın · suç · koca · hayız · İslâm hukuk · fıkıh

Ek öneriler: cinsel istismar · aile içi şiddet · kadına yönelik şiddet · kadın hakları

Terim işaretleme (hibrit): önce 2, şimdi 6 terim: Yargıtay kararlarına (M), cinsel fiillere (M), fıkıh (M), suç (M), suçu (M), suçun (M)

### 13. İslâm Hukuku Açısından Fikrî Mülkiyet Hukuku ve Yeni Gelişmeler

`dergipark-1961235.pdf` · 15 sayfa · özet 141 kelime

Durum: **iyi** — yazarın 5 kelimesinden 4 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 1. (önceki hâl: 5 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| İslâm Hukuku | ✓ 1. sıra | ✓ 1. sıra |  |
| Fikrî Mülkiyet | ✓ 2. sıra | ✓ 2. sıra |  |
| Telif Hakkı | ✓ 7. sıra | ✓ 9. sıra |  |
| Dijitalleşme | ✓ 10. sıra | ✗ | özette yok, yalnız gövdede (4 kez) |
| Yapay Zekâ | ✓ 3. sıra | ✓ 4. sıra |  |

Öneriler: İslam hukuku · fikrî mülkiyet · fikrî mülkiyet hukuku · yapay zekâ · fıkıh · maslahat · dijital yayıncılık · isnad · telif hakkı · telif hukuku

Ek öneriler: osmanlı hukuku · tefsir

Terim işaretleme (hibrit): önce 1, şimdi 6 terim: fıkıh (M), içerik üretiminin (G), maslahat (S), yapay zekâ (S), örf (S), İslâm hukuku (G)

### 14. Beyânu'l-Hak Tefsirinde Tasavvufî Unsurlar: M. Zeki Duman'ın Yorum Metoduna Bir Bakış

`dergipark-1971731.pdf` · 24 sayfa · özet 146 kelime

Durum: **orta** — yazarın 5 kelimesinden 1 tanesi bulundu, 3 tanesi kısmen; metinde olup bulunamayan 4. (önceki hâl: 0 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Tasavvufî Yorum | ≈ (tasavvufî) | ≈ (Tasavvuf) | iç içe: 'Tasavvuf' seçildiği için elendi |
| Beyânu'l-Hak | ≈ (Beyânu) | ✗ | sıralamada geride (19. sıra) |
| M. Zeki Duman | ≈ (zeki Duman) | ≈ (zeki Duman) | ek yapısı: kök bulucu eşleştiremedi |
| İşârî Tefsir | ≈ (tefsir) | ≈ (tefsir) | iç içe: 'tefsir' seçildiği için elendi |
| Kur'an | ≈ (Kur) | ✓ 3. sıra |  |

Öneriler: tefsir · Tasavvuf · Kur'an · yorum · zeki Duman · ahlak · fütüvvet · marifetullah · havf · Müfessir

Ek öneriler: din psikolojisi · eleştirel düşünme · kavramsal anlama · islam hukuku

Terim işaretleme (hibrit): önce 0, şimdi 9 terim: Beyânu (M), Kur'ân (S), ahlâk (M), ahlâkî (M), nefs (M), nüzûl (M), tarihsel süreç (S), tasavvufun (G), tasavvufî (G)

### 15. Kolorektal Histopatolojide Tarayıcılar Arası Genellemede Frekans-Farkında Modüller ve Renk Normalizasyonu Stratejileri Gerçekten Katkı Sağlıyor mu? Çok-Tohumlu Bir Değerlendirme

`dergipark-2002976.pdf` · 10 sayfa · özet 197 kelime

Durum: **zayıf** — yazarın 5 kelimesinden 1 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 4. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Hesaplamalı Patoloji | ✗ | ✗ | özette yok, yalnız gövdede (3 kez) |
| Alan Kayması | ✗ | ✗ | sıralamada geride (164. sıra) |
| Tekrarlanabilirlik | ✗ | ✗ | ek yapısı: kök bulucu eşleştiremedi |
| Renk Normalizasyonu | ≈ (normalizasyon) | ≈ (normalizasyon) | sıralamada geride (43. sıra) |
| Derin Öğrenme | ✓ 1. sıra | ✓ 1. sıra |  |

Öneriler: derin öğrenme · histopatoloji · normalizasyon · frekans-farkında · strateji · renk · evrişimli sinir ağı · CFN · eğitim · karışık eğitim

Terim işaretleme (hibrit): önce 7, şimdi 7 terim: CFN (S), ablasyonla (S), derin öğrenme (S), evrişimli sinir ağı (S), normalizasyonu (S), sınıflandırması (G), veri seti (M)

### 16. Uygur Atasözlerinin Söylem ve Bağlam Analizi: Kim, Kime, Kime Karşı Söylüyor?

`dergipark-2003215.pdf` · 21 sayfa · özet 169 kelime

Durum: **zayıf** — yazarın 6 kelimesinden 1 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 4. (önceki hâl: 0 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Uygur Atasözleri | ≈ (atasözleri) | ≈ (Uygur) | sıralamada geride (30. sıra) |
| Söylem Analizi | ≈ (söylem) | ✓ 5. sıra |  |
| Sosyal İletişim | ✗ | ✗ | sıralamada geride (41. sıra) |
| Söyleyen-Söylenen İlişkisi | ✗ | ✗ | ek yapısı: kök bulucu eşleştiremedi |
| Toplumsal Hiyerarşi | ✗ | ✗ | metinde yok (kelimeleri ayrı ayrı var) |
| Sözlü Kültür | ✗ | ✗ | sıralamada geride (16. sıra) |

Öneriler: Uygur · atasözleri · söylem · toplumsal cinsiyet · söylem analizi · atasözü · folklor · toplum · ahlak · aile

Ek öneriler: eleştirel söylem analizi

Terim işaretleme (hibrit): önce 2, şimdi 17 terim: Uygur (M), Uygur toplumundaki (M), aile içi ilişkiler (M), atasözleri (M), atasözlerini (M), atasözlerinin (M), atasözünün (M), folklor (M), nasihat (M), sosyal etkileşim (M), sosyal hiyerarşi (M), sosyal normlara (M) …

### 17. Türk Dünyasında Dijital Adlandırma Pratikleri: Sosyal Medya Kullanıcı Adlarında Kültürel Bellek ve Kimlik

`dergipark-2003508.pdf` · 8 sayfa · özet 248 kelime

Durum: **iyi** — yazarın 5 kelimesinden 3 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 1. (önceki hâl: 3 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Ad bilimi | ✓ 10. sıra | ✓ 4. sıra |  |
| Kültürel bellek | ✓ 6. sıra | ✓ 3. sıra |  |
| Sosyal medya | ✓ 1. sıra | ✓ 1. sıra |  |
| Dijital bellek | ✗ | ≈ (bellek) | metinde yok (kelimeleri ayrı ayrı var) |
| Paragon | ✗ | ✗ | sıralamada geride (94. sıra) |

Öneriler: sosyal medya · kullanıcı adı · kültürel bellek · ad bilimi · adlandırma · bellek · yeni medya · kimlik · medya · izlenim yönetimi

Ek öneriler: sosyal ağlar

Terim işaretleme (hibrit): önce 6, şimdi 15 terim: Ad bilimi (G), Sosyal medya (M), Twitter (M), Yeni medya (M), ad bilimi (G), benlik sunumu (M), dijital kültür/bellek (M), izlenim yönetimi (G), kodlama (S), kültürel belleğin (M), mekânlar (M), mizah (S) …

### 18. Radyo Dergiciliğinde Bir Döneme Damgasını Vuran Yayın: Resimli Radyo Dünyası

`dergipark-2009878.pdf` · 20 sayfa · özet 209 kelime

Durum: **zayıf** — yazarın 5 kelimesinden 1 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 4. (önceki hâl: 2 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Kadın İmajı | ✗ | ✗ | sıralamada geride (54. sıra) |
| Popüler Kültür | ✗ | ✗ | özette yok, yalnız gövdede (9 kez) |
| Radyo Dergiciliği | ✓ 9. sıra | ≈ (Radyo) | sıralamada geride (93. sıra) |
| Resimli Radyo Dünyası | ✓ 1. sıra | ✓ 1. sıra |  |
| Tüketim Kültürü | ✗ | ✗ | özette yok, yalnız gövdede (3 kez) |

Öneriler: Resimli Radyo Dünyası · radyo dergisi · Radyo · Radyo Dünyası · Türkiye · radyo haberleri · yayın · dergi · İstanbul · reklam

Terim işaretleme (hibrit): önce 2, şimdi 12 terim: Radyo (S), Radyosunun (S), algılarda (S), bestekârlar (M), değişim ve dönüşüm (S), imajı (S), radyo (S), radyolardan (S), radyonun (S), radyosundaki (S), reklamlar (M), televizyon (S)

Uyarı: Özet başlığı metinle eşleştirilemedi; giriş öncesindeki ilk Türkçe paragraf özet sayıldı.

### 19. Bir Dönemin Analizi: 12 Mart Öncesinde Sol Polarizasyon, Ordu ve Cuntalar

`dergipark-2096554.pdf` · 20 sayfa · özet 154 kelime

Durum: **orta** — yazarın 6 kelimesinden 3 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 3. (önceki hâl: 2 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Anayasa | ✓ 1. sıra | ✓ 5. sıra |  |
| İhtilal | ✗ | ✗ | sıralamada geride (13. sıra) |
| Kemalizm | ✗ | ✓ 7. sıra |  |
| Muhtıra | ✗ | ✗ | özette yok, yalnız gövdede (2 kez) |
| Ordu | ✓ 2. sıra | ✓ 4. sıra |  |
| Sosyalizm | ✗ | ✗ | özette yok, yalnız gövdede (11 kez) |

Öneriler: Türkiye · Türk Silahlı Kuvvetleri · radikalizm · ordu · anayasa · polarizasyon · Kemalizm · üniversite gençliği · Soğuk Savaş · Millî Demokratik Devrim

Terim işaretleme (hibrit): önce 1, şimdi 7 terim: Ana fikir (M), Türk Silahlı (M), Türk toplumunu (S), ihtilalinin (M), radikalizmi (S), radikalizmin (S), siyaset (S)

### 20. (2008), 25–44. — Belirtilen künyede böyle bir makaleye ulaşılamamıştır. 3. Yapıcı, Asım. “Deprem, Dindarlık ve Ölüm Kaygısı: 1999 Depremi Sonrası Bir Araştırma”. Çukurova

`dergipark-2100451.pdf` · 23 sayfa · özet 270 kelime

Durum: **orta** — yazarın 6 kelimesinden 3 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 3. (önceki hâl: 3 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Din Sosyolojisi | ✗ | ✗ | özette yok, yalnız gövdede (2 kez) |
| Dindarlık | ✓ 1. sıra | ✓ 1. sıra |  |
| Afet | ✓ 3. sıra | ✓ 4. sıra |  |
| Travma | ✓ 4. sıra | ✓ 5. sıra |  |
| Başa Çıkma | ✗ | ≈ (Dini başa çıkma) | iç içe: 'Dini başa çıkma' seçildiği için elendi |
| Onarıcı | ✗ | ✗ | sıralamada geride (42. sıra) |

Öneriler: dindarlık · deprem · Ölüm Kaygısı · afet · travma · Türkiye · Asım · Dini başa çıkma · kaygı · ölüm

Ek öneriler: kahramanmaraş earthquakes

Terim işaretleme (hibrit): önce 9, şimdi 12 terim: Deprem (S), Depremle (S), Malatya (S), başa çıkmalarında (G), deprem (S), depremzedeler (S), medeni durum (M), nitel araştırma yöntemiyle (S), travmaları (S), travmaların (S), travmayla (S), travmayı (S)


## Yeni rastgele (pdf_yeni)

### 1. Türkiye'de Okul Öncesi Dönemde Dijital Medya Araştırmaları: 2014-2024 Yıllarına İlişkin Bir İnceleme

`dergipark-1701215.pdf` · 31 sayfa · özet 336 kelime

Durum: **orta** — yazarın 4 kelimesinden 2 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 2. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Okul öncesi dönem | ≈ (okul öncesi) | ✓ 2. sıra |  |
| Dijital medya | ✓ 1. sıra | ✓ 1. sıra |  |
| Sistematik derleme | ✗ | ✗ | özette yok, yalnız gövdede (5 kez) |
| Medya kullanımı | ✗ | ✗ | sıralamada geride (84. sıra) |

Öneriler: dijital medya · okul öncesi dönem · Türkiye · Çocuk · okul öncesi · dijital oyun · medya araştırmaları · içerik analizi · lisansüstü eğitim · Tez

Ek öneriler: erken çocukluk eğitimi · okul öncesi öğretmen adayları · dijital iletişim

Terim işaretleme (hibrit): önce 9, şimdi 18 terim: Dijital Medya (M), Dijital Oyun Bağımlılık (S), Hedef kitle (M), Problem Çözme Becerileri (M), Ulusal Tez Merkezi (S), Veri toplama (S), Yükseköğretim Kurulu (S), anahtar kelimeler (M), betimsel içerik analizi (S), deneysel çalışmalarla (S), dijital medya (M), doktora tezi (G) …

### 2. Kübik Perovskit Yapıdaki PbTiO₃ Kristalin DFT ile Elektronik, Mekanik ve Optik Özelliklerinin İncelenmesi

`dergipark-1769138.pdf` · 13 sayfa · özet 202 kelime

Durum: **orta** — yazarın 3 kelimesinden 1 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 2. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| PbTiO₃ | ✓ 2. sıra | ✓ 1. sıra |  |
| Yoğunluk Fonksiyonel Teorisi | ✗ | ✗ | sıralamada geride (12. sıra) |
| Mekanik | ✗ | ✗ | sıralamada geride (83. sıra) |

Öneriler: PbTiO₃ · DFT · elektronik · PbTiO₃ kristali · Optik Özellikler · fonon · perovskit · kübik · GGA-PBE · kırılma indisi

Terim işaretleme (hibrit): önce 8, şimdi 8 terim: DFT (S), Fonon (S), LDA (M), Poisson oranı (M), fonon (S), kayıp fonksiyonu (S), optimizasyon (G), yoğunluk fonksiyonel teorisi (M)

### 3. TASARIMDA RENK SEÇİMİNİ ETKİLEYEN KRİTERLER

`dergipark-1772097.pdf` · 12 sayfa · özet 69 kelime

Durum: **iyi** — yazarın 3 kelimesinden 3 tanesi bulundu, 0 tanesi kısmen. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Renk | ✓ 1. sıra | ✓ 1. sıra |  |
| Renk Seçimini Etkileyen Kriterler | ≈ (seçimini etkileyen kriterler) | ✓ 5. sıra |  |
| Tasarım | ✗ | ✓ 4. sıra |  |

Öneriler: renk · mekan · inanç · tasarım · renk seçimini etkileyen kriterler · gelenek · Psikolojik Etki · anlam · seçimini etkileyen kriterler · seçim

Terim işaretleme (hibrit): önce 0, şimdi 5 terim: moda (S), psikolojik etkileri (M), renk seçiminde (G), renk seçimini (G), toplumsal yargılar (M)

### 4. Avusturya Hukukundaki Düzenleme Işığında Yenidoğan Çocuğun Doğum Yapan Kadın Tarafından Öldürülmesi

`dergipark-1773330.pdf` · 17 sayfa · özet 141 kelime

Durum: **zayıf** — yazarın 3 kelimesinden 0 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 3. (önceki hâl: 0 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Yenidoğan Çocuğun Öldürümesi | ✗ | ✗ | özette yok, yalnız gövdede (1 kez) |
| Kusur Yeteneği | ✗ | ✗ | sıralamada geride (31. sıra) |
| Avusturya Ceza Hukuku | ≈ (Ceza Hukuku) | ✗ | özette yok, yalnız gövdede (4 kez) |

Öneriler: Avusturya · yenidoğan · doğum · toplumsal cinsiyet · suç · kadın · toplumsal cinsiyet eşitliği · gebeliğin sonlandırılması · Türkiye · Hukuk

Ek öneriler: islam hukuku · ebelik

Terim işaretleme (hibrit): önce 2, şimdi 6 terim: Türk hukukundaki (M), korunan hukuki değer (G), suçla (M), suçuna (M), yasal düzenlemeye (G), yenidoğan (M)

### 5. Sovyet Basınında Enver Paşa

`dergipark-1780488.pdf` · 20 sayfa · özet 184 kelime

Durum: **iyi** — yazarın 5 kelimesinden 4 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 1. (önceki hâl: 4 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Enver Paşa | ✓ 1. sıra | ✓ 1. sıra |  |
| İzvestiya | ✓ 5. sıra | ✓ 4. sıra |  |
| Pravda | ✓ 6. sıra | ✓ 7. sıra |  |
| SSCB | ✓ 9. sıra | ✗ | sıralamada geride (12. sıra) |
| Sovyet basını | ≈ (Sovyet) | ✓ 2. sıra |  |

Öneriler: Enver Paşa · Sovyet basını · basın · İzvestiya · haber · Sovyet · Pravda · Türkistan · Cemal Paşa · Türkiye

Ek öneriler: çarlık rusya

Terim işaretleme (hibrit): önce 0, şimdi 6 terim: Enver Paşa (M), Leninist (M), SSCB (M), basınında (S), tarih yazımında (M), veri tabanı (M)

Uyarı: Özet başlığı metinle eşleştirilemedi; giriş öncesindeki ilk Türkçe paragraf özet sayıldı.

### 6. (başlık okunamadı)

`dergipark-1791471.pdf` · 26 sayfa · özet 213 kelime

Durum: **orta** — yazarın 6 kelimesinden 3 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 2. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Oyunlaştırma | ✓ 1. sıra | ✓ 1. sıra |  |
| Çevrimiçi Öğrenme | ✗ | ✗ | sıralamada geride (15. sıra) |
| Öğretim Tasarımı | ✗ | ✗ | özette yok, yalnız gövdede (2 kez) |
| Öğrenen Katılımı | ≈ (öğrenen) | ✓ 3. sıra |  |
| Öğrenme Motivasyonu | ≈ (motivasyon) | ≈ (motivasyon) | metinde yok (kelimeleri ayrı ayrı var) |
| Akademik Başarı | ✗ | ✓ 7. sıra |  |

Öneriler: oyunlaştırma · motivasyon · öğrenen katılımı · Akış Yaşantıları · açık ve uzaktan öğrenme · AvUÖ · akademik başarı · e-öğrenme · liderlik · Moodle

Ek öneriler: derin öğrenme · çevrimiçi eğitim

Terim işaretleme (hibrit): önce 7, şimdi 14 terim: AvUÖ (S), Moodle ÖYS (M), Motivasyon (S), akademik başarının (M), aktif katılımını (M), araştırma yöntemlerinden (S), açık ve uzaktan öğrenme (S), betimsel analiz (S), motivasyon (S), motivasyonu (S), motivasyonunu (S), oyunlaştırma (S) …

### 7. Bir Aşçı Dedenin Notları: Sahih Ahmed Dede'nin Tercüme-i Sevâkıb ve Minhâcü'l-Fukarâ İntihapları

`dergipark-1806630.pdf` · 28 sayfa · özet 200 kelime

Durum: **iyi** — yazarın 5 kelimesinden 3 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 2. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Sahih Ahmed Dede | ✗ | ✓ 1. sıra |  |
| Derviş Mahmud Dede | ✗ | ✗ | sıralamada geride (76. sıra) |
| Tercüme-i Sevâkıb | ✓ 1. sıra | ✓ 2. sıra |  |
| Minhâcü'l-Fukarâ | ≈ (Minhâcü) | ✓ 3. sıra |  |
| intihap | ✗ | ✗ | sıralamada geride (12. sıra) |

Öneriler: Sahih Ahmed Dede · Tercüme-i Sevâkıb · Minhâcü'l-Fukarâ · Mecmû · Ahmed Dede · Tasavvuf · Mevlevîlik · Mevlevîhâne · Yenikapı · hadis

Ek öneriler: edebiyatı ve kültürü

Terim işaretleme (hibrit): önce 2, şimdi 16 terim: Atatürk (M), Mecmû (M), Mesnevihan (M), Tercüme (S), biyografik (M), güldeste (M), intihabı (M), intihabın (M), intihap (M), intihaplardır (M), intihapların (M), mukaddimesinde (M) …

Uyarı: Özet başlığı metinle eşleştirilemedi; giriş öncesindeki ilk Türkçe paragraf özet sayıldı.

### 8. Gazi Büstü Maçı: Atatürk Adına Düzenlenen İlk Futbol Müsabakası

`dergipark-1812027.pdf` · 28 sayfa · özet 195 kelime

Durum: **orta** — yazarın 5 kelimesinden 2 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 3. (önceki hâl: 3 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Türk Tayyare Cemiyeti | ✓ 7. sıra | ✓ 4. sıra |  |
| Gazi Büstü Maçı | ✓ 5. sıra | ✓ 3. sıra |  |
| Pietro Canonica | ✗ | ✗ | sıralamada geride (14. sıra) |
| Galatasaray | ✓ 4. sıra | ✗ | sıralamada geride (11. sıra) |
| Atatürk Kupası | ≈ (Atatürk) | ≈ (Atatürk) | sıralamada geride (33. sıra) |

Öneriler: futbol · Atatürk · Gazi Büstü Maçı · Türk Tayyare Cemiyeti · spor · Tayyare · maç · Cemiyet · Atatürk adı · Türkiye

Terim işaretleme (hibrit): önce 1, şimdi 13 terim: Atatürk (M), Erken Cumhuriyet Dönemi (S), Galatasaray (S), Galatasaray takımları (S), Sporla (M), arşiv belgeleri (M), basını (S), doküman inceleme (G), heykeltıraş (M), spor (M), sporu (M), yarışmalar (S) …

### 9. Türkiye Yüzyılı Maarif Modeli'ne İlişkin Öğretmen Görüşlerinin İncelenmesi

`dergipark-1820114.pdf` · 24 sayfa · özet 201 kelime

Durum: **orta** — yazarın 4 kelimesinden 2 tanesi bulundu, 0 tanesi kısmen. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| TYMM | ✓ 2. sıra | ✓ 2. sıra |  |
| ortaöğretim | ✗ | ✗ | metinde yok |
| öğretmen görüşleri | ≈ (öğretmen) | ✓ 4. sıra |  |
| program değerlendirme | ✗ | ✗ | metinde yok (kelimeleri ayrı ayrı var) |

Öneriler: öğretmen · TYMM · Türkiye Yüzyılı Maarif Modeli · öğretmen görüşleri · Eğitim Programları ve Öğretim · ORCID · hizmet içi eğitim · eleştirel düşünme · Maarif Modeli · eğitim

Ek öneriler: matematik öğretmen adayı · öğretmen tutumları

Terim işaretleme (hibrit): önce 1, şimdi 16 terim: Eğitim Programları (S), Mithat (M), Türkiye Yüzyılı Maarif Modeli (S), betimsel analiz (S), branş öğretmeni (S), eleştirel düşünme (S), nevruz44 (M), problem çözme (S), yarı yapılandırılmış görüşme (S), Öğretmenler (S), ölçme-değerlendirme (G), öğrenci motivasyonu (S) …

### 10. Sedanter Davranışın Ofis Çalışanlarında Kardiyovasküler ve Pulmoner Fonksiyonlar Üzerindeki Etkileri: Geleneksel Derleme

`dergipark-1820927.pdf` · 9 sayfa · özet 144 kelime

Durum: **iyi** — yazarın 5 kelimesinden 3 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 2. (önceki hâl: 2 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Ofis çalışanları | ✓ 1. sıra | ✓ 2. sıra |  |
| uzun süreli oturma | ✗ | ✗ | iç içe: 'oturma' seçildiği için elendi |
| sedanter davranış | ✓ 3. sıra | ✓ 1. sıra |  |
| pulmoner fonksiyonlar | ≈ (pulmoner) | ✓ 8. sıra |  |
| kardiyovasküler hastalık | ✗ | ✗ | özette yok, yalnız gövdede (8 kez) |

Öneriler: sedanter davranış · Ofis çalışanları · fiziksel aktivite · oturma · obezite · mental sağlık · pulmoner · pulmoner fonksiyon · sağlık · ergonomi

Ek öneriler: sağlık personeli

Terim işaretleme (hibrit): önce 5, şimdi 11 terim: Ofis çalışanlarında (M), Sedanter (M), deneysel çalışmalar (S), endotelyal disfonksiyon (S), kas-iskelet sistemi (S), mental sağlık (S), ofis çalışanlarında (M), oturma (S), oturmanın (S), sedanter (M), ölümlerin (M)

### 11. Kompakt Grafitli Dökme Demirin Sürdürülebilir Alın Frezelenmesinde Simüle Tavlama Tabanlı Çok Amaçlı Optimizasyonu

`dergipark-1823859.pdf` · 13 sayfa · özet 171 kelime

Durum: **zayıf** — yazarın 4 kelimesinden 1 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 2. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Karbon ayak izi | ✓ 1. sıra | ✓ 2. sıra |  |
| alın frezeleme | ≈ (frezeleme) | ≈ (frezeleme) | iç içe: 'frezeleme' seçildiği için elendi |
| simüle tavlama optimizasyonu | ✗ | ✗ | metinde yok (kelimeleri ayrı ayrı var) |
| talaşlı imalat | ✗ | ✗ | özette yok, yalnız gövdede (2 kez) |

Öneriler: yüzey pürüzlülüğü · karbon ayak izi · takım ömrü · MRR · optimizasyon · enerji tüketimi · dökme demir · simüle tavlama tabanlı · kesme kuvveti · frezeleme

Terim işaretleme (hibrit): önce 8, şimdi 8 terim: alın frezeleme (S), dökme demir (M), emisyon (S), emisyonla (S), emisyonu (S), grafitli (M), takım aşınması (S), çok amaçlı optimizasyon (S)

### 12. TÜRK VE ACEMİ NAHÇİVANİ MİMARİSİNDE SÜSLEME SANATI

`dergipark-1824286.pdf` · 20 sayfa · özet 112 kelime

Durum: **iyi** — yazarın 5 kelimesinden 4 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 1. (önceki hâl: 4 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Acemi | ✓ 3. sıra | ✓ 7. sıra |  |
| mimari | ✓ 10. sıra | ✓ 9. sıra |  |
| süsleme | ✓ 1. sıra | ✓ 2. sıra |  |
| geometri | ✗ | ✗ | sıralamada geride (28. sıra) |
| sanat | ✓ 5. sıra | ✓ 5. sıra |  |

Öneriler: Nahçivani · süsleme · süsleme sanatı · Türkiye · sanat · Acemi Nahçivani · Acem · motif · mimari · türbe

Ek öneriler: türk islam sanatları

Terim işaretleme (hibrit): önce 2, şimdi 9 terim: Azerbaycan (M), Mümine (M), bezemelerin (M), geometrik oranlar (M), motifin (M), motifler (M), süsleme (S), tuğla (M), çini (M)

### 13. Osmanlı Kelâmında İnsan Fiilleri: Debbâğî'nin Kûrânî'ye Karşı Sadrüşşerîa ve Birgivî Müdafaası

`dergipark-1835214.pdf` · 20 sayfa · özet 147 kelime

Durum: **iyi** — yazarın 6 kelimesinden 5 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 1. (önceki hâl: 4 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Kelam | ✗ | ✓ 3. sıra |  |
| Mâtürîdîlik | ✗ | ✗ | sıralamada geride (16. sıra) |
| Debbâğî | ✓ 1. sıra | ✓ 1. sıra |  |
| Kûrânî | ✓ 2. sıra | ✓ 6. sıra |  |
| Sadrüşşerîa | ✓ 3. sıra | ✓ 2. sıra |  |
| İnsan Fiilleri | ✓ 9. sıra | ✓ 5. sıra |  |

Öneriler: Debbâğî · Sadrüşşerîa · kelâm · Birgivî · insan fiilleri · kuran · Osmanlı · fiil · Mâtürîdî · faillik

Terim işaretleme (hibrit): önce 0, şimdi 9 terim: 17. yüzyıl (M), Birgivî (M), eleştiriler (S), ihtiyâr (M), kelâm (M), kelâmî (M), kelâmının (M), mantıksal (S), sistematik tahlil (G)

### 14. Türkiye'de İslam Felsefesi Tarihyazımının Epistemolojik Dönüşümü: Oryantalist Mirastan Bütüncül Paradigmaya

`dergipark-1837543.pdf` · 17 sayfa · özet 114 kelime

Durum: **iyi** — yazarın 5 kelimesinden 4 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 1. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| İslam Felsefesi | ✓ 1. sıra | ✓ 1. sıra |  |
| Tarihyazımı | ✗ | ✓ 2. sıra |  |
| Türk Akademisi | ✗ | ✓ 6. sıra |  |
| Metodoloji | ✗ | ✗ | özette yok, yalnız gövdede (1 kez) |
| Dönemlendirme | ✗ | ✓ 8. sıra |  |

Öneriler: İslam Felsefesi · tarihyazımı · oryantalist · Türkiye · İslam · Türk akademisi · Osmanlı · dönemlendirme · Islamic Philosophy · epistemolojik dönüşüme

Ek öneriler: islam tarihi · türk islam edebiyatı · ıslamic history · islamic history

Terim işaretleme (hibrit): önce 0, şimdi 10 terim: Cumhuriyet döneminden (S), Türk akademisinin (M), dönemlendirmesini (G), felsefesi (M), felsefesini (M), karanlık çağ (S), kavramsal çerçevesini (S), paradigma değişimine (G), sistematik derlemeler (G), tercüme (S)

### 15. Dârekutnî'nin Müslim'in Sahîh'ine Yönelttiği Tenkitlere Karşı Nevevî'nin Yaklaşımı

`dergipark-1839003.pdf` · 16 sayfa · özet 145 kelime

Durum: **orta** — yazarın 6 kelimesinden 2 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 4. (önceki hâl: 2 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Hadis | ✗ | ✗ | özette yok, yalnız gövdede (69 kez) |
| Dârekutnî | ✓ 2. sıra | ✓ 2. sıra |  |
| Nevevî | ✓ 1. sıra | ✓ 1. sıra |  |
| Sahîh-i Müslim | ≈ (Müslim) | ≈ (Müslim) | iç içe: 'Müslim' seçildiği için elendi |
| İllet | ✗ | ✗ | özette yok, yalnız gövdede (23 kez) |
| et-Tetebbu' | ≈ (Tetebbu) | ✗ | sıralamada geride (44. sıra) |

Öneriler: Nevevî · Dârekutnî · tenkit · Sahih · Müslim · şerh · ziyâdetü's-sika · tutum · rivayet · Fethu'l-mülhim

Ek öneriler: hz. peygamber

Terim işaretleme (hibrit): önce 2, şimdi 13 terim: Nevevî (M), eleştirilere (S), tenkide (M), tenkidi (M), tenkidin (M), tenkitlere (M), tenkitleri (M), tenkitlerine (M), tenkitlerini (M), tutum (M), tutumu (M), usûlî (M) …

### 16. en-Nisâ Sûresi 88-89. Âyetler Üzerine Rivâyet Temelli Bir İnceleme

`dergipark-1840906.pdf` · 17 sayfa · özet 163 kelime

Durum: **iyi** — yazarın 6 kelimesinden 4 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 2. (önceki hâl: 3 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Tefsir | ✓ 3. sıra | ✓ 4. sıra |  |
| Hadis | ✓ 5. sıra | ✓ 6. sıra |  |
| en-Nisâ Sûresi 88-89. Âyetler | ≈ (en-Nisâ Sûresi) | ≈ (en-Nisâ Sûresi) | aday olamıyor: durak kelime (en) |
| Münafık | ≈ (âyetlerde münafık) | ✓ 2. sıra |  |
| Rivâyet | ✓ 6. sıra | ✓ 3. sıra |  |
| İhtilâf | ✗ | ✗ | özette yok, yalnız gövdede (11 kez) |

Öneriler: en-Nisâ Sûresi · münafık · rivayet · tefsir · âyet · hadis · hicret · İbn Atıyye · Mâtürîdî · Zemahşerî

Ek öneriler: hz. peygamber · atıf analizi · ehl-i hadis · tafsir

Terim işaretleme (hibrit): önce 1, şimdi 4 terim: Mekkeli (M), eleştirilmiştir (S), nüzûl (M), çevirmeleri (M)

### 17. Abdullah b. Abbas'ın Kur'ân İlimlerine Katkısı: İbn Abbas'a Nispet Edilen Rivâyetler Bağlamında Bir İnceleme

`dergipark-1841434.pdf` · 22 sayfa · özet 279 kelime

Durum: **iyi** — yazarın 5 kelimesinden 3 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 2. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Tefsir | ✓ 3. sıra | ✓ 1. sıra |  |
| Kur'ân | ≈ (Kur) | ✓ 5. sıra |  |
| Kur'ân ilimleri | ✗ | ✓ 3. sıra |  |
| Abdullah b. Abbas | ✗ | ✗ | ek yapısı: kök bulucu eşleştiremedi |
| İbn. Abbas Rivâyetleri | ≈ (İbn Abbas) | ≈ (İbn Abbâs) | iç içe: 'İbn Abbâs' seçildiği için elendi |

Öneriler: tefsir · İbn Abbâs · Kur'an ilimleri · rivayet · Kur'an · Abbâsîler · İslami İlimler · esbâb-ı nüzûl · şiir · peygamber

Ek öneriler: hz. peygamber · ibn sînâ

Terim işaretleme (hibrit): önce 0, şimdi 6 terim: Kur'ân (S), duasına (M), erken dönem (S), erken döneme (S), nüzûl (M), şiirinin (M)

### 18. Sûfî Tandanslı Bir Kürt İsyanı: Seyyid Muhammed Kelardeştî Hareketinin Etno-Dinî Analizi

`dergipark-1861500.pdf` · 27 sayfa · özet 259 kelime

Durum: **iyi** — yazarın 6 kelimesinden 4 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 1. (önceki hâl: 4 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| İran | ✓ 2. sıra | ✓ 4. sıra |  |
| Kürt | ✓ 3. sıra | ✓ 3. sıra |  |
| Sûfîlik | ✗ | ✗ | metinde yok |
| Yaresan | ✓ 7. sıra | ✗ | sıralamada geride (12. sıra) |
| İsyan | ✗ | ✓ 2. sıra |  |
| Kelardeştî | ✓ 1. sıra | ✓ 1. sıra |  |

Öneriler: Kelardeştî · isyan · Kürtler · İran · sûfî · Ehl-i Haklar · din · göç · Şiî · Mehdi

Ek öneriler: dinler tarihi

Terim işaretleme (hibrit): önce 0, şimdi 14 terim: 19. yüzyıl (M), 19. yüzyılda (M), Alemgîr (S), Ehl-i Hak (M), Kelardeştî (M), göçmen (M), mehdi (M), mehdici (M), motivasyonun (S), protesto (M), ritüel (M), siyaset (S) …

### 19. Sürrealist Bir Mekân Olarak Hayalet Banliyö: Resim ve Sinemanın Metinlerarası İlişkisi Bağlamında Vivarium (2019) Filminin Hauntolojik Analizi

`dergipark-1863659.pdf` · 22 sayfa · özet 199 kelime

Durum: **zayıf** — yazarın 5 kelimesinden 1 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 4. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Metinlerarasılık | ✗ | ✗ | özette yok, yalnız gövdede (8 kez) |
| sinema | ✓ 1. sıra | ✓ 2. sıra |  |
| René Magritte | ≈ (Magritte) | ≈ (Magritte) | iç içe: 'Magritte' seçildiği için elendi |
| hauntoloji | ✗ | ✗ | sıralamada geride (15. sıra) |
| kleptoparazitizm | ✗ | ✗ | özette yok, yalnız gövdede (2 kez) |

Öneriler: Magritte · sinema · resim · banliyö · Vivarium · film · Sürrealist · hauntolojik · mekân · hayaletler

Ek öneriler: türk sineması

Terim işaretleme (hibrit): önce 3, şimdi 14 terim: Film (M), Jacques Derrida (M), Vivarium filminin (M), filmde (M), filmdeki (M), filmi (M), imge (S), literatür taramasında (S), mantığın (S), mantığıyla (S), mekân (M), mekâna (M) …

### 20. Hititçe Çivi Yazılı Metinlere Göre Mobilya ve Dekoratif Ürünlerde Aslan Motifi

`dergipark-1863987.pdf` · 18 sayfa · özet 204 kelime

Durum: **iyi** — yazarın 5 kelimesinden 4 tanesi bulundu, 0 tanesi kısmen. (önceki hâl: 2 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Hititler | ✗ | ✓ 6. sıra |  |
| Çivi yazısı | ✗ | ✗ | metinde yok (kelimeleri ayrı ayrı var) |
| Mobilya | ✓ 1. sıra | ✓ 1. sıra |  |
| Dekoratif ürün | ✓ 3. sıra | ✓ 3. sıra |  |
| Aslan motifi | ≈ (aslan) | ✓ 2. sıra |  |

Öneriler: mobilya · aslan motifi · dekoratif ürün · aslan · tanrı · Hititler · Hititçe · ritüel · din · adak

Terim işaretleme (hibrit): önce 4, şimdi 14 terim: Hititler (M), Mobilya (M), heykeller (M), heykellerini (M), mobilya (M), mobilyalar (M), mobilyaların (M), motifinin (M), ritüellerde (M), ritüellerinde (M), tanrılar (M), tanrılara (M) …

### 21. Osmanlı Devleti'nde Gülün Bürokratik Yolculuğu: Bir Meta, Bir Simge, Bir Devlet Pratiği

`dergipark-1864668.pdf` · 24 sayfa · özet 300 kelime

Durum: **orta** — yazarın 6 kelimesinden 2 tanesi bulundu, 2 tanesi kısmen; metinde olup bulunamayan 4. (önceki hâl: 2 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Osmanlı Devleti | ✓ 2. sıra | ✓ 2. sıra |  |
| Gül | ✓ 1. sıra | ✓ 1. sıra |  |
| Hasbahçe | ✗ | ✗ | özette yok, yalnız gövdede (1 kez) |
| Gül Suyu | ≈ (gül) | ≈ (gül) | iç içe: 'gül' seçildiği için elendi |
| Bahçıvan | ✗ | ✗ | özette yok, yalnız gövdede (1 kez) |
| Kırmızı Gül | ≈ (gül) | ≈ (gül) | sıralamada geride (31. sıra) |

Öneriler: gül · Osmanlı devleti · Osmanlı · saray · saray bahçeleri · metan · Osmanlı tarihi · tasavvuf · Osmanlı sarayı · bürokratik yolculuğu

Ek öneriler: ottoman state · osmanlı mimarisi · osmanlı imparatorluğu · osmanlı hukuku

Terim işaretleme (hibrit): önce 12, şimdi 22 terim: 16. yüzyılda (M), Edirne (S), Gül (M), Osmanlı Devlet (G), Osmanlı Devleti (G), Osmanlı edebiyatında (M), XVII. yüzyıllarda (M), gül (M), gül suyu (M), güllerin (M), güllerinin (M), güllerle (M) …

### 22. Âşık Veysel'in Bağlama İcrasında Tını Estetiği

`dergipark-1867860.pdf` · 22 sayfa · özet 245 kelime

Durum: **orta** — yazarın 4 kelimesinden 2 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 2. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Aşık Veysel | ✗ | ✓ 1. sıra |  |
| Tını Estetiği | ✓ 2. sıra | ✓ 6. sıra |  |
| Estetik İcra | ✗ | ✗ | özette yok, yalnız gövdede (2 kez) |
| Müzik Estetiği | ✗ | ≈ (müzik) | aday olamıyor: fiil süzgeci |

Öneriler: Âşık Veysel · tın · Bağlama İcrasında Tını · Âşık · bağlama icra · tını estetiği · müzik · bağlam · yapısal özellikler · vibrasyon

Ek öneriler: müzik eğitimi

Terim işaretleme (hibrit): önce 3, şimdi 4 terim: ebat (S), nitel araştırma (M), vibrasyonu (S), Âşık Veysel (M)

### 23. İzmi̇ r'i̇ n İşgali̇ Sonrasinda 14'üncü Kolordunun Durumu ve Faali̇ yetleri

`dergipark-1881874.pdf` · 21 sayfa · özet 176 kelime

Durum: **orta** — yazarın 5 kelimesinden 2 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 3. (önceki hâl: 2 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| 14'üncü Kolordu | ✗ | ✗ | ek yapısı: kök bulucu eşleştiremedi |
| İzmir'in İşgali | ✗ | ✗ | ek yapısı: kök bulucu eşleştiremedi |
| Kuva-yı Milliye | ✓ 8. sıra | ✓ 2. sıra |  |
| Millî Mücadele | ✓ 7. sıra | ✓ 3. sıra |  |
| Yusuf İzzet Paşa | ✗ | ✗ | özette yok, yalnız gövdede (49 kez) |

Öneriler: işgal · Kuva-yı Milliye · Milli Mücadele · Kolordu · İzmir · Kuzeybatı Anadolu · Osmanlı · Anadolu · Osmanlı Devleti · Batı Anadolu

Ek öneriler: ı. dünya savaşı

Terim işaretleme (hibrit): önce 2, şimdi 6 terim: Batı Anadolu (S), Kuzeybatı Anadolu (S), Millî Mücadele (S), Osmanlı Devleti (G), Yunan işgalini (S), Yunanlar (M)

Uyarı: Özet başlığı metinle eşleştirilemedi; giriş öncesindeki ilk Türkçe paragraf özet sayıldı.

### 24. “The Mindful Musician” Kitabının Yapısal ve Tematik İncelemesi

`dergipark-1882821.pdf` · 9 sayfa · özet 109 kelime

Durum: **zayıf** — yazarın 3 kelimesinden 0 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 3. (önceki hâl: 0 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Müzikal performans | ✗ | ✗ | sıralamada geride (20. sıra) |
| bilinçli farkındalık (mindfulness) | ✗ | ✗ | ek yapısı: kök bulucu eşleştiremedi |
| performans psikolojisi | ✗ | ✗ | sıralamada geride (25. sıra) |

Öneriler: The Mindful Musician · zihinsel dayanıklılık · müzik eğitimi · öz-şefkat · tematik inceleme · müzik · Performans kaygısı · müzisyen · farkındalık · kitap

Ek öneriler: bilişsel esneklik · psikolojik esneklik · müzik öğretmeni

Terim işaretleme (hibrit): önce 1, şimdi 4 terim: Mental Skills (M), Zihinsel Beceriler (M), imgeleme (S), kaygısı (M)

### 25. İnsan Gonad Gelişiminde Pluripotent Kök Hücre Tabanlı Modellemeler

`dergipark-1886164.pdf` · 5 sayfa · özet 160 kelime

Durum: **zayıf** — yazarın 4 kelimesinden 1 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 3. (önceki hâl: 0 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Gonadal farklılaşma | ≈ (gonadal) | ≈ (gonadal) | iç içe: 'gonadal' seçildiği için elendi |
| pluripotent kök hücreler | ✗ | ✓ 2. sıra |  |
| sertoli hücreleri | ≈ (hücre) | ✗ | özette yok, yalnız gövdede (3 kez) |
| granüloza hücreleri | ≈ (hücre) | ✗ | özette yok, yalnız gövdede (4 kez) |

Öneriler: kök hücre · Pluripotent Kök Hücre · üreme sağlığı · hücre gelişimi · gonadal · kök hücre tabanlı · insan gonad gelişimi · pluripotent kök · etik · in vitro

Terim işaretleme (hibrit): önce 4, şimdi 5 terim: PSC (M), kök hücre (M), kök hücrelerden (M), regülasyonlar (S), üreme sağlığı (S)

### 26. Âşık Veysel'in TRT Arşivindeki Müzikal Portresi

`dergipark-1889865.pdf` · 14 sayfa · özet 248 kelime

Durum: **iyi** — yazarın 3 kelimesinden 3 tanesi bulundu, 0 tanesi kısmen. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Âşık Veysel | ✓ 1. sıra | ✓ 1. sıra |  |
| TRT arşivi | ≈ (TRT) | ✓ 3. sıra |  |
| müzikal portre | ≈ (müzikal) | ✓ 2. sıra |  |

Öneriler: Âşık Veysel · müzikal portresi · TRT arşiv · Türk halk müziği · Âşık · âşıklık geleneği · müzik · kültür · halk müziği · Türkiye

Ek öneriler: türk müziği

Terim işaretleme (hibrit): önce 3, şimdi 18 terim: 20. yüzyıldaki (M), Türk halk müziği (S), Türk halk müziğindeki işlevsel dönüşümünü (S), Yunus Emre (M), felsefesine (M), kişisel tasarrufunun (G), kültürel belleğini (M), makam (M), makamları (M), makamların (M), modern çağdaki (S), nitel araştırma (M) …

Uyarı: Özet başlığı metinle eşleştirilemedi; giriş öncesindeki ilk Türkçe paragraf özet sayıldı.

### 27. ROMANTİK İLİŞKİ KALİTESİNDE NESNE İLİŞKİLERİ, ZİHİNSELLEŞTİRME VE AFFETME: BÜTÜNLEŞTİRİCİ BİR KURAMSAL

`dergipark-1904435.pdf` · 35 sayfa · özet 234 kelime

Durum: **iyi** — yazarın 4 kelimesinden 4 tanesi bulundu, 0 tanesi kısmen. (önceki hâl: 4 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Affetme | ✓ 2. sıra | ✓ 3. sıra |  |
| nesne ilişkileri | ✓ 4. sıra | ✓ 4. sıra |  |
| romantik ilişki kalitesi | ✓ 3. sıra | ✓ 5. sıra |  |
| zihinselleştirme | ✓ 1. sıra | ✓ 1. sıra |  |

Öneriler: zihinselleştirme · romantik ilişki · affetme · nesne ilişkileri · romantik ilişki kalitesi · ilişki kalitesi · ilişki doyumu · psikolojik iyi oluş · evlilik · lisansüstü tezler

Terim işaretleme (hibrit): önce 3, şimdi 10 terim: Adıyaman (S), Romantik (M), TR Dizin (M), affetme (S), doktora tezinden (G), lisansüstü tezler (M), nesne ilişkileri (M), nesne ilişkilerinin (M), romantik (M), veri tabanlarında (M)

### 28. İslam Hukukunda Hac İbadetinin Mahiyeti ve Türk İş Hukukunda Hac İzni Talebi

`dergipark-1905774.pdf` · 23 sayfa · özet 205 kelime

Durum: **zayıf** — yazarın 7 kelimesinden 2 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 5. (önceki hâl: 2 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| İbadet hürriyeti | ✓ 3. sıra | ✓ 10. sıra |  |
| Hac ibadeti | ✓ 1. sıra | ✓ 3. sıra |  |
| İstitâat (Güç yetirme) | ≈ (güç yetirme) | ✗ | ek yapısı: kök bulucu eşleştiremedi |
| Kota ve kura uygulaması | ✗ | ✗ | aday olamıyor: durak kelime (ve) |
| Yıllık ücretli izin | ✗ | ✗ | özette yok, yalnız gövdede (52 kez) |
| Avans izin | ≈ (avans) | ✗ | özette yok, yalnız gövdede (22 kez) |
| Ücretsiz izin | ✗ | ✗ | sıralamada geride (27. sıra) |

Öneriler: İslam hukuku · İş Hukuku · hac ibadeti · hac · hac izni talebi · ibadet · Türk iş hukuku · işçi · hac izni · ibadet hürriyeti

Terim işaretleme (hibrit): önce 0, şimdi 8 terim: Türk iş hukukunda (S), iş hukuku (G), mekân (M), namaz (M), oruç (M), vicdan (M), İslam hukukunda (G), İslam hukukundaki (G)

### 29. Temporomandibular Eklem Artrosentezi: Uygulama Teknikleri, İntraartiküler Ajanlar ve Dekstroz Proloterapisinin Güncel Rolü: Narratif Derleme

`dergipark-1912915.pdf` · 13 sayfa · özet 210 kelime

Durum: **zayıf** — yazarın 5 kelimesinden 1 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 3. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Artrosentez | ✓ 3. sıra | ✓ 4. sıra |  |
| Dekstroz proloterapisi | ≈ (dekstroz) | ≈ (dekstroz) | sıralamada geride (131. sıra) |
| Hiyalüronik asit | ✗ | ✗ | özette yok, yalnız gövdede (1 kez) |
| İntraartiküler enjeksiyon | ✗ | ✗ | metinde yok (kelimeleri ayrı ayrı var) |
| Temporomandibular bozukluklar | ✗ | ✗ | özette yok, yalnız gövdede (1 kez) |

Öneriler: Temporomandibular eklem · dekstroz · artrosentezi · artrosentez · proloterapi · hyaluronik asit · tedavi · ağrı · adezyon · konservatif tedavi

Terim işaretleme (hibrit): önce 4, şimdi 10 terim: TME (S), Temporomandibular eklem (S), adezyonların (S), ağrının (S), klinik sonuçların (M), konservatif tedaviler (M), mandibular (M), mediatörlerin (M), proloterapisi (M), proloterapisinin (M)

### 30. Havza Üzerinde Farklı Ana Materyal Gruplarında Bazı Toprak Özelliklerinin Değerlendirilmesi

`dergipark-1915448.pdf` · 19 sayfa · özet 242 kelime

Durum: **iyi** — yazarın 1 kelimesinden 1 tanesi bulundu, 0 tanesi kısmen. (önceki hâl: 0 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Ana materyal grupları | ≈ (ana materyal) | ✓ 3. sıra |  |

Öneriler: toprak özellikleri · ana materyal · ana materyal grup · Toprağın · kireçtaşı · agregat stabilitesi · kumtaşı · arazi kullanımı · Havza · şist

Ek öneriler: yüzey özellikleri

Terim işaretleme (hibrit): önce 10, şimdi 10 terim: Karasu (M), adsorbsiyon (S), agregat (M), kil (M), kireç (M), kireçtaşı (M), mera (M), organik karbon (M), organik madde (M), orman ekosistemlerinin (S)

### 31. Bir Dönemin Analizi: 12 Mart Öncesinde Sol Polarizasyon, Ordu ve Cuntalar

`dergipark-1919593.pdf` · 20 sayfa · özet 153 kelime

Durum: **orta** — yazarın 6 kelimesinden 3 tanesi bulundu, 0 tanesi kısmen; metinde olup bulunamayan 3. (önceki hâl: 2 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Anayasa | ✓ 1. sıra | ✓ 5. sıra |  |
| İhtilal | ✗ | ✗ | sıralamada geride (13. sıra) |
| Kemalizm | ✗ | ✓ 7. sıra |  |
| Muhtıra | ✗ | ✗ | özette yok, yalnız gövdede (2 kez) |
| Ordu | ✓ 2. sıra | ✓ 4. sıra |  |
| Sosyalizm | ✗ | ✗ | özette yok, yalnız gövdede (11 kez) |

Öneriler: Türkiye · Türk Silahlı Kuvvetleri · radikalizm · ordu · Anayasa · polarizasyon · Kemalizm · üniversite gençliği · Soğuk Savaş · Millî Demokratik Devrim

Terim işaretleme (hibrit): önce 1, şimdi 7 terim: Ana fikir (M), Türk Silahlı (M), Türk toplumunu (S), ihtilalinin (M), radikalizmi (S), radikalizmin (S), siyaset (S)

### 32. Azerbaycan Türkçesinde Organ Adlarıyla Kurulan Birleşik İsimlerde Yapı ve Anlam

`dergipark-1921001.pdf` · 11 sayfa · özet 208 kelime

Durum: **iyi** — yazarın 6 kelimesinden 6 tanesi bulundu, 0 tanesi kısmen. (önceki hâl: 4 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Azerbaycan Türkçesi | ≈ (Azerbaycan) | ✓ 6. sıra |  |
| Temel Kelimeler | ≈ (kelime) | ✓ 7. sıra |  |
| Birleşik İsimler | ✓ 3. sıra | ✓ 2. sıra |  |
| Organ Adları | ✓ 1. sıra | ✓ 1. sıra |  |
| Metafor | ✓ 5. sıra | ✓ 5. sıra |  |
| Metonimi | ✓ 4. sıra | ✓ 3. sıra |  |

Öneriler: organ adları · birleşik isim · metonimi · Azerbaycan · metafor · Azerbaycan Türkçesi · temel kelime · söz varlığı · şekil bilgisi · anlam

Ek öneriler: etimoloji

Terim işaretleme (hibrit): önce 1, şimdi 11 terim: Azerbaycan (M), Organ adları (M), Organ adlarının (M), metafor (M), metonimi (M), metoniminin (M), organ adları (M), organ adlarının (M), organ adlarıyla (M), şekil bilgisi (M), şekil bilgisinde (M)

### 33. Üniversite Öğrencilerinde Mental İyi Oluş ile Akademik Öz Yeterlik Arasındaki İlişkinin İncelenmesi

`dergipark-1924463.pdf` · 14 sayfa · özet 168 kelime

Durum: **iyi** — yazarın 3 kelimesinden 3 tanesi bulundu, 0 tanesi kısmen. (önceki hâl: 2 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Mental İyi Oluş | ≈ (öğrencilerin mental iyi oluş) | ✓ 2. sıra |  |
| akademik öz yeterlik | ✓ 1. sıra | ✓ 1. sıra |  |
| üniversite öğrencileri | ✓ 3. sıra | ✓ 4. sıra |  |

Öneriler: akademik öz yeterlik · mental iyi oluş · öz yeterlik · üniversite öğrencileri · üniversite · spor · cinsiyet · beden eğitimi · Ahi Evran · inanç

Ek öneriler: psikolojik dayanıklılık

Terim işaretleme (hibrit): önce 5, şimdi 9 terim: Ahi Evran (M), Varyans Analizi (S), güçlendirmek (S), korelasyon analizi (S), mental iyi oluş (S), mental iyi oluşlarını (S), spor (M), t-testi (S), üniversite öğrencilerinin (S)

### 34. Birinci Mertebe Kayma Deformasyon Teorisine Dayalı Değişken Kalınlıklı Dairesel Plakların Burkulma Analizi

`dergipark-1931917.pdf` · 14 sayfa · özet 133 kelime

Durum: **iyi** — yazarın 5 kelimesinden 3 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 2. (önceki hâl: 2 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Dairesel plak | ✓ 6. sıra | ≈ (plak) | iç içe: 'plak' seçildiği için elendi |
| Burkulma analizi | ≈ (burkulma) | ✓ 4. sıra |  |
| Birinci mertebe kayma deformasyon teorisi | ✗ | ✗ | aday olamıyor: 4 kelimeden uzun |
| Tamamlayıcı fonksiyonlar yöntemi | ✓ 10. sıra | ✓ 5. sıra |  |
| Optimizasyon | ✗ | ✓ 7. sıra |  |

Öneriler: burkulma · koniklik oranı · plakların burkulma · burkulma analizi · Tamamlayıcı Fonksiyonlar Yöntemi · FDM · optimizasyon · fonksiyonel derecelendirilmiş malzeme · Deformasyon · plak

Ek öneriler: sonlu elemanlar analizi · sonlu elemanlar yöntemi

Terim işaretleme (hibrit): önce 7, şimdi 7 terim: FDM (S), TFY (S), Tamamlayıcı Fonksiyonlar Yöntemi (S), burkulma (S), burkulma analizi (S), fonksiyonel derecelendirilmiş malzemeler (M), optimizasyonuyla (G)

### 35. Doğal Yaşlı Kızılçam Meşceresinde Kontrollü Yakmaların Ağaçların Hayatta Kalma Oranına Etkisi

`dergipark-1932665.pdf` · 21 sayfa · özet 194 kelime

Durum: **iyi** — yazarın 1 kelimesinden 1 tanesi bulundu, 0 tanesi kısmen. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Kontrollü yakma | ✓ 1. sıra | ✓ 1. sıra |  |

Öneriler: kontrollü yakma · kızılçam · yangın şiddeti · ölü örtü · yangın · ağaç · yanıcı madde · yaşlı · orman yangınları · kömürleşme

Terim işaretleme (hibrit): önce 8, şimdi 8 terim: Kızılçam (M), Pinus brutia (M), istatistiksel analizler (S), kömürleşme (M), meşceresindeki (M), yakma (S), yakmalar (S), yakmaların (S)

### 36. HIZLI TÜKETİM HARCAMALARININ MAKROEKONOMİK BELİRLEYİCİLERİ: TÜRKİYE VE SEÇİLMİŞ AVRUPA ÜLKELERİ ÜZERİNE AMPİRİK KANITLAR

`dergipark-1942964.pdf` · 35 sayfa · özet 161 kelime

Durum: **zayıf** — yazarın 4 kelimesinden 1 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 2. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Hızlı Tüketim | ≈ (hızlı tüketim harcamaları) | ≈ (hızlı tüketim harcamaları) | iç içe: 'hızlı tüketim harcamaları' seçildiği için elendi |
| Sabit Etkiler Modeli | ✗ | ✗ | sıralamada geride (19. sıra) |
| Türkiye | ✓ 2. sıra | ✓ 4. sıra |  |
| AB Ülkeleri | ✗ | ✗ | metinde yok (kelimeleri ayrı ayrı var) |

Öneriler: panel veri analizi · hızlı tüketim harcamaları · enflasyon · Türkiye · tüketim harcamaları · istihdam · seçilmiş Avrupa ülkeleri · panel veri · makroekonomik belirleyiciler · tütün

Terim işaretleme (hibrit): önce 5, şimdi 8 terim: Avrupa ülkelerini (M), Panel veri (M), enflasyon (S), panel veri seti (M), section (M), tüketim harcamaları (M), tüketim harcamalarının (M), yatay kesit bağımlılığı (S)

### 37. ANA DİLİ ARAPÇA OLAN SURİYELİ GEÇ İKİ DİLLİ VE ANA DİLİ TÜRKÇE OLAN TEK DİLLİ ORTAOKUL ÖĞRENCİLERİNİN KONUŞMALARINDA BİÇİMBİLİMSEL HATALAR: KARŞILAŞTIRMALI BİR İNCELEME

`dergipark-1947700.pdf` · 34 sayfa · özet 263 kelime

Durum: **orta** — yazarın 5 kelimesinden 1 tanesi bulundu, 2 tanesi kısmen; metinde olup bulunamayan 4. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Biçimbilimsel hatalar | ✓ 3. sıra | ✓ 1. sıra |  |
| geç iki dillilik | ✗ | ≈ (iki dillilik) | özette yok, yalnız gövdede (7 kez) |
| hata türleri | ✗ | ✗ | sıralamada geride (44. sıra) |
| iki dillilik türleri | ✗ | ≈ (iki dillilik) | özette yok, yalnız gövdede (9 kez) |
| konuşma becerisi | ✗ | ✗ | sıralamada geride (23. sıra) |

Öneriler: biçimbilimsel hata · Suriyeliler · ana dili · ortaokul öğrencileri · ana dili Arapça · Türkçe · iki dillilik · ortaokul · göç · hâl ekleri

Ek öneriler: dil becerileri

Terim işaretleme (hibrit): önce 3, şimdi 15 terim: Bilimsel Araştırma (M), Eğitim Fakültesi (M), Kurbağa (S), Küreselleşme (S), Sempozyumu (M), Suriyeli (M), Suriyelilerin (M), Türkçe becerilerinin (M), UNESCO (M), Yayın Etiği (G), etik kurul (S), nitel araştırma yöntemlerinden (S) …

### 38. OBUA KAMIŞI YAPIMINDAKİ TERCİHLER ÜZERİNE BİR İNCELEME

`dergipark-1951156.pdf` · 18 sayfa · özet 269 kelime

Durum: **orta** — yazarın 5 kelimesinden 2 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 3. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Kazıma Tekniği | ≈ (kazıma) | ≈ (kazıma) | özette yok, yalnız gövdede (2 kez) |
| Obua | ≈ (obua kamışı) | ✓ 1. sıra |  |
| Obua Kamışı | ✓ 1. sıra | ✓ 2. sıra |  |
| Ölçü | ✗ | ✗ | sıralamada geride (29. sıra) |
| Ton Kalitesi | ✗ | ✗ | özette yok, yalnız gövdede (1 kez) |

Öneriler: obua · obua kamışı · kamış yapım · kamış · yapım aşamaları · kazıma · entonasyon · tercih · inceleme · marka

Terim işaretleme (hibrit): önce 0, şimdi 5 terim: akademisyenler (M), ağızlığa (S), fotoğraflarla (M), kargı seçiminden (M), marka (M)

### 39. Crohn hastalarında cerrahi gereksinimini öngören klinik faktörlerin değerlendirilmesi: Tek merkez deneyimi

`dergipark-2011241.pdf` · 8 sayfa · özet 233 kelime

Durum: **iyi** — yazarın 4 kelimesinden 4 tanesi bulundu, 0 tanesi kısmen. (önceki hâl: 4 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Crohn hastalığı | ✓ 5. sıra | ✓ 3. sıra |  |
| cerrahi gereksinimi | ✓ 1. sıra | ✓ 1. sıra |  |
| vücut kitle indeksi | ✓ 8. sıra | ✓ 4. sıra |  |
| risk faktörleri | ✓ 4. sıra | ✓ 6. sıra |  |

Öneriler: cerrahi gereksinim · Crohn hastaları · Crohn Hastalığı · vücut kitle indeksi · C-reaktif protein · risk faktörleri · cerrahi · anemi · Crohn · albümin

Ek öneriler: faktör analizi

Terim işaretleme (hibrit): önce 8, şimdi 11 terim: C-reaktif protein (M), Tıp Fakültesi (M), anemi (S), erken tanınmasına (G), lojistik regresyon analizi (S), prognozunu (M), risk faktörlerinin (M), risk faktörü (M), sınıflaması (G), vücut kitle indeksi (S), Çok değişkenli analizde (S)

Uyarı: Özet başlığı metinle eşleştirilemedi; giriş öncesindeki ilk Türkçe paragraf özet sayıldı.

### 40. Üretken Yapay Zekâ ve İslamofobi: Algoritmik Yeniden Üretim ve Sembolik Çerçeveleme

`dergipark-2063079.pdf` · 30 sayfa · özet 147 kelime

Durum: **iyi** — yazarın 5 kelimesinden 4 tanesi bulundu, 1 tanesi kısmen; metinde olup bulunamayan 1. (önceki hâl: 1 bulunmuştu)

| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |
|---|---|---|---|
| Yapay Zekâ | ✓ 1. sıra | ✓ 2. sıra |  |
| İslamofobi | ✗ | ✓ 3. sıra |  |
| Algoritmik Yeniden Üretim | ✗ | ≈ (yeniden üretim) | iç içe: 'yeniden üretim' seçildiği için elendi |
| Sembolik Çerçeveleme | ✗ | ✓ 6. sıra |  |
| Sosyal Değişme | ✗ | ✓ 5. sıra |  |

Öneriler: üretken yapay zekâ · yapay zekâ · İslamofobi · çerçeveleme · sosyal değişme · sembolik çerçeveleme · radikalizm · yeniden üretim · İslam · din

Ek öneriler: yapay sinir ağları

Terim işaretleme (hibrit): önce 5, şimdi 11 terim: bilgi üretimi (G), kalıp yargıları (M), kavramsal çerçeveyi (S), nitel analiz (S), radikalizm (S), sosyal değişme (S), yapay zekâ (S), yapay zekâyı (S), yeniden üretim (G), çerçeveleme (S), üretken yapay zekâ (S)

