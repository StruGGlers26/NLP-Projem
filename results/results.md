# Türkçe altın test sonuçları

Altın test: 20 özet, 150 cümle, 251 terim (elle etiketli, eğitimde görülmemiş dergiler; ayarlarda kullanılmadı).
Eğitim: 25825 yoğun gümüş etiketli cümle. Sözlük: 25025 terim (min_count=1, tek kelimede min_ratio=0.05). CRF: c1=0.3, c2=0.1. Ayar + eğitim süresi: 16.9 dk.

## Özet

| Yöntem | Sınır P | Sınır R | **Sınır F1** | Tür P | Tür R | **Tür F1** | Kısmi örtüşme F1 |
|---|---|---|---|---|---|---|---|
| 1. Terim sözlüğü | 0.273 | 0.287 | **0.280** | 0.235 | 0.247 | **0.241** | 0.614 |
| 2. CRF dizi etiketleyici | 0.351 | 0.259 | **0.298** | 0.303 | 0.223 | **0.257** | 0.596 |
| 3. Hibrit (CRF + sözlük) | 0.332 | 0.255 | **0.288** | 0.285 | 0.219 | **0.248** | 0.622 |

## Belge içi tutarlılık son işleminin etkisi

| Yöntem | Son işlemsiz tür F1 | Son işlemli tür F1 |
|---|---|---|
| 1. Terim sözlüğü | 0.228 | 0.241 |
| 2. CRF dizi etiketleyici | 0.240 | 0.257 |
| 3. Hibrit (CRF + sözlük) | 0.230 | 0.248 |

## Ayrıntılar

### 1. Terim sözlüğü

| Ölçüt | P | R | F1 |
|---|---|---|---|
| Sınır (tür yok) | 0.273 | 0.287 | **0.280** |
| Sınır + tür | 0.235 | 0.247 | **0.241** |
| Kısmi örtüşme | 0.598 | 0.629 | **0.614** |
| └ Süreç (129 terim) | 0.262 | 0.217 | 0.237 |
| └ Görev (28 terim) | 0.276 | 0.286 | 0.281 |
| └ Malzeme (94 terim) | 0.203 | 0.277 | 0.234 |
| Makro F1 (türler) | | | 0.251 |

**Yanlış pozitif örnekleri:** `deprem [Süreç]`, `Pekmez [Malzeme]`, `depreme [Süreç]`, `Deprem [Süreç]`, `Maps [Malzeme]`, `LSTM [Süreç]`, `çinko [Malzeme]`, `SDÜ [Malzeme]`, `reçine [Malzeme]`, `beton [Malzeme]`, `şeker [Malzeme]`, `pekmez [Malzeme]`, `karaciğer [Malzeme]`, `DenseNet121 [Malzeme]`, `Kalite Kriterleri [Malzeme]`

**Kaçırılan örnekleri:** `Newtonian [Süreç]`, `CBAM [Süreç]`, `reçine transfer kalıplama [Süreç]`, `Pekmez Limon [Malzeme]`, `Pekmez Kola [Malzeme]`, `Pekmez Gazoz [Malzeme]`, `çinko - glisin [Malzeme]`, `SDÜ Campus Maps [Malzeme]`, `yapı stokunun [Malzeme]`, `yol tarifi [Görev]`, `hava durumu verileri [Malzeme]`, `DenseNet121 [Süreç]`, `Power Law modelleri [Süreç]`, `kapasite eğrileri [Malzeme]`, `klasik araç rotalama probleminin [Görev]`

**Tür karışıklıkları (sınır doğru, tür yanlış):** Süreç → Malzeme: 8, Malzeme → Görev: 2

### 2. CRF dizi etiketleyici

| Ölçüt | P | R | F1 |
|---|---|---|---|
| Sınır (tür yok) | 0.351 | 0.259 | **0.298** |
| Sınır + tür | 0.303 | 0.223 | **0.257** |
| Kısmi örtüşme | 0.703 | 0.518 | **0.596** |
| └ Süreç (129 terim) | 0.326 | 0.217 | 0.260 |
| └ Görev (28 terim) | 0.348 | 0.286 | 0.314 |
| └ Malzeme (94 terim) | 0.263 | 0.213 | 0.235 |
| Makro F1 (türler) | | | 0.270 |

**Yanlış pozitif örnekleri:** `deprem [Süreç]`, `Pekmez [Malzeme]`, `depreme [Süreç]`, `Deprem [Süreç]`, `çinko [Malzeme]`, `agrega [Malzeme]`, `beton [Malzeme]`, `LSTM [Süreç]`, `pekmez [Malzeme]`, `karaciğer [Malzeme]`, `DenseNet121 [Malzeme]`, `BT [Malzeme]`, `özellik çıkarımı [Görev]`, `CNN [Süreç]`, `kompozit [Malzeme]`

**Kaçırılan örnekleri:** `Newtonian [Süreç]`, `CBAM [Süreç]`, `reçine transfer kalıplama [Süreç]`, `Pekmez Kola [Malzeme]`, `Pekmez Gazoz [Malzeme]`, `çinko - glisin [Malzeme]`, `SDÜ Campus Maps [Malzeme]`, `yapı stokunun [Malzeme]`, `yol tarifi [Görev]`, `seyreltici [Malzeme]`, `hava durumu verileri [Malzeme]`, `geri dönüştürülmüş agrega [Malzeme]`, `DenseNet121 [Süreç]`, `Power Law modelleri [Süreç]`, `kapasite eğrileri [Malzeme]`

**Tür karışıklıkları (sınır doğru, tür yanlış):** Süreç → Malzeme: 6, Malzeme → Görev: 2, Süreç → Görev: 1

### 3. Hibrit (CRF + sözlük)

| Ölçüt | P | R | F1 |
|---|---|---|---|
| Sınır (tür yok) | 0.332 | 0.255 | **0.288** |
| Sınır + tür | 0.285 | 0.219 | **0.248** |
| Kısmi örtüşme | 0.715 | 0.550 | **0.622** |
| └ Süreç (129 terim) | 0.292 | 0.202 | 0.239 |
| └ Görev (28 terim) | 0.375 | 0.321 | 0.346 |
| └ Malzeme (94 terim) | 0.250 | 0.213 | 0.230 |
| Makro F1 (türler) | | | 0.272 |

**Yanlış pozitif örnekleri:** `deprem [Süreç]`, `Pekmez [Malzeme]`, `LSTM [Süreç]`, `depreme [Süreç]`, `Deprem [Süreç]`, `çinko [Malzeme]`, `agrega [Malzeme]`, `beton [Malzeme]`, `pekmez [Malzeme]`, `karaciğer [Malzeme]`, `DenseNet121 [Malzeme]`, `BT [Malzeme]`, `özellik çıkarımı [Görev]`, `bıldırcın [Malzeme]`, `CNN [Süreç]`

**Kaçırılan örnekleri:** `Newtonian [Süreç]`, `CBAM [Süreç]`, `reçine transfer kalıplama [Süreç]`, `Pekmez Limon [Malzeme]`, `Pekmez Kola [Malzeme]`, `Pekmez Gazoz [Malzeme]`, `çinko - glisin [Malzeme]`, `SDÜ Campus Maps [Malzeme]`, `yapı stokunun [Malzeme]`, `yol tarifi [Görev]`, `seyreltici [Malzeme]`, `hava durumu verileri [Malzeme]`, `geri dönüştürülmüş agrega [Malzeme]`, `DenseNet121 [Süreç]`, `Power Law modelleri [Süreç]`

**Tür karışıklıkları (sınır doğru, tür yanlış):** Süreç → Malzeme: 6, Malzeme → Görev: 2, Süreç → Görev: 1