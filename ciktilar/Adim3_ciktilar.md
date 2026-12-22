# Adım 3 · Colab çıktıları (temiz oturum, gerçek veri)

Kaynak: k1_ana_defter_v4.ipynb, Colab'da “Tümünü çalıştır” ile baştan sona çalıştırıldı (2026-12-09; defter v4 = config_denetim v1.2'nin [1]–[3] hücreleri + Adım 2 kodu v1.3 + Adım 3 kodu v1.3). Kod hücreleri hatasız. Bu dosya yalnız Adım 3 hücrelerinin (3.0–3.12) çıktılarıdır. Kod ayrı dosyada: Adim3_on_isleme_v1.3.py. Adım 3'te görsel yoktur. Bütün sayılar defter v3 çalıştırmasıyla (CONFIG v1.1, Adım 3 kodu v1.1) aynı; farklar yalnız sürüm etiketi, 3.2'de artık basılmayan "True" satırı ve 3.11'in 17. satırının metni.

## [3.0] Hazırlık: Adım 2 nesneleri, bellek, parmak izi, kısa adlar, CONFIG v1.2

```text
Bellek: Adım 2'nin devretmediği 32 büyük ara nesne silindi: ay_ici_maske, kayitlar_ay_ici, sure_dk_ay_ici, seri, degerler, temiz_seri, s_t, ay_ici_1_263, binis_saati, tam_indeks, hucre_deger, kor_df, xy, kutu_ici, ic, d, nan_matris, herhangi_nan, hepsi_nan, odeme_sifir, kay, neg, esi_var, poz_es_df, bilesen_nan_satir, dolu_satir, tutar_fark, tutarsiz, fark_isaretli, odeme0, nan_satir, yolcu_sorun
CONFIG v1.2 · Adım 2 nesneleri hazır ✔ · kayitlar_ham: (2964624, 19)
```


## [3.1] config_denetim [4] hücresinden AYNEN kopyalanan altı referans fonksiyon (v1.1 = v1.2; değiştirilmedi)


## [3.2] Hedefin kurulması (D-01, D-02, D-03, D-20, D-25, D-100, D-104, DÖ-2)

```text
Temiz kayıt (ana sürüm): 2,920,936 / 2,964,624
Kesinti saati: 0 (CONFIG ile aynı ✔) · inceleme listesi: 0 saat (NaN yapılmadı)
Ham ızgara: (195672, 3) = 263 bölge × 744 saat · NaN hücre: 0
Toplam biniş Σy = 2,920,936 · sıfır hücre oranı %61.1 (NaN olmayan hücrelerde)
Toplam kimliği ✔: keşif ızgarası − Σy = 31,652 = süre ≤ 0 + negatif (a) + negatif (c)
✔ Sözleşme denetimi geçti · aşama=ham_izgara · profil=ana · CONFIG v1.2
```


## [3.3] Filtre akışı ve (a) karşılaştırması (D-104, DÖ-2)

```text
── Filtre akış tablosu · ana sürüm · başlangıç: kayitlar_ham 2,964,624 kayıt ──
```

```text
                                           filtre     islem  kayit  kalan_kayit
                             ay dışı biniş (D-03) çıkarıldı     18      2964606
                     biniş bölgesi 264/265 (D-03) çıkarıldı  12018      2952588
                                  süre ≤ 0 (D-25) çıkarıldı    717      2951871
negatif (a): pozitif eşi var → iptal/düzeltme ... çıkarıldı  30935      2920936
               negatif (c): doğrulanamayan (D-25) çıkarıldı      0      2920936
             negatif (b): eşsiz ve geçerli (D-25)   SAYILDI   6456      2920936
```

```text
                                             olcu  kayit
Adım 2 (A2-9): pozitif eşi olan negatif, ay iç...  31100
                  Adım 2: tam iptal (n_tam_iptal)  30671
        Adım 2: kısmi düzeltme (n_kismi_duzeltme)    429
            Aynı ön sayı, burada yeniden üretildi  31100
  önce çıktı: biniş bölgesi 264/265 (eşiyle bi...    163
           önce çıktı: süre ≤ 0 (eşiyle birlikte)      2
           Beklenen (a) = ön sayı − önce çıkanlar  30935
                            Adım 3 akışındaki (a)  30935
```

```text
(a) satırı tam iptalleri ve kısmi düzeltmeleri birlikte sayar (DÖ-2). Kısmi düzeltmeyi raporda ayrı göstermek ayrı grup kararı ister (Sözleşme v1.1, açık nokta).
```


## [3.4] D-20: NaN sayıları temizlikten önce ve sonra · mükerrer satır sayısı

```text
          sutun  isaret  once_NaN  once_isaret  sonra_NaN  sonra_isaret  beklenen_sonra_NaN
passenger_count       0    140162        31465     170649             0              170649
     RatecodeID      99    140162        28663     168261             0              168261
```

```text
Tam mükerrer satır (temiz kayıtlar): 0 · silme yapılmadı (Adım 2: ham veride 0)
```


## [3.5] Eksik değer envanteri: sütun · sayı · oran · kılık · karar · gerekçe · eksiklik türü

```text
Bölge tablosunda metin/NaN işaretli bölgeler: [264, 265]
```

```text
 LocationID Borough           Zone service_zone
        264 Unknown                            
        265         Outside of NYC             
```

```text
                                      sutun   sayi  oran_%                                                                                           kilik                                                             karar                                                                                                                                                                                                                                                                                               gerekce                                                      eksiklik_turu
                            passenger_count 140162   4.728                                                                                       boş (NaN)                                        Doldurulmaz; kayıt korunur                                                                                                                                      çünkü bu sütun hedefi (bölge × saat biniş sayısı) kurmaz ve modele girmez (D-01, D-93); doldurmak bilgi eklemez, kaydı silmek ise geçerli bir binişi kaybettirir    MAR: NaN'lar tam olarak payment_type = 0 satırlarında (ölçüldü)
                                 RatecodeID 140162   4.728                                                                                       boş (NaN)                                        Doldurulmaz; kayıt korunur                                                                                                                                      çünkü bu sütun hedefi (bölge × saat biniş sayısı) kurmaz ve modele girmez (D-01, D-93); doldurmak bilgi eklemez, kaydı silmek ise geçerli bir binişi kaybettirir    MAR: NaN'lar tam olarak payment_type = 0 satırlarında (ölçüldü)
                         store_and_fwd_flag 140162   4.728                                                                                       boş (NaN)                                        Doldurulmaz; kayıt korunur                                                                                                                                      çünkü bu sütun hedefi (bölge × saat biniş sayısı) kurmaz ve modele girmez (D-01, D-93); doldurmak bilgi eklemez, kaydı silmek ise geçerli bir binişi kaybettirir    MAR: NaN'lar tam olarak payment_type = 0 satırlarında (ölçüldü)
                       congestion_surcharge 140162   4.728                                                                                       boş (NaN)                                        Doldurulmaz; kayıt korunur                                                                                                                                      çünkü bu sütun hedefi (bölge × saat biniş sayısı) kurmaz ve modele girmez (D-01, D-93); doldurmak bilgi eklemez, kaydı silmek ise geçerli bir binişi kaybettirir    MAR: NaN'lar tam olarak payment_type = 0 satırlarında (ölçüldü)
                                Airport_fee 140162   4.728                                                                                       boş (NaN)                                        Doldurulmaz; kayıt korunur                                                                                                                                      çünkü bu sütun hedefi (bölge × saat biniş sayısı) kurmaz ve modele girmez (D-01, D-93); doldurmak bilgi eklemez, kaydı silmek ise geçerli bir binişi kaybettirir    MAR: NaN'lar tam olarak payment_type = 0 satırlarında (ölçüldü)
                            passenger_count  31465   1.061                                                                             sıfır (gizli eksik)         NaN olarak işaretlenir (D-20); doldurulmaz; kayıt korunur                                                  çünkü yolcusuz taksi yolculuğu fiziksel olarak olası değil, 0 sahte sıfırdır (O9). Ayrıca bu sütun hedefi (bölge × saat biniş sayısı) kurmaz ve modele girmez (D-01, D-93); doldurmak bilgi eklemez, kaydı silmek ise geçerli bir binişi kaybettirir belirlenemedi (mekanizma ölçülmedi; karar mekanizmaya bağlı değil)
                                 RatecodeID  28663   0.967                                                                              nöbetçi değer (99)         NaN olarak işaretlenir (D-20); doldurulmaz; kayıt korunur                                                 çünkü 99 TLC sözlüğünde 'Null/unknown' nöbetçi değeridir [ders dışı · TLC sözlüğü]. Ayrıca bu sütun hedefi (bölge × saat biniş sayısı) kurmaz ve modele girmez (D-01, D-93); doldurmak bilgi eklemez, kaydı silmek ise geçerli bir binişi kaybettirir belirlenemedi (mekanizma ölçülmedi; karar mekanizmaya bağlı değil)
                               PULocationID  10360   0.349                                                                       nöbetçi kod 264 (Unknown)                                            Kayıt çıkarılır (D-03)                                                                                                                                                                                 çünkü biniş bölgesi bilinmeyen kayıt hiçbir bölge-saat hücresine yazılamaz; hedef bölge × saat sayımıdır (D-01, D-03)                                belirlenemedi (mekanizma ölçülmedi)
                               PULocationID   1658   0.056                                                            kapsam dışı kod 265 (Outside of NYC)                                            Kayıt çıkarılır (D-03)                                                                                                                                                                                                çünkü şehir dışındaki biniş için karar verilemez, oraya araç gönderilemez; ızgarada hücresi yok (D-03)                      — (eksik değil: konum biliniyor, kapsam dışı)
                               DOLocationID  28083   0.947                                                          nöbetçi kod 264 ve kapsam dışı kod 265                                              Kayıt korunur (D-03)                                    çünkü hedef biniş bölgesi ve biniş saatinden kurulur; iniş bölgesi bilinmese de biniş gerçektir. Ayrıca bu sütun hedefi (bölge × saat biniş sayısı) kurmaz ve modele girmez (D-01, D-93); doldurmak bilgi eklemez, kaydı silmek ise geçerli bir binişi kaybettirir                264: belirlenemedi · 265: eksik değil (kapsam dışı)
                               payment_type 140162   4.728                                                          kod 0 ('Flex Fare trip') · eksik değil                                             Korunur; NaN yapılmaz çünkü 0 sözlükte tanımlı bir yolculuk türüdür [ders dışı · TLC sözlüğü] ve boş bloğun göstergesidir (birebir_ayni_mi = True, D-20). Ayrıca bu sütun hedefi (bölge × saat biniş sayısı) kurmaz ve modele girmez (D-01, D-93); doldurmak bilgi eklemez, kaydı silmek ise geçerli bir binişi kaybettirir                                                    — (eksik değil)
bölge tablosu (Borough, Zone, service_zone)      5   0.629 metin ('Unknown', 'N/A'; read_csv 'N/A'yı NaN okur) · sayı ve oran tablonun hücreleri üzerinden Dokunulmaz; bölge tablosu 1–263'e süzülür (bolge_tablosu_hazirla)                                                                                                         çünkü işaretli hücreler [264, 265] bölgelerinde; 264/265 ızgarada yok (D-03), 1–263'te ilçe ve hizmet bölgesi dolu (bolge_tablosu_hazirla, Adım 2) ve one-hot kategori kümesine girmez (D-11)                                           — (kapsam dışı bölgeler)
```


## [3.6] Duyarlılık sürümleri (D-24 m.4, D-25): her sürüm → ızgara → sözleşme denetimi

```text
✔ Sözleşme denetimi geçti · aşama=ham_izgara · profil=ana · CONFIG v1.2
✔ Sözleşme denetimi geçti · aşama=ham_izgara · profil=ana · CONFIG v1.2
```


## [3.6b] Sürüm karşılaştırma tablosu (betimsel; bütün ay)

```text
          surum  cikarilan_kayit  toplam_binis  fark_adet  fark_%  y_degisen_hucre  ort_mutlak_fark_tum_hucreler  ort_mutlak_fark_degisen_hucrelerde
            ana            43688       2920936          0   0.000                0                        0.0000                              0.0000
sifir_mesafesiz            98852       2865772     -55164  -1.889            26548                        0.2819                              2.0779
     negatifsiz            50144       2914480      -6456  -0.221             5282                        0.0330                              1.2223
```

```text
── Akış tablosu · sifir_mesafesiz ──
```

```text
                                           filtre     islem  kayit  kalan_kayit
                             ay dışı biniş (D-03) çıkarıldı     18      2964606
                     biniş bölgesi 264/265 (D-03) çıkarıldı  12018      2952588
                                  süre ≤ 0 (D-25) çıkarıldı    717      2951871
negatif (a): pozitif eşi var → iptal/düzeltme ... çıkarıldı  30935      2920936
               negatif (c): doğrulanamayan (D-25) çıkarıldı      0      2920936
             negatif (b): eşsiz ve geçerli (D-25)   SAYILDI   6456      2920936
                 sıfır mesafe (duyarlılık sürümü) çıkarıldı  55164      2865772
```

```text
── Akış tablosu · negatifsiz ──
```

```text
                                  filtre     islem  kayit  kalan_kayit
                    ay dışı biniş (D-03) çıkarıldı     18      2964606
            biniş bölgesi 264/265 (D-03) çıkarıldı  12018      2952588
                         süre ≤ 0 (D-25) çıkarıldı    717      2951871
negatif tutar, hepsi (duyarlılık sürümü) çıkarıldı  37391      2914480
```


## [3.7] Düşük hacim (D-04) ve hacim katmanları (D-04, D-106)

```text
Düşük hacimli bölge: 72 · aktif bölge: 191 · toplam: 263
Katman başına bölge sayısı: {'ilk10': 10, 'orta': 181, 'dusuk': 72}
```

```text
 bolge      ilce hizmet_bolgesi                    bolge_adi  ort_1_14_ocak
   132    Queens       Airports                  JFK Airport         208.05
   161 Manhattan    Yellow Zone               Midtown Center         172.81
   237 Manhattan    Yellow Zone        Upper East Side South         166.76
   236 Manhattan    Yellow Zone        Upper East Side North         163.65
   142 Manhattan    Yellow Zone          Lincoln Square East         142.43
   230 Manhattan    Yellow Zone    Times Sq/Theatre District         138.48
   186 Manhattan    Yellow Zone Penn Station/Madison Sq West         134.13
   162 Manhattan    Yellow Zone                 Midtown East         128.36
   239 Manhattan    Yellow Zone        Upper West Side South         119.24
   138    Queens       Airports            LaGuardia Airport         117.81
```

```text
Katmanların biniş payı (1–14 Ocak, %): {'ilk10': 39.56, 'orta': 60.36, 'dusuk': 0.08}
Ayda hiç binişi olmayan bölge (temiz kayıtlar): 5 [5, 99, 103, 104, 110] · ilk binişi test haftasında olan bölge: 0 [] · hepsi düşük hacim listesinde (D-04)
```


## [3.8] Aykırı değer kararı (D-19, D-25) · hedefte 1,5 × ÇAA taraması (betimsel)

```text
   islem                                                     filtre  kayit                                                                                 neden
 silindi                                       ay dışı biniş (D-03)     18                                Analiz yalnız Ocak 2024'ü kapsar; ızgarada hücresi yok
 silindi                               biniş bölgesi 264/265 (D-03)  12018                          Biniş bölgesi bilinmiyor ya da şehir dışı; hücreye yazılamaz
 silindi                                            süre ≤ 0 (D-25)    717                            Geçerli bir başlangıç ve bitiş zamanı yok (imkânsız kayıt)
 silindi negatif (a): pozitif eşi var → iptal/düzeltme (D-25, DÖ-2)  30935 Aynı yolculuğun iptal ya da düzeltme kaydı; yolculuk pozitif kaydıyla bir kez sayılır
 silindi                         negatif (c): doğrulanamayan (D-25)      0                                              Geçerliliği doğrulanamayan negatif kayıt
saklandı                                              süre > 180 dk   1961                        Biniş zamanı ve bölgesi geçerli; binişin kendisi gerçek (D-25)
saklandı                                           mesafe > 100 mil     55    Binişin kendisi gerçek; bu kayıtların mesafesi toplam mesafeye girmez (D-16, D-25)
saklandı                                         sıfır mesafe (≤ 0)  55164            Binişin kendisi gerçek; etkisi sıfır mesafesiz sürümle ölçüldü (3.6, D-25)
saklandı                                              inişi 264/265  18616                 Hedef biniş bölgesinden kurulur; iniş bölgesi hedefi etkilemez (D-03)
saklandı                              negatif (b): eşsiz ve geçerli   6456                       Süresi pozitif, biniş bölgesi geçerli; gerçek yolculuk (D-25 b)
```

```text
8–24 Ocak · 263 bölge: Q1 = 0, Q3 = 2, ÇAA = 2, alt sınır = -3, üst sınır = 5 (katsayı 1.5)
```

```text
katman  hucre  ust_sinir_ustu  ustu_payi_%  katman_icindeki_orani_%
 ilk10   4080            3764        19.38                    92.25
  orta  73848           15660        80.62                    21.21
 dusuk  29376               0         0.00                     0.00
toplam 107304           19424       100.00                    18.10
```

```text
Hiçbir hücre silinmedi; sınırlar yalnız bu betimsel tabloda kullanıldı (D-19, D-93).
```


## [3.9] Bölme planı (D-05, D-06): bloklar, K1–K5, R1–R3, SON · gün ve saat sayıları

```text
 kat             kume  baslangic               bitis  saat  gun
blok           isinma 2024-01-01 2024-01-07 23:00:00   168    7
blok egitim_dogrulama 2024-01-08 2024-01-24 23:00:00   408   17
blok             test 2024-01-25 2024-01-31 23:00:00   168    7
  K1           egitim 2024-01-08 2024-01-14 23:00:00   168    7
  K1        dogrulama 2024-01-15 2024-01-16 23:00:00    48    2
  K2           egitim 2024-01-08 2024-01-16 23:00:00   216    9
  K2        dogrulama 2024-01-17 2024-01-18 23:00:00    48    2
  K3           egitim 2024-01-08 2024-01-18 23:00:00   264   11
  K3        dogrulama 2024-01-19 2024-01-20 23:00:00    48    2
  K4           egitim 2024-01-08 2024-01-20 23:00:00   312   13
  K4        dogrulama 2024-01-21 2024-01-22 23:00:00    48    2
  K5           egitim 2024-01-08 2024-01-22 23:00:00   360   15
  K5        dogrulama 2024-01-23 2024-01-24 23:00:00    48    2
  R1           egitim 2024-01-08 2024-01-15 23:00:00   192    8
  R1        dogrulama 2024-01-16 2024-01-18 23:00:00    72    3
  R2           egitim 2024-01-08 2024-01-18 23:00:00   264   11
  R2        dogrulama 2024-01-19 2024-01-21 23:00:00    72    3
  R3           egitim 2024-01-08 2024-01-21 23:00:00   336   14
  R3        dogrulama 2024-01-22 2024-01-24 23:00:00    72    3
 SON           egitim 2024-01-08 2024-01-24 23:00:00   408   17
 SON             test 2024-01-25 2024-01-31 23:00:00   168    7
```

```text
Bölme planı ✔: her katta eğitim < doğrulama/test; test hiçbir eğitim/doğrulama aralığında değil; bütün aralıklar ızgara içinde.
Duyarlılık profili: eğitim 2024-01-02 00:00:00 başlar; doğrulama ve test aralıkları aynıdır (D-08).
```


## [3.10] One-hot kategori sayıları: sabit bölge tablosundan (D-11); kategori kümesi veriden öğrenilmez

```text
ilce: 6 kategori → ['Bronx', 'Brooklyn', 'EWR', 'Manhattan', 'Queens', 'Staten Island']
hizmet_bolgesi: 4 kategori → ['Airports', 'Boro Zone', 'EWR', 'Yellow Zone']
Model girdisi (ana profil): 14 öznitelik + 10 one-hot sütun
Satır ≥ 10 × sütun [H03-sunum · s.34]: SON eğitiminde en çok 77,928 satır (aktif bölge × saat) ≥ 10 × 24 = 240 → ✔
263 bölgelik one-hot alternatifi (yalnız CV): 263 sütun
```


## [3.11] Ön işleme sırası ve sızıntı gerekçesi (D-93; S1–S7)

```text
                                                                         islem                                                   bolmeye_gore              ogreniyor_mu                                                                                  neyden_ogreniyor                                                                                                                                                                                      neden_sizinti_yok                  karar
                                                         Ay dışı biniş çıkarma                                                           önce                     Hayır                                                                           — (sabit tarih aralığı)                                                                                                                                    Satır bazlı kural; her kayıt yalnız kendi biniş zamanına bakar (S1)            D-03, D-104
                                                 Biniş bölgesi 264/265 çıkarma                                                           önce                     Hayır                                                                             — (sabit kod listesi)                                                                                                                                                            Satır bazlı; yalnız kaydın kendi bölge kodu            D-03, D-104
                                                              Süre ≤ 0 çıkarma                                                           önce                     Hayır                                                                              — (sabit eşik: 0 dk)                                                                                                                                                         Satır bazlı; kaydın kendi biniş ve iniş zamanı            D-25, D-104
                                                      Negatif tutar (a) ve (c)                                                           önce                     Hayır                                                                    — (beş alanlık eşleşme kuralı)                                                                                                                                  Eş, aynı yolculuğun kaydıdır; başka satırlardan istatistik öğrenilmez      D-25, D-104, DÖ-2
                                                   D-20 NaN işaretleme (0, 99)                                                           önce                     Hayır                                                                        — (sabit işaret değerleri)                                                                                                           İmkânsız ya da nöbetçi değeri NaN yapmak öğrenmeyen temizliktir (S1); sütunlar modele girmez             D-20, D-93
                                                Tam ızgara, kayıtsız hücre = 0                                                           önce                     Hayır                                                                               — (sabit 263 × 744)                                                                                                                                                Her hücre yalnız kendi bölge-saatinin kayıtlarını sayar       D-01, D-02, D-92
Kara liste: biniş zamanı ve biniş bölgesi dışındaki ham sütunlar modele girmez                                                 önce (tasarım)                     Hayır                                                                           — (sabit sütun listesi)                                                                   Olay sonrası alanlar (iniş zamanı, mesafe, ücret, ödeme) t anında bilinmez; hedef yalnız biniş sayımından kurulur (S3; OZ-02, MG-02)                   D-93
                                                                Kesinti kuralı                                                           önce   Hayır (eşik sabit: ≤ 0)                                                         İnceleme medyanı 1–24 Ocak (yalnız rapor)                                                                                                                                   Kural öğrenmez; inceleme listesi NaN yapmaz ve test haftasını görmez                  D-100
                                                 1,5 × ÇAA taraması (betimsel)                                             önce, yalnız rapor             Evet (Q1, Q3)                                                                              8–24 Ocak, 263 bölge                                                                                                     Hiçbir hücre silinmez; sınır hiçbir eşik, liste ya da özniteliğe aktarılmaz; test haftasını görmez            D-19, D-108
                                       Düşük hacim listesi ve hacim katmanları                                                           önce Evet (ortalama, sıralama)                                                                                         1–14 Ocak                                                                                              Pencere ilk doğrulama günü olan 15 Ocak'tan önce biter; doğrulama ve test günlerini görmez (BO-09, BO-10)            D-04, D-106
                                     Gecikme ve hareketli ortalamalar (Adım 5)                                        önce, kesintisiz seride                     Hayır                                              Yalnız t'den önceki saatler (shift ≥ 1), bölge bölge                                                                           Parametre öğrenmez, yalnız geçmişi taşır; doğrulama/test başındaki gecikme önceki saatin gerçek değeridir (S7; OZ-14, BO-04) D-08, D-09, D-11, D-93
                           Takvim öznitelikleri ve ilçe/hizmet bölgesi one-hot                                                           önce                     Hayır                                                                   — (takvim; sabit bölge tablosu)                                                                                                                               Takvim t'de bilinir; kategori kümesi sabit tablodan gelir, veriden değil             D-10, D-11
                                 log1p(y) / expm1 ve negatif tahmini 0'a çekme                                       fark etmez (satır bazlı)                     Hayır                                                                                                 —                                                                                                                                                Her değer yalnız kendisiyle dönüştürülür; parametre yok                   D-21
                                                                 Zaman bölmesi                                                              —                         —                                                                                                 —                                                                                                                              Zamana göre: her katta eğitim sonu < doğrulama başı; test 25–31 Ocak (S2)             D-05, D-06
                                                            Sınıf sınırı Q0,75                                              sonra, kat içinde                      Evet                                                              Her katın eğitim dilimi, bölge bölge                                                                                                                                                           Sınır doğrulama ve testi görmez (S10; BO-05)            D-13, D-103
                                                   Taban ortalamaları B2a, B2b                                              sonra, kat içinde                      Evet                                                                           Her katın eğitim dilimi                                                                                                                                                       Testin ortalaması hesaplanmaz (S1; BO-11, BO-12)                   D-07
                                                       Z-skoru (kNN, kümeleme) sonra, kat içinde (kNN) · Adım 7, 8–24 Ocak, katsız (kümeleme)      Evet (ortalama, std) kNN: her katın eğitim diliminin model satırları · kümeleme: aktif bölgelerin 8–24 Ocak profilleri kNN: eğitimde fit, doğrulama/teste yalnız transform (S1; BO-07) · kümeleme: profiller test haftasını görmez ve küme etiketi tahmin modeline girmez, bu yüzden doğrulama günlerine de sızmaz (D-17, S8)             D-21, D-17
                                                 SMOTE (yoğun oran < 0,15 ise)                                              sonra, kat içinde           Evet (komşular)                                                                                Yalnız eğitim katı                                                                                                                                                                Doğrulama ve test asla dengelenmez (S5)            D-13, D-105
                                                                 Karar eşiği τ                                                          sonra                      Evet                                                                  5 CV katının doğrulama dilimleri                                                                                                                                                             Test görülmeden seçilir ve dondurulur (S6)            D-13, D-102
                                                                          Test                                                       en sonda                     Hayır                                                                                                 —                                                                                                                                                Bütün seçimler dondurulduktan sonra bir kez açılır (S6)                   D-94
```


## [3.12] Adım 3 → Adım 4–5 devir özeti

```text
CONFIG v1.2 · kayitlar_ham değişmedi ✔ · kesinti_saatleri = []
  temiz                shape=(2920936, 19) · sütunlar=['VendorID', 'tpep_pickup_datetime', 'tpep_dropoff_datetime', 'passenger_count', 'trip_distance', 'RatecodeID', 'store_and_fwd_flag', 'PULocationID', 'DOLocationID', 'payment_type', 'fare_amount', 'extra', 'mta_tax', 'tip_amount', 'tolls_amount', 'improvement_surcharge', 'total_amount', 'congestion_surcharge', 'Airport_fee']
  akis                 shape=(6, 4) · sütunlar=['filtre', 'islem', 'kayit', 'kalan_kayit']
  ham                  shape=(195672, 3) · sütunlar=['bolge', 'zaman', 'y']
  kesinti_inceleme     shape=(0, 3) · sütunlar=['toplam', 'gunun_saati_medyani', 'oran']
  eksik_karar_tablosu  shape=(12, 7) · sütunlar=['sutun', 'sayi', 'oran_%', 'kilik', 'karar', 'gerekce', 'eksiklik_turu']
  aykiri_karar         shape=(10, 4) · sütunlar=['islem', 'filtre', 'kayit', 'neden']
  caa_tablosu          shape=(4, 4) · sütunlar=['hucre', 'ust_sinir_ustu', 'ustu_payi_%', 'katman_icindeki_orani_%']
  surum_karsilastirma  shape=(3, 8) · sütunlar=['surum', 'cikarilan_kayit', 'toplam_binis', 'fark_adet', 'fark_%', 'y_degisen_hucre', 'ort_mutlak_fark_tum_hucreler', 'ort_mutlak_fark_degisen_hucrelerde']
  bolme_plani          shape=(21, 6) · sütunlar=['kat', 'kume', 'baslangic', 'bitis', 'saat', 'gun']
  sizinti_sirasi       shape=(20, 6) · sütunlar=['islem', 'bolmeye_gore', 'ogreniyor_mu', 'neyden_ogreniyor', 'neden_sizinti_yok', 'karar']
  ham_surum: [('ana', (195672, 3)), ('sifir_mesafesiz', (195672, 3)), ('negatifsiz', (195672, 3))] · dusuk_hacim: 72 · aktif_bolgeler: 191 · hacim_katmani: {'orta': 181, 'dusuk': 72, 'ilk10': 10}
```
