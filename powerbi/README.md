# powerbi/ · Power BI raporu

> **Bu klasördeki Power BI çalışmasının tamamını Abdullah Sait Avcı ([@AbdullahSaitAvci](https://github.com/AbdullahSaitAvci)) yaptı.** Yıldız şemasını, tablolar arası ilişkileri,
> hiyerarşileri, DAX ölçülerini ve beş rapor sayfasını o kurdu; Power BI sayılarının Colab çıktılarıyla
> karşılaştırılmasını (44 sayının 44'ü aynı) da o yaptı.

| Dosya / klasör | Açıklama |
|---|---|
| `k1_powerbi_v1.pbix` | Power BI Desktop raporu (Import modu, 5 sayfa). Açmak için Windows'ta Power BI Desktop gerekir. |
| `Adim4_PowerBI_kilavuzu.md` | Raporun adım adım kurulum kılavuzu: veriyi alma, ilişkiler, hiyerarşiler, DAX ölçüleri ve ilk iki sayfanın görselleri. Her görselin altında Colab'ın ürettiği beklenen sayılar vardır, böylece Power BI'daki sonuç kontrol edilebilir. |
| `veri/` | Raporun okuduğu CSV tabloları (Colab defterinin Adım 4, 6 ve 7 hücreleri üretir). |

## Rapor sayfaları

| Sayfa | İçerik |
|---|---|
| 1 · Özet | Günlük biniş serisi, saat × gün ısı haritası ve ısınma, eğitim ve test dönemlerinin karşılaştırması |
| 2 · Bölgeler | Beş OLAP işlemi: roll-up (bölge → ilçe), drill-down (gün → saat), slice (yalnız test haftası), dice (Manhattan × 16:00–20:59) ve pivot (ilçe × haftanın günü) |
| 3 · Model | Test haftasında modellerin sonuçları: DP/YN/YP/DN sayıları, duyarlılık, F2 ve dört modelin MAE değeri |
| 4 · Eşitlik | İlçe ve hacim katmanına göre model başarısı (genel ortalamanın gizlediği bölgesel farklar) |
| 5 · Kümeler ve anomaliler | Adım 7'nin bölge kümeleri ve Adım 8'in olağan dışı saatleri |

Mahremiyet için 1–2 binişli seyrek hücreler raporun her düzeyinde gizlenir (Karar Günlüğü D-113).

## Veri modeli (`veri/`)

Yıldız şeması: bir olgu tablosu, ona çoktan bire (*:1) bağlı iki boyut tablosu.

| Dosya | Tür | Satır | Sütunlar |
|---|---|---|---|
| `fact_saatlik_talep.csv` | Olgu | 195.672 (263 bölge × 744 saat) | `bolge`, `zaman`, `binis_sayisi`, `toplam_mesafe` |
| `dim_bolge.csv` | Boyut | 263 | `bolge`, `bolge_adi`, `bolge_etiketi`, `ilce`, `hizmet_bolgesi`, `hacim_katmani` |
| `dim_zaman.csv` | Boyut | 744 | `zaman`, `tarih`, `saat`, `haftanin_gunu`, `gun_adi`, `hafta`, `hafta_sonu`, `tatil`, `donem` |
| `kum_dim.csv` | Boyut (Adım 7) | 263 | `bolge`, `kume`, `kume_adi`: her bölgenin kümesi ya da "kümelenmedi" etiketi |
| `kum_profil.csv` | Özet (Adım 7) | 4 küme | Kümelerin saat dilimi payları, hafta sonu oranı, medyan mesafe, biniş payı |
| `ayarlar.csv` | Ayar | 1 | Seyrek hücre gizleme sınırı ve CONFIG sürümü |

Ortalama mesafe tabloda saklanmaz, çünkü ortalamalar toplanamaz; Power BI her düzeyde
toplam mesafe ÷ biniş olarak yeniden hesaplar (D-16).
