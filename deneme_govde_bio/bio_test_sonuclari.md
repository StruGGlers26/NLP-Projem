# Türkçe altın test sonuçları

Altın test: 20 özet, 150 cümle, 251 terim (eğitimde görülmemiş dergiler; ayarlarda kullanılmadı).
Eğitim: 25825 yoğun gümüş etiketli cümle. Sözlük: 25025 terim (min_count=1, tek kelimede min_ratio=0.05). CRF: c1=0.3, c2=0.1. Ayar + eğitim süresi: 16.9 dk.

## Özet

| Yöntem | Sınır P | Sınır R | **Sınır F1** | Tür P | Tür R | **Tür F1** | Kısmi örtüşme F1 |
|---|---|---|---|---|---|---|---|
| 1. Terim sözlüğü | 0.273 | 0.287 | **0.280** | 0.235 | 0.247 | **0.241** | 0.614 |
| 2. CRF dizi etiketleyici | 0.267 | 0.422 | **0.327** | 0.207 | 0.327 | **0.253** | 0.596 |
| 3. Hibrit (CRF + sözlük) | 0.253 | 0.343 | **0.291** | 0.200 | 0.271 | **0.230** | 0.585 |

## "Terim değil" eğiliminin dengelenmesi (o_bias)

Eğitim etiketleri eksik olduğundan CRF az terim işaretler. O olasılığı o_bias ile çarpılır; değer 28 ayar özetinde seçildi, yeniden eğitim gerekmez.

| Yöntem | o_bias | Dengelemesiz P / R / tür F1 | Dengelemeli P / R / tür F1 |
|---|---|---|---|
| 2. CRF dizi etiketleyici | 0.02 | 0.303 / 0.223 / 0.257 | 0.207 / 0.327 / **0.253** |
| 3. Hibrit (CRF + sözlük) | 0.02 | 0.285 / 0.219 / 0.248 | 0.200 / 0.271 / **0.230** |

## Belge içi tutarlılık son işleminin etkisi

| Yöntem | Son işlemsiz tür F1 | Son işlemli tür F1 |
|---|---|---|
| 1. Terim sözlüğü | 0.228 | 0.241 |
| 2. CRF dizi etiketleyici | 0.264 | 0.253 |
| 3. Hibrit (CRF + sözlük) | 0.239 | 0.230 |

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

**Yanlış pozitif örnekleri:** `deprem [Süreç]`, `Pekmez [Malzeme]`, `depreme [Süreç]`, `Deprem [Süreç]`, `SDÜ [Malzeme]`, `karaciğer [Malzeme]`, `pekmez [Malzeme]`, `LSTM [Süreç]`, `çinko [Malzeme]`, `reçine [Malzeme]`, `şeker [Malzeme]`, `Maps [Malzeme]`, `DenseNet121 [Malzeme]`, `beton [Malzeme]`, `erken teşhisi [Görev]`

**Kaçırılan örnekleri:** `CBAM [Süreç]`, `Newtonian [Süreç]`, `yapı stokunun [Malzeme]`, `Pekmez Gazoz [Malzeme]`, `hava durumu verileri [Malzeme]`, `SDÜ Campus Maps [Malzeme]`, `Pekmez Kola [Malzeme]`, `çinko - glisin [Malzeme]`, `reçine transfer kalıplama [Süreç]`, `DenseNet121 [Süreç]`, `yol tarifi [Görev]`, `Power Law modelleri [Süreç]`, `Pekmez Limon [Malzeme]`, `doğrusal olmayan analiz yöntemleriyle [Süreç]`, `gazlı pekmez çözeltileri [Malzeme]`

**Tür karışıklıkları (sınır doğru, tür yanlış):** Süreç → Malzeme: 8, Malzeme → Görev: 2

### 2. CRF dizi etiketleyici

| Ölçüt | P | R | F1 |
|---|---|---|---|
| Sınır (tür yok) | 0.267 | 0.422 | **0.327** |
| Sınır + tür | 0.207 | 0.327 | **0.253** |
| Kısmi örtüşme | 0.486 | 0.769 | **0.596** |
| └ Süreç (129 terim) | 0.273 | 0.318 | 0.294 |
| └ Görev (28 terim) | 0.096 | 0.179 | 0.125 |
| └ Malzeme (94 terim) | 0.185 | 0.383 | 0.249 |
| Makro F1 (türler) | | | 0.223 |

**Yanlış pozitif örnekleri:** `deprem [Süreç]`, `yumurta [Malzeme]`, `depreme [Süreç]`, `CBAM [Malzeme]`, `ÇPARP [Malzeme]`, `Deprem [Süreç]`, `Law [Süreç]`, `geri [Süreç]`, `bant [Malzeme]`, `karaciğer [Malzeme]`, `hibrit [Malzeme]`, `dar [Süreç]`, `veri [Görev]`, `enjekte [Malzeme]`, `çerçeve [Süreç]`

**Kaçırılan örnekleri:** `ÇPARP [Görev]`, `CBAM [Süreç]`, `Newtonian [Süreç]`, `hava durumu verileri [Malzeme]`, `reçine transfer kalıplama [Süreç]`, `DenseNet121 [Süreç]`, `CBS [Süreç]`, `yol tarifi [Görev]`, `Power Law modelleri [Süreç]`, `seyreltici [Malzeme]`, `geri dönüştürülmüş agrega [Malzeme]`, `doğrusal olmayan analiz yöntemleriyle [Süreç]`, `gazlı pekmez çözeltileri [Malzeme]`, `elyaf takviyeli polimer kompozitler [Malzeme]`, `BT görüntülerinin [Malzeme]`

**Tür karışıklıkları (sınır doğru, tür yanlış):** Süreç → Malzeme: 13, Görev → Malzeme: 4, Süreç → Görev: 3, Malzeme → Süreç: 2, Malzeme → Görev: 1, Görev → Süreç: 1

### 3. Hibrit (CRF + sözlük)

| Ölçüt | P | R | F1 |
|---|---|---|---|
| Sınır (tür yok) | 0.253 | 0.343 | **0.291** |
| Sınır + tür | 0.200 | 0.271 | **0.230** |
| Kısmi örtüşme | 0.509 | 0.689 | **0.585** |
| └ Süreç (129 terim) | 0.278 | 0.271 | 0.275 |
| └ Görev (28 terim) | 0.132 | 0.179 | 0.152 |
| └ Malzeme (94 terim) | 0.159 | 0.298 | 0.207 |
| Makro F1 (türler) | | | 0.211 |

**Yanlış pozitif örnekleri:** `deprem [Süreç]`, `hibrit [Malzeme]`, `CBAM [Malzeme]`, `depreme [Süreç]`, `ÇPARP [Malzeme]`, `Deprem [Süreç]`, `Pekmez [Malzeme]`, `karaciğer [Malzeme]`, `mineral [Malzeme]`, `agrega [Malzeme]`, `akış [Malzeme]`, `çinko [Malzeme]`, `geri dönüştürülmüş [Malzeme]`, `enjekte [Malzeme]`, `DenseNet121 [Malzeme]`

**Kaçırılan örnekleri:** `ÇPARP [Görev]`, `CBAM [Süreç]`, `Newtonian [Süreç]`, `yapı stokunun [Malzeme]`, `hava durumu verileri [Malzeme]`, `SDÜ Campus Maps [Malzeme]`, `Pekmez Kola [Malzeme]`, `çinko - glisin [Malzeme]`, `reçine transfer kalıplama [Süreç]`, `DenseNet121 [Süreç]`, `yol tarifi [Görev]`, `Power Law modelleri [Süreç]`, `seyreltici [Malzeme]`, `geri dönüştürülmüş agrega [Malzeme]`, `doğrusal olmayan analiz yöntemleriyle [Süreç]`

**Tür karışıklıkları (sınır doğru, tür yanlış):** Süreç → Malzeme: 10, Görev → Malzeme: 4, Malzeme → Görev: 2, Süreç → Görev: 1, Görev → Süreç: 1