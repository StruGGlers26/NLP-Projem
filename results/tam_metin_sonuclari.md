# Tam makale değerlendirmesi

22 PDF (yazar anahtar kelimesi okunabilenler). Doğru cevap: PDF'teki “Anahtar Kelimeler” satırı (analizden önce metinden çıkarıldı). Tam eşleşme, Türkçe ekler atılarak.

| Mod | P@5 | R@5 | F1@5 | P@10 | R@10 | F1@10 | Yazar kelimelerinin metinde geçme oranı |
|---|---|---|---|---|---|---|---|
| Başlık + özet | 0.355 | 0.463 | 0.394 | 0.214 | 0.533 | 0.300 | 83.8% |
| Tam makale | 0.355 | 0.464 | 0.395 | 0.223 | 0.557 | 0.313 | 92.5% |

**Kısmi eşleşme** (ek bilgi; ana ölçü yukarıdaki tam eşleşme): biri diğerinin içinde ardışık geçiyor ve kısa olan uzun olanın en az yarısını kapsıyor (“Tarım Sektörü” ↔ “tarım sektörü”, “Popüler Kültür” ↔ “popüler kültür ürünleri” sayılır; 4 kelimelik öneri ⊃ 1 kelime sayılmaz). 922 makalelik testteki kısmi sütunlarla aynı kural.

| Mod | kP@5 | kR@5 | kF1@5 | kP@10 | kR@10 | kF1@10 |
|---|---|---|---|---|---|---|
| Başlık + özet | 0.545 | 0.567 | 0.545 | 0.382 | 0.702 | 0.484 |
| Tam makale | 0.555 | 0.584 | 0.559 | 0.409 | 0.715 | 0.508 |

PDF ↔ yapıştırılmış metin tutarlılığı (ilk 10 önerinin ortak oranı): **97%**

| PDF | Yazar kelimesi | İlk 10'da (özet) | İlk 10'da (tam makale) | Tutarlılık | Bulunan bölümler |
|---|---|---|---|---|---|
| 10.16985-mtad.1898655-5762571.pdf | 6 | 4 | 4 | 100% | Özet, Giriş, Sonuç |
| 10.18657-yonveek.1855729-5568109.pdf | 3 | 3 | 3 | 100% | Özet, Giriş, 1. Türkiye Tahmini Alzheimer Sayısı, 2. Kişi Başına Gayri Safi Yurtiçi Hasıla $ (Yıllık), 3. Cari Sağlık Harcaması $ (Yıllık), Sonuç |
| 10.18657-yonveek.1859115-5583204.pdf | 3 | 3 | 3 | 100% | Özet, Giriş, Sonuç |
| 10.18657-yonveek.1865421-5612505.pdf | 4 | 2 | 2 | 100% | Özet, Giriş, Yöntem, Bulgular, Sonuç |
| 10.19159-tutad.2044555-6466763.pdf | 6 | 2 | 2 | 100% | Özet, Giriş, Yöntem, 3.1. Yaş ve kuru ot verimi, 3.2. Ham protein oranı ve HP verimi, 3.3. ADF ve NDF oranları, 3.4. Nispi yem değeri, 3.5. Makro besin maddeleri, Sonuç |
| 10.21497-sefad.1934069-5930643.pdf | 5 | 2 | 2 | 100% | Özet, Giriş, Tartışma, Sonuç |
| 10.25064-mulkiye.1847081-5529618.pdf | 5 | 2 | 2 | 80% | Özet, Giriş, Sonuç |
| 10.25064-mulkiye.1975923-6133507.pdf | 5 | 3 | 3 | 80% | Özet, Giriş, Sonuç |
| 10.37991-sosdus.2101402-6747737.pdf | 3 | 3 | 3 | 100% | Özet, Giriş, Yöntem, Bulgular, 3.3. Sınıf Öğretmeni Adaylarının Girişimcilik Özellikleri Puanlarının, Bulgular, Sonuç |
| 10.37991-sosdus.2102566-6753723.pdf | 5 | 4 | 4 | 100% | Özet, Giriş, 1.1.1. Z Kuşağının Dijital Kültürdeki Konumlanışı ve Sosyal Kimlik İnşası, 1.1.2. Sosyal Medyada Kimlik İnşası ve Benlik Sunumu, 1.1.3. Gelişmeleri Kaçırma Korkusu (GKK) ve Dijital Kaygılar, 1.1.4. Sosyal Kimlik İnşası ve Benlik Sunumu ile Gelişmeleri Kaçırma Korkusu, Yöntem, Bulgular, 3.1. Sosyal Medyada Benlik Sunumu ve Kimlik İnşası, 3.2. Gelişmeleri Kaçırma Korkusu (GKK), 3.3. Sosyal Medya Kullanım Motivasyonları, Sonuç |
| 10.65692-jmfs.1859292-5584012.pdf | 4 | 1 | 1 | 100% | Özet, Giriş, 1.1. Araştırmanın amacı ve önemi, 1.2. Problem cümlesi, 1.3. Alt problemler, Yöntem, Bulgular, 2.1. Koristler, 2.2. Koro şefleri, 3. Sonuçlar ve Öneriler |
| 10.65692-jmfs.1938737-5953449.pdf | 5 | 2 | 2 | 100% | Özet, Giriş, 2. Ontolojik Engel Olarak Arketip Evreninde Trajik Bireyin Yokluğu, 3. Teolojik Engel Bağlamıyla Arınma ve İbret, 4. Sosyolojik ve Politik Engele Karşı 'Emniyet Sübabı' Olarak Hiciv, 5. Tamponlanmış Benliğin Sahneye Çıkışı ve Trajedinin Bedeli, Sonuç |
| 10.65692-jmfs.2036178-6424950.pdf | 3 | 1 | 1 | 90% | Özet, Giriş, 1.1. Çalışmanın amacı, 1.2. Araştırma soruları, 1.3. Evren ve örneklem, 1.4. Çalışmanın yöntemi, 1.5. Sınırlılıklar, 2. Hicaz makamının tanımları ve Nazari yaklaşımlar, 2.1. Safiyyüddîn Abdülmü'min Urmevî'nin “Hicazî” tanımı, 2.2. Abdülkādir Merâgî'nin “Hicazî” tanımı, 2.3. Hızır bin Abdullah'ın “Hicaz” tanımı, 2.4. Lâdikli Mehmed Çelebi'nin er-Risâletü'l Fethiyye'sinde Hicaz tanımı, 2.5. Kadızâde Tirevî'nin Hicaz tanımı, 2.7. Dimitri Kantemiroğlu'nun Hicaz tanımı, 2.8. Hızır Ağa'nın Tefhîmü'l-Makâmât'ında Hicaz perdesi, 2.9. Kiltzanidis'in Hicaz tanımı, 2.10. Nâyî Osman Dede'nin Hicaz tanımı, 2.11. Abdülbâkî Nâsır Dede'nin Hicaz tanımı, 2.12. Tanbûrî Cemil Bey'in Hicaz tanımı, 2.13. Mehmet Zekaî Dede'nin Hicaz tanımı, 2.14. Yılmaz Öztuna'nın Hicaz tanımı, 2.15. Yakup Fikret Kutluğ'un Hicaz tanımı, 2.16. İsmail Hakkı Özkan'da Hicaz tanımı, 2.17. Sühan İrden'e göre Hicaz tanımı, 3. Seçilen Eserlerin Makamsal Analizleri, 3.3. Zaharya'ya ait Hicaz eserin giriş nağmelerine yönelik makamsal analiz, Sonuç |
| 10.66570-msdergisi.1938033-5949833.pdf | 3 | 1 | 1 | 90% | Özet, Giriş, Sonuç |
| 10.66570-msdergisi.2043469-6461474.pdf | 6 | 1 | 0 | 100% | Özet, Metin, Sonuç |
| 10.68813-akader.2026.158045-5788983.pdf | 3 | 1 | 1 | 100% | Özet, Giriş, 2. Günlük Türü ve Yazarlık Performansı, 3. Oğuz Atay'ın Günlük'ünde Yazarlık Bilinci, 4. Estetik Gerilim ve Roman Poetikasına Yansıma, Sonuç |
| acarindex-dijital-kultur-ve-egitim-12438 | 4 | 1 | 3 | 100% | Özet, Giriş, Yöntem, Bulgular, Sonuç |
| Havaalanı Acil Durum Tatbikatlarında ARF | 4 | 1 | 1 | 100% | Özet, Giriş, 2. KAVRAMSAL ÇERÇEVE, 3.1. Araştırmanın Amacı ve Kapsamı, 3.2. Veri Kaynakları ve Araştırmanın Kapsamı, 3.3. Verilerin Analizi, 3.4. Veri Kalitesi ve Araştırmanın Sınırlılıkları, Bulgular, Sonuç |
| Lise Öğrencilerinin Dijital Okuryazarlık | 3 | 3 | 3 | 100% | Özet, Giriş, Yöntem, Bulgular, 1. Dijital okuryazarlık —, Tartışma, Sonuç |
| Türk Büyükelçilerinin Raporları ve Görüş | 6 | 3 | 3 | 100% | Özet, Giriş, 3. NASYONAL SOSYALİZMİN YÜKSELİŞİ VE ANKARA'NIN İLK DEĞERLENDİRMELERİ, 4. EKONOMİK NÜFUZ ARAYIŞI: DEMİRYOLLARI, KREDİLER VE TİCARET, 5. DIŞ POLİTİKADA YÖN DEĞİŞİMİ VE ANKARA'NIN KONUMLANIŞI, 6. SAVAŞIN EŞİĞİNDE: REJİMİN ÇÖZÜLÜŞÜ VE TÜRKİYE'NİN TERCİHİ (1938-1939), Sonuç |
| TÜRKİYE’DE TARIM, ORMAN ALANLARI VE ÇEVR | 5 | 1 | 2 | 100% | Özet, Giriş, 1. LİTERATÜR TARAMASI, 2.1. Veri Seti ve Model, Yöntem, Bulgular, Sonuç |
| Üniversite Öğrencilerinde Yaşam Memnuniy | 3 | 3 | 3 | 100% | Özet, Giriş, Yöntem, Bulgular, Tartışma, Sonuç |