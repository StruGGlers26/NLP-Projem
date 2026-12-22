# Tam makale ağırlık ayarı

Ayar kümesi: data\pdf_test2 (20 makale) · Test kümesi: data\pdf_test (20 makale). Ağırlıklar yalnızca ayar kümesinde seçildi; test kümesi seçimde kullanılmadı.

| Puanlama | Ayar F1@5 | Ayar F1@10 | **Test F1@5** | **Test F1@10** |
|---|---|---|---|---|
| Yalnız başlık + özet | 0.248 | 0.192 | **0.240** | **0.172** |
| Önceden seçilen ağırlıklar | 0.248 | 0.206 | **0.251** | **0.180** |
| Ayar kümesinde seçilen (tf 0.5, bölüm 0, yalnız-gövde 0.5) | 0.258 | 0.212 | **0.275** | **0.202** |

Ayar kümesindeki en iyi 5 ağırlık:

| tf | bölüm | yalnız-gövde | F1@5 | F1@10 |
|---|---|---|---|---|
| 0.5 | 0 | 0.5 | 0.258 | 0.212 |
| 0.5 | 0 | 0 | 0.258 | 0.199 |
| 0.15 | 0.3 | 0.5 | 0.248 | 0.212 |
| 0.3 | 0.1 | 0.5 | 0.248 | 0.212 |
| 0.3 | 0.2 | 0.5 | 0.248 | 0.212 |