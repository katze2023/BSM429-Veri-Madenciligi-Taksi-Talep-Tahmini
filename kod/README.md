# kod/ · Adım adım Python kodu

Bu dosyalar `defter/k1_ana_defter_v12.ipynb` defterindeki kodun adımlara ayrılmış hâlidir. Her dosya
`# %%` işaretleriyle hücrelere bölünmüştür (VS Code ve Jupytext bu biçimi defter gibi açar).
Dosyalar **tek başına çalışmaz**: defterde olduğu gibi aynı oturumda sırayla çalıştırılmalıdır,
çünkü her adım bir öncekinin bellekte bıraktığı tabloları kullanır.

| Sıra | Dosya | Adım | Ne yapar |
|---|---|---|---|
| 1 | `config_denetim.py` | — | Veri Sözleşmesi'nin koddaki karşılığı: `CONFIG` sözlüğü (tarih aralıkları, eşikler, rastgele tohum), değişiklik günlüğü ve her adımın sonunda çağrılan `sozlesme_denetimi` fonksiyonu. |
| 2 | `Adim2_veri_anlayisi.py` | 2 | Ocak 2024 verisini indirir, veri sözlüğünü ve profilini çıkarır, G1–G7 grafiklerini çizer, veri kalitesini altı boyutta ölçer. |
| 3 | `Adim3_on_isleme.py` | 3 | Kayıt filtrelerini uygular, 263 bölge × 744 saatlik tam ızgarayı kurar, hedefi türetir, eksik ve aykırı değerleri işler, zaman bölmesini ve sızıntı denetimlerini (`assert`) yapar. |
| 4 | `Adim4_olap.py` | 4 | OLAP olgu tablosunu ve bölge ile zaman boyutlarını üretir, pivot özetlerini çıkarır, Power BI'ın okuyacağı CSV'leri yazar. |
| 5 | `Adim5_modeller.py` | 5 | Gecikme, hareketli ortalama ve takvim özniteliklerini üretir; genişleyen pencereli çapraz doğrulamayla karar ağacı ve rastgele orman modellerini ayarlar; açıklanabilir EĞER–İSE kurallarını çıkarır. |
| 6 | `Adim6_degerlendirme.py` | 6 | Modelleri taban çizgileriyle karşılaştırır, test haftasını bir kez açar, başarı hükmünü verir, alt gruplarda eşitliği ölçer ve Power BI CSV'lerini tamamlar. |
| 7 | `Adim7_kumeleme.py` | 7 | Aktif bölgeleri saatlik talep profillerine göre kümeler, küme sayısını gerekçelendirir, küme profillerini çıkarır. |
| 8 | `Adim8_anomali.py` | 8 | Şehir geneli saatlik seride beklenen değeri kurar, artıklardan anomali saatlerini ve olayları bulur. |

Notlar:

- Dosya adlarındaki sürüm ekleri kaldırıldı. Adım 2–6 dosyaları Drive'daki son sürümlerdir (v1.3), `config_denetim.py` v1.2'dir.
- `Adim7_kumeleme.py` ve `Adim8_anomali.py` ayrı dosya olarak tutulmamıştı; defterin ilgili hücrelerinden kod değiştirilmeden çıkarıldı.
- Dosyaların başındaki yorumlar hangi kararın (`D-xx`, bkz. `belgeler/KararGunlugu_v2.10.md`) koda nasıl yansıdığını ve sürümler arasındaki değişiklikleri anlatır.
