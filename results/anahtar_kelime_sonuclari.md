# Anahtar kelime çıkarma sonuçları

Test: test dergilerinden 922 makale (başlık + özet), makale başına ortalama 4.5 yazar anahtar kelimesi.
Eşleşme: Türkçe ekler atılarak (kök eşleştirme). Sıralayıcı dev dergilerinde eğitildi; derlem istatistikleri eğitim dergilerinden.
Kısmi eşleşme: öneri ile yazar kelimesinden biri diğerinin içinde geçiyorsa doğru sayılır ("kaynakta ikili" ↔ "kaynakta ikili ayırma") ve kısa olan uzun olanın en az yarısını kapsıyorsa.

| Yöntem | P@5 | R@5 | **F1@5** | P@10 | R@10 | **F1@10** | Kısmi F1@5 | Kısmi F1@10 |
|---|---|---|---|---|---|---|---|---|
| 1. TF-IDF | 0.143 | 0.165 | **0.151** | 0.091 | 0.207 | **0.125** | 0.366 | 0.324 |
| 2. TextRank | 0.059 | 0.064 | **0.061** | 0.044 | 0.095 | **0.059** | 0.284 | 0.271 |
| 3. YAKE | 0.046 | 0.055 | **0.050** | 0.039 | 0.091 | **0.054** | 0.199 | 0.208 |
| 4. Sözlük eğilimi | 0.208 | 0.238 | **0.219** | 0.129 | 0.291 | **0.177** | 0.342 | 0.299 |
| 5. Anlam benzerliği (KeyBERT tarzı) | 0.069 | 0.079 | **0.073** | 0.067 | 0.152 | **0.092** | 0.293 | 0.296 |
| 6a. Öğrenen sıralayıcı (gömmesiz) | 0.258 | 0.295 | **0.271** | 0.157 | 0.357 | **0.215** | 0.419 | 0.354 |
| 6b. Öğrenen sıralayıcı (tüm öznitelikler) | 0.263 | 0.302 | **0.277** | 0.158 | 0.359 | **0.217** | 0.426 | 0.354 |

## Ulaşılabilir üst sınır

* Yazar anahtar kelimelerinin metinde (aday olarak) geçme oranı: **57.9%** — metinden seçen hiçbir yöntem bunu aşamaz.
* Ön eleme havuzunda (ilk 40 aday) bulunma oranı: **49.0%** (havuzu 60/80'e çıkarmak üst sınırı ~2 puan artırıyor ama F1'i artırmıyor — ön deney)

## Metinde geçmeyen anahtar kelimeler

Sözlük: eğitim makalelerinde en az 2 kez yazar anahtar kelimesi olmuş 6797 ifade. Metin dışı yazar kelimesi olan 788 test makalesinde, metin dışı yazar kelimelerine göre:

| Yöntem | P@5 | R@5 |
|---|---|---|
| Anlam benzerliği | 0.017 | 0.041 |
| Öğrenen sıralayıcı | 0.033 | 0.081 |

Üst sınır: metin dışı yazar kelimelerinin 15.1%'i ilk 100 benzer sözlük ifadesi arasında.

Birleşik liste (metinden seçilen + metin dışı öneri), tüm yazar kelimelerine göre:

| Liste | P | R | F1 | Kısmi F1 |
|---|---|---|---|---|
| 5+0 | 0.263 | 0.302 | 0.277 | 0.426 |
| 4+1 | 0.248 | 0.287 | 0.262 | 0.405 |
| 3+2 | 0.220 | 0.255 | 0.233 | 0.364 |
| 2+3 | 0.177 | 0.206 | 0.187 | 0.303 |
| 10+0 | 0.158 | 0.359 | 0.217 | 0.354 |
| 9+1 | 0.161 | 0.368 | 0.221 | 0.362 |
| 8+2 | 0.162 | 0.369 | 0.222 | 0.364 |
| 7+3 | 0.159 | 0.363 | 0.218 | 0.359 |

## Veri miktarı analizi (öğrenme eğrisi)

| Eğitim makalesi | F1@5 | F1@10 | Kısmi F1@5 |
|---|---|---|---|
| 150 | 0.239 | 0.200 | 0.391 |
| 300 | 0.259 | 0.210 | 0.413 |
| 600 | 0.267 | 0.212 | 0.415 |
| 1150 | 0.277 | 0.217 | 0.426 |

## Öğrenen sıralayıcıda en etkili öznitelikler

* `keyphraseness`: 0.2753
* `tfidf`: 0.1190
* `emb_sim`: 0.0890
* `super_tf`: 0.0738
* `n_chars`: 0.0618
* `first_pos`: 0.0431
* `n_sents`: 0.0325
* `spread`: 0.0301
* `emb_rank`: 0.0218
* `kw_count`: 0.0212

Toplam süre: 4.7 dk.