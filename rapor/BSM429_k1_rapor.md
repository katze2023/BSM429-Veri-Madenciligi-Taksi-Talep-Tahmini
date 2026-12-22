# BSM 429 Veri Madenciliği · Dönem Projesi Raporu (k1 · Saatlik Talep)

**Konu:** NYC Sarı Taksi, Ocak 2024, Bölge $\times$ Saat Biniş Talebi (263 Bölge $\times$ 744 Saat)  
**Grup:** Fatih Kaya (G231210072) · Abdullah Sait Avcı (G231210035)  
**Teslim:** 11 Aralık 2026 · Sakarya Üniversitesi, Bilgisayar Mühendisliği · BSM 429 Veri Madenciliği  
**Teslim paketi:** bu rapor (PDF) · Colab defteri `k1_ana_defter_v12.ipynb` ([Colab bağlantısı](https://colab.research.google.com/drive/1co1kGNr8oWkpULlq1xH1cKF_mj80_RO_); 11 Aralık 2026, 17:21'de temiz oturumda baştan sona çalıştırıldı) · Power BI raporu `k1_powerbi_v1.pbix` · sunum slaytları · ek: Karar Günlüğü v2.10

---

## 1 · İş problemi, başarı ölçütü ve kısıtlar


### 1.1 Karar

Filo operasyon merkezi, her saat başı ($t$ anında) bir sonraki saat ($t$–$t+1$) için New York'taki 263 taksi bölgesini tahmini talebe göre sıralama ve yoğunlaşacak bölgelere ek araç uyarısı üretme kararı vermektedir [H01-ders-notu · s.10–13; Yönerge · s.3–4] (D-26, D-90). $t$ anında yalnızca $t-1$ ve öncesi kesinleştiğinden karar anı saat başıdır; saatten 15 dakika önce karar verme alternatifi, tamamlanmamış saatin kayıtlarıyla veri sızıntısı (data leakage) riski doğuracağı için reddedilmiştir (D-90).

### 1.2 Başarı ölçütü

Her başarı iddiası tabana göre okunur ve ölçüt "hangi hata daha pahalı?" sorusundan çıkar [H01-ders-notu · s.10–14, s.25, s.28; H09-sunum · s.8]. Regresyonda (regression) zorunlu "geçen saatin talebi" (B1) [Yönerge · s.29] ile "ortalamayı tahmin et" [H09-sunum · s.57] ve diğer tabanlar; sınıflandırmada (classification) "hepsi çoğunluk" [H09-sunum · s.15], geçen saatin yoğunluk etiketini tekrarlayan kalıcılık tabanı [ders dışı terim; ilke: geçen saatin talebi, Yönerge · s.29] ve "hepsi yoğun" referansı aynı tabloda izlenir (D-07). Yoğun saati kaçırmanın —yanlış negatif (FN): yolcu ve gelir kaybı— gereksiz araç göndermekten —yanlış pozitif (FP)— daha pahalı olduğu iş varsayımıyla duyarlılığa (recall) ağırlık veren F2 ana sınıflandırma ölçütü seçilmiştir; hücrelerin %61,1'i sıfır olduğundan ortalama mutlak yüzde hata (MAPE) ve sınıflar dengesiz olduğundan tek başına doğruluk seçilmemiştir (D-15). Aşağıdaki eşikler 263 bölgenin tamamında, test haftasında (25–31 Ocak 2024) ölçülmek üzere model eğitilmeden önce dondurulmuştur; karar eşiği $\tau$ yalnız çapraz doğrulamada sabitlenir (D-26):

| Görev | Ölçüt | Taban / referans | Dondurulmuş başarı eşiği |
|---|---|---|---|
| Regresyon | MAE (biniş/saat) | B1 ("geçen saatin talebi") | Test MAE $\le 0,90 \times$ B1 MAE (en az %10 azalma) |
| Sınıflandırma | Duyarlılık (dondurulmuş $\tau$) | Sabit operasyonel eşik | Duyarlılık $\ge 0,80$ |
| Sınıflandırma | F2 (dondurulmuş $\tau$) | Kalıcılık tabanı | F2 $\ge$ Kalıcılık F2 $+ 0,05$ |

Test haftasındaki sayısal sonuçlar Bölüm 6'da raporlanmaktadır.

### 1.3 Kısıtlar

Kısıtlar çıktı biçimini belirler ve "kısıt yok" kabul edilmez [H01-ders-notu · s.10–13; Yönerge · s.4]. Dört temel kısıtımız vardır:

* **Tek ay kapsamı:** Veri yalnızca Ocak 2024'ü (263 bölge $\times$ 744 saat) kapsar; başka mevsimlere genellenemez [Yönerge · s.28].
* **Karşılanan talep:** Yalnızca gerçekleşen sarı taksi binişleri ölçülür; araç bulamayan yolcular veride görünmez.
* **Eksik dış etkenler:** Hava durumu, özel etkinlikler ve sahadaki mevcut araç sayısı veride bulunmaz.
* **Düşük hacimli bölgeler:** Yalnızca karşılanan talebe göre araç göndermek, binişi az bölgelere daha az araç gitmesine yol açan bölgesel hizmet eşitsizliği üretebilir [H01-ders-notu · s.12; Yönerge · s.29] (D-23, D-26).

### 1.4 Problem türü

Ham tabloda talep sütunu olmadığından hedefi bölge $\times$ saat geçerli biniş sayısı olarak türettik; yolcu sayısı (`passenger_count`) 140.162 boş ve 31.465 sıfır değer içerdiği ve tek araçtaki çoklu yolcuyu bağımsız araç talebinden ayırmadığı için seçilmedi [Yönerge · s.28–29] (D-01). Saatlik adet tahmini ("kaç biniş?") doğası gereği regresyondur [H01-ders-notu · s.8, s.24] ve bölge öncelik sıralamasını üretir; yönergenin 5. adımı için türetilen ikili yoğun saat sınıflandırması ise "bu bölge bu saat kendi olağan düzeyinin üstünde mi?" sorusuna ek araç uyarısı verir (D-13, D-26). Yalnız tek görevle ilerleme alternatifi hem yönergenin iki yönlü gereksinimini hem operasyonel uyarı ihtiyacını eksik bırakacağı için seçilmedi.

### 1.5 Kullanım biçimi

Ölçütler iş hedefinin yalnızca vekilidir ve nihai kararı insan verir [H01-ders-notu · s.3–4; H09-sunum · s.54–55]. Veri kısıtları ve bölgesel hizmet eşitsizliği riski nedeniyle model, tam otomatik yönlendirme yerine asgari hizmet tabanı gözetilen bir karar destek aracı olarak kullanılacaktır (D-23, D-26). B planı olarak, model test haftasında dondurulmuş eşikleri sağlayamazsa saatlik filo sıralamasında doğrudan B1 ("geçen saatin talebi") tabanına dönülür [H01-ders-notu · s.13].

### Bu bölümde neye güvenmiyoruz (Bölüm 1)

* **Başarı eşikleri grubun operasyonel varsayımıdır (D-24 m.15):** %10 MAE indirimi, 0,80 duyarlılık ve +0,05 F2 marjı dış bir sözleşmeden değil proje öncesi varsayımımızdan gelir; farklı eşikler farklı bir "başarılı" hükmü üretebilir.
* **Hata maliyet oranı sayısallaştırılmamıştır (D-15):** Yanlış negatifin yanlış pozitiften daha pahalı olduğu kabul edilse de kesin bir parasal oran verilmemiştir; F2 seçimi bu iş varsayımına dayanır.
* **Veri gerçek talebi ve dış etkenleri kapsamaz (D-23, D-26):** Yalnızca Ocak 2024'te karşılanan sarı taksi binişleri ölçüldüğünden, araç bulamayan yolcuların, hava koşullarının veya özel etkinliklerin belirleyici olduğu anlarda model çıktılarına tek başına güvenmiyoruz.

**Kaynak hücreler:** Bölüm 1 veriye geçilmeden önceki iş anlayışı adımı olduğundan Colab defterinde kod hücresi bulunmamaktadır (dayanak: Karar Günlüğü v2.10 — D-01, D-07, D-13, D-15, D-23, D-24 m.15, D-26, D-90).

---

## 2 · Veri anlayışı


### 2.1 Veri kümesi seçimi ve gerekçesi

Çalışmada New York City Taxi and Limousine Commission (NYC TLC) tarafından yayımlanan Ocak 2024 sarı taksi yolculuk kayıtlarını (`yellow_tripdata_2024-01.parquet`; 50,0 MB, 2.964.624 satır $\times$ 19 sütun, bellek 511,1 MB, 0 tam mükerrer satır) ve resmî bölge başvuru tablosunu (`taxi_zone_lookup.csv`; 265 satır $\times$ 4 sütun, 1–263 arası 263 geçerli taksi bölgesi) kullandık (D-27). Katalogdaki k1 varyantı bölge $\times$ saat kırılımında saatlik talep tahminini istediğinden ve ham tabloda her satır tek bir yolculuğu temsil ettiğinden, bu veri kümesi biniş zamanı ile biniş bölgesinden saatlik biniş sayısını türetmeye doğrudan uygundur [Yönerge · s.28–29; H04-ders-notu · s.12] (D-01, D-26). Yönergedeki boyut uyarısı doğrultusunda [Yönerge · s.28] tüm yılı indirme veya yalnızca tek bir bölgeyle sınırlı kalma alternatiflerini seçmedik; tek ay (Ocak 2024) 263 bölgenin tamamını ve 744 saati temsil ederken işlem yükünü yönetilebilir tutar (D-91). Bu bölümdeki 73 ölçünün tamamı bağımsız `VeriProfilKarti.txt` dosyasıyla 73/73 birebir doğrulanmıştır (D-27).

### 2.2 Veri sözlüğü

Bağlamı tanımlanmamış sütun veri sayılmadığından ve ölçek türünü bağlam belirlediğinden [H02-ders-notu · s.4, s.23; Yönerge · s.4, s.8], 19 ham sütun, yolculuk süresini ayrı bir seride izlemek için türetilen `sure_dk` (iniş $-$ biniş) ve 4 bölge tablosu sütunu için dört sorulu (ne ölçüyor, birimi, ölçek türü, eksik işareti) veri sözlüğünü hazırladık (D-27). Kod anlamları NYC TLC resmî veri sözlüğünden (18 Mart 2025) [ders dışı bilgi; kaynak: NYC TLC sözlüğü] doğrulandı ve veride gözlenen tüm kodların sözlükte tanımlı olduğu saptandı. Sayı kodlu nominal sütunları (`VendorID`, `RatecodeID`, `PULocationID`, `DOLocationID`, `payment_type`) `describe()` çıktısıyla sayısal özetleme alternatifini ölçek merdiveninde yukarı çıkma yasağı nedeniyle reddettik [H02-ders-notu · s.8–9, s.22–23]; bunları yalnızca sıklık ve mod ile özetledik. Yalnızca biniş zamanı ve biniş bölgesi hedefi kurar; diğer 17 ham sütun yolculuk sonrasında kesinleştiği için kara listededir (D-93).

**Tablo 2.1 · Veri sözlüğü (19 ham sütun, türetilmiş `sure_dk` ve 4 bölge tablosu sütunu)**

| Sütun | Ne ölçüyor | Birim | Ölçek türü | Eksik işareti (ham sayı) | Modele girer mi? |
|---|---|---|---|---|---|
| `VendorID` | TPEP veri sağlayıcı kodu (`1`, `2`, `6`) | kod | Nominal | Boş yok (0) | Hayır (kara liste) |
| `tpep_pickup_datetime` | Taksimetrenin açıldığı biniş zamanı (NY yerel saati, D-92) | tarih-saat | Aralık | Boş yok (0) | Hedef/anahtar kurar; hamı girmez |
| `tpep_dropoff_datetime` | Taksimetrenin kapandığı iniş zamanı (NY yerel saati) | tarih-saat | Aralık | Boş yok (0) | Hayır (kara liste) |
| `passenger_count` | Sürücünün girdiği araçtaki yolcu sayısı | kişi | Oran | Boş `NaN` (140.162) + `0` gizli eksik (31.465) | Hayır (kara liste) |
| `trip_distance` | Taksimetrenin bildirdiği yolculuk mesafesi | mil | Oran | Boş yok (0) | Hayır (kara liste) |
| `RatecodeID` | Yolculuk sonu tarife kodu (`1–6`, `99`) | kod | Nominal | Boş `NaN` (140.162) + `99` yer tutucu (28.663) | Hayır (kara liste) |
| `store_and_fwd_flag` | Bağlantı yokken bellekte tutma bayrağı (`Y`/`N`) | ikili bayrak | Nominal | Boş `NaN` (140.162) | Hayır (kara liste) |
| `PULocationID` | Biniş TLC taksi bölgesi (`1–263`; `264/265` dışlanır) | bölge kodu | Nominal | Boş yok (0) | Hedef/anahtar kurar; hamı girmez |
| `DOLocationID` | İniş TLC taksi bölgesi (`1–265`) | bölge kodu | Nominal | Boş yok (0) | Hayır (kara liste) |
| `payment_type` | Ödeme yöntemi kodu (`0`–`4`; `0`: Flex Fare trip) | kod | Nominal | Boş yok (0) | Hayır (kara liste) |
| `fare_amount` | Zaman ve mesafeye göre temel taksimetre ücreti | ABD doları (\$) | Oran | Boş yok (0) | Hayır (kara liste) |
| `extra` | Yoğun saat / gece ek ücretleri | ABD doları (\$) | Oran | Boş yok (0) | Hayır (kara liste) |
| `mta_tax` | Tarife koduna göre otomatik MTA vergisi | ABD doları (\$) | Oran | Boş yok (0) | Hayır (kara liste) |
| `tip_amount` | Kart bahşiş tutarı (nakit bahşiş hariç) | ABD doları (\$) | Oran | Boş yok (0) | Hayır (kara liste) |
| `tolls_amount` | Köprü ve otoyol geçiş ücretleri toplamı | ABD doları (\$) | Oran | Boş yok (0) | Hayır (kara liste) |
| `improvement_surcharge` | Açılışta uygulanan iyileştirme ek ücreti | ABD doları (\$) | Oran | Boş yok (0) | Hayır (kara liste) |
| `total_amount` | Tahsil edilen toplam tutar (nakit bahşiş hariç) | ABD doları (\$) | Oran | Boş yok (0) | Hayır (kara liste) |
| `congestion_surcharge` | NYS trafik yoğunluğu ek ücreti | ABD doları (\$) | Oran | Boş `NaN` (140.162) | Hayır (kara liste) |
| `Airport_fee` | JFK/LGA biniş havalimanı ücreti (sözlükte `airport_fee`) | ABD doları (\$) | Oran | Boş `NaN` (140.162) | Hayır (kara liste) |
| `sure_dk` *(türetilmiş)* | Yolculuk süresi (iniş $-$ biniş; ayrı seri) | dakika | Oran | Boş yok (0); $\le 0$ dk geçersiz aday | Hayır (olay sonrası) |
| `LocationID`, `Borough`, `Zone`, `service_zone` *(lookup)* | Bölge kimliği, ilçe, mahalle adı ve hizmet sınıfı | kod / metin | Nominal | `LocationID`: 0; `Borough`/`Zone`: 1'er; `service_zone`: 2 | `Borough` ve `service_zone` one-hot (1–263) |

### 2.3 Keşifçi veri analizi (EDA)

#### 2.3.1 Özet istatistikler, beş sayı özeti ve $1,5 \times \text{ÇAA}$ aykırı taraması

Oran ölçeğindeki 11 ham sütun ile `sure_dk` serisi sağa çarpık ve uç değerler içerdiğinden, ortalama yerine dayanıklı merkez ölçüsü olarak medyana odaklandık ve çarpık dağılımlarda varsayılan olan $1,5 \times \text{ÇAA}$ kuralıyla aday taraması yaptık [H02-ders-notu · s.14–15] (D-27). Yaklaşık simetrik dağılım varsayan $|z| > 3$ kuralını ana tarama olarak seçmedik; bu adımda hiçbir kayıt silinmedi (D-19).

**Tablo 2.2 · Oran sütunları ve `sure_dk` için özet istatistikler, beş sayı özeti ve $1,5 \times \text{ÇAA}$ taraması (ham veri)**

| Sütun | Ortalama | ss | Min | Q1 | Medyan | Q3 | Maks | $1,5 \times \text{ÇAA}$ alt / üst sınır | Sınır dışı (%) |
|---|---|---|---|---|---|---|---|---|---|
| `trip_distance` (mil) | 3,65 | 225,46 | 0,00 | 1,00 | 1,68 | 3,11 | 312.722,30 | $-2,17$ / 6,28 | %12,91 |
| `fare_amount` (\$) | 18,18 | 18,95 | $-899,00$ | 8,60 | 12,80 | 20,50 | 5.000,00 | $-9,25$ / 38,35 | %10,75 |
| `total_amount` (\$) | 26,80 | 23,39 | $-900,00$ | 15,38 | 20,10 | 28,56 | 5.000,00 | $-4,39$ / 48,33 | %12,27 |
| `tip_amount` (\$) | 3,34 | 3,90 | $-80,00$ | 1,00 | 2,70 | 4,12 | 428,00 | $-3,68$ / 8,80 | %7,31 |
| `extra` (\$) | 1,45 | 1,80 | $-7,50$ | 0,00 | 1,00 | 2,50 | 14,25 | $-3,75$ / 6,25 | %1,60 |
| `sure_dk` (dk) | 15,61 | 34,85 | $-13,57$ | 7,15 | 11,63 | 18,68 | 9.455,40 | $-10,15$ / 35,98 | %5,76 |
| `passenger_count` (kişi)* | 1,34 | 0,85 | 0,00 | 1,00 | 1,00 | 1,00 | 9,00 | 1,00 / 1,00 | %22,51* |
| `mta_tax` (\$)* | 0,48 | 0,12 | $-0,50$ | 0,50 | 0,50 | 0,50 | 4,00 | 0,50 / 0,50 | %2,16* |
| `tolls_amount` (\$)* | 0,53 | 2,13 | $-80,00$ | 0,00 | 0,00 | 0,00 | 115,92 | 0,00 / 0,00 | %7,11* |
| `improvement_surcharge` (\$)* | 0,98 | 0,22 | $-1,00$ | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 / 1,00 | %1,25* |
| `congestion_surcharge` (\$)* | 2,26 | 0,82 | $-2,50$ | 2,50 | 2,50 | 2,50 | 2,50 | 2,50 / 2,50 | %8,73* |
| `Airport_fee` (\$)* | 0,14 | 0,49 | $-1,75$ | 0,00 | 0,00 | 0,00 | 1,75 | 0,00 / 0,00 | %8,41* |

*\*Not: Yıldızlı altı sütunda $\text{ÇAA} = 0$ olduğundan $1,5 \times \text{ÇAA}$ kuralı moddan farklı her değeri işaretler (ör. `passenger_count`'ta 2–3 yolcu gerçekte aykırı değildir); bu oranlar tek başına hata göstergesi sayılmaz.*

Mesafe ve ücret sütunlarında 312.722,30 mil, 9.455,40 dakika (~6,6 gün) ve $-900,00$ $ gibi açıkça gerçek dışı uç değerler vardır. Aralık ölçeğindeki `tpep_pickup_datetime` 31 Aralık 2002 ile 1 Şubat 2024 arasına yayılır (Q1: 9 Ocak 15:59, Medyan: 17 Ocak 10:45, Q3: 24 Ocak 18:23) ve Ocak 2024 dışı 18 kayıt içerir (2002-12: 2, 2009-01: 3, 2023-12: 10, 2024-02: 3). Nominal sıklıklarda `VendorID = 2` kayıtların %75,377'sini (2.234.632), `VendorID = 1` %24,615'ini (729.732), `VendorID = 6` ise yalnızca 260 kaydı (%0,009) oluşturur; ödemelerin %78,224'ü kredi kartı (2.319.046), %14,814'ü nakit (439.191), %4,728'i Flex Fare (`0`: 140.162), %1,573'ü itiraz (`4`: 46.628) ve %0,661'i ücretsiz (`3`: 19.597); tarifelerin %89,838'i standart (2.663.350), %3,330'u JFK (98.713) ve %0,967'si bilinmeyen `99` (28.663) kodudur. En yüksek biniş sayısına sahip ilk üç bölge JFK Airport (145.240; %4,899), Midtown Center (143.471; %4,839) ve Upper East Side South'tur (142.708; %4,814).

#### 2.3.2 Görsel keşif (en az 4 görsel şartı; 7 görsel)

Verinin zaman, mekân, dağılım ve ilişki yapısını tek başına özet istatistiklere bırakmadan yedi görselle inceledik [H02-ders-notu · s.16, s.21–22; Yönerge · s.4] (D-27).

![](sekil/G1_saatlik_binis.png)  
**Şekil 2.1 · Saatlik şehir geneli biniş serisi (1–31 Ocak 2024, 1–263 bölgeleri, filtresiz ham kayıtlar).** *Okuma:* Seri düzenli günlük ve haftalık döngüler sergilerken gece 03:00–05:00 arasında dibe inmekte (en düşük saat 30 Ocak 03:00'te 156 biniş; şehir geneli 0 binişli saat yok), 1 Ocak yılbaşı gecesi ve 15 Ocak resmî tatilinde tipik günlerden sapmaktadır.

![](sekil/G2_gun_saat_isi_haritasi.png)  
**Şekil 2.2 · Haftanın günü $\times$ günün saati biniş yoğunluğu ısı haritası.** *Okuma:* Hafta içi yoğunluk akşam 17:00–19:00 saatlerinde (en yoğun hücre Perşembe 18:00), hafta sonu ise Cumartesi ve Pazar 00:00–02:00 gece saatlerinde belirginleşmekte; bu yapı gecikme (`lag_24`, `lag_168`) ve takvim özniteliklerinin temel gerekçesini oluşturmaktadır.

![](sekil/G3_bolge_yogunlasmasi.png)  
**Şekil 2.3 · Bölge yoğunlaşması, ilçe payları ve en yoğun 10 bölge.** *Okuma:* En yoğun 10 bölge ham binişlerin %39,5'ini toplarken, 263 geçerli bölgenin 5'inde (`5, 99, 103, 104, 110`) ay boyunca hiç biniş bulunmamakta ve 71 bölgede aylık biniş 100'ün altında kalmaktadır.

![](sekil/G4_kutu_grafikleri.png)  
**Şekil 2.4 · Oran sütunları ve `sure_dk` kutu grafikleri ($1,5 \times \text{ÇAA}$ sınırlarıyla, `symlog` [ders dışı terim] eksen).** *Okuma:* Negatif tutarlar ve 312.722 mil ile 9.455 dakika gibi uç gözlemler dağılımları aşırı sağa çekmekte, ancak karar düzeyinde kayıt temizliği Adım 3 kurallarına bırakılmaktadır.

![](sekil/G5_spearman.png)  
**Şekil 2.5 · Oran sütunları ve `sure_dk` Spearman korelasyon ısı haritası.** *Okuma:* Mesafe, süre ve ücret sütunları arasında güçlü monoton ilişkiler (`0,84`–`0,96`) bulunurken, `passenger_count` diğer sayısal değişkenlerle anlamlı bir ilişki göstermemektedir.

![](sekil/G6_hucre_dagilimi.png)  
**Şekil 2.6 · Bölge $\times$ saat tam ızgara dağılımı (263 bölge $\times$ 744 saat = 195.672 hücre, filtresiz ham kayıtlar).** *Okuma:* 195.672 hücrelik ham ızgarada (toplam 2.952.588 biniş) hücrelerin %61,1'i sıfır olup dağılım ağır sağa çarpıktır (medyan 0, Q3 = 2, ortalama 15,09, ss 48,10, maks 726).

![](sekil/G7_mesafe_ucret_sacilimi.png)  
**Şekil 2.7 · `trip_distance` – `fare_amount` saçılımı (solda tüm 2.964.624 kayıt, sağda $1,5 \times \text{ÇAA}$ sınırları içindeki 2.544.130 kayıt, %85,8).** *Okuma:* Tüm değerlerde birkaç aşırı mesafe Pearson'u 0,016'ya çekerken sınırlar içinde Pearson 0,845'e çıkar; Spearman iki durumda da yaklaşık aynıdır (0,865 / 0,864). Sağ panelde sıfır mesafede ve negatif ücretlerde yatay şeritler de görülür (Bölüm 3'teki kayıt kurallarının konusu).

#### 2.3.3 Spearman–Pearson ayrışması, eksik blok örtüşmesi ve negatif kayıtlar

Yalnız doğrusal korelasyona (Pearson) bakma alternatifini uç değerlere duyarlılığı nedeniyle reddederek Spearman korelasyonunu birlikte hesapladık [H02-ders-notu · s.16, s.21; H02-detay · s.5] (D-27). $|r| \ge 0,95$ olan tek çift `fare_amount`–`total_amount` (Pearson 0,9788, Spearman 0,9644) çıktı. İki ölçü en sert biçimde `trip_distance` çiftlerinde ayrıştı: `trip_distance`–`fare_amount` için Pearson 0,0161 iken Spearman 0,8648 (mutlak fark 0,8487); `trip_distance`–`sure_dk` için 0,0054'e karşılık 0,8422 (fark 0,8368); `trip_distance`–`total_amount` için 0,0163'e karşılık 0,8453 (fark 0,8291). 312.722 millik gibi birkaç aşırı uç gözlem Pearson'u sıfıra çekerken sıralama tabanlı Spearman monoton ilişkiyi korumuştur; Şekil 2.7'de sınırlar içindeki kayıtlarda Pearson'un 0,845'e çıkması bunu doğrular.

Eksik envanterinde beş sütundaki (`passenger_count`, `RatecodeID`, `store_and_fwd_flag`, `congestion_surcharge`, `Airport_fee`) 140.162'şer boş değerin birebir aynı satırlarda toplandığını ve bu satırların `payment_type = 0` kümesiyle iki yönlü %100,00 özdeş olduğunu varsaymadan doğrudan ölçtük (D-20). Bu blok `VendorID = 1` kayıtlarının %6,64'ünü (48.455), `VendorID = 2` kayıtlarının %4,09'unu (91.447) ve `VendorID = 6` kayıtlarının %100,00'ünü (260) kapsamaktadır.

Ay içi kayıtlarda negatif `fare_amount` veya `total_amount` içeren 37.567 kaydın (37.447'si `fare_amount < 0`, 35.503'ü `total_amount < 0`) **tamamının (%100) `VendorID = 2` kaynaklı** olduğunu saptadık; bunların 21.406'sı itiraz (`4`), 8.326'sı nakit (`2`), 5.740'ı ücretsiz (`3`), 2.066'sı Flex Fare (`0`) ve 29'u kart (`1`) ödemesidir (D-25). Beş alanlık anahtarla (sağlayıcı, biniş/iniş zamanı ve bölgesi) pozitif eşi bulunan 31.100 kaydın 30.671'i tam iptal, 429'u tutarı farklı kısmi düzeltmedir; 6.467 negatif kaydın ise pozitif eşi yoktur (4 kayıtta süre $\le 0$, 3.423 kayıtta mesafe $= 0$, 0 tam mükerrer). D-100 kesinti ön bakışında 1–263 bölgelerinde şehir geneli biniş toplamı 0 olan saat saptanmamış, en düşük saat 30 Ocak 03:00 (156 biniş) olmuştur.

### 2.4 Veri kalitesi (altı boyut)

Veri kalitesini ders notlarındaki altı boyutla —son ikisi kurumsal olmak üzere [H02-ders-notu · s.13; Yönerge · s.4]— ham veri üzerinde ölçtük (D-27):

**Tablo 2.3 · Altı veri kalitesi boyutu ve ham verideki karşılıkları**

| Kalite boyutu | Ölçülen bulgu (tek cümle) |
|---|---|
| **Doğruluk** | Ham veride 37.568 negatif tutarlı (ay içi 37.567), 870 süresi $\le 0$ dk, 60.371 mesafesi $\le 0$ mil, 59'u $> 100$ mil, 1.983'ü $> 180$ dk ve 31.465'i `passenger_count = 0` olan kayıt bulunmakta; 312.722 mil ve 9.455 dk gibi değerler fiziksel olarak gerçek dışıdır. |
| **Bütünlük** | Beş sütundaki 140.162'şer boş değer birebir aynı `payment_type = 0` satırlarındadır; ek olarak 31.465 gizli eksik yolcu sayısı, 28.663 yer tutucu tarife kodu (`99`) ve Ocak 2024 boyunca hiç binişi olmayan 5 geçerli bölge (`5, 99, 103, 104, 110`) vardır. |
| **Tutarlılık** | 56 kayıtta iniş zamanı binişten öncedir, bileşenleri dolu satırların 635.915'inde (%22,5) ücret bileşenleri toplamı `total_amount` değerinden $> 10^{-9}$ sapmakta (sağlayıcıya ve fark büyüklüğüne göre dökümü yapılmadı; ücret alanları modele girmediği için karara etkisi yok) ve ay içinde 31.100 negatif kayıt aynı yolculuğun pozitif kaydıyla çift oluşturmaktadır. |
| **Güncellik** | Veri yalnızca tek bir kış ayını (Ocak 2024) kapsamakta, 18 ay dışı biniş (2002, 2009, Aralık 2023, Şubat 2024) içermekte ve başvurulan NYC TLC veri sözlüğü (18 Mart 2025) verinin tarihinden yeni olduğu için 5 Ocak 2025'te başlayan tıkanıklık ücreti bu veride yer almamaktadır. |
| **İnanılırlık** *(kurumsal)* | Kaynak resmî NYC TLC olmakla birlikte kayıtları farklı TPEP taksimetre sağlayıcıları üretmekte; negatif kayıtların %100'ünün tek sağlayıcıdan (`VendorID = 2`) gelmesi iptal ve düzeltmelerin sağlayıcıya göre farklı kaydedildiğini göstermektedir. |
| **Yorumlanabilirlik** *(kurumsal)* | Resmî veri sözlüğü mevcut olsa da `RatecodeID = 99` ("Null/unknown"), 2025 sözlüğüyle tanımlanan `payment_type = 0` ("Flex Fare trip") ve sözlükteki `airport_fee` ile verideki `Airport_fee` ad farkı ek açıklama gerektirmektedir. |

### Bu bölümde neye güvenmiyoruz (Bölüm 2)

* **Karşılanan talep ile gerçek talep ayrımı (D-24 m.1):** Ham veri yalnızca gerçekleşen sarı taksi binişlerini gösterir; taksi bulamayan yolcular, yeşil taksiler ve uygulama tabanlı araçlar kapsam dışındadır.
* **Sağlayıcı kaynaklı kayıt farkları ve bileşen tutarsızlığı (D-24 m.4, D-25):** Negatif tutarlı 37.567 ay içi kaydın tamamının tek sağlayıcıdan (`VendorID = 2`) gelmesi ve 635.915 satırda ücret bileşenlerinin `total_amount` ile uyuşmaması, diğer sağlayıcılarda iptal/düzeltme süreçlerinin farklı işlendiğine işaret eder; bu yüzden ücret sütunlarını modele almadık.
* **Tek kış ayı ve politika değişimi (D-24 m.5 ve aday madde):** Ocak 2024 tek bir kış ayıdır; ayrıca 5 Ocak 2025'te yürürlüğe giren Manhattan tıkanıklık ücreti nedeniyle Ocak 2024 talep örüntüsünün sonraki dönemlere doğrudan taşınacağına güvenmiyoruz.

**Kaynak hücreler:** Adım 2 Colab çıktıları (`Adim2_ciktilar.md`) — A2-1 – A2-13.

---

## 3 · Ön işleme

### 3.1 Hedefin türetilmesi

Ham tabloda her satır tek bir yolculuğu temsil ettiğinden, tahmin edeceğimiz hedefi 263 geçerli bölgede (`PULocationID`) saat başına aşağı yuvarlanmış biniş zamanına (`tpep_pickup_datetime`, New York yerel saati) göre geçerli yolculuk (biniş) sayısı olarak türettik (D-01, D-92). Biniş zamanı ve biniş bölgesi dışındaki 17 ham sütun (iniş zamanı, mesafe, ücret, ödeme vb.) yolculuk tamamlandıktan sonra oluştuğu ve tahmin anında bilinmediği için kara listeye alınarak modele hiç verilmedi [H03-ders-notu · s.35, s.38; H03-detay · s.6] (D-93). Böylece türetilen hedefin model özniteliklerinden gelmediği yapısal olarak güvence altına alındı [Yönerge · s.4]. Yolcu sayısını (`passenger_count`) 140.162 boş ve 31.465 sıfır değer içermesi ve tek araçtaki çoklu yolcuyu bağımsız araç talebinden ayırmaması nedeniyle; iniş veya ücret alanlarını ise olay sonrası sızıntı yaratacakları için hedef ya da girdi olarak seçmedik (D-01, D-93).

### 3.2 Kayıt filtreleri ve akış tablosu

2.964.624 ham kayda, bölmeden önce uygulanabilen ve veriden parametre öğrenmeyen satır bazlı kuralları sabit sırayla uygulayarak 43.688 kaydı (%1,47) çıkardık ve 2.920.936 temiz kayıt elde ettik [H03-ders-notu · s.35–36; H03-sunum · s.4] (D-03, D-25, D-104). Negatif tutarlı kayıtlarda, aynı sağlayıcı, biniş/iniş zamanı ve biniş/iniş bölgesine sahip pozitif eşi bulunan 30.935 kayıt iptal ya da kısmi düzeltme sayılarak çıkarılırken, eşsiz ve geçerli 6.456 negatif kayıt korundu; Adım 2'deki 31.100 eşli negatif ile aradaki 165 kayıtlık fark, 163 kaydın 264/265 ve 2 kaydın süre $\le 0$ adımında eşiyle birlikte çıkmasından doğdu (D-25, D-104). Tüm negatif kayıtları otomatik silmeyi gerçek yolculukları kaybetme riski nedeniyle, tutar eşitliği şartı aramayı ise kısmi iade kayıtlarını ikinci yolculuk saydıracağı için seçmedik; doğrulanamayan (c) grubunun koşulları önceki adımlarda uygulandığından bu satır 0 kaldı (D-25, D-104).

**Tablo 3.1 · Kayıt filtreleri akış tablosu (ana sürüm, başlangıç: 2.964.624 ham kayıt)**

| Sıra | Filtre kuralı | İşlem | Kayıt | Kalan kayıt | Karar |
|---|---|---|---|---|---|
| 1 | Ay dışı biniş (Ocak 2024 dışı) | Çıkarıldı | 18 | 2.964.606 | D-03 |
| 2 | Biniş bölgesi 264/265 | Çıkarıldı | 12.018 | 2.952.588 | D-03 |
| 3 | Süre $\le 0$ dk | Çıkarıldı | 717 | 2.951.871 | D-25 |
| 4 | Negatif (a): beş alanlık pozitif eşi var (iptal/düzeltme) | Çıkarıldı | 30.935 | 2.920.936 | D-25, D-104 |
| 5 | Negatif (c): doğrulanamayan negatif | Çıkarıldı | 0 | 2.920.936 | D-25 |
| 6 | Negatif (b): eşsiz, süresi pozitif, bölgesi geçerli | Sayıldı | 6.456 | 2.920.936 | D-25 |

### 3.3 Tam ızgara, kayıtsız hücre ve kesinti saati

263 geçerli bölge $\times$ 744 takvim saati = 195.672 hücrelik tam ızgara oluşturduk; şehir genelinde veri kesintisi olmadıkça kaydı bulunmayan hücrelere "kayıtlı biniş = 0" atadık, şehir geneli saatlik toplamı 0 olan saatleri ise kesinti (`NaN`) sayan sabit bir kural tanımladık [ders dışı eşik; ilke: gerçek sıfır ile ölçülememe alan bilgisiyle ayrılır, H03-ders-notu · s.37; H03-detay · s.7] (D-02, D-100). Temiz kayıtlarda şehir geneli toplamı 0 olan kesinti saati ve günün aynı saatinin 1–24 Ocak medyanının %10'undan düşük inceleme saati 0 çıktığı için ızgarada hiç `NaN` hücre oluşmadı; toplam biniş $\Sigma y = 2.920.936$ ve sıfır hücre oranı %61,1 oldu (filtresiz keşif ızgarasıyla fark tam olarak $31.652 = 717 + 30.935 + 0$). Yalnızca kaydı olan hücrelerle çalışmayı düşük hacimli bölgeleri dışlayacağı için, göreli bir kesinti eşiğiyle saatleri `NaN` yapmayı ise gerçek talep düşüşlerini (Adım 8 anomalilerini) silme ve 168 saatlik geriye bakış nedeniyle sonraki satırları kaybettirme riski yüzünden seçmedik (D-02, D-100).

### 3.4 Eksik değer envanteri

2.964.624 ham kayıttaki tüm eksik kılıklarını (boş, sahte sıfır, nöbetçi değer, metin) envanterledik [H03-ders-notu · s.5; Yönerge · s.4] ve temiz kayıtlarda `passenger_count = 0` ile `RatecodeID = 99` değerlerini `NaN` olarak işaretledik (temiz veride sırasıyla 170.649 ve 168.261 `NaN`, 0 ve 99 kalmadı; tam mükerrer satır sayısı 0 [H03-ders-notu · s.18]) (D-20). Beş sütundaki 140.162 boş değer birebir aynı satırlardadır ve `payment_type = 0` satırlarıyla %100 örtüşür (gözlenen bir sütuna bağlı olduğundan MAR [H03-ders-notu · s.6]). Bu sütunların hiçbiri hedefi kurmadığı ve modele girmediği için doldurma ya da satır silme uygulamadık; MCAR olmayan veride satır silmek geçerli binişleri yok edeceğinden [H03-ders-notu · s.13–14], doldurma ise modele girmeyen alanlara ek bilgi katmayacağından bu alternatifleri seçmedik (D-20, D-93).

**Tablo 3.2 · Eksik değer envanteri ve kararları (ham veri: 2.964.624 satır; bölge tablosu: 795 hücre)**

| Sütun | Sayı (oran) | Kılık | Karar | Gerekçe (ve eksiklik türü) |
|---|---|---|---|---|
| `passenger_count`, `RatecodeID`, `store_and_fwd_flag`, `congestion_surcharge`, `Airport_fee` | Her biri 140.162 (%4,728) | Boş (`NaN`), aynı satırlarda | Doldurulmaz; kayıt korunur | Hedefi kurmaz ve modele girmez; silmek biniş kaybettirir (MAR: `payment_type = 0` ile %100 örtüşme) |
| `passenger_count` | 31.465 (%1,061) | Sıfır (gizli eksik) | `NaN` yapılır; doldurulmaz; kayıt korunur | Yolcusuz yolculuk olamaz, sahte sıfır [H03-ders-notu · s.37]; modele girmez (tür: belirlenemedi) |
| `RatecodeID` | 28.663 (%0,967) | Nöbetçi değer (`99`) | `NaN` yapılır; doldurulmaz; kayıt korunur | `99` "Null/unknown" kodudur [ders dışı bilgi; kaynak: NYC TLC sözlüğü]; modele girmez (tür: belirlenemedi) |
| `PULocationID` (`264` / `265`) | 10.360 (%0,349) / 1.658 (%0,056) | Nöbetçi (`Unknown`) / kapsam dışı (`Outside of NYC`) | Kayıt çıkarılır (D-03) | `264` hücreye yazılamaz (tür: belirlenemedi); `265` NYC dışıdır, araç gönderilmez (eksik değil) |
| `DOLocationID` (`264`/`265`) | 28.083 (%0,947) | Nöbetçi / kapsam dışı kod | Kayıt korunur (D-03) | Hedef biniş bölgesinden kurulur; biniş gerçektir (`264`: belirlenemedi; `265`: kapsam dışı) |
| `payment_type = 0` | 140.162 (%4,728) | Kod `0` ("Flex Fare trip") | Korunur; `NaN` yapılmaz | Sözlükte tanımlı ödeme türüdür [ders dışı bilgi; NYC TLC sözlüğü] ve boş bloğun göstergesidir (eksik değil) |
| Bölge tablosu (`Borough`, `Zone`, `service_zone`) | 5 hücre (%0,629) | Metin (`Unknown`, `N/A`) | Dokunulmaz; 1–263'e süzülür | Yalnız 264/265 bölgelerindedir; 1–263 tam doludur ve one-hot kümesine girmez (kapsam dışı) |

### 3.5 Aykırı değer kararı

Kayıt düzeyinde yalnızca geçersiz ya da kapsam dışı 43.688 kaydı çıkardık (Tablo 3.1); biniş zamanı ve bölgesi geçerli olan uç kayıtları ise sakladık: 180 dk üstü 1.961, 100 mil üstü 55 (mesafesi toplam mesafeye katılmaz), sıfır mesafeli 55.164, inişi 264/265 olan 18.616 ve eşsiz negatif 6.456 kayıt (D-03, D-19, D-25). Toplanmış hedef üzerinde 8–24 Ocak penceresinde (263 bölge, 107.304 hücre, test haftası hariç) doğrusal ara değerleme (linear interpolation) [ders dışı terim; yüzdelik hesap yöntemi ders notlarında tanımlı değildir, D-103] ile tek havuzda betimsel $1,5 \times \text{ÇAA}$ taraması yaptık ($Q_1 = 0$, $Q_3 = 2$, $\text{ÇAA} = 2$, alt sınır $-3$, üst sınır $5$ biniş/saat) ve hiçbir hücreyi silmedik (D-19, D-108). $1,5 \times \text{ÇAA}$ yalnızca aday belirler, otomatik silme gerekçesi değildir [H03-ders-notu · s.14–18]. Üst sınırı aşan 19.424 hücrenin (%18,10) ilk 10 bölgedeki saatlerin %92,25'ini (3.764/4.080), orta katmanın %21,21'ini (15.660/73.848) ve düşük katmanın %0'ını (0/29.376) kapsaması, tek havuz sınırının hataları değil yoğun bölgelerin olağan talebini işaretlediğini gösterdi. Üst sınır üstünü silmeyi aradığımız yoğun saatleri yok edeceği için, bölge bazlı ÇAA taramasını düşük hacimli bölgelerde $\text{ÇAA} = 0$ üreteceği için ve $\log(x+1)$ ölçeğinde taramayı ters dönüşüm karmaşıklığı nedeniyle seçmedik (D-19, D-108).

### 3.6 Düşük hacimli bölgeler ve hacim katmanları

Yalnızca 1–14 Ocak verisinde saatlik ortalaması $0,13$ binişin (aylık $\approx 97$ binişin) altında kalan 72 bölgeyi düşük hacimli, 191 bölgeyi aktif belirledik; hacim katmanlarını ilk 10 (10 bölge; eşitlikte küçük bölge kodu, D-106), orta (181) ve düşük (72) olarak ayırdık (D-04). 1–14 Ocak penceresi ilk doğrulama günü olan 15 Ocak'tan önce bittiğinden bu listeler doğrulama ve test günlerini görmez (D-04). Düşük hacimli bölgeler 263 bölgenin %27,4'ünü oluşturmasına karşın 1–14 Ocak binişlerinin yalnızca %0,08'ini taşırken, ilk 10 bölge (ilk iki sırada 208,05 biniş/saat ile JFK Airport ve 172,81 ile Midtown Center) %39,56'sını, orta katman %60,36'sını taşır. Temiz kayıtlarda ayda hiç binişi olmayan 5 bölge (5, 99, 103, 104, 110) bu listededir ve ilk binişi test haftasında başlayan bölge yoktur; bu kontrol yalnızca betimsel rapor içindir, aktif/düşük hacim listesine ya da hiçbir ayara aktarılmamıştır. Bu bölgeleri modellemeye katmayı neredeyse tamamen sıfır olan serilerde öğrenilecek saat örüntüsü bulunmadığı için; değerlendirmeden çıkarmayı ise düşük hacimli bölgelerdeki hatayı gizleyeceği için seçmedik (D-04).

### 3.7 Zaman bölmesi ve çapraz doğrulama planı

Veriyi kronolojik olarak ısınma (1–7 Ocak, 168 saat), eğitim + doğrulama (8–24 Ocak, 408 saat) ve test (25–31 Ocak, 168 saat) bloklarına ayırdık; ayar ve eşik seçimi için eğitim bloğunda $5 \times 48$ saatlik genişleyen pencere [ders dışı terim; ilke: geçmişte eğit, gelecekte test et, H09-sunum · s.37] çapraz doğrulama katları (K1: 8–14 $\to$ 15–16; K2: 8–16 $\to$ 17–18; K3: 8–18 $\to$ 19–20; K4: 8–20 $\to$ 21–22; K5: 8–22 $\to$ 23–24 Ocak) ile sağlamlık kontrolü için $3 \times 72$ saatlik R1–R3 düzenini kurduk (D-05, D-06). Test haftası eğitimden daha yoğundur: Veri Profil Kartı'nın ham günlük toplamlarında fark %4,3'tür; temiz ızgarada test günlük ortalaması 8–24 Ocak'a göre %4,27, 1–24 Ocak'a göre %7,51 yüksektir ve ayın en yoğun iki günü (27 ve 25 Ocak) test haftasındadır (D-05, D-24 m.7). Temiz ızgara karşılaştırması test açıldıktan sonra Adım 6'da yapılmıştır ve hiçbir ayara girmemiştir. Zaman serisi rastgele değil zamana göre bölünür [H03-ders-notu · s.35; H03-sunum · s.49; Yönerge · s.8, s.29]; her katta aynı saatin 263 bölgesi aynı kümede tutulur ve eğitim sonu doğrulama başından öncedir. Rastgele veya karıştırmalı tabakalı bölmeyi geleceği geçmişe sızdıracağı için [H09-sunum · s.37], bölmeyi gecikme özniteliklerinden önce yapmayı ise doğrulama/test başındaki saatlerde geçmiş değerleri boş bırakacağı için seçmedik (gerçek bölme Adım 5'te, kesintisiz seride gecikmeler üretildikten sonra yapılır).

### 3.8 Ölçekleme ve kodlama gerekçesi

Adım 3'te öğrenen hiçbir ölçekleme ya da kodlama fit etmedik; karar/regresyon ağacı ve rastgele ormanda ölçekleme uygulamama, uzaklık temelli yöntemlerde (Adım 7 kümelemesinde 8–24 Ocak aktif bölge profillerinde; kNN için planlanan kat içi ölçekleme ise kNN süre nedeniyle Adım 5'te uygulanmadığından kullanılmadı, D-126) yalnızca eğitim verisinden öğrenilen z-skoru kullanma kararı aldık [H03-ders-notu · s.19–22, s.32, s.35–36] (D-21). Sağa çarpık ve %61,1'i sıfır olan hedefte $\log(y+1)$ dönüşümünü çapraz doğrulamada ham hedefle kıyasladık, tahminleri orijinal birime döndürdük ve negatif tahminleri 0'a çektik [H03-ders-notu · s.22–24] (D-21). Bölge bilgisini sabit bölge tablosundan gelen ilçe (6 kategori: Bronx, Brooklyn, EWR, Manhattan, Queens, Staten Island) ve hizmet bölgesi (4 kategori: Airports, Boro Zone, EWR, Yellow Zone) one-hot kodlamasıyla (10 sütun; 14 öznitelikle toplam 24 girdi) verdik [H03-ders-notu · s.25–26] (D-11); son eğitim penceresindeki en çok 77.928 satır ($191 \times 408$), $\text{satır} \ge 10 \times \text{sütun}$ ($10 \times 24 = 240$) koşulunu rahatlıkla karşılar [H03-sunum · s.34]. Bölge kodunu ham sayı olarak bırakmayı nominal sütuna yapay sıra yükleyeceği için, min-maks ölçeklemeyi uç saatlere kırılganlığı nedeniyle [H03-ders-notu · s.19–22], 263 bölgelik one-hot kodlamayı ise boyut patlaması riskiyle ana model dışında bıraktığımız için seçmedik (CV alternatifi olarak tasarlanan 263 bölgelik one-hot da süre nedeniyle Adım 5'te uygulanmadı, D-11, D-125).

### 3.9 Sızıntı önlemi

Ön işleme sırasını "bölmeden önce yalnızca öğrenmeyen satır bazlı temizlik, bölmeden sonra öğrenen her adım yalnızca eğitimde fit" ilkesiyle kurduk [H03-ders-notu · s.9, s.35–36; H03-sunum · s.50–51; Yönerge · s.4] (D-93). Test haftasından öğrenilen tek bir parametre dahi bulunmaz; gecikme ve hareketli ortalamalar en az 1 saat kaydırılarak yalnızca $t$'den önceki saatleri görür [çıkarım: H03-ders-notu · s.35]. Tüm veride ölçekleme, doldurma, sınıf sınırı veya düşük hacim listesi üretme alternatiflerini doğrudan bölme sızıntısı oluşturacağı için reddettik.

**Tablo 3.3 · Ön işleme sırası ve sızıntı önlemi (bölmeden önce $\leftrightarrow$ bölmeden sonra)**

| Aşama ve işlem grubu | Bölmeye göre | Öğreniyor mu / pencere | Sızıntı güvencesi |
|---|---|---|---|
| Kayıt filtreleri, D-20 `NaN` işaretleme, 17 sütunluk kara liste, 263 $\times$ 744 ızgara, kesinti kuralı | Önce | Hayır (inceleme medyanı 1–24 Ocak, yalnız rapor) | Sabit, satır bazlı kurallar; olay sonrası alanlar modele girmez [H03-ders-notu · s.35–36] (D-03, D-20, D-25, D-93, D-100) |
| Betimsel $1,5 \times \text{ÇAA}$ taraması · Düşük hacim ve hacim katmanları | Önce | Evet (ÇAA: 8–24 Ocak · katmanlar: 1–14 Ocak) | ÇAA hiçbir hücreyi silmez/aktarılmaz; katman penceresi ilk doğrulamadan (15 Ocak) önce biter (D-04, D-108) |
| Gecikme ve hareketli ortalamalar (`shift` $\ge 1$), takvim ve sabit one-hot, $\log(y+1)$ / kırpma | Önce (kesintisiz seri) | Hayır | Parametre öğrenmez; yalnız $t$'den önceki gerçekleşmiş binişleri ve sabit tabloyu kullanır [çıkarım: H03-ders-notu · s.35] (D-11, D-21, D-93) |
| **Zaman bölmesi** (K1–K5 genişleyen pencere, test: 25–31 Ocak) | Bölme sınırı | — | Her katta eğitim sonu $<$ doğrulama başı; test hiçbir eğitim/doğrulamada yok [H03-ders-notu · s.35; H09-sunum · s.37] (D-05, D-06) |
| Sınıf sınırı ($Q_{0,75}$), taban ortalamaları, z-skoru (Adım 7 kümeleme; kNN D-126 ile uygulanmadı), SMOTE | Sonra (kat içi / eğitim) | Evet (yalnız ilgili eğitim dilimi; kümeleme 8–24 Ocak, katsız) | Doğrulama ve teste yalnız transform; küme etiketi tahmin modeline girmez [H03-ders-notu · s.27, s.35–36] (D-07, D-13, D-17, D-21, D-103, D-105) |
| Karar eşiği $\tau$ seçimi ve tek seferlik test açılışı | Sonra / en sonda | $\tau$: 5 CV doğrulaması · Test: hayır | Eşik ve ayarlar test açılmadan dondurulur; test en sonda bir kez açılır [H06-sunum · s.3, s.22; H09-sunum · s.43–44] (D-94, D-102) |

### 3.10 Duyarlılık sürümleri

Temizlik kurallarının hedef üzerindeki etkisini ölçmek için sıfır mesafeli kayıtları çıkaran (`sifir_mesafesiz`) ve eşsiz negatif kayıtları da çıkaran (`negatifsiz`) iki ek ızgara ürettik (D-25). Ana sürüme göre `sifir_mesafesiz` sürümünde ek 55.164 kayıt çıkarılarak toplam biniş 2.865.772'ye ($-\%1,889$; 26.548 hücrede ortalama 2,0779 biniş fark), `negatifsiz` sürümünde ise ek 6.456 kayıt çıkarılarak (toplam 37.391 negatif) 2.914.480'e ($-\%0,221$; 5.282 hücrede ortalama 1,2223 biniş fark) indi. Bu kayıtları etkisini ölçmeden doğrudan ana sürümden silme alternatifini gerçek yolculukları gereksiz yere kaybetme riski nedeniyle seçmedik (D-25). Test haftasında birincil modelin (regresyon ormanı) B1 tabanına MAE oranı ana, sıfır mesafesiz ve negatifsiz sürümlerde sırasıyla 0,6151, 0,6117 ve 0,6138 olup başarı kararı değişmemektedir (ayrıntı Bölüm 6'da).

### Bu bölümde neye güvenmiyoruz (Bölüm 3)

* **Talep sayım kuralları hedefin kendisini değiştirir (D-24 m.4):** Ana sürümde temiz kayıtlardaki 55.164 sıfır mesafeli ve 6.456 eşsiz negatif kayıt geçerli biniş sayılmıştır; bu tercihler toplam talebi yerel olarak 1–2 biniş/saat düzeyinde oynatabilir (D-25).
* **Eğitim penceresi kısadır (D-24 m.6):** 7 günlük ısınma dönemi (1–7 Ocak) nedeniyle eğitim + doğrulama bloğu 17 güne, ilk çapraz doğrulama katı (K1) ise yalnızca 7 güne inmektedir; katların farklı gün tiplerine düşmesi skor oynaklığı yaratabilir (D-05, D-06).
* **Canlı sahada kesinleşme gecikmesi oluşabilir (D-24 m.10):** Süre ve ücret alanları yolculuk bittiğinde kesinleştiğinden, canlı kullanımda geçen saatin biniş sayısı kısa süre eksik sayılabilir; geçmiş veriyle yapılan bu çalışmada sızıntı olmasa da sahada fark doğurur (D-25, D-93).

**Kaynak hücreler:** Adım 3 Colab çıktıları (`Adim3_ciktilar.md`) — 3.0–3.12; 3.7'deki temiz ızgara farkı ve 3.10 test oranları için Adım 6 Colab çıktıları (`Adim6_ciktilar.md`) — 6.8, 6.9.

---

## 4 · Denetimsiz analiz: OLAP küpü ve Power BI

### 4.1 Neden küp, neden birliktelik kuralı değil

Yönerge bu adımda birliktelik kuralı ya da OLAP küpü / pivot özeti istiyor [Yönerge · s.4]. Birliktelik kuralı bir işlemde birden çok öğenin bulunduğu sepet yapısına dayanır ve "ne ile birlikte?" sorusunu yanıtlar. Verimizde her satır tek bir yolculuktur, sepet yoktur. Filo merkezinin sorusu ise "ne kadar, nerede, ne zaman?" sorusudur (D-26). Bu soruyu küp yanıtlar [H05-tum-materyal · s.26; H04-ders-notu · s.25, s.30] (D-16). Biniş bölgesi–iniş bölgesi çiftini iki öğeli bir sepet gibi kurmak teknik olarak mümkündü. Ama iş kararı bu çiftlerin birlikte görülme sıklığına değil, bir bölgede bir saatte kaç binişin başladığına bağlı (D-01). Bu yüzden küpü seçtik.

### 4.2 Tane, olgu tablosu ve boyutlar

**Tane cümlesi:** olgu tablosunda bir satır, bir bölgede bir takvim saatidir [H04-ders-notu · s.12]. Bu, hedefin tanesiyle (D-01) aynıdır. Olgudaki biniş sütunu Adım 3'ün hedefinden olduğu gibi alınır, yeniden sayılmaz. Tablo 263 bölge × 744 saat = **195.672 satırdır**. Yalnız toplanabilir iki ölçü taşır: Σ biniş **2.920.936** (temiz kayıt sayısına eşit) ve Σ toplam mesafe **9.430.276,24 mil**. Ortalama mesafe tabloda saklanmaz, çünkü ortalamalar toplanamaz. Power BI'da her düzeyde toplam mesafe ÷ biniş olarak yeniden hesaplanır (D-16). 100 milden uzun 55 temiz kaydın binişi sayıldı ama mesafesi toplama girmedi (D-25).

**Boyutlar ve yıldız şeması:**

| Tablo | Boyut | İçerik |
|---|---|---|
| `olgu` | 195.672 × 4 | bolge, zaman, binis_sayisi, toplam_mesafe |
| `dim_bolge` | 263 × 6 | bolge, bolge_adi, bolge_etiketi, ilce, hizmet_bolgesi, hacim_katmani |
| `dim_zaman` | 744 × 9 | zaman, tarih, saat, haftanin_gunu, gun_adi, hafta (ISO), hafta_sonu, tatil, donem |
| `ayarlar` | 1 × 2 | seyrek_hucre_ust = 2, CONFIG sürümü (ilişkisiz) |

Olgu tablosu iki boyuta çoktan bire (*:1), tek yönlü ilişkiyle bağlanır. Kar tanesi gerekmedi: boyutlar küçük, hiyerarşiler sabit [H04-ders-notu · s.15–16, s.23]. Bölge boyutunda iki ayrı hiyerarşi var: ilçe → bölge ve hizmet bölgesi → bölge. Bunlar tek zincir olamaz, çünkü Boro Zone beş ilçeye yayılıyor, Manhattan'da da Queens'te de iki farklı hizmet bölgesi var. Beş bölgenin adı tekrarlandığı için (ör. 56 ve 57 Corona) tekil bir `bolge_etiketi` ("056 · Corona") eklendi. Ad kullanılsaydı Power BI bu bölgeleri tek satırda birleştirirdi. Zaman boyutu ayrı tutuldu, çünkü tatil ve dönem tarihten hesapla çıkmaz [H04-ders-notu · s.23] (D-05, D-10, D-111). Power BI Import modunda çalıştı (D-22).

H04'ün iki uyarısını kodda sınadık [H04-ders-notu · s.12–13]. "Filtre hatası sayımı sessizce bozar" uyarısı için Σ biniş = temiz kayıt sayısı ve olgu anahtarlarının tam ızgarayla birebir eşitliği assert edildi. "Karışık tanede SUM iki kat çıkar" uyarısı için boyut birleşimleri `many_to_one` doğrulamasıyla yapıldı, toplamlar birleşimden önce ve sonra aynı çıktı.

### 4.3 Beş OLAP işlemi ve gösterdikleri (Power BI Sayfa 2)

Roll-up, drill-down, slice, dice ve pivot yeni veri üretmez, aynı küpe farklı açılardan bakar [H04-ders-notu · s.18–20].

| İşlem | Ne yaptık | Bulgu |
|---|---|---|
| **Roll-up** (bölge → ilçe) | Binişleri ilçeye topladık | Manhattan 2.621.340 (%89,74), Queens 267.379 (%9,15), Brooklyn 25.007, Bronx 6.857, EWR 284, Staten Island 69. Queens'in ortalama mesafesi 12,33 mil (Manhattan 2,27), çünkü Queens binişlerinin %86,1'i havalimanlarından. |
| **Drill-down** (gün → saat, 17 Ocak; D-109) | Tek günün saatlerine indik | Gün toplamı 108.728. En sakin saat 03:00 (232), en yoğun 18:00 (9.024). Akşam zirvesi sabahtan (08:00, 5.888) belirgin biçimde yüksek. |
| **Slice** (yalnız test haftası) | Dönem boyutunda tek değer | 697.271 biniş, günde 99.610,1. Eğitim + doğrulama dönemine göre %4,3 yoğun. Betimseldir, hiçbir ayara girmez (D-93). |
| **Dice** (Manhattan × 16:00–20:59; D-110) | İki boyutta seçim | 847.421 biniş: Manhattan binişlerinin %32,3'ü günün beş saatinde başlıyor. |
| **Pivot** (ilçe × haftanın günü) | Eksenleri değiştirdik | Ocak 2024'te Pazartesi–Çarşamba 5'er, öteki günler 4'er kez geçiyor. Toplamda Çarşamba en yoğun görünürken günlük ortalamada Cumartesi (95.809,3) ve Perşembe (95.617,5) öne geçiyor, Pazartesi (69.572,8; iki tatil) en sakin. |

Sayfa 1 (Özet) günlük seriyi (en düşük 7 Ocak Pazar 66.386, en yüksek 27 Ocak Cumartesi 108.837) ve saat × gün ısı haritasını (en yoğun hücre Perşembe 18:00, günlük ortalama 8.367,0) gösterir. Model sonuçları (Sayfa 3), eşitlik kırılımları (Sayfa 4) ile kümeler ve anomaliler (Sayfa 5) aynı dosyaya, aynı boyutlara bağlanarak eklendi (D-22, D-139).

### 4.4 Seyrek hücre gizleme

1–2 binişli hücreleri her görsel düzeyinde gizliyoruz (D-23, D-113). Derste işlenen Strava vakasında yalnız toplam yoğunluk gösterildiği hâlde seyrek bir bölgedeki küçük bir küme gizli bir yeri ortaya çıkarmıştı [H10-sunum · s.26]. Gizleme her düzeyde yapılır, çünkü bölge × saat hücrelerinin 31.578'i (%16,1) 1–2 binişli. Yalnız en ince düzeyde gizleseydik bölge × gün düzeyinde 983 hücre ve ay toplamı 1–2 olan 14 bölge (ör. Rikers Island) görünür kalırdı. Eşik DAX'a elle yazılmaz, `ayarlar` tablosundan okunur (D-112). Toplam ve ortalama mesafe de bu hücrelerde boş döner, yoksa gizlenen hücre araç ipucundan okunabilirdi.

### 4.5 Doğrulama

Colab, Power BI'ın okuduğu dört CSV'yi diskten geri okuyup satır sayılarını ve toplamları bellekteki tablolarla karşılaştırır. Power BI Desktop'ta çalıştırılan kontrol sorgusu 44 sayının **44'ünü** Colab'la aynı buldu: toplamlar, beş OLAP işlemi, dönemler, ISO hafta ve seyrek hücre gizleme. Sayfa 3'ün model ölçüleri de (DP/YN/YP/DN, duyarlılık, F2, dört MAE) Colab'daki test tablosuyla aynı çıktı (Bölüm 6).

### Bu bölümde neye güvenmiyoruz (Bölüm 4)

* **Seyrek hücre gizleme tam koruma değildir (D-23, D-113, D-114):** Satır ve sütun toplamları görünür kaldığı için tek gizli hücreli bir satırda gizli değer toplamdan geri hesaplanabilir. 17 Ocak bölge × saat matrisinde böyle 15 satır var. Ayrıca `.pbix` ve CSV'ler 1–2'ler dahil bütün sayıları taşır. Bunu engellemek için ikincil gizleme (complementary suppression) [ders dışı] gerekirdi, uygulamadık. Kaynak veri zaten kamuya açık ve bir hücre bir kişiyi değil bir saatteki yolculuk sayısını gösterdiği için riski sınırlı görüyoruz.
* **Ortalama mesafe hafifçe aşağı çekilir:** 100 milden uzun 55 yolculuk bölende sayılır, bölünende yoktur. Sıfır mesafeli 55.164 kayıt da sayılır (D-25).
* **Küp betimseldir ve tek aya aittir (D-24 m.5):** Test haftası küpte yalnız gösterilir (D-93), bulgular Ocak 2024'ün tatil haftası ve kış koşullarına bağlıdır.

**Kaynak hücreler:** Adım 4 Colab çıktıları (`Adim4_ciktilar.md`): 4.0–4.5. Power BI: `k1_powerbi_v1.pbix` Sayfa 1–2, `kontrol_sonucu.txt` (44/44).

---

## 5 · Öznitelikler, zaman sıralı doğrulama, regresyon ve sınıflandırma modelleri

### 5.1 Öznitelikler

Yönergenin k1 çözüm satırındaki üç yolu —gecikmeli (lag) öznitelikler, hareketli ortalama (moving average) ve en az iki model— karşılamak üzere [Yönerge · s.29] ana profilde 151.488 satırlık (8–31 Ocak) tabloda 24 model girdisi (14 öznitelik ve 10 one-hot sütun) ürettik: bölge içi gecikmeler (`lag_1`, `lag_2`, `lag_3`, `lag_24`, `lag_168`; D-08), hareketli pencereler (`ma_3`, `ma_24`, `ma_168`, `roll_std_24h`; D-09, D-11), bölgenin son bir haftalık ortalamasından sapmayı taşıyan `lag1_fark = lag_1 − ma_168` (D-11), dört takvim özniteliği (`saat`, `haftanin_gunu`, `hafta_sonu`, `tatil`; D-10) ve sabit bölge tablosundan ilçe (6) ile hizmet bölgesi (4) one-hot sütunları (D-11). Gecikme ve pencerelerin tamamını bölge bazında en az 1 saat kaydırarak (`shift(1)`) yalnız $t$ anından önceki gerçekleşmiş binişlerden hesapladık; böylece kaydırılmamış pencere sızıntısını önledik (S7 [çıkarım: H03-ders-notu · s.35]) ve parametre öğrenmedikleri için kesintisiz seride bölmeden önce ürettik (D-08, D-09). 1 Ocak tatilinin ısınma döneminde kalması, eğitim penceresinde yalnızca tek bir tatil günü (15 Ocak) bulunması ve test haftasında hiç resmî tatil olmaması nedeniyle tatil özniteliğinin katkısı tam ölçülemedi (D-10, D-24 m.8); saat için sinüs/kosinüs dönüşümü ise yalnızca kNN modeli için planlandığından kNN uygulanmadığı için yapılmadı (D-10, D-126). Bölmeden sonra gecikme üretme alternatifini doğrulama başındaki 168 saati boş bırakacağı, bölge kimliğini ham sayı olarak verme alternatifini ise nominal koda yapay sıra yükleyeceği ve scikit-learn ağaçlarının sayısal girdi istemesi nedeniyle [H06-sunum · s.29] seçmedik (D-11).

SON eğitim dilimindeki (8–24 Ocak) 77.928 aktif bölge model satırında —varyansı sıfır olan `ilce_Staten Island` dışındaki 23 sütunda— Pearson veya Spearman korelasyonu $|r| \ge 0,95$ olan 9 çift saptadık (`lag_1`–`lag_2`, `lag_1`–`ma_3`, `lag_2`–`lag_3`, `lag_2`–`ma_3`, `lag_3`–`ma_3`, `ma_24`–`ma_168`, `ma_24`–`roll_std_24h`, `ilce_EWR`–`hizmet_EWR`, `hizmet_Boro Zone`–`hizmet_Yellow Zone`). Ağaç ve orman modellerinde yüksek korelasyonlu sütunları otomatik silmedik, önemlerini gruplar hâlinde yorumladık [H03-ders-notu · s.19; H07-ders-notu · s.11] (D-96); alternatif olarak bu sütunları çıkarmayı bilgi kaybı riski ve kNN kurulmadığı için seçmedik.

### 5.2 Sınıf hedefinin türetilmesi

Yönergenin 5. adımı sınıflandırma istediğinden [Yönerge · s.4, s.28], sayısal biniş hedefini her bölge için ayrı eşikle ikili sınıfa çevirdik: $\text{sınır}(z) = \max(Q_{0,75}(y_{\text{eğitim}}(z)),\, 1)$ ve $\text{yoğun} = \mathbb{1}[y > \text{sınır}]$ (bir saatin yoğun sayılması için en az 2 biniş gerekir; sınıra eşit saat yoğun değildir) (D-13). Yüzdeliği doğrusal ara değerleme (linear interpolation) [ders dışı terim; yüzdelik hesap yöntemi ders notlarında tanımlı değildir] ile yalnızca ilgili eğitim diliminden öğrenip doğrulamaya uyguladık (S10 [çıkarım: H03-ders-notu · s.27, s.34–35]; D-103). Türetilen hedef yalnızca $t$ saatinin binişinden ve eğitim penceresi sınırından hesaplandığı, model girdileri ise yalnızca $t-1$ ve öncesi verilerden oluştuğu için hedef özniteliklerden gelmemektedir [Yönerge · s.4]. SON eğitiminde aktif 191 bölgede yoğun sınıf oranı %14,22'dir (K1–K5 doğrulamada 263 bölgede %6,88 ile %14,27 arasında; en düşük oran 15 Ocak tatilini içeren K1'dedir). Hücrelerin %61,1'i sıfır olduğundan eşit frekanslı üç sınıf çökeceği için çok sınıflı ayrıklaştırmayı; büyük bölgeleri sürekli yoğun göstereceği için şehir geneli tek sınırı; düşük hacimli 72 bölgede ise model kurmayı (pratikte "yoğun değil" kuralı uygulanıp 263 bölge değerlendirmede tutuldu) seçmedik (D-13).

90. yüzdelik ($Q_{0,90}$) alternatifini ana model yerine yalnızca çapraz doğrulamada duyarlılık satırı olarak sınadık (D-13, D-128): K5 eğitiminde yoğun oranı %6,67'ye düştü ve aynı ağaç ayarlarıyla (A5-089) kendi eşiğinde ($\tau = 0,55$) CV F2 skoru $0,4486 \pm 0,0861$ (dondurulmuş $\tau = 0,45$'te $0,4307$) ile $Q_{0,75}$ ağacının ($0,6172$) oldukça gerisinde kaldı.

### 5.3 Zaman sıralı doğrulama

Hiperparametre ayarları ile karar eşiği $\tau$'yu yalnızca eğitim penceresi (8–24 Ocak) içinde kurduğumuz $5 \times 48$ saatlik genişleyen pencere (expanding window) [ders dışı terim; ilke: geçmişte eğit, gelecekte test et, H09-sunum · s.37] katlarında (K1: 8–14 $\to$ 15–16 … K5: 8–22 $\to$ 23–24 Ocak; her katta 12.624 doğrulama ortak satırı, dışarıda kalan satır 0) seçip dondurduk (D-05, D-06). Test haftasını (25–31 Ocak) bu adım boyunca kod düzeyinde test kilidiyle kapalı tuttuk; eğitim ve tahmine giren en geç zaman damgası 24 Ocak 2024 23:00'tür (S6 [H06-sunum · s.3, s.22; H09-sunum · s.43–44]). Karıştırmalı tabakalı çapraz doğrulamayı (`StratifiedKFold(shuffle=True)`) geleceği geçmişe sızdıracağı için (S2, S9 [H03-ders-notu · s.35; H09-sunum · s.37, s.56; Yönerge · s.8]), torba dışı (OOB) skorunu ise zaman sırasını bozduğu ve testin yerini tutmadığı için (S6, S9 [H07-ders-notu · s.16]) seçmedik.

### 5.4 Regresyon modelleri

Saatlik talebin sabah-akşam çift zirveli ve saat $\times$ gün etkileşimli doğrusal olmayan yapısını yakalamak için budanmış regresyon ağacı (`DecisionTreeRegressor`) ve 100 ağaçlı rastgele orman (`RandomForestRegressor`) kurduk [H07-ders-notu · s.4, s.13–15] (D-12, D-115, D-116). Ağaç ve orman ölçeğe duyarsız olduğu için ölçekleme yapmadık (D-21); ham hedef ile $\log(y+1)$ (`log1p`) dönüşümünü K1–K5'te kıyaslayıp tahminleri `expm1` ile biniş/saat birimine geri çevirdik ve negatif tahminleri 0'a çektik (D-21). Regresyon ağacında 48 adaylık (`max_depth` $\{4, 6, 8, 10, 12, 15\} \times$ `min_samples_leaf` $\{100, 50, 20, 5\} \times \{\text{ham}, \text{log1p}\}$; 240 fit) ön budama ızgarasını taradık —regresyonda `ccp_alpha` hedefin karesine bağlı olup ham ve `log1p` ölçeklerinde aynı budamayı vermediği için `min_samples_leaf` kullandık—; ormanda ise bütçe nedeniyle ham hedefte `min_samples_leaf` $\{20, 5\} \times$ `max_features` $\{0,33, 0,66\}$ ($p/3$ öznitelik alt kümesi [ek okuma; H07-detay · s.4]) ve yalnızca en iyi ham ayarda `log1p` olmak üzere 5 aday (25 fit) denedik (D-115, D-116). Eşitlikte sadeden karmaşığa sıralı ızgarada önce gelen adayı seçtik (D-119); doğrusal/Ridge regresyonunu ek etkileşim sütunları gerektirdiği, SVM ve yapay sinir ağlarını ders kapsamı dışı olduğu [Yönerge · s.6], boosting'i ise H07'de "süre kalırsa" ek konusu olduğu için seçmedik (D-12). SON ve CV eğitim skorları karşılaştırmayla tutarlı olarak 263 bölgenin ortak satırlarında hesaplanmıştır (D-129):

**Tablo 5.1 · Seçilen regresyon modelleri (K1–K5 çapraz doğrulama ve SON eğitim, 263 bölge ortak satırları)**

| Model (Deney) | Seçilen ayarlar ve hedef | CV MAE $\pm$ ss | CV işaretli hata | CV eğitim MAE | SON eğitim MAE | SON işaretli hata |
|---|---|---|---|---|---|---|
| Regresyon ağacı (A5-028) | `max_depth = 10`, `min_samples_leaf = 50`, `log1p` | 3,2971 $\pm$ 0,2354 | +0,0417 | 2,9313 | 2,9204 | $-0,5287$ |
| Regresyon ormanı (A5-053) | 100 ağaç, `min_samples_leaf = 5`, `max_features = 0,33`, `log1p` | 2,8942 $\pm$ 0,2050 | $-0,1742$ | 1,9775 | 1,9572 | $-0,5192$ |

Her iki modelde de `log1p` dönüşümü ham hedefi geçti (en iyi ham orman A5-051: CV MAE $3,0193 \pm 0,2526$), ancak geri dönüşümde SON eğitiminde ağaçta $-0,53$ (`−0,5287`), ormanda $-0,52$ (`−0,5192`) biniş/saatlik az tahmin eğilimi oluştu. Regresyon ormanında CV eğitim MAE ($1,9775$) ile CV doğrulama MAE ($2,8942$) arasında $0,92$ biniş/saatlik (eğitim MAE'sinin yaklaşık %46'sı kadar) belirgin bir aşırı öğrenme (varyans) açığı vardır [H09-sunum · s.46]; buna ek olarak seçilen her iki parametre de ızgaranın ucunda kalmış (`max_features = 0,33` sade uç, `min_samples_leaf = 5` karmaşık uç) ve bütçe nedeniyle ızgara genişletilmemiştir (D-116). Ayrıca 493 yapraklı regresyon ağacının üretebildiği en yüksek tahmin 464,2 biniş/saat iken SON eğitimindeki en yüksek gerçek değer 723'tür; ağaç tabanlı modeller eğitim aralığı dışına çıkamaz [H07-ders-notu · s.7] (D-12).

### 5.5 Sınıflandırma modelleri

Yoğun saat sınıflandırmasında budanmış karar ağacı (`DecisionTreeClassifier`; 24 aday: `max_depth` $\{3, 4, 5, 6, 8, 10\} \times$ `ccp_alpha` $\{0,001; 0,0005; 0,0001; 0\}$; 120 fit) ve 100 ağaçlı rastgele orman (`RandomForestClassifier`; 4 aday: `min_samples_leaf` $\{20, 5\} \times$ `max_features` $\{\text{sqrt}, 0,33\}$, $\sqrt{p}$ alt kümesi [ek okuma; H07-detay · s.4]; 20 fit) kurduk (D-13, D-117, D-118). Dengesiz sınıfta dersin pratik sırasını (eşik $\to$ `class_weight = "balanced"` $\to$ yeniden örnekleme [H07-ders-notu · s.10; H09-sunum · s.49–50]) izleyerek her aday için 19 karar eşiğini ($\tau \in \{0,05; 0,10; \dots; 0,95\}$, olasılık $\ge \tau \to$ yoğun) taradık ve seçim kipi (a) ile 263 bölgedeki K1–K5 ortalama F2'sini en büyükleyen $(\text{ayar}, \tau)$ çiftini dondurduk (D-102, D-119, D-120, D-121, D-129). Ayarı yalnızca aktif bölgelerde ortalama kesinlik (AP) ile, eşiği ise 263 bölgede F2 ile seçen (b) kipini iki farklı kapsam ve ölçüt yarattığı için seçmedik (D-121):

**Tablo 5.2 · Seçilen sınıflandırma modelleri (K1–K5 çapraz doğrulama ve SON eğitim, 263 bölge ortak satırları)**

| Model (Deney) | Seçilen ayarlar ve $\tau$ | CV F2 $\pm$ ss | CV duyarlılık | CV kesinlik | CV MCC | CV eğitim F2 | SON eğitim F2 |
|---|---|---|---|---|---|---|---|
| Sınıflandırma ağacı (A5-081) | `max_depth = 10` (gerçek 9, 32 yaprak), `ccp_alpha = 0,0005`, $\tau = 0,45$ | 0,6172 $\pm$ 0,0852 | 0,8173 | 0,3197 | 0,4240 | 0,6404 | 0,6350 |
| Sınıflandırma ormanı (A5-085) | 100 ağaç, `min_samples_leaf = 20`, `max_features = 0,33`, $\tau = 0,40$ | 0,6416 $\pm$ 0,0777 | 0,8106 | 0,3563 | 0,4596 | 0,7299 | 0,7314 |

Orman, ortalama CV F2'de ağacı $+0,0244$ puan geçse de eğitim F2 ($0,7314$) ile CV F2 ($0,6416$) arasında 0,09 puanlık aşırı öğrenme (varyans) açığı göstermiştir; ayrıca ağaçta `max_depth = 10` (karmaşık uç), ormanda ise `min_samples_leaf = 20` (sade uç) ve `max_features = 0,33` (karmaşık uç) ızgara sınırlarında kalmıştır. F2 duyarlılığa ağırlık verdiği için kesinlik her iki modelde de düşüktür (%31,97 ve %35,63); K1 doğrulamasında (15 Ocak tatil) F2 en düşük düzeye (ağaç $0,5105$, orman $0,5412$) inmiştir.

![](sekil/adim5_tau_egrisi.png)  
**Şekil 5.1 · Seçilen sınıflandırma ağacı ve ormanının karar eşiği ($\tau$) eğrileri (K1–K5 ortalaması, 263 bölge).** *Okuma:* Her iki modelde de $\tau$ düştükçe duyarlılık artıp kesinlik düşerken F2, dondurulmuş eşiklerde (ağaçta $0,45$, ormanda $0,40$) tepesine ulaşmakta; ağaçta $\tau = 0,95$ noktasında pozitif tahmin kalmadığı için kesinlik ve F2 sıfıra inmektedir.

### 5.6 Ek denemeler

Dondurulmuş ayarlarla K1–K5'te hareketli ortalamaların ve haftalık geçmişin katkısını sınamak için üç öznitelik varyantı (30 fit) ile yoğun oranı %14,22 $<$ %15 koşulunun tetiklediği SMOTE denemesini (5 fit) çalıştırdık (D-08, D-09, D-105, D-122, D-123). Yeniden örnekleme (`SMOTE`, $k = 5$) yalnızca eğitim katında `imblearn` boru hattıyla uygulandı; doğrulama ve test asla dengelenmedi (S5 [H09-sunum · s.49–50]):

**Tablo 5.3 · Ek öznitelik varyantları ve SMOTE denemesi (K1–K5 çapraz doğrulama, 263 bölge)**

| Deneme (Deney) | Kapsam / fark | CV ölçütü $\pm$ ss | Eşli fark (varyant $-$ ana) |
|---|---|---|---|
| Reg. ağacı V1: MA'sız (A5-054) | 21 sütun (`ma_3`, `ma_24`, `roll_std_24h` yok) | MAE 3,2770 $\pm$ 0,2049 | $-0,0201 \pm 0,0457$ |
| Reg. ağacı V2: lag modeli (A5-055) | 19 sütun (tüm pencere sütunları ve `lag1_fark` yok) | MAE 3,2835 $\pm$ 0,2002 | $-0,0136 \pm 0,0450$ |
| Reg. ağacı duyarlılık (A5-056) | 21 sütun (`lag_168`, `ma_168`, `lag1_fark` yok; eğitim 2 Ocak) | MAE 3,3388 $\pm$ 0,1583 | $+0,0417 \pm 0,2183$ |
| Reg. ormanı V1: MA'sız (A5-057) | 21 sütun (`ma_3`, `ma_24`, `roll_std_24h` yok) | MAE 2,8870 $\pm$ 0,2016 | $-0,0072 \pm 0,0114$ |
| Reg. ormanı V2: lag modeli (A5-058) | 19 sütun (tüm pencere sütunları ve `lag1_fark` yok) | MAE 2,9105 $\pm$ 0,2264 | $+0,0163 \pm 0,0735$ |
| Reg. ormanı duyarlılık (A5-059) | 21 sütun (`lag_168`, `ma_168`, `lag1_fark` yok; eğitim 2 Ocak) | MAE 2,9548 $\pm$ 0,2107 | $+0,0606 \pm 0,1972$ |
| Sınıf. ağacı + SMOTE (A5-088) | Yalnız eğitim katında SMOTE ($k = 5$), $\tau = 0,30$ | F2 0,6031 $\pm$ 0,0784 | $-0,0141$ (ortalamalar farkı; eşli ss çıktıda yok) |

Beklenmedik biçimde V1 (MA'sız) her iki modelde de ana modelden çok hafif düşük MAE üretti; yani kısa dönem hareketli ortalamaların net bir iyileştirme sağladığı gösterilemedi, ancak tüm varyant farkları katlar arası standart sapma içinde kaldığı için belirleyici değildir [H09-sunum · s.51] (D-122). Duyarlılık profilinde ortalama MAE yükselse ve işaretli hata ağaçta $-0,56$ (`−0,5634`), ormanda $-0,57$ (`−0,5695`) düzeyine gerilese de eşli fark katlar arası standart sapmanın oldukça içinde kalmış ve K4 katında tersine dönmüştür (ağaçta $3,3248$ vs $3,6338$; ormanda $2,9135$ vs $3,1608$); dolayısıyla 168 saatlik geçmişin net katkısı bu veride belirleyici değildir [H09-sunum · s.51]. SMOTE denemesi CV F2'yi $0,6172$'den $0,6031$'e düşürdüğü için —ve standart SMOTE one-hot sütunlarda 0–1 arası yapay ara değerler ürettiğinden (`SMOTENC` [ders dışı terim] kullanılmadı)— ana modele alınmadı (D-105).

### 5.7 Yapılmayanlar ve nedeni

Proje takvimi ve çalışma süresi kısıtı nedeniyle üç ek adım uygulanmadı ve sınırlılık olarak kaydedildi: (1) 263 bölgeli one-hot kodlama CV alternatifi (D-125), (2) D-12'de "süre kalırsa" koşuluna bağlı tutulan ölçekli kNN regresyonu —24 boyutta mesafe maliyeti ve kat içi öznitelik seçimi gerektirdiğinden [H08-sunum · s.29–31]— (D-126) ve (3) permütasyon önemi [ek okuma; H07-detay · s.5–6] (D-127).

### 5.8 Deney günlüğü ve tekrar üretilebilirlik

Çoklu denemeyi şeffaf tutmak amacıyla [H01-ders-notu · s.7, s.21, s.25] toplam 91 yapılandırmayı (59 regresyon, 32 sınıflandırma; sınıflandırmada 608 $(\text{ayar}, \tau)$ çifti) kimlik, parametre, kat skorları ve süre bilgileriyle deney günlüğüne kaydettik (D-94). Tüm rastgele süreçler tek merkezden sabit `tohum = 42` ile yönetildi (D-101 [H09-sunum · s.56]). Adım 5 gerçek veride farklı günlerde temiz oturumlarda baştan sona yeniden çalıştırıldı (defter v8 10 Aralık; v9 ve v10 11 Aralık) ve 91 deneyin bütün sonuçları birebir aynı üretildi.

### 5.9 Öznitelik önemi (MDI)

Dört son modelin SON eğitimindeki ortalama saflık azalması (MDI) [ek okuma; H07-detay · s.5] değerlerini, 5.1'deki ilişkili çiftler nedeniyle tek tek sütunlar yerine altı öznitelik grubunda topladık (D-96).

![](sekil/adim5_mdi_onemi.png)  
**Şekil 5.2 · Dört son modelde öznitelik gruplarına göre MDI önemi (SON eğitimi).** *Okuma:* Regresyon modelleri büyük ölçüde `gecikme` grubuna (ağaçta $0,933$, ormanda $0,706$; ormanda ek olarak `pencere` $0,234$) dayanırken, bölge başına yüzdelik sınırla kurulan sınıflandırmada `lag1_fark` tek başına ağacın $0,705$'ini (ormanda $0,303$, `pencere` $0,304$, `gecikme` $0,225$, `takvim` $0,149$) taşımakta, ilçe ve hizmet one-hot grupları ise tüm modellerde $\le 0,025$ kalmaktadır.

Bu dağılım, sınıflandırmada "bölgenin olağan düzeyinden sapma" sinyalinin öne çıktığını doğrulasa da MDI'nin üç ciddi sınırı vardır: eğitim verisinde hesaplandığı için genelleme gücünü doğrudan ölçmez [ek okuma; H07-detay · s.5], çok sayıda bölme eşiği sunan sürekli/yüksek kardinaliteli sütunlara ikili one-hot sütunlara kıyasla eğilimlidir [ders dışı açıklama] ve 9 ilişkili çiftin (5'i aynı grupta, 4'ü farklı gruplarda) önemi aralarında bölüşmesi nedeniyle gruplar arası küçük farklar kesin sıralama sayılmaz [H07-ders-notu · s.11]. Önem hiçbir biçimde neden-sonuç ilişkisi göstermez [H07-ders-notu · s.11]; permütasyon önemi de yapılmadığından (D-127) bu bulgu yalnızca betimsel destek olarak okunmalıdır.

### 5.10 Açıklanabilir model

Yönerge, modellerden en az birinin kararını insan diline çevirmemizi istiyor [Yönerge · s.4]. Asıl sınıflandırma ağacı 9 derinlik ve 32 yaprakla okunamayacak kadar büyük. Bu yüzden kuralları ayrı, sığ bir **sunum ağacından** okuduk (D-124). Sunum ağacı asıl ağaçla aynı budama katsayısını (`ccp_alpha = 0,0005`) kullanır. Derinliği ve eşiği K1–K5'te aynı F2 kuralıyla seçildi: derinlik 4, $\tau = 0,30$ (A5-091). CV F2'si $0,5930 \pm 0,0825$, asıl ağacınki $0,6172 \pm 0,0852$. Yani okunabilirlik için yaklaşık 0,02 F2 veriyoruz. Sunum ağacı asıl model değildir, hükme girmez. Testte F2 0,6121 ve duyarlılık 0,9048 verdi (Bölüm 6).

Sunum ağacının `export_text` çıktısındaki ilk bölme `lag1_fark = lag_1 − ma_168` üzerindedir. Bu öznitelik, bölgenin geçen saatteki binişinin o bölgenin son bir haftalık saatlik ortalamasından ne kadar saptığını ölçer. Kural seçiminde kapsamaya göre iki "yoğun" ve bir "yoğun değil" yaprağı aldık (D-144). Kapsama ve oranlar SON eğitiminde, aktif 191 bölgede ölçüldü (taban yoğun oranı %14,2):

| Kural | EĞER | İSE | Kapsama | Gerçek yoğun oranı | Lift |
|---|---|---|---|---|---|
| K-A | geçen saatin binişi haftalık ortalamanın 3,90 ile 57,03 üstünde **ve** 3 saat önceki biniş ≤ 88 | yoğunluk uyarısı (skor 0,85) | 5.006 satır (%6,4) | %49,2 | 3,46 |
| K-B | geçen saatin binişi haftalık ortalamanın en çok 5,93 altında, en çok 0,91 üstünde **ve** saat ≥ 05:00 **ve** haftalık ortalama > 0,31 | yoğunluk uyarısı (skor 0,51) | 22.503 satır (%28,9) | %14,5 | 1,02 |
| K-C | geçen saatin binişi haftalık ortalamanın 0,08'den fazla altında **ve** saat ≤ 04:00 | uyarı yok (skor 0,06) | 14.193 satır (%18,2) | %1,0 | 0,07 |

"Skor" yaprağın ağırlıklı sınıf payıdır, gerçek bir olasılık değildir. Model $\tau = 0,30$'un üstünde uyarı verir.

**Model şu durumda şunu diyor, çünkü…**

* **K-A:** "Bir bölgede geçen saat haftalık olağan düzeyin belirgin üstüne çıktıysa ve bölge zaten çok büyük değilse, bu saat için yoğunluk uyarısı ver. Çünkü bu durumdaki saatlerin yaklaşık yarısı gerçekten yoğun geçti, bu oran tabanın 3,5 katı." Kuralın iş anlamı şu: ani bir yükseliş bir sonraki saate taşınıyor. 3 saat önceki binişe konan üst sınır, zaten sürekli yoğun olan büyük bölgeleri ayırıyor. Bu bölgelerde 3,90'lık bir sapma olağan dalgalanmadır.
* **K-C:** "Gece 00:00–04:00 arasında, geçen saat haftalık ortalamanın altında kaldıysa uyarı verme. Çünkü bu saatlerin yalnız %1'i yoğun." Kural tek başına eğitim satırlarının %18'ini güvenle eler.
* **K-B dürüst okunmalı:** Lift 1,02, yani bu yaprak tabandan neredeyse hiç ayırt edici değil. Model bu satırlarda uyarı veriyor, çünkü $\tau = 0,30$ düşük tutuldu: F2 duyarlılığı öne aldığı için kaçırmak yerine fazla uyarmayı seçiyoruz (D-15). Sunum ağacının CV kesinliğinin düşük kalmasının (%26) bir nedeni bu yapraktır.

Asıl ağaçtan da aynı yönde kurallar çıktı. Örneğin "geçen saat haftalık ortalamanın 0,91–3,90 üstünde, haftalık ortalama > 0,44 ve son 3 saatin ortalaması ≤ 39,17 ise uyarı ver" kuralı 4.709 satırı kapsıyor (%29,9 yoğun, lift 2,10). Regresyon ağacından okunan karşılaştırma kuralı ağacın tavanını gösterir: "geçen saat ≥ 337 ve geçen haftanın aynı saati ≥ 391 ise tahmin 464,2 biniş/saat". 90 satırlık bu yaprakta gerçek ortalama 472,2'dir. Ağaç bu değerin üstünü hiçbir saatte tahmin edemez (D-12).

**Kaynak hücreler:** 5.9a (sunum ağacı seçimi), 5.9b (`export_text` ve kurallar), 5.9c (regresyon kuralı).

### Bu bölümde neye güvenmiyoruz (Bölüm 5)

* **Kısa eğitim penceresi, tatil sınırı ve katlar arası oynaklık (D-24 m.6, m.8):** 7 günlük ısınma dönemi yüzünden eğitim bloğu 17 gün, ilk doğrulama katı K1 ise yalnızca 7 günlük eğitimle kurulmaktadır; K1 doğrulamasının 15 Ocak tatiline denk gelmesi yoğun oranını %6,88'e, ağaç F2'sini $0,5105$'e çekmiş ve test haftasında tatil bulunmadığından tatil etkisi tam ölçülememiştir.
* **Zirvede az tahmin riski, model tavanı ve varyans açığı (D-24 m.9):** Ağaç ve orman eğitimdeki en yüksek değerin üstüne çıkamaz; regresyon ağacının tavanı 464,2 biniş/saat (eğitim maksimumu 723), `log1p` geri dönüşümünün SON eğitim işaretli hatası ağaçta $-0,53$, ormanda $-0,52$ biniş/saat ve regresyon ormanının eğitim–CV MAE farkı $0,92$ biniş/saattir.
* **Sınıf sınırı ve ızgara uçları (D-24 m.12, D-116–D-118):** Bölge başına $Q_{0,75}$ ve en az 2 biniş sınırı grubun seçimidir ($Q_{0,90}$'da CV F2 $0,4486$'ya düşmektedir); ayrıca orman ve sınıflandırma ağacında seçilen bazı ayarlar ızgara ucunda kalmış, 263 one-hot, kNN ve permütasyon önemi süre nedeniyle sınanamamıştır.

**Kaynak hücreler:** Adım 5 Colab çıktıları (`Adim5_ciktilar.md`) — 5.0, 5.0b, 5.1–5.8, 5.9c, 5.9d, 5.10, 5.11. 5.9a–5.9c hücreleri 5.10'un kaynağıdır.

---

## 6 · Değerlendirme

### 6.1 Ölçüt seçimi ve gerekçesi

**Regresyon.** Ana ölçüt ortalama mutlak hatadır (MAE). Filo merkezine hatayı kendi biriminde, "saatte kaç biniş" olarak söyler [H09-sunum · s.52]. Büyük hataları daha ağır cezalandıran RMSE yardımcı ölçüttür. Ağaç tabanlı modellerin zirvede az tahmin eğilimini yönüyle görmek için işaretli ortalama hatayı (tahmin − gerçek; eksi değer az tahmin) da raporluyoruz. Hücrelerin %61,1'i sıfır olduğu için MAPE sıfıra bölünür, kullanılmadı (D-15). R² yalnız yardımcıdır, çünkü bölgeler arasındaki hacim farkını da açıkladığı için yüksek çıkar. Testte yalnız bölge ortalamasını veren B2b tabanı bile 0,60 alıyor.

**Sınıflandırma.** Yoğun sınıf dengesiz: test haftasında 263 bölgede saatlerin %11,03'ü (4.872 / 44.184), aktif bölgelerde %15,02'si yoğun. Hepsine "yoğun değil" diyen bir model %89 doğruluk alır ama tek bir yoğun saati yakalamaz. Bu yüzden doğruluk ana ölçüt olamaz [H09-sunum · s.15, s.57]. Hangi hatanın daha pahalı olduğuna bakarak seçtik [H09-sunum · s.8]. Yoğun bir saati kaçırmak (yanlış negatif, YN) yolcu ve gelir kaybıdır. Gereksiz araç göndermek (yanlış pozitif, YP) ise yakıt ve boş dolaşma maliyetidir. Biz YN'yi daha pahalı kabul ettik. Bu yüzden ana ölçüt duyarlılığa iki kat ağırlık veren **F2**'dir [H09-sunum · s.10–11] (D-15). Yanında karışıklık matrisi, duyarlılık, kesinlik, rastgele tahminde 0 veren MCC [H09-sunum · s.16], ROC ve PR eğrilerini veriyoruz. Bu maliyet oranını sayıyla ölçmedik, F2 bir iş varsayımına dayanır.

### 6.2 Doğrulama düzeni ve test haftasının tek açılışı

Zaman serisinde karıştırmalı k-katlı çapraz doğrulama geleceği geçmişe sızdırır [H09-sunum · s.37]. Bu yüzden k-katlı doğrulamayı zaman sırasına uyarladık. Bütün ayarlar, hedef dönüşümü ve karar eşiği $\tau$, 8–24 Ocak içindeki **K1–K5** genişleyen pencere katlarında (5 × 48 saat) seçildi. **R1–R3** katları (3 × 72 saat) yalnız sağlamlık kontrolüdür, burada hiçbir şey seçilmez (D-05, D-06). Model sıralaması iki düzende de aynı çıktı. Regresyonda MAE sırası orman (2,89 → 2,92) < ağaç (3,30 → 3,31) < B3 (3,73 → 3,64) < B1 (4,14 → 4,21). Sınıflandırmada F2 sırası orman (0,64 → 0,66) > ağaç (0,62 → 0,64) > kalıcılık (0,47 → 0,50).

Test haftası (25–31 Ocak) bütün seçimler dondurulduktan sonra 6.3 hücresinde **bir kez** açıldı. Bunu kodla kanıtlıyoruz:

- Adım 5 boyunca bir test kilidi bütün girdi zamanlarının 25 Ocak öncesinde kaldığını denetledi.
- Adım 6'da bir bayrak aynı oturumda ikinci açılışı engelliyor.
- Açılış saati `test_acilis_kaydi.csv`'ye yazılıyor.
- Modellerin parmak izi (sabit 2.000 eğitim satırındaki tahminleri) açılıştan önce ve sonra karşılaştırılıyor.

Birincil modeller (regresyon ve sınıflandırma ormanı) test açılmadan önce seçildi (D-150). Testte eşik ya da model değiştirmek iyimser yanlılık yaratırdı [H09-sunum · s.43–44]. Defter sonradan dört kez temiz oturumda baştan sona çalıştırıldı (v9–v12). Her seferinde aynı dondurulmuş modeller yeniden üretildi, test sayıları değişmedi.

### 6.3 Taban çizgisi karşılaştırması (k1 ek çıktısı)

Yönerge, k1 çözüm satırındaki üç yolun "geçen saatin talebi" tabanıyla aynı bölmede, tek tabloda karşılaştırılmasını istiyor [Yönerge · s.29]. Üç yol şunlar: gecikmeli öznitelikler, hareketli ortalama ve en az iki model. Bütün satırlar 263 bölgenin aynı test satırlarında, biniş/saat ölçeğindedir:

**Tablo 6.1 · Regresyon: tabanlar, hareketli ortalama, gecikme modeli ve iki model (test haftası, 44.184 satır)**

| Yöntem | Çözüm yolu | CV MAE (K1–K5) | Test MAE | Test RMSE | Test işaretli hata | B1'e göre |
|---|---|---|---|---|---|---|
| **B1 · geçen saatin talebi** | zorunlu taban | 4,1424 | **4,2999** | 14,68 | +0,01 | — |
| B2a · genel ortalama | taban | 24,4841 | 25,0766 | 49,88 | −0,65 | +%483,2 |
| B2b · bölgenin eğitim ortalaması | taban | 9,7416 | 9,8757 | 31,55 | −0,65 | +%129,7 |
| B3 · geçen haftanın aynı saati | taban | 3,7304 | 2,9394 | 10,21 | −0,38 | −%31,6 |
| MA3 · son 3 saatin ortalaması | 2) hareketli ortalama | 5,7848 | 6,0937 | 21,11 | +0,01 | +%41,7 |
| MA24 · son 24 saatin ortalaması | 2) hareketli ortalama | 9,5335 | 9,8052 | 30,97 | +0,04 | +%128,0 |
| Regresyon ağacı · yalnız gecikmeler (V2) | 1) gecikme | 3,2835 | 3,0251 | 10,63 | −0,21 | −%29,6 |
| Regresyon ormanı · yalnız gecikmeler (V2) | 1) gecikme | 2,9105 | 2,6659 | 9,17 | −0,36 | −%38,0 |
| Regresyon ağacı · ana (açıklanabilir) | 3) model | 3,2971 | 3,0303 | 10,69 | −0,21 | −%29,5 |
| **Regresyon ormanı · ana (birincil)** | 3) model | 2,8942 | **2,6447** | 9,10 | −0,37 | **−%38,5** |

**Tablo 6.2 · Sınıflandırma (test haftası, 263 bölge; dondurulmuş $\tau$)**

| Yöntem | $\tau$ | F2 | Duyarlılık | Kesinlik | MCC | AP (aktif) | ROC-AUC (aktif) |
|---|---|---|---|---|---|---|---|
| Hepsi çoğunluk (= 0) | — | 0,0000 | 0,0000 | — | 0,0000 | — | — |
| Hepsi yoğun (= 1, referans) | — | 0,3826 | 1,0000 | 0,1103 | 0,0000 | — | — |
| **Kalıcılık (geçen saat yoğun muydu)** | — | **0,5022** | 0,5023 | 0,5018 | 0,4403 | — | — |
| Sınıflandırma ağacı (açıklanabilir) | 0,45 | 0,6424 | 0,8181 | 0,3455 | 0,4465 | 0,5177 | 0,8592 |
| **Sınıflandırma ormanı (birincil)** | 0,40 | **0,6768** | **0,8463** | 0,3758 | 0,4873 | 0,6603 | 0,8919 |
| Sunum ağacı (5.10, asıl model değil) | 0,30 | 0,6121 | 0,9048 | 0,2668 | 0,3862 | 0,4678 | 0,8366 |

**Okuma.** İki model de zorunlu tabanı açık farkla geçti. Orman B1'den %38,5, ağaç %29,5 düşük MAE veriyor. Sınıflandırmada orman kalıcılık tabanının F2'sini 0,17 puan geçiyor. Ama **en güçlü taban B1 değil, B3**: geçen haftanın aynı saati, test MAE 2,9394. Orman B3'ü %10,0 geçiyor. Açıklanabilir ağaç ise testte B3'ün %3,1 **gerisinde** kalıyor (3,0303). Bunu gizlemiyoruz. Ağaç CV'de B3'ü %11,6 geçiyordu (3,30 / 3,73). Fark B3'ün CV'deki zayıflığından geliyor: 15 Ocak tatili K1'in doğrulamasına düşüyor, bir hafta sonra da K4'te B3'ün girdisi oluyor. Bu iki katta B3 bozuluyor (K1 4,10; K4 4,36). Test haftasından önceki hafta tatilsiz olduğu için B3 testte güçleniyor.

Çözüm yollarının katkısı ayrıca okunmalı. Hareketli ortalama tek başına bir tahminci olarak B1'den kötü: MA3 +%41,7, MA24 +%128,0. Ağaç ve ormana hareketli pencereleri eklemek de belirgin kazanç getirmedi. Yalnız gecikmelerle kurulan V2 modelleri ana modellerle neredeyse aynı (ağaç 3,0251 / 3,0303; orman 2,6659 / 2,6447). CV'deki eşli farklar da katlar arası sapmanın içinde (Bölüm 5.6). Kazancın asıl kaynağı tek bir gecikmeyi kopyalamak yerine birden çok gecikmeyi (1, 2, 3, 24, 168 saat) ve takvimi birlikte kullanan modeldir.

### 6.4 Karışıklık matrisi ve ROC / PR eğrileri

![](sekil/adim6_karisiklik_matrisi.png)  
**Şekil 6.1 · Test haftası karışıklık matrisleri (263 bölge, 44.184 satır).** *Okuma:* Orman 4.872 yoğun saatin 4.123'ünü yakalıyor (YN 749). Bunun bedeli 6.848 yanlış alarm. Kalıcılık tabanı yanlış alarmı 2.429'a indiriyor ama 2.425 yoğun saati kaçırıyor. F2'nin YN'yi YP'den ağır tartması bu takası ormandan yana çeviriyor.

![](sekil/adim6_roc_pr.png)  
**Şekil 6.2 · Test ROC ve PR eğrileri (aktif 191 bölge), dondurulmuş $\tau$ noktaları işaretli.** *Okuma:* ROC-AUC ormanda 0,89, ağaçta 0,86. Dengesiz sınıfta daha bilgilendirici olan PR eğrisinde AP ormanda 0,66, ağaçta 0,52 [H09-sunum · s.24, s.29]. Eğriler yalnız aktif bölgelerde çiziliyor. Düşük hacimli 72 bölgede sınıflandırıcı kurulmadığı için olasılık yok, eşik taranamaz (D-152). Karışıklık matrisi ve F2 ise 263 bölgenin tamamında hesaplanıyor.

### 6.5 Başarı hükmü (D-26)

Proje başında dondurulan üç koşul birincil modellerle test haftasında sınandı:

| Koşul | Eşik | Ölçülen | Marj | Sonuç |
|---|---|---|---|---|
| Test MAE ≤ 0,90 × B1 MAE | 3,8699 | 2,6447 | −1,23 | GEÇTİ |
| Duyarlılık ≥ 0,80 ($\tau = 0,40$) | 0,80 | 0,8463 | +0,046 | GEÇTİ |
| F2 ≥ kalıcılık F2 + 0,05 | 0,5522 | 0,6768 | +0,125 | GEÇTİ |

**Hüküm: 3/3 BAŞARILI.** Açıklanabilir ağaç da betimsel olarak üç koşulu geçiyor (3,0303; 0,8181; 0,6424). En dar marj duyarlılıkta: eşik 0,85 olsaydı ikinci koşul geçmezdi.

**Hükmün sınırı.** 3/3 hükmünü büyük ölçüde Manhattan taşıyor. Test haftasındaki yoğun saatlerin %56'sı orada (2.728 / 4.872) ve Manhattan'da duyarlılık 0,94. Alt gruplara inince tablo değişiyor (Tablo 6.3).

### 6.6 Alt gruplar ve eşitlik

**Tablo 6.3 · Birincil modelin ilçe ve hacim katmanına göre test sonuçları**

| Grup | Bölge | Yoğun saat | Yakalanan | Duyarlılık | F2 | MAE orman | MAE B1 |
|---|---|---|---|---|---|---|---|
| Manhattan | 69 | 2.728 | 2.572 | 0,9428 | 0,8142 | 8,2362 | 13,8962 |
| Brooklyn | 61 | 1.016 | 794 | 0,7815 | 0,5800 | 0,5282 | 0,6177 |
| Queens | 69 | 862 | 643 | 0,7459 | 0,5220 | 1,1988 | 1,7459 |
| Bronx | 43 | 257 | 114 | **0,4436** | 0,3525 | 0,2734 | 0,3091 |
| EWR | 1 | 9 | 0 | **0** | 0 | 0,3720 | 0,4048 |
| Staten Island | 20 | 0 | 0 | tanımsız | — | 0,0092 | 0,0095 |
| Hacim: ilk 10 | 10 | 411 | 399 | 0,9708 | 0,8203 | 21,9966 | 39,1458 |
| Hacim: orta | 181 | 4.410 | 3.724 | 0,8444 | 0,6692 | 2,5938 | 4,0520 |
| Hacim: düşük | 72 | 51 | 0 | **0** | 0 | 0,0848 | 0,0835 |

![](sekil/adim6_esitlik_hata.png)  
**Şekil 6.3 · Hacim katmanı ve ilçeye göre test MAE ve işaretli hata.** *Okuma:* MAE'nin bölgenin hacmiyle büyüdüğü görülüyor. Düşük hacimli bölgelerin küçük MAE'si modelin orada iyi olduğunu değil, orada az biniş olduğunu gösterir.

Bronx'ta yoğun saatlerin yarısından fazlası kaçırılıyor. Düşük hacimli 72 bölgede 51 yoğun saatin hiçbiri yakalanmıyor. Bu bölgelerde model kurmadık, kural pratikte her saat "yoğun değil" diyor (D-04, D-13). EWR'de 9 yoğun saatin hiçbiri yakalanmıyor, 7 yanlış alarm veriliyor. Duyarlılığı 0 yazdık, "ölçülemedi" demedik. Gerçekten yakalanmadı. Yalnız payda sıfır olduğunda (Staten Island, test haftasında yoğun saat yok) değer tanımsız kalıyor (D-153). Regresyonda düşük hacim katmanında model (bölge ortalaması) B1'den çok az kötü: 0,0848 / 0,0835. Bu sonuçlar hükmü değiştirmiyor, ama Bölüm 9'daki etik değerlendirmenin dayanağı bunlar.

### 6.7 Zirvede az tahmin ve günlük hata

![](sekil/adim6_saatlik_hata.png)  
**Şekil 6.4 · Test haftası şehir geneli saatlik talep: gerçek, B1, ağaç ve orman.** *Okuma:* Modeller günlük döngüyü izliyor. B1 her dönüşü bir saat geriden yakalıyor. Zirvelerde iki model de biraz altta kalıyor.

Testte eğitim maksimumunu (723) aşan hücre yok, test maksimumu 696. Yani az tahmin eğitim aralığının dışına çıkmaktan gelmiyor. İki nedeni var. Birincisi regresyon ağacının yaprak tavanı (464,2). Bu tavanı aşan 33 hücrede ağaç ortalama 100,2, orman 75,6 biniş/saat eksik tahmin ediyor. İkincisi genel eğilim: haftalık toplamda orman %2,31, ağaç %1,36 eksik tahmin ediyor, B1 ise +%0,07. Ayın en yoğun iki günü test haftasında: 27 Ocak 108.837, 25 Ocak 108.825. 27 Ocak'ta orman 5.033 biniş eksik tahmin ediyor. Temiz ızgarada test haftası eğitim dönemine göre %4,27 yoğun.

### 6.8 Kayıt filtrelerinin etkisi (D-25 duyarlılığı)

Sıfır mesafeli kayıtları (−55.164 biniş) ya da eşsiz negatif tutarlı kayıtları (−6.456 biniş) dışlayan iki veri sürümünde birincil modeller aynı ayarlarla yeniden eğitildi. Model/B1 MAE oranı 0,6151 / 0,6117 / 0,6138, test F2 0,6768 / 0,6826 / 0,6789 çıktı. "F2 − kalıcılık" farkı üç sürümde de 0,17 civarında, eşiğin (+0,05) çok üstünde. Kayıt filtreleri kararı değiştirmiyor.

### Bu bölümde neye güvenmiyoruz (Bölüm 6)

* **Başarı hükmü ortalamadır, alt gruplarda tutmuyor (D-24 m.11, m.15):** 3/3 hükmünü Manhattan taşıyor. Bronx (0,44), Queens (0,75) ve Brooklyn (0,78) duyarlılık eşiğinin altında, düşük hacimli bölgeler ve EWR'de hiçbir yoğun saat yakalanmıyor. Duyarlılık marjı da dar: +0,046.
* **Açıklanabilir ağaç en güçlü tabanı geçemiyor:** B3 testte ağaçtan %3,1 iyi. Kural okuduğumuz model, geçen haftanın aynı saatini kopyalamaktan daha iyi değil. B3'ün CV'deki zayıflığı tek bir tatilden geliyor.
* **Tek test haftası:** Hüküm 7 günlük tek bir pencereye dayanıyor. Bu haftada tatil yok, eğitimden %4,27 daha yoğun. Başka bir hafta başka bir sıralama verebilir (D-24 m.7).
* **Kesinlik düşük:** Ormanın her 3 uyarısından yaklaşık 2'si boşa çıkıyor (kesinlik 0,38). YP maliyeti küçük kabul edildiği için bu seçildi, ama sahada uyarı yorgunluğu yaratabilir.

**Kaynak hücreler:** Adım 6 Colab çıktıları: 6.1–6.11 (`Adim6_ciktilar.md`, `a6_model_ozet.csv`, `test_acilis_kaydi.csv`). Power BI Sayfa 3 (Model) ve Sayfa 4 (Eşitlik).

---

## 7 · Kümeleme: bölgelerin talep profilleri

### 7.1 Ne kümeledik, neden

Analiz birimi bölgedir. Soru şu: hangi bölgelerin talebi günün ve haftanın aynı saatlerinde, aynı türde yolculuklarla oluşuyor? (D-17). Yalnız aktif 191 bölgeyi kümeledik. Düşük hacimli 72 bölgede saat payları ayda birkaç yolculuktan hesaplanacağı için güvenilmez. Bu bölgeler Power BI'da "kümelenmedi" etiketiyle görünür (D-04, D-139). Her bölge için sekiz öznitelik yalnız **8–24 Ocak** penceresinden hesaplandı. Test haftası kullanılmadı.

| Öznitelik | Tanım |
|---|---|
| Beş gün içi pay (00–05, 06–10, 11–15, 16–20, 21–23) | Bölgenin binişlerinin o saat diliminde başlayan payı. Dilimler 24 saati eksiksiz kapsar. |
| Hafta sonu oranı | Hafta sonu günlük ortalaması ÷ hafta içi günlük ortalaması. 15 Ocak tatili hesap dışı (D-130). |
| Medyan mesafe | 100 milden uzun 36 kayıt hariç (D-131). Uzun hatalı kayıtlardan etkilenmesin diye ortalama yerine medyan. |
| Havalimanı payı | Biniş ya da inişi havalimanında olan yolculukların payı (D-17). |

Toplam hacmi bilerek dışarıda bıraktık, yoksa kümeler "büyük / küçük bölge" ayrımına inerdi. Hacmi profillere sonradan ekledik. Öznitelikler z-skoruyla ölçeklendi (D-21). Ölçeklemeden önce en büyük standart sapma medyan mesafedeydi (3,17 mil). Ölçeklemeseydik uzaklığı neredeyse yalnız mesafe belirlerdi [H10-sunum · s.17]. Ölçekleyici yalnız bu 191 bölgenin eğitim penceresi profillerine fit edildi. Küme etiketi tahmin modeline girmiyor, bu yüzden doğrulama ya da test günlerine sızıntı yolu yok. Yöntem k-ortalamalar (k-means), 10 farklı başlatmayla (D-136) [H10-sunum · s.12–14].

### 7.2 Küme sayısının gerekçesi

![](sekil/adim7_k_secimi.png)  
**Şekil 7.1 · Dirsek (SSE) ve siluet eğrileri, k = 2…10.** *Okuma:* SSE'de belirgin bir dirsek yok, eğri düzgün azalıyor. Siluet k = 4'te tepe yapıyor (0,340), k = 5'te sert düşüyor (0,255).

| k | SSE | Siluet | En küçük küme |
|---|---|---|---|
| 2 | 1090,0 | 0,300 | 94 |
| 3 | 830,4 | 0,326 | 15 |
| **4** | **645,4** | **0,340** | **3** |
| 5 | 559,4 | 0,255 | 3 |

Kural siluetin en yüksek olduğu k'yı seçer [H10-sunum · s.22]. Farkı 0,02'den küçük olanlar aday olarak gösterilir (D-132; 0,02 derste geçmez [ders dışı]). k = 4 seçildi, k = 3 aday kaldı. **Siluet 0,340, kümeler zayıf ayrılmış.** Derste Pima örneğindeki 0,357 de "zayıf ayrılmış" diye niteleniyor [H10-sunum · s.24]. Bu yüzden yorumu yalnız silüete değil, kararlılığa da dayandırdık:

* **Başka tohumla yeniden kümeleme:** tohum 42 ile 43 arasında ARI 1,000, etiketler birebir aynı.
* **Başka yöntemle karşılaştırma:** Ward bağlantılı hiyerarşik kümelemeyle ARI 0,609 (orta uyum) [ders dışı, H11] (D-137). ARI iki etiketlemenin ne kadar örtüştüğünü ölçer: 1 aynı, 0 rastgele. Ward havalimanı kümesini birebir, dış ilçe kümesinin 94 bölgesini tek kümede buluyor. Ayrışma merkez kümesinde: Ward bunun 20 bölgesini dış ilçe kümesine katıyor. Gece kümesinin 15 bölgesinden 10'u Ward'da da ayrı bir küme.
* **Havalimanları çıkarılınca (D-138):** Kalan 188 bölgede en iyi k = 3 (siluet 0,327; k = 4'te 0,310). k = 4'ün siluet üstünlüğü kısmen üç havalimanı bölgesinden geliyor.

### 7.3 Segment profilleri

![](sekil/adim7_kume_isi_haritasi.png)  
**Şekil 7.2 · Kümelerin öznitelik profilleri (z-skoru ortalamaları; 0 = aktif bölgelerin ortalaması).**

| Küme | Bölge | Binişin payı | Ayırt edici özellik | Hafta sonu / hafta içi | Medyan mesafe | Örnek bölgeler |
|---|---|---|---|---|---|---|
| **1 · Merkez gündüz–akşam** | 79 | %82,6 | Binişler 11–20 arasında yoğun (%30 + %29) | 0,99 | 1,7 mil | Upper East Side, Midtown Center |
| **2 · Gece hayatı** | 15 | %8,6 | 00–05 payı %28, 21–23 payı %22 | **2,63** | 2,4 mil | West Village, East Village, Greenwich Village South |
| **3 · Havalimanları** | 3 | %7,7 | Havalimanı payı 1, öğleden sonra ve akşam ağırlıklı | 0,90 | **9,5 mil** | JFK, LaGuardia, Newark |
| **4 · Dış ilçe sabah** | 94 | %1,1 | 06–10 payı **%42** | 0,61 | 5,9 mil | Central Harlem North, Hamilton Heights, Crown Heights North |
| kümelenmedi | 72 | — | düşük hacim | — | — | Staten Island'ın 20 bölgesi dahil |

Her küme bir cümleyle:

* **Küme 1:** Manhattan ağırlıklı (79'un 52'si), kısa mesafeli, hafta içi ve hafta sonu aynı yoğunlukta, gün ortası ve akşam talebi taşıyan bölgeler. Şehirdeki binişlerin %83'ü burada.
* **Küme 2:** Hafta sonu günlük talebi hafta içinin 2,6 katı olan, binişlerinin yarısı gece 21:00 ile sabah 05:00 arasında başlayan eğlence bölgeleri.
* **Küme 3:** Yolculuklarının tamamı havalimanına bağlı, uzun mesafeli (medyan 9,5 mil), öğleden sonra ve akşam ağırlıklı üç havalimanı bölgesi.
* **Küme 4:** Brooklyn, Bronx ve Queens ağırlıklı (94'ün 91'i), hafta içi sabah 06–10'da evden çıkışla taksi binen, hafta sonu talebi düşen, binişi az ve yolculukları daha uzun (medyan 5,9 mil) konut bölgeleri.

Küme 3 yalnız üç bölgeden oluşuyor ve küçük küme olarak işaretlendi (D-135). Küçük kümeler tek tek yerleri ele verebilir (Strava [H10-sunum · s.26]). Ama bu üç yer zaten kamuya açık havalimanları olduğu için mahremiyet riski görmüyoruz.

**Neden işe yarar?** Kümeler tahmine girmiyor, ama filo kararına bağlam veriyor. Küme 4'te sabah, Küme 2'de cuma–cumartesi gecesi, Küme 3'te akşam ek araç planlamak farklı vardiya kalıpları demek. Küme etiketi Power BI'da bölge boyutuna bire bir ilişkiyle bağlandı (D-139), böylece her görsel kümeye göre süzülebiliyor.

### Bu bölümde neye güvenmiyoruz (Bölüm 7)

* **Kümeler zayıf ayrılmış (D-24 m.13):** Siluet 0,340. Ward ile uyum orta (ARI 0,609), yani sınırlar yönteme duyarlı. Profiller arasındaki farklar gerçek, ama "dört kesin segment" yerine "dört belirgin eğilim" diye okunmalı.
* **k = 4'ü kısmen havalimanları taşıyor (D-138):** Havalimanları çıkınca en iyi k = 3. Kural k = 4'ü seçti; havalimanlarını ayrı göstermesi yorum açısından da yararlı olduğu için değiştirmedik.
* **Kısa pencere, tek ay:** Profiller 17 günden çıktı. Hafta sonu oranı yalnız 4 hafta sonu gününe dayanıyor.

**Kaynak hücreler:** Adım 7 Colab çıktıları: 7.0–7.7 (`kum_dim.csv`, `kum_profil.csv`).

---

## 8 · Anomali tespiti

### 8.1 Uygunluk ve yöntem

Verimiz düzenli günlük ve haftalık döngüsü olan 744 saatlik bir seri. Elimizde bulguları doğrulayacak bir karşılık var: resmî tatil takvimi. Bu yüzden anomali tespitini uyguladık (D-18). Adım 3'te imkânsız kayıtları temizlemiştik. Burada olağan dışı saatleri silmiyoruz, bulgu olarak yorumluyoruz (D-19).

* **Seri:** şehir genelinde saatlik toplam biniş.
* **Beklenen değer:** geçen haftanın aynı saati (B3). Artık = gerçek − beklenen. Model tahmini kullanmadık. Eğitime çok iyi uyan ormanın artıkları dar çıkardı, testte fazla alarm üretirdi (D-18).
* **Eşik:** yalnız 8–24 Ocak'ın 408 saatlik artığından **1,5 × ÇAA** kuralıyla. Q1 −148,8, Q3 650,2, ÇAA 799,0 → alt sınır **−1.347,2**, üst sınır **1.848,8** biniş/saat. **|z| > 3** kontrol olarak ayrıca uygulandı: ortalama 197,5, ss 956,6 (D-143). Test haftası eşiğe girmedi, yalnız eşikle tarandı.
* **Olay:** aynı gün, aynı yönde, arada normal saat olmayan ardışık işaretli saatler tek olay sayıldı (D-140).

![](sekil/adim8_seri.png)  
**Şekil 8.1 · Şehir geneli saatlik biniş ve bir hafta önceki aynı saat (turuncu: tatil, gri: test haftası).**

![](sekil/adim8_artik_esik.png)  
**Şekil 8.2 · Saatlik artık ve 1,5 × ÇAA eşikleri (eşikler yalnız 8–24 Ocak artıklarından).** *Okuma:* İşaretli noktaların hepsi 8–22 Ocak arasında. Test haftasında (gri) hiçbir saat eşiği aşmıyor.

### 8.2 Bulgular

23 saat işaretlendi (ÇAA 23, z 6, ikisi birlikte 6). Bunlar 11 olayda toplandı: 13 yüksek, 10 düşük saat. Hepsi eğitim + doğrulama döneminde, test haftasında 0. Veri kesintisi yok, hata adayı yok.

| Olay | Zaman | Saat | Yön | Artık toplamı | Yorum |
|---|---|---|---|---|---|
| 1 | 8 Oca 00–04 | 5 | düşük | −25.804 | **yankı:** 1 Ocak yılbaşı gecesinin izi |
| 2–3 | 8 Oca 08–10, 17–19 | 6 | yüksek | +14.555 | **yankı:** 1 Ocak tatilinin sabah ve akşamı boştu, normal pazartesi onun üstünde |
| 4 | 9 Oca 17–18 | 2 | yüksek | +5.198 | açıklanamadı, dış veri yok |
| 5–6 | 14 Oca 17:00, 23:00 | 2 | yüksek | +4.450 | **keşif adayı:** tatil öncesi pazar (aşağıda) |
| 7–8 | 15 Oca 07–08, 18:00 | 3 | düşük | −4.956 | **keşif (takvim):** 15 Ocak resmî tatil, sabah ve akşam iş dönüşü yok |
| 9 | 17 Oca 18:00 | 1 | yüksek | +1.921 | açıklanamadı, dış veri yok |
| 10 | 21 Oca 22–23 | 2 | düşük | −3.747 | **yankı:** 14 Ocak gecesinin ters izi |
| 11 | 22 Oca 07–08 | 2 | yüksek | +4.500 | **yankı:** 15 Ocak tatilinin ters izi |

**14 Ocak (hata mı, keşif mi?).** Şablon 14 Ocak'ı "açıklanamadı" diye etiketledi (D-141), çünkü 14 Ocak bir tatil değil. Pazar günlerini yan yana koyunca durum netleşiyor:

| Pazar | 7 Oca | 14 Oca | 21 Oca | 28 Oca |
|---|---|---|---|---|
| Günlük toplam | 66.386 | 92.991 | 83.166 | 91.409 |
| 22:00 | 2.376 | 3.940 | 2.537 | 2.789 |
| 23:00 | 1.526 | 4.074 | 1.730 | 1.770 |

14 Ocak gecesi 22–23 saatleri öteki pazarların 1,5–2,3 katı. Ertesi gün (15 Ocak) resmî tatildi. Tatil öncesi pazar gecesinin cumartesi gecesi gibi davrandığını düşünüyoruz. Bunu **keşif adayı** olarak yazıyoruz. Takvimle uyumlu, ama dış veriyle doğrulamadık [ders dışı yorum]. Bir hafta sonraki 21 Ocak 22–23 düşüklüğü bunun ters izidir: beklenen değer 14 Ocak'tan geliyor.

**Günlük düzey.** Günlük toplamlarda yalnız **14 Ocak** işaretlendi (+26.605). Günlük eşik yalnız 17 artıktan hesaplandığı için kararsız olabilir. Bu bayrağın büyük kısmı bir **taban etkisi**: beklenen değeri veren 7 Ocak ayın en düşük pazarı (66.386), 14 Ocak ise 28 Ocak'a (91.409) yakın, olağan bir pazar. Yani günlük düzeyde olağan dışı olan 14 Ocak değil, 7 Ocak. 7 Ocak ısınma haftasında olduğu için yöntem onu doğrudan inceleyemiyor. 15 Ocak tatili saatlik bulgularda var, günlükte yok (−2.893). Tatil günü toplamı değil, günün biçimini değiştiriyor.

Bölge düzeyinde anomali yapmadık (D-142). Bölge sayısı kadar test yapmak yanlış alarm sayısını da artırırdı [ders dışı].

### Bu bölümde neye güvenmiyoruz (Bölüm 8)

* **Beklenen değer bir haftalık gecikmedir (D-24 m.14):** Taban haftasındaki her olağan dışılık ertesi haftaya ters işaretli iz bırakıyor. Bizim yorumumuzla 11 olayın 5'i (8 Ocak'ın üç olayı, 21 ve 22 Ocak) yankı. Gerçek bulgu sayısı göründüğünden az.
* **İlk hafta incelenemiyor:** 1 Ocak yılbaşı ve 7 Ocak'ın düşüklüğü ısınma haftasında kaldı. Aralık verisi indirilmedi (D-91).
* **Dış veri yok:** "Açıklanamadı" kalan 9 ve 17 Ocak akşamları için hava durumu ya da etkinlik verisi olmadan neden söyleyemiyoruz. 14 Ocak'ın tatil öncesi yorumu da bir hipotez.
* **Günlük eşik zayıf:** 17 artıktan hesaplanan bir ÇAA eşiği tek bir olağan dışı günle kayabilir.

**Kaynak hücreler:** Adım 8 Colab çıktıları: 8.0–8.8 (`anm_saatlik.csv`, `anm_gunluk.csv`).

---

## 9 · Etik ve mahremiyet

### 9.1 Katalogun sorusu: talebi düşük görünen bölgelere araç gönderilmezse ne olur?

Katalog bu proje için tek bir soru soruyor: "Talebi düşük görünen bölgelere araç gönderilmezse ne olur?" [Yönerge · s.29]. Cevabımız, bu modelin sahada tek başına kullanılırsa kendini doğrulayan bir döngü kurabileceği.

Verimiz gerçek talebi değil, **karşılanan** talebi ölçüyor. Taksi bulamayan yolcu veride hiç görünmüyor. Az araç giden bir bölgede biniş az görünür. Model oraya daha az araç önerir. Bölge daha da az biniş üretir ve tahmin kendini doğrular (D-23). Bu risk soyut değil, test sonuçlarımızda görünüyor:

* Düşük hacimli 72 bölgede test haftasındaki **51 yoğun saatin hiçbiri** yakalanmadı. Bu bölgelerde model kurmadık, kural pratikte hep "yoğun değil" diyor.
* **Bronx**'ta yoğun saatlerin yalnız %44'ü yakalanıyor, Manhattan'da %94'ü. Queens (%75) ve Brooklyn (%78) de duyarlılık hedefinin altında.
* **Staten Island**'ın 20 bölgesinin hepsi düşük hacimli. Model bu ilçe için hiçbir zaman uyarı üretmeyecek.
* Düşük hacimli bölgelerin MAE'si çok küçük (0,08). Bu iyi bir sonuç gibi görünür ama sayı küçük olduğu için hata da küçük. Genel MAE'ye bakan biri bu bölgelerdeki sorunu göremez. Bu yüzden Power BI'da ayrı bir Eşitlik sayfası kurduk (D-22).

Bölge kimliğini modele vermedik, yalnız ilçe ve hizmet bölgesi one-hot sütunlarını kullandık (D-11). Ama bu, coğrafyanın etkisini ortadan kaldırmıyor. Gecikme öznitelikleri bölgenin geçmiş hacmini zaten taşıyor ve bölge gelirin ya da nüfus yapısının vekili olabilir. Derste işlenen Amazon işe alım vakası da bir sütunu çıkarmanın etkisini silmediğini gösteriyor [H07-ders-notu · s.14–15] (D-23).

### 9.2 Ne öneriyoruz

Dersteki ilkeye göre zararı tahmin değil, tahmine bağlanan eylem doğurur [H01-ders-notu]. Bu yüzden modeli otomatik yönlendirme sistemi olarak değil, filo merkezindeki bir insanın kararını destekleyen bir araç olarak öneriyoruz (D-26). Somut önerilerimiz:

1. **Asgari hizmet tabanı:** Her bölgeye tahminden bağımsız bir en az araç payı ayrılmalı. Model yalnız bu tabanın üstündeki ek araçları dağıtmalı (D-23).
2. **Eşitlik sayfası her hafta okunmalı:** İlçe ve hacim katmanına göre duyarlılık 0,80'in altına düşen gruplar operasyon ekibine ayrıca raporlanmalı.
3. **Karşılanmayan talep ölçülmeli:** Uygulama üzerinden araç bulamayan çağrılar ya da sokakta bekleme süreleri toplanabilirse model karşılanan talep yerine gerçek talebe yaklaşır. Bu veri olmadan döngüyü kıramayız.
4. **İtiraz yolu:** Bir bölgenin sürekli az hizmet aldığını fark eden sürücü ya da yerel temsilcinin bunu bildirebileceği ve bildirimin gözden geçirileceği bir kanal olmalı. Karar insan tarafından verildiği için itiraz da bir insana ulaşmalı.

### 9.3 Mahremiyet

Verideki bir satır bir yolculuk. Kişi adı ya da kart bilgisi yok, ama konum ve zaman var. Seyrek bir hücre (bir bölgede bir saatte 1–2 yolculuk) bir kişinin rutinini ele verebilir. Strava vakasında da yalnız toplu yoğunluk yayımlandığı hâlde seyrek bir bölge gizli bir yeri göstermişti [H10-sunum · s.26]. Bu yüzden Power BI raporunda 1–2 binişli hücreleri her düzeyde gizledik (D-113). Bölge × saat hücresinde hata ölçülerini de gizledik, çünkü tahmin ile hata birlikte gösterilirse gerçek değer geri hesaplanabilir. Küçük kümeleri işaretledik (D-135). Tek küçük kümemiz (3 bölge) kamuya açık havalimanları olduğu için risk görmedik.

Korumanın iki sınırı var (Bölüm 4). Satır toplamlarından geri hesap mümkün ve `.pbix` ile CSV dosyaları ham sayıları taşıyor. Kaynak TLC verisi zaten kamuya açık olduğu için bu riski sınırlı görüyoruz. Rapor ve sunumda tek tek seyrek yerlere dikkat çekmekten kaçındık.

### Bu bölümde neye güvenmiyoruz (Bölüm 9)

* **Döngüyü ölçemedik:** Karşılanmayan talep veride olmadığı için kendini doğrulama döngüsünün büyüklüğünü sayıyla gösteremiyoruz. Yalnız riskin nerede yoğunlaştığını (düşük hacim, Bronx, Staten Island) gösterebiliyoruz.
* **Önerilerin maliyeti hesaplanmadı:** Asgari hizmet tabanının kaç araç gerektirdiği ve modelin kazancından ne kadarını geri alacağı bu projede hesaplanmadı.

---

## 10 · Sunum ve "neye güvenmiyoruz"

### 10.1 Sunum planı (10 dakika)

Her üye kendi yürüttüğü adımları anlatır [Yönerge · s.3]. Sunumda defterden rastgele bir hücre açılıp açıklanması istenebilir. Bunun için her adımın hücre açıklama kartı hazır.

| Bölüm | Konu | Anlatan | Süre |
|---|---|---|---|
| 1 | İş problemi, başarı ölçütleri, kısıtlar | Fatih Kaya | ~1 dk |
| 2–3 | Veri, hedefin türetilmesi, temizlik, sızıntısız bölme | Fatih Kaya | ~2 dk |
| 5 | Öznitelikler, modeller, ek denemeler | Fatih Kaya | ~2 dk |
| 4 | OLAP küpü ve Power BI | Abdullah Sait Avcı | ~1 dk |
| 5.10, 6 | Kurallar, taban karşılaştırması, D-26 hükmü, eşitlik | Abdullah Sait Avcı (5.10) · Fatih Kaya (6) | ~2 dk |
| 7–8 | Kümeler ve anomaliler | Fatih Kaya | ~1 dk |
| 9–10 | Etik ve neye güvenmiyoruz | Abdullah Sait Avcı | ~1 dk |

### 10.2 Neye güvenmiyoruz (bütün proje)

Bu liste proje başında (D-24) "ölçülecek" diye yazdığımız maddelerin gerçek çalıştırmadan sonraki hâlidir. Her madde ya bir sayıyla desteklendi ya da sınır olarak kaldı.

**Veri ne ölçüyor**

1. **Karşılanan talep, gerçek talep değil.** Taksi bulamayan yolcu veride yok. Yalnız sarı taksi var. Yeşil taksi ve uygulama tabanlı araçlar dışarıda (D-01, D-23).
2. **Dış etkenler yok.** Hava durumu, etkinlikler ve sahadaki araç sayısı veride bulunmuyor. Anomali adımında 9 ve 17 Ocak akşamlarını bu yüzden açıklayamadık (D-26).
3. **Talep sayım kuralları hedefi değiştirir.** Sıfır mesafeli 55.164 ve eşsiz negatif tutarlı 6.456 kaydı biniş saydık. Bunları dışlamak MAE oranını en çok 0,0034, F2'yi en çok 0,0058 oynatıyor, karar değişmiyor (D-25).

**Zaman ve bölme**

4. **Tek ay, kış.** Sonuçlar başka mevsimlere taşınmayabilir (D-91).
5. **Kısa eğitim ve tek test haftası.** Eğitim 17 gün, ilk doğrulama katı 7 günle eğitiliyor. Hüküm tek bir 7 günlük pencereye dayanıyor (D-05, D-06).
6. **Test haftası eğitimden %4,27 yoğun.** Ayın en yoğun iki günü (25 ve 27 Ocak) test haftasında. Haftalık toplamı orman %2,31 eksik tahmin ediyor (D-05).
7. **Tatil etkisi ölçülemedi.** 1 Ocak ısınmada kaldı, eğitimde tek tatil var (15 Ocak), testte hiç yok. Tatil 15 Ocak'ta saatlik anomali olarak görünüyor, ama model bunu öğrenecek kadar örnek görmedi (D-10).

**Model**

8. **Zirvede az tahmin.** Regresyon ağacı 464,2 biniş/saatin üstünü tahmin edemiyor. Bu tavanı aşan 33 test hücresinde ağaç ortalama 100, orman 76 biniş eksik tahmin ediyor (D-12).
9. **Açıklanabilir ağaç en güçlü tabanı geçemiyor.** Geçen haftanın aynı saati (B3) testte ağaçtan %3,1 iyi. Kural okuduğumuz model, en basit haftalık kopyadan daha iyi değil. Orman B3'ü %10 geçiyor.
10. **Hareketli ortalamanın katkısı gösterilemedi.** Hareketli ortalama öznitelikleri çıkarılınca model kötüleşmiyor. Tek başına hareketli ortalama B1'den kötü (Bölüm 5.6, 6.3).
11. **Canlı kullanımda gecikme.** Geçen saatin binişi canlı sistemde bir süre eksik sayılabilir. Geçmiş veriyle yaptığımız değerlendirmede bu sızıntı değil, ama sahada fark yaratır (D-25, D-93).

**Eşitlik**

12. **Başarı ortalamadır.** 3/3 hükmünü Manhattan taşıyor. Bronx'ta duyarlılık 0,44, düşük hacimli bölgelerde 0/51, EWR'de 0/9 (D-23, D-24 m.11).
13. **Düşük hacimli bölgelerin küçük hatası yanıltıcı.** MAE 0,08 bu bölgelerde iyi tahmin değil, az biniş demek.

**Grubun seçimleri**

14. **Eşikler bizim varsayımımız.** %10 MAE azalması, 0,80 duyarlılık ve +0,05 F2 marjı dış bir sözleşmeden gelmiyor. Duyarlılık eşiği 0,85 olsaydı hüküm 2/3 olurdu (D-26).
15. **Sınıf sınırı bizim seçimimiz.** Bölge başına 75. yüzdelik ve "en az 2 biniş" alt tabanı. 90. yüzdelikte CV F2 0,62'den 0,45'e düşüyor (D-13).
16. **Kümeler zayıf ayrılmış.** Siluet 0,340, başka bir yöntemle uyum orta (ARI 0,609). k = 4'ü kısmen üç havalimanı taşıyor (D-17).
17. **Anomali yöntemi kendi yankısını üretiyor.** Bir haftalık gecikmeyle kurulan beklenen değer, olağan dışı her haftayı ertesi haftaya ters işaretle taşıyor. 11 olayın 5'i bu yüzden yankı (D-18).

---

## Kapanış Notları

### İş bölümü

Proje adımlarının yürütülmesi ve 10 dakikalık sunumda savunulması Karar Günlüğü D-95 uyarınca aşağıdaki şekilde paylaşılmıştır:

| Adım | Yürüten | Sunumda anlatan |
|---|---|---|
| Adım 1–3 · İş problemi, tahmin anı, veri anlayışı, veri temizliği ve ön işleme | Fatih Kaya | Fatih Kaya |
| Adım 4 · OLAP küpü ve yıldız şeması | Abdullah Sait Avcı | Abdullah Sait Avcı |
| Adım 5 (model kısmı) · Öznitelikler, zaman sıralı bölme, regresyon ve sınıflandırma modelleri | Fatih Kaya | Fatih Kaya |
| Adım 5 (kural kısmı) · Açıklanabilir model (sunum ağacı ve EĞER–İSE kuralları) | Abdullah Sait Avcı | Abdullah Sait Avcı |
| Adım 6–8 · Değerlendirme, bölge kümelemesi ve anomali tespiti | Fatih Kaya | Fatih Kaya |
| Adım 9–10 · Etik, sınırlar, Power BI raporu ve teslim | Abdullah Sait Avcı | Abdullah Sait Avcı |

### Yapay zekâ kullanım beyanı

Yönergenin "Yapay zekâ kullanımı" bölümü uyarınca hangi aşamada, ne için yapay zekâ kullandığımızı aşağıda beyan ediyoruz. Kullandığımız araçlar Claude (Anthropic) ve Gemini (Google); kodlar Google Colab'da çalıştırıldı. Yöntem, eşik ve model kararlarını grup olarak biz verdik ve her kararı gerekçesi ve tarihiyle Karar Günlüğü'ne (v2.10, 83 karar) kaydettik.

| Aşama | Yapay zekâyı ne için kullandık | Grubun kararı ve kontrolü |
|---|---|---|
| Adım 1 · İş problemi | Ders notundan (H01) özet çıkarma; karar ve başarı ölçütü seçeneklerini listeleme | Karar anı, başarı eşikleri (D-26) ve kısıtlar |
| Adım 2 · Veri anlayışı | EDA kodu, görseller ve veri sözlüğü taslağı | Hedefin tanımı (D-01), veri sözlüğünün kontrolü |
| Adım 3 · Ön işleme | Kayıt filtreleri, tam ızgara ve zaman bölmesi kodu; sızıntı denetimi (`assert`) | Eksik ve aykırı değer kararları, bölme planı, ön işleme sırası |
| Adım 4 · OLAP küpü | CSV üreten kod, DAX ölçüleri, Power BI kontrol sorgusu | Küp tasarımı ve sayfalar; 44 sayının Colab ile karşılaştırılması |
| Adım 5 · Modeller | Öznitelik ve model kodu, ayar ve eşik taraması | Model türleri, ayar ızgaraları, birincil model (D-150) |
| Adım 6 · Değerlendirme | Değerlendirme kodu; bir modelin yazdığı kodun öteki modelle bağımsız denetimi | Ölçüt seçimi (F2), test haftasının yalnız bir kez açılması |
| Adım 7–8 · Kümeleme ve anomali | Kümeleme ve anomali kodu | k seçim kuralı (D-132), eşik kuralı (D-143), yorum şablonu (D-141) |
| Adım 9–10 · Rapor ve sunum | Rapor bölümlerinin ve sunum slaytlarının ilk taslağı; metindeki sayıların defter çıktılarıyla karşılaştırılması | Etik değerlendirme ve "neye güvenmiyoruz" listesinin onayı; sunum |

Yönergenin uyardığı veri sızıntısına karşı yapay zekânın ürettiği kodu ayrıca denetledik: ölçekleme, sınıf sınırı ve eşikler yalnız eğitim döneminden öğreniliyor, gecikmeler en az bir saat kaydırılıyor ve test haftası (25–31 Ocak) bütün seçimler dondurulduktan sonra yalnız bir kez açıldı. Kod gerçek veriden önce sentetik veride sınandı, sonra temiz bir oturumda baştan sona çalıştırıldı.
