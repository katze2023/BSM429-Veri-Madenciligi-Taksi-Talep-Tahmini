# Karar Günlüğü v2.10 · BSM 429 · k1 (Saatlik talep)

> **v2.10 (11 Aralık):** k1_ana_defter_v12'nin gerçek veride son çalıştırma kaydı dolduruldu (17:21 İstanbul; 89 kod hücresi hatasız, dört kontrol sayısı AYNI). Notlar tablosuna Adım 7 ve Adım 8'in gerçek veri sonuçları eklendi. Hiçbir kararın seçimi değişmedi.

> **v2.9 (11 Aralık):** k1_ana_defter_v11'in gerçek veride yeniden üretim kaydı eklendi (16:28 İstanbul, Fatih'in Colab koşusu). Hiçbir kararın seçimi değişmedi.

> **v2.8 (11 Aralık):** grup Adım 7 (D-130 – D-139) ve Adım 8 (D-140 – D-143) kararlarını onayladı; 14 karar Tablo 1'e ve tam metinlere eklendi, toplam 83 karar. D-150'ye onayın test açılışından sonra geldiği, D-153'e seçimin "B" olduğu ve test sonrası bir gösterim kuralı olduğu yazıldı. Test açılış kaydına v9 defterindeki hücre sayacı kanıtı eklendi, saat aralığı 03:21–03:36 olarak düzeltildi. v12 yeniden üretim satırı Fatih'in koşusundan sonra doldurulacak.

> **v2.7 (11 Aralık):** grup D-115 – D-129, D-144 ve D-150 – D-153'ü onayladı (D-153'te seçenek b). 20 karar Tablo 1'e ve tam metinlere eklendi; toplam 69 karar. Savunan D-95'teki iş bölümüne göre: modeller Fatih Kaya; sunum ağacı ve kurallar (D-124, D-144) ile değerlendirme (D-150 – D-153) Abdullah Sait Avcı. Aşağıdaki v2.6 notları geçmiş olarak duruyor.

GİRDİLER: KararGunlugu_v2.9.md · k1_ana_defter_v12 çıktılı (11 Aralık 17:21) · adim6_ciktilar (v12) · adim8_ciktilar.zip · kum_dim.csv · kum_profil.csv · Fatih'in v11 koşu raporu (11 Aralık 16:28) · KararGunlugu_v2.7.md (11 Aralık) · Adim7_kararlar_rapor_devir.md (D-130 – D-139) · Adim8_anomali.py v1.0 (D-140 – D-143) · k1_ana_defter_v9_calismis.ipynb (test açılış kanıtı) · grup onayı (11 Aralık)

> **v2.6 taslağında değişenler (yalnız bunlar):** (1) “Seçimimiz” alanı “Önerilen” kalan 12 kararın (D-100, D-101, D-102, D-103, D-105, D-106, D-107, D-109, D-110, D-111, D-112, D-114) hem Tablo 1 satırı hem ayrıntı bölümü “A (… önerisi, … onaylandı)” biçiminde dolduruldu; tarihler v2.5 başlığındaki onay tarihleridir. (2) D-114'ün sonundaki ileri atıf D-115 → **D-145** yapıldı, çünkü D-115 – D-129 Adım 5'e ayrıldı. Hiçbir kararın içeriği değişmedi. Adım 5 (D-115 – D-129, D-144), Adım 7–8 (D-130 – D-143) ve Adım 6 (D-150 – D-153) kararları grup onayından sonra v2.7'de eklenecek. (3) Koordinatör eki (11 Aralık): dosyanın sonuna “Adım 5 ve Adım 6'dan gelen notlar (11 Aralık)” bölümü eklendi: test haftasının açılış kaydı (D-94), D-26 sonucu ve onay bekleyen kararların listesi. Bu bölüm de hiçbir kararın içeriğini değiştirmez.

> Bu sürüm grubun 49 kararını içerir: v2'deki 34 karar, P8'den gelen ve grubun 8 Aralık'ta onayladığı D-100 – D-107, Adım 3'ten gelen ve grubun 9 Aralık'ta onayladığı D-108, Adım 4'ten gelen ve grubun 9 Aralık'ta onayladığı D-109 – D-113, Power BI v2.2'den gelen ve grubun 10 Aralık'ta onayladığı D-114. v2.2'de (9 Aralık) D-108 eklendi; Adım 2'nin gerçek veride ölçtüğü noktalar Tablo 2'ye ve dosyanın sonundaki “Adım 2 ve Adım 3'ten gelen notlar” listesine işlendi. v2.3'te (9 Aralık) Adım 3'ün gerçek veri ölçümleri ve CONFIG v1.2 notu aynı yerlere işlendi. v2.4'te (9 Aralık) D-109 – D-113 eklendi ve Adım 4'ün gerçek veri notları sona işlendi; eski kararların hiçbirinin seçimi değişmedi. D-02, D-25 ve D-93 P8 sonrasında güncellendi (dosyanın sonundaki P8 listesi). P9'da her adımın “ilgili kararlar” girdisi bu dosyadır. D-01 – D-107 Karar Rehberi'ndeki çizelgeyle birebir aynıdır ve 8 Aralık'ta birbiriyle tutarlı hâle getirilmiştir (Tutarlılık düzeltmeleri listesi); D-108 – D-114 Rehber'e henüz işlenmedi, onlar için bu dosya esastır. A ve B tasarımlarının karşılaştırmaları ve eleştiri özetleri v1'de kalır; bir kararın gerekçesi için bu dosyadaki tam metin esastır.

## Tablo 1 — Karar Günlüğü

| ID | Karar noktası | Sınıf (P7) | Seçimimiz | Karar (özet) | Savunan |
|---|---|---|---|---|---|
| D-01 | Hedefin tanımı | UZLAŞI | A ve B (ortak) | Hedef: bir bölgede (PULocationID) bir saatte başlayan geçerli yolculuk (biniş) sayısı; yolcu sayısı kullanılmaz. | Fatih Kaya |
| D-02 | Kayıtsız hücreler ve ızgara | AYRIŞMA | A (iyileştirilmiş) | 263 × 744 tam ızgara; kaydı olmayan hücre “kayıtlı biniş = 0”; şehir geneli kesinti saati NaN ve gecikmelere NaN olarak taşınır; eksik öznitelikli gözlemler eğitim ve değerlendirmeden çıkarılıp sayılır; karşılaştırma tablosu ortak satırlarda. | Fatih Kaya |
| D-03 | Ay dışı tarihler ve 264/265 | UZLAŞI | A ve B (ortak) | Ay dışı 18 kayıt ve binişi 264/265 olan 12.018 kayıt silinir; binişi geçerli, yalnız inişi 264/265 olanlar sayılır. | Fatih Kaya |
| D-04 | Düşük hacimli bölgeler | AYRIŞMA | A (iyileştirilmiş) | 1–14 Ocak'ta saatte ortalama 0,13 binişin altındaki bölgeler düşük hacimli: model aktif bölgelerde kurulur, düşük hacimlilere bölgenin eğitim ortalaması tahmin edilir ve değerlendirmede kalırlar. Hacim katmanları (ilk 10 / orta / düşük) da 1–14 Ocak'tan belirlenir. | Fatih Kaya |
| D-05 | Eğitim / doğrulama / test kesimleri | RİSKLİ UZLAŞI | A | Isınma 1–7, eğitim ve doğrulama 8–24, test 25–31 Ocak; test haftasının %4,3 daha yoğun olduğu raporlanır. | Fatih Kaya |
| D-06 | Çapraz doğrulama şeması (Ç1) | AYRIŞMA | Başka (gerekçede) | 5 × 48 saatlik genişleyen pencere (K1 8–14 → 15–16 … K5 8–22 → 23–24 Ocak), kat tarihi kontrolü, sonuç ort. ± ss ve B1'e göre fark; 3 × 72 yalnız sağlamlık kontrolü. | Fatih Kaya |
| D-07 | Taban çizgileri (Ç4) | AYRIŞMA | A | Regresyonda B1, B2a, B2b, B3 ve hareketli ortalama satırları; sınıflandırmada hepsi çoğunluk ve kalıcılık + hepsi yoğun referansı; hepsi aynı katlarda tek tabloda. | Abdullah Sait Avcı |
| D-08 | Gecikmeli öznitelikler (lag) | AYRIŞMA | A (iyileştirilmiş) | Gecikmeler {1, 2, 3, 24, 168}, bölge bölge ve bölmeden önce kesintisiz seride hesaplanır; {1, 2, 3, 24} ile 2 Ocak'tan başlayan duyarlılık denemesi (ma_168 ve lag1_fark da çıkar). | Fatih Kaya |
| D-09 | Hareketli ortalama (MA) | AYRIŞMA | A (iyileştirilmiş) | ma_3, ma_24 ve roll_std_24h; bölge bölge, shift(1) sonra pencere; “tahmin = son 3/24 saatin ortalaması” satırları; MA katkısı aynı bölge sütunlarıyla ölçülür. | Fatih Kaya |
| D-10 | Takvim öznitelikleri ve tatil | RİSKLİ UZLAŞI | A ve B (ortak) | Saat (0–23), haftanın günü (0–6), hafta sonu ve tatil (0/1); sinüs/kosinüs yalnız kNN'de; tatil etkisi ölçülemiyor. | Fatih Kaya |
| D-11 | Bölge kimliğinin kodlanması (Ç9) | AYRIŞMA | A (iyileştirilmiş) | İlçe ve hizmet bölgesi one-hot + ma_168 + lag1_fark (lag_1 − ma_168); 263 one-hot CV'de alternatif. | Fatih Kaya |
| D-12 | Regresyon modelleri | AYRIŞMA | A | Budanmış regresyon ağacı + rastgele orman; süre kalırsa ölçekli kNN; ayarlar CV'de; zirvede az tahmin riski raporlanır. | Fatih Kaya |
| D-13 | 5. adım: sınıfa dönüşüm (Ç6) | AYRIŞMA | Başka (gerekçede) | Bölge başına eğitimdeki 75. yüzdelik (en az 2 biniş) ile ikili sınıf; modeller aktif bölgelerde, düşük hacimlilerde tahmin “yoğun değil”; sınıf ağırlığı + CV'de F2'ye göre dondurulan karar eşiği; tabanlar hepsi çoğunluk ve kalıcılık. | Fatih Kaya |
| D-14 | Açıklanabilir model ve kurallar | RİSKLİ UZLAŞI | A (iyileştirilmiş) | Budanmış karar ağacı; ana kurallar sınıflandırma ağacından; α ve derinlik CV'de; gerekirse sunum ağacı; eğitim/CV/test skorları yan yana; önem gruplara göre ve neden değildir. | Abdullah Sait Avcı |
| D-15 | Değerlendirme ölçütleri | AYRIŞMA | A (iyileştirilmiş) | MAE (ana), RMSE, işaretli hata, R² yardımcı; MAPE yok; hacim katmanı ve bölge medyanı kırılımı; eğitim/CV/test yan yana. Sınıflandırmada matris, duyarlılık, kesinlik, F2 (ana), PR, ROC, MCC. | Abdullah Sait Avcı |
| D-16 | 4. adım: OLAP mı, birliktelik mi | RİSKLİ UZLAŞI | A (iyileştirilmiş) | OLAP küpü (birliktelik kuralı yok); yıldız şeması, olgu tanesi bölge × saat, ölçüler biniş sayısı ve toplam mesafe; iki ayrı bölge hiyerarşisi; beş OLAP işlemi. | Abdullah Sait Avcı |
| D-17 | 7. adım: kümeleme tasarımı | AYRIŞMA | A (iyileştirilmiş) | Aktif bölgeler, eğitim penceresinden beş zaman dilimi payı, hafta sonu oranı, medyan mesafe, havalimanı payı; z-skoru + k-ortalamalar, dirsek ve siluet, kararlılık; etiket modele girmez. | Abdullah Sait Avcı |
| D-18 | 8. adım: anomali tespiti | AYRIŞMA | A (iyileştirilmiş) | Uygulanır: şehir geneli saatlik toplamda artık = gerçek − geçen haftanın aynı saati; eşik eğitim artıklarından 1,5 × ÇAA, mutlak z > 3 kontrol; bulgular tatil takvimiyle karşılaştırılır, silinmez; 1–7 Ocak incelenemez, 8 ve 22 Ocak yankı günleri. | Abdullah Sait Avcı |
| D-19 | Aykırı (Adım 3) ↔ Anomali (Adım 8) | UZLAŞI | A ve B (ortak) | Adım 3 imkânsız kayıtları temizler; toplanmış seride zirveler silinmez, Adım 8'de bulgu olarak aranır. | Fatih Kaya |
| D-20 | Eksik değer envanteri | UZLAŞI | A ve B (ortak) | Eksik satırlar silinmez, doldurulmaz; passenger_count = 0 ve RatecodeID = 99 NaN sayılır; payment_type = 0 ile örtüşme ölçülür. | Fatih Kaya |
| D-21 | Ölçekleme, kodlama, log1p, kırpma | AYRIŞMA | A | Ağaç ve ormanda ölçekleme yok; kNN ve kümelemede z-skoru (yalnız eğitimden); log1p CV'de ham hedefle kıyaslanır; negatif tahmin 0'a çekilir. | Fatih Kaya |
| D-22 | Power BI raporu (.pbix) | AYRIŞMA | A (iyileştirilmiş) | Import + yıldız şeması (olgu, bölge, zaman, test tahminleri, anomali); beş sayfa: Özet, Bölgeler, Model, Eşitlik, Segmentler ve anomaliler; ortalamalar DAX; seyrek hücreler gizli. | Abdullah Sait Avcı |
| D-23 | Etik analizi (Ç10) | UZLAŞI | A ve B (ortak) | Ç10 (b) onayı; karşılanan talep döngüsü, eylem kuralı (H01), asgari hizmet tabanı, vekil riski için Eşitlik sayfası, seyrek hücre gizleme. | Abdullah Sait Avcı |
| D-24 | "Neye güvenmiyorum" sınırları | RİSKLİ UZLAŞI | A (iyileştirilmiş) | 15 madde, dört başlık: veri ne ölçüyor, zaman ve bölme, model, grubun seçimleri; ölçülmemişler “ölçülecek”. | Abdullah Sait Avcı |
| D-25 | Hangi yolculuklar talep sayılır | AYRIŞMA | Başka (gerekçede) | Süre ≤ 0 (870) çıkarılır; 180 dk ve 100 mil üstü sayılır. Negatif tutar: aynı yolculuğun negatif olmayan kaydı varsa (tutar aranmaz) iptal kaydı çıkarılır, eşsiz ve geçerli olan sayılır, doğrulanamayan çıkarılır. Sıfır mesafe sayılır; iki kuralın etkisi duyarlılık tablosunda. | Fatih Kaya |
| D-26 | 1. adım: iş problemi | AYRIŞMA | A (iyileştirilmiş) | Filo merkezi saat başında bir sonraki saat için bölge sıralaması yapar. Dondurulmuş ölçütler: test MAE'si B1'den en az %10 düşük, duyarlılık ≥ 0,80, F2 kalıcılık tabanından en az 0,05 yüksek; duyarlılık ve F2 CV'de dondurulan tek eşikte ölçülür; kapsam 263 bölge. Model karar destek aracıdır. | Fatih Kaya |
| D-27 | 2. adım: veri anlayışı | RİSKLİ UZLAŞI | A (iyileştirilmiş) | Veri seçimi gerekçesi, dört soruluk veri sözlüğü, en az dört görsel, beş sayı özeti ve 1,5 × ÇAA taraması, Spearman matrisi, altı kalite boyutu; sayılar profil kartına karşı kontrol edilir. | Fatih Kaya |
| D-90 | Tahmin ufku ve karar anı | AYRIŞMA | A | Karar anı saat başı t, ufuk 1 saat; t anında yalnız t−1 ve öncesi bilinir, B'nin 15 dakika önceki karar anı sızıntı riski taşıdığı için seçilmedi. | Fatih Kaya |
| D-91 | Isınma dönemi ve ek veri (Aralık) | RİSKLİ UZLAŞI | A ve B (ortak) | Yalnız Ocak 2024; Aralık verisi indirilmez. | Fatih Kaya |
| D-92 | Saat dilimi ve saat kovası | UZLAŞI | A ve B (ortak) | New York yerel saati; biniş zamanı saat başına aşağı yuvarlanır. | Fatih Kaya |
| D-93 | Olay sonrası alanlar (kara liste) | RİSKLİ UZLAŞI | A ve B (ortak) | Test haftası eğitimde, ayar seçiminde ve sınır/ölçekleyici hesabında kullanılmaz; test saatinde girdi olarak yalnız geçmiş binişler. 17 sütunluk kara liste, 19 sütunluk denetim tablosu, canlı kullanım notu; model girdisi ayrıca denetlenir. | Fatih Kaya |
| D-94 | Deney günlüğü ve test protokolü | AYRIŞMA | A | Her deneme kimlikle kaydedilir ve sayılır; sabit tohum; test haftası bütün seçimler dondurulduktan sonra bir kez açılır. | Fatih Kaya |
| D-95 | Teslim paketi, YZ beyanı, takvim | AYRIŞMA | B | Paket: PDF, .ipynb (+ Colab bağlantısı), .pbix, 10 dk sunum; iş bölümü notu ve yapay zekâ beyanı; savunma provası; 8–11 Aralık planı. | Abdullah Sait Avcı |
| D-96 | İlişkili öznitelikler ve seçim | AYRIŞMA | B | Eğitimde Pearson ve Spearman matrisi; mutlak korelasyonu yaklaşık 0,95 olan çiftler işaretlenir; ağaç ve ormanda silinmez, eleme yalnız kNN'de kat içinde. | Fatih Kaya |
| D-100 | Veri kesintisi saatinin tanımı | YENİ (P8) | A (P8 önerisi, 8 Aralık'ta onaylandı) | Şehir genelinde saatlik biniş 0 olan saat kesinti (NaN); günün aynı saatinin 1–24 Ocak medyanının %10'undan az olan saatler yalnız inceleme listesine. | Fatih Kaya |
| D-101 | Rastgele tohum | YENİ (P8) | A (P8 önerisi, 8 Aralık'ta onaylandı) | Tohum 42; kümeleme kararlılığındaki ikinci başlangıç 43; yalnız CONFIG'te. | Fatih Kaya |
| D-102 | Karar eşiği taraması | YENİ (P8) | A (P8 önerisi, 8 Aralık'ta onaylandı) | τ ∈ {0,05; 0,10; …; 0,95}, her model için beş kat ortalama F2'si en yüksek olan; eşitlikte küçük τ; F2 263 bölgede. | Fatih Kaya |
| D-103 | Yüzdelik hesap yöntemi | YENİ (P8) | A (P8 önerisi, 8 Aralık'ta onaylandı) | 75. yüzdelik doğrusal ara değerle (linear); NaN saatler dışarıda. | Fatih Kaya |
| D-104 | Kayıt filtrelerinin sırası | YENİ (P8) | Başka (gerekçede) | Filtre sırası: ay dışı → 264/265 → süre ≤ 0 → negatif (a) → (c); tutar eşleşmesi DÖ-2 ile kalktı. | Fatih Kaya |
| D-105 | SMOTE tetikleyicisi | YENİ (P8) | A (P8 önerisi, 8 Aralık'ta onaylandı) | Yoğun oran 8–24 Ocak, aktif bölgeler, son sınırlarla ölçülür; < 0,15 ise SMOTE yalnız eğitim katında ayrı deneme; k = 5. | Fatih Kaya |
| D-106 | Hacim katmanında sıralama | YENİ (P8) | A (P8 önerisi, 8 Aralık'ta onaylandı) | “İlk 10” aktif bölgeler içinde 1–14 Ocak ortalamasına göre; eşitlikte küçük bölge numarası. | Fatih Kaya |
| D-107 | Denetim ayarları | YENİ (P8) | A (P8 önerisi, 8 Aralık'ta onaylandı) | Gelecek-bozma büyüklüğü 1.000.000, tolerans 1e-9, kesim anları kat doğrulama başları ve test başı. | Fatih Kaya |
| D-108 | Hedefte 1,5 × ÇAA taramasının hesabı | YENİ (Adım 3) | Seçenek A (tek havuz) | Tarama yalnız betimsel: Q1 = 0,25 ve Q3 = 0,75 yüzdeliği (D-103 yöntemi); 263 bölgenin 8–24 Ocak hücreleri tek havuzda, NaN dışarıda; hiçbir hücre silinmez, sınır hiçbir yere aktarılmaz. | Fatih Kaya |
| D-109 | Drill-down örneğinin günü | YENİ (Adım 4) | A (Adım 4 önerisi, 9 Aralık'ta onaylandı) | Günden saate inme örneği 17 Ocak 2024 Çarşamba: hafta içi, tatil değil, test haftası dışında; Colab tablosu ve Power BI görseli aynı günü gösterir. | Abdullah Sait Avcı |
| D-110 | Dice'taki “akşam” | YENİ (Adım 4) | A (Adım 4 önerisi, 9 Aralık'ta onaylandı) | Akşam = 16, 17, 18, 19 ve 20 saat kovaları (16:00–20:59, iki uç dahil); D-17'deki 16–20 zaman dilimiyle aynı. | Abdullah Sait Avcı |
| D-111 | Zaman boyutunda hafta numarası | YENİ (Adım 4) | A (Adım 4 önerisi, 9 Aralık'ta onaylandı) | ISO hafta numarası (Pazartesi başlar); 1 Ocak 2024 Pazartesi olduğu için 1. hafta 1–7 Ocak, 5. hafta 29–31 Ocak. | Abdullah Sait Avcı |
| D-112 | Power BI ayarlar tablosu | YENİ (Adım 4) | A (Adım 4 önerisi, 9 Aralık'ta onaylandı) | Tek satırlı, hiçbir tabloyla ilişkisi olmayan `ayarlar` tablosu (seyrek_hucre_ust, CONFIG_SURUM); DAX gizleme eşiğini buradan okur, sayı elle yazılmaz. | Abdullah Sait Avcı |
| D-113 | Seyrek hücre gizlemenin kapsamı | YENİ (Adım 4) | Her düzeyde gizleme | [Biniş (gösterim)] ölçüsü 1–2 değerini görselin hangi düzeyinde olursa olsun boş (BLANK) gösterir; 0 gösterilir; eşik `ayarlar` tablosundan okunur. | Abdullah Sait Avcı |
| D-114 | Seyrek hücrede mesafe ölçüleri | YENİ (Adım 4, Power BI v2.2) | A (P10 B5 önerisi, 10 Aralık'ta onaylandı) | [Toplam mesafe] de 1–2 binişli hücrede boş (BLANK) döner; böylece [Ortalama mesafe] de boş olur; üst düzey toplamlar gizlenen hücreleri içerir; eşik `ayarlar` tablosundan. | Abdullah Sait Avcı |
| D-115 | Regresyon ağacı ızgarası | YENİ (Adım 5) | A (Adım 5 önerisi, 11 Aralık'ta onaylandı) | max_depth {4, 6, 8, 10, 12, 15} × min_samples_leaf {100, 50, 20, 5} × hedef {ham, log1p}; seçim K1–K5 ortalama MAE ile. Seçilen: derinlik 10, yaprak 50, log1p (A5-028, CV MAE 3,2971 ± 0,2354). | Fatih Kaya |
| D-116 | Regresyon ormanı ızgarası | YENİ (Adım 5) | A (Adım 5 önerisi, 11 Aralık'ta onaylandı) | 100 ağaç (sabit); min_samples_leaf {20, 5} × max_features {0,33, 0,66} ham hedefte; log1p yalnız en iyi ham ayarla denenir. Seçilen: yaprak 5, 0,33, log1p (A5-053, CV MAE 2,8942 ± 0,2050). İki ayar da ızgaranın ucunda; genişletilmedi, rapora yazılır. | Fatih Kaya |
| D-117 | Sınıflandırma ağacı ızgarası | YENİ (Adım 5) | A (Adım 5 önerisi, 11 Aralık'ta onaylandı) | max_depth {3, 4, 5, 6, 8, 10} × ccp_alpha {0,001, 0,0005, 0,0001, 0}, class_weight dengeli; her aday için 19 τ. Seçilen: derinlik 10 (gerçek 9, 32 yaprak), α 0,0005, τ 0,45 (A5-081, CV F2 0,6172 ± 0,0852). | Fatih Kaya |
| D-118 | Sınıflandırma ormanı ızgarası | YENİ (Adım 5) | A (Adım 5 önerisi, 11 Aralık'ta onaylandı) | min_samples_leaf {20, 5} × max_features {sqrt, 0,33}. Seçilen: yaprak 20, 0,33, τ 0,40 (A5-085, CV F2 0,6416 ± 0,0777). | Fatih Kaya |
| D-119 | Eşitlikte seçim | YENİ (Adım 5) | A (Adım 5 önerisi, 11 Aralık'ta onaylandı) | Ortalama ölçüt eşitse ızgarada önce gelen (daha sade) aday, sonra küçük τ seçilir; ızgaralar sadeden karmaşığa yazılır. | Fatih Kaya |
| D-120 | τ ile etiketleme yönü | YENİ (Adım 5) | A (Adım 5 önerisi, 11 Aralık'ta onaylandı) | Olasılık ≥ τ → yoğun (1). | Fatih Kaya |
| D-121 | Sınıflandırma ayar seçimi | YENİ (Adım 5) | A (Adım 5 önerisi, 11 Aralık'ta onaylandı) | Seçim kipi (a): her aday kendi en iyi τ'sıyla, K1–K5 ortalama F2'ye göre; ayar ve τ birlikte dondurulur. | Fatih Kaya |
| D-122 | Öznitelik varyantları | YENİ (Adım 5) | A (Adım 5 önerisi, 11 Aralık'ta onaylandı) | V1: hareketli ortalamasız; V2: yalnız gecikmeler ("lag modeli"). Dondurulmuş ayarlarla yalnız karşılaştırma; farklar katlar arası ss içinde kaldı. | Fatih Kaya |
| D-123 | Ormanda ek denemeler | YENİ (Adım 5) | A (Adım 5 önerisi, 11 Aralık'ta onaylandı) | V1, V2 ve duyarlılık profili ormanla da denenir (dondurulmuş ayarlar). | Fatih Kaya |
| D-124 | Sunum ağacı | YENİ (Adım 5) | A (Adım 5 önerisi, 11 Aralık'ta onaylandı) | Asıl ağaç derin olduğu için ayrı, sığ bir sunum ağacı: derinlik ve τ K1–K5'te aynı kuralla, α asıl ağaçla aynı. Seçilen: derinlik 4, τ 0,30 (A5-091, CV F2 0,5930). Asıl model değildir; kurallar bundan okunur. | Abdullah Sait Avcı |
| D-125 | 263 bölge one-hot alternatifi | YENİ (Adım 5) | A (Adım 5 önerisi, 11 Aralık'ta onaylandı) | Süre nedeniyle yapılmadı; rapora sınırlılık olarak yazılır (D-11'deki CV alternatifi). | Fatih Kaya |
| D-126 | kNN regresyonu | YENİ (Adım 5) | A (Adım 5 önerisi, 11 Aralık'ta onaylandı) | Uygulanmadı (D-12'deki "süre kalırsa" koşulu sağlanmadı); rapora yazılır. | Fatih Kaya |
| D-127 | Permütasyon önemi | YENİ (Adım 5) | A (Adım 5 önerisi, 11 Aralık'ta onaylandı) | Süre nedeniyle yapılmadı; önem yalnız MDI ile ve sınırları yazılarak verilir. | Fatih Kaya |
| D-128 | Q0,90 satırının τ'su | YENİ (Adım 5) | A (Adım 5 önerisi, 11 Aralık'ta onaylandı) | Q0,90 duyarlılık satırı kendi τ'suyla (0,55) yalnız CV'de raporlanır (CV F2 0,4486); test hücresi yoktur. | Fatih Kaya |
| D-129 | Eğitim skorlarının satırları | YENİ (Adım 5) | A (Adım 5 önerisi, 11 Aralık'ta onaylandı) | SON ve CV eğitim skorları ortak satırlarda (DÖ-1) hesaplanır. | Fatih Kaya |
| D-130 | Hafta sonu oranı ve 15 Ocak | YENİ (Adım 7) | A (Adım 7 önerisi, 11 Aralık'ta onaylandı) | Hafta sonu günlük ortalaması / hafta içi günlük ortalaması; 15 Ocak hesap dışı. | Abdullah Sait Avcı |
| D-131 | Medyan mesafede uzun kayıtlar | YENİ (Adım 7) | A (Adım 7 önerisi, 11 Aralık'ta onaylandı) | 100 milden uzun kayıtlar hariç; 0 mil kayıtlar dahil (ana sürüm). | Abdullah Sait Avcı |
| D-132 | k seçim kuralı | YENİ (Adım 7) | A (Adım 7 önerisi, 11 Aralık'ta onaylandı) | Siluet en yüksek k; farkı 0,02'den küçük adaylar arasından grup gerekçeyle seçebilir. | Abdullah Sait Avcı |
| D-133 | "Ayrık segment yok" eşiği | YENİ (Adım 7) | A (Adım 7 önerisi, 11 Aralık'ta onaylandı) | Siluet < 0,25 → belirgin ayrık segment yok; 0,25–0,50 zayıf ayrılmış; ≥ 0,50 makul ayrılmış. | Abdullah Sait Avcı |
| D-134 | Küme numaralandırma | YENİ (Adım 7) | A (Adım 7 önerisi, 11 Aralık'ta onaylandı) | Kümeler toplam binişe göre büyükten küçüğe 1, 2, … numaralanır. | Abdullah Sait Avcı |
| D-135 | Küçük küme eşiği | YENİ (Adım 7) | A (Adım 7 önerisi, 11 Aralık'ta onaylandı) | 5 bölgeden az bölgeli küme işaretlenir ve bölge sayısıyla raporlanır. | Abdullah Sait Avcı |
| D-136 | KMeans ayarları | YENİ (Adım 7) | A (Adım 7 önerisi, 11 Aralık'ta onaylandı) | k = 2–10; n_init = 10 (k-means++). | Abdullah Sait Avcı |
| D-137 | Kararlılıkta farklı yöntem | YENİ (Adım 7) | A (Adım 7 önerisi, 11 Aralık'ta onaylandı) | Ward bağlantılı hiyerarşik kümeleme, aynı k ve aynı ölçekli veri; ARI ile karşılaştırma. | Abdullah Sait Avcı |
| D-138 | Havalimanı duyarlılığı | YENİ (Adım 7) | A (Adım 7 önerisi, 11 Aralık'ta onaylandı) | Havalimanı bölgeleri çıkarılıp siluet yeniden hesaplanır; yalnız raporlanır, etiketleri değiştirmez. | Abdullah Sait Avcı |
| D-139 | Kümelerin Power BI'a eklenmesi | YENİ (Adım 7) | A (Adım 7 önerisi, 11 Aralık'ta onaylandı) | Power Query'de dim_bolge'ye birleştirme (sol dış, anahtar bolge). | Abdullah Sait Avcı |
| D-140 | Anomalide olay kuralı | YENİ (Adım 8) | A (Adım 8 önerisi, 11 Aralık'ta onaylandı) | Aynı tarih + aynı yön + kesintisiz ardışık saatler = 1 olay; olay ve saat sayısı ayrı yazılır. | Abdullah Sait Avcı |
| D-141 | "Hata mı, keşif mi" şablonu | YENİ (Adım 8) | A (Adım 8 önerisi, 11 Aralık'ta onaylandı) | Kesinti → hata adayı; tatil → keşif (takvim); yankı günü ya da bir hafta önce bilinen olay → yankı; hiçbiri → açıklanamadı, dış veri yok. | Abdullah Sait Avcı |
| D-142 | Bölge düzeyi anomali | YENİ (Adım 8) | A (Adım 8 önerisi, 11 Aralık'ta onaylandı) | Yapılmadı, nedeni süre. | Abdullah Sait Avcı |
| D-143 | Anomali bulgu kuralı | YENİ (Adım 8) | A (Adım 8 önerisi, 11 Aralık'ta onaylandı) | 1,5 × ÇAA veya |z| > 3 kuralını aşan saat bulgudur; iki bayrak ayrı sütunda; z'nin standart sapması örneklemden (ddof = 1). | Abdullah Sait Avcı |
| D-144 | Kural seçimi (eski D-130) | YENİ (Adım 5) | A (Adım 5 önerisi, 11 Aralık'ta onaylandı) | Sunum ağacından 2 "yoğun" + 1 "yoğun değil" yaprak kuralı, kapsamaya göre; kural dili "yoğunluk uyarısı", ağırlıklı sınıf skoru, taban oran ve lift ile. Numara Adım 7–8 ile çakıştığı için D-130'dan taşındı. | Abdullah Sait Avcı |
| D-150 | Birincil model | YENİ (Adım 6) | A (Adım 6 önerisi, 11 Aralık'ta onaylandı) | İki görevde de rastgele orman (reg_orman, sin_orman); test açılmadan 6.0'da donduruldu, test 11 Aralık'ta bu seçimle açıldı. Ağaç açıklanabilir karşılaştırma modeli ve betimsel D-26 satırı olarak kalır. | Abdullah Sait Avcı |
| D-151 | D-25 sürümlerinde bölge listeleri | YENİ (Adım 6) | A (Adım 6 önerisi, 11 Aralık'ta onaylandı) | aktif_bolgeler, dusuk_hacim ve hacim_katmani ana sürümden sabit; kayma ayrıca raporlanır (sifir_mesafesiz'de 8 bölge). | Abdullah Sait Avcı |
| D-152 | ROC/PR kapsamı | YENİ (Adım 6) | A (Adım 6 önerisi, 11 Aralık'ta onaylandı) | ROC/PR eğrileri, ROC-AUC ve AP yalnız aktif 191 bölgede; karışıklık matrisi ve F2 263 bölgede. | Abdullah Sait Avcı |
| D-153 | Alt grup tablolarında 0 ve NaN | YENİ (Adım 6) | B (A6-02 denetim önerisi, 11 Aralık'ta onaylandı) | Seçenek (b): NaN yalnız payda 0 iken; pay 0 ve payda > 0 iken 0 (Power BI DIVIDE ile aynı); gerekçe neden_notu sütununda. | Abdullah Sait Avcı |

## Grubun kararları — tam metin

### D-01 · Hedefin tanımı

**Seçimimiz:** A ve B (ortak) · **Savunan:** Fatih Kaya

Projede tahmin edilecek hedef değişken, her bölgede bir saat içinde başlayan taksi yolculuklarının (binişlerin) sayısı olarak belirlenmiştir.

Bölge bilgisi PULocationID, zaman bilgisi ise tpep_pickup_datetime alanından elde edilecektir. Zaman damgaları saat başına aşağı yuvarlanacaktır. Örneğin 12:00 satırındaki değer, 12:00–12:59 arasında başlayan yolculukların sayısıdır.

Yolcu sayısını (passenger_count) kullanmıyoruz, çünkü bu sütunda 140.162 eksik ve 31.465 sıfır değer bulunuyor. Bu önemli bir eksiklik; ayrıca bir yolculukta birden fazla kişi seyahat ediyor olabilir ve bununla ilgili elimizde bir ayrım yok.

### D-02 · Izgara ve kaydı olmayan hücreler

**Seçimimiz:** A (iyileştirilmiş) · **Savunan:** Fatih Kaya

Modelin yanlı bir sonuç vererek talebin oldukça düşük olduğu bölgelerdeki kişileri mağdur etmemesi için 263 bölgenin tamamını kapsayan 744 saatlik tam ızgara oluşturulacaktır. Ham veride kaydı bulunmayan bölge-saat hücreleri, şehir genelinde veri kesintisi olmadığı doğrulandığında "kayıtlı biniş = 0" olarak değerlendirilecektir. Şehir genelinde veri kesintisi tespit edilen saatler ise veri yok anlamına geldiğinden NaN olarak işaretlenecektir.

Eksik değerler gecikmeli ve hareketli ortalama özniteliklerine taşınacak, sıfırla doldurulmayacaktır.

Gerekli öznitelikleri eksik olan gözlemler ilgili modelin eğitimine ve değerlendirmesine alınmayacak ve çıkarılan gözlem sayısı raporlanacaktır. Bu kararla beraber uydurma verilerin oluşmasını önlemeyi düşünüyoruz.

Karşılaştırma tablosunda ise bütün yöntemler (tabanlar ve duyarlılık profili dahil), ana profilin bütün öznitelikleri ve hedefi dolu olan ortak satırlarda ölçülür; dışarıda kalan satır sayısı tabloya yazılır. Yönerge aynı bölmeyi ve aynı test penceresini, tek tabloda istiyor (Yönerge s.12, s.29). Kesinti saati yoksa bu kural hiçbir satırı değiştirmez.

### D-03 · Ay dışı tarihler ve 264/265

**Seçimimiz:** A ve B (ortak) · **Savunan:** Fatih Kaya

Analizimizin yalnızca Ocak 2024 dönemini kapsaması nedeniyle bu tarih aralığının dışında kalan 18 kayıt veri setinden çıkarılacaktır.

Başlangıç bölgesi 264 (Unknown) veya 265 (Outside of NYC) olan toplam 12.018 kayıt, başlangıç konumu belirlenemediği için analiz kapsamına alınmayacaktır. Ancak başlangıç bölgesi geçerli olup yalnızca bitiş bölgesi 264 veya 265 olan yolculuklar korunacaktır. Başlangıç bölgesi kapsam dışında olan kayıtları çıkarıyoruz, çünkü kapsam dışı bir bölge için çıkacak sonuca göre karar veremeyiz: şehir dışındaki bir bölgeye taksi gönderemiyoruz.

### D-04 · Düşük hacimli bölgeler

**Seçimimiz:** A (iyileştirilmiş) · **Savunan:** Fatih Kaya

1–14 Ocak verilerine göre saat başına ortalama 0,13 binişin altında kalan bölgeler düşük hacimli olarak sınıflandırılacaktır. Ana model aktif bölgeler üzerinde kurulacak, düşük hacimli bölgeler için ilgili bölgenin eğitim verisinden hesaplanan ortalama biniş sayısı tahmin olarak kullanılacaktır. Bu bölgeler değerlendirme dışında bırakılmayacak, hata değerleri ayrıca raporlanacaktır.

Ayrıca aktif bölgelerde en yoğun 10 bölge, orta hacimli ve düşük hacimli bölgeler ayrı gruplar olarak değerlendirilecektir. Bu hacim katmanları da aynı 1–14 Ocak verisinden belirlenir; böylece liste hiçbir doğrulama ya da test gününü görmez.

Bu kırılım, ortalama hatanın en yoğun bölgeler tarafından belirlenmesini önler ve düşük hacimli bölgelerin sonuçlarını raporda görünür kılar.

### D-05 · Eğitim, doğrulama ve test kesimleri

**Seçimimiz:** A · **Savunan:** Fatih Kaya

Isınma verisi: 1–7 Ocak

Eğitim ve doğrulama verisi: 8–24 Ocak

Test verisi: 25–31 Ocak

Test haftasının eğitim haftalarına kıyasla %4,3 daha yüksek günlük ortalamaya sahip olması ayrıca raporlanacaktır.

### D-06 · Çapraz doğrulama şeması

**Seçimimiz:** Başka (gerekçede) · **Savunan:** Fatih Kaya

Veri sızıntısı yaşanmaması için eğitim ve doğrulama verilerini kronolojik sırayla ayıran genişleyen pencere yöntemi tercih edilecektir. İlk katta 8–14 Ocak, ikinci katta 8–16 Ocak ve devamında giderek genişleyen eğitim verileri kullanılacaktır; her katın doğrulaması eğitimin hemen ardından gelen 48 saattir. Her katta eğitimin son zaman damgasının doğrulamanın ilk zaman damgasından önce olduğu kontrol edilecektir. Aynı saat içerisindeki bütün bölgeler aynı katta tutulacak, ön işleme adımları yalnızca ilgili eğitim katında gerçekleştirilecektir. Beş katın sonuçları ortalama ve standart sapma ile raporlanacak ve model performansı geçen saatin talebi taban çizgisiyle karşılaştırılacaktır.

Katlar farklı yoğunluklara sahip farklı günleri (hafta sonu, tatil) kapsadığından katların başarıları arasında farklılık görünebilir. 48 saatlik doğrulama dilimlerinin farklı gün türlerinden etkilenme ihtimalini değerlendirmek için 3 × 72 saatlik alternatif düzen de incelenecektir (eğitim 8–15 → doğrulama 16–18, 8–18 → 19–21, 8–21 → 22–24 Ocak). Ayar seçimi 5 × 48 düzeninde yapılır; 3 × 72 yalnız sağlamlık kontrolüdür.

### D-07 · Taban çizgileri

**Seçimimiz:** A · **Savunan:** Abdullah Sait Avcı

Modellerimizin bir işe yarayıp yaramadığını görmek için onları hiç model kurmadan yapılabilecek basit tahminlerle karşılaştıracağız. Regresyonda dört taban kullanılacaktır:

- **B1, geçen saatin talebi:** Yönergenin zorunlu tabanıdır ve başarı ölçütümüz buna göre yazıldı (D-26).
- **B2a, eğitimdeki bütün hücrelerin ortalaması:** Dersteki “ortalamayı tahmin et” modelidir.
- **B2b, her bölgenin kendi eğitim ortalaması:** D-04'te düşük hacimli bölgeler için kullanılan tahmindir.
- **B3, geçen haftanın aynı saati:** Verideki haftalık döngüyü temsil eder.

D-09'da tanımlanan son 3 ve son 24 saatin ortalaması da aynı tabloda basit yöntem olarak yer alacaktır. Sınıflandırmada iki taban kullanılacaktır: “hepsi çoğunluk” ve kalıcılık (D-13). “Hepsi çoğunluk” tabanının duyarlılığı ve F2'si tanım gereği 0 olduğu için tabloya bir de “hepsi yoğun” referans satırı eklenir: duyarlılığı 1'dir ve F2'si yalnızca yoğun sınıf oranına bağlıdır (oran %25 ise 0,625). Böylece D-26'daki duyarlılık ölçütünün ne anlama geldiği görülür.

Taban ortalamaları ve sınırlar yalnızca eğitim verisinden, çapraz doğrulamada her katın eğitim diliminden hesaplanacaktır. Test haftasının ortalamasını kullanmak sızıntı olurdu. B3'ün ısınma dönemini uzatmadığını da not ediyoruz: B3 yalnızca doğrulama ve test saatlerinde bir hafta öncesine bakar, bu saatler de 15 Ocak'tan başlar.

Tüm tabanlar ve modeller aynı katlarda, aynı tabloda karşılaştırılacaktır. Modelimiz geçen saatin talebini geçemezse bunun nedeni raporda açıklanacaktır (Yönerge s.29).

### D-08 · Gecikmeli öznitelikler

**Seçimimiz:** A (iyileştirilmiş) · **Savunan:** Fatih Kaya

Ana model: `{1, 2, 3, 24, 168}`

Duyarlılık denemesi: `{1, 2, 3, 24}`, 2 Ocak'tan başlayan eğitimle. lag_168 olmadığında ısınma 1 güne iner; bu denemede ma_168 ve ondan türeyen lag1_fark da çıkarılır (D-11).

Model, tahmin edeceği bölgenin 1, 2, 3, 24 ve 168 saat önceki biniş sayılarını kullanacaktır. Veri setinde haftalık tekrarlar görüldüğü için bu şekilde karar alınmıştır. Bu tekrarın model performansına etkisi duyarlılık denemesiyle karşılaştırılacaktır.

Gecikmeler bölmeden önce, kesintisiz saatlik seri üzerinde bölge bölge hesaplanır. Doğrulama ve test saatlerinin gecikmeleri önceki saatlerin gerçekleşmiş binişlerini kullanır; bu değerler karar anında bilindiği için sızıntı değildir (D-90, D-93).

### D-09 · Hareketli ortalama

**Seçimimiz:** A (iyileştirilmiş) · **Savunan:** Fatih Kaya

`ma_3`, `ma_24` ve `roll_std_24h` öznitelikleri. Her bölge için ayrı hesaplama, bir saatlik kaydırma (`shift(1)`) ve hareketli ortalamaların tek başına tahmin yöntemi olarak karşılaştırılması. `ma_168` D-11 kapsamında değerlendirilecek.

Saatlik taksi talebinin yalnızca bir önceki saatin değerinden değil, geçmiş saatlerdeki genel talep eğiliminden de etkilenebileceğini düşünüyoruz. Bu nedenle son 3 ve 24 saatin ortalamasını modelimize öznitelik olarak ekleyeceğiz. Ayrıca son 24 saatteki standart sapmayı kullanarak talep değişkenliğini de modele tanıtacağız. Veri sızıntısını önlemek için bütün hareketli ortalamalar bir saat kaydırıldıktan sonra hesaplanacak ve her bölgenin geçmiş verisi kendi içerisinde değerlendirilecektir. Hareketli ortalamaların katkısını ölçebilmek için bunları içeren ve içermeyen modeller aynı bölge öznitelikleri ve aynı çapraz doğrulama katları üzerinde karşılaştırılacaktır. Ayrıca son 3 ve 24 saatin ortalamasını doğrudan tahmin olarak kullanan basit yöntemler kurulacak ve sonuçları diğer modellerle karşılaştırılacaktır.

### D-10 · Takvim öznitelikleri

**Seçimimiz:** A ve B (ortak) · **Savunan:** Fatih Kaya

Saat, haftanın günü, hafta sonu ve resmî tatil olmak üzere dört takvim özniteliği tutulacak. Sinüs/kosinüs dönüşümü yalnızca kNN modeli kullanılırsa uygulanacak.

Saat bilgisi 0–23, haftanın günü 0–6 aralığında öznitelik olarak eklenecektir.

Hafta sonu ve resmî tatil bilgilerini ikili değişkenler olarak oluşturacağız. Saat bilgisinin döngüsel yapısının uzaklık hesaplamalarında daha doğru temsil edilmesi için kNN modeli kullanılırsa sinüs ve kosinüs dönüşümleri de denenecektir. Ancak 1 Ocak gününün ısınma döneminde kalması ve test haftasında resmî tatil bulunmaması nedeniyle tatil özniteliğinin model başarısına katkısının tam olarak ölçülememesi projenin kısıtlarından biridir. Rapora eklenecektir.

### D-11 · Bölge kimliğinin girişi

**Seçimimiz:** A (iyileştirilmiş) · **Savunan:** Fatih Kaya

**Borough + service_zone One-Hot Encoding + ma_168**

ma_168'den türeyen `lag1_fark = lag_1 − ma_168` sütunu da eklenir: geçen saatin binişinin, bölgenin son bir haftalık ortalamasından ne kadar saptığını gösterir. Bu sütun, D-13'teki bölge başına sınırla tanımlanan “bölgenin olağan düzeyinin üstünde” durumunu ağacın tek bir soruyla sormasını sağlar (D-14). İki bileşeni de bir saat kaydırılmış geçmişten hesaplandığı için sızıntı yaratmaz.

Alternatif olarak 263 bölgeli one-hot encoding çapraz doğrulama sürecinde karşılaştırılabilir. Hedef kodlama ise ancak kat içi ve sızıntısız kurulursa değerlendirilmeli.

### D-12 · Regresyon modelleri

**Seçimimiz:** A · **Savunan:** Fatih Kaya

Verimiz bölge × saat satırlarından oluşan bir tablo verisidir. Saatlik talep, saate ve gün tipine göre doğrusal olmayan biçimde değişir: gün içinde sabah ve akşam olmak üzere iki zirve vardır, aynı saatin etkisi de hafta içi ve hafta sonunda farklıdır. Bu nedenle ana model olarak budanmış regresyon ağacı ve rastgele orman kullanılacaktır.

Regresyon ağacı bu deseni eşik sorularıyla yakalar ve ölçekleme gerektirmez; kuralları iş diline çevrilebilir. Yönergenin açıklanabilir model şartını 5. adımda sınıflandırma ağacıyla karşılıyoruz; regresyon ağacından da karşılaştırma için bir kural gösterilebilir (D-14). Rastgele orman aynı yaklaşımı çok sayıda ağacın ortalamasıyla daha kararlı hâle getirir. Ancak kuralı okunamadığı için açıklanabilir model olarak değil, ikinci model olarak kullanılacaktır.

Süre kalırsa üçüncü model olarak ölçekli kNN regresyonu eklenecektir; H08'de işlenen bu kullanımda kNN, komşuların sayısal değerinin ortalamasını tahmin eder (H08-sunum s.31). D-10'daki sinüs/kosinüs dönüşümü, D-21'deki z-skoru ve D-96'daki öznitelik eleme kararları bu model için alınmıştır.

Bazı modeller kullanılmayacaktır. Ridge regresyonu derste yalnızca düzenlileştirme örneği olarak geçiyor (H03-ders-notu s.31–32); doğrusal bir model olduğu için aşağıdaki doğrusal regresyon gerekçesi onun için de geçerlidir. SVM ve yapay sinir ağları ders kapsamı dışındadır. Boosting ise H07'de yalnızca “süre kalırsa” işaretli ek konu olarak geçiyor. Doğrusal regresyon da ana model olarak seçilmedi, çünkü iki zirveyi ve saat × gün etkileşimini ancak çok sayıda ek sütunla yakalayabilir.

Bütün modellerin ayarları D-06'daki zaman sıralı çapraz doğrulama katlarında seçilecektir. Test haftası yalnızca en sonda, bir kez kullanılacaktır (D-94). Ağaç, orman ve kNN eğitimde görülen değerlerin ortalamasını tahmin ettiği için eğitimdeki en yüksek değerin üstüne çıkamaz. Test haftası eğitimden %4,3 daha yoğun olduğundan zirve saatlerde az tahmin riski vardır; bunun büyüklüğü işaretli hatayla ölçülecek (D-15) ve D-24'te raporlanacaktır.

### D-13 · Sayı olan hedefi sınıfa çevirmek

**Seçimimiz:** Başka (gerekçede) · **Savunan:** Fatih Kaya

Yönergenin 5. adımı sınıflandırma istiyor, oysa hedefimiz bir sayı (bölge × saat biniş sayısı). Bu yüzden hedef iki sınıfa çevrilecektir: “yoğun saat” (1) ve “yoğun değil” (0). Hücrelerin %61,1'i sıfır ve medyan 0 olduğu için eşit frekanslı üç sınıf çöker, bu nedenle tek sınırlı ikili sınıf seçildi.

Sınır her bölge için ayrı belirlenecektir. Bir saat, o bölgenin eğitim dönemindeki 75. yüzdeliğini aşarsa yoğun sayılır. Şehrin tamamı için tek sınır kullansaydık büyük bölgeler hemen her saat yoğun, küçük bölgeler hiçbir saat yoğun olmazdı. Model yoğun saati değil yoğun bölgeyi öğrenirdi.

Bölge başına sınır, sınıflandırmaya regresyondan farklı bir iş verir. Regresyon filo merkezinin “hangi bölgeye kaç araç” sıralamasını (D-26) yapar. Sınıflandırma ise “bu bölge bu saat kendi olağan düzeyinin üstünde mi, ek araç gönderilsin mi?” sorusunu cevaplar.

Sakin bölgelerde 75. yüzdelik 0 ya da 1 çıkabilir. Tek bir binişin “yoğun” sayılmaması için sınır en az 1 alınacak, yani bir saatin yoğun sayılması için en az 2 biniş gerekecektir.

Sınırlar bütün bölgeler için aynı kuralla, yalnızca eğitim döneminden hesaplanır; çapraz doğrulamada her sınır yalnızca o katın eğitim diliminden hesaplanır (D-06). Test haftasının sınırın belirlenmesinde hiçbir payı yoktur. Modeller yalnızca aktif bölgelerde eğitilir (D-04). Düşük hacimli bölgelerde regresyondaki gibi model kurulmaz: tahmin, bölgenin eğitim ortalamasının sınırı aşıp aşmamasına göre verilir. Bu ortalama saatte 0,13 binişin altında, sınır ise en az 1 olduğu için tahmin pratikte “yoğun değil”dir. Bu bölgeler değerlendirmeden çıkarılmaz; sonuçları hacim katmanına göre ayrı raporlanır (D-04, D-15).

Sınır için 90. yüzdelik yerine 75. yüzdelik seçildi. 90'da yoğun sınıf yaklaşık %10'a düşer ve SMOTE gerekebilir. 75'te yoğun sınıfın yaklaşık %25 olması beklenir; ancak biniş sayıları tam sayı olduğundan sınıra eşit saatler yoğun sayılmaz ve alt taban da eklendiği için gerçek oran daha düşük çıkabilir. Oran eğitimde ölçülür; dengesizlik için sınıf ağırlığı ve karar eşiği taraması kullanılır. Ölçülen oran %15'in altında kalırsa SMOTE da yalnızca eğitim katında denenir ve deney günlüğüne yazılır (D-94). Karar eşiği, beş katın doğrulama dilimlerinde ortalama F2'yi en yüksek yapan değer olarak seçilir ve dondurulur; test haftasıyla seçilmez. 90. yüzdelik yalnızca bir duyarlılık satırı olarak raporlanacaktır.

Modeller budanmış karar ağacı ve rastgele orman olacaktır. Öznitelikler regresyonla aynıdır, böylece iki adımın sonuçları karşılaştırılabilir. Bölge başına sınır kullanıldığı için D-11'deki `lag1_fark` (lag_1 − ma_168) sütunu, ağacın “bölgenin olağan düzeyinin üstünde mi?” sorusunu doğrudan sormasını sağlar. Karşılaştırma için iki taban kullanılacaktır: “hepsi çoğunluk” ve kalıcılık (“geçen saat yoğun idiyse bu saat de yoğun”). “Hepsi çoğunluk” tabanı hiç yoğun saat yakalamadığı için duyarlılığı ve F2'si sıfırdır. Bu yüzden asıl karşılaştırma kalıcılık tabanıyla yapılır; “hepsi yoğun” tahmininin F2'si de referans satırı olarak verilir (D-07).

Eğitim ve test haftasındaki yoğun sınıf oranları ayrıca raporlanacaktır.

### D-14 · Açıklanabilir model

**Seçimimiz:** A (iyileştirilmiş) · **Savunan:** Abdullah Sait Avcı

Açıklanabilir modelimiz budanmış karar ağacıdır. Yönerge bu şartı sınıflandırma adımında istediği için (Yönerge s.4) rapordaki ana kurallar D-13'teki sınıflandırma ağacından okunacaktır. Regresyon ağacından da karşılaştırma amacıyla bir kural gösterilebilir.

Ağacın derinliği ve budama katsayısı (α), D-06'daki zaman sıralı çapraz doğrulama katlarında seçilecektir; test haftası bu seçimde kullanılmayacaktır. Seçilen ağaç 4 katmandan derin çıkarsa sunum için ayrıca 3–4 katmanlı bir “sunum ağacı” gösterilecektir. Bu ağacın asıl model olmadığı raporda belirtilecek ve onun skoru da asıl modelin yanında verilecektir.

Ağacın metin çıktısından (export_text) 2–3 yol seçilip iş diline çevrilecektir. Örnek biçim: “EĞER geçen saatin binişi bölgenin son bir haftalık ortalamasından a kadar fazlaysa (lag1_fark > a) VE saat 17–20 arasındaysa İSE bu saat büyük olasılıkla yoğundur.” Kurallardaki sayılar modelden alınacaktır.

Aşırı öğrenmeyi gizlememek için ağacın eğitim, çapraz doğrulama ve test skorları yan yana raporlanacaktır (D-15). Öznitelik önemi (MDI) de verilecektir; permütasyon önemi (H07-detay s.5, ek okuma) süre kalırsa doğrulama katlarında karşılaştırma olarak hesaplanır. D-96'da benzer öznitelikleri birlikte tutmaya karar verdiğimiz için önem tek tek sütunlara değil, öznitelik gruplarına göre yorumlanacaktır. Önemin bir neden-sonuç ilişkisi göstermediği raporda ayrıca belirtilecektir (H07-ders-notu s.11).

### D-15 · Değerlendirme ölçütleri

**Seçimimiz:** A (iyileştirilmiş) · **Savunan:** Abdullah Sait Avcı

Regresyonda ana ölçüt MAE, yardımcı ölçüt RMSE olacaktır. İkisi de hedefin birimi olan “biniş/saat” ile yazılır. MAE bir bölgenin bir saatinde ortalama kaç biniş şaşırdığımızı gösterir. RMSE büyük hataları daha çok cezalandırır. Bunlara ek olarak işaretli ortalama hata (tahmin − gerçek) raporlanacaktır. Bu ölçüt eksiyse model az tahmin ediyordur. Test haftası eğitimden %4,3 daha yoğun olduğu ve ağaç tabanlı modeller eğitimdeki en yüksek değerin üstüne çıkamadığı için bu yön bilgisi önemlidir. R² yalnızca bu ölçütlerin yanında verilecektir. Hücrelerin %61,1'inde gerçek değer sıfır olduğu ve sıfıra bölünemediği için yüzde hata (MAPE) kullanılmayacaktır.

Sonuçlar tek bir ortalamayla verilmeyecektir. En yoğun 10 bölge binişlerin %39,5'ini aldığı için ortalama hatayı bu bölgeler belirler. Bu nedenle sonuçlar en yoğun 10, orta hacimli ve düşük hacimli bölgeler için ayrı ayrı raporlanacaktır; katmanlar 1–14 Ocak verisinden belirlenir (D-04). Ayrıca bölge bazında medyan MAE verilecektir.

Aşırı öğrenmeyi görebilmek için her modelin eğitim hatası, çapraz doğrulama hatası (5 katın ortalaması ± standart sapması) ve test hatası yan yana yazılacaktır. Tüm sonuçlar D-07'deki tabanlarla, özellikle geçen saatin talebi tabanıyla karşılaştırılacaktır.

Sınıflandırmada karışıklık matrisi, duyarlılık, kesinlik, F2, PR eğrisi ve ROC eğrisi raporlanacaktır; dengesiz veride yardımcı ölçüt olarak MCC de verilir (H09-sunum s.16). Yoğun saatleri kaçırmak, yani yolcunun araç bulamaması ve gelirin kaybolması, gereksiz yere araç göndermekten daha pahalı kabul edildi. Bu bir iş varsayımıdır. Bu nedenle duyarlılığa daha çok ağırlık veren F2 ana ölçüt olarak seçilmiştir (H09-sunum s.10–11). Yoğun sınıf yaklaşık %25 ya da daha az olduğu için doğruluk tek başına bir şey anlatmaz ve ana ölçüt olarak kullanılmayacaktır. Sonuçlar “hepsi çoğunluk” ve kalıcılık tabanlarıyla ve “hepsi yoğun” referans satırıyla karşılaştırılacaktır (D-07, D-13).

### D-16 · OLAP küpü

**Seçimimiz:** A (iyileştirilmiş) · **Savunan:** Abdullah Sait Avcı

Adım 4'te OLAP küpü ve pivot özeti kullanılacaktır. Birliktelik kuralı kullanılmayacaktır, çünkü bu yöntem bir işlemde birden çok öğenin bulunduğu sepet yapısı ister. Verimizde her satır tek bir yolculuktur ve böyle bir yapı yoktur.

Küp yıldız şemasıyla kurulacaktır. Olgu tablosunun tanesi D-01'deki tanımla aynıdır: bir satır, bir bölgede bir takvim saatini temsil eder. Olgu tablosunda yalnızca toplanabilir iki ölçü yer alacaktır: biniş sayısı ve toplam mesafe. 100 milden uzun 59 kaydın mesafesi hatalı olabileceği için toplam mesafeye katılmaz; bu kayıtlar biniş olarak sayılmaya devam eder (D-25). Ortalama mesafe gibi ortalamalar olgu tablosuna konmayacaktır. Ortalamalar toplanamaz: iki bölgenin ortalamaları toplanarak ilçenin ortalaması elde edilemez ve roll-up yanlış sonuç verir. Ortalama mesafe Power BI'da toplam mesafe ÷ biniş sayısı DAX ölçüsüyle hesaplanacaktır.

Bölge boyutunda iki hiyerarşi bulunacaktır: bölge → ilçe ve bölge → hizmet bölgesi. Hizmet bölgeleri ilçelerin içinde kalmadığı için ikisi tek bir zincir olarak kurulmaz: taxi_zone_lookup.csv'ye göre Boro Zone beş ilçeye yayılır, Manhattan'da hem Yellow Zone hem Boro Zone, Queens'te hem Boro Zone hem Airports vardır. Zaman boyutunda saat → gün → hafta hiyerarşisi ile hafta sonu, tatil ve dönem (ısınma, eğitim, test) bilgileri yer alacaktır.

Küp üzerinde beş işlem gösterilecektir:

- **Roll-up:** bölgeden ilçeye çıkmak.
- **Drill-down:** günden saate inmek.
- **Slice:** yalnızca test haftası.
- **Dice:** Manhattan ve akşam saatleri.
- **Pivot:** ilçe × haftanın günü tablosu.

### D-17 · Bölge kümelemesi

**Seçimimiz:** A (iyileştirilmiş) · **Savunan:** Abdullah Sait Avcı

Adım 7'de benzer talep profiline sahip bölgeleri gruplamak için bölge düzeyinde kümeleme yapılacaktır. Analiz birimi bölgedir. Yalnızca D-04'te aktif olarak belirlenen bölgeler kullanılacaktır, çünkü düşük hacimli bölgelerde (1–14 Ocak'ta saatte ortalama 0,13 binişin altı) saat payları çok az yolculuktan hesaplanır ve güvenilir değildir.

Her bölge için şu özellikler yalnızca eğitim penceresinden (8–24 Ocak) hesaplanacaktır:

- Günün beş dilimindeki biniş payları: 00–05, 06–10, 11–15, 16–20, 21–23. Dilimler günün 24 saatini eksiksiz kapsar.
- Hafta sonu oranı.
- Medyan yolculuk mesafesi. Çok uzun hatalı kayıtlardan etkilenmediği için ortalama yerine medyan seçildi.
- Havalimanı payı: bölgeden başlayan yolculuklar içinde biniş ya da iniş bölgesi havalimanı (1 Newark, 132 JFK, 138 LaGuardia) olanların payı. Havalimanı bölgelerinde bu pay 1'dir; öteki bölgelerde havalimanına giden yolculukların payını gösterir. Airport_fee sütunu eksik bir blok içerdiği için kullanılmaz.

Toplam hacim kümelemeye alınmayacaktır, yoksa kümeler yalnızca “büyük bölge / küçük bölge” ayrımına indirgenir. Hacim, kümeler oluştuktan sonra profillere eklenecektir.

Özellikler z-skoru ile ölçeklenecek (D-21) ve k-ortalamalar ile kümelenecektir. Küme sayısı dirsek yöntemi ve siluet skoru ile seçilecektir. Kümelerin kararlı olup olmadığı komşu k değerleriyle ve farklı bir başlangıçla kontrol edilecektir. Küme etiketi tahmin modeline girmeyecektir, böylece doğrulama günlerine sızıntı olmaz. Düşük hacimli bölgeler kümelenmediği için Power BI'da “kümelenmedi” etiketiyle gösterilir (D-22).

Her küme ham birimdeki ortalamalarıyla tek cümlede tarif edilecektir; örneğin “binişlerinin çoğu akşam olan, hafta sonu daha yoğun, kısa mesafeli bölgeler”. Siluet skoru düşük çıkarsa zorlama bir hikâye yazılmayacak, “bu veride belirgin ayrık segmentler yok” sonucu raporlanacaktır.

### D-18 · Anomali tespiti

**Seçimimiz:** A (iyileştirilmiş) · **Savunan:** Abdullah Sait Avcı

Verimiz 744 saatlik, düzenli günlük ve haftalık döngüsü olan bir zaman serisidir. Elimizde doğrulama için bir karşılık da vardır: D-10'da kullandığımız resmî tatil takvimi. Bu nedenle 8. adımda anomali tespiti uygulanacaktır.

Aradığımız aykırılık, şehir genelinde bir saatteki toplam binişin beklenenden çok yüksek ya da çok düşük olmasıdır. Beklenen değer olarak geçen haftanın aynı saati (D-07'deki B3 tabanı) kullanılacak, artık “gerçek − geçen haftanın aynı saati” olarak hesaplanacaktır. Orman gibi eğitim verisine çok iyi uyan bir modelin artıkları dar çıkacağı ve testte fazla yanlış alarm üreteceği için model tahmini kullanılmayacaktır.

Eşik yalnızca eğitim penceresinin (8–24 Ocak) artıklarından, 1,5 × ÇAA kuralıyla belirlenecektir. |z| > 3 kuralı kontrol olarak ayrıca uygulanacaktır. Analiz önce şehir genelinin saatlik serisinde, sonra günlük toplamlarda yapılacak; süre kalırsa aktif bölgelere genişletilecektir.

Bulunan her saat ya da gün için “hata mı, keşif mi?” sorusu yanıtlanacaktır. Bulgular tatil takvimiyle (15 Ocak) ve veri kesintisi kontrolüyle (D-02) karşılaştırılacaktır. 3. adımda kayıt düzeyindeki imkânsız değerler temizlenmişti; bu adımda bulunan olağan dışı saatler silinmeyecek, bulgu olarak yorumlanacaktır (D-19).

Yöntemin iki sınırı raporlanacaktır. Geçen haftanın aynı saati ancak 8 Ocak'tan itibaren mevcut olduğu için 1–7 Ocak (1 Ocak tatili dahil) bu yöntemle incelenemez; Aralık verisi indirilmiyor (D-91). Ayrıca bir haftadaki olağan dışı değer, bir hafta sonraki aynı saatte ters işaretli bir artık olarak yankı yapabilir: 1 Ocak'ın yankısı 8 Ocak'a, 15 Ocak'ın yankısı 22 Ocak'a düşer. Bu iki gün ve bilinen bir olaydan tam bir hafta sonraya denk gelen bulgular ayrıca kontrol edilecektir.

### D-19 · Aykırı değer ve anomali ayrımı

**Seçimimiz:** A ve B (ortak) · **Savunan:** Fatih Kaya

Adım 3'te yolculuk kayıtları tek tek değerlendirilerek belirlediğimiz kurallara göre geçersiz veya imkânsız kayıtlar veri setinden çıkarılacaktır.

Temizlenmiş veri üzerinde 1,5 x ÇAA yöntemi kullanarak belirleyeceğimiz üst sınırın üzerindeki verileri silemeyiz çünkü saatlik talep değerlerinde uyguladığımızda bu veri yoğunluk olarak karşımıza çıkar. Bu projede yoğun saatleri tespit etmeye çalışıyoruz, onları silemeyiz.

### D-20 · Eksik değerler

**Seçimimiz:** A ve B (ortak) · **Savunan:** Fatih Kaya

Sütunlarda bulunan eksiklikler hedef sütunumuz olan saatlik biniş sayısının hesabını etkilemiyor. Ayrıca model girdisi olarak kullanılmayacağı için doldurmaya gerek yoktur. Bu nedenle yolculuk kayıtları korunacak; `passenger_count = 0` gizli eksik, `RatecodeID = 99` ise yer tutucu değer olarak `NaN` şeklinde işaretlenecek, diğer eksikler de doldurulmadan bırakılacaktır. `payment_type = 0` olan kayıtlarla eksik değerli kayıtların örtüşmesi ayrıca ölçülecek; bu kayıtların aynı olduğu doğrulanmadan böyle bir varsayım yapılmayacaktır.

### D-21 · Ölçekleme, log ve negatif tahmin

**Seçimimiz:** A · **Savunan:** Fatih Kaya

Projemizde kullanılan modellerin farklı ölçekleme ihtiyaçları bulunduğundan bütün modellere aynı ön işleme yöntemini uygulamayacağız. Karar ağacı ve Rastgele Orman modellerinde değişkenleri eşiklere göre değerlendirdikleri için ölçekleme yapmayacağız. kNN ve kümeleme gibi uzaklık temelli yöntemlerde ise büyük sayısal değerlere sahip özniteliklerin sonucu baskılamasını önlemek için Z-skoru yöntemini kullanacağız. Hedef değişkenimizde çok sayıda sıfır ve yüksek talep değerleri bulunduğundan ham hedef ile log1p dönüşümü uygulanmış hedefi aynı çapraz doğrulama katlarında karşılaştıracağız. Log dönüşümlü tahminleri orijinal biniş/saat birimine geri dönüştürerek değerlendireceğiz. Ayrıca gerçek hayatta negatif taksi talebi mümkün olmadığından modelin ürettiği negatif tahminleri sıfıra çekeceğiz. Ölçekleyici ve diğer ön işleme parametrelerini yalnızca ilgili eğitim verisinden öğreneceğiz.

### D-22 · Power BI raporu

**Seçimimiz:** A (iyileştirilmiş) · **Savunan:** Abdullah Sait Avcı

Power BI raporu Import modunda ve yıldız şemasıyla kurulacaktır. Şema şu tablolardan oluşur:

- **Olgu tablosu:** D-01 ve D-16'daki taneyle, bir satır = bir bölge × bir saat. Ölçüleri biniş sayısı ve toplam mesafedir.
- **Bölge boyutu:** Bölge, ilçe, hizmet bölgesi, hacim katmanı ve küme bilgisi (düşük hacimli bölgeler için “kümelenmedi”).
- **Zaman boyutu:** Saat, gün, hafta, hafta sonu, tatil ve dönem.
- **Test tahminleri tablosu:** Test haftasındaki gerçek değer, model tahmini ve hata.
- **Anomali tablosu:** D-18'de bulunan saatler.

Ortalamalar olgu tablosunda tutulmayacak, DAX ölçüleriyle toplamlardan hesaplanacaktır (D-16).

Rapor beş sayfadan oluşacaktır:

1. **Özet:** Toplam biniş, günlük ve saatlik desen.
2. **Bölgeler:** OLAP işlemlerinin dilimleyicilerle gösterildiği sayfa.
3. **Model:** Tabanlar ve modellerin hataları, saat bazında hata.
4. **Eşitlik:** İlçe ve hacim katmanına göre hata ve az tahmin.
5. **Segmentler ve anomaliler:** Kümelerin profilleri ve bulunan olağan dışı saatler.

Eşitlik sayfası, D-23'teki düşük hacimli bölgelerin zarar görebileceği iddiasını sayıyla göstermek için eklenmiştir. D-15'teki işaretli hata ve hacim kırılımı bu sayfada yer alacaktır.

Mahremiyeti korumak için 1–2 binişli seyrek hücreler raporda gizlenecektir. Derste işlenen Strava vakasında, yalnız toplam yoğunluk gösterildiği hâlde seyrek bir bölgedeki küçük bir küme gizli bir yeri ortaya çıkarmıştı (H10-sunum s.26).

### D-23 · Etik

**Seçimimiz:** A ve B (ortak) · **Savunan:** Abdullah Sait Avcı

Etik bölümü katalogdaki soruyla başlayacaktır: “Talebi düşük görünen bölgelere araç gönderilmezse ne olur?” (Yönerge s.29). Verimiz gerçek talebi değil, karşılanan talebi ölçer. Taksi bulamayan yolcu veride görünmez. Bu yüzden az araç giden bir bölgede biniş az görünür. Model oraya daha az araç önerir, bölge daha da az biniş üretir ve tahmin kendini doğrular. D-04'te düşük hacimli sayılan bölgeler (profil kartında ayda 100'den az binişli 71 bölge vardı) bu döngüye en açık olanlardır.

Dersteki eylem kuralına göre zararı tahmin değil, tahmine bağlanan eylem doğurur (H01). Bu nedenle modelimiz otomatik yönlendirme sistemi olarak değil, filo merkezine destek veren bir karar aracı olarak önerilmektedir (D-26). Eylem önerimiz, her bölgeye tahminden bağımsız bir asgari hizmet tabanı ayrılmasıdır.

Bölge kimliği ana modelde doğrudan kullanılmasa da (D-11'de ilçe ve hizmet bölgesi kullanılıyor) bölge bilgisi gelir ya da nüfus yapısı için bir vekil olabilir. Amazon işe alım vakasında olduğu gibi, bir sütunu çıkarmak onun etkisini ortadan kaldırmaz (H07-ders-notu s.14–15). Bu riski izlemek için Power BI'daki Eşitlik sayfasında modelin hatası ve az tahmini ilçe ve hacim katmanlarına göre ayrı gösterilecektir (D-22).

Mahremiyet açısından, Strava vakasında olduğu gibi seyrek veriler bir yeri ya da kişiyi ele verebilir (H10-sunum s.26). Bu nedenle raporda 1–2 binişli seyrek hücreler gizlenecektir.

Bu dayanak genişletmesi Kural Defteri'ndeki Ç10 seçeneği (b) olarak grup tarafından onaylanmıştır.

### D-24 · Neye güvenmiyorum

**Seçimimiz:** A (iyileştirilmiş) · **Savunan:** Abdullah Sait Avcı

“Neye güvenmiyorum” bölümü, sonuçlarımızın hangi koşullarda yanıltıcı olabileceğini dürüstçe göstermek için yazılmıştır. Henüz ölçülmemiş maddeler kesin bilgi gibi yazılmayacak, “ölçülecek” olarak işaretlenecektir. Gerçek çalıştırmadan sonra her madde ya bir sayıyla desteklenecek ya da listeden çıkarılacaktır. Liste şu dört başlıkta toplanmıştır.

**Veri ne ölçüyor**

1. **Karşılanan talep, gerçek talep değil.** Taksi bulamayan yolcu veride yok. Ayrıca yalnız sarı taksi var; yeşil taksi ve uygulama tabanlı araçlar dışarıda (D-01, D-23).
2. **Dış etkenler yok.** Hava durumu, etkinlikler ve sahadaki araç sayısı veride bulunmuyor (D-26).
3. **Eksik blok.** Beş sütunda 140.162'şer eksik var. Bunların aynı satırlar olup olmadığı ve payment_type = 0 olan satırlarla örtüşüp örtüşmediği ölçülecek (D-20).
4. **Talep sayım kuralları.** Negatif tutarlı kayıtlar eşleşme kuralına göre çıkarılıyor ya da sayılıyor; sıfır mesafeli 60.371 kayıt sayılıyor. Bu kurallar hedefin kendisini değiştirir. Etkileri duyarlılık tablosunda ölçülecek (D-25).

**Zaman ve bölme**

5. **Tek ay, kış.** Sonuçlar başka mevsimlere genellenemeyebilir (D-91).
6. **Kısa eğitim.** Isınma haftası yüzünden eğitim 17 gün; ilk çapraz doğrulama katı yalnız 7 günle eğitiliyor. Katlar farklı gün tiplerine düştüğü için skorlar katlar arasında oynayabilir (D-05, D-06, D-08).
7. **Test haftası eğitimden %4,3 daha yoğun.** Ayın en yoğun günü (27 Ocak) test haftasında (D-05).
8. **Tatil etkisi ölçülemedi.** 1 Ocak ısınmada kaldı, eğitimde tek tatil (15 Ocak) var, testte hiç yok (D-10).

**Model**

9. **Zirvede az tahmin riski.** Ağaç, orman ve kNN eğitimdeki en yüksek değerin üstüne çıkamaz (D-12). İşaretli hata bunun ne kadar olduğunu gösterecek (D-15).
10. **Canlı kullanımda gecikme.** Süre ve ücret alanları yolculuk bitince kesinleştiği için gerçek kullanımda geçen saatin binişi bir süre eksik sayılabilir. Geçmiş veriyle yaptığımız değerlendirmede bu bir sızıntı değil, ama sahada fark yaratır (D-25, D-93).
11. **Düşük hacimli bölgeler.** D-04 ölçütüne göre düşük hacimli bölgelerin regresyon tahmini yalnız eğitim ortalaması, sınıflandırma tahmini pratikte “yoğun değil” (D-04, D-13). Bölge bilgisi gelirin ya da nüfus yapısının vekili olabilir (D-23).

**Grubun seçimleri**

12. **Sınıf sınırı.** Bölge başına 75. yüzdelik ve “en az 2 biniş” alt tabanı bizim seçimimiz; başka bir sınır başka bir sonuç verir. Yoğun sınıfın gerçek oranı ölçülecek; 90. yüzdelik duyarlılık satırı olarak raporlanacak (D-13).
13. **Kümeler.** Kararlılıkları siluet skoruna ve aktif bölge sayısına bağlı (D-17).
14. **Anomali.** Yöntem ilk haftayı (1 Ocak dahil) göremez; bir haftadaki olay sonraki haftada yankı yapabilir (8 ve 22 Ocak) (D-18).
15. **Başarı eşikleri.** %10, 0,80 ve 0,05 grubun operasyonel varsayımıdır; başka eşikler başka bir “başarılı” hükmü verebilir (D-26).

### D-25 · Talep sayılan yolculuklar

**Seçimimiz:** Başka (gerekçede) · **Savunan:** Fatih Kaya

Yolculuk süresi sıfır veya negatif olan 870 kayıt, geçerli bir başlangıç ve bitiş zamanına sahip olmadığı için analizden çıkarılacaktır. Buna karşılık 180 dakikadan uzun (1.983) ve 100 milden uzun (59) yolculuklar, biniş zamanı ve biniş bölgesi geçerli olduğu sürece iniş bölgesinden bağımsız olarak silinmeyecektir (D-03), çünkü binişin kendisi gerçektir. Bu kayıtlardaki hatalı olabilecek mesafe değerleri yalnız mesafe hesaplarını etkiler; bu yüzden 100 milden uzun kayıtların mesafesi toplam mesafeye katılmaz (D-16).

Negatif `fare_amount` veya `total_amount` içeren kayıtlar otomatik olarak hatalı kabul edilmeyecek; ödeme türü, veri sağlayıcısı, yolculuk süresi, mesafe, ücret bileşenleri ve olası yinelenen kayıtlar incelenecektir. Uygulanacak kural şudur: (a) aynı VendorID, biniş ve iniş zamanı ile biniş ve iniş bölgesine sahip, tutarı negatif olmayan bir eşi bulunan negatif kayıt, o yolculuğun iptal ya da düzeltme kaydı sayılır ve çıkarılır; yolculuk pozitif kayıtla bir kez sayılır. Tutarların eşit olması aranmaz, çünkü hedef tutarı değil yolculuğu sayar; kısmi bir iade de aynı yolculuğa aittir. (b) Eşi bulunmayan negatif kayıt, süresi pozitif ve biniş bölgesi geçerliyse gerçek bir yolculuk olarak korunur. (c) Bu koşullara uymayan, yani geçerliliği doğrulanamayan negatif kayıtlar çıkarılır. Her gruptaki kayıt sayısı raporlanır. Negatif ücretler hiçbir koşulda doğrudan pozitif değere dönüştürülmeyecektir.

Sıfır mesafeli yolculuklar ana analizde korunacak, bunların çıkarıldığı ikinci bir veri kümesi oluşturularak toplam biniş sayısı, bölge-saat hedef değerleri ve model performansı karşılaştırılacaktır. Negatif tutar kuralının etkisi de bütün negatif kayıtların çıkarıldığı sürümle aynı duyarlılık tablosunda gösterilir (D-24). Böylece gerçek olabilecek yolculukların gereksiz yere kaybedilmesi önlenecek ve veri temizleme tercihlerinin sonuçlara etkisi ölçülebilecektir.

### D-26 · Adım 1: iş problemi ve başarı ölçütü

**Seçimimiz:** A (iyileştirilmiş) · **Savunan:** Fatih Kaya

Filo operasyon merkezinin saat başında, bir sonraki saat dilimi için bölgelerin tahmini talebine göre öncelik sıralaması oluşturmasını hedefliyoruz. B seçeneğini sızıntı riski nedeniyle seçmedik; nedeni D-90'da açıklanıyor.

Başarı ölçütleri model eğitilmeden önce sayıyla belirlenip dondurulacaktır; yönerge 1. adımda başarının sayı ve eşikle yazılmasını istiyor (Yönerge s.4). Taban, geçen saatin talebini tahmin eden B1'dir (D-07). Ölçütlerimiz: (1) test haftasında MAE, B1'in MAE'sinden en az %10 düşük; (2) yoğun saatlerde duyarlılık en az 0,80; (3) yoğun saat sınıflandırmasında F2, kalıcılık tabanının F2'sinden en az 0,05 yüksek. Duyarlılık ve F2, çapraz doğrulamada seçilip dondurulan tek bir karar eşiğinde ölçülür ve eşik test haftasında değiştirilmez, çünkü eşik düşürülerek duyarlılık her zaman yükseltilebilir (D-13, D-94). Ölçütler 263 bölgenin tamamında hesaplanır; hacim katmanları ayrıca raporlanır (D-04, D-15). Bu sayılar grubun operasyonel varsayımıdır. Modeller önce zaman sıralı çapraz doğrulamada bu ölçütlere göre karşılaştırılır; test haftası en sonda bir kez açılır.

Projenin kısıtları: veri seti, yönergenin önerdiği gibi yalnızca bir ayı (Ocak 2024) kapsıyor. Veri uzun dönemli değil ve gerçek talebi, yani taksiye binmek isteyip binemeyen kişileri kapsamıyor. Ayrıca hava durumu, o gün gerçekleşen özel etkinlikler ve kullanılabilir araç sayısı bilinmiyor.

Veri setinde bazı bölgelerde taksi kullanımının çok az olması ya da hiç olmaması, hizmet eşitsizliği yaratabilecek etik sorunlar doğurabilir (D-23).

Bu kısıtlar göz önünde bulundurulduğunda model, otomatik yönlendirme sistemi olarak değil, filo operasyonuna destek sağlayan bir karar destek aracı olarak kullanılacaktır.

### D-27 · Adım 2: veri anlayışı

**Seçimimiz:** A (iyileştirilmiş) · **Savunan:** Fatih Kaya

1) Ocak 2024'ün ham verisinden çeşitli istatistikler hazırlanacak; veri kümesinin neden seçildiği yazılacak.

2) Tüm sütunlar için veri sözlüğü hazırlanacak: her sütunun ne ölçtüğü, birimi, ölçek türü ve eksiklerin nasıl işaretlendiği.

3) Hazırlanan istatistikler en az dört görselle sunulacak.

4) Min, Q1, Medyan, Q3, Maks hesabı yapılacak. 1,5 × ÇAA ile aykırı değerler belirlenecek.

5) Spearman korelasyonu matrisi oluşturulacak. Değişkenler arasındaki monoton ilişkiler ortaya konulacak.

6) Altı veri kalitesi boyutu incelenecek.

7) Bütün bulgular veri profil kartı ve ham veriyle doğrulanacak.

### D-90 · Tahmin ufku ve karar anı

**Seçimimiz:** A · **Savunan:** Fatih Kaya

t anında, “t−1”–“t” arasındaki verilerle “t”–“t+1” aralığındaki talebin tahmin edilmesi olası veri sızıntılarının önüne geçer. B’nin önerdiği seçenekte veri sızıntısının yaşanıp yaşanmayacağından emin olmadığımız için bu riski hiç almamak daha iyi olur. Çünkü veri sızıntısının yaşanması bütün projeyi kullanılamaz yapar. (Model ezberlemeye başlar.)

### D-91 · Isınma dönemi ve ek veri

**Seçimimiz:** A ve B (ortak) · **Savunan:** Fatih Kaya

Proje kapsamında sadece Ocak 2024 verisi kullanılacağı belirtildiği için ayrıca veri kullanılmayacaktır.

### D-92 · Saat dilimi ve saat kovası

**Seçimimiz:** A ve B (ortak) · **Savunan:** Fatih Kaya

Analizde bütün yolculuklar, kayıtlı oldukları New York yerel saatiyle olduğu gibi kullanılacaktır. Proje yerel verilerle yerel bir amaca hizmet ediyor. `tpep_pickup_datetime` alanındaki zaman damgaları bulundukları saatin başlangıcına aşağı yuvarlanacaktır. Bu sayede her yolculuk gerçekleştiği saat aralığında sayılacak ve saatlik talep değerleri doğru oluşturulacaktır. (Saatlik hesaplama yapıyoruz.)

### D-93 · Modele girmeyecek alanlar

**Seçimimiz:** A ve B (ortak) · **Savunan:** Fatih Kaya

Test haftası modelin eğitiminde, ayar seçiminde ve sınır, ortalama ya da ölçekleyici hesabında kullanılmaz; test verisinden hesaplanan hiçbir istatistik modele verilmez. Test saatlerinde modele girdi olarak yalnız o saatten önce gerçekleşmiş binişlerden türeyen gecikme ve hareketli ortalama değerleri verilir; bunlar karar anında bilinir (D-08, D-90). Veri sızıntısı yaşanmaması gerekiyor.

Ayrıca B tasarımındaki 17 sütunluk kara liste (biniş zamanı ve biniş bölgesi dışındaki bütün ham sütunlar), 19 sütunluk sütun denetim tablosu ve canlı kullanım sınırının açıklaması uygulanacaktır (D-24, madde 10).

Model eğitilmeden önce, modele verilen sütunların yalnız sözleşmedeki öznitelikler ve one-hot sütunları olduğu; hedefin, sınıf etiketinin, bölge numarasının, zamanın ve kara listedeki sütunların bulunmadığı ayrıca denetlenir (Veri Sözleşmesi v1.1).

### D-94 · Deney günlüğü ve test protokolü

**Seçimimiz:** A · **Savunan:** Fatih Kaya

Her yapılandırma çapraz doğrulama sonuçlarıyla deney günlüğüne kaydedilecek, deneme sayısı raporlanacak, bütün seçimler dondurulduktan sonra test haftası bir kez açılacak ve sabit rastgelelik tohumu kullanılacak.

Projemizde vermiş olduğumuz farklı kararların (öznitelik setleri, parametreler, modeller) başarısını ölçerek bunları raporlayacak, en sonunda veri sızıntısını önlemek için test verisiyle bir kez test edeceğiz. Her denemeye ayrı bir kimlik verilerek model türü, kullanılan öznitelikler, parametreler, rastgelelik tohumu ve çapraz doğrulama sonuçları kaydedilecektir. Test verisiyle test ettikten sonra modeli düzeltmek ve tekrar test verisiyle test etmek ezberlemeye sebep olur.

### D-95 · Teslim paketi ve takvim

**Seçimimiz:** B · **Savunan:** Abdullah Sait Avcı

Teslim paketi yönergede tanımlanan dört parçadan oluşacaktır: PDF rapor, Python defteri (.ipynb dosyası; Colab bağlantısı da verilir), Power BI dosyası (.pbix) ve 10 dakikalık sunum. Defter temiz bir oturumda baştan sona tek seferde çalışacak biçimde teslim edilecektir.

Raporun sonunda iki not yer alacaktır. İlki iş bölümü notudur. Karar çizelgesindeki “Savunan” sütununa göre Fatih Kaya; tahmin anı, bölme, öznitelikler, veri temizliği ve modeller (Adım 1, 2, 3 ve 5'in model kısmı) ile ilgili kararları yürüttü. Abdullah Sait Avcı; açıklanabilir model, değerlendirme, OLAP, kümeleme, anomali, Power BI, etik, sınırlar ve teslim (Adım 4, 5'in kural kısmı, 6, 7, 8, 9 ve 10) ile ilgili kararları yürüttü. Sunumda her üye kendi bölümünü anlatacaktır.

İkinci not yapay zekâ beyanıdır. Hangi aşamada hangi aracın ne için kullanıldığı yazılacaktır: karar seçeneklerinin ve gerekçe taslaklarının hazırlanması, kararlar arası tutarlılık kontrolü, kodun yazılması ve çapraz denetim. Kararların grup tarafından verildiği ve yapay zekânın ürettiği kodun sızıntı açısından ayrıca kontrol edildiği belirtilecektir.

Sunumdan önce her üye kendi bölümündeki hücreleri sesli açıklayarak bir savunma provası yapacaktır, çünkü sunumda rastgele bir hücrenin açıklanması istenebilir.

| Gün | İş |
| --- | --- |
| 8 Aralık | Çizelge tamamlanır ve kararlar birbiriyle tutarlı hâle getirilir; D-26'ya sayısal eşikler eklenir; veri sözleşmesi ve CONFIG hazırlanır (P8); teslim tarihi, teslim kanalı ve sunum günü asistana sorulur. |
| 9 Aralık | Defter (Adım 2–8) yazılır ve gerçek veriyle baştan sona çalıştırılır, sayılar dondurulur; Power BI kurulur. |
| 10 Aralık | Herkes kendi adımlarının rapor metnini yazar; Power BI sayfaları ve slaytlar hazırlanır. |
| 11 Aralık | Rapor, defter, Power BI ve slayttaki sayılar karşılaştırılır; temiz oturumda son çalıştırma ve sunum provası yapılır; teslim 18:00'a kadar tamamlanır. |

### D-96 · Birbirine benzeyen öznitelikler

**Seçimimiz:** B · **Savunan:** Fatih Kaya

Modelimizde kullanılan gecikmeli öznitelikler ve hareketli ortalamalar birbirine benzer bilgiler taşıyabileceğinden Pearson ve Spearman korelasyonlarıyla aralarındaki ilişkiler incelenecektir. Korelasyon analizi yalnızca ilgili eğitim verisi üzerinde gerçekleştirilecektir. Mutlak korelasyonu yaklaşık 0,95 ve üzerinde olan öznitelikler belirlenerek yorumlanması daha kolay olan değişkenlerin tercih edilmesi değerlendirilecektir. Karar ağacı ve Rastgele Orman modellerinde benzer öznitelikler otomatik olarak silinmeyecek, önemleri birlikte yorumlanacaktır. kNN modelinde ise benzer bilgilerin uzaklık hesabını gereğinden fazla etkilemesini önlemek amacıyla öznitelik seçimi her çapraz doğrulama katının kendi eğitim verisi içerisinde yapılacaktır.

### D-100 · Veri kesintisi saatinin tanımı

**Seçimimiz:** A (P8 önerisi, 8 Aralık'ta onaylandı) · **Savunan:** Fatih Kaya

P8'in önerisi grupça onaylandı. Temiz kayıtlarda 1–263 bölgelerinin saatlik toplam binişi 0 olan saat veri kesintisi sayılır ve o saatte bütün bölgeler NaN olur (D-02). Toplamı, günün aynı saatinin 1–24 Ocak medyanının %10'undan az olan saatler yalnız inceleme listesine yazılır, NaN yapılmaz; göreli bir eşik gerçek bir düşüşü NaN yapıp 8. adımın arayacağı bulguyu silerdi (D-18, D-19). Kural veriden öğrenmediği için bölmeden önce uygulanabilir ve inceleme medyanı test haftasını görmez. Bir kesinti saati ma_168 yüzünden sonraki 168 saatin satırlarını model dışına iteceği için eşik dar tutuldu. Ölçümden sonra bulunan saatler CONFIG'teki kesinti listesine yazılır.

### D-101 · Rastgele tohum

**Seçimimiz:** A (P8 önerisi, 8 Aralık'ta onaylandı) · **Savunan:** Fatih Kaya

P8'in önerisi grupça onaylandı. Rastgele tohum 42'dir (orman, SMOTE, k-ortalamalar ve denetim); kümeleme kararlılığındaki ikinci başlangıç 43'tür (D-17). Değer sonucu değiştirmez; önemli olan tek yerde, CONFIG'te durmasıdır (D-94). 42, dersin H09 şablonundaki örnekle aynıdır (H09-sunum s.56).

### D-102 · Karar eşiği taraması

**Seçimimiz:** A (P8 önerisi, 8 Aralık'ta onaylandı) · **Savunan:** Fatih Kaya

P8'in önerisi grupça onaylandı. Karar eşiği τ, 0,05'ten 0,95'e 0,05 adımla 19 aday arasından her model için ayrı seçilir: beş katın doğrulama F2 ortalaması en yüksek olan τ seçilip dondurulur, eşitlikte küçük τ alınır (D-13). F2, D-26'daki kapsamla aynı biçimde 263 bölgede hesaplanır; düşük hacimli bölgelerin kural tahmini de dahildir. Eşik bir iş kararıdır, 0,5 yalnız bir gelenektir (H09-sunum s.21).

### D-103 · Yüzdelik hesap yöntemi

**Seçimimiz:** A (P8 önerisi, 8 Aralık'ta onaylandı) · **Savunan:** Fatih Kaya

P8'in önerisi grupça onaylandı. Bölge sınırındaki 75. yüzdelik, pandas ve numpy'ın varsayılanı olan doğrusal ara değerle (interpolation="linear") hesaplanır; NaN saatler dışarıda kalır (D-13). Yöntem derste tanımlı değildir; varsayılan yöntem tekrar üretilebilir ve “y > sınır” kuralıyla birlikte sınıfı belirler.

### D-104 · Kayıt filtrelerinin sırası

**Seçimimiz:** Başka (gerekçede) · **Savunan:** Fatih Kaya

Kayıt filtreleri şu sırayla uygulanır: ay dışı biniş → biniş bölgesi 264/265 → süre ≤ 0 → negatif tutar (a) → (c). Her adımda çıkan kayıt sayısı filtre akış tablosuna yazılır. P8'in önerdiği tutar eşleşmesi (yuvarlanmış |total_amount|) kaldırıldı, çünkü DÖ-2 kabul edildi: (a) eşleşmesi beş alanlık anahtarla yapılır (D-25). Süre ≤ 0 ve 264/265 önce çıktığı için (c) grubu bu sırayla boş kalır; sayısı yine raporlanır.

### D-105 · SMOTE tetikleyicisi

**Seçimimiz:** A (P8 önerisi, 8 Aralık'ta onaylandı) · **Savunan:** Fatih Kaya

P8'in önerisi grupça onaylandı. Yoğun sınıf oranı son eğitim penceresinde (8–24 Ocak), aktif bölgelerde ve son sınırlarla ölçülür. Oran 0,15'in altındaysa SMOTE'lu yapılandırma çapraz doğrulamada ayrı bir deneme olur ve deney günlüğüne yazılır (D-13, D-94). SMOTE her katta yalnız eğitim katına uygulanır (imblearn Pipeline), test dengelenmez; k_neighbors = 5 kütüphane varsayılanıdır (H09-sunum s.49–50).

### D-106 · Hacim katmanında sıralama

**Seçimimiz:** A (P8 önerisi, 8 Aralık'ta onaylandı) · **Savunan:** Fatih Kaya

P8'in önerisi grupça onaylandı. “İlk 10” katmanı, aktif bölgeler içinde 1–14 Ocak saatlik ortalamasına göre sıralanır; eşitlikte küçük PULocationID önce gelir (D-04). Böylece liste her çalıştırmada aynı çıkar.

### D-107 · Denetim ayarları

**Seçimimiz:** A (P8 önerisi, 8 Aralık'ta onaylandı) · **Savunan:** Fatih Kaya

P8'in önerisi grupça onaylandı. Gelecek-bozma testinde gelecekteki y değerlerine 1.000.000 eklenir, ondalık karşılaştırma toleransı 1e-9'dur ve kesim anları beş katın doğrulama başları ile test başıdır; hepsi CONFIG'ten türetilir. Bu ayarlar sonucu değiştirmez, yalnız denetimin duyarlılığını belirler.

### D-108 · Hedefte 1,5 × ÇAA taramasının hesabı

**Seçimimiz:** Seçenek A (tek havuz) · **Savunan:** Fatih Kaya

Adım 3'ün önerisi 9 Aralık 2026'da onaylandı (seçenek A). D-19'daki 1,5 × ÇAA taraması hedefte (y) yalnız betimsel olarak yapılır. İlk çeyrek (Q1) 0,25, üçüncü çeyrek (Q3) 0,75 yüzdeliğidir ve sınıf sınırındaki yöntemle aynı biçimde, pandas'ın varsayılan doğrusal yöntemiyle hesaplanır (D-103). Hesapta 263 bölgenin 8–24 Ocak hücrelerinin hepsi birlikte (tek havuz) kullanılır; kesinti saatlerinin NaN hücreleri dışarıda kalır, katsayı CONFIG'teki 1,5'tir. Test haftası bu hesaba girmez.

Tablo, üst sınırı aşan hücrelerin hacim katmanlarına (ilk 10, orta, düşük; D-04) nasıl dağıldığını gösterir. Hiçbir hücre silinmez; sınır hiçbir eşiğe, listeye ya da özniteliğe aktarılmaz (D-19, D-93). Bölge bölge sınırı seçmedik, çünkü düşük hacimli bölgelerde Q1 ve Q3 sıfır olabilir; o zaman ÇAA sıfır olur ve sıfırdan büyük her saat aday görünür. log1p ölçeğinde taramayı da seçmedik, çünkü tabloyu anlatmak için ters dönüşümü de açıklamak gerekirdi. ÇAA'nın tanımı ders notunda vardır [H03-ders-notu · s.15]; yüzdelik hesap yöntemi derste tanımlı değildir [ders dışı].

Çeyrekler şimdilik Adım 3 kodundaki `ADIM3_YEREL` sözlüğündedir; CONFIG v1.2'de `eda.caa_ceyrekleri` alanına taşınacaktır.

### D-109 · Drill-down örneğinin günü

**Seçimimiz:** A (Adım 4 önerisi, 9 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

Adım 4'ün önerisi 9 Aralık 2026'da onaylandı. D-16 “günden saate inmek” işlemini tanımlar ama hangi günün gösterileceğini söylemez. Örnek gün 17 Ocak 2024 Çarşamba'dır: hafta içidir, tatil değildir (D-10) ve test haftasının dışındadır (D-05). Colab'daki pandas tablosu ile Power BI'daki görsel aynı günü gösterir ve sayılar birebir karşılaştırılır. Gün yalnız gösterim içindir; hiçbir hesaba ya da ayara girmez. Değer CONFIG v1.3'e taşınana kadar Adım 4 kodundaki `ADIM4_YEREL` sözlüğündedir.

### D-110 · Dice'taki “akşam”

**Seçimimiz:** A (Adım 4 önerisi, 9 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

Adım 4'ün önerisi 9 Aralık 2026'da onaylandı. D-16'daki dice işlemi “Manhattan ve akşam saatleri” der ama saat aralığı vermez. Akşam, 16, 17, 18, 19 ve 20 saat kovalarıdır; iki uç dahildir, yani 16:00–20:59 arasında başlayan binişler. Bu aralık D-17'deki beş zaman diliminden dördüncüsüyle (16–20) aynıdır; böylece raporda “akşam” tek anlamda kullanılır. Hesap ayın tamamını kapsar ve betimseldir (D-93). Değer CONFIG v1.3'e taşınana kadar `ADIM4_YEREL`'dedir.

### D-111 · Zaman boyutunda hafta numarası

**Seçimimiz:** A (Adım 4 önerisi, 9 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

Adım 4'ün önerisi 9 Aralık 2026'da onaylandı. Zaman boyutundaki saat → gün → hafta hiyerarşisinin (D-16) hafta düzeyi ISO hafta numarasıdır; hafta Pazartesi başlar (D-10'daki haftanın günü kodlamasıyla aynı). 1 Ocak 2024 Pazartesi olduğu için 1. hafta 1–7 Ocak (ısınma), 2. hafta 8–14, 3. hafta 15–21, 4. hafta 22–28 ve 5. hafta 29–31 Ocak'tır; test haftası (25–31 Ocak) 4. ve 5. haftaya yayılır. Hafta numarası yalnız gösterim ve hiyerarşi içindir; modele girmez.

### D-112 · Power BI ayarlar tablosu

**Seçimimiz:** A (Adım 4 önerisi, 9 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

Adım 4'ün önerisi 9 Aralık 2026'da onaylandı. Power BI modelinde tek satırlı bir `ayarlar` tablosu bulunur: `seyrek_hucre_ust` (CONFIG'teki 2) ve `CONFIG_SURUM`. Tablo hiçbir tabloyla ilişkilendirilmez; seyrek hücre ölçüsü eşiği `MAX(ayarlar[seyrek_hucre_ust])` ile buradan okur. Böylece eşik DAX'a elle yazılmaz ve CONFIG değişirse rapor da CSV'lerle birlikte değişir (D-22, D-23).

### D-113 · Seyrek hücre gizlemenin kapsamı

**Seçimimiz:** Her düzeyde gizleme · **Savunan:** Abdullah Sait Avcı

Adım 4'ün sorusu 9 Aralık 2026'da karara bağlandı. D-22 ve D-23'e göre 1–2 binişli seyrek hücreler raporda gizlenir. `[Biniş (gösterim)]` ölçüsü bunu görselin hangi düzeyinde olursa olsun uygular: bölge × saat, bölge × gün ya da bir bölgenin ay toplamı 1 veya 2 ise değer boş (BLANK) görünür. 0 gösterilir, çünkü hiçbir yolculuğu ele vermez; boş (veri yok) hücre boş kalır. Eşik `ayarlar` tablosundan okunur (D-112). Raporda biniş sayısı gösteren her görsel bu ölçüyü kullanır; ortalama mesafe ve günlük ortalama ölçüleri temel `[Biniş]` ölçüsüyle hesaplanır.

Gemini'nin önerdiği dar seçenek, gizlemeyi yalnız tek bölge × tek saat hücrelerinde uyguluyordu. Gerçek veride bu seçenekle bölge × gün düzeyinde 983 hücre ve ay toplamı 1–2 olan 14 bölge (ör. Rikers Island) görünür kalırdı; Strava vakasındaki risk (H10-sunum s.26) tam da bu tür küçük toplamlardır. Sınırlılık: gizlenen bir hücre, üst toplamdan görünen hücreler çıkarılarak geri hesaplanabilir; bu, raporun etik ve sınırlılıklar bölümünde yazılır.

### D-114 · Seyrek hücrede mesafe ölçüleri

**Seçimimiz:** A (P10 B5 önerisi, 10 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

Power BI v2.2'de (10 Aralık 2026) eklendi, P10 denetiminin önerisiyle (B5) grup 10 Aralık'ta onayladı; D-113'ü tamamlar, seçimini değiştirmez. D-113 yalnız `[Biniş (gösterim)]` ölçüsünü gizliyordu; gizlenen bir hücrenin toplam ve ortalama mesafesi araç ipucunda ya da "Tablo olarak göster" görünümünde okunabiliyordu (1 binişli hücrede ortalama mesafe o yolculuğun mesafesinin kendisidir). Bu yüzden `[Toplam mesafe]` de aynı eşikle boş döner: `IF ( b >= 1 && b <= esik, BLANK (), SUM ( olgu[toplam_mesafe] ) )`; `[Ortalama mesafe] = DIVIDE ( [Toplam mesafe], [Biniş] )` aynı hücrede boş olur, bölen temel `[Biniş]` kalır. Eşik, değerin kendi düzeyindeki biniş sayısına bakar; ilçe ve şehir toplamları gizlenen hücrelerin mesafesini içerir ve pandas tablolarıyla aynıdır (kontrol 44/44). Binişi 0 olan hücrede toplam mesafe 0, ortalama boş görünür. Sınırlılık D-113'teki gibidir.

Aynı denetimin B6 bulgusu için karar verilmedi: `[Günlük ortalama biniş]` temel `[Biniş]`'ten hesaplanır ve şimdilik yalnız ilçe ve üstü düzeyde gösterilir (devir_Adim-4'te kural olarak yazıldı); Sayfa 3–5'te bölge düzeyinde kullanılacaksa ayrı bir karar (D-145) gerekir.

### D-115 · Regresyon ağacı ızgarası

**Seçimimiz:** A (Adım 5 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Fatih Kaya

max_depth {4, 6, 8, 10, 12, 15} × min_samples_leaf {100, 50, 20, 5} × hedef {ham, log1p}; seçim K1–K5 ortalama MAE ile. Seçilen: derinlik 10, yaprak 50, log1p (A5-028, CV MAE 3,2971 ± 0,2354).

### D-116 · Regresyon ormanı ızgarası

**Seçimimiz:** A (Adım 5 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Fatih Kaya

100 ağaç (sabit); min_samples_leaf {20, 5} × max_features {0,33, 0,66} ham hedefte; log1p yalnız en iyi ham ayarla denenir. Seçilen: yaprak 5, 0,33, log1p (A5-053, CV MAE 2,8942 ± 0,2050). İki ayar da ızgaranın ucunda; genişletilmedi, rapora yazılır.

### D-117 · Sınıflandırma ağacı ızgarası

**Seçimimiz:** A (Adım 5 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Fatih Kaya

max_depth {3, 4, 5, 6, 8, 10} × ccp_alpha {0,001, 0,0005, 0,0001, 0}, class_weight dengeli; her aday için 19 τ. Seçilen: derinlik 10 (gerçek 9, 32 yaprak), α 0,0005, τ 0,45 (A5-081, CV F2 0,6172 ± 0,0852).

### D-118 · Sınıflandırma ormanı ızgarası

**Seçimimiz:** A (Adım 5 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Fatih Kaya

min_samples_leaf {20, 5} × max_features {sqrt, 0,33}. Seçilen: yaprak 20, 0,33, τ 0,40 (A5-085, CV F2 0,6416 ± 0,0777).

### D-119 · Eşitlikte seçim

**Seçimimiz:** A (Adım 5 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Fatih Kaya

Ortalama ölçüt eşitse ızgarada önce gelen (daha sade) aday, sonra küçük τ seçilir; ızgaralar sadeden karmaşığa yazılır.

### D-120 · τ ile etiketleme yönü

**Seçimimiz:** A (Adım 5 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Fatih Kaya

Olasılık ≥ τ → yoğun (1).

### D-121 · Sınıflandırma ayar seçimi

**Seçimimiz:** A (Adım 5 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Fatih Kaya

Seçim kipi (a): her aday kendi en iyi τ'sıyla, K1–K5 ortalama F2'ye göre; ayar ve τ birlikte dondurulur.

### D-122 · Öznitelik varyantları

**Seçimimiz:** A (Adım 5 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Fatih Kaya

V1: hareketli ortalamasız; V2: yalnız gecikmeler ("lag modeli"). Dondurulmuş ayarlarla yalnız karşılaştırma; farklar katlar arası ss içinde kaldı.

### D-123 · Ormanda ek denemeler

**Seçimimiz:** A (Adım 5 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Fatih Kaya

V1, V2 ve duyarlılık profili ormanla da denenir (dondurulmuş ayarlar).

### D-124 · Sunum ağacı

**Seçimimiz:** A (Adım 5 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

Asıl ağaç derin olduğu için ayrı, sığ bir sunum ağacı: derinlik ve τ K1–K5'te aynı kuralla, α asıl ağaçla aynı. Seçilen: derinlik 4, τ 0,30 (A5-091, CV F2 0,5930). Asıl model değildir; kurallar bundan okunur.

### D-125 · 263 bölge one-hot alternatifi

**Seçimimiz:** A (Adım 5 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Fatih Kaya

Süre nedeniyle yapılmadı; rapora sınırlılık olarak yazılır (D-11'deki CV alternatifi).

### D-126 · kNN regresyonu

**Seçimimiz:** A (Adım 5 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Fatih Kaya

Uygulanmadı (D-12'deki "süre kalırsa" koşulu sağlanmadı); rapora yazılır.

### D-127 · Permütasyon önemi

**Seçimimiz:** A (Adım 5 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Fatih Kaya

Süre nedeniyle yapılmadı; önem yalnız MDI ile ve sınırları yazılarak verilir.

### D-128 · Q0,90 satırının τ'su

**Seçimimiz:** A (Adım 5 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Fatih Kaya

Q0,90 duyarlılık satırı kendi τ'suyla (0,55) yalnız CV'de raporlanır (CV F2 0,4486); test hücresi yoktur.

### D-129 · Eğitim skorlarının satırları

**Seçimimiz:** A (Adım 5 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Fatih Kaya

SON ve CV eğitim skorları ortak satırlarda (DÖ-1) hesaplanır.

### D-130 · Hafta sonu oranı ve 15 Ocak

**Seçimimiz:** A (Adım 7 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

Hafta sonu oranı, hafta sonu günlerinin günlük ortalama binişinin hafta içi günlerinin günlük ortalamasına oranıdır (seçenek b). Pencerede 4 hafta sonu ve 13 hafta içi günü olduğu için binişlerin payını almak (a) bu oransızlığı her bölgeye taşır; (b) gün sayısından bağımsızdır ve "hafta sonu günü hafta içinin 1,2 katı" diye ham birimde okunur. 15 Ocak tatili ne hafta içi ne hafta sonu gibi davrandığı için hesap dışıdır (D-10).

### D-131 · Medyan mesafede uzun kayıtlar

**Seçimimiz:** A (Adım 7 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

Bölgenin medyan yolculuk mesafesi hesaplanırken 100 milden uzun kayıtlar dışarıda bırakılır; D-25 bu kayıtların mesafesini toplam mesafeye almıyor, aynı kural tutarlılık için burada da uygulanır. 0 mil kayıtlar ana sürümde biniş sayıldığı için medyana girer.

### D-132 · k seçim kuralı

**Seçimimiz:** A (Adım 7 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

Kod siluetin en yüksek olduğu k'yı seçer [H10-sunum · s.22]. Siluet farkı 0,02'den küçük k'lar aday olarak yazdırılır; grup dirsek ve yorumlanabilirlik gerekçesiyle bunlardan birini seçebilir, aday dışı seçim assert'le engellenir. 0,02, derste Pima örneğinde (k = 2 siluet 0,357, k = 3 0,345) yorumlanabilirlik için kabul edilen farktan türetilmiştir; derste sayı olarak geçmez [ders dışı].

### D-133 · "Ayrık segment yok" eşiği

**Seçimimiz:** A (Adım 7 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

Ders siluet için sayısal eşik vermiyor; Pima'daki 0,357'yi "zayıf ayrılmış" diye niteliyor [H10-sunum · s.24]. 0,25 ve 0,50 sınırları literatürdeki yaygın yorumdur [ders dışı]. Siluet 0,25'in altındaysa raporda "bu veride belirgin ayrık segment yok" yazılır (Yönerge Adım 7).

### D-134 · Küme numaralandırma

**Seçimimiz:** A (Adım 7 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

KMeans'in verdiği numaralar keyfîdir; toplam binişe göre sıralama her çalıştırmada aynı numarayı verir, Power BI ve rapor metni bozulmaz. Komşu k, ikinci tohum ve çapraz tablolarda aynı kural kullanılır.

### D-135 · Küçük küme eşiği

**Seçimimiz:** A (Adım 7 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

Az bölgeli bir küme, konumu ve çevresinden farkıyla tek tek bölgeleri ele verebilir (Strava, H10-sunum s.26; D-23). Eşik yalnız işaretleme içindir, kümeyi silmez; 5 sayısı derste geçmez [ders dışı].

### D-136 · KMeans ayarları

**Seçimimiz:** A (Adım 7 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

Tek başlatma yerel minimuma takılabilir; n_init bu riski azaltır [H10-sunum · s.12–14]. scikit-learn'ün yeni sürümlerinde varsayılan değiştiği için değer açıkça yazılır. 191 bölgede 10'dan büyük k küçük ve yorumlanamaz kümeler üretir.

### D-137 · Kararlılıkta farklı yöntem

**Seçimimiz:** A (Adım 7 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

Yönerge kümelerin farklı yöntemlerde tekrar edip etmediğini soruyor. Ward hiyerarşik kümeleme H11 konusudur ve ders notu yoktur; ARI de derste yoktur [ders dışı]. Sunumda ARI "iki etiketlemenin ne kadar örtüştüğü; 1 aynı, 0 rastgele" diye açıklanır. k-medoids scikit-learn'de bulunmadığı için seçilmedi.

### D-138 · Havalimanı duyarlılığı

**Seçimimiz:** A (Adım 7 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

Sentetik sınamada iki havalimanı bölgesi tek başına küme kurup siluet değerini yapay olarak yükseltti. Gerçek veride JFK (132) ve LaGuardia (138) aktif; siluet yüksek ama en küçük küme 2–3 bölgeyse "segment bulundu" denmez. Havalimanlarını kümelemeden tamamen çıkarmak D-17'yi değiştireceği için yalnız duyarlılık olarak yapılır.

### D-139 · Kümelerin Power BI'a eklenmesi

**Seçimimiz:** A (Adım 7 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

D-22 "dim_bolge'ye küme sütunu eklenir" diyor; birleştirme yıldız şemasını değiştirmez ve modele açıklanacak yeni bir tablo eklemez. Düşük hacimli bölgeler "kumelenmedi" etiketini alır.

### D-140 · Anomalide olay kuralı

**Seçimimiz:** A (Adım 8 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

Ardışık anomali saatleri aynı takvim günündeyse, aynı yöndeyse (yüksek/düşük) ve aralarında normal saat yoksa tek olay sayılır; arada tek normal saat varsa ayrı olaydır. Kural koda tek satırla dökülür; saat sayısı ayrıca raporlandığı için bilgi kaybolmaz.

### D-141 · "Hata mı, keşif mi" şablonu

**Seçimimiz:** A (Adım 8 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

Her bulguya sırayla şu taslak yorum verilir: veri kesintisi listesinde ise "hata adayı"; tatil günündeyse "keşif (takvim)"; 8 ya da 22 Ocak'taysa ya da bir hafta önceki aynı saat de işaretliyse "yankı" (D-18); hiçbiri değilse "açıklanamadı, dış veri yok (D-26)". Yankı sınıfı, 22 Ocak gibi bulguların yanlışlıkla "açıklanamadı" sayılmasını önler. Son yorum metnini grup yazar; dış bir olay kaynaksız neden diye yazılmaz.

### D-142 · Bölge düzeyi anomali

**Seçimimiz:** A (Adım 8 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

D-18 bölge düzeyini "süre kalırsa" koşuluna bağladı; yapılmaması kararla çelişmez. Yapılsaydı aynı yöntem aktif bölgelerin serilerine ayrı ayrı uygulanır, bölge sayısı kadar test yapıldığı için yanlış alarm sayısı da artardı [ders dışı].

### D-143 · Anomali bulgu kuralı

**Seçimimiz:** A (Adım 8 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

D-18 ana kuralı 1,5 × ÇAA, kontrolü |z| > 3 olarak koydu. Bulgu tablosu ikisinden birini aşan saatleri içerir ve hangi kuralın işaretlediği ayrı sütunlarda görülür. z'nin ortalaması ve standart sapması 8–24 Ocak artıklarından, örneklem standart sapmasıyla (n − 1) hesaplanır (D-06'daki ss ile aynı).

### D-144 · Kural seçimi (eski D-130)

**Seçimimiz:** A (Adım 5 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

Sunum ağacından 2 "yoğun" + 1 "yoğun değil" yaprak kuralı, kapsamaya göre; kural dili "yoğunluk uyarısı", ağırlıklı sınıf skoru, taban oran ve lift ile. Numara Adım 7–8 ile çakıştığı için D-130'dan taşındı.

### D-150 · Birincil model

**Seçimimiz:** A (Adım 6 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

İki görevde de rastgele orman (reg_orman, sin_orman); test açılmadan 6.0'da donduruldu, test 11 Aralık'ta bu seçimle açıldı. Ağaç açıklanabilir karşılaştırma modeli ve betimsel D-26 satırı olarak kalır. Grup onayı test açılışından sonra verildi; değer açılıştan önce kodda ve a6_ayar_izi'nde donmuştu (v9 6.0 çıktısı: "Birincil model (ONAY BEKLİYOR: D-150): {'reg': 'orman', 'sin': 'orman'}"), onay değeri değiştirmedi.

### D-151 · D-25 sürümlerinde bölge listeleri

**Seçimimiz:** A (Adım 6 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

aktif_bolgeler, dusuk_hacim ve hacim_katmani ana sürümden sabit; kayma ayrıca raporlanır (sifir_mesafesiz'de 8 bölge).

### D-152 · ROC/PR kapsamı

**Seçimimiz:** A (Adım 6 önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

ROC/PR eğrileri, ROC-AUC ve AP yalnız aktif 191 bölgede; karışıklık matrisi ve F2 263 bölgede.

### D-153 · Alt grup tablolarında 0 ve NaN

**Seçimimiz:** B (A6-02 denetim önerisi, 11 Aralık'ta onaylandı) · **Savunan:** Abdullah Sait Avcı

Seçenek (b): NaN yalnız payda 0 iken; pay 0 ve payda > 0 iken 0 (Power BI DIVIDE ile aynı); gerekçe neden_notu sütununda. Test açılışından sonra seçilen bir gösterim kuralıdır (v9'da (a) uygulanmıştı: pay ya da payda 0 → NaN); yalnız iki NaN hücresini 0 yapar, hiçbir model, ayar, τ ya da eşik değişmez.

## Tablo 2 — Açık sorular ve durumları

| Soru | Etkilediği karar(lar) | Durum |
|---|---|---|
| Onay e-postasında bildirilen hedef tanımı ve veri boyutu birebir “Ocak 2024, bölge × saat biniş sayısı” mı? | D-01, D-27, D-91 | Açık — grup onay e-postasından teyit edecek. |
| Operasyonel karar sahibi ve karar anı ne? | D-26, D-90, D-08, D-09 | Karara bağlandı: filo operasyon merkezi; saat başı t, ufuk 1 saat (D-90, D-26). |
| YN ile YP'nin maliyet oranı ve Adım 1 başarı eşikleri ne? | D-26, D-15, D-13 | Karara bağlandı: YN daha pahalı (iş varsayımı, D-15); eşikler testten önce donduruldu: MAE B1'den en az %10 düşük, duyarlılık ≥ 0,80, F2 kalıcılıktan en az 0,05 yüksek, kapsam 263 bölge (D-26). Maliyet oranı sayıyla verilmedi. |
| Ayda hiç binişi olmayan 5 bölge hangileri; test haftasında ilk kez biniş alan bölge var mı? | D-02, D-04 | Ölçüldü: temiz kayıtlarda da ayda hiç binişi olmayan bölgeler 5, 99, 103, 104 ve 110 (Adım 2'nin ham listesiyle aynı); ilk binişi test haftasında olan bölge yok. Hepsi düşük hacim listesinde (Adım 3, 3.7). |
| Şehir geneli saatlik seride veri kesintisi saati var mı; kesinti nasıl tanımlanacak? | D-02, D-08, D-18, D-100 | Karara bağlandı ve ölçüldü: tanım D-100. Temiz kayıtlarda şehir geneli toplamı 0 olan saat yok; inceleme listesi de boş (Adım 3, 3.2). CONFIG v1.2'de kesinti listesi boş kaldı. |
| Düşük hacimli bölgeler nasıl ele alınacak? | D-04, D-13, D-15, D-17 | Karara bağlandı: 1–14 Ocak'ta saatte ortalama 0,13 binişin altı; model dışı, eğitim ortalaması (regresyon) ve pratikte “yoğun değil” (sınıflandırma); değerlendirmede kalır (D-04, D-13). Kesin sayı (Adım 3, 3.7): 72 düşük hacimli, 191 aktif bölge; düşük hacimliler 1–14 Ocak binişlerinin %0,08'ini taşıyor. |
| Mesafe ≤ 0, negatif tutar, süre ≤ 0 ve payment_type 3/4 kesişimleri ne; hangileri sayılacak? | D-25, D-01, D-19, D-104 | Kural karara bağlandı (D-25: süre ≤ 0 çıkar, negatif tutarda beş alanlık eşleşme, sıfır mesafe sayılır; sıra D-104). Adım 2 (A2-9, ay içi, filtre öncesi): 37.567 negatif kaydın 4'ünde süre ≤ 0, 3.423'ünde mesafe 0; payment_type 3'te 5.740, 4'te 21.406; beş alanlık eşi olan 31.100 (30.671 tam iptal, 429 kısmi düzeltme), eşsiz 6.467. Resmî sayılar (Adım 3, 3.3): (a) 30.935 kayıt çıktı, (b) 6.456 kayıt sayıldı, (c) 0; (a) = 31.100 − 163 − 2 (264/265 ve süre ≤ 0 adımlarında eşiyle birlikte çıkanlar). Kapandı. |
| Beş sütundaki 140.162 eksik ile payment_type = 0 aynı satırlar mı? | D-20, D-24, D-27 | Ölçüldü (Adım 2, A2-8): evet. Beş sütundaki 140.162'şer boş değer aynı satırlarda ve bu satırların hepsi payment_type = 0 (iki yönlü %100). NaN işaretlemesi (D-20) Adım 3'te yapıldı: temiz kayıtlarda passenger_count'ta 170.649, RatecodeID'de 168.261 NaN; 0 ve 99 kalmadı (3.4). |
| lag_168 korunacak mı; duyarlılık deneyi yapılacak mı? | D-08, D-05, D-06, D-07, D-11, D-91 | Karara bağlandı: korunur; {1, 2, 3, 24} ile 2 Ocak'tan başlayan duyarlılık denemesi, ma_168 ve lag1_fark olmadan (D-08). |
| Çapraz doğrulama düzeni ne? | D-06, D-05, D-94 | Karara bağlandı: tarihli 5 × 48 saatlik genişleyen pencere (ayar seçimi), 3 × 72 yalnız sağlamlık kontrolü; TimeSeriesSplit kullanılmıyor (D-06). |
| Bölge bilgisi modele nasıl girecek? | D-11, D-08, D-12, D-96 | Karara bağlandı: ilçe + hizmet bölgesi one-hot + ma_168 + lag1_fark; 263 one-hot CV alternatifi (D-11). |
| Üçüncü regresyon modeli eklenecek mi? | D-12, D-21, D-96 | Karara bağlandı: süre kalırsa ölçekli kNN regresyonu (D-12). |
| Adım 5 “yoğun saat” sınırı ne? | D-13, D-15, D-26 | Karara bağlandı: bölge başına eğitimdeki 75. yüzdelik, en az 2 biniş (D-13). Yoğun oranı ve bölgelere dağılımı Adım 5'te ölçülecek. |
| Kümelemede 06 ve 21–23 saatleri nasıl kapsanacak; kararlılık nasıl test edilecek? | D-17, D-22 | Karara bağlandı: beş dilim 24 saati kapsıyor; kararlılık komşu k ve farklı başlangıçla; ders dışı algoritma yok (D-17). |
| Adım 8 uygulanacak mı, nasıl? | D-18, D-24 | Karara bağlandı: geçen haftanın aynı saatine göre artıkla uygulanır (D-18). |
| Adım 9'da Ç10 (b) onaylanıyor mu? | D-23, D-22 | Onaylandı (D-23). |
| TLC resmî veri sözlüğündeki payment_type ve RatecodeID kod anlamları doğrulanacak mı? | D-27, D-20, D-25 | Doğrulandı (Adım 2, TLC sözlüğü 18 Mart 2025): payment_type 0 = Flex Fare trip, RatecodeID 99 = Null/unknown; VendorID 6 = Myle, 7 = Helix. |
| Power BI'da harita görseli olacak mı; sayfalar nasıl birleşecek? | D-22, D-16 | Kısmen: beş sayfa karara bağlandı (D-22); harita görseli kararlaştırılmadı (isteğe bağlı). Adım 4'te ilk iki sayfa (Özet, Bölgeler) kuruluyor; drill-down günü, akşam aralığı, hafta numarası, ayarlar tablosu ve seyrek hücre kapsamı D-109 – D-113 ile karara bağlandı. |
| İş bölümü ve takvim nasıl? | D-95, D-94, D-26 | Karara bağlandı: Savunan sütunu ve D-95'teki 8–11 Aralık planı. |
| Teslim tarihi, teslim kanalı ve sunum günü ne? | D-95 | Açık — asistana sorulacak. |

## Tutarlılık düzeltmeleri (8 Aralık)

34 karar birbirine, Veri Profil Kartı'na, yönergeye ve ders notlarına karşı kontrol edildi ve 16 noktada düzeltildi; hiçbir seçim tersine çevrilmedi. Düzeltmeler yapay zekâ yardımıyla yapıldı; her satırı ilgili kararın savunucusu gözden geçirip onaylamalıdır.

| Karar | Ne değişti | Neden |
|---|---|---|
| D-26 | Başarı ölçütleri sayıyla yazıldı ve testten önce donduruldu: MAE B1'den en az %10 düşük, duyarlılık ≥ 0,80, F2 kalıcılık tabanından en az 0,05 yüksek; duyarlılık ve F2, CV'de dondurulan eşikte ölçülür; kapsam 263 bölgenin tamamı. “Sabit değer kullanılmayacak” cümlesi ve yarım kalan “yerine” kaldırıldı. | Yönerge s.4 sayı ve eşik istiyor; eski metin Verilen Kararlar dosyasındaki notla çelişiyordu; eşik düşürülerek duyarlılık her zaman yükseltilebilir. |
| D-01 | Hedef “yolcu sayısı” değil, “yolculuk (biniş) sayısı” diye düzeltildi. | Aynı hücre yolcu sayısını kullanmadığını söylüyordu. |
| D-25 | Uzun yolculuklardaki “NYC'de sonlanacaksa” koşulu kaldırıldı; negatif tutar için eşleşme kuralı (a, b, c) ve duyarlılık karşılaştırması yazıldı. | D-03 inişi 264/265 olan yolculukları koruyor; P8 için uygulanabilir tek bir kural gerekiyor; D-24 bu duyarlılık tablosuna atıf yapıyordu. |
| D-16, D-22 | Olgu tablosuna toplam mesafe eklendi (100 milden uzun 59 kaydın mesafesi hariç); bölge boyutu iki ayrı hiyerarşiye ayrıldı. | Ortalamaların toplamlardan hesaplanacağı yazıyordu ama toplam mesafe yoktu; hizmet bölgeleri ilçelerin içinde kalmıyor (taxi_zone_lookup.csv ile doğrulandı). |
| D-11, D-13, D-14 | lag1_fark = lag_1 − ma_168 sütunu eklendi; D-14'teki örnek kural bu sütunla yazıldı. | Bölge başına sınırda “bölgenin olağan düzeyinin üstünde” bilgisini taşıyan bir öznitelik yoktu. |
| D-13 | Düşük hacimli bölgelerin sınıflandırma tahmini, karar eşiğinin seçim kuralı (CV'de ortalama F2), yoğun oranın ölçülmesi ve SMOTE koşulu (%15'in altı) yazıldı. | D-04 bu bölgeleri değerlendirmede tutuyor; P8 karar eşiği kuralı istiyor; tam sayı eşitlikleri oranı %25'in altına çekebilir. |
| D-17, D-23, D-24 | Düşük hacim tanımı D-04'e bağlandı; 71 sayısı profil kartı bilgisi olarak kaldı. | 71, test haftası dahil bütün aydan hesaplanmıştı; kesin liste 1–14 Ocak ölçütüyle çıkacak. |
| D-12 | Açıklanabilirlik cümlesi D-14'e uyduruldu; Ridge ve kNN cümleleri ders notuna göre düzeltildi. | D-12 ile D-14 açıklanabilir modeli farklı tanımlıyordu; Ridge H03-ders-notu s.31–32'de düzenlileştirme örneği olarak geçiyor. |
| D-07, D-15 | “Hepsi yoğun” referans satırı ve yardımcı ölçüt MCC eklendi. | “Hepsi çoğunluk” tabanının F2'si 0 olduğu için F2 için bir alt referans gerekiyordu; MCC H09-sunum s.16'da işleniyor. |
| D-14 | Permütasyon önemi isteğe bağlı karşılaştırma olarak eklendi. | Verilen Kararlar dosyasındaki ders notu sorusu: H07-detay s.5'te ek okuma olarak geçiyor. |
| D-18, D-24 | İncelenemeyen dönem 1–7 Ocak olarak düzeltildi; yankı günleri (8 ve 22 Ocak) adıyla yazıldı; havalimanı payı tanımı netleştirildi (D-17). | Geçen haftanın aynı saati için Aralık'ın son haftası gerekir, o veri indirilmiyor (D-91). |
| D-08, D-93, D-02 | Gecikmelerin bölmeden önce kesintisiz seride hesaplandığı, test saatinde girdi olarak yalnız geçmiş binişlerin kullanıldığı ve eksik öznitelikli gözlemlerin değerlendirmeden de çıkarıldığı yazıldı; duyarlılık denemesinin 2 Ocak'tan başladığı ve ma_168 ile lag1_fark'ın da çıktığı eklendi. | D-93'ün “test verisinin hiçbir kısmı” cümlesi gecikme öznitelikleriyle çelişkili okunabiliyordu. |
| D-06 | 3 × 72 alternatifinin tarihleri ve yalnız sağlamlık kontrolü olduğu yazıldı. | İki düzende ayrı ayrı ayar seçilirse deneme sayısı katlanır (D-94). |
| D-04 | Hacim katmanlarının da 1–14 Ocak'tan belirlendiği yazıldı; son cümle düzeltildi. | Liste test öncesi veriden olmalı; kırılım modeli değil değerlendirmeyi etkiliyor. |
| D-95 | .ipynb dosyası pakete ve P8 takvime eklendi; yapay zekâ beyanına tutarlılık kontrolü eklendi. | Yönerge .ipynb dosyasını istiyor; bu düzeltmeler de yapay zekâ ile yapıldı. |
| Yazım | D-90 (“hiç almak” → “hiç almamak”), D-03, D-10, D-20, D-27 (veri sözlüğünün dört sorusu, en az dört görsel), D-92 ve D-94'te yazım ve anlatım düzeltmeleri. | D-90 ve D-27 dışında anlam değişmedi. |

## P8'den gelen ve değişen kararlar (8 Aralık)

Veri sözleşmesi aşaması (P8) sekiz yeni karar ve iki değişiklik önerdi; grup 8 Aralık'ta hepsini onayladı. Veri Sözleşmesi ve CONFIG v1.1 bunlara göre güncellenir.

| Karar | Ne değişti | Neden |
|---|---|---|
| D-100 – D-107 | P8'in önerdiği sekiz yeni karar çizelgeye eklendi; D-104 DÖ-2'ye göre yalnız filtre sırası olarak kaldı. | Karar Günlüğü'nde sayısı olmayan sabitler CONFIG'te “ONAY BEKLİYOR” diye işaretliydi; grup onayladı. |
| D-02 | Karşılaştırma tablosundaki bütün yöntemlerin ortak satırlarda ölçüleceği eklendi (DÖ-1). | Yönerge aynı bölmeyi ve aynı test penceresini, tek tabloda istiyor; kesinti saati yoksa hiçbir satır değişmez. |
| D-25 | Negatif tutar eşleşmesinde tutar şartı kaldırıldı; beş alanlık anahtar yeterli (DÖ-2). | Kısmi bir iade kaydı aynı yolculuğu iki kez saydırabiliyordu; hedef tutarı değil yolculuğu sayar. |
| D-93 | Model eğitilmeden önce modele verilen sütunların ayrıca denetleneceği eklendi. | En sık sızıntı yolu hedefin ya da yasak bir sütunun modele girmesidir; önceki denetimler bunu yakalamıyordu. |

## Adım 2 ve Adım 3'ten gelen notlar (9 Aralık)

Adım 2 gerçek veride çalıştı (profil kartı 73/73 ✔) ve Adım 3 bir yeni karar önerdi. Adım 3 de gerçek veride çalıştı (30 hücre hatasız, sözleşme denetimi 3/3 ✔); bağımsız denetimin (P10) hükmü “bulgular düzeltilirse puan kaybettirmez”, bulgular işlendi. CONFIG v1.2'de (9 Aralık) Adım 2–3'ün yerel sabitleri CONFIG'e taşındı; hiçbir değer değişmedi. Bu notlar hiçbir kararın seçimini değiştirmez; D-108 yeni bir karardır.

| Karar | Not | Kaynak |
|---|---|---|
| D-108 | Yeni karar eklendi: hedefte 1,5 × ÇAA taraması tek havuzda ve yalnız betimsel (seçenek A). | Adım 3 önerisi; grup 9 Aralık'ta onayladı. |
| D-20 | Örtüşme ölçüldü ve doğrulandı: boş blok = payment_type 0 (iki yönlü %100). Gizli eksikler: passenger_count = 0 → 31.465, RatecodeID = 99 → 28.663. | Adım 2, A2-8 |
| D-25, DÖ-2 | DÖ-2'nin etkisi betimsel olarak ölçüldü: beş alanlık eşi olan 31.100 negatif kaydın 429'u kısmi düzeltme. D-24 duyarlılık tablosuna yeni sürüm eklenmedi. | Adım 2, A2-9 |
| D-107 | Kapsam notu: tolerans Adım 2'de de kullanılıyor (A2-9'da tam iptal / kısmi düzeltme ayrımı, A2-10'da bileşen toplamı karşılaştırması). Karar değişmez. | Adım 2 |
| D-27 | TLC resmî sözlüğüyle kod anlamları doğrulandı (Tablo 2). | Adım 2 |
| D-24 | Aday madde (grup onayı bekliyor): 5 Ocak 2025'te başlayan Manhattan tıkanıklık ücreti; Ocak 2024 örüntüsü sonraki döneme doğrudan taşınmayabilir. | Adım 2, TLC sözlüğü (18 Mart 2025) |
| D-100 | Ölçüldü: temiz kayıtlarda kesinti saati yok, inceleme listesi boş; CONFIG v1.2'de kesinti listesi boş kaldı. | Adım 3, 3.2 |
| D-04 | Kesin sayı: 72 düşük hacimli, 191 aktif bölge. Saatte 0,13 biniş ayda yaklaşık 97 binişe denk gelir; Veri Profil Kartı'nın ayda 100'den az binişli 71 bölgesiyle tutarlı (D-23). | Adım 3, 3.7 |
| D-25, D-104, DÖ-2 | Filtre akışı: 2.964.624 ham kayıttan 2.920.936 temiz kayıt (%1,47 çıktı); (a) 30.935, (b) 6.456, (c) 0. (c) bu sırada boş kalır, çünkü koşulları önceki filtrelerde uygulanır. | Adım 3, 3.3 |
| D-13, D-102, D-17 | P10 Adım 3 notu: karar eşiği τ doğrulama dilimlerinde seçilir; kümelemenin z-skoru Adım 7'de aktif bölgelerin 8–24 Ocak profillerinde, katsız fit edilir; küme etiketi tahmin modeline girmez (kararların metniyle aynı; rapor notu düzeltildi). | P10 Adım 3, B1–B2 |
| D-11 | CONFIG v1.2: 263 sütunlu bölge one-hot'u (CV alternatifi) için önek `bolge_` eklendi; model girdisi denetimi (MG-02) bu sütunları yalnız `alternatif=True` ile kabul eder. | CONFIG v1.2 |

## Adım 4'ten gelen notlar (9 Aralık)

Adım 4'ün kodu Gemini tarafından yazıldı, Claude tarafından deneme verisinde sınanıp düzeltildi (v1.1) ve gerçek veride Colab'da hatasız çalıştı (defter v5, 38 kod hücresi). Grup beş yeni kararı (D-109 – D-113) 9 Aralık'ta onayladı. Bu notlar eski kararların seçimini değiştirmez.

| Karar | Not | Kaynak |
|---|---|---|
| D-109 – D-113 | Yeni kararlar eklendi (Tablo 1 ve tam metinler). D-113'te iki seçenek vardı; grup her düzeyde gizlemeyi onayladı. | Adım 4 önerisi; grup 9 Aralık'ta onayladı. |
| D-16 | Olgu tablosu 263 × 744 = 195.672 satır; Σ biniş 2.920.936 (= len(temiz)), Σ toplam mesafe 9.430.276,24 mil; 100 milden uzun 55 temiz kaydın mesafesi toplama girmedi, binişleri sayıldı (D-25). | Adım 4, 4.1 |
| D-16 | Bölge tablosunda 5 bölge adı tekrarlanıyor (56 ve 57 Corona; 103, 104, 105 Governor's Island/Ellis Island/Liberty Island). Hiyerarşilerde tekil `bolge_etiketi` (“056 · Corona”) kullanılır; yoksa Power BI bu bölgeleri tek satırda birleştirir. | Adım 4, 4.2a |
| D-16 | Taxi zone tablosuyla doğrulandı: Boro Zone beş ilçeye yayılıyor, Manhattan'da 55 Yellow Zone + 14 Boro Zone, Queens'te 67 Boro Zone + 2 Airports bölgesi var; iki ayrı hiyerarşi gerekçesi ölçümle doğrulandı. | Adım 4, dim_bolge |
| D-16, D-10 | Ocak 2024'te Pazartesi, Salı ve Çarşamba 5'er, öteki günler 4'er kez geçiyor. İlçe × gün pivotunda toplam bu üç günü yapay olarak yoğun gösterir; günlük ortalama da verilir (Power BI: [Günlük ortalama biniş]). Pazartesilerin ikisi tatil (1 ve 15 Ocak). | Adım 4, 4.3 |
| D-16 | Roll-up: Manhattan binişlerin %89,74'ü (2.621.340), Queens %9,15; Staten Island ayda 69 biniş. Ortalama mesafe Manhattan'da 2,27, Queens'te 12,33 mil. | Adım 4, 4.3 |
| D-22 | Power BI dosyaları: fact_saatlik_talep.csv (Power BI'da `olgu`), dim_bolge.csv, dim_zaman.csv, ayarlar.csv; tam sayı biniş, nokta ondalık, BOM'lu UTF-8. Türkçe yerel ayarlı Power BI'da içe aktarma yerel ayarı İngilizce (ABD) seçilir. | Adım 4, 4.4 |
| D-22 | Günlük anomali tablosu (Adım 8) saatlik zaman boyutunun `tarih` sütununa bağlanamaz (her tarih 24 kez geçer); gerekirse ayrı, tekil bir tarih boyutu eklenir. | Adım 4, 4.5 (Gemini Parça 8) |
| D-109, D-110 | Değerler CONFIG v1.3'e taşınana kadar Adım 4 kodundaki `ADIM4_YEREL`'de; CONFIG v1.3 Adım 5'in gereksinimleriyle birlikte yapılacak. | Adım 4 v1.2 |
| D-114 | Eklendi (P10 Adım 4, B5); grup 10 Aralık'ta onayladı. Power BI v2.2 kontrolü 44/44 ✔. | P10 Adım 4; Power BI v2.2 |
| D-16 | 100 milden uzun kayıt: Veri Profil Kartı ham veride 59 sayar; Adım 3 filtrelerinden sonra temiz kayıtlarda 55 kalır (P10 Adım 4, B10). | Adım 3 akış tablosu; Adım 4, 4.1 |

## Adım 5 ve Adım 6'dan gelen notlar (11 Aralık)

Adım 5 (v1.1) gerçek veride iki kez hatasız çalıştı (defter v8, 10 Aralık; defter v9, 11 Aralık); sayılar birebir aynı (tohum 42). Adım 6 (v1.1) gerçek veride defter v9 ile hatasız çalıştı. P10 denetimleri: Adım 5 Gemini (B-01 – B-14, Abdullah'ın oturumunda kapatıldı), Adım 6 Claude (A6-01 – A6-16; kod bulguları Adım 6 v1.2'de kapatıldı). Güncel defter: k1_ana_defter_v10 (Adım 5 v1.2 + Adım 6 v1.2).

| Konu | Not | Kaynak |
|---|---|---|
| D-94, S6 · test açılış kaydı | Test haftası (25–31 Ocak) **bir kez** açıldı: 11 Aralık, yaklaşık 03:21–03:36 (alt sınır Adım 1–4'ün kayıtsız süresi kadar daha geç olabilir), defter v9, Adım 6 hücre 6.3. Kesin dakika kaydı yok (açılış kaydı v1.2'de eklendi); aralık şuradan çıkarıldı: v9 Drive'a 03:01'de konuldu, çıktılı defter 03:38'de paylaşıldı, Adım 5 18,7 dk ve Adım 6 2,7 dk sürdü, 6.3, Adım 6 başladıktan yaklaşık 1,2 dk sonra çalışır (6.2 tek başına 68 sn); 6.3'ten sonraki hücreler yaklaşık 1,5 dk sürer. Kanıt: v9 defterinde hücre sayaçları 1–72 kesintisiz; oturumda hiçbir hücre tekrar çalışmadı, 6.3 tek sefer (64. sırada) çalıştı. Açılıştan önce dondurulanlar: birincil model {reg: orman, sin: orman} (D-150), τ orman 0,40 · ağaç 0,45 · sunum ağacı 0,30, bütün ayarlar ve sınıf sınırları. Açılıştan sonra yalnız D-25 sürüm fit'leri yapıldı (dondurulmuş ayarlarla). Bundan sonraki çalıştırmalar aynı modelleri yeniden üretir; ayar, τ, eşik ve birincil model değişmez. v1.2'den itibaren her açılış `test_acilis_kaydi.csv` dosyasına yazılır. | Adım 6, 6.0 ve 6.3 |
| D-26 · test sonucu | Birincil model 3/3 BAŞARILI: test MAE 2,6447 ≤ 3,8699 (0,90 × B1 4,2999); τ = 0,40'ta duyarlılık 0,8463 ≥ 0,80; F2 0,6768 ≥ 0,5522 (kalıcılık 0,5022 + 0,05). Açıklanabilir ağaç (betimsel) de 3/3: 3,0303; 0,8181; 0,6424. En dar marj duyarlılıktadır (+0,046). | Adım 6, 6.5 |
| D-07 · en güçlü taban | Testte en güçlü regresyon tabanı B3'tür (MAE 2,9394). Orman B3'ü %10,0 geçer; açıklanabilir ağaç %3,1 geride kalır. CV'de de en güçlü taban B3'tü (3,7304), ama ağaç onu %11,6 geçiyordu; 15 Ocak tatili K1 ve K4'te B3'ü bozmuştu, test haftasından önceki hafta ise tatilsiz. D-26 B1'e bağlı olduğu için hüküm değişmez; rapora yazılır. | Adım 6, 6.4; P10 A6-01 |
| D-23, D-24 m.11 · alt gruplar | İlçe duyarlılığı Manhattan 0,94; Brooklyn 0,78; Queens 0,75; Bronx 0,44. Düşük hacim katmanı 0/51, EWR 0/9 yoğun saat yakalar. Yoğun saatlerin %56'sı Manhattan'da. | Adım 6, 6.7; P10 A6-03 |
| D-24 m.7, m.9 | Testte eğitim maksimumunu (723) aşan hücre yok; ağacın yaprak tavanını (464,2) aşan 33 hücre var. Haftalık toplamda orman −%2,31, ağaç −%1,36. | Adım 6, 6.8 |
| D-25 | Kayıt filtreleri model/B1 oranını en çok 0,0034, F2'yi en çok 0,0058 oynatır; sifir_mesafesiz sürümde 8 bölgenin düşük hacim durumu değişirdi. | Adım 6, 6.9 |
| D-13 | Yoğun oranı: SON eğitimi aktif %14,22; test 263 bölge %11,03, aktif %15,02. SMOTE koşulu (< 0,15) sağlandı, deneme yapıldı (CV F2 0,6031); SMOTE'suz ağaçtan düşük olduğu için ana modele alınmadı (D-105). | Adım 5, 5.3 ve 5.7d; Adım 6, 6.4 |
| D-94 · yeniden üretim | 11 Aralık 12:46'da k1_ana_defter_v10 gerçek veride temiz oturumda baştan sona çalıştırıldı (72 kod hücresi hatasız). Aynı dondurulmuş modeller yeniden üretildi; Adım 5 ve Adım 6'nın bütün sayıları v9 ile birebir aynı. Bu yeni bir ayar araması ya da yeni bir test kararı değildir; test_acilis_kaydi.csv'de bu oturumun tek açılışı var. v10 ile v11'in kodu aynıdır (v11 yalnız onay işaretlerini değiştirir). | Adım 6, 6.11 |
| D-94 · yeniden üretim (v11) | 11 Aralık 16:28 (İstanbul; test_acilis_kaydi.csv'de 13:28:52 UTC): k1_ana_defter_v11 gerçek veride temiz oturumda baştan sona çalıştırıldı. 72 kod hücresi hatasız, hücre sayaçları 1–72 kesintisiz (6.3 tek sefer). Model izi v10 ile harfi harfine aynı (7e945ea8…); dört kontrol sayısı aynı (orman duyarlılık 0,8463 · F2 0,6768 · Bronx 0,4436 · düşük hacim 0/51), hüküm BAŞARILI. a6_tahmin_test.csv 17 sütun (tah_B3, hata_B3 dahil). v10 ile CSV farkı en çok 1e-12: ormanın ağaç tahminlerini paralel toplamasından. Ayar izi (hash) bir karakter farklı: saklanan CV skorlarının 15. basamağı; modellerin aynılığını model izi kanıtlar. Yeni ayar araması ya da yeni test kararı değildir. | Adım 6, 6.3 ve 6.11 |
| D-94 · yeniden üretim (v12, son teslim çalıştırması) | 11 Aralık 17:21 (İstanbul; test_acilis_kaydi.csv'de 14:21:17 UTC): k1_ana_defter_v12 (v11 + Adım 7 + Adım 8) gerçek veride temiz oturumda baştan sona çalıştırıldı. 89 kod hücresi hatasız, hücre sayaçları 1–89 kesintisiz (6.3 tek sefer); kod, sentetik veride sınanan v12 paketiyle hücre hücre aynı. Adım 1–6 aynı dondurulmuş modelleri yeniden üretti: model izi v10 ve v11 ile aynı (7e945ea8…); dört kontrol sayısı (orman duyarlılık 0,8463 · F2 0,6768 · Bronx 0,4436 · düşük hacim 0/51) **AYNI**, hüküm 3/3 BAŞARILI. a6_tahmin_test.csv v11 ile en çok 9e-13 farklı; ikili sütunlarda (yogun, kalicilik, etk_sin_*) fark 0. Ayar izi (hash) v11'den farklı, uzunluğu aynı (11591): saklanan CV skorlarının son basamağı; modellerin aynılığını model izi kanıtlar. Yeni ayar araması ya da test kararı yok. Teslim defteri budur (D-95). | Adım 6, 6.3, 6.5, 6.7 ve 6.11 |
| D-130 – D-139 · Adım 7 gerçek sonuç | Pencere 8–24 Ocak (test haftası yok); 191 aktif bölge kümelendi, 72 düşük hacimli bölge “kumelenmedi” (bu 72'nin tamamı hacim katmanı düşük olanlardır). k = 4 (adaylar 3 ve 4; siluet 0,340, “zayıf ayrılmış”). Kararlılık: tohum 42↔43 ARI 1,000; k-ortalamalar↔Ward ARI 0,609. Küme bölge sayıları 79 / 15 / 3 / 94; binişin %82,6 / %8,6 / %7,7 / %1,1'i. Küme 3 = JFK, LaGuardia, Newark: küçük küme (D-135, 3 bölge). Havalimanı dışı 188 bölgede siluet en yüksek k = 3 (0,327) (D-138, yalnız raporlanır). Küme adları ve yorum cümleleri gruptadır (defterde “TASLAK”). | Adım 7, 7.3 – 7.7 |
| D-140 – D-143 · Adım 8 gerçek sonuç | Eşik yalnız 8–24 Ocak artıklarından (408 saat): ÇAA alt −1.347,2 · üst 1.848,8 biniş/saat; z ort 197,5, ss 956,6. İşaretli saat 23 (ÇAA 23, z 6, ikisi birden 6), olay 11 (D-140); hepsi eğitim+doğrulama döneminde, test haftasında 0. Şablon etiketleri (D-141): yankı 14 saat, keşif (tatil, 15 Ocak) 3 saat, açıklanamadı 6 saat; kesinti 0. Günlük düzeyde 1 gün (14 Ocak, +26.605); günlük eşik yalnız 17 artıktan, kararsız olabilir. Bölge düzeyi yapılmadı (D-142). Ham veri değişmedi. 14 Ocak ve 21 Ocak bulgularının “açıklanamadı” etiketine grup yorumu rapora yazılacak (defterde “[SONUÇ: grup yazar]”). | Adım 8, 8.2 – 8.8 |

Onaylanan kararlar (11 Aralık; Adım 5–6 v2.7'de, Adım 7–8 · D-130 – D-143 v2.8'de eklendi): Adım 5: D-115 – D-129 ve D-144 (kural seçimi, eski D-130). Adım 6: D-150 (birincil model orman; test bu seçimle açıldığı için yalnız “orman” olarak onaylanabilir), D-151 (sürümlerde bölge listeleri ana sürümden sabit), D-152 (ROC/PR ve AP yalnız aktif bölgelerde), D-153 (alt grup tablolarında NaN yalnız payda 0 iken; pay 0 ise 0 · seçenek b, v1.2'de uygulandı).

