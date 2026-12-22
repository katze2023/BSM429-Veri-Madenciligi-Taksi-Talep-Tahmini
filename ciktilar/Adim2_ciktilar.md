# Adım 2 · Colab çıktıları (temiz oturum, gerçek veri)

Kaynak: k1_ana_defter_v7.ipynb, Colab'da “Tümünü çalıştır” ile baştan sona çalıştırıldı (10 Aralık 2026; defter v7 = config_denetim v1.2'nin [1]–[3] hücreleri + Adım 2 kodu v1.3 + Adım 3 kodu v1.3 + Adım 4 kodu v1.3). Kod hücreleri hatasız. Bu dosya yalnız Adım 2 hücrelerinin (A2-1–A2-13) çıktılarıdır. Kod ayrı dosyada: Adim2_veri_anlayisi_v1.3.py. Görseller Adim2_gorseller.zip içinde (G1–G7); aşağıdaki [Görsel: …] satırları o dosya adlarını gösterir.

## [A2-1] Kütüphaneler, dosya indirme ve ham veriyi yükleme

```text
İndiriliyor: https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-01.parquet
İndiriliyor: https://d37ci6vzurychx.cloudfront.net/misc/taxi_zone_lookup.csv

CONFIG sürümü          : v1.2
Ham kayıt boyutu       : 2,964,624 satır × 19 sütun
Bellek kullanımı       : 511.1 MB
Biniş zaman aralığı    : 2002-12-31 22:59:39 → 2024-02-01 00:01:15
Lookup tablosu         : 265 satır × 4 sütun
Hazır bolge_tablosu    : 263 bölge (1–263 doğrulandı)
```


## [A2-2] Veri sözlüğü: 19 ham sütun + türetilmiş sure_dk + 4 lookup sütunu

```text
── Sözlükte tanımsız kod kontrolü (TLC 18 Mart 2025) ──
  VendorID            : gözlenen=[1, 2, 6] → tümü sözlükte tanımlı
  RatecodeID          : gözlenen=[1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 99.0] → tümü sözlükte tanımlı
  store_and_fwd_flag  : gözlenen=['N', 'Y'] → tümü sözlükte tanımlı
  payment_type        : gözlenen=[0, 1, 2, 3, 4] → tümü sözlükte tanımlı

── 1. Veri Sözlüğü (19 Ham Sütun + Türetilmiş sure_dk) ──
```

```text
                sutun                                                                                                                            ne_olcuyor          birim olcek_turu                                                                      eksik_isareti                                   modele_girer_mi                        verideki_deger_araligi
             VendorID                                  Kaydı üreten TPEP sağlayıcı kodu (sözlüğe göre: 1=Creative Mobile, 2=Curb Mobility, 6=Myle, 7=Helix) kod (birimsiz)    nominal                                                                    Boş/NaN yok (0)                          Hayır (kara liste, D-93)                            3 değer: [1, 2, 6]
 tpep_pickup_datetime                                                                    Taksimetrenin açıldığı biniş tarih ve saati (NY yerel saati, D-92)     tarih-saat     aralık                                                                    Boş/NaN yok (0) Hedef/anahtar kurar; ham hâli girmez (D-01, D-93)     2002-12-31 22:59:39 … 2024-02-01 00:01:15
tpep_dropoff_datetime                                                                          Taksimetrenin kapandığı iniş tarih ve saati (NY yerel saati)     tarih-saat     aralık                                                                    Boş/NaN yok (0)                          Hayır (kara liste, D-93)     2002-12-31 23:05:41 … 2024-02-02 13:56:52
      passenger_count                                                                               Araçtaki yolcu sayısı (sürücü tarafından girilen sayım)           kişi       oran                                 Boş/NaN (140,162) · 0 = gizli eksik (31,465, D-20)                          Hayır (kara liste, D-93)                                  [0.00, 9.00]
        trip_distance                                                                                            Taksimetrenin bildirdiği yolculuk mesafesi            mil       oran                                                                    Boş/NaN yok (0)                          Hayır (kara liste, D-93)                             [0.00, 312722.30]
           RatecodeID Yolculuk sonundaki tarife kodu (sözlüğe göre: 1=Standart, 2=JFK, 3=Newark, 4=Nassau/Westchester, 5=Pazarlık, 6=Grup, 99=Null/unknown) kod (birimsiz)    nominal                                 Boş/NaN (140,162) · 99 = yer tutucu (28,663, D-20)                          Hayır (kara liste, D-93) 7 değer: [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 99.0]
   store_and_fwd_flag                            Bağlantı yokken kaydın araç belleğinde tutulup sonradan gönderilme bayrağı (sözlüğe göre: Y=evet, N=hayır)   ikili bayrak    nominal                                                                  Boş/NaN (140,162)                          Hayır (kara liste, D-93)                           2 değer: ['N', 'Y']
         PULocationID                                         Taksimetrenin açıldığı TLC taksi bölgesi kimliği (1–263 geçerli; 264/265 bilinmeyen/NYC dışı)     bölge kodu    nominal                    Boş/NaN yok · [264, 265] = bilinmeyen / NYC dışı (12,018, D-03) Hedef/anahtar kurar; ham hâli girmez (D-01, D-93)                     260 benzersiz kod (1–265)
         DOLocationID                                                                             Taksimetrenin kapandığı TLC taksi bölgesi kimliği (1–265)     bölge kodu    nominal                    Boş/NaN yok · [264, 265] = bilinmeyen / NYC dışı (28,083, D-03)                          Hayır (kara liste, D-93)                     261 benzersiz kod (1–265)
         payment_type              Ödeme yöntemi kodu (sözlüğe göre: 0=Flex Fare trip, 1=Kredi kartı, 2=Nakit, 3=Ücretsiz, 4=İtiraz, 5=Bilinmeyen, 6=İptal) kod (birimsiz)    nominal Boş/NaN yok · 0 = Flex Fare (140,162); boş blokla örtüşmesi A2-8'de ölçülür (D-20)                          Hayır (kara liste, D-93)                      5 değer: [0, 1, 2, 3, 4]
          fare_amount                                                                          Taksimetrenin zaman ve mesafeye göre hesapladığı temel ücret ABD doları ($)       oran                                                                    Boş/NaN yok (0)                          Hayır (kara liste, D-93)                            [-899.00, 5000.00]
                extra                                                                             Çeşitli ek ücretler ve sürşarjlar (yoğun saat / gece eki) ABD doları ($)       oran                                                                    Boş/NaN yok (0)                          Hayır (kara liste, D-93)                                [-7.50, 14.25]
              mta_tax                                                                                     Tarife koduna göre otomatik uygulanan MTA vergisi ABD doları ($)       oran                                                                    Boş/NaN yok (0)                          Hayır (kara liste, D-93)                                 [-0.50, 4.00]
           tip_amount                                       Bahşiş tutarı (sözlüğe göre kredi kartı bahşişleri otomatik girer, nakit bahşiş dahil değildir) ABD doları ($)       oran                                                                    Boş/NaN yok (0)                          Hayır (kara liste, D-93)                              [-80.00, 428.00]
         tolls_amount                                                                                Yolculukta ödenen köprü/otoyol geçiş ücretleri toplamı ABD doları ($)       oran                                                                    Boş/NaN yok (0)                          Hayır (kara liste, D-93)                              [-80.00, 115.92]
improvement_surcharge                                                                                 Taksimetre açılışında uygulanan iyileştirme ek ücreti ABD doları ($)       oran                                                                    Boş/NaN yok (0)                          Hayır (kara liste, D-93)                                 [-1.00, 1.00]
         total_amount                                                        Yolcudan tahsil edilen toplam tutar (sözlüğe göre nakit bahşiş dahil değildir) ABD doları ($)       oran                                                                    Boş/NaN yok (0)                          Hayır (kara liste, D-93)                            [-900.00, 5000.00]
 congestion_surcharge                                                                                     New York Eyaleti (NYS) trafik yoğunluğu ek ücreti ABD doları ($)       oran                                                                  Boş/NaN (140,162)                          Hayır (kara liste, D-93)                                 [-2.50, 2.50]
          Airport_fee                          Yalnız LaGuardia ve JFK binişlerinde alınan havalimanı ücreti (sözlükte 'airport_fee', veride 'Airport_fee') ABD doları ($)       oran                                                                  Boş/NaN (140,162)                          Hayır (kara liste, D-93)                                 [-1.75, 1.75]
 sure_dk (türetilmiş)                                                                 Yolculuk süresi = iniş − biniş (kayitlar_ham'a eklenmez, ayrı Series)         dakika       oran                                           Boş/NaN (0); ≤ 0 dk geçersiz aday (D-25)  Hayır (türetilmiş; iniş olay sonrası alan, D-93)                             [-13.57, 9455.40]
```

```text

── 2. Bölge Tablosu Sözlüğü (taxi_zone_lookup.csv) ──
```

```text
       sutun                                                                ne_olcuyor         birim olcek_turu                                                                           eksik_isareti                                                                   verideki_deger_araligi
  LocationID TLC taksi bölgesi tekil kimlik numarası (1–263 geçerli; 264–265 dışlanan)    bölge kodu    nominal                                                                             Boş/NaN (0)                                                                      265 benzersiz değer
     Borough             Bölgenin bağlı olduğu New York ilçesi (Manhattan, Queens vb.)      ilçe adı    nominal        Boş/NaN (1) · 264/265 satırlarındaki ham metin: {'264': 'Unknown', '265': 'N/A'} 7 değer: ['Bronx', 'Brooklyn', 'EWR', 'Manhattan', 'Queens', 'Staten Island', 'Unknown']
        Zone                Taksi bölgesinin mahalle/alan adı (görsellerde kullanılır)     bölge adı    nominal Boş/NaN (1) · 264/265 satırlarındaki ham metin: {'264': 'N/A', '265': 'Outside of NYC'}                                                                      261 benzersiz değer
service_zone                 TLC hizmet sınıfı (Yellow Zone, Boro Zone, Airports, EWR) hizmet sınıfı    nominal            Boş/NaN (2) · 264/265 satırlarındaki ham metin: {'264': 'N/A', '265': 'N/A'}                                 4 değer: ['Airports', 'Boro Zone', 'EWR', 'Yellow Zone']
```


## [A2-3] Ölçek türüne göre özet istatistikler, beş sayı özeti ve 1,5 × ÇAA taraması

```text
── Oran Sütunları ve sure_dk: Özet İstatistikler ve Beş Sayı Özeti ──
```

```text
                sutun    sayi  ortalama    std     Min    Q1  Medyan    Q3      Maks
      passenger_count 2824462      1.34   0.85    0.00  1.00    1.00  1.00      9.00
        trip_distance 2964624      3.65 225.46    0.00  1.00    1.68  3.11 312722.30
          fare_amount 2964624     18.18  18.95 -899.00  8.60   12.80 20.50   5000.00
                extra 2964624      1.45   1.80   -7.50  0.00    1.00  2.50     14.25
              mta_tax 2964624      0.48   0.12   -0.50  0.50    0.50  0.50      4.00
           tip_amount 2964624      3.34   3.90  -80.00  1.00    2.70  4.12    428.00
         tolls_amount 2964624      0.53   2.13  -80.00  0.00    0.00  0.00    115.92
improvement_surcharge 2964624      0.98   0.22   -1.00  1.00    1.00  1.00      1.00
         total_amount 2964624     26.80  23.39 -900.00 15.38   20.10 28.56   5000.00
 congestion_surcharge 2824462      2.26   0.82   -2.50  2.50    2.50  2.50      2.50
          Airport_fee 2824462      0.14   0.49   -1.75  0.00    0.00  0.00      1.75
              sure_dk 2964624     15.61  34.85  -13.57  7.15   11.63 18.68   9455.40
```

```text

── 1.5 × ÇAA Aykırı Değer Taraması (Hiçbir kayıt silinmez, D-19) ──
```

```text
                sutun    Q1    Q3   CAA  alt_sinir  ust_sinir  alt_disi  ust_disi  toplam_disi  disi_oran_%                                          not
      passenger_count  1.00  1.00  0.00       1.00       1.00     31465    604258       635723        22.51 ÇAA = 0: moddan farklı her değer işaretlenir
        trip_distance  1.00  3.11  2.11      -2.17       6.28         0    382745       382745        12.91                                             
          fare_amount  8.60 20.50 11.90      -9.25      38.35     21433    297368       318801        10.75                                             
                extra  0.00  2.50  2.50      -3.75       6.25      1692     45874        47566         1.60                                             
              mta_tax  0.50  0.50  0.00       0.50       0.50     64141         9        64150         2.16 ÇAA = 0: moddan farklı her değer işaretlenir
           tip_amount  1.00  4.12  3.12      -3.68       8.80        26    216730       216756         7.31                                             
         tolls_amount  0.00  0.00  0.00       0.00       0.00      2035    208780       210815         7.11 ÇAA = 0: moddan farklı her değer işaretlenir
improvement_surcharge  1.00  1.00  0.00       1.00       1.00     36914         0        36914         1.25 ÇAA = 0: moddan farklı her değer işaretlenir
         total_amount 15.38 28.56 13.18      -4.39      48.33     35362    328259       363621        12.27                                             
 congestion_surcharge  2.50  2.50  0.00       2.50       2.50    246707         0       246707         8.73 ÇAA = 0: moddan farklı her değer işaretlenir
          Airport_fee  0.00  0.00  0.00       0.00       0.00      4921    232752       237673         8.41 ÇAA = 0: moddan farklı her değer işaretlenir
              sure_dk  7.15 18.68 11.53     -10.15      35.98         3    170760       170763         5.76                                             
```

```text
Not: ÇAA = 0 olan sütunlarda değerlerin çoğu tek bir değerde (ör. sabit ücret) toplanır; 1,5 × ÇAA kuralı bu sütunlarda moddan farklı her değeri 'aykırı' sayar, bu yüzden oranları ayrıca yorumlanmalıdır (H02, O10).

── Aralık (Tarih-Saat) Sütunları: Beş Sayı Özeti ──
                sutun    sayi                 Min                      Q1                  Medyan                      Q3                Maks
 tpep_pickup_datetime 2964624 2002-12-31 22:59:39 2024-01-09 15:59:19.750 2024-01-17 10:45:37.500 2024-01-24 18:23:52.250 2024-02-01 00:01:15
tpep_dropoff_datetime 2964624 2002-12-31 23:05:41 2024-01-09 16:16:23.000 2024-01-17 11:03:51.500 2024-01-24 18:40:29.000 2024-02-02 13:56:52

── Nominal Kod Sütunları: Sıklık Tabloları (Ortalama alınmaz, H02) ──

[VendorID] (benzersiz: 3)
             sayi  oran_%                      sozluk_anlami
VendorID                                                    
2         2234632  75.377                 Curb Mobility, LLC
1          729732  24.615  Creative Mobile Technologies, LLC
6             260   0.009              Myle Technologies Inc

[RatecodeID] (benzersiz: 7)
               sayi  oran_%          sozluk_anlami
RatecodeID                                        
1.0         2663350  89.838          Standard rate
NaN          140162   4.728                Boş/NaN
2.0           98713   3.330                    JFK
99.0          28663   0.967           Null/unknown
5.0           19410   0.655        Negotiated fare
3.0            7954   0.268                 Newark
4.0            6365   0.215  Nassau or Westchester
6.0               7   0.000             Group ride

[store_and_fwd_flag] (benzersiz: 2)
                       sayi  oran_%                 sozluk_anlami
store_and_fwd_flag                                               
N                   2813126  94.890  not a store and forward trip
None                 140162   4.728                       Boş/NaN
Y                     11336   0.382        store and forward trip

[PULocationID] (benzersiz: 260, ilk 10 bölge)
                sayi  oran_%                     bolge_adi
PULocationID                                              
132           145240   4.899                   JFK Airport
161           143471   4.839                Midtown Center
237           142708   4.814         Upper East Side South
236           136465   4.603         Upper East Side North
162           106717   3.600                  Midtown East
230           106324   3.586     Times Sq/Theatre District
186           104523   3.526  Penn Station/Madison Sq West
142           104080   3.511           Lincoln Square East
138            89533   3.020             LaGuardia Airport
239            88474   2.984         Upper West Side South

[DOLocationID] (benzersiz: 261, ilk 10 bölge)
                sayi  oran_%                  bolge_adi
DOLocationID                                           
236           142044   4.791      Upper East Side North
237           130249   4.393      Upper East Side South
161           111942   3.776             Midtown Center
230            90603   3.056  Times Sq/Theatre District
142            89673   3.025        Lincoln Square East
239            89105   3.006      Upper West Side South
170            86733   2.926                Murray Hill
162            85238   2.875               Midtown East
141            83562   2.819            Lenox Hill West
68             74517   2.514               East Chelsea

[payment_type] (benzersiz: 5)
                 sayi  oran_%   sozluk_anlami
payment_type                                 
1             2319046  78.224     Credit card
2              439191  14.814            Cash
0              140162   4.728  Flex Fare trip
4               46628   1.573         Dispute
3               19597   0.661       No charge
```


## [A2-4] Keşif amaçlı tam ızgara (ay içi + PU 1–263) · Görseller G1 ve G2

[Görsel: G1_saatlik_binis.png — ayrı dosya]

[Görsel: G2_gun_saat_isi_haritasi.png — ayrı dosya]


## [A2-5] Görsel G3 (Bölge yoğunlaşması) ve Görsel G6 (Tam ızgara dağılımı)

[Görsel: G3_bolge_yogunlasmasi.png — ayrı dosya]

[Görsel: G6_hucre_dagilimi.png — ayrı dosya]


## [A2-6] Görsel G4: Oran sütunları ve sure_dk kutu grafikleri (1,5 × ÇAA ile)

[Görsel: G4_kutu_grafikleri.png — ayrı dosya]


## [A2-7] Spearman ve Pearson korelasyon matrisleri · Görsel G5

```text
── |r| ≥ 0.95 Olan Sütun Çiftleri (Bilgi amaçlı; ham sütunlar kara listededir, D-93) ──
     tur     sutun_1      sutun_2  korelasyon
 pearson fare_amount total_amount      0.9788
spearman fare_amount total_amount      0.9644

── Spearman ve Pearson Farkının En Büyük Olduğu İlk 5 Çift (H02 · O7) ──
      sutun_1      sutun_2  pearson  spearman  mutlak_fark
trip_distance  fare_amount   0.0161    0.8648       0.8487
trip_distance      sure_dk   0.0054    0.8422       0.8368
trip_distance total_amount   0.0163    0.8453       0.8291
  fare_amount      sure_dk   0.2474    0.9112       0.6638
 total_amount      sure_dk   0.2437    0.8800       0.6363
```

[Görsel: G5_spearman.png — ayrı dosya]

```text

── G7 · trip_distance – fare_amount: 1.5 × ÇAA sınırları içinde n=2,544,130 (tüm değerlerin %85.8) ──
  pearson  : tüm değerler 0.016 → sınırlar içi 0.845
  spearman : tüm değerler 0.865 → sınırlar içi 0.864
```

[Görsel: G7_mesafe_ucret_sacilimi.png — ayrı dosya]


## [A2-8] Eksik değer envanteri ve D-20 ölçümleri (yalnız ölçüm; NaN yazılmaz)

```text
── Eksik Değer Envanteri (Adım 3 bu tabloya karar ve gerekçe ekleyecek, D-20) ──
```

```text
               sutun   sayi  oran_%               kilik
     passenger_count 140162   4.728           boş (NaN)
          RatecodeID 140162   4.728           boş (NaN)
  store_and_fwd_flag 140162   4.728           boş (NaN)
congestion_surcharge 140162   4.728           boş (NaN)
         Airport_fee 140162   4.728           boş (NaN)
     passenger_count  31465   1.061 sıfır (gizli eksik)
          RatecodeID  28663   0.967  nöbetçi değer (99)
```

```text

── D-20 Örtüşme Ölçümleri ──
NaN bulunan sütun sayısı                        : 5 (['passenger_count', 'RatecodeID', 'store_and_fwd_flag', 'congestion_surcharge', 'Airport_fee'])
En az bir sütunda NaN olan satır                : 140,162
Bütün NaN sütunlarında birden NaN olan satır    : 140,162
Eksikler tüm sütunlarda birebir aynı satır mı?  : True
payment_type == 0 olan satır sayısı          : 140,162
Eksik satırların kaçında payment_type == 0    : 140,162 / 140,162 (%100.00)
payment_type == 0 satırlarının kaçı eksik    : 140,162 / 140,162 (%100.00)
İki küme birebir özdeş mi?                      : True

── Eksik Blok ve payment_type == 0 Sağlayıcı (VendorID) Dağılımı ──
          toplam_kayit  nan_blogu_kayit  odeme_0_kayit  nan_orani_%
VendorID                                                           
1               729732            48455          48455         6.64
2              2234632            91447          91447         4.09
6                  260              260            260       100.00
```


## [A2-9] Negatif tutarlı kayıt incelemesi (ay içi kayıtlar; yalnız ölçüm)

```text
── Negatif Tutarlı Kayıtlar Özeti (Ay İçi · Ön Filtresiz Ham Sayılar) ──
```

```text
                                          olcu  kayit_sayisi
Toplam negatif kayıt (fare < 0 veya total < 0)         37567
                               fare_amount < 0         37447
                              total_amount < 0         35503
                Negatif kayıtlarda süre ≤ 0 dk             4
            Negatif kayıtlarda mesafe == 0 mil          3423
         Negatif kayıtlarda tam mükerrer satır             0
Pozitif eşi olan (5 alanlık anahtar, assert ✔)         31100
         → Tam iptal (|neg_total| ≈ poz_total)         30671
→ Kısmi düzeltme (tutarı farklı — DÖ-2 etkisi)           429
           Pozitif eşi olmayan (eşsiz negatif)          6467
```

```text

── Negatif Kayıtların VendorID × payment_type Dağılımı ──
payment_type     0   1     2     3      4    All
VendorID                                        
2             2066  29  8326  5740  21406  37567
All           2066  29  8326  5740  21406  37567

── Negatif Kayıtlarda Ücret Bileşenleri Özeti (Min / Medyan / Maks) ──
                         count     min  median     max
fare_amount            37567.0 -899.00   -10.7    0.00
extra                  37567.0   -7.50     0.0    2.50
mta_tax                37567.0   -0.50    -0.5    0.50
tip_amount             37567.0  -80.00     0.0  141.49
tolls_amount           37567.0  -80.00     0.0   20.94
improvement_surcharge  37567.0   -1.00    -1.0    1.00
congestion_surcharge   35501.0   -2.50    -2.5    0.00
Airport_fee            35501.0   -1.75     0.0    0.00
total_amount           37567.0 -900.00   -15.1   11.84

Not: Yukarıdaki sayılar ham ay içi kayıtlardandır; resmî (a)/(b)/(c) sayıları Adım 3'te D-104 sırasıyla (ay dışı → 264/265 → süre ≤ 0 sonrası) hesaplanır ve biraz farklı olabilir.
```


## [A2-10] Altı veri kalitesi boyutu ölçümleri (H02 adlarıyla)

```text
── Tutarlılık ayrıntısı: bileşen toplamı − total_amount ──
tutarsız    False    True      All
VendorID                          
1           49797  631480   681277
2         2138750    4435  2143185
All       2188547  635915  2824462
En sık 10 fark ($, işaretli; + = bileşen toplamı büyük): {2.5: 591045, 4.25: 22451, 1.75: 18149, -2.5: 4244, -1.95: 23, 1.0: 2, 0.3: 1}
Yarım sentten küçük fark (yuvarlama düzeyi): 0

── Altı Veri Kalitesi Boyutu (H02 · Tek Cümlelik Özet) ──
- Doğruluk: Ay içi kayıtlarda 37,567 negatif tutarlı (ay dışında ayrıca 1), 870 süresi ≤ 0 dk, 60,371 mesafesi ≤ 0 mil, 59 kayıtta > 100 mil ve 1,983 kayıtta > 180 dk değer saptanmıştır.
- Bütünlük: Ham veride 5 sütundaki boş değerler aynı 140,162 satırda (bu satırlarda payment_type = 0 oranı %100.0); ayrıca 31,465 gizli eksik yolcu (passenger_count = 0), 28,663 yer tutucu tarife (RatecodeID = 99) ve Ocak 2024'te hiç binişi olmayan 5 geçerli bölge ([5, 99, 103, 104, 110]) bulunmaktadır.
- Tutarlılık: Ham veride iniş zamanı binişten önce olan 56 kayıt var; bileşeni boş olmayan 2,824,462 satırdan 635,915 tanesinde bileşen toplamı total_amount'u tutmuyor (oran %22.5; bu satırlarda VendorID 1 payı %99.3, en sık fark +2.50 $ (591,045 satır)); ay içinde beş alanlık anahtarla pozitif eşi bulunan 31,100 negatif kayıt gözlenmiştir.
- Güncellik: Veri yalnızca tek bir kış ayını (Ocak 2024) kapsar, 18 ay dışı biniş içerir (2002-12: 2, 2009-01: 3, 2023-12: 10, 2024-02: 3) ve kullanılan TLC veri sözlüğü (18 Mart 2025) veriden daha yenidir.
- İnanılırlık (kurumsal): Veri resmî NYC TLC kaynağından gelir ama kayıtları TPEP sağlayıcıları üretir; VendorID payları (%) bütün kayıtlarda {1: 24.615, 2: 75.377, 6: 0.009}, eksik blokta {1: 34.571, 2: 65.244, 6: 0.185}, ay içi negatif kayıtlarda {2: 100.0}.
- Yorumlanabilirlik (kurumsal): Resmî veri sözlüğü mevcuttur; ancak RatecodeID = 99 (28,663) ve veriden yeni 2025 sözlüğünde 'Flex Fare trip' olarak tanımlanan payment_type = 0 (140,162) kodları ile sözlükteki 'airport_fee' / verideki 'Airport_fee' ad farkı ek açıklama gerektirir.
```


## [A2-11] D-100 ön bakışı: şehir geneli binişin en küçük 5 saati

```text
── D-100 Ön Bakışı: Şehir Geneli En Küçük 5 Saat (1–263 Bölge · Ön Filtresiz) ──
         tarih_saat  sehir_geneli_binis
2024-01-30 03:00:00                 156
2024-01-09 03:00:00                 173
2024-01-23 03:00:00                 184
2024-01-22 03:00:00                 186
2024-01-31 03:00:00                 189

Biniş ≤ 0 olan saat sayısı: 0. Resmî kesinti listesi Adım 3'te temiz kayıtlarla çıkarılır; CONFIG değiştirilmedi.
```


## [A2-12] Profil kartıyla doğrulama tablosu (D-27 madde 7)

```text
── Profil Kartıyla Doğrulama (73 / 73 ✔) ──
```

```text
                                         olcu  profil_karti  bu_defter durum
                          Boyut: satır sayısı     2964624.0  2964624.0     ✔
                          Boyut: sütun sayısı          19.0       19.0     ✔
                           Tam mükerrer satır           0.0        0.0     ✔
                      Eksik sayısı · VendorID           0.0        0.0     ✔
          Eksik sayısı · tpep_pickup_datetime           0.0        0.0     ✔
         Eksik sayısı · tpep_dropoff_datetime           0.0        0.0     ✔
               Eksik sayısı · passenger_count      140162.0   140162.0     ✔
                 Eksik sayısı · trip_distance           0.0        0.0     ✔
                    Eksik sayısı · RatecodeID      140162.0   140162.0     ✔
            Eksik sayısı · store_and_fwd_flag      140162.0   140162.0     ✔
                  Eksik sayısı · PULocationID           0.0        0.0     ✔
                  Eksik sayısı · DOLocationID           0.0        0.0     ✔
                  Eksik sayısı · payment_type           0.0        0.0     ✔
                   Eksik sayısı · fare_amount           0.0        0.0     ✔
                         Eksik sayısı · extra           0.0        0.0     ✔
                       Eksik sayısı · mta_tax           0.0        0.0     ✔
                    Eksik sayısı · tip_amount           0.0        0.0     ✔
                  Eksik sayısı · tolls_amount           0.0        0.0     ✔
         Eksik sayısı · improvement_surcharge           0.0        0.0     ✔
                  Eksik sayısı · total_amount           0.0        0.0     ✔
          Eksik sayısı · congestion_surcharge      140162.0   140162.0     ✔
                   Eksik sayısı · Airport_fee      140162.0   140162.0     ✔
                                Ay dışı biniş          18.0       18.0     ✔
                             [264, 265] biniş       12018.0    12018.0     ✔
                              [264, 265] iniş       28083.0    28083.0     ✔
Ayda hiç binişi olmayan geçerli bölge (1–263)           5.0        5.0     ✔
                           Ay içi süre ≤ 0 dk         870.0      870.0     ✔
                         Ay içi süre > 180 dk        1983.0     1983.0     ✔
                     Ay içi trip_distance ≤ 0       60371.0    60371.0     ✔
               Ay içi trip_distance > 100 mil          59.0       59.0     ✔
                       Ay içi fare_amount < 0       37447.0    37447.0     ✔
                      Ay içi total_amount < 0       35503.0    35503.0     ✔
                     Ay içi total_amount == 0         416.0      416.0     ✔
          Ay içi passenger_count 0 veya eksik      171627.0   171627.0     ✔
                     Ay içi payment_type == 0      140162.0   140162.0     ✔
                     Ay içi payment_type == 1     2319036.0  2319036.0     ✔
                     Ay içi payment_type == 2      439185.0   439185.0     ✔
                     Ay içi payment_type == 3       19595.0    19595.0     ✔
                     Ay içi payment_type == 4       46628.0    46628.0     ✔
               1–263 tam ızgara biniş toplamı     2952588.0  2952588.0     ✔
             1–263 tam ızgara sıfır oranı (%)          61.1       61.1     ✔
        En yoğun 10 bölgenin payı (%, tüm ay)          39.5       39.5     ✔
                   Günlük toplam · 2024-01-01       80620.0    80620.0     ✔
                   Günlük toplam · 2024-01-02       75171.0    75171.0     ✔
                   Günlük toplam · 2024-01-03       82049.0    82049.0     ✔
                   Günlük toplam · 2024-01-04      102451.0   102451.0     ✔
                   Günlük toplam · 2024-01-05      102721.0   102721.0     ✔
                   Günlük toplam · 2024-01-06       96705.0    96705.0     ✔
                   Günlük toplam · 2024-01-07       67221.0    67221.0     ✔
                   Günlük toplam · 2024-01-08       79705.0    79705.0     ✔
                   Günlük toplam · 2024-01-09       93646.0    93646.0     ✔
                   Günlük toplam · 2024-01-10       94678.0    94678.0     ✔
                   Günlük toplam · 2024-01-11      104570.0   104570.0     ✔
                   Günlük toplam · 2024-01-12      103300.0   103300.0     ✔
                   Günlük toplam · 2024-01-13      104377.0   104377.0     ✔
                   Günlük toplam · 2024-01-14       94046.0    94046.0     ✔
                   Günlük toplam · 2024-01-15       76673.0    76673.0     ✔
                   Günlük toplam · 2024-01-16       92646.0    92646.0     ✔
                   Günlük toplam · 2024-01-17      109770.0   109770.0     ✔
                   Günlük toplam · 2024-01-18      109889.0   109889.0     ✔
                   Günlük toplam · 2024-01-19       95608.0    95608.0     ✔
                   Günlük toplam · 2024-01-20      108333.0   108333.0     ✔
                   Günlük toplam · 2024-01-21       84144.0    84144.0     ✔
                   Günlük toplam · 2024-01-22       85264.0    85264.0     ✔
                   Günlük toplam · 2024-01-23       99485.0    99485.0     ✔
                   Günlük toplam · 2024-01-24      104790.0   104790.0     ✔
                   Günlük toplam · 2024-01-25      109880.0   109880.0     ✔
                   Günlük toplam · 2024-01-26      105375.0   105375.0     ✔
                   Günlük toplam · 2024-01-27      110086.0   110086.0     ✔
                   Günlük toplam · 2024-01-28       92473.0    92473.0     ✔
                   Günlük toplam · 2024-01-29       84250.0    84250.0     ✔
                   Günlük toplam · 2024-01-30      100856.0   100856.0     ✔
                   Günlük toplam · 2024-01-31      101806.0   101806.0     ✔
```

```text

✔ Profil kartında karşılığı olan 73 ölçünün tümü birebir doğrulandı. Kartta karşılığı olmayan ölçüler (ÇAA sayıları, korelasyonlar, A2-9 eş dökümü, iniş < biniş, bileşen toplamı farkı, RatecodeID = 99) yalnız ham veriden hesaplandı; kartla doğrulanmadı.
```


## [A2-13] Devir özeti fonksiyonu (Adım 3'e devredilecek nesneler)

```text
CONFIG sürümü: v1.2 · kayitlar_ham değişmedi ✔ (sütunlar ve satır parmak izi aynı)
  kayitlar_ham     shape=(2964624, 19) · sütunlar=['VendorID', 'tpep_pickup_datetime', 'tpep_dropoff_datetime', 'passenger_count', 'trip_distance', 'RatecodeID', 'store_and_fwd_flag', 'PULocationID', 'DOLocationID', 'payment_type', 'fare_amount', 'extra', 'mta_tax', 'tip_amount', 'tolls_amount', 'improvement_surcharge', 'total_amount', 'congestion_surcharge', 'Airport_fee']
  lookup           shape=(265, 4) · sütunlar=['LocationID', 'Borough', 'Zone', 'service_zone']
  bolge_tablosu    shape=(263, 3) · sütunlar=['bolge', 'ilce', 'hizmet_bolgesi']
  kesif_izgarasi   shape=(195672, 3) · YALNIZ KARŞILAŞTIRMA: filtresiz keşif ızgarası, hedef (y) DEĞİLDİR; y Adım 3'te temiz kayıtlardan kurulur (D-01, D-25, D-104)
  sure_dk          shape=(2964624,) · dtype=float64 (ayrı Series)
```
