# defter/ · Google Colab defteri

| Dosya | Açıklama |
|---|---|
| `k1_ana_defter_v12.ipynb` | Teslim edilen ana defter. Projenin bütün kodu ve çıktıları tek dosyadadır (190 hücre, 89'u kod). |

## Defterin düzeni

| Hücreler | İçerik |
|---|---|
| [1]–[3] | **CONFIG**, değişiklik günlüğü ve `sozlesme_denetimi`: bütün sabitler, tarih aralıkları ve eşikler tek yerde tutulur; her adım bu sözleşmeye uyduğunu denetler. |
| Adım 2 | Veriyi NYC TLC'den indirme, veri sözlüğü, keşifçi analiz (G1–G7), veri kalitesi |
| Adım 3 | Kayıt filtreleri, bölge × saat tam ızgarası, eksik ve aykırı değerler, zaman bölmesi |
| Adım 4 | OLAP olgu ve boyut tabloları, pivot özetleri, Power BI için CSV dışa aktarımı |
| Adım 5 | Öznitelikler, zaman sıralı çapraz doğrulama, ağaç ve orman modelleri, EĞER–İSE kuralları |
| Adım 6 | Taban çizgileri, test haftasının tek açılışı, başarı hükmü, eşitlik analizi |
| Adım 7 | Bölge kümelemesi (k-ortalamalar; hiyerarşik kümelemeyle karşılaştırma) |
| Adım 8 | Saatlik seride anomali tespiti |

## Çalıştırma

Google Colab'da açıp **Çalışma zamanı → Tümünü çalıştır** demek yeterlidir. Ham veri (`yellow_tripdata_2024-01.parquet`)
ve bölge tablosu NYC TLC'nin herkese açık sunucusundan defter tarafından indirilir. Son çalıştırma
11 Aralık 2026'da temiz oturumda hatasız tamamlandı; çıktılar defterin içinde kayıtlıdır.

Aynı kod `kod/` klasöründe adım adım ayrılmış `.py` dosyaları olarak da vardır.
