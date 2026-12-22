# Türkçe Makalelerde Anahtar Kelimeleri ve Terimleri Bulma

**Ders:** Doğal Dil İşleme — Proje konusu 13 ("Makaledeki Anahtar Kelimeleri Bulma")
**Hazırlayan:** Nuri ERDİN (222923004)

Türkçe bilimsel makale özetlerinden iki şey çıkaran bir sistem:

1. **Anahtar kelime çıkarma** — makalenin yazarının "Anahtar kelimeler" satırına yazacağı türden 5–10 ifadeyi
   önem sırasıyla önerir (Bölüm A).
2. **Terim işaretleme** — özetteki tüm **Süreç/Yöntem**, **Görev** ve **Malzeme** terimlerini metin üzerinde
   işaretler (Bölüm B, ScienceIE'nin Türkçe uyarlaması).

Proje tamamen Türkçe veriyle kurulmuştur: DergiPark makaleleri, Türkçe terim sözlüğü, Türkçeye uyarlanmış
öznitelikler ve Türkçe bilimsel metinlerle eğitilmiş bir anlam (gömme) modeli.

## Hızlı başlangıç

Python 3.10+ gerekir (3.13 ve 3.14 ile denendi). Eğitilmiş modeller depoda olduğu için **eğitim gerekmez**:

```powershell
pip install -r requirements.txt
cd src
python app.py              # http://localhost:8000 tarayıcıda açılır
```

Windows'ta `baslat.bat` dosyasına çift tıklamak da yeterli (eksik kütüphane varsa kurmadan önce sorar).
Arayüz birkaç saniyede açılır; yalnız "Ek öneriler" için gereken gömme modeli ilk açılışta arka planda indirilir
(~1 GB, internet yoksa uygulama onsuz çalışır).

**Veri:** eğitim derlemi (DergiPark, ~190 MB, CC BY-NC-SA 4.0) depoda yoktur; modelleri baştan eğitmek ya da ölçümleri
tekrarlamak için `python veri_indir.py` ile indirilir (bkz. [Çalıştırma](#çalıştırma)). Değerlendirmede kullanılan makale
PDF'leri yayıncılarına ait olduğundan depoya konmadı; listeleri [data/pdf_listesi.md](data/pdf_listesi.md).

## Ekran görüntüleri

Tüm görüntüler [docs/ekran](docs/ekran) klasöründedir. Örnekler test dergilerinden; hiçbiri eğitimde kullanılmadı.

**1. Başlık + özet modu.** Fen makalesi özetinden önem sırasıyla 10 öneri, türleri ve yazarın kendi anahtar kelimeleriyle
karşılaştırma: yazarın 5 kelimesinden özette geçen 3'ü de bulundu, diğer 2'si özette hiç geçmiyor.
![Başlık + özet modu](docs/ekran/01_ozet_anahtar_kelimeler.png)

**2. "neden?" açıklaması.** Bir önerinin gerekçesi; "en etkili" işareti sıralayıcı modelin puanından hesaplanır.
![Neden bu kelime](docs/ekran/02_neden_bu_kelime.png)

**3. Önerilerin metindeki yerleri.** Aynı kelimenin farklı çekimleri (ısı transferi / ısı transferini) tek öneri sayılır.
![Metinde işaretleme](docs/ekran/03_metinde_isaretleme.png)

**4. Terim işaretleme (Süreç / Görev / Malzeme).** Hibrit modelin çıktısı ve taslak altın etiketler. Bu örnek 20 altın
özetin ortancasıdır (tür F1 0,273; 20 özetin ortalaması 0,242): model malzemeleri büyük ölçüde buluyor, yöntem adlarının
çoğunu kaçırıyor.
![Terim işaretleme](docs/ekran/04_terim_isaretleme_fen.png)

**5. Fen dışı bir metin.** Sağlık ekonomisi özeti: alan tanınır, Süreç / Görev / Malzeme türleri gösterilmez, terimler tek
renkle işaretlenir.
![Fen dışı metin](docs/ekran/05_fen_disi_metin.png)

**6. Tam makale (PDF) modu.** 27 sayfalık bir makale: bulunan bölümler, ayıklanan kısımlar (İngilizce özet, kaynakça…),
her önerinin geçtiği bölümler. PDF'teki yazar kelimelerinin üçü de ilk 4 öneride.
![Tam makale modu](docs/ekran/06_tam_makale_pdf.png)

**7. Test sonuçları sekmesi.** Yöntem karşılaştırması ve terim işaretleme sonuçları.
![Test sonuçları](docs/ekran/07_test_sonuclari.png)

**8. Telefon görünümü.**

<img src="docs/ekran/08_telefon.png" alt="Telefon görünümü" width="300">

---

# Bölüm A — Anahtar kelime çıkarma

## Uygulamadaki güncel hâl (bütün alanlarla eğitim)

İlk sürüm yalnızca 13.574 fen/mühendislik makalesiyle kurulmuştu; aşağıdaki yöntem karşılaştırması o sürümle yapıldı.
82 PDF'in tek tek incelenmesi, kaçırılan kelimelerin çoğunun tek bir nedene dayandığını gösterdi: gerçek makalelerin çoğu
sosyal bilimlerden, sistem ise bu alanların kelimelerini hiç görmemişti. Uygulama artık derlemdeki **bütün alanlardan
138.343 makaleyle** kuruluyor ([src/egit_tum_alan.py](src/egit_tum_alan.py)). Test dergileri eğitimde kullanılmadı:

| Test | Önce F1@5 / F1@10 | Şimdi F1@5 / F1@10 | F1@5 farkı, %95 güven aralığı |
|---|---|---|---|
| 1.389 makale, fen dışı alanlar (özet) | 0,267 / 0,207 | **0,359 / 0,291** | +0,083 … +0,102 |
| 922 makale, fen/mühendislik (özet) | 0,271 / 0,215 | **0,289 / 0,243** | +0,009 … +0,026 |
| 40 yeni rastgele PDF (tam makale) | 0,311 / 0,245 | **0,431 / 0,341** | aşağıdaki nota bakın |

**Son hâlin ölçümü (bütün test kümesi, Türkçe yazar anahtar kelimesi olan 15.764 makale; F1@5 / F1@10):** fen/mühendislik 2.036 makale
**0,299 / 0,251**, diğer alanlar 13.728 makale **0,371 / 0,302** (F1@5 için %95 payı ±0,009 ve ±0,004). Rapora bu sayılar
alınmalı; yukarıdaki tablo önceki sistemle karşılaştırma içindir ve daha küçük bir örneklemle yapıldı. Aradan sonra eklenen
"kırpık parça" kuralı ("insan fiilleri" seçiliyken "fiilleri konusu" önerilmez) başarıyı değiştirmedi (F1@5 en çok +0,002).

*Özet satırları gömmesiz hâlde ve iki sistem aynı eşleştiriciyle ölçüldü. 40 PDF'te eğitim değişikliği tek başına F1@5'i
0,399'a çıkardı; kalan artış, hataları bu PDF'lerde görülüp düzeltilen başlık okuma kurallarından geliyor, bu yüzden 0,431
biraz iyimserdir. Bu 40 makaleden biri `pdf_test2` içinde de var.*

82 PDF'te yazarların 378 anahtar kelimesinden bulunan: **142 → 199**. Her makalenin durumu, bulunamayan her kelimenin
nedeni ve önceki/sonraki hâli: [results/makale_teshis.md](results/makale_teshis.md).

| Sorun | Çözüm | Etkisi |
|---|---|---|
| Yalnız fen makalelerinden istatistik | Bütün alanlar, ~10 bin makaleyle sıralayıcı | En büyük kazanç (fen dışı F1@5 0,265 → 0,356, geliştirme verisi) |
| "toplumsal cinsiyet" seçilince "toplumsal cinsiyet eşitsizliği" eleniyordu | Kısa ve uzun ifadenin ikisi de güçlüyse ikisi de kalır (puanı diğerinin en az %20'si) | F1@10 +0,03 |
| "Z kuşağı", "3D", "Kur'an", "Dârü'l-fünûn" bölünüyordu; "veri", "yeni" içeren ifadeler aday olamıyordu; İslâm ≠ İslam | Aday üretme ve kök bulma kuralları | Kök/ek yapısı kaynaklı kaçırma 23 → 10 |
| Tam makalede özetin yalnız 40 adayı puanlanıyordu | Özetin bütün adayları puanlanır; yalnız gövdede geçenlerin ağırlığı 0,25 | 42 ayar PDF'inde F1@5 0,340 → 0,377 (iç içe kuralıyla birlikte) |
| Ek öneriler konu dışıydı (tarih makalesine "3b baskı") | Bütün alanların sözlüğü; emin olunmayan gösterilmez | Makale başına 5 → ~1,3 öneri; yine de 82 makalede yalnız 2 isabet |
| Yeni PDF'lerin 17'sinde başlık yanlış okunuyordu | Künye/başlık ayırma kuralları | DergiPark kaydıyla aynı başlık: 23/40 → 38/40 |
| Terim işaretleme sosyal bilim özetlerinde neredeyse boştu | Metnin alanı tanınır; fen dışı metinlere ayrı CRF + sözlük | Özet başına ~3 → ~10 terim; fen altın testi değişmedi |

**Denenip alınmayanlar:** gömme (anlam) puanının sıralamada kullanılması yeni sistemde yalnız +0,001–0,004 kazandırdığı için
çıkarıldı (gömme modeli artık yalnız ek öneriler için kullanılır; `--no-embeddings` ile ana liste aynıdır); özet havuzunu
80/200 yapmak (kazanç yok); fen metinlerinde de ortak BIO modeli kullanmak (tür F1 0,28 → 0,26 düştüğü için alan ayrımı yapıldı).

**Kalanlar:** bulunamayan kelimelerin en sık nedeni artık sıralamada geride kalmak (69) ve yalnız gövdede geçmek (49);
24'ü makalede hiç geçmiyor. Fen dışı metinlerde terimler artık işaretleniyor ama türleri zorlama
kalıyor ("tasavvuf" → Görev): Süreç/Görev/Malzeme ayrımı fen metinleri için tasarlanmış. Fen dışı metinler için altın etiket
olmadığından tür doğruluğu orada ölçülmedi; yalnız yazar kelimelerini kapsama oranına bakıldı (hibrit, 250 dev özeti: %12 → %33). Bazı öneriler hâlâ kusurlu ("per", "Poir", yazar adı parçası).

## Yaklaşım: aday üretme + öğrenen sıralayıcı

*(Bu ve sonraki ölçümler, aksi yazmadıkça yalnız fen makaleleriyle kurulan ilk sürüme aittir: `models/fen`.)*

Bir makalenin anahtar kelimeleri genellikle metinde geçen kısa isim tamlamalarıdır. Bu nedenle:

1. **Aday üretme.** Başlık ve özetteki 1–4 kelimelik ifadeler çıkarılır. Durak kelime (*ve, ile, bu, için…*),
   sayı, noktalama içeren ya da fiil ekiyle biten (*…mıştır, …ilerek, …dığı*) ifadeler elenir.
2. **Türkçe kök birleştirme.** "yapay sinir ağları", "yapay sinir ağlarının", "yapay sinir ağı" aynı adaya
   indirgenir. Hafif bir ek atıcı çoğul/iyelik/hâl eklerini atar; birden çok ayırma mümkünse ("beto+nun" /
   "beton+un") derlemde kelime olarak geçen kök seçilir; ünsüz yumuşaması geri alınır (kitabı → kitap).
3. **Öznitelikler** (her aday için 20 civarı):
   * *sıklık ve konum:* metindeki sıklık, ilk geçtiği konum, başlıkta geçiyor mu, ilk cümlede mi, kaç cümleye yayılmış
   * *derlem istatistikleri* (13.574 eğitim makalesinden): IDF (genel kelimeler cezalandırılır),
     **anahtar kelime olma eğilimi** (bu ifade geçtiği makalelerin kaçında yazar tarafından anahtar kelime seçilmiş)
   * *yapı:* kelime sayısı, uzunluk, kısaltma mı, terim türü (Süreç/Görev/Malzeme), içeren/içerilen adayların sıklığı
   * *anlam benzerliği:* adayın makalenin bütünüyle anlamca ne kadar örtüştüğü — Türkçe bilimsel metinlerle
     eğitilmiş gömme modeli `musapeker/tr-en-sci-e5-base` (KeyBERT yaklaşımı)
4. **Sıralayıcı.** Gradient boosting sınıflandırıcı, dev dergilerindeki makalelerde "bu aday yazarın anahtar kelimesi mi?"
   sorusunu öğrenir; olasılığa göre sıralanır, iç içe geçen tekrarlar ("sinir ağı" ⊂ "yapay sinir ağı") ayıklanır.
   Arayüzde ayrıca edatla başlayan/biten öneriler ("… üzerine", "… hakkında") gösterilmez ve ifadeler sözlük
   biçimiyle yazılır: derlemde anahtar kelime olmuşsa yazarların kullandığı yazım ("yapay sinir ağlarının" →
   "yapay sinir ağları"), değilse hâl eki atılmış biçim ("bilimsel araştırmalarda" → "bilimsel araştırma");
   kısaltma ve özel adlar korunur (CNN, DergiPark). Tamlamalarda iyelik eki korunur ("zemin etkilerinin" →
   "zemin etkileri"). Deney grubu adları (aynı önekle birden çok numara: SO1, SO2) ve İngilizce ifadeler
   ("deep learning") önerilmez. Aynı kelimenin çekimleri (deyim, deyimler, deyimlerin) tek öneride birleştirilir;
   yarım kalan ifade derlemde neredeyse hep aynı kelimeyle sürüyorsa tamamlanır ("sonlu" → "sonlu elemanlar").
   Bu son adımlarla birlikte uygulamanın kendi listesi 922 test makalesinde F1@5 0,276 / F1@10 0,219 alıyor
   (aşağıdaki tablo, bu adımlardan önceki saf sıralayıcıyı ölçer: 0,277 / 0,217).
5. **Metinde geçmeyen öneriler.** Eğitim makalelerinde en az 2 kez yazar anahtar kelimesi olmuş 6.797 ifadenin gömmesi
   bir kez hesaplanır. Makaleye anlamca en yakın 100 ifade aday olur; ikinci bir sıralayıcı bunları anlam benzerliği,
   sözlük sıklığı ve metinle kelime örtüşmesine göre sıralar. Arayüzde ayrı bir liste olarak gösterilir.

Hiç elle etiket gerekmez: doğru cevap, yazarların makaleye kendi verdiği anahtar kelimelerdir.

## Sonuçlar

Test: test dergilerinden rastgele seçilen **922 makale** (başlık + özet; eğitimde ve sıralayıcı eğitiminde hiç
kullanılmadı), makale başına ortalama 4.5 yazar anahtar kelimesi. Eşleşme Türkçe ekler atılarak yapılır
("yapay sinir ağı" = "Yapay Sinir Ağları"). İlk çalıştırma ~40 dk (çoğu gömme hesaplama); gömmeler önbelleğe
alındığı için sonraki çalıştırmalar ~5 dk.

| Yöntem | P@5 | R@5 | **F1@5** | P@10 | R@10 | **F1@10** | Kısmi F1@5 | Kısmi F1@10 |
|---|---|---|---|---|---|---|---|---|
| 1. TF-IDF | 0.143 | 0.165 | **0.151** | 0.091 | 0.207 | **0.125** | 0.366 | 0.324 |
| 2. TextRank | 0.059 | 0.064 | **0.061** | 0.044 | 0.095 | **0.059** | 0.284 | 0.271 |
| 3. YAKE | 0.046 | 0.055 | **0.050** | 0.039 | 0.091 | **0.054** | 0.199 | 0.208 |
| 4. Sözlük eğilimi (KEA tarzı) | 0.208 | 0.238 | **0.219** | 0.129 | 0.291 | **0.177** | 0.342 | 0.299 |
| 5. Anlam benzerliği (KeyBERT tarzı) | 0.069 | 0.079 | **0.073** | 0.067 | 0.152 | **0.092** | 0.293 | 0.296 |
| 6a. Öğrenen sıralayıcı (gömmesiz) | 0.258 | 0.295 | **0.271** | 0.157 | 0.357 | **0.215** | 0.419 | 0.354 |
| 6b. **Öğrenen sıralayıcı (tüm öznitelikler)** | 0.263 | 0.302 | **0.277** | 0.158 | 0.359 | **0.217** | **0.426** | **0.354** |

*P@5: ilk 5 önerinin kaçta kaçı yazarın anahtar kelimesi. R@10: yazarın anahtar kelimelerinin kaçta kaçı ilk 10 öneride.
Kısmi eşleşme: öneri ile yazar kelimesinden biri diğerinin içinde geçiyor ve kısa olan uzun olanın en az yarısını
kapsıyor ("kaynakta ikili" ↔ "kaynakta ikili ayırma"; "analiz" ↔ "regresyon analizi" sayılır, 4 kelimelik bir öneri
içinde geçen tek kelime sayılmaz).*

**Ulaşılabilir üst sınır:** yazar anahtar kelimelerinin yalnızca **%57.9**'u özette aday olarak geçiyor.
Öğrenen sıralayıcı ilk 10 öneride yazar anahtar kelimelerinin %35.9'unu buluyor; yani metinde bulunabilecek
olanların **yaklaşık %62'sini** yakalıyor.

### Metinde geçmeyen anahtar kelimeler

Özette hiç geçmeyen yazar kelimesi olan 788 test makalesinde, bu kelimelere göre ilk 5 metin dışı öneri:

| Yöntem | P@5 | R@5 |
|---|---|---|
| Anlam benzerliği (sözlükte en yakın 5 ifade) | 0.017 | 0.041 |
| **Öğrenen sıralayıcı** | 0.033 | **0.081** |

Metinden seçilen listeye eklendiğinde (tüm yazar kelimelerine göre):

| Liste (metinden + metin dışı) | P | R | F1 | Kısmi F1 |
|---|---|---|---|---|
| 10 + 0 | 0.158 | 0.359 | 0.217 | 0.354 |
| 9 + 1 | 0.161 | 0.368 | 0.221 | 0.362 |
| **8 + 2** | 0.162 | 0.369 | **0.222** | **0.364** |
| 5 + 0 | 0.263 | 0.302 | **0.277** | 0.426 |
| 4 + 1 | 0.248 | 0.287 | 0.262 | 0.405 |

Metin dışı öneri zor bir görev: özette geçmeyen yazar kelimelerinin %31'i sözlükte var, ama yalnızca %15'i
makaleye anlamca en yakın 100 ifade arasına giriyor. Öğrenen sıralayıcı bunların yaklaşık yarısını ilk 5'e taşıyor.
Uzun listede (10 öneri) 1–2 metin dışı öneri eklemek başarıyı az da olsa artırıyor; kısa listede (5 öneri) azaltıyor.
Bu yüzden arayüzde metin dışı öneriler ana listeye karıştırılmaz, **ayrı bir liste** olarak gösterilir.

### Denenen ama uygulanmayan iyileştirmeler (ön deneyler)

| Deneme | Sonuç | Karar |
|---|---|---|
| Sıralayıcıyı daha çok makaleyle eğitmek | 150 → 300 → 600 → 1.150 makale: F1@5 0.239 → 0.259 → 0.267 → 0.277 | Kazanç 600'den sonra küçülüyor; eğitim makalesi eklemek (~1 saat ek gömme süresi) uygulanmadı |
| Aday havuzunu 40 → 60 / 80 yapmak | Üst sınır %48.9 → %51.2 / %52.1, ama F1@5 0.273 → 0.265 / 0.267 (gömmesiz) | Ek adaylar çoğunlukla yanlış pozitif; 40'ta kalındı |
| Geçmiş zaman fiil filtresine "-dik/-tik" eklemek | F1@5 0.276 → 0.270 ("manyetik", "genetik", "istatistik" de eleniyordu) | Geri alındı |

### Bulgular

* **Öğrenen sıralayıcı en iyi yöntem** — en iyi denetimsiz yönteme (TF-IDF) göre F1@5'te +%83 (0.151 → 0.277).
  Kısmi eşleşmede ilk 5 önerinin F1'i 0.426.
  Başarılı bir öneri setinde ilk 5 öneriden ortalama 1.3'ü yazarın birebir seçtiği anahtar kelimedir;
  diğerleri çoğu zaman yakın ama yazarın seçmediği ifadelerdir.
* **En etkili öznitelik "anahtar kelime olma eğilimi"** (derlemde bu ifadenin ne sıklıkla anahtar kelime seçildiği);
  tek başına da TF-IDF'i geçiyor (0.219). Ardından TF-IDF, anlam benzerliği ve konum geliyor.
* **YAKE ve TextRank Türkçede zayıf**: zengin çekim yapısı yüzünden aynı kelimenin biçimleri dağılıyor ve
  genel kelimeler ("çalışma", "sonuç", "yöntem") öne çıkıyor; derlem istatistiği kullanmadıkları için bunları ayıklayamıyorlar.
* **Anlam benzerliği tek başına zayıf (0.073)** ama sıralayıcıya küçük bir katkı veriyor (0.271 → 0.277):
  makalenin genel konusuna benzeyen uzun ifadeleri seçme eğiliminde; sıklık ve derlem istatistikleriyle birleşince işe yarıyor.
  Gömmesiz sürüm neredeyse aynı başarıda olduğu için ~1 GB'lık model olmadan da sistem kullanılabilir.

### Tam makale (PDF) modu

Arayüzde makalenin PDF'i yüklenebilir (ya da tam metni yapıştırılabilir). İşlem adımları ([src/tam_metin.py](src/tam_metin.py)):

1. **Metin çıkarma:** `pypdf` ile sayfa sayfa. Taranmış (resim) PDF'lerde metin olmadığı için uyarı verilir.
2. **Temizlik:** sayfalarda tekrar eden başlık/altlık satırları (dergi adı, cilt-sayı, DOI) ve sayfa numaraları atılır;
   satır sonunda bölünmüş kelimeler birleştirilir. Yapıştırılan metinde de aynı kurallar uygulanır.
3. **Bölümlere ayırma:** Öz, Giriş, Yöntem, Bulgular, Tartışma, Sonuç ve numaralı diğer başlıklar.
4. **Ayıklama:** yazarın **“Anahtar Kelimeler” satırı** metinden çıkarılır — aksi hâlde sistem cevabı doğrudan
   okurdu — ama karşılaştırma için saklanır; böylece **yüklenen her PDF için sonuç yazarın kendi kelimeleriyle
   otomatik karşılaştırılır**. İngilizce özet/anahtar kelimeler, kaynakça, teşekkür/etik beyanlar da atılır.
   Dipnottaki kaynak bilgileri (dergi/üniversite adları, “s. 178”, “Bk.”) ve metin içindeki beyanlar
   (“Yazar Katkıları: …”, “Yapay Zeka Bildirimi: …”) da atılır.
5. **Puanlama (özete dayalı):** sıralayıcı özetlerle eğitildiği için temel puan, başlık + özet üzerindeki sıralayıcı
   puanıdır; tam metin bu puanı gövdedeki geçiş sayısına göre yeniden sıralar: `puan × (1 + 0,5·log(1 + gövdedeki geçiş))`.
   Özette hiç geçmeyen bir ifade ancak gövdede en az 4 kez geçiyorsa, dörtte bir puanla listeye girebilir (ilk sürüm: ≥ 3 bölüm, yarı puan).
   Ağırlıklar ayrı bir 20 makalelik *ayar* kümesinde seçildi (aşağıya bakın).
   Özet bulunamazsa tam metin adaylarının sıklıkları özet ölçeğine indirgenip doğrudan sıralayıcıya verilir.
   Her öneride geçtiği bölümler gösterilir.

**Neden özete dayalı?** İlk denemede tam metnin tüm adayları doğrudan sıralayıcıya verildi; sonuç özet modundan
*kötü* çıktı (F1@5 0,201 ↔ 0,240). Sebep: tam metinde bir kez geçen ama derlemde sık anahtar kelime olan ifadeler
(dipnottaki “Pamukkale Üniversitesi … Dergisi”, beyandaki “Proje yönetimi”, “yapay zeka”) yüksek puan alıyordu.
Özete dayalı yeniden sıralama bu sorunu ortadan kaldırıp tam metnin asıl katkısını (konunun makale boyunca
tekrarlanması) kullanıyor.

Derlemde (DergiPark) yalnızca özetler olduğu için tam makale modu büyük ölçekte ölçülemez. Bunun yerine
[src/pdf_degerlendir.py](src/pdf_degerlendir.py) bir klasördeki PDF'lerde “başlık + özet” ile “tam makale” modlarını
yazarların kelimelerine göre karşılaştırır ve her PDF'i bir de yapıştırılmış metin olarak işleyip iki yolun tutarlılığını ölçer:

```powershell
python pdf_degerlendir.py ..\data\pdf_test      # sonuç: results/tam_metin_sonuclari.md
```

**İki ayrı PDF kümesi** kullanıldı (ikisi de eğitim derleminden sonra yayımlanmış 2026 sayılarından):

* **Test kümesi** (`data/pdf_test`, 20 makale): kullanıcı tarafından DergiPark'tan rastgele seçildi; yaklaşık 12 dergi,
  çoğu sosyal bilimler. Ağırlık seçiminde **hiç kullanılmadı**.
* **Ayar kümesi** (`data/pdf_test2`, 20 makale): [src/pdf_indir.py](src/pdf_indir.py) ile DergiPark'ın açık OAI-PMH
  arayüzünden, Eylül–Aralık 2026 Türkçe makale kayıtları sabit tohumla (2026) karıştırılıp sırayla indirildi; elle seçim
  yok, aynı komutla tekrarlanabilir. Çoğu ilahiyat, edebiyat ve tarih. Ağırlıklar burada seçildi
  ([src/tam_metin_ayarla.py](src/tam_metin_ayarla.py), sonuç: `results/tam_metin_ayar.md`).

```powershell
python pdf_indir.py ..\data\pdf_test2 --n 20 --exclude ..\data\pdf_test
python tam_metin_ayarla.py --ayar ..\data\pdf_test2 --test ..\data\pdf_test
```

**Test kümesi sonuçları (ilk sürüm, 20 makale; güncel sonuçlar: `results/tam_metin_sonuclari*.md`):**

| Mod | P@5 | R@5 | F1@5 | P@10 | R@10 | F1@10 | Yazar kelimelerinin metinde geçme oranı |
|---|---|---|---|---|---|---|---|
| Başlık + özet | 0,210 | 0,292 | 0,240 | 0,125 | 0,329 | 0,178 | %76,6 |
| Tam makale (önceden seçilen ağırlıklar; tutarlılık düzeltmelerinden önce) | 0,220 | 0,305 | 0,251 | 0,125 | 0,342 | 0,180 | %88,8 |
| **Tam makale (ayar kümesinde seçilen ağırlıklar)** | **0,250** | **0,342** | **0,284** | **0,150** | **0,397** | **0,214** | %88,8 |

* Kısmi eşleşmeyle (ek bilgi; kural Bölüm A'daki kısmi sütunlarla aynı): başlık + özet kF1@5 0,443 / kF1@10 0,359;
  tam makale kF1@5 0,467 / kF1@10 0,389. Yani ilk 5 önerinin ~%42'si yazar kelimelerinden biriyle en az kısmen örtüşüyor.
  Arayüzde de yazarın kelimesi birebir bulunmadığında ama kısmen eşleşen bir öneri varsa “≈ kısmen bulundu” gösterilir.
  Kök eşleştirmesi türetme eklerini atmadığı için “orman” ↔ “Ormanlık Alanlar” gibi anlamca yakın çiftler kısmi
  sayılmaz (-lık'ı atmak “sağlık → sağ”, “gözlük → göz” gibi yanlış eşleşmeler üretirdi).
* Tam makale, yalnız özete göre F1@5'te **+0,044** (yaklaşık %18) daha iyi. Ayar kümesinde de aynı yönde
  (0,266 → 0,276); yani iyileşme tek bir kümeye özgü değil.
* PDF ↔ aynı makalenin yapıştırılmış metni: ilk 10 önerinin **%96**'sı aynı (güncel sürümde %100).
* Özet modunun yeni makalelerdeki başarısı (F1@5 0,240 ve 0,266), 922 makalelik test kümesindekine (0,276) yakın:
  sistem eğitimde görmediği dergilerde, ağırlıkla sosyal bilim ve ilahiyat makalelerinde de benzer çalışıyor.
* Yazar kelimelerinin metinde bulunma oranı tam metinle %77'den %89'a çıkıyor; bunların hepsini doğru sıralamak için
  tam metin verisiyle eğitilmiş bir model gerekir (derlemde yalnızca özet var).
* PDF okuma kuralları gerçek dergi düzenlerine göre düzeltildi (ilk sürümde test kümesinin 6'sında özet bulunamıyor,
  9'unda başlık yanlış çıkıyordu; ayar kümesinde 6 PDF'te özet bulunamıyordu): metinle aynı satırdaki başlıklar
  (“Öz: …”, “Öz Bu çalışma…”), iki sütunlu künye (“Makale Bilgisi ÖZET”), başlığından ayrı düşmüş özet metni, atıf ve
  kenar sütunu satırları, sayfa başlıkları, başlık önündeki süs işaretleri (“■Özet”), eski yazı tiplerinin bozuk
  harfleri (“KüreselleĢme” → “Küreselleşme”). Özet, başlığından ayrı düştüğünde yazarın “Anahtar Kelimeler” satırı
  özete karışıp cevabı sızdırabiliyordu; bu da engellendi. Şu an 40 PDF'in 39'unda başlık, özet ve yazar kelimeleri doğru okunuyor
  (kalan biri, başına “Geri Çekme Bildirimi” sayfası eklenmiş bir makale; başlığı yanlış çıkıyor).

### Tutarlılık testleri

İki betik uygulamayı bir kullanıcı gibi zorlar; hiçbiri başarı ayarlamak için test kümesini kullanmaz:

```powershell
python tutarlilik_testi.py ozet   # aynı özet farklı biçimlerde (ayrıca: pdf, bio; "pdf 1/2" yarısını çalıştırır)
python sunucu_testi.py            # bozuk, uç ve eşzamanlı istekler
```

| Aynı özet şu biçimde yapıştırılırsa (30 dev makalesi) | İlk 10 önerinin aynı kalan kısmı: önce → sonra |
|---|---|
| satırlara bölünmüş / fazla boşluklu / iki kez | %100 → %100 |
| satır sonunda tireyle bölünmüş kelimeler (PDF'ten kopyalama) | %87 → %99 |
| "Öz" başlığı ve "Anahtar Kelimeler: …" satırıyla birlikte | %84 → %100 |
| başlık tümüyle büyük harfli | %98 → %98 |
| son cümlesi eksik | %89 → %90 |
| başlık girilmemiş | %72 → %72 (başlık gerçek bilgi taşır; girilmesi önerilir) |

* **Bulunan en önemli hata:** İngilizce ifade filtresi "nitrifikasyon", "antibiyotik", "silo", "ergonomi" gibi Türkçe
  terimleri de eliyordu. Uygulamanın gerçek F1@5'i bu yüzden 0,264'tü; düzeltmeyle 0,276 oldu (922 test makalesi,
  fark +0,012, %95 güven aralığı +0,008…+0,016; kural dev kümesinde seçildi, testte bir kez ölçüldü).
* Aynı kelimenin çekimleri (deyim / deyimler / deyimlerin / deyimin) ayrı öneriler olarak çıkıyordu; artık çıkmıyor
  (30 özet ve 20 PDF'in 500 önerisinde 0 tekrar).
* "Metinde geçmeyen" önerilerin bir kısmı aslında metinde başka çekimle geçiyordu. Başlık/özette geçip ana listeyle
  çakışmayanlar ilk 10'un sonuna alındı (test F1@10 0,215 → 0,219); kalanlar "metinde geçiyor" diye işaretlenir.
* 5 / 10 / 15 önerilik listeler 922 test makalesinin hepsinde birbirinin başlangıcıdır.
* Hatalı isteklerde bağlantı kopuyordu (5 durum); artık anlaşılır bir hata mesajı dönüyor.
* Bilinen kalanlar: PDF ile yapıştırılmış metin 20 makalenin birkaçında bir öneri farklı; bazı öneriler hâlâ ekli
  ("kocanın") ya da yarım ("adam saat").

### Bölüm B ile ilişkisi

İlk tasarımda (Bölüm B) özetteki *her* terim geçişi işaretleniyordu; bu, yazarın seçtiği 4–5 anahtar kelimeyi bulmakla
aynı iş değil (bir özette 10–15 terim geçer). Kendi makale özetleriyle yapılan denemede bu fark görülünce sistem
*anahtar kelime çıkarma* görevine göre yeniden kuruldu; terim işaretleme dizinleme amaçlı ikinci bir çıktı olarak korundu.

---

# Bölüm B — Terim işaretleme (Süreç / Görev / Malzeme)

Türkçe bilimsel makale özetlerinde **Süreç/Yöntem**, **Görev** ve **Malzeme** terimlerini işaretleyen bölüm.
Amaç, makaleleri kavramlarına göre dizinlemeyi kolaylaştırmaktır.

| | |
|---|---|
| **Veri** | DergiPark Türkçe makale özetleri + yazarların verdiği Türkçe anahtar kelimeler (fen/mühendislik alanları) |
| **Kapsam** | Terim sözlüğü (gazetteer) ile hazır dizi etiketleyicinin (CRF) karşılaştırılması + hibrit |
| **Ölçüm** | Terim sınırı F1 ve terim türü (sınır + tür) F1 — Türkçe altın test kümesinde (ön etiketleme Claude ile; gözden geçirilecek) |

## Neden bu tasarım?

Türkçede ScienceIE benzeri, terimleri türüyle etiketlenmiş açık bir veri seti yoktur. Bu yüzden:

1. **Eğitim verisi uzaktan denetimle (distant supervision) üretildi.** DergiPark'ta her makalenin yazarı kendi
   anahtar kelimelerini vermiştir. Bu kelimeler özette aranır ve bulunan geçişler otomatik olarak etiketlenir
   (**gümüş etiket**). Türkçe çekim ekleri yüzünden birebir arama yetmez; "yapay sinir ağları" ↔ "yapay sinir
   ağlarının", "kitap" ↔ "kitabı" (ünsüz yumuşaması) gibi biçimler de eşleştirilir.
2. **Terim türleri üç aşamada atanır:** (a) en sık 700 anahtar kelime elle etiketlenmiş tohum sözlük
   ([data/tr/tur_sozlugu.tsv](data/tr/tur_sozlugu.tsv)), (b) Türkçe baş-sözcük kuralları — tamlamanın türünü son sözcük
   belirler: "…yöntemi" → Süreç, "…tespiti" → Görev, "…oksit" → Malzeme, (c) geri kalanlar için tohum
   sözlükten öğrenen karakter n-gram sınıflandırıcı.
3. **Gümüş etiketler yoğunlaştırılır:** yazarlar her terimi anahtar kelime olarak vermediği için, eğitim özetlerinde
   genel terim sözlüğündeki (en az 2 makalede anahtar kelime olmuş) terimler de işaretlenir.
4. **Değerlendirme ayrı bir altın kümede yapılır:** eğitimde hiç görülmemiş dergilerden 30 özet,
   386 terim ([data/tr/altin_etiketler.json](data/tr/altin_etiketler.json)). 10 özet ayar (doğrulama), 20 özet son test için.

### Tür tanımları (ScienceIE'nin Türkçe uyarlaması)

| Tür | Tanım | Örnekler |
|---|---|---|
| **Süreç** | yöntem, teknik, algoritma, model, işlem, analiz, doğal süreç | derin öğrenme, sonlu elemanlar yöntemi, korozyon, adsorpsiyon |
| **Görev** | çözülmek istenen problem, uygulamanın amacı | nesne tespiti, elektrik yük tahmini, araç rotalama problemi |
| **Malzeme** | fiziksel malzeme/madde, organizma/ürün, cihaz, veri/veri seti | uçucu kül, grafen oksit, laktik asit bakterisi, veri kümesi |
| *Diğer* | yer adı, özellik/ölçüm büyüklüğü, genel kavram (terim sayılmaz) | Türkiye, basınç dayanımı, sürdürülebilirlik |

## Yöntemler

1. **Terim sözlüğü.** Eğitim dergilerindeki 13.574 makalenin yazar anahtar kelimelerinden türlü bir sözlük kurulur.
   Metinde soldan sağa en uzun eşleşme aranır (son sözcük ekli biçimiyle de eşleşebilir).
   Filtreler: `min_count` (en az kaç makalede anahtar kelime olmuş) ve tek kelimelik terimler için
   *etiketlenme oranı* (anahtar kelime olduğu makale / geçtiği makale; "grafen" tutulur, "tespit" elenir).
2. **CRF dizi etiketleyici.** Türkçeye uyarlanmış öznitelikler: kök yaklaşımı (önek 3–6), ek dizisi (sonek 2–5),
   kesme işaretli ek, büyük harf/kısaltma, son ünlü, ±2 pencere bağlamı. Gümüş verilerle eğitilir.
3. **Hibrit.** CRF'ye sözlüğün çıktısı öznitelik olarak verilir. Gümüş etiketler yazar anahtar kelimelerinden
   geldiği için, eğitimde bir cümlenin sözlük özniteliği o makaleyi **görmemiş** bir sözlükten üretilir
   (belge bazlı 5 katlı jackknife) — aksi halde model sözlüğü ezberler.

Tüm yöntemlere aynı **belge içi tutarlılık** son işlemi uygulanır: bir ifade özette bir yerde terim olarak
bulunduysa diğer geçişleri de işaretlenir; "araç rotalama problemi (ÇPARP)" kalıbındaki kısaltma terimin türünü alır.

## Sonuçlar (altın test kümesi)

Altın test: **20 özet, 251 terim** (eğitimde görülmemiş dergiler; ayarlarda hiç kullanılmadı).
Ayarlar ayrı 10 özetlik altın doğrulama kümesinde seçildi. Eğitim: 25.825 gümüş etiketli cümle; ayar + eğitim ≈ 17 dk.

| Yöntem | Sınır P | Sınır R | **Sınır F1** | Tür P | Tür R | **Tür F1** | Kısmi örtüşme F1 |
|---|---|---|---|---|---|---|---|
| 1. Terim sözlüğü | 0.273 | 0.287 | **0.280** | 0.235 | 0.247 | **0.241** | 0.614 |
| 2. CRF dizi etiketleyici | 0.351 | 0.259 | **0.298** | 0.303 | 0.223 | **0.257** | 0.596 |
| 3. Hibrit (CRF + sözlük) | 0.332 | 0.255 | **0.288** | 0.285 | 0.219 | **0.248** | 0.622 |

Arayüz ayrıca terimin çekimli geçişlerini de işaretler (grafen → grafenin). Bununla tür F1: sözlük 0.240, CRF 0.264,
hibrit 0.251 — tablodan farkı küme boyutuna göre önemsiz; amaç aynı terimin her geçişte işaretlenmesidir.

Tür bazında tür F1 (CRF): Süreç 0.260 · Görev 0.314 · Malzeme 0.235.
Ayrıntılı tablolar ve hata analizi: [results/results.md](results/results.md).

### Geliştirme süreci (raporda anlatılabilir)

| Sürüm | Değişiklik | CRF tür F1 |
|---|---|---|
| v1 | Gümüş etiket = yalnızca makalenin kendi anahtar kelimeleri; ayar gümüş veride | 0.102 |
| v2 | + yoğun gümüş etiket (genel sözlük), tek kelime oran filtresi, ayar altın doğrulama kümesinde | 0.240 |
| v3 | + belge içi tutarlılık (kısaltma ve terim yayma) | **0.257** |

v1'de modeller terimlerin yalnızca %5–8'ini buluyordu: yazarlar bir özette 4–5 anahtar kelime verirken özette
10–15 terim geçer, dolayısıyla eksik etiketlerle eğitilen CRF "çoğu şey terim değildir" diye öğreniyordu.

**Denenip benimsenmeyenler** ([deneme_govde_bio/DENEME_NOTU.md](deneme_govde_bio/DENEME_NOTU.md)): daha doğru bir gövde
bulucu (Bölüm A test F1@5: kazanç yok) ve CRF'nin "terim değil" eğilimini dengelemek (ayar kümesinde tür F1 0,279 → 0,354,
testte 0,257 → 0,253). Ayar kümesindeki kazanç teste taşınmadığı için ikisi de uygulamaya alınmadı.

*Etiketler hakkında:* altın kümenin ön etiketlemesi Claude ile yapılmıştır ve öğrenci tarafından gözden geçirilmelidir.

### Bulgular

* **CRF en iyi sonucu veriyor**, ama sözlükle arası küçük (0.257'ye karşı 0.241). CRF'nin kesinliği daha yüksek (0.30'a karşı 0.24),
  sözlüğün bulma oranı daha yüksek.
* **Hibrit beklenen kazancı getirmedi.** Gümüş etiketlerin kendisi sözlükten üretildiği için CRF sözlük özniteliğine
  fazla güveniyor; jackknife bunu azaltsa da tamamen gidermiyor.
* **Kısmi örtüşme F1 ≈ 0.60–0.62:** terimlerin çoğu bulunuyor ama sınırları tam tutmuyor. Türkçe tamlamalarda
  ("doğrusal olmayan itme analizi yöntemiyle") terimin nerede başlayıp bittiği belirsiz; sınır hataları baskın.
* **Kaçırılanlar** çoğunlukla sözlükte olmayan özel adlar ve kısaltmalar (CBAM, Newtonian, Pekmez Kola), **yanlış
  pozitifler** ise bazen terim olan genel sözcükler (deprem, beton, çinko).
* **Belge içi tutarlılık** tüm yöntemlere +0.013–0.018 kazandırıyor.
* Projenin ilk denemesinde aynı CRF yaklaşımı İngilizce ScienceIE'de, elle etiketli eğitim verisiyle 0.29 tür F1 almıştı.
  Türkçede hiç elle etiketli eğitim verisi olmadan 0.26'ya ulaşılması, uzaktan denetimin işe yaradığını gösteriyor.

## Proje yapısı

```
src/
  tr_text.py          Türkçe küçük harf (I→ı, İ→i), ofsetli tokenleştirme, cümle bölme, ek toleranslı eşleştirme
  tr_corpus.py        DergiPark derlemini yükler, fen/mühendislik alanlarına süzer
  tr_silver.py        Tür atayıcı + gümüş etiketli eğitim/dev verisi + türlü terim sözlüğü
  tr_gold.py          Elle etiketlenmiş altın test kümesini BIO biçimine çevirir
  gazetteer.py        Yöntem 1: Türkçe terim sözlüğü
  crf_tagger.py       Yöntem 2: CRF; Yöntem 3: CRF + sözlük (hibrit)
  postprocess.py      Belge içi tutarlılık (kısaltma ve terim yayma)
  evaluate.py         Sınır F1, tür F1, tür bazında F1, kısmi örtüşme F1
  run_experiments.py  Ayar (altın doğrulama) + altın test değerlendirmesi
  analiz_sozluk.py    Sözlük filtrelerinin etkisi analizi
  anahtar.py          Bölüm A: aday üretme, Türkçe kök birleştirme, öznitelikler, KeywordExtractor
  run_keywords.py     Bölüm A deneyleri: TF-IDF, TextRank, YAKE, sözlük eğilimi, gömme, öğrenen sıralayıcı
  tam_metin.py        Tam makale: PDF/metinden bölümler, yazar anahtar kelimeleri, temizlik
  pdf_degerlendir.py  PDF klasöründe özet ↔ tam makale karşılaştırması ve PDF ↔ metin tutarlılığı
  pdf_indir.py        DergiPark OAI-PMH'den rastgele (sabit tohumlu) Türkçe makale PDF'i indirme
  tam_metin_ayarla.py Tam makale ağırlıklarını bir PDF kümesinde seçip başka kümede test etme
  govde.py            Dikkatli gövde bulucu: aynı kelimenin çekimlerini birleştirir (yalnızca gösterim ve işaretleme)
  govde_testi.py      Gövde bulucunun 131 kelimelik denetim listesi
  tutarlilik_testi.py Aynı makale farklı biçimlerde → sonuç değişiyor mu
  sunucu_testi.py     Bozuk, uç ve eşzamanlı isteklerle dayanıklılık testi
  egit_tum_alan.py    Uygulamanın modellerini bütün alanlarla eğitir
  bio_alan.py         Metnin alanına göre (fen / diğer) BIO modeli seçer
  teshis.py           PDF klasöründe her yazar kelimesi için: bulundu mu, hangi aşamada kayboldu
  teshis_rapor.py     Teşhis çıktılarından makale makale rapor
  app.py              Web arayüzü (http://localhost:8000)
  demo.py             Terminalden kullanım
web/index.html        Web arayüzü sayfası
data/tr/
  raw/                DergiPark parquet dosyaları (train/dev/test — dergi bazlı ayrım)
  tur_sozlugu.tsv     Elle etiketlenmiş tohum tür sözlüğü (700 terim)
  terim_sozlugu.json  Tüm yazar anahtar kelimelerinden türlü terim sözlüğü
  silver_train.jsonl  Gümüş etiketli eğitim cümleleri
  altin_etiketler.json, altin_metinler.json, gold_dev.jsonl, gold_test.jsonl   Altın küme (10 doğrulama + 20 test)
  ornek_makaleler.json  Arayüzdeki "Örnek makale" düğmesi için 200 test makalesi
  gomme_onbellek.pkl, belge_gomme_onbellek.pkl   Gömme önbellekleri (run_keywords.py ikinci kez ~5 dk sürer)
results/              anahtar_kelime_sonuclari.md/json, results.md/json, sozluk_boyutu_analizi.md, test tahminleri
models/               Eğitilmiş modeller
```

## Çalıştırma

**Kısa yol (Windows):** eğitilmiş modeller `models/` klasöründeyse `baslat.bat` dosyasına çift tıklamak yeterli; arayüz
tarayıcıda açılır. Eksik Python kütüphanesi varsa kurmadan önce sorar. Arayüz birkaç saniyede kullanıma hazır olur; yalnız
"Ek öneriler" için gereken gömme modeli arkada yüklenir (ilk açılışta ~1 GB iner, internet yoksa uygulama onsuz çalışır).
Python 3.13 ve 3.14 ile denendi. Komutlarla, baştan eğiterek:

```powershell
pip install -r requirements.txt
cd src
python veri_indir.py        # eğitim derlemi → data/tr/raw (~190 MB)
python tr_silver.py         # türlü sözlük + gümüş veri (~1 dk)
python tr_gold.py           # altın test kümesi
python run_experiments.py   # Bölüm B: ayar + eğitim + değerlendirme (~17 dk)
python run_keywords.py      # Bölüm A: derlem istatistikleri + gömmeler + sıralayıcı (~40 dk; ilk çalıştırmada gömme modeli ~1 GB indirilir)
python egit_tum_alan.py     # uygulamanın modelleri: bütün alanlar (istatistik + sıralayıcı ~20 dk; gömme ve CRF adımlarıyla toplam ~1 saat)
python app.py               # web arayüzü → http://localhost:8000
```

`python egit_tum_alan.py --deneme` aynı adımları küçük bir örnekle birkaç dakikada dener.

Eğitilmiş modeller `models/` klasörüne kaydedilir; bir kez eğitildikten sonra arayüz doğrudan açılır, yeniden
eğitim gerekmez. Gömme modeli olmadan hızlı açılış için: `python app.py --no-embeddings` (ana liste
aynıdır; yalnız ek öneriler gösterilmez).

Terminalden (terim işaretleme):
```powershell
python demo.py "Bu çalışmada yapay sinir ağları ile beton basınç dayanımı tahmini yapılmıştır."
```

### Web arayüzü
* **Tam makale (PDF)**: PDF sürüklenip bırakılır ya da tam metin yapıştırılır. Bulunan bölümler, ayıklanan kısımlar,
  PDF'ten okunan yazar anahtar kelimeleri ve her önerinin geçtiği bölümler gösterilir.
* **Başlık + özet**: başlık (isteğe bağlı) ve özet yapıştırılıp *Anahtar kelimeleri bul* (Ctrl+Enter).
  Önem sırasıyla anahtar kelimeler, türleri ve metindeki yerleri (sarı) gösterilir; bir anahtar kelimenin üzerine
  gelince metindeki geçişleri işaretlenir. Listenin başlığındaki 5 / 10 / 15 ile
  gösterilen sayı yeniden analiz yapılmadan değişir; her modun sonucu ve seçimleri mod değişince korunur. Altında **ek öneriler**
  (benzer makalelerde kullanılmış 5 anahtar kelime) ayrı listelenir.
* **neden?**: her önerinin gerekçesi (başlıkta mı, kaç kez geçiyor, kaç makalede yazarlar anahtar kelime seçmiş).
  Sıralama ve "en etkili" işareti modelden gelir: o bilgi sıradan bir adayınkiyle değiştirilip puandaki düşüş ölçülür.
* **Seçilenleri kopyala / Excel için indir**: işaretli kelimeler `Anahtar Kelimeler: a, b, c` biçiminde kopyalanır ya da
  Türkçe Excel'in doğrudan açtığı CSV olarak iner.
* Metin fen / mühendislik dışı görünüyorsa Süreç / Görev / Malzeme türleri gösterilmez, terimler tek renkle işaretlenir.
* **Örnek makale**: test dergilerinden bir makale getirir ve yazarın gerçek anahtar kelimeleriyle karşılaştırır
  (✓ bulundu ve kaçıncı sırada — metinden ya da metin dışı önerilerden / ✗ metinde var ama bulunamadı /
  – özette hiç geçmiyor).
* **Terim işaretleme** (açılır bölüm): Hibrit, CRF, Terim sözlüğü ya da *Karşılaştır*; altın kümeden gelen örneklerde
  altın etiketler (taslak) ve her modelin F1'i gösterilir.
* **Test sonuçları** sekmesi: iki bölümün karşılaştırma tabloları.

## Sınırlılıklar ve dürüstlük notları

* **Altın etiketler** proje kapsamında ön-etiketlenmiştir (Claude yardımıyla) ve öğrenci tarafından gözden
  geçirilmelidir. Test kümesi 20 özet / 251 terim ile küçüktür; özellikle Görev türü (28 terim) için sonuçlar oynaktır.
* **Gümüş etiketler gürültülüdür:** sözlükle yoğunlaştırılsa da bazı terimler eksik, bazı genel sözcükler fazla
  işaretlenir (bkz. [results/sozluk_boyutu_analizi.md](results/sozluk_boyutu_analizi.md)).
* Bölüm B'nin fen modelinde 13.574 fen/mühendislik makalesinden rastgele 4.000'inin özetleri kullanıldı (süre nedeniyle); sözlük ise tüm makalelerden kurulur.
* Kaynak metinlerde bazı sözcükler bitişik yazılmıştır (ör. "Durdurmagücü") — DergiPark verisinden gelen gürültü.
* Veri lisansı: DergiPark derlemi CC BY-NC-SA 4.0 (ticari olmayan kullanım, kaynak gösterilerek).
* **Anahtar kelime üst sınırı:** yazarların anahtar kelimelerinin yaklaşık yarısı özette hiç geçmez (genel alan adları,
  İngilizce terimler, metinde başka biçimde ifade edilen kavramlar). Metinden seçim yapan hiçbir yöntem bunları bulamaz;
  bu yüzden F1 değerleri 1'e değil bu üst sınıra göre yorumlanmalıdır.
* Gömme modeli `musapeker/tr-en-sci-e5-base` aynı DergiPark derleminin Türkçe–İngilizce özet çiftleriyle eğitilmiştir
  (lisans CC BY-NC 4.0). Test makaleleri modelin eğitiminde görülmüş olabileceğinden, anlam benzerliği öznitelikli
  sonuçlar biraz iyimser olabilir; bu nedenle gömmesiz sıralayıcının sonucu da ayrıca verilmiştir.

## Geliştirme fikirleri

* Altın kümeyi büyütmek (100+ özet) ve bir kısmını doğrulama için ayırmak.
* Zemberek ile gerçek kök/ek çözümlemesi (önek yaklaşımı yerine).
* Türkçe önceden eğitilmiş dil modeli (BERTurk) + CRF.
* Gümüş etiketleri kendi kendine eğitim (self-training) ile genişletmek.

## Kaynaklar

* DergiPark Türkçe–İngilizce bilimsel özetler: https://huggingface.co/datasets/musapeker/dergipark-tr-en-abstracts
* Pala & Çiçekli (2007), *Turkish Keyphrase Extraction Using KEA*
* Witten vd. (1999), *KEA: Practical Automatic Keyphrase Extraction* — anahtar kelime olma eğilimi özniteliği
* Mihalcea & Tarau (2004), *TextRank*; Campos vd. (2020), *YAKE!*; Grootendorst (2020), *KeyBERT*
* Türkçe bilimsel gömme modeli: https://huggingface.co/musapeker/tr-en-sci-e5-base
* Augenstein vd. (2017), *SemEval-2017 Task 10: ScienceIE* — tür tanımları buradan uyarlanmıştır.
