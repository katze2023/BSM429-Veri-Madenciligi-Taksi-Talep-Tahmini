# Adım 5 · Colab çıktıları (temiz oturum, gerçek veri)

Kaynak: v10.ipynb, Colab'da “Tümünü çalıştır” ile baştan sona çalıştırıldı (11 Aralık 2026). Görseller ayrı PNG dosyaları.


## [5.0] Hazırlık: önceki adımların nesneleri, CONFIG sürümü, ADIM5_YEREL, test kilidi

```text
scikit-learn 1.6.1 · pandas 2.2.3 · numpy 2.4.6 · CONFIG v1.2
Test kilidi kuruldu: fit/predict'e giren hiçbir satır 2024-01-25 00:00:00 ve sonrası olamaz · ADIM5_TEST_AC = False
```


## [5.0b] config_denetim [4] hücresinden AYNEN kopyalanan beş referans fonksiyon (v1.2; değiştirilmedi)

(çıktı yok)


## [5.1] Öznitelik tablosu: ana ve duyarlılık profili (bölmeden ÖNCE, kesintisiz seride, bölge bölge)

```text
✔ Sözleşme denetimi geçti · aşama=ozellikli · profil=ana · CONFIG v1.2
✔ Sözleşme denetimi geçti · aşama=ozellikli · profil=duyarlilik · CONFIG v1.2
ozl   shape=(151488, 29) · ozl_d shape=(189360, 26) · ilk zaman: ana 2024-01-08 00:00:00 · duyarlılık 2024-01-02 00:00:00
Ana profil model sütunları (24 = 14 öznitelik + 10 one-hot): ['lag_1', 'lag_2', 'lag_3', 'lag_24', 'lag_168', 'ma_3', 'ma_24', 'ma_168', 'roll_std_24h', 'lag1_fark', 'saat', 'haftanin_gunu', 'hafta_sonu', 'tatil', 'ilce_Bronx', 'ilce_Brooklyn', 'ilce_EWR', 'ilce_Manhattan', 'ilce_Queens', 'ilce_Staten Island', 'hizmet_Airports', 'hizmet_Boro Zone', 'hizmet_EWR', 'hizmet_Yellow Zone']
Duyarlılık profili (21): ['lag_1', 'lag_2', 'lag_3', 'lag_24', 'ma_3', 'ma_24', 'roll_std_24h', 'saat', 'haftanin_gunu', 'hafta_sonu', 'tatil', 'ilce_Bronx', 'ilce_Brooklyn', 'ilce_EWR', 'ilce_Manhattan', 'ilce_Queens', 'ilce_Staten Island', 'hizmet_Airports', 'hizmet_Boro Zone', 'hizmet_EWR', 'hizmet_Yellow Zone']
One-hot satır toplamları her satırda 1 ✔ · süre 14.4 sn
```


## [5.2] Pearson ve Spearman: SON eğitim dilimi, aktif bölgelerin model satırları (betimsel)

```text
SON eğitimi: 77928 model satırı · 23 sütun · varyansı 0 olan sütun: ['ilce_Staten Island']
|r| ≥ 0.95 (Pearson ya da Spearman) olan çift sayısı: 9 · hiçbir sütun silinmez (D-96)
```

```text
         sutun_1            sutun_2  pearson  spearman
           lag_1              lag_2    0.956     0.792
           lag_1               ma_3    0.971     0.898
           lag_2              lag_3    0.956     0.792
           lag_2               ma_3    0.992     0.904
           lag_3               ma_3    0.971     0.897
           ma_24             ma_168    0.972     0.953
           ma_24       roll_std_24h    0.985     0.987
        ilce_EWR         hizmet_EWR    1.000     1.000
hizmet_Boro Zone hizmet_Yellow Zone   -0.962    -0.962
```


## [5.3] kat_hazirla: bölme, sınırlar, tabanlar, etiket, sözleşme denetimi, model ve ortak satırlar

```text
kat egitim_basi         egitim_sonu  egitim_model_satiri  egitim_ortak_satiri dogrulama_ortak_satiri  ortak_disinda_kalan  yogun_orani_egitim_aktif yogun_orani_dogrulama_263
 K1  2024-01-08 2024-01-14 23:00:00                32088                44184                12624.0                    0                    0.1414                    0.0688
 K2  2024-01-08 2024-01-16 23:00:00                41256                56808                12624.0                    0                    0.1369                    0.1427
 K3  2024-01-08 2024-01-18 23:00:00                50424                69432                12624.0                    0                    0.1403                    0.1145
 K4  2024-01-08 2024-01-20 23:00:00                59592                82056                12624.0                    0                    0.1402                    0.0836
 K5  2024-01-08 2024-01-22 23:00:00                68760                94680                12624.0                    0                    0.1412                    0.1153
SON  2024-01-08 2024-01-24 23:00:00                77928               107304                                           0                    0.1422                          
```

```text
D-105: SON eğitimi yoğun oranı = 0.1422 · eşik 0.15 → SMOTE ayrı deneme olarak yapılacak (5.7d) · süre 2.1 sn
```


## [5.4] Ölçütler, model kurucu, fit/tahmin yardımcıları, τ ile etiketleme, deney günlüğü

```text
Yardımcılar hazır · τ adayları: 19 (0.05 … 0.95) · τ yönü: olasılık >= τ → yoğun
```


## [5.5a] Regresyon ağacı: max_depth × min_samples_leaf × {ham, log1p} · K1–K5

```text
fit sayısı = 48 aday × 5 kat = 240
Seçim ölçütü: MAE (5 kat ortalaması) · ortak satırlar (263 bölge) · ilk 5 aday:
```

```text
   deney_id  sira hedef_donusumu                                   ayarlar  max_depth  min_samples_leaf  MAE_ort  MAE_ss  MAE_egitim  isaretli_hata_ort
27   A5-028    27          log1p {"max_depth": 10, "min_samples_leaf": 50}         10                50   3.2971  0.2354      2.9313             0.0417
43   A5-044    43          log1p {"max_depth": 15, "min_samples_leaf": 50}         15                50   3.3011  0.2314      2.9155             0.0558
35   A5-036    35          log1p {"max_depth": 12, "min_samples_leaf": 50}         12                50   3.3013  0.2314      2.9178             0.0548
29   A5-030    29          log1p {"max_depth": 10, "min_samples_leaf": 20}         10                20   3.3228  0.2562      2.7467             0.0555
37   A5-038    37          log1p {"max_depth": 12, "min_samples_leaf": 20}         12                20   3.3342  0.2679      2.6523             0.1029
```

```text
DONDURULDU · regresyon ağacı: {'ayarlar': {'max_depth': 10, 'min_samples_leaf': 50}, 'hedef_donusumu': 'log1p', 'deney_id': 'A5-028', 'MAE_ort': 3.2970605964994575, 'MAE_ss': 0.23543142500665729} · süre 86.0 sn
```


## [5.5b] Regresyon ormanı: min_samples_leaf × max_features (ham) + en iyi ayar log1p ile · K1–K5

```text
fit sayısı = 5 aday × 5 kat = 25
```

```text
  deney_id  sira hedef_donusumu                                        ayarlar  min_samples_leaf  max_features  MAE_ort  MAE_ss  MAE_egitim  isaretli_hata_ort
4   A5-053     4          log1p  {"min_samples_leaf": 5, "max_features": 0.33}                 5          0.33   2.8942  0.2050      1.9775            -0.1742
2   A5-051     2            ham  {"min_samples_leaf": 5, "max_features": 0.33}                 5          0.33   3.0193  0.2526      1.9797             0.5482
3   A5-052     3            ham  {"min_samples_leaf": 5, "max_features": 0.66}                 5          0.66   3.0300  0.2761      1.8529             0.6091
1   A5-050     1            ham {"min_samples_leaf": 20, "max_features": 0.66}                20          0.66   3.0878  0.2671      2.5606             0.5240
0   A5-049     0            ham {"min_samples_leaf": 20, "max_features": 0.33}                20          0.33   3.1174  0.2541      2.6292             0.4684
```

```text
NOT: seçilen ['max_features'] ızgaranın sade ucunda; ızgara genişletilirse yeni denemeler deney günlüğüne yazılır (D-94).
NOT: seçilen ['min_samples_leaf'] ızgaranın karmaşık ucunda; ızgara genişletilirse yeni denemeler deney günlüğüne yazılır (D-94).
DONDURULDU · regresyon ormanı: {'ayarlar': {'min_samples_leaf': 5, 'max_features': 0.33}, 'n_estimators': 100, 'hedef_donusumu': 'log1p', 'deney_id': 'A5-053', 'MAE_ort': 2.894210749749935, 'MAE_ss': 0.20504478272558377} · süre 333.9 sn
```


## [5.6] Ek denemeler: V1 (MA'sız), V2 (yalnız gecikme), duyarlılık profili · dondurulmuş ayarlar · K1–K5

```text
Duyarlılık ortak satırlar (K1–K5 doğrulama / dışarıda): {'K1': (12624, 0), 'K2': (12624, 0), 'K3': (12624, 0), 'K4': (12624, 0), 'K5': (12624, 0)} · ana profil: {'K1': 12624, 'K2': 12624, 'K3': 12624, 'K4': 12624, 'K5': 12624}
fit sayısı = 6 aday × 5 kat = 30
```

```text
    model    varyant deney_id  sutun_sayisi  MAE_ort  MAE_ss  fark_ort  fark_ss  isaretli_hata_ort
 reg_agac        ana   A5-028            24   3.2971  0.2354    0.0000   0.0000             0.0417
 reg_agac         V1   A5-054            21   3.2770  0.2049   -0.0201   0.0457            -0.0010
 reg_agac         V2   A5-055            19   3.2835  0.2002   -0.0136   0.0450             0.0038
 reg_agac duyarlilik   A5-056            21   3.3388  0.1583    0.0417   0.2183            -0.5634
reg_orman        ana   A5-053            24   2.8942  0.2050    0.0000   0.0000            -0.1742
reg_orman         V1   A5-057            21   2.8870  0.2016   -0.0072   0.0114            -0.1807
reg_orman         V2   A5-058            19   2.9105  0.2264    0.0163   0.0735            -0.1031
reg_orman duyarlilik   A5-059            21   2.9548  0.2107    0.0606   0.1972            -0.5695
```

```text
fark = MAE(varyant) − MAE(ana), aynı katlarda: artı → çıkarılan sütunlar MAE'yi düşürüyordu. V1 sütunları: ['lag_1', 'lag_2', 'lag_3', 'lag_24', 'lag_168', 'ma_168', 'lag1_fark', 'saat', 'haftanin_gunu', 'hafta_sonu', 'tatil', 'ilce_Bronx', 'ilce_Brooklyn', 'ilce_EWR', 'ilce_Manhattan', 'ilce_Queens', 'ilce_Staten Island', 'hizmet_Airports', 'hizmet_Boro Zone', 'hizmet_EWR', 'hizmet_Yellow Zone']
V2 (lag modeli) sütunları: ['lag_1', 'lag_2', 'lag_3', 'lag_24', 'lag_168', 'saat', 'haftanin_gunu', 'hafta_sonu', 'tatil', 'ilce_Bronx', 'ilce_Brooklyn', 'ilce_EWR', 'ilce_Manhattan', 'ilce_Queens', 'ilce_Staten Island', 'hizmet_Airports', 'hizmet_Boro Zone', 'hizmet_EWR', 'hizmet_Yellow Zone'] · süre 127.3 sn
```


## [5.7a] Sınıflandırma ağacı: max_depth × ccp_alpha · class_weight · K1–K5 · 19 τ

```text
fit sayısı = 24 aday × 5 kat = 120
```

```text
deney_id  sira  tau     F2  duyarlilik  kesinlik    MCC  F2_egitim                                ayarlar  max_depth  ccp_alpha  AP_ort  AP_ss
  A5-081    21 0.45 0.6172      0.8173    0.3197 0.4240     0.6404 {"max_depth": 10, "ccp_alpha": 0.0005}         10     0.0005  0.4893 0.1140
  A5-077    17 0.45 0.6157      0.8228    0.3132 0.4194     0.6374  {"max_depth": 8, "ccp_alpha": 0.0005}          8     0.0005  0.4885 0.1131
  A5-078    18 0.45 0.6134      0.8200    0.3095 0.4154     0.6547  {"max_depth": 8, "ccp_alpha": 0.0001}          8     0.0001  0.5142 0.1166
  A5-079    19 0.45 0.6111      0.8168    0.3086 0.4133     0.6573     {"max_depth": 8, "ccp_alpha": 0.0}          8     0.0000  0.5121 0.1215
  A5-072    12 0.35 0.6109      0.8737    0.2829 0.4020     0.6201   {"max_depth": 6, "ccp_alpha": 0.001}          6     0.0010  0.4644 0.1038
```

```text
DONDURULDU · agac: {'ayarlar': {'max_depth': 10, 'ccp_alpha': 0.0005}, 'tau': 0.45, 'deney_id': 'A5-081', 'tur': 'agac', 'F2_ort': 0.6172283643724867, 'F2_ss': 0.0852196141000644, 'duyarlilik_ort': 0.8172759595831639, 'kesinlik_ort': 0.3197254028989881}
NOT: seçilen ['max_depth'] ızgaranın karmaşık ucunda; ızgara genişletilirse yeni denemeler deney günlüğüne yazılır (D-94).
Seçim kipi: (a) · süre 136.2 sn
```


## [5.7b] Sınıflandırma ormanı: min_samples_leaf × max_features · class_weight · K1–K5 · 19 τ

```text
fit sayısı = 4 aday × 5 kat = 20
```

```text
deney_id  sira  tau     F2  duyarlilik  kesinlik    MCC  F2_egitim                                          ayarlar  min_samples_leaf max_features  AP_ort  AP_ss
  A5-085     1 0.40 0.6416      0.8106    0.3563 0.4596     0.7299   {"min_samples_leaf": 20, "max_features": 0.33}                20         0.33  0.5973 0.1218
  A5-084     0 0.45 0.6398      0.7780    0.3795 0.4699     0.7193 {"min_samples_leaf": 20, "max_features": "sqrt"}                20         sqrt  0.5949 0.1231
  A5-086     2 0.30 0.6369      0.8079    0.3515 0.4539     0.8011  {"min_samples_leaf": 5, "max_features": "sqrt"}                 5         sqrt  0.5981 0.1271
  A5-087     3 0.30 0.6342      0.7838    0.3667 0.4596     0.8291    {"min_samples_leaf": 5, "max_features": 0.33}                 5         0.33  0.5950 0.1257
```

```text
DONDURULDU · orman: {'ayarlar': {'min_samples_leaf': 20, 'max_features': 0.33}, 'tau': 0.4, 'deney_id': 'A5-085', 'tur': 'orman', 'F2_ort': 0.6416252919902937, 'F2_ss': 0.07768806565722093, 'duyarlilik_ort': 0.8105754872714265, 'kesinlik_ort': 0.35630327499131587}
NOT: seçilen ['min_samples_leaf'] ızgaranın sade ucunda; ızgara genişletilirse yeni denemeler deney günlüğüne yazılır (D-94).
NOT: seçilen ['max_features'] ızgaranın karmaşık ucunda; ızgara genişletilirse yeni denemeler deney günlüğüne yazılır (D-94).
süre 163.6 sn
```


## [5.7c] τ eğrisi (ortalama F2, duyarlılık, kesinlik) · seçilen ağaç ve orman · 263 bölge

[Görsel: adim5_tau_egrisi.png — ayrı dosya]

```text
agac: τ = 0.45 · CV F2 0.6172 ± 0.0852 · duyarlılık 0.8173 (betimsel: D-26 eşiği 0.8 · hüküm Adım 6'da) · kesinlik 0.3197
orman: τ = 0.40 · CV F2 0.6416 ± 0.0777 · duyarlılık 0.8106 (betimsel: D-26 eşiği 0.8 · hüküm Adım 6'da) · kesinlik 0.3563
```


## [5.7d] SMOTE (D-105): yalnız koşul sağlanırsa, yalnız eğitim katında

```text
SMOTE denemesi: F2 0.6031 (τ = 0.30) · SMOTE'suz ağaç 0.6172
süre 14.5 sn
```


## [5.7e] 90. yüzdelik duyarlılık satırı: aynı ağaç, Q0,90 sınırlarıyla yeniden etiketlenmiş katlar

```text
Q0,90 satırı: kendi τ = 0.55 → F2 0.4486 · dondurulmuş τ = 0.45 → F2 0.4307 · Q0,75 ağacı F2 0.6172 · K5 eğitiminde yoğun oranı 0.0667 · süre 8.1 sn
```


## [5.8] Son modeller: yalnız SON eğitimi (8–24 Ocak) · eğitim skorları · test tahmini YOK

```text
SON duyarlılık eğitim ortak satırı: 107304 (ana: 107304) · dışarıda: 37872
```

```text
        model     MAE     RMSE isaretli_hata      R2   tau      F2 duyarlilik kesinlik     MCC CV_ana_olcut_ort
     reg_agac  2.9204  10.3958       -0.5287  0.9539                                                     3.2971
  reg_agac_V1  2.9301  10.4139       -0.5313  0.9537                                                           
  reg_agac_V2  2.9494  10.4438       -0.5401  0.9534                                                           
 reg_agac_duy  3.0164  10.8213       -0.5507    0.95                                                           
     sin_agac                                         0.45   0.635     0.8237   0.3314  0.4397           0.6172
    reg_orman  1.9572   6.9902       -0.5192  0.9791                                                     2.8942
 reg_orman_V1  2.0338   7.2047       -0.5341  0.9778                                                           
 reg_orman_V2  2.1274   7.4601       -0.5576  0.9762                                                           
reg_orman_duy   2.137   7.7248       -0.5828  0.9745                                                           
    sin_orman                                          0.4  0.7314     0.9186   0.4029  0.5458           0.6416
```

```text
Son modeller: ['reg_agac', 'reg_agac_V1', 'reg_agac_V2', 'reg_agac_duy', 'sin_agac', 'reg_orman', 'reg_orman_V1', 'reg_orman_V2', 'reg_orman_duy', 'sin_orman'] · eğitim dilimi 2024-01-08 00:00:00 – 2024-01-24 23:00:00 · test tahmini YAPILMADI · süre 70.4 sn
```


## [5.9a] Asıl ağacın derinliği · gerekirse sunum ağacı (derinlik ve τ CV'de, α aynı)

```text
Asıl sınıflandırma ağacı: derinlik 9 · yaprak 32 · ayarlar {'max_depth': 10, 'ccp_alpha': 0.0005}
```

```text
deney_id  sira  tau     F2  duyarlilik  kesinlik    MCC  F2_egitim                               ayarlar  max_depth  ccp_alpha  AP_ort  AP_ss
  A5-091     1  0.3 0.5930      0.8895    0.2609 0.3789     0.6011 {"max_depth": 4, "ccp_alpha": 0.0005}          4     0.0005  0.4471 0.1030
  A5-090     0  0.3 0.5608      0.9057    0.2298 0.3400     0.5674 {"max_depth": 3, "ccp_alpha": 0.0005}          3     0.0005  0.4251 0.1126
```

```text
DONDURULDU · agac_sunum: {'ayarlar': {'max_depth': 4, 'ccp_alpha': 0.0005}, 'tau': 0.3, 'deney_id': 'A5-091', 'tur': 'agac', 'F2_ort': 0.5930420658764457, 'F2_ss': 0.08251898278919668, 'duyarlilik_ort': 0.889461210801073, 'kesinlik_ort': 0.26091588226770523}
Sunum ağacı (ASIL MODEL DEĞİLDİR): derinlik 4 · τ 0.30 · CV F2 0.5930 ± 0.0825 · asıl ağaç CV F2 0.6172 ± 0.0852
süre 11.6 sn
```


## [5.9b] export_text ve EĞER … İSE kuralları (sayılar modelden; kapsama ve doğruluk SON eğitiminde)

```text
══ Sunum ağacı (asıl model DEĞİL) · export_text ══
|--- lag1_fark <= 0.91
|   |--- saat <= 4.50
|   |   |--- lag1_fark <= -0.08
|   |   |   |--- class: 0
|   |   |--- lag1_fark >  -0.08
|   |   |   |--- class: 0
|   |--- saat >  4.50
|   |   |--- ma_168 <= 0.31
|   |   |   |--- saat <= 16.50
|   |   |   |   |--- class: 0
|   |   |   |--- saat >  16.50
|   |   |   |   |--- class: 0
|   |   |--- ma_168 >  0.31
|   |   |   |--- lag1_fark <= -5.93
|   |   |   |   |--- class: 0
|   |   |   |--- lag1_fark >  -5.93
|   |   |   |   |--- class: 1
|--- lag1_fark >  0.91
|   |--- lag1_fark <= 3.90
|   |   |--- ma_168 <= 0.44
|   |   |   |--- class: 0
|   |   |--- ma_168 >  0.44
|   |   |   |--- ma_3 <= 39.17
|   |   |   |   |--- class: 1
|   |   |   |--- ma_3 >  39.17
|   |   |   |   |--- class: 0
|   |--- lag1_fark >  3.90
|   |   |--- lag1_fark <= 57.03
|   |   |   |--- lag_3 <= 88.50
|   |   |   |   |--- class: 1
|   |   |   |--- lag_3 >  88.50
|   |   |   |   |--- class: 1
|   |   |--- lag1_fark >  57.03
|   |   |   |--- class: 1

export_text 'class' = 0,5 eşiğindeki sınıf · model τ = 0.30'de karar verir · ayrışan yaprak: 2 / 12 (bunlarda doğru sınıf 'tahmin' sütunudur)
```

```text
 yaprak  kapsama  gercek_yogun_orani  olasilik  tahmin  kapsama_payi
     14     1399               0.138     0.491       1         0.018
     17      231               0.091     0.376       1         0.003
```

```text
══ Asıl sınıflandırma ağacı · export_text (ilk 4 katman, KESİK gösterim) ══
|--- lag1_fark <= 0.91
|   |--- saat <= 4.50
|   |   |--- lag1_fark <= -0.08
|   |   |   |--- class: 0
|   |   |--- lag1_fark >  -0.08
|   |   |   |--- class: 0
|   |--- saat >  4.50
|   |   |--- ma_168 <= 0.31
|   |   |   |--- saat <= 16.50
|   |   |   |   |--- hafta_sonu <= 0.50
|   |   |   |   |   |--- truncated branch of depth 2
|   |   |   |   |--- hafta_sonu >  0.50
|   |   |   |   |   |--- class: 0
|   |   |   |--- saat >  16.50
|   |   |   |   |--- class: 0
|   |   |--- ma_168 >  0.31
|   |   |   |--- lag1_fark <= -5.93
|   |   |   |   |--- lag1_fark <= -19.63
|   |   |   |   |   |--- class: 0
|   |   |   |   |--- lag1_fark >  -19.63
|   |   |   |   |   |--- truncated branch of depth 3
|   |   |   |--- lag1_fark >  -5.93
|   |   |   |   |--- lag_24 <= 0.50
|   |   |   |   |   |--- truncated branch of depth 3
|   |   |   |   |--- lag_24 >  0.50
|   |   |   |   |   |--- truncated branch of depth 5
|--- lag1_fark >  0.91
|   |--- lag1_fark <= 3.90
|   |   |--- ma_168 <= 0.44
|   |   |   |--- class: 0
|   |   |--- ma_168 >  0.44
|   |   |   |--- ma_3 <= 39.17
|   |   |   |   |--- class: 1
|   |   |   |--- ma_3 >  39.17
|   |   |   |   |--- class: 0
|   |--- lag1_fark >  3.90
|   |   |--- lag1_fark <= 57.03
|   |   |   |--- lag_3 <= 88.50
|   |   |   |   |--- lag1_fark <= 19.03
|   |   |   |   |   |--- truncated branch of depth 2
|   |   |   |   |--- lag1_fark >  19.03
|   |   |   |   |   |--- class: 1
|   |   |   |--- lag_3 >  88.50
|   |   |   |   |--- lag_168 <= 75.50
|   |   |   |   |   |--- class: 0
|   |   |   |   |--- lag_168 >  75.50
|   |   |   |   |   |--- truncated branch of depth 3
|   |   |--- lag1_fark >  57.03
|   |   |   |--- class: 1

export_text 'class' = 0,5 eşiğindeki sınıf · model τ = 0.45'de karar verir · ayrışan yaprak: 2 / 32 (bunlarda doğru sınıf 'tahmin' sütunudur)
```

```text
 yaprak  kapsama  gercek_yogun_orani  olasilik  tahmin  kapsama_payi
     41     2337               0.134     0.482       1         0.030
     44     1399               0.138     0.491       1         0.018
```

```text

── Asıl sınıflandırma ağacı · τ = 0.45 · kurallar (sayılar modelden; kapsama ve doğruluk SON eğitiminde, aktif bölgeler) ──
KURAL 1 · EĞER 1 saat önceki biniş − son 168 saatin ortalaması > 0.91 ve ≤ 3.90 (lag1_fark) VE son 168 saatin ortalama binişi > 0.44 (ma_168) VE son 3 saatin ortalama binişi ≤ 39.17 (ma_3) İSE bu saat için YOĞUNLUK UYARISI verilir (yaprağın ağırlıklı sınıf skoru 0.72, τ = 0.45; gerçek olasılık değildir). Kapsama: 4709 satır (eğitim satırlarının %6.0'i); gerçek yoğun oranı %29.9 (taban %14.2, lift 2.10).
KURAL 2 · EĞER 1 saat önceki biniş − son 168 saatin ortalaması > -1.46 ve ≤ 0.91 (lag1_fark) VE saat 5–18 arasında (uçlar dahil, saat) VE son 168 saatin ortalama binişi > 0.31 (ma_168) VE 24 saat önceki biniş ≥ 1 (lag_24) VE 168 saat önceki biniş ≥ 1 (lag_168) VE son 24 saatin ortalama binişi > 0.31 (ma_24) İSE bu saat için YOĞUNLUK UYARISI verilir (yaprağın ağırlıklı sınıf skoru 0.70, τ = 0.45; gerçek olasılık değildir). Kapsama: 4420 satır (eğitim satırlarının %5.7'i); gerçek yoğun oranı %27.6 (taban %14.2, lift 1.94).
KURAL 3 · EĞER 1 saat önceki biniş − son 168 saatin ortalaması ≤ -0.08 (lag1_fark) VE saat ≤ 4 (saat) İSE yoğunluk uyarısı verilmez (yaprağın ağırlıklı sınıf skoru 0.06, τ = 0.45; gerçek olasılık değildir). Kapsama: 14193 satır (eğitim satırlarının %18.2'i); gerçek yoğun oranı %1.0 (taban %14.2, lift 0.07).

── Sunum ağacı (asıl model DEĞİL) · τ = 0.30 · kurallar (sayılar modelden; kapsama ve doğruluk SON eğitiminde, aktif bölgeler) ──
KURAL 1 · EĞER 1 saat önceki biniş − son 168 saatin ortalaması > -5.93 ve ≤ 0.91 (lag1_fark) VE saat ≥ 5 (saat) VE son 168 saatin ortalama binişi > 0.31 (ma_168) İSE bu saat için YOĞUNLUK UYARISI verilir (yaprağın ağırlıklı sınıf skoru 0.51, τ = 0.30; gerçek olasılık değildir). Kapsama: 22503 satır (eğitim satırlarının %28.9'i); gerçek yoğun oranı %14.5 (taban %14.2, lift 1.02).
KURAL 2 · EĞER 1 saat önceki biniş − son 168 saatin ortalaması > 3.90 ve ≤ 57.03 (lag1_fark) VE 3 saat önceki biniş ≤ 88 (lag_3) İSE bu saat için YOĞUNLUK UYARISI verilir (yaprağın ağırlıklı sınıf skoru 0.85, τ = 0.30; gerçek olasılık değildir). Kapsama: 5006 satır (eğitim satırlarının %6.4'i); gerçek yoğun oranı %49.2 (taban %14.2, lift 3.46).
KURAL 3 · EĞER 1 saat önceki biniş − son 168 saatin ortalaması ≤ -0.08 (lag1_fark) VE saat ≤ 4 (saat) İSE yoğunluk uyarısı verilmez (yaprağın ağırlıklı sınıf skoru 0.06, τ = 0.30; gerçek olasılık değildir). Kapsama: 14193 satır (eğitim satırlarının %18.2'i); gerçek yoğun oranı %1.0 (taban %14.2, lift 0.07).
```


## [5.9c] Regresyon ağacı: en yüksek tahminin kuralı (zirve) ve ağacın tavanı

```text
Regresyon ağacı (derinlik 10, yaprak 493, hedef log1p):
KURAL · EĞER 1 saat önceki biniş ≥ 337 (lag_1) VE 168 saat önceki biniş ≥ 391 (lag_168) İSE tahmin = 464.2 biniş/saat (kapsama 90 satır; bu satırlarda gerçek ortalama 472.2).
Ağacın tavanı: 464.2 biniş/saat · eğitimdeki en yüksek y: 723 → ağaç bu değerin üstünü hiçbir saatte tahmin edemez (D-12).
```


## [5.9d] MDI önemi · öznitelik gruplarına göre toplam · dört son model

```text
                   sin_agac  sin_orman  reg_agac  reg_orman
        lag1_fark     0.705      0.303     0.000      0.014
           takvim     0.136      0.149     0.007      0.014
pencere (ma, std)     0.106      0.304     0.060      0.234
          gecikme     0.054      0.225     0.933      0.706
   hizmet one-hot     0.000      0.004     0.000      0.025
     ilce one-hot     0.000      0.014     0.000      0.007
```

```text
En önemli 10 sütun (4 modelden herhangi birinde en yüksek payı alanlar):
```

```text
              sin_agac  sin_orman  reg_agac  reg_orman
       lag_1     0.000      0.066     0.847      0.298
   lag1_fark     0.705      0.303     0.000      0.014
      lag_24     0.029      0.054     0.006      0.197
     lag_168     0.017      0.070     0.079      0.151
        saat     0.126      0.114     0.006      0.011
        ma_3     0.008      0.116     0.006      0.119
      ma_168     0.095      0.091     0.051      0.040
       lag_2     0.000      0.022     0.000      0.057
       ma_24     0.003      0.049     0.001      0.044
roll_std_24h     0.000      0.047     0.001      0.030
```

[Görsel: adim5_mdi_onemi.png — ayrı dosya]

```text
5.2'deki 9 ilişkili çift önemi aralarında bölüşür; 5 çift aynı grupta, 4 çift farklı gruplarda (bunlarda gruplar arası karşılaştırma da dikkatle okunur):
```

```text
         sutun_1            sutun_2  pearson  spearman            grup_1            grup_2
           lag_1              lag_2    0.956     0.792           gecikme           gecikme
           lag_1               ma_3    0.971     0.898           gecikme pencere (ma, std)
           lag_2              lag_3    0.956     0.792           gecikme           gecikme
           lag_2               ma_3    0.992     0.904           gecikme pencere (ma, std)
           lag_3               ma_3    0.971     0.897           gecikme pencere (ma, std)
           ma_24             ma_168    0.972     0.953 pencere (ma, std) pencere (ma, std)
           ma_24       roll_std_24h    0.985     0.987 pencere (ma, std) pencere (ma, std)
        ilce_EWR         hizmet_EWR    1.000     1.000      ilce one-hot    hizmet one-hot
hizmet_Boro Zone hizmet_Yellow Zone   -0.962    -0.962    hizmet one-hot    hizmet one-hot
```

```text
Önem neden-sonuç değildir (O5, H07-ders-notu s.11) · permütasyon önemi hesaplanmadı (D-127).
MDI yorum sınırları (B-03): (1) pencere grubu ma_168 ve ma_3'ün lag_1–3 ile bölünme paylaşımını yansıtır; kısa MA'ların katkısı V1 ablasyonunda ayrı ölçülür (5.6) ve sınıflandırmada MA ablasyonu yapılmamıştır. (2) Aktif bölgelerde sabit sütunların önemi yapısal sıfırdır:
   sabit model sütunları: ['ilce_Staten Island']
   Bu sütunların bütün bölgeleri düşük hacimlidir (ör. Staten Island): ana modele girmezler, B2b / 'yoğun değil' kuralıyla yönetilirler (D-04, D-23).
```


## [5.10] cv_tahminleri (geniş), cv_ozet, deney_gunlugu · CSV (arşiv)

```text
               yontem gorev deney_id   tau olcut     K1     K2     K3     K4     K5    ort     ss  egitim_cv_ort egitim_SON
 0   tah_reg_agac_ana   reg   A5-028         MAE 3.2961 3.3140 3.2720 3.6338 2.9693 3.2971 0.2354         2.9313     2.9204
 4  tah_reg_orman_ana   reg   A5-053         MAE 2.8169 2.9995 2.8823 3.1608 2.6115 2.8942 0.2050         1.9775     1.9572
 8    tah_reg_agac_V1   reg   A5-054         MAE 3.2873 3.3338 3.2651 3.5348 2.9638 3.2770 0.2049         2.9361     2.9301
12    tah_reg_agac_V2   reg   A5-055         MAE 3.3222 3.3026 3.2641 3.5447 2.9836 3.2835 0.2002         2.9622     2.9494
16   tah_reg_agac_duy   reg   A5-056         MAE 3.2766 3.4553 3.5209 3.3248 3.1163 3.3388 0.1583         3.0436     3.0164
20   tah_reg_orman_V1   reg   A5-057         MAE 2.8242 2.9923 2.8821 3.1392 2.5973 2.8870 0.2016         2.0562     2.0338
24   tah_reg_orman_V2   reg   A5-058         MAE 2.9284 2.9240 2.9049 3.2171 2.5781 2.9105 0.2264         2.1389     2.1274
28  tah_reg_orman_duy   reg   A5-059         MAE 2.8458 3.1733 3.1594 2.9135 2.6821 2.9548 0.2107         2.1648      2.137
32       etk_sin_agac   sin   A5-081  0.45    F2 0.5105 0.7145 0.6521 0.5468 0.6622 0.6172 0.0852         0.6404      0.635
36      etk_sin_orman   sin   A5-085   0.4    F2 0.5412 0.7299 0.6775 0.5814 0.6783 0.6416 0.0777         0.7299     0.7314
40 etk_sin_agac_smote   sin   A5-088   0.3    F2 0.5017 0.6970 0.6371 0.5452 0.6348 0.6031 0.0784         0.6255           
44   etk_sin_agac_q90   sin   A5-089  0.55    F2 0.3398 0.5611 0.4945 0.3936 0.4539 0.4486 0.0861         0.4775           
48 etk_sin_agac_sunum   sin   A5-091   0.3    F2 0.4879 0.6922 0.6311 0.5303 0.6238 0.5930 0.0825         0.6011     0.6011
```

```text
cv_tahminleri (63120, 26) · cv_ozet (52, 14) · deney günlüğü: 91 yapılandırma (59 regresyon, 32 sınıflandırma; sınıflandırmada 608 (ayar, τ) çifti değerlendirildi) · CSV: adim5_ciktilar/ · süre 4.3 sn
```


## [5.11] Adım 5 → Adım 6 devir özeti

```text
CONFIG v1.2 · Adım 5 devir özeti · toplam süre 16.3 dk · deney sayısı 91 · CONFIG değişmedi ✔ · test haftası açılmadı ✔ (fit/predict'e giren en geç zaman 2024-01-24 23:00:00 < 2024-01-25 00:00:00)
  ozl               shape=(151488, 29) · sütunlar=['bolge', 'zaman', 'y', 'lag_1', 'lag_2', 'lag_3', 'lag_24', 'lag_168', 'ma_3', 'ma_24', 'ma_168', 'roll_std_24h', 'lag1_fark', 'saat', 'haftanin_gunu', 'hafta_sonu', 'tatil', 'ilce', 'hizmet_bolgesi', 'ilce_Bronx', 'ilce_Brooklyn', 'ilce_EWR', 'ilce_Manhattan', 'ilce_Queens', 'ilce_Staten Island', 'hizmet_Airports', 'hizmet_Boro Zone', 'hizmet_EWR', 'hizmet_Yellow Zone']
  ozl_d             shape=(189360, 26) · sütunlar=['bolge', 'zaman', 'y', 'lag_1', 'lag_2', 'lag_3', 'lag_24', 'ma_3', 'ma_24', 'roll_std_24h', 'saat', 'haftanin_gunu', 'hafta_sonu', 'tatil', 'ilce', 'hizmet_bolgesi', 'ilce_Bronx', 'ilce_Brooklyn', 'ilce_EWR', 'ilce_Manhattan', 'ilce_Queens', 'ilce_Staten Island', 'hizmet_Airports', 'hizmet_Boro Zone', 'hizmet_EWR', 'hizmet_Yellow Zone']
  cv_tahminleri     shape=(63120, 26) · sütunlar=['kat', 'bolge', 'zaman', 'y', 'yogun', 'hacim_katmani', 'aktif', 'tah_reg_agac_ana', 'tah_reg_orman_ana', 'tah_reg_agac_V1', 'tah_reg_agac_V2', 'tah_reg_agac_duy', 'tah_reg_orman_V1', 'tah_reg_orman_V2', 'tah_reg_orman_duy', 'olas_sin_agac', 'etk_sin_agac', 'olas_sin_orman', 'etk_sin_orman', 'olas_sin_agac_smote', 'etk_sin_agac_smote', 'yogun_q90', 'olas_sin_agac_q90', 'etk_sin_agac_q90', 'olas_sin_agac_sunum', 'etk_sin_agac_sunum']
  cv_ozet           shape=(52, 14) · sütunlar=['yontem', 'gorev', 'deney_id', 'tau', 'olcut', 'K1', 'K2', 'K3', 'K4', 'K5', 'ort', 'ss', 'egitim_cv_ort', 'egitim_SON']
  deney_gunlugu_df  shape=(91, 18) · sütunlar=['deney_id', 'model', 'profil', 'hedef_donusumu', 'oznitelik_varyanti', 'ayarlar', 'olcut', 'tau', 'K1', 'K2', 'K3', 'K4', 'K5', 'ort', 'ss', 'egitim_skoru', 'sure_sn', 'tohum']
  iliskili_ciftler  shape=(9, 4) · sütunlar=['sutun_1', 'sutun_2', 'pearson', 'spearman']
  OZ_SUTUNLARI (24): ['lag_1', 'lag_2', 'lag_3', 'lag_24', 'lag_168', 'ma_3', 'ma_24', 'ma_168', 'roll_std_24h', 'lag1_fark', 'saat', 'haftanin_gunu', 'hafta_sonu', 'tatil', 'ilce_Bronx', 'ilce_Brooklyn', 'ilce_EWR', 'ilce_Manhattan', 'ilce_Queens', 'ilce_Staten Island', 'hizmet_Airports', 'hizmet_Boro Zone', 'hizmet_EWR', 'hizmet_Yellow Zone']
  son_modeller: [('reg_agac', 'agac', 'ana', 'log1p', None), ('reg_agac_V1', 'agac', 'ana', 'log1p', None), ('reg_agac_V2', 'agac', 'ana', 'log1p', None), ('reg_agac_duy', 'agac', 'duyarlilik', 'log1p', None), ('sin_agac', 'agac', 'ana', None, 0.45), ('reg_orman', 'orman', 'ana', 'log1p', None), ('reg_orman_V1', 'orman', 'ana', 'log1p', None), ('reg_orman_V2', 'orman', 'ana', 'log1p', None), ('reg_orman_duy', 'orman', 'duyarlilik', 'log1p', None), ('sin_orman', 'orman', 'ana', None, 0.4), ('sin_agac_sunum', 'agac', 'ana', None, 0.3)]
  secilen_ayarlar: {"regresyon": {"agac": {"ayarlar": {"max_depth": 10, "min_samples_leaf": 50}, "hedef_donusumu": "log1p", "deney_id": "A5-028", "MAE_ort": 3.2970605964994575, "MAE_ss": 0.23543142500665729}, "orman": {"ayarlar": {"min_samples_leaf": 5, "max_features": 0.33}, "n_estimators": 100, "hedef_donusumu": "log1p", "deney_id": "A5-053", "MAE_ort": 2.894210749749935, "MAE_ss": 0.20504478272558377}}, "siniflandirma": {"agac": {"ayarlar": {"max_depth": 10, "ccp_alpha": 0.0005}, "tau": 0.45, "deney_id": "A5-081", "tur": "agac", "F2_ort": 0.6172283643724867, "F2_ss": 0.0852196141000644, "duyarlilik_ort": 0.8172759595831639, "kesinlik_ort": 0.3197254028989881}, "orman": {"ayarlar": {"min_samples_leaf": 20, "max_features": 0.33}, "tau": 0.4, "deney_id": "A5-085", "tur": "orman", "F2_ort": 0.6416252919902937, "F2_ss": 0.07768806565722093, "duyarlilik_ort": 0.8105754872714265, "kesinlik_ort": 0.35630327499131587}, "agac_smote": {"ayarlar": {"max_depth": 10, "ccp_alpha": 0.0005}, "smote_k": 5, "tau": 0.3, "deney_id": "A5-088", "F2_ort": 0.6031465776400973}, "agac_q90": {"ayarlar": {"max_depth": 10, "ccp_alpha": 0.0005}, "yuzdelik": 0.9, "tau": 0.55, "deney_id": "A5-089", "F2_ort": 0.44856985928567583, "F2_ort_donmus_tau": 0.4307120234336258}, "agac_sunum": {"ayarlar": {"max_depth": 4, "ccp_alpha": 0.0005}, "tau": 0.3, "deney_id": "A5-091", "tur": "agac", "F2_ort": 0.5930420658764457, "F2_ss": 0.08251898278919668, "duyarlilik_ort": 0.889461210801073, "kesinlik_ort": 0.26091588226770523}}, "varyantlar": {"V1": ["lag_1", "lag_2", "lag_3", "lag_24", "lag_168", "ma_168", "lag1_fark", "saat", "haftanin_gunu", "hafta_sonu", "tatil", "ilce_Bronx", "ilce_Brooklyn", "ilce_EWR", "ilce_Manhattan", "ilce_Queens", "ilce_Staten Island", "hizmet_Airports", "hizmet_Boro Zone", "hizmet_EWR", "hizmet_Yellow Zone"], "V2": ["lag_1", "lag_2", "lag_3", "lag_24", "lag_168", "saat", "haftanin_gunu", "hafta_sonu", "tatil", "ilce_Bronx", "ilce_Brooklyn", "ilce_EWR", "ilce_Manhattan", "ilce_Queens", "ilce_Staten Island", "hizmet_Airports", "hizmet_Boro Zone", "hizmet_EWR", "hizmet_Yellow Zone"], "duyarlilik": ["lag_1", "lag_2", "lag_3", "lag_24", "ma_3", "ma_24", "roll_std_24h", "saat", "haftanin_gunu", "hafta_sonu", "tatil", "ilce_Bronx", "ilce_Brooklyn", "ilce_EWR", "ilce_Manhattan", "ilce_Queens", "ilce_Staten Island", "hizmet_Airports", "hizmet_Boro Zone", "hizmet_EWR", "hizmet_Yellow Zone"]}, "sinif_ayar_secimi": "a"}
  ADIM5_YEREL (CONFIG v1.3'e taşınacak, 21 alan): ['reg_agac_izgarasi', 'reg_orman_izgarasi', 'orman_agac_sayisi', 'orman_log1p', 'sin_agac_izgarasi', 'sin_orman_izgarasi', 'esitlik_kirma', 'esik_karsilastirma', 'sinif_ayar_secimi', 'varyantlar', 'orman_ek_denemeleri', 'sunum_agaci_secimi', 'bolge_one_hot_263', 'knn', 'permutasyon_onemi', 'q90_tau', 'kural_secimi', 'son_egitim_satirlari', 'cikti_klasoru', 'csv_dosyalari', 'csv_kodlama'] · smote_gerekli=True (yoğun oranı 0.1422) · ADIM5_TEST_AC=False
```
