# Tam makale değerlendirmesi

40 PDF (yazar anahtar kelimesi okunabilenler). Doğru cevap: PDF'teki “Anahtar Kelimeler” satırı (analizden önce metinden çıkarıldı). Tam eşleşme, Türkçe ekler atılarak.

| Mod | P@5 | R@5 | F1@5 | P@10 | R@10 | F1@10 | Yazar kelimelerinin metinde geçme oranı |
|---|---|---|---|---|---|---|---|
| Başlık + özet | 0.405 | 0.477 | 0.422 | 0.247 | 0.568 | 0.336 | 69.8% |
| Tam makale | 0.415 | 0.486 | 0.431 | 0.253 | 0.573 | 0.341 | 91.1% |

**Kısmi eşleşme** (ek bilgi; ana ölçü yukarıdaki tam eşleşme): biri diğerinin içinde ardışık geçiyor ve kısa olan uzun olanın en az yarısını kapsıyor (“Tarım Sektörü” ↔ “tarım sektörü”, “Popüler Kültür” ↔ “popüler kültür ürünleri” sayılır; 4 kelimelik öneri ⊃ 1 kelime sayılmaz). 922 makalelik testteki kısmi sütunlarla aynı kural.

| Mod | kP@5 | kR@5 | kF1@5 | kP@10 | kR@10 | kF1@10 |
|---|---|---|---|---|---|---|
| Başlık + özet | 0.550 | 0.544 | 0.530 | 0.383 | 0.646 | 0.467 |
| Tam makale | 0.585 | 0.560 | 0.554 | 0.378 | 0.663 | 0.469 |

PDF ↔ yapıştırılmış metin tutarlılığı (ilk 10 önerinin ortak oranı): **99%**

| PDF | Yazar kelimesi | İlk 10'da (özet) | İlk 10'da (tam makale) | Tutarlılık | Bulunan bölümler |
|---|---|---|---|---|---|
| dergipark-1701215.pdf | 4 | 2 | 2 | 100% | Özet, Giriş, 1.1. Araştırmanın amacı, 1.2. Araştırmanın önemi, 2.1. Araştırmanın deseni, 2.2. Araştırmanın çalışma grubu, 2.3. Veri toplama araçları ve süreci, 2.3.1. Dijital Medya Üzerine Çalışma İnceleme Formu, 2.4. Verilerin analizi, 2.5. Araştırmanın etik izni, Bulgular, Sonuç, 3. FINDINGS, DISCUSSION, AND RESULTS |
| dergipark-1769138.pdf | 3 | 2 | 1 | 100% | Özet, Giriş, Yöntem, Bulgular, 3.1 Elastik özellikler, 3.1.1 Young Modülü, 3.1.2 Bulk Modülü, 3.1.3 Kayma Modülü, 3.1.4 Poisson oranı, 3.2 Elektronik Bant Yapısı ve Durum Yoğunluğu (DOS), 3.3 Fonon durum yoğunluğu, 3.4 Optik özellikler, 3.4.2 Absorpsiyon, 3.4.3 Kayıp fonksiyonu, 3.4.4 İletkenlik, 3.4.5 Dielektrik fonksiyonu, 3.4.6 Kırılma indisi, Sonuç |
| dergipark-1772097.pdf | 3 | 3 | 3 | 100% | Özet, Giriş, 1.5. Dönem Stilleri, 1.6. Yaş ve Cinsiyet, 1.7. Toplumun Değer Yargıları ve İnanç Etkisi, 1.10. Mekan Boyutları, Sonuç |
| dergipark-1773330.pdf | 3 | 0 | 0 | 100% | Özet, Giriş, 1. Suçun Maddi Konusu, 2. Fail, 3. Mağdur, 4. Fiil, 1. Teşebbüs, 2. İştirak, 3. İçtima, 1. Kasten Öldürme Suçu Bakımından Aranan İnsan Olma Şartı, Sonuç |
| dergipark-1780488.pdf | 5 | 5 | 4 | 100% | Özet, Metin, Giriş, Sonuç |
| dergipark-1791471.pdf | 6 | 3 | 3 | 100% | Özet, Giriş, Yöntem, Bulgular |
| dergipark-1806630.pdf | 5 | 3 | 3 | 100% | Özet, Giriş, 1. Mesnevihan Derviş Mahmud Dede ve Tercüme-i Sevâkıb, 1.2. Tercüme-i Sevâkıb'ın İntihapları, 1.3. Sahih Ahmed Dede'nin Tercüme-i Sevâkıb İntihabı, 2. İsmail Rüsûhî Dede ve Minhâcü'l-Fukarâ, 2.2. Sahih Ahmed Dede'nin Minhâcü'l-Fukarâ İntihabı, 3. Nüsha Tavsifleri, 4. Tercüme-i Sevâkıb İntihabı'nın Metni56, Sonuç |
| dergipark-1812027.pdf | 5 | 2 | 2 | 100% | Özet, Giriş, 1. Maçın Organize Edilme Nedeni ve Hazırlık Süreci, 3. Pietro Canonica'nın Yaptığı Atatürk Büst ve Heykelleri, 4.1. İkinci Gazi Büstü Maçı (Mart-Nisan 1930), 4.3. Halkevleri Voleybol Müsabakaları (1941), Sonuç |
| dergipark-1820114.pdf | 4 | 2 | 2 | 100% | Özet, Giriş, Yöntem, Bulgular, 1. TYMM'nin Temel Özellikleri ve Önceki Programlardan Farklılıkları, 9 Ö7, Ö8, Ö13, Ö14, Ö23, Ö26, Ö32, Ö35, Ö39, 3. TYMM'nin Öğretmen ve Öğrenci Motivasyonu Üzerindeki Etkileri, 4. TYMM'nin Öğrencilere Kazandırdığı Beceriler ile Kazandıramama Sebepleri, 5. TYMM'nin Ölçme-Değerlendirme Yaklaşımı, 6. TYMM'nin Sürdürülebilirliğine İlişkin Öneriler, 5 Ö7, Ö14, Ö31, Ö35, Ö40, 2 Ö32, Ö38, 7 Ö9, Ö10, Ö16, Ö24, Ö25, Ö29, Ö34, Sonuç |
| dergipark-1820927.pdf | 5 | 3 | 3 | 100% | Özet, Giriş, 2. Ergonomik açıdan kişiye özel ayarlanabilen iş istasyonları kurulması, Sonuç |
| dergipark-1823859.pdf | 4 | 1 | 1 | 100% | Özet, Giriş, Yöntem, 3. Optimizasyon Yöntemi, 1. Başlangıçta, kesme hızı ve diş başına ilerleme için, 3. Bu değerlendirme sonucunda aday çözümün amaç, 4. Sıcaklık güncellemesi ve durdurma koşulu olarak her, Bulgular, Bulgular |
| dergipark-1824286.pdf | 5 | 3 | 4 | 100% | Özet, Giriş, Yöntem, Bulgular, 1. Malzeme ve İşçilik Özellikleri, 2. Geometrik Düzen ve Kompozisyon, 3. Bitkisel Motifler, 4. Yazı ve Kaligrafi Kullanımı, 5. Süsleme Sanatının Fonksiyonu, Sonuç |
| dergipark-1835214.pdf | 6 | 5 | 5 | 100% | Özet, Giriş, 2.1. İnsanın Failliği Meselesi: Cebr, Tefvîz ve Kesb Tartışmaları, 2.2. Sadrüşşerîa'nın Faillik Anlayışı, 2.3. Birgivî'nin Tartışmalardaki Yeri, 3. İbrahim Şehrezûrî el-Kûrânî'nin Eleştirileri, 4. Debbâğî'nin Cevapları: Mantık, Metot ve Eleştiri Çizgisi, 4.1. İhtilafın Temel Odakları, 4.4. Meşîet Ayetlerinde İrade ve İcra Ayrımı, 4.6. Cebriyye ve Mu'tezile Eleştirisi Ekseninde Hak Mezhep Savunusu, Sonuç |
| dergipark-1837543.pdf | 5 | 3 | 4 | 100% | Özet, Giriş, 2. Türkiye'de İslam Felsefesi Tarihyazımının Dönüşüm Evreleri, 2.1. Oryantalist Mirasın İthali: Tercüme Evresi ve Epistemolojik Sınırlar, 2.2. Yerli Bir Zemin Arayışı: Millî ve Didaktik Tarihyazımı, 2.3. Metodolojik Olgunlaşma: Sistematik ve Akademik Derlemeler Evresi, 2.4. Paradigma Değişimi: Bütüncül ve Post-Oryantalist Tarihyazımı, Sonuç |
| dergipark-1839003.pdf | 6 | 2 | 2 | 100% | Özet, Giriş, 2. Nevevî'nin Dârekutnî'nin Tenkitlerine Karşı Savunma Yöntemleri, 2.1. Ziyâdetü's-Sika İlkesi ile Yapılan Savunular, 2.2. Mütâbaat ve Şevâhid Bağlamında Yapılan Savunular, 2.4. Müslim'in Mukaddime'de Ortaya Koyduğu Metod ile İrtibatlandırması, 2.5. Nevevî'nin Dârekutnî'nin Tenkitlerini Doğrudan Reddettiği Durumlar, 3. Nevevî'nin Dârekutnî'nin Tenkitlerini Kabul Ettiği Durumlar, 4. Nevevî'nin Dârekutnî'nin Tenkitleri Karşısında Sükût Ettiği Durumlar, Sonuç |
| dergipark-1840906.pdf | 6 | 4 | 4 | 100% | Özet, Giriş, Sonuç |
| dergipark-1841434.pdf | 5 | 3 | 3 | 100% | Özet, Giriş, 2. Ulumul Kur'ân'ın Tanımı ve Tarihi Gelişim Süreci, 4.1. Esbâb-ı Nüzûl, 4.1.1. Esbâb-ı Nüzûl Hâdiselerini, Belli Nüzul Kalıplarıyla Aktarması, 4.1.2.  Sebeb-i Nüzûl Kalıplarını Kullanmaksızın Nüzûl Bilgilerini Aktarması, 4.2. Nâsih ve Mensûh, 4.2.1.  Nesh Kavramını Kullanarak Konuyla İlgili Bilgi Vermesi, 4.2.2.  Nesh Kavramını Kullanmaksızın Konuyla Alakalı Bilgi Vermesi, 4.2.3. Kur'ân - Sünnet Arasındaki Nesh İlişkisine Değinmesi, 4.3. Müşkilü'l-Kur'ân, 4.4. Muhkem ve Müteşâbih, 4.5. Mübhemâtü'l-Kur'ân, Sonuç |
| dergipark-1861500.pdf | 6 | 4 | 4 | 100% | Özet, Giriş, 1. Etno-Dinî Liderlik: Kelardeştî'nin Mensubu Olduğu Ateşbegîlerin Yaresan, 2. Kelardeştî Hareketine Yön Veren Mehdilik Söylemi: Yaresan İnancındaki, 4. İlk Huzursuzluklar, Devlet Müdahalesi ve İsyanın Bastırılması, 5. Kelardeştî'nin Tutuklanışının Ardından Sarayda Sorgulanması, Sonuç |
| dergipark-1863659.pdf | 5 | 1 | 1 | 100% | Özet, Giriş, 2. Metinlerarasılık, 2.1. Hauntoloji, 2.2. İdeal Ev Kavramı, 3. Sürrealizm, 3.1. René Magritte, 3.2. Sürrealist Sinema, Bulgular, 4.1. Vivarium Filmi (2019), 4.2. Metinlerarasılık Ekseninde Vivarium (2019), 4.3. Sürreal Bir Hayalet Banliyö, Sonuç |
| dergipark-1863987.pdf | 5 | 4 | 4 | 100% | Özet, Giriş, 1. Hitit Mobilyalarında Aslan, 1.1. Aslan Ayaklı Yatak, 1.2. Aslan Ayaklı Sandalye, 1.3. Aslan Ayaklı Sandık, 2. Hitit Dekoratif Ürünlerinde Aslan, 2.1. Aslan Heykeli, 2.2. Aslan Ritonu, 2.3. Aslan Protomu, 2.4. Aslan Başı, Sonuç |
| dergipark-1864668.pdf | 6 | 2 | 2 | 100% | Özet, Giriş, 2. Osmanlı Saray Gastronomisinde Stratejik Bir Hammadde Olarak Gül, Sonuç |
| dergipark-1867860.pdf | 4 | 2 | 2 | 100% | Özet, Giriş, Yöntem, Bulgular, Sonuç |
| dergipark-1881874.pdf | 5 | 2 | 2 | 100% | Özet, Metin, Metin, 1. Mondros Mütarekesi Sonrasi 14'üncü Kolordunun Durumu, 2. İzmir'in İşgali, 3. İşgal Sonrasi 14'üncü Kolordunun Durumu, 4. İşgal Sonrasi 14'üncü Kolordunun Faaliyetleri, Sonuç |
| dergipark-1882821.pdf | 3 | 0 | 0 | 100% | Özet, Giriş, Sonuç |
| dergipark-1886164.pdf | 4 | 2 | 1 | 100% | Özet, Giriş, Sonuç |
| dergipark-1889865.pdf | 3 | 3 | 3 | 100% | Özet, Bulgular, Giriş, Yöntem, Bulgular, Sonuç |
| dergipark-1904435.pdf | 4 | 4 | 4 | 100% | Özet, Giriş, Yöntem, 3. LİTERATÜR İNCELEMESİ, 3.1. Nesne İlişkileri ve Romantik İlişki Kalitesi, 3.2. Zihinselleştirme ve Romantik İlişkiler, 3.3. Affetme ve İlişkisel Onarım, 4. BÜTÜNLEŞTİRİCİ KURAMSAL MODEL, Sonuç |
| dergipark-1905774.pdf | 7 | 2 | 2 | 100% | Özet, Giriş, Metin, 1. Genel Olarak, 2. Kurban Bayramı Açısından Hac İzni, 3. Hafta Tatili Açısından Hac İzni, 4. Avans İzin Açısından Hac İzni, 1. Ücretsiz İzin ve Hac İzni Talebinin Değerlendirilmesi, 2. Ücretsiz Yol İzni Kapsamında Hac İzni, 1. İzin Talebinde Bulunulması Gereken Zaman, 2. İzinlerin Planlanması, 3. İşverenin İzin Talebini Değerlendirmesi, 4. İzin Süresi, 5. İzin Türlerinin Sıralaması ve Birlikte Uygulanması, 6. Hac İzni Sürecinde İş Organizasyonu, Sonuç |
| dergipark-1912915.pdf | 5 | 1 | 1 | 100% | Özet, Giriş, Sonuç |
| dergipark-1915448.pdf | 1 | 1 | 1 | 90% | Özet, Giriş, Yöntem, Bulgular, Sonuç |
| dergipark-1919593.pdf | 6 | 1 | 3 | 100% | Özet, Giriş, Yöntem, Bulgular |
| dergipark-1921001.pdf | 6 | 6 | 6 | 100% | Özet, Giriş, Yöntem, Bulgular, 2.1. Azerbaycan Türkçesinde Organ Adlarıyla Kurulan Birleşik İsimlerde Yapı, Sonuç |
| dergipark-1924463.pdf | 3 | 3 | 3 | 100% | Özet, Giriş, Yöntem, 4. Sınıf 98 25,9, Bulgular |
| dergipark-1931917.pdf | 5 | 2 | 3 | 100% | Özet, Giriş, 2. Yönetici Denklemler ve Çözüm Yöntemi, 3. Sayısal Uygulamalar, Sonuç |
| dergipark-1932665.pdf | 1 | 1 | 1 | 100% | Özet, Giriş, Yöntem, Sonuç |
| dergipark-1942964.pdf | 4 | 0 | 1 | 90% | Özet, Giriş, 2. MAKROEKONOMİK ÇERÇEVEDE HIZLI TÜKETİM, Yöntem, 3.1. Veri Seti ve Örneklem, 3.2. Model Spesifikasyonu, 3.3. Model Seçimi ve Tahmin Yöntemi, Bulgular, Sonuç |
| dergipark-1947700.pdf | 5 | 1 | 1 | 90% | Özet, Giriş, Yöntem, 2.1. Araştırma Modeli/ Deseni, 2.2. Çalışma Grubu, 2.3. Veri Toplama Araçları, 2.4. Veri Toplama Süreci, 2.5. Verilerin Analizi, 2.6. Etik Husular, Bulgular, Sonuç |
| dergipark-1951156.pdf | 5 | 2 | 2 | 100% | Özet, Giriş, Yöntem, Sonuç |
| dergipark-2011241.pdf | 4 | 4 | 4 | 100% | Özet, Giriş, Bulgular, Tartışma |
| dergipark-2063079.pdf | 5 | 5 | 4 | 100% | Özet, Metin, Yöntem, Bulgular, Sonuç |