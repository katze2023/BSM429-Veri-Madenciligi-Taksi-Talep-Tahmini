# Adım 6 · Colab çıktıları (temiz oturum, gerçek veri)

Kaynak: v10.ipynb, Colab'da “Tümünü çalıştır” ile baştan sona çalıştırıldı (11 Aralık 2026). Görseller ayrı PNG dosyaları.


## [6.0] Hazırlık: bellek ve CONFIG v1.2 denetimi, ADIM6_YEREL, test kilidi, a6_ayar_izi

```text
✔ 6.0 hazırlık geçti · CONFIG v1.2 · scikit-learn 1.6.1 · pandas 2.2.3 · numpy 2.4.6
Test kilidi kapalı ✔ (ADIM5_TEST_AC=False, A6_TEST_ACILDI=False, son girdi=2024-01-24 23:00:00 < 2024-01-25 00:00:00)
Birincil model (ONAY BEKLİYOR: D-150): {'reg': 'orman', 'sin': 'orman'} · dondurulmuş τ (son_modeller['*']['tau']): {'sin_agac': 0.45, 'sin_agac_sunum': 0.3, 'sin_orman': 0.4}
Dondurulmuş izler hazır ✔ · a6_ayar_izi (11591 karakter, 11 model) · a6_config_izi (7428 karakter)
```


## [6.1] K1–K5 doğrulama tabanları, SON eğitim taban ölçümleri ve CV karşılaştırması

```text
✔ K1 MAE tutarlılık denetimi geçti (tah_reg_orman_ana): yeniden=2.816928 == cv_ozet=2.816928
✔ K1–K5 ortak doğrulama satırları: 63120 · SON eğitim ortak satırları: 107304 · test kilidi kapalı ✔ · süre 1.2 sn

── Regresyon · K1–K5 CV + SON eğitim (ana ölçüt: MAE · B1_fark < 0 → B1'den iyi) ──
```

```text
              yontem gorev deney_id tau olcut      K1      K2      K3      K4      K5     ort     ss  egitim_cv_ort  egitim_SON  B1_fark_ort  B1_fark_ss
 0                B1   reg    taban       MAE  3.7343  4.6206  4.2607  3.8816  4.2146  4.1424 0.3473         4.1014      4.1247       0.0000      0.0000
 4               B2a   reg    taban       MAE 22.9095 26.1701 25.1333 22.8157 25.3917 24.4841 1.5290        24.3569     24.5005      20.3417      1.2021
 8               B2b   reg    taban       MAE  8.7152 11.0771  9.8580  8.8390 10.2189  9.7416 0.9865         9.5213      9.5991       5.5993      0.6506
12                B3   reg    taban       MAE  4.0951  3.4000  3.3516  4.3566  3.4485  3.7304 0.4629         4.7281      4.3224      -0.4120      0.7763
16               MA3   reg    taban       MAE  5.0590  6.4432  6.1337  5.5177  5.7705  5.7848 0.5370         5.7069      5.7534       1.6424      0.2203
20              MA24   reg    taban       MAE  8.3837 10.5589  9.8959  9.0001  9.8292  9.5335 0.8480         9.3306      9.4452       5.3912      0.5083
24  tah_reg_agac_ana   reg   A5-028       MAE  3.2961  3.3140  3.2720  3.6338  2.9693  3.2971 0.2354         2.9313      2.9204      -0.8453      0.4786
28 tah_reg_orman_ana   reg   A5-053       MAE  2.8169  2.9995  2.8823  3.1608  2.6115  2.8942 0.2050         1.9775      1.9572      -1.2482      0.4091
32   tah_reg_agac_V1   reg   A5-054       MAE  3.2873  3.3338  3.2651  3.5348  2.9638  3.2770 0.2049         2.9361      2.9301      -0.8654      0.4436
36   tah_reg_agac_V2   reg   A5-055       MAE  3.3222  3.3026  3.2641  3.5447  2.9836  3.2835 0.2002         2.9622      2.9494      -0.8589      0.4584
40  tah_reg_agac_duy   reg   A5-056       MAE  3.2766  3.4553  3.5209  3.3248  3.1163  3.3388 0.1583         3.0436      3.0164      -0.8036      0.3171
44  tah_reg_orman_V1   reg   A5-057       MAE  2.8242  2.9923  2.8821  3.1392  2.5973  2.8870 0.2016         2.0562      2.0338      -1.2554      0.4085
48  tah_reg_orman_V2   reg   A5-058       MAE  2.9284  2.9240  2.9049  3.2171  2.5781  2.9105 0.2264         2.1389      2.1274      -1.2319      0.4739
52 tah_reg_orman_duy   reg   A5-059       MAE  2.8458  3.1733  3.1594  2.9135  2.6821  2.9548 0.2107         2.1648      2.1370      -1.1876      0.2879
```

```text

── Regresyon tabanları · tüm ölçütler (K1–K5 ort ± ss ve SON eğitim) ──
```

```text
yontem         olcut      K1      K2      K3      K4      K5     ort     ss  egitim_SON
    B1           MAE  3.7343  4.6206  4.2607  3.8816  4.2146  4.1424 0.3473      4.1247
    B1          RMSE 13.0604 15.6532 14.2356 13.1599 14.8853 14.1989 1.1139     14.1353
    B1 isaretli_hata  0.1231 -0.1357 -0.2152  0.3993 -0.1278  0.0087 0.2526     -0.0186
    B1            R2  0.9107  0.9202  0.9146  0.9073  0.9185  0.9142 0.0054      0.9147
   B2a           MAE 22.9095 26.1701 25.1333 22.8157 25.3917 24.4841 1.5290     24.5005
   B2a          RMSE 43.7322 55.4678 48.7242 43.2620 52.1364 48.6645 5.2881     48.3986
   B2a isaretli_hata  1.8220 -2.5344 -0.8227  2.0196 -1.0058 -0.1043 1.9657      0.0000
   B2a            R2 -0.0017 -0.0021 -0.0003 -0.0022 -0.0004 -0.0013 0.0009      0.0000
   B2b           MAE  8.7152 11.0771  9.8580  8.8390 10.2189  9.7416 0.9865      9.5991
   B2b          RMSE 27.7325 35.0516 31.0703 28.7273 32.4664 31.0096 2.9331     30.5242
   B2b isaretli_hata  1.8220 -2.5344 -0.8227  2.0196 -1.0058 -0.1043 1.9657     -0.0000
   B2b            R2  0.5972  0.5998  0.5933  0.5581  0.6121  0.5921 0.0203      0.6022
    B3           MAE  4.0951  3.4000  3.3516  4.3566  3.4485  3.7304 0.4629      4.3224
    B3          RMSE 15.2814 12.0288 11.3777 15.8655 12.9879 13.5083 1.9811     16.3449
    B3 isaretli_hata  0.3072 -1.6033  0.2952  0.1119 -0.1394 -0.2057 0.8019     -0.7509
    B3            R2  0.8777  0.9529  0.9455  0.8652  0.9379  0.9158 0.0411      0.8859
   MA3           MAE  5.0590  6.4432  6.1337  5.5177  5.7705  5.7848 0.5370      5.7534
   MA3          RMSE 17.2840 22.2064 20.7200 19.1527 20.4509 19.9628 1.8492     19.7906
   MA3 isaretli_hata  0.0699 -0.2712 -0.1745  0.6022 -0.3212 -0.0190 0.3784     -0.0487
   MA3            R2  0.8435  0.8394  0.8191  0.8036  0.8461  0.8303 0.0183      0.8328
  MA24           MAE  8.3837 10.5589  9.8959  9.0001  9.8292  9.5335 0.8480      9.4452
  MA24          RMSE 26.6962 33.1811 31.2348 28.2306 31.2003 30.1086 2.6015     29.8643
  MA24 isaretli_hata -0.3302 -0.9961  0.3108  1.1463 -1.1441 -0.2027 0.9507     -0.2719
  MA24            R2  0.6267  0.6414  0.5889  0.5732  0.6417  0.6144 0.0315      0.6193
```

```text

── Sınıflandırma · K1–K5 CV + SON eğitim (ana ölçüt: F2 · kalicilik_fark > 0 → kalıcılıktan iyi) ──
```

```text
               yontem gorev deney_id   tau olcut     K1     K2     K3     K4     K5    ort     ss  egitim_cv_ort egitim_SON kalicilik_fark_ort kalicilik_fark_ss
 0     hepsi_cogunluk   sin    taban          F2 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000         0.0000        0.0            -0.4743            0.0741
 4          kalicilik   sin    taban          F2 0.3846 0.5662 0.5151 0.4148 0.4909 0.4743 0.0741         0.4772     0.4775                0.0               0.0
 8        hepsi_yogun   sin    taban          F2 0.2696 0.4542 0.3926 0.3132 0.3944 0.3648 0.0731         0.3633     0.3676            -0.1095            0.0105
12       etk_sin_agac   sin   A5-081  0.45    F2 0.5105 0.7145 0.6521 0.5468 0.6622 0.6172 0.0852         0.6404      0.635             0.1429            0.0179
16      etk_sin_orman   sin   A5-085   0.4    F2 0.5412 0.7299 0.6775 0.5814 0.6783 0.6416 0.0777         0.7299     0.7314             0.1673            0.0118
20 etk_sin_agac_smote   sin   A5-088   0.3    F2 0.5017 0.6970 0.6371 0.5452 0.6348 0.6031 0.0784         0.6255                        0.1288            0.0102
24   etk_sin_agac_q90   sin   A5-089  0.55    F2 0.3398 0.5611 0.4945 0.3936 0.4539 0.4486 0.0861         0.4775                                                
28 etk_sin_agac_sunum   sin   A5-091   0.3    F2 0.4879 0.6922 0.6311 0.5303 0.6238 0.5930 0.0825         0.6011     0.6011             0.1187            0.0113
```

```text

── Sınıflandırma tabanları · tüm ölçütler (K1–K5 ort ± ss ve SON eğitim) ──
```

```text
        yontem      olcut     K1     K2     K3     K4     K5    ort     ss  egitim_SON
hepsi_cogunluk         F2 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000      0.0000
hepsi_cogunluk duyarlilik 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000      0.0000
hepsi_cogunluk   kesinlik 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000      0.0000
hepsi_cogunluk        MCC 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000      0.0000
     kalicilik         F2 0.3846 0.5662 0.5151 0.4148 0.4909 0.4743 0.0741      0.4775
     kalicilik duyarlilik 0.3871 0.5652 0.5128 0.4190 0.4900 0.4748 0.0719      0.4774
     kalicilik   kesinlik 0.3750 0.5703 0.5244 0.3989 0.4945 0.4726 0.0832      0.4780
     kalicilik        MCC 0.3345 0.4962 0.4571 0.3535 0.4264 0.4135 0.0685      0.4170
   hepsi_yogun         F2 0.2696 0.4542 0.3926 0.3132 0.3944 0.3648 0.0731      0.3676
   hepsi_yogun duyarlilik 1.0000 1.0000 1.0000 1.0000 1.0000 1.0000 0.0000      1.0000
   hepsi_yogun   kesinlik 0.0688 0.1427 0.1145 0.0836 0.1153 0.1049 0.0291      0.1041
   hepsi_yogun        MCC 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000      0.0000
```


## [6.2] Sağlamlık kontrolü: CONFIG["bolme"]["saglamlik_katlari"] (R1–R3)

```text
kat egitim_basi         egitim_sonu dogrulama_basi      dogrulama_sonu  dogrulama_ortak_satiri  ortak_disinda_kalan
 R1  2024-01-08 2024-01-15 23:00:00     2024-01-16 2024-01-18 23:00:00                   18936                    0
 R2  2024-01-08 2024-01-18 23:00:00     2024-01-19 2024-01-21 23:00:00                   18936                    0
 R3  2024-01-08 2024-01-21 23:00:00     2024-01-22 2024-01-24 23:00:00                   18936                    0
```

```text

── Regresyon sağlamlık kontrolü (MAE · K1–K5 vs R1–R3 · ddof=1) ──
```

```text
gorev            yontem olcut tau     R1     R2     R3  R_ort   R_ss  K_ort   K_ss  fark_R_eksi_K  K_sira  R_sira  sira_degisti
  reg tah_reg_orman_ana   MAE     2.9878 3.0310 2.7373 2.9187 0.1586 2.8942 0.2050         0.0245       1       1         False
  reg  tah_reg_agac_ana   MAE     3.3473 3.4615 3.1301 3.3130 0.1683 3.2971 0.2354         0.0159       2       2         False
  reg                B3   MAE     3.4770 3.5336 3.9042 3.6383 0.2320 3.7304 0.4629        -0.0921       3       3         False
  reg                B1   MAE     4.4023 4.2045 4.0334 4.2134 0.1846 4.1424 0.3473         0.0710       4       4         False
```

```text
── Regresyon (MAE) sıralama kontrolü ──
  K1–K5 sırası: ['tah_reg_orman_ana', 'tah_reg_agac_ana', 'B3', 'B1'] · R1–R3 sırası: ['tah_reg_orman_ana', 'tah_reg_agac_ana', 'B3', 'B1']
  Genel sıralama (taban dahil): DEĞİŞMEDİ.
  Orman/ağaç sıralaması: DEĞİŞMEDİ (tah_reg_orman_ana önde · K1–K5: tah_reg_orman_ana=2.8942 vs tah_reg_agac_ana=3.2971 · R1–R3: tah_reg_orman_ana=2.9187 vs tah_reg_agac_ana=3.3130).

── Sınıflandırma sağlamlık kontrolü (F2 · K1–K5 vs R1–R3 · ddof=1) ──
```

```text
gorev        yontem olcut   tau     R1     R2     R3  R_ort   R_ss  K_ort   K_ss  fark_R_eksi_K  K_sira  R_sira  sira_degisti
  sin etk_sin_orman    F2   0.4 0.6912 0.6529 0.6479 0.6640 0.0237 0.6416 0.0777         0.0224       1       1         False
  sin  etk_sin_agac    F2  0.45 0.6725 0.6234 0.6270 0.6410 0.0274 0.6172 0.0852         0.0237       2       2         False
  sin     kalicilik    F2       0.5246 0.5056 0.4590 0.4964 0.0337 0.4743 0.0741         0.0221       3       3         False
```

```text
── Sınıflandırma (F2) sıralama kontrolü ──
  K1–K5 sırası: ['etk_sin_orman', 'etk_sin_agac', 'kalicilik'] · R1–R3 sırası: ['etk_sin_orman', 'etk_sin_agac', 'kalicilik']
  Genel sıralama (taban dahil): DEĞİŞMEDİ.
  Orman/ağaç sıralaması: DEĞİŞMEDİ (etk_sin_orman önde · K1–K5: etk_sin_orman=0.6416 vs etk_sin_agac=0.6172 · R1–R3: etk_sin_orman=0.6640 vs etk_sin_agac=0.6410).

✔ 6.2 sağlamlık kontrolü tamamlandı · toplam 12 fit (3 R katı × 4 dondurulmuş model) · ana ayarlar ve test kilidi korundu ✔ · süre 56.5 sn
```


## [6.3] Test haftasının tek açılışı ve geniş test tahmin tablosu (a6_test)

```text
✔ 6.3 tamamlandı · test haftası tek kez açıldı (A6_TEST_ACILDI=True) · a6_ayar_izi, model izi ve CONFIG değişmedi ✔
a6_test shape=(44184, 30) · beklenen=44184 (263 bölge × 168 saat) · ortak dışında kalan=0 · yinelenen anahtar=0 ✔ · süre 3.8 sn
a6_test sütunları (30): ['bolge', 'zaman', 'y', 'yogun', 'hacim_katmani', 'ilce', 'aktif', 'tah_B1', 'tah_B2a', 'tah_B2b', 'tah_B3', 'tah_MA3', 'tah_MA24', 'tah_reg_agac_ana', 'tah_reg_agac_V1', 'tah_reg_agac_V2', 'tah_reg_agac_duy', 'tah_reg_orman_ana', 'tah_reg_orman_V1', 'tah_reg_orman_V2', 'tah_reg_orman_duy', 'hepsi_cogunluk', 'kalicilik', 'hepsi_yogun', 'olas_sin_agac', 'etk_sin_agac', 'olas_sin_orman', 'etk_sin_orman', 'olas_sin_agac_sunum', 'etk_sin_agac_sunum']

── Yalnız CV (deneme satırı · test tahmini üretilmez) ──
```

```text
            yontem deney_id  tau_cv                     durum test_sonucu
etk_sin_agac_smote   A5-088    0.30 yalnız CV (deneme satırı)            
  etk_sin_agac_q90   A5-089    0.55 yalnız CV (deneme satırı)            
```


## [6.4] Regresyon ve sınıflandırma sonuç tabloları + uzun biçimli a6_model_ozet_uzun

```text
✔ 6.4 sonuç tabloları hazır · ortak kapsam: 263 bölge (191 aktif + 72 düşük hacim) · test satırı=44184 · süre 0.6 sn

── A) Regresyon sonuç tablosu (birim: biniş/saat · test B1 fark < 0 → B1'den iyi) ──
```

```text
                                  Yöntem  SON eğitim MAE (biniş/saat) K1–K5 CV MAE ort ± ss (biniş/saat) R1–R3 MAE ort ± ss (biniş/saat)  Test MAE (biniş/saat)  Test RMSE (biniş/saat)  Test işaretli hata (tahmin−gerçek, biniş/saat)  Test R²  Test B1 MAE fark (%)
                B1 · geçen saatin talebi                       4.1247                    4.1424 ± 0.3473                 4.2134 ± 0.1846                 4.2999                 14.6781                                          0.0115   0.9134                  0.00
      B2a · ortalamayı tahmin et (genel)                      24.5005                   24.4841 ± 1.5290                               —                25.0766                 49.8812                                         -0.6469  -0.0002                483.19
           B2b · bölge eğitim ortalaması                       9.5991                    9.7416 ± 0.9865                               —                 9.8757                 31.5548                                         -0.6469   0.5998                129.67
          B3 · geçen haftanın aynı saati                       4.3224                    3.7304 ± 0.4629                 3.6383 ± 0.2320                 2.9394                 10.2059                                         -0.3845   0.9581                -31.64
  MA3 · hareketli ortalama modeli (3 sa)                       5.7534                    5.7848 ± 0.5370                               —                 6.0937                 21.1079                                          0.0122   0.8209                 41.72
MA24 · hareketli ortalama modeli (24 sa)                       9.4452                    9.5335 ± 0.8480                               —                 9.8052                 30.9696                                          0.0434   0.6145                128.03
         V2 lag modeli · regresyon ağacı                       2.9494                    3.2835 ± 0.2002                               —                 3.0251                 10.6301                                         -0.2145   0.9546                -29.65
        V2 lag modeli · regresyon ormanı                       2.1274                    2.9105 ± 0.2264                               —                 2.6659                  9.1667                                         -0.3578   0.9662                -38.00
       V1 MA'sız model · regresyon ağacı                       2.9301                    3.2770 ± 0.2049                               —                 3.0199                 10.6621                                         -0.2141   0.9543                -29.77
      V1 MA'sız model · regresyon ormanı                       2.0338                    2.8870 ± 0.2016                               —                 2.6421                  9.1023                                         -0.3971   0.9667                -38.55
    Duyarlılık profili · regresyon ağacı                       3.0164                    3.3388 ± 0.1583                               —                 3.2916                 12.0134                                         -0.5516   0.9420                -23.45
   Duyarlılık profili · regresyon ormanı                       2.1370                    2.9548 ± 0.2107                               —                 2.8755                 10.2739                                         -0.6178   0.9576                -33.13
    Regresyon ağacı (ana, açıklanabilir)                       2.9204                    3.2971 ± 0.2354                 3.3130 ± 0.1683                 3.0303                 10.6869                                         -0.2146   0.9541                -29.53
  Regresyon ormanı (ana, birincil D-150)                       1.9572                    2.8942 ± 0.2050                 2.9187 ± 0.1586                 2.6447                  9.1001                                         -0.3651   0.9667                -38.49
```

```text

── B) Sınıflandırma sonuç tablosu (263 bölge ortak satırlar · ROC-AUC ve AP YALNIZ aktif 191 bölgede; düşük hacimli 72 bölge olasılık-AUC hesabına dahil edilmedi) ──
```

```text
                                         Yöntem     τ SON eğitim F2 K1–K5 CV F2 ort ± ss R1–R3 F2 ort ± ss Test F2 Test duyarlılık Test kesinlik Test MCC Test AP (yalnız aktif, 191 bölge) Test ROC-AUC (yalnız aktif, 191 bölge)                             Kapsam notu
                           Hepsi çoğunluk (= 0)                 0.0      0.0000 ± 0.0000                 —     0.0             0.0           0.0      0.0                                                                                                263 bölge (Q0,75)
                   Kalıcılık (geçen saat yoğun)              0.4775      0.4743 ± 0.0741   0.4964 ± 0.0337  0.5022          0.5023        0.5018   0.4403                                                                                                263 bölge (Q0,75)
                    Hepsi yoğun (= 1, referans)              0.3676      0.3648 ± 0.0731                 —  0.3826             1.0        0.1103      0.0                                                                                                263 bölge (Q0,75)
       Sınıflandırma ağacı (ana, açıklanabilir)  0.45         0.635      0.6172 ± 0.0852   0.6410 ± 0.0274  0.6424          0.8181        0.3455   0.4465                            0.5177                                 0.8592          263 bölge; ROC/PR yalnız aktif
     Sınıflandırma ormanı (ana, birincil D-150)   0.4        0.7314      0.6416 ± 0.0777   0.6640 ± 0.0237  0.6768          0.8463        0.3758   0.4873                            0.6603                                 0.8919          263 bölge; ROC/PR yalnız aktif
                 Sunum ağacı (asıl model değil)   0.3        0.6011      0.5930 ± 0.0825                 —  0.6121          0.9048        0.2668   0.3862                            0.4678                                 0.8366          263 bölge; ROC/PR yalnız aktif
                     SMOTE denemesi (yalnız CV)   0.3                    0.6031 ± 0.0784                 —                                                                                                                                        yalnız CV (SON/test yok)
Q0,90 duyarlılık satırı (yalnız CV, ayrı hedef)  0.55                    0.4486 ± 0.0861                 —                                                                                                                         yalnız CV · Q0,90 hedefi (SON/test yok)
```

```text

── C) Taban karşılaştırma otomatik notları (Yönerge s.29) ──
  Test haftasında değerlendirilen tüm modeller kendi zorunlu tabanlarını (B1 / kalıcılık) geçti.
  En güçlü regresyon tabanı (test, 263 bölge): tah_B3 MAE=2.9394 (CV'de en güçlü taban: B3).
  Bu tabanı geçemeyen modeller: {'tah_reg_agac_ana': 3.0303, 'tah_reg_agac_V1': 3.0199, 'tah_reg_agac_V2': 3.0251, 'tah_reg_agac_duy': 3.2916} · nedeni raporda yazılır (Yönerge s.29); D-26 B1'e bağlı olduğu için hüküm değişmez.
    tah_reg_orman_ana: MAE 2.6447 · en güçlü tabana göre %-10.0
    tah_reg_orman_V1: MAE 2.6421 · en güçlü tabana göre %-10.1
    tah_reg_orman_V2: MAE 2.6659 · en güçlü tabana göre %-9.3
    tah_reg_orman_duy: MAE 2.8755 · en güçlü tabana göre %-2.2
  Test yoğun oranı: 263 bölge 0.1103 · aktif bölgeler 0.1502 · SON eğitimi aktif 0.1422 (D-13)

Uzun biçimli özet (a6_model_ozet_uzun, P9 CSV dışa aktarımına hazır): shape=(184, 12)
```


## [6.5] D-26 test başarı hükmü (birincil model + ağaç betimsel karşılaştırma)

```text
── D-26 Birincil Başarı Tablosu (reg_orman & sin_orman · 263 bölge) ──
```

```text
                                            ölçüt                               eşik  değer sonuç
1) Test MAE (en az %10 B1 iyileşmesi, biniş/saat)        ≤ 3.8699 (0.90 × B1=4.2999) 2.6447 GEÇTİ
       2) Test duyarlılığı (dondurulmuş τ = 0.40)                             ≥ 0.80 0.8463 GEÇTİ
  3) Test F2 (kalıcılıktan en az +0.05, τ = 0.40) ≥ 0.5522 (kalıcılık=0.5022 + 0.05) 0.6768 GEÇTİ
```

```text

HÜKÜM: D-26 test başarı hükmü (birincil modeller: reg_orman ve sin_orman [D-150, onay bekliyor]; kapsam: 263 bölge ortak test satırları; dondurulmuş τ = 0.40): 3/3 koşul GEÇTİ → BAŞARILI (tüm D-26 koşulları sağlandı). Eşik, τ ve sınıf sınırları testte değiştirilmedi (S6, D-24 m.15).

── Açıklanabilir Ağaç (reg_agac & sin_agac) · betimsel karşılaştırma; birincil başarı hükmü değildir ──
```

```text
                                            ölçüt                               eşik  değer sonuç
1) Test MAE (en az %10 B1 iyileşmesi, biniş/saat)        ≤ 3.8699 (0.90 × B1=4.2999) 3.0303 GEÇTİ
       2) Test duyarlılığı (dondurulmuş τ = 0.45)                             ≥ 0.80 0.8181 GEÇTİ
  3) Test F2 (kalıcılıktan en az +0.05, τ = 0.45) ≥ 0.5522 (kalıcılık=0.5022 + 0.05) 0.6424 GEÇTİ
```

```text
NOT: Betimsel karşılaştırma (birincil başarı hükmü değildir) · açıklanabilir ağaçlar (reg_agac ve sin_agac, dondurulmuş τ = 0.45): 3/3 koşul GEÇTİ.

✔ 6.5 tamamlandı · süre 0.37 sn
```


## [6.6] Sınıflandırma değerlendirmesi: karışıklık matrisleri (tüm ızgara) +

```text
── Karışıklık matrisleri özeti · tüm ızgara (263 bölge, 44184 ortak test satırı; sol üst DN) ──
```

```text
              yontem   tau  kapsam_bolge  satir_sayisi  DN (TN)  YP (FP)  YN (FN)  DP (TP)  duyarlilik  secicilik  kesinlik     F2    MCC
 Sınıflandırma ağacı  0.45           263         44184    31762     7550      886     3986      0.8181     0.8079    0.3455 0.6424 0.4465
Sınıflandırma ormanı   0.4           263         44184    32464     6848      749     4123      0.8463     0.8258    0.3758 0.6768 0.4873
    Kalıcılık tabanı                 263         44184    36883     2429     2425     2447      0.5023     0.9382    0.5018 0.5022 0.4403
```

```text

[Sınıflandırma ağacı · dondurulmuş τ = 0.45]
```

```text
                        Tahmin 0 (yoğun değil)  Tahmin 1 (yoğun)
Gerçek 0 (yoğun değil)                   31762              7550
      Gerçek 1 (yoğun)                     886              3986
```

```text

[Sınıflandırma ormanı · dondurulmuş τ = 0.40]
```

```text
                        Tahmin 0 (yoğun değil)  Tahmin 1 (yoğun)
Gerçek 0 (yoğun değil)                   32464              6848
      Gerçek 1 (yoğun)                     749              4123
```

```text

[Kalıcılık tabanı · eşiksiz taban]
```

```text
                        Tahmin 0 (yoğun değil)  Tahmin 1 (yoğun)
Gerçek 0 (yoğun değil)                   36883              2429
      Gerçek 1 (yoğun)                    2425              2447
```

[Görsel: adim6_karisiklik_matrisi.png — ayrı dosya]

```text

── ROC-AUC, Average Precision (AP) ve dondurulmuş τ işletim noktaları · YALNIZ AKTİF 191 bölge (32,088 test satırı) ──
```

```text
               model deney_id                                kapsam    skor_sutunu  dondurulmus_tau            esik_kurali  aktif_FPR_tau  aktif_duyarlilik_tau  aktif_kesinlik_tau  test_ROC_AUC_aktif  test_AP_aktif  CV_AP_deney_gunlugu                                 CV_AP_kaynak_notu
 Sınıflandırma ağacı   A5-081 yalnız aktif (191 bölge, 32088 satır)  olas_sin_agac             0.45  olas_sin_agac >= 0.45         0.2769                0.8268              0.3455              0.8592         0.5177               0.4893 sin_agac_adaylari['AP_ort'] (K1–K5 ortalaması,...
Sınıflandırma ormanı   A5-085 yalnız aktif (191 bölge, 32088 satır) olas_sin_orman             0.40 olas_sin_orman >= 0.40         0.2511                0.8552              0.3758              0.8919         0.6603               0.5973 sin_orman_adaylari['AP_ort'] (K1–K5 ortalaması...
```

[Görsel: adim6_roc_pr.png — ayrı dosya]

```text
✔ 6.6 tamamlandı · görseller kaydedildi: figurler/adim6_karisiklik_matrisi.png, figurler/adim6_roc_pr.png · süre 2.77 sn
```


## [6.7] Kırılımlar ve eşitlik: hacim katmanı, bölge medyan MAE, ilçe ve D-23/D-113

[Görsel: adim6_esitlik_hata.png — ayrı dosya]

```text
── 1) Hacim katmanı × {B1, regresyon ağacı, regresyon ormanı} (test, biniş/saat) ──
```

```text
hacim_katmani     model  bolge_sayisi  aktif_bolge  dusuk_bolge  satir_sayisi     MAE  isaretli_hata
        ilk10        B1            10           10            0          1680 39.1458         0.2815
        ilk10  reg_agac            10           10            0          1680 26.8803         1.8322
        ilk10 reg_orman            10           10            0          1680 21.9966        -1.7034
         orta        B1           181          181            0         30408  4.0520         0.0012
         orta  reg_agac           181          181            0         30408  2.8843        -0.4129
         orta reg_orman           181          181            0         30408  2.5938        -0.4362
        dusuk        B1            72            0           72         12096  0.0835         0.0000
        dusuk  reg_agac            72            0           72         12096  0.0848        -0.0004
        dusuk reg_orman            72            0           72         12096  0.0848        -0.0004
```

```text

── 2) Bölge bazında medyan MAE (genel ve hacim katmanı başına, biniş/saat) ──
```

```text
           kapsam  bolge_sayisi  medyan_MAE_B1  medyan_MAE_reg_agac  medyan_MAE_reg_orman
Genel (263 bölge)           263         0.4524               0.3897                0.3925
            ilk10            10        41.0863              28.8986               21.8468
             orta           181         0.7024               0.6264                0.6241
            dusuk            72         0.0357               0.0368                0.0368
```

```text

── 3) İlçe kırılımı · regresyon (otomatik az-bölge / tek-bölge işaretlemeli) ──
```

```text
         ilce     model  bolge_sayisi  aktif_bolge  dusuk_bolge  satir_sayisi     MAE  isaretli_hata                                     az_bolge_notu
       Queens        B1            69           44           25         11592  1.7459         0.0082                                                 —
       Queens  reg_agac            69           44           25         11592  1.3325         0.0152                                                 —
       Queens reg_orman            69           44           25         11592  1.1988        -0.1479                                                 —
    Manhattan        B1            69           63            6         11592 13.8962         0.0375                                                 —
    Manhattan  reg_agac            69           63            6         11592  9.5650        -0.6786                                                 —
    Manhattan reg_orman            69           63            6         11592  8.2362        -1.0961                                                 —
     Brooklyn        B1            61           51           10         10248  0.6177        -0.0025                                                 —
     Brooklyn  reg_agac            61           51           10         10248  0.5386        -0.1389                                                 —
     Brooklyn reg_orman            61           51           10         10248  0.5282        -0.1363                                                 —
        Bronx        B1            43           32           11          7224  0.3091         0.0007                                                 —
        Bronx  reg_agac            43           32           11          7224  0.2708        -0.0488                                                 —
        Bronx reg_orman            43           32           11          7224  0.2734        -0.0415                                                 —
Staten Island        B1            20            0           20          3360  0.0095         0.0000 az bölgeli ilçe (≤ Q25); tüm bölgeleri düşük h...
Staten Island  reg_agac            20            0           20          3360  0.0092        -0.0008 az bölgeli ilçe (≤ Q25); tüm bölgeleri düşük h...
Staten Island reg_orman            20            0           20          3360  0.0092        -0.0008 az bölgeli ilçe (≤ Q25); tüm bölgeleri düşük h...
          EWR        B1             1            1            0           168  0.4048         0.0000                                  tek bölgeli ilçe
          EWR  reg_agac             1            1            0           168  0.3568        -0.0685                                  tek bölgeli ilçe
          EWR reg_orman             1            1            0           168  0.3720        -0.0534                                  tek bölgeli ilçe
```

```text

── 4a) Birincil sınıflandırma (sin_orman, τ=0.40) · hacim katmanı ──
```

```text
hacim_katmani     model  tau  bolge_sayisi  aktif_bolge  satir_sayisi  gercek_yogun  tahmin_yogun   DP  YN   YP    DN  gercek_yakalama_orani  duyarlilik     F2                                        neden_notu
        ilk10 sin_orman  0.4            10           10          1680           411           788  399  12  389   880                 0.9708      0.9708 0.8203                                                 —
         orta sin_orman  0.4           181          181         30408          4410         10183 3724 686 6459 19539                 0.8444      0.8444 0.6692                                                 —
        dusuk sin_orman  0.4            72            0         12096            51             0    0  51    0 12045                 0.0000      0.0000 0.0000 duyarlılık 0: 51 yoğun saatin hiçbiri yakalanm...
```

```text

── 4b) Birincil sınıflandırma (sin_orman, τ=0.40) · ilçe ──
```

```text
         ilce     model  tau  bolge_sayisi  aktif_bolge  satir_sayisi  gercek_yogun  tahmin_yogun   DP  YN   YP   DN gercek_yakalama_orani duyarlilik      F2                                        neden_notu                                     az_bolge_notu
       Queens sin_orman  0.4            69           44         11592           862          2711  643 219 2068 8662                0.7459     0.7459   0.522                                                 —                                                 —
    Manhattan sin_orman  0.4            69           63         11592          2728          4883 2572 156 2311 6553                0.9428     0.9428  0.8142                                                 —                                                 —
     Brooklyn sin_orman  0.4            61           51         10248          1016          2781  794 222 1987 7245                0.7815     0.7815    0.58                                                 —                                                 —
        Bronx sin_orman  0.4            43           32          7224           257           589  114 143  475 6492                0.4436     0.4436  0.3525                                                 —                                                 —
Staten Island sin_orman  0.4            20            0          3360             0             0    0   0    0 3360                                          duyarlılık=NaN (payda DP+YN=0: gerçek yoğun sa... az bölgeli ilçe (≤ Q25); tüm bölgeleri düşük h...
          EWR sin_orman  0.4             1            1           168             9             7    0   9    7  152                   0.0        0.0     0.0 duyarlılık 0: 9 yoğun saatin hiçbiri yakalanma...                                  tek bölgeli ilçe
```

```text

── 5) D-23 Düşük Hacim Doğrulaması (dusuk katmanı, 72 bölge) ──
  Etkin sınıf tahmini = 1 olan satır sayısı: 0 / 12096 (pratikte tümü 'yoğun değil' = 0)
  Test haftasında gerçek yoğun (yogun=1) saat sayısı: 51 · yakalanan (DP): 0
  Sonuç: DP=0 olduğu için tablodaki duyarlılık ve F2 0'dır (D-153 b; neden sütununda yazılı); gerçek yakalama oranı = 0.0000 (0/51).

── 6) D-113 Seyrek Hücre Denetimi (eşik: 1–2 biniş) ──
  Test haftasında 1–2 binişli (bölge × saat) hücre: 7,045 · haftalık toplamı 1–2 biniş olan bölge: 15.
  Bu hücreler biniş sayısı görsellerinde gizlenir; hata ölçülerine otomatik gizleme uygulanmadı (aksi hâlde düşük hacimli bölgelerin hataları dışlanıp D-23 ve DÖ-1 bozulur).

── 7) Alt gruplar (A6-03 · D-23, D-24 m.11; betimsel, D-26 hükmünü değiştirmez) ──
  Duyarlılığı D-26 eşiğinin (0.8) altında kalan ilçeler: [{'ilce': 'Queens', 'duyarlilik': 0.7459, 'gercek_yogun': 862}, {'ilce': 'Brooklyn', 'duyarlilik': 0.7815, 'gercek_yogun': 1016}, {'ilce': 'Bronx', 'duyarlilik': 0.4436, 'gercek_yogun': 257}, {'ilce': 'EWR', 'duyarlilik': 0.0, 'gercek_yogun': 9}]
  Eşiğin altında kalan hacim katmanları: [{'hacim_katmani': 'dusuk', 'duyarlilik': 0.0, 'gercek_yogun': 51}]
  B1'i geçemeyen katman · model (MAE): {'dusuk · reg_agac': 0.0848, 'dusuk · reg_orman': 0.0848}
  Yoğun saatlerin ilçe payı: {'Queens': 0.177, 'Manhattan': 0.56, 'Brooklyn': 0.209, 'Bronx': 0.053, 'Staten Island': 0.0, 'EWR': 0.002}
✔ 6.7 tamamlandı · görsel: figurler/adim6_esitlik_hata.png · kapsam ve kırılım assert'leri geçti · süre 1.88 sn
```


## [6.8] Test günleri toplamları, en yoğun gün, regresyon ağacı tavanı ve

[Görsel: adim6_saatlik_hata.png — ayrı dosya]

```text
── 1) Test günleri toplam biniş ve günlük işaretli hatalar (tahmin − gerçek, biniş/gün) ──
```

```text
     tarih  satir_sayisi  gercek_toplam  tahmin_B1  tahmin_agac  tahmin_orman  isaretli_hata_B1  isaretli_hata_agac  isaretli_hata_orman  fark_yuzde_orman  en_yogun_gun
2024-01-25          6312       108825.0   107841.0    108731.02     107389.67            -984.0              -93.98             -1435.33             -1.32         False
2024-01-26          6312       104216.0   102982.0    101431.72     100499.58           -1234.0            -2784.28             -3716.42             -3.57         False
2024-01-27          6312       108837.0   107680.0    104358.73     103804.21           -1157.0            -4478.27             -5032.79             -4.62          True
2024-01-28          6312        91409.0    96536.0     90580.48      89421.03            5127.0             -828.52             -1987.97             -2.17         False
2024-01-29          6312        83346.0    83162.0     82060.60      81209.25            -184.0            -1285.40             -2136.75             -2.56         False
2024-01-30          6312        99847.0    99240.0     97555.69      96308.70            -607.0            -2291.31             -3538.30             -3.54         False
2024-01-31          6312       100791.0   100339.0    103071.11     102508.51            -452.0             2280.11              1717.51              1.70         False
```

```text
En yoğun test günü (veriden): 2024-01-27 · gerçek toplam=108,837 · işaretli hata: B1=-1,157.0, ağaç=-4,478.3, orman=-5,032.8 biniş/gün.

── 2) Regresyon ağacı yaprak tavanı ve zirve analizi (D-12, D-24 m.9) ──
```

```text
 egitim_y_maks  agac_yaprak_tavani  test_y_maks  test_agac_tahmin_maks  test_orman_tahmin_maks  tavan_asan_test_hucresi  tavan_asan_pay_yuzde  egitim_maks_asan_test_hucresi  tavan_asan_agac_isaretli_hata  tavan_asan_orman_isaretli_hata
         723.0             464.152        696.0                464.152                 598.237                       33                 0.075                              0                        -100.15                         -75.595
```

```text
D-113 kontrolü (şehir geneli saatlik grafik): 1–2 biniş aralığında gizlenen saat sayısı = 0. Görsel: figurler/adim6_saatlik_hata.png · süre 0.74 sn
Temiz ızgara (A6-11): test günlük ort. 99,610 · 1–24 Ocak ort. 92,653 (fark %+7.51) · 8–24 Ocak ort. 95,527 (fark %+4.27)
  Ayın en yoğun iki günü: [('2024-01-27', 108837), ('2024-01-25', 108825)] · test haftasının en yoğun iki günü: [('2024-01-27', 108837), ('2024-01-25', 108825)]
```


## [6.9] D-25 duyarlılık sürümleri: sifir_mesafesiz ve negatifsiz

```text
✔ a6_kat_hazirla_surum, ana sürüm verisiyle asıl kat_hazirla ile aynı sınırları, B2b'yi ve ortak satırları verdi (A6-06).
── D-25 Duyarlılık Sürümleri (birincil modeller: reg_orman & sin_orman, dondurulmuş τ=0.40 · D-151 onay bekliyor) ──
```

```text
          sürüm      Σy  test MAE (model)  test MAE (B1)  model/B1 oranı  test F2  kalıcılık F2 (sürüm)  F2 − kalıcılık
            ana 2920936            2.6447         4.2999          0.6151   0.6768                0.5022          0.1746
sifir_mesafesiz 2865772            2.5572         4.1802          0.6117   0.6826                0.5123          0.1704
     negatifsiz 2914480            2.6302         4.2849          0.6138   0.6789                0.5029          0.1760
```

```text

── Ek tanı (test Σy, duyarlılık ve D-151 düşük hacim farkı) ──
```

```text
          surum  test_toplam_y  test_duyarlilik  dusuk_hacim_farki_bolge  sure_sn
            ana       697271.0           0.8463                        0      0.0
sifir_mesafesiz       685362.0           0.8573                        8     35.3
     negatifsiz       695662.0           0.8489                        0     36.8
```

```text
✔ 6.9 tamamlandı · toplam 4 duyarlılık fit'i (2 sürüm × 2 birincil model) · küresel ham, son_modeller ve CONFIG değişmedi ✔ · süre 73.0 sn
```


## [6.10] Power BI CSV dışa aktarımı (ADIM4_YEREL["cikti_klasoru"]) ve

```text
✔ 6.10 CSV dışa aktarımı ve geri okuma denetimleri geçti · klasör: powerbi_csv/ · kodlama: utf-8-sig · süre 1.06 sn
```

```text
                         dosya  var  boyut_KB  satir  sutun hedef_toplam_disk hedef_toplam_bellek geri_okuma
powerbi_csv/a6_tahmin_test.csv True    6728.8  44184     17          697271.0            697271.0    GEÇTİ ✔
 powerbi_csv/a6_model_ozet.csv True      11.2    149      6                                          GEÇTİ ✔
```

```text

── a6_tahmin_test.csv ilk 3 satır (diskten geri okunan) ──
```

```text
 bolge               zaman  y  tah_B1  tah_B3  tah_reg_agac  tah_reg_orman  hata_B1  hata_B3  hata_agac  hata_orman  yogun  kalicilik  olas_sin_agac  etk_sin_agac  olas_sin_orman  etk_sin_orman
     1 2024-01-25 00:00:00  0     0.0     0.0      0.045614       0.014742      0.0      0.0   0.045614    0.014742      0          0       0.060165             0        0.054001              0
     1 2024-01-25 01:00:00  0     0.0     0.0      0.020440       0.023413      0.0      0.0   0.020440    0.023413      0          0       0.060165             0        0.043640              0
     1 2024-01-25 02:00:00  0     0.0     1.0      0.228795       0.140386      0.0      1.0   0.228795    0.140386      0          0       0.060165             0        0.079890              0
```

```text

── a6_model_ozet.csv ilk 6 satır (diskten geri okunan) ──
```

```text
gorev                   yontem   kume         olcut     deger        ss
  reg B1 · geçen saatin talebi egitim           MAE  4.124748          
  reg B1 · geçen saatin talebi     cv           MAE  4.142364  0.347305
  reg B1 · geçen saatin talebi      R           MAE  4.213403  0.184623
  reg B1 · geçen saatin talebi   test           MAE  4.299905          
  reg B1 · geçen saatin talebi   test          RMSE 14.678114          
  reg B1 · geçen saatin talebi   test isaretli_hata  0.011520          
```

```text
a6_model_ozet 149 satır · a6_model_ozet_uzun 184 satır: fark 35 = uzun tablodaki ölçülmeyen (boş) hücreler (ör. tabanların ve CV denemelerinin R1–R3 ya da test hücreleri); CSV'ye sahte değer yazılmaz (A6-13b).

Zip: powerbi_csv/adim6_ciktilar.zip · 7 dosya (a6_tahmin_test.csv, a6_model_ozet.csv, test_acilis_kaydi.csv, adim6_roc_pr.png, adim6_karisiklik_matrisi.png, adim6_saatlik_hata.png, adim6_esitlik_hata.png)
```

```text
<IPython.core.display.Javascript object>
```

```text
<IPython.core.display.Javascript object>
```


## [6.11] Adım 6 devir özeti: a6_devir_ozeti() (6–10 satır · çalışma anı hesapları)

```text
CONFIG v1.2 · Adım 6 devir özeti · süre 2.4 dk · test haftasına bakış sayısı: 1 · a6_ayar_izi (get_params + τ), model izi (A6-04) ve CONFIG değişmedi ✔
Tablolar (CV/R/Test): a6_cv_taban_ozet=(36, 14), a6_saglamlik_ozet=(7, 15), a6_test=(44184, 30), a6_test_reg=(14, 15), a6_test_sin=(8, 18)
Tablolar (Hüküm/Kırılım/D-25): a6_basari_hukmu=(3, 4), a6_esitlik_ozet=(36, 17), a6_gunluk_test=(7, 11), a6_surum_duyarlilik=(3, 11)
Power BI CSV'leri (powerbi_csv/): a6_tahmin_test.csv (44184, 17) | a6_model_ozet.csv (149, 6) (disk doğrulaması ✔)
D-26 Koşul 1 (1) Test MAE (en az %10 B1 iyileşmesi, biniş/saat)): değer=2.6447 | eşik=≤ 3.8699 (0.90 × B1=4.2999) → GEÇTİ
D-26 Koşul 2 (2) Test duyarlılığı (dondurulmuş τ = 0.40)): değer=0.8463 | eşik=≥ 0.80 → GEÇTİ
D-26 Koşul 3 (3) Test F2 (kalıcılıktan en az +0.05, τ = 0.40)): değer=0.6768 | eşik=≥ 0.5522 (kalıcılık=0.5022 + 0.05) → GEÇTİ
D-26 Hüküm: D-26 test başarı hükmü (birincil modeller: reg_orman ve sin_orman [D-150, onay bekliyor]; kapsam: 263 bölge ortak test satırları; dondurulmuş τ = 0.40): 3/3 koşul GEÇTİ → BAŞARILI (tüm D-26 koşulları sağlandı). Eşik, τ ve sınıf sınırları testte değiştirilmedi (S6, D-24 m.15).
Onay bekleyen yeni kararlar: D-150 (birincil={'reg': 'orman', 'sin': 'orman'}), D-151 (D-25 bölge=ana_surumden_sabit), D-152 (ROC/PR yalnız aktif), D-153 (b: pay 0 → 0, NaN yalnız payda 0)
```
