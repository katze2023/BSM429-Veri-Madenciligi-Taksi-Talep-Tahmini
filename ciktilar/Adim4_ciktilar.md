# Adım 4 · Colab çıktıları (gerçek veri, Ocak 2024)

Kaynak: `k1_ana_defter_v7.ipynb` (config_denetim v1.2 [1]–[3] + Adım 2 v1.3 + Adım 3 v1.3 + Adım 4 v1.3), Colab'da temiz oturumda baştan sona çalıştırıldı (10 Aralık 2026). 39 kod hücresinin hepsi sırayla ve hatasız çalıştı. Bu dosya yalnız Adım 4 hücrelerinin (4.0–4.5, 4.3b dahil) çıktılarıdır.

## [4.0] Hazırlık: Adım 3 nesneleri, CONFIG v1.2 doğrulaması ve ADIM4_YEREL

```text
CONFIG v1.2 ✔ · Adım 3 nesneleri doğrulandı ✔ · ham=(195672, 3) · temiz=(2920936, 19) · bolge_tablosu=(263, 3) · kesinti_saatleri=0
```

## [4.1] Olgu tablosu: bolge × zaman tanesinde binis_sayisi ve toplam_mesafe

```text
Olgu tablosu hazır ✔ (betimsel; hiçbir ayara aktarılmaz, D-93) · shape=(195672, 4) · sütunlar=['bolge', 'zaman', 'binis_sayisi', 'toplam_mesafe']
  Σbinis_sayisi = 2,920,936 (= ham Σy = len(temiz)) · Σtoplam_mesafe = 9,430,276.24 mil
  Mesafe toplamından hariç tutulanlar: >100 mil = 55 kayıt (binişte korundu, D-25) · eksik mesafe = 0 kayıt
  Atlanan (kesinti / NaN) hücre sayısı: 0 (kesinti saati: 0; D-02, D-100)
```

## [4.2a] dim_bolge: bolge, bolge_adi, bolge_etiketi, ilce, hizmet_bolgesi, hacim_katmani

```text
dim_bolge hazır ✔ · shape=(263, 6) · sütunlar=['bolge', 'bolge_adi', 'bolge_etiketi', 'ilce', 'hizmet_bolgesi', 'hacim_katmani'] · hacim_katmani={'ilk10': 10, 'orta': 181, 'dusuk': 72}
  Aynı adı taşıyan bölge: 5 · Power BI hiyerarşilerinde tekil 'bolge_etiketi' kullanılır (ör. '001 · Newark Airport')
```

## [4.2b] dim_zaman: zaman, tarih, saat, haftanin_gunu, gun_adi, hafta,

```text
dim_zaman hazır ✔ (betimsel; hiçbir ayara aktarılmaz, D-93) · shape=(744, 9) · sütunlar=['zaman', 'tarih', 'saat', 'haftanin_gunu', 'gun_adi', 'hafta', 'hafta_sonu', 'tatil', 'donem']
  Dönem saat dağılımı: {'Isınma': 168, 'Eğitim + Doğrulama': 408, 'Test': 168} · tatil saati: 48
```

## [4.2c] ayarlar (tek satırlı, ilişkisiz) ve yıldız şeması bütünlük denetimi

```text
ayarlar hazır ✔ · shape=(1, 2) · değerler={'seyrek_hucre_ust': 2, 'CONFIG_SURUM': 'v1.2'}
Yıldız şeması bütünlüğü ✔ · olgu=(195672, 4) · dim_bolge=(263, 6) · dim_zaman=(744, 9) · ayarlar=(1, 2)
```

## [4.3] Beş OLAP işlemi: Roll-up, Drill-down, Slice, Dice, Pivot

```text
── 1) ROLL-UP · İlçe düzeyinde toplam biniş ve mesafe (Betimseldir; hiçbir ayara aktarılmaz, D-93) ──
            ilce  binis_sayisi  toplam_mesafe  ort_mesafe_mil  binis_payi_%
0      Manhattan     2621340.0     5950192.88           2.270         89.74
1         Queens      267379.0     3297160.63          12.331          9.15
2       Brooklyn       25007.0      137478.26           5.498          0.86
3          Bronx        6857.0       44672.16           6.515          0.23
4            EWR         284.0         299.94           1.056          0.01
5  Staten Island          69.0         472.37           6.846          0.00

── 2) DRILL-DOWN · Seçilen gün: 2024-01-17 (D-109) ──
    saat  binis_sayisi  toplam_mesafe  ort_mesafe_mil
0      0        1473.0       10156.92           6.895
1      1         698.0        4871.81           6.980
2      2         354.0        2053.13           5.800
3      3         232.0        1304.13           5.621
4      4         264.0        1922.76           7.283
5      5         739.0        4273.33           5.783
6      6        1841.0        7289.25           3.959
7      7        4139.0       12980.90           3.136
8      8        5888.0       16129.21           2.739
9      9        5710.0       15870.12           2.779
10    10        5290.0       15420.84           2.915
11    11        5569.0       14590.32           2.620
12    12        5765.0       16353.15           2.837
13    13        5654.0       16829.72           2.977
14    14        6200.0       19763.24           3.188
15    15        6855.0       19776.58           2.885
16    16        6840.0       20219.73           2.956
17    17        8111.0       21744.86           2.681
18    18        9024.0       22441.21           2.487
19    19        7119.0       18765.44           2.636
20    20        6338.0       20110.98           3.173
21    21        6608.0       19358.59           2.930
22    22        5276.0       16974.17           3.217
23    23        2741.0       11073.35           4.040

── 3) SLICE · Yalnızca test haftası (Betimseldir; hiçbir ayara aktarılmaz, D-93) ──
            ilce  binis_sayisi  toplam_mesafe  ort_mesafe_mil  binis_payi_%
0      Manhattan      634636.0     1432945.50           2.258         91.02
1         Queens       55157.0      667701.50          12.105          7.91
2       Brooklyn        5845.0       32367.61           5.538          0.84
3          Bronx        1572.0       10451.16           6.648          0.23
4            EWR          44.0          19.10           0.434          0.01
5  Staten Island          17.0          55.30           3.253          0.00
                                          kapsam  binis_sayisi  toplam_mesafe  \
0  Şehir toplamı (Test: 2024-01-25 – 2024-01-31)      697271.0     2143540.17   

   ort_mesafe_mil  
0           3.074

── 4) DICE · Manhattan × akşam saatleri 16–20 dahil (D-110 · Betimseldir; hiçbir ayara aktarılmaz, D-93) ──
        ilce  saat  binis_sayisi  toplam_mesafe  ort_mesafe_mil
0  Manhattan    16      166647.0      369666.43           2.218
1  Manhattan    17      184971.0      382412.92           2.067
2  Manhattan    18      192524.0      386596.68           2.008
3  Manhattan    19      162787.0      332787.46           2.044
4  Manhattan    20      140492.0      307204.80           2.187
                           kapsam  binis_sayisi  toplam_mesafe  ort_mesafe_mil
0  Manhattan × saat 16–20 (dahil)      847421.0     1778668.29           2.099
  Not (D-23, D-113): Power BI'da [Biniş (gösterim)] 1–2 değerini her düzeyde gizler, 0'ı gösterir. Bu dilimin bölge × saat ayrıntısında 581 hücre gizlenir; görseldeki ilçe × saat hücrelerinde gizlenen: 0.

── 5) PIVOT · İlçe × haftanın günü (0–6 sırası · Betimseldir; hiçbir ayara aktarılmaz, D-93) ──
Toplam biniş:
haftanin_gunu  Pazartesi      Salı  Çarşamba  Perşembe      Cuma  Cumartesi  \
ilce                                                                          
Manhattan       347864.0  409161.0  440084.0  382470.0  364841.0   383237.0   
Queens           48345.0   42797.0   42665.0   35490.0   33167.0    28199.0   
Brooklyn          4463.0    3938.0    4071.0    3456.0    3489.0     2750.0   
Bronx             1128.0    1121.0    1225.0    1019.0    1019.0      684.0   
EWR                 55.0      43.0      44.0      35.0      39.0       26.0   
Staten Island       18.0       9.0      12.0       6.0       7.0        7.0   

haftanin_gunu     Pazar  
ilce                     
Manhattan      293683.0  
Queens          36716.0  
Brooklyn         2840.0  
Bronx             661.0  
EWR                42.0  
Staten Island      10.0
Gün adının ayda kaç kez geçtiği (toplamı karşılaştırmadan önce bakın):
haftanin_gunu  Pazartesi  Salı  Çarşamba  Perşembe  Cuma  Cumartesi  Pazar
gun_sayisi             5     5         5         4     4          4      4
Günlük ortalama biniş = toplam ÷ gün sayısı (Power BI: [Günlük ortalama biniş]):
haftanin_gunu  Pazartesi     Salı  Çarşamba  Perşembe     Cuma  Cumartesi  \
ilce                                                                        
Manhattan        69572.8  81832.2   88016.8   95617.5  91210.2    95809.2   
Queens            9669.0   8559.4    8533.0    8872.5   8291.8     7049.8   
Brooklyn           892.6    787.6     814.2     864.0    872.2      687.5   
Bronx              225.6    224.2     245.0     254.8    254.8      171.0   
EWR                 11.0      8.6       8.8       8.8      9.8        6.5   
Staten Island        3.6      1.8       2.4       1.5      1.8        1.8   

haftanin_gunu    Pazar  
ilce                    
Manhattan      73420.8  
Queens          9179.0  
Brooklyn         710.0  
Bronx            165.2  
EWR               10.5  
Staten Island      2.5
```

## [4.3b] Rapor notu ve Power BI kontrol listesindeki ek sayılar · betimsel; hiçbir ayara aktarılmaz (D-93)

```text
bölge × saat hücresi: 1–2 binişli = 31,578 · 0 = 119,482 · toplam = 195,672
bölge × gün hücresi: 1–2 binişli = 983
ay toplamı 1–2 olan bölge = 14 · binişsiz bölge = 5
2024-01-17 bölge × saat: boş (gizli) = 1,040 · 0 = 3,801 · 3 ve üstü = 1,471
tek gizli hücreli satır (N) = 15 · tek gizli hücreli sütun (M) = 0 · birden çok gizli hücreli satır = 166 · satır toplamı da gizli bölge = 30
İlçe × hizmet bölgesi · biniş:
                              binis_sayisi
ilce          hizmet_bolgesi              
Bronx         Boro Zone             6857.0
Brooklyn      Boro Zone            25007.0
EWR           EWR                    284.0
Manhattan     Boro Zone            54516.0
              Yellow Zone        2566824.0
Queens        Airports            230267.0
              Boro Zone            37112.0
Staten Island Boro Zone               69.0
İlçe × hizmet bölgesi · bölge sayısı:
                              bolge_sayisi
ilce          hizmet_bolgesi              
Bronx         Boro Zone                 43
Brooklyn      Boro Zone                 61
EWR           EWR                        1
Manhattan     Boro Zone                 14
              Yellow Zone               55
Queens        Airports                   2
              Boro Zone                 67
Staten Island Boro Zone                 20
En yoğun 5 bölge (ay toplamı):
                             binis_sayisi
bolge_etiketi                            
161 · Midtown Center             142010.0
132 · JFK Airport                141638.0
237 · Upper East Side South      141426.0
236 · Upper East Side North      135510.0
162 · Midtown East               105641.0
günlük biniş: en düşük 2024-01-07 66,386 · en yüksek 2024-01-27 108,837 · 2024-01-01 79,566
saat × gün günlük ortalaması: en yüksek Perşembe 18:00 = 8,367.0 · en düşük Salı 03:00 = 184.4
```

## [4.4] CSV ve ZIP dışa aktarımı + dosya bütünlük doğrulaması (D-16, D-22, D-95)

```text
CSV ve ZIP dışa aktarımı tamamlandı · klasör='powerbi_csv' · arşiv='k1_powerbi_csv.zip'
  fact_saatlik_talep.csv   (olgu     ) · shape=(195672, 4) · sütunlar=['bolge', 'zaman', 'binis_sayisi', 'toplam_mesafe']
  dim_bolge.csv            (dim_bolge) · shape=(263, 6) · sütunlar=['bolge', 'bolge_adi', 'bolge_etiketi', 'ilce', 'hizmet_bolgesi', 'hacim_katmani']
  dim_zaman.csv            (dim_zaman) · shape=(744, 9) · sütunlar=['zaman', 'tarih', 'saat', 'haftanin_gunu', 'gun_adi', 'hafta', 'hafta_sonu', 'tatil', 'donem']
  ayarlar.csv              (ayarlar  ) · shape=(1, 2) · sütunlar=['seyrek_hucre_ust', 'CONFIG_SURUM']
  Diskten geri okuma ✔ · olgu dosyasındaki Σbinis_sayisi ve Σtoplam_mesafe bellektekiyle aynı; biniş tam sayı
Power BI yerel ayar notu: CSV'de ondalık ayırıcı '.'. Türkçe yerel ayarlı Power BI'da veriyi almadan önce Dosya → Seçenekler ve ayarlar → Seçenekler → GEÇERLİ DOSYA → Bölgesel ayarlar → İçeri aktarma yerel ayarı = İngilizce (Amerika Birleşik Devletleri) seçin (File → Options and settings → Options → CURRENT FILE → Regional Settings → Locale for import = English (United States)).
```

## [4.5] Adım 4 → Power BI ve Adım 5–8 devir özeti (çalıştırıldığında 9 satır üretir)

```text
CONFIG v1.2 · Adım 4 (OLAP / Power BI v1) devir özeti · ZIP: k1_powerbi_csv.zip
  olgu      shape=(195672, 4) · sütunlar=['bolge', 'zaman', 'binis_sayisi', 'toplam_mesafe'] · dosya=fact_saatlik_talep.csv
  dim_bolge shape=(263, 6) · sütunlar=['bolge', 'bolge_adi', 'bolge_etiketi', 'ilce', 'hizmet_bolgesi', 'hacim_katmani'] · dosya=dim_bolge.csv
  dim_zaman shape=(744, 9) · sütunlar=['zaman', 'tarih', 'saat', 'haftanin_gunu', 'gun_adi', 'hafta', 'hafta_sonu', 'tatil', 'donem'] · dosya=dim_zaman.csv
  ayarlar   shape=(1, 2) · sütunlar=['seyrek_hucre_ust', 'CONFIG_SURUM'] · dosya=ayarlar.csv
  ADIM4_YEREL (CONFIG v1.3'e taşınacak, 13 alan): ['cikti_klasoru', 'zip_dosyasi', 'csv_dosyalari', 'gun_adlari_tr', 'donem_etiketleri', 'dim_bolge_sutunlari', 'dim_zaman_sutunlari', 'drill_down_gunu', 'dice_ilce', 'ayarlar_sutunlari', 'bolge_etiketi_bicimi', 'csv_bicimi', 'dice_aksam_saatleri']
  dim_bolge küme notu (D-17): küme sütunu bu adımda eklenmedi; Adım 7'de aktif bölgelere eklenecek, düşük hacimliler 'kümelenmedi' olacak.
  Şema genişleme (D-22, Adım 6–8): test_tahminleri (bolge, zaman) → dim_bolge ve dim_zaman'a *:1; saatlik anomali (zaman) → dim_zaman'a *:1.
  Günlük anomali tablosu dim_zaman[tarih]'e bağlanamaz (her tarih 24 kez geçer, tekil değil); gerekirse ayrı, tekil bir tarih boyutu eklenir.
```
