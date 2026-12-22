# NYC Sarı Taksi · Saatlik Bölge Talebi Tahmini (BSM 429 Veri Madenciliği Dönem Projesi)

Sakarya Üniversitesi, Bilgisayar Mühendisliği Bölümü, **BSM 429 Veri Madenciliği** dersi için hazırlanmış dönem projesi.
Proje kataloğundaki **k · Taksi talep tahmini** konusunun **k1 (Saatlik talep)** varyantıdır.

**Grup:** Fatih Kaya ([@katze2023](https://github.com/katze2023)) · Abdullah Sait Avcı ([@AbdullahSaitAvci](https://github.com/AbdullahSaitAvci)) (Aralık 2026)

> **Power BI kısmının tamamı Abdullah Sait Avcı'nın emeğidir.** `powerbi/k1_powerbi_v1.pbix` dosyasındaki yıldız
> şeması, DAX ölçüleri ve beş rapor sayfasının hepsini Abdullah kurdu. Kimin hangi adımları yaptığı aşağıdaki
> [Kim neyi yaptı?](#kim-neyi-yaptı) bölümündedir.

---

## Proje ne yapıyor?

New York'taki bir taksi filosunun operasyon merkezini düşünün. Her saat başında şu kararı vermesi gerekiyor:
**"Önümüzdeki bir saatte şehrin 263 taksi bölgesinden hangilerinde talep yoğunlaşacak, nereye ek araç
yönlendirmeliyim?"**

Bu proje bu karara destek olacak bir veri madenciliği akışı kurar:

- **Veri:** NYC Taxi & Limousine Commission (TLC) tarafından herkese açık yayımlanan sarı taksi yolculuk kayıtları,
  **Ocak 2024** (yaklaşık 2,96 milyon yolculuk, 19 sütun).
- **Hedef:** Her bölge ve her saat için biniş sayısı (263 bölge × 744 saat = 195.672 hücre).
- **İki görev:**
  - **Regresyon:** Bir sonraki saatte bir bölgede kaç biniş olacak?
  - **Sınıflandırma:** Bir sonraki saat o bölge için "yoğun" bir saat mi? (ek araç uyarısı)
- **Zaman sıralı doğrulama:** 1–7 Ocak ısınma dönemi, 8–24 Ocak eğitim ve doğrulama
  (genişleyen pencereli 5 katlı zaman serisi çapraz doğrulaması), **25–31 Ocak test haftası** ise yalnız en sonda,
  bütün seçimler dondurulduktan sonra **bir kez** açıldı. Veri sızıntısını önlemek için ölçekleme, eşikler ve
  sınıf sınırı yalnız eğitim döneminden öğrenildi.

Proje dersin yönergesindeki on adımı sırayla izler: iş problemi → veri anlayışı → ön işleme → OLAP küpü ve
Power BI → modeller → değerlendirme → kümeleme → anomali tespiti → etik → sunum.

## Öne çıkan sonuçlar (test haftası, 25–31 Ocak)

Proje başında üç başarı koşulu yazılıp donduruldu. Birincil modeller (rastgele orman) üçünü de geçti:

| Koşul | Eşik | Ölçülen | Sonuç |
|---|---|---|---|
| Regresyon MAE, "geçen saatin talebi" tabanından en az %10 düşük | ≤ 3,87 | **2,64** | Geçti |
| Sınıflandırma duyarlılığı (recall) | ≥ 0,80 | **0,846** | Geçti |
| F2 skoru, kalıcılık tabanından en az 0,05 yüksek | ≥ 0,552 | **0,677** | Geçti |

Bunların yanında proje sınırlarını da açıkça ölçer. Başarının büyük kısmını Manhattan taşıyor: Bronx'ta
duyarlılık 0,44, düşük hacimli bölgelerde ise yoğun saatlerin hiçbiri yakalanamıyor. Bu yüzden Power BI
raporunda ayrı bir **Eşitlik** sayfası var ve raporun 9. ve 10. bölümleri bu sınırları tartışır.

Diğer adımlardan kısa notlar:

- **Kümeleme (Adım 7):** Aktif 191 bölge, saatlik talep profillerine göre 4 kümeye ayrıldı: merkez gündüz–akşam,
  gece hayatı, havalimanları ve dış ilçe sabah bölgeleri.
- **Anomali tespiti (Adım 8):** Şehir geneli saatlik seride 23 olağan dışı saat bulundu ve 11 olayda toplandı
  (ör. 15 Ocak resmî tatili).

## Depo yapısı

Her klasörün içinde, o klasördeki dosyaları tek tek anlatan bir `README.md` vardır.

| Klasör | İçerik |
|---|---|
| [`rapor/`](rapor/) | Proje raporu: 40 sayfalık PDF ve aynı raporun Markdown kaynağı (şekillerle birlikte GitHub'da okunabilir) |
| [`sunum/`](sunum/) | 10 dakikalık sunumun slaytları (PDF, 18 slayt) |
| [`defter/`](defter/) | Teslim edilen Google Colab defteri: bütün adımların kodu ve çıktıları tek dosyada |
| [`kod/`](kod/) | Defterdeki kodun adım adım ayrılmış Python dosyaları (Adım 2–8 ve CONFIG) |
| [`powerbi/`](powerbi/) | Power BI raporu (`.pbix`), raporun okuduğu CSV'ler ve kurulum kılavuzu |
| [`ciktilar/`](ciktilar/) | Her adımın Colab çıktılarının dökümü, son çalıştırmanın tabloları ve grafikleri |
| [`belgeler/`](belgeler/) | Karar Günlüğü (83 karar), Veri Sözleşmesi, Kural Defteri, veri profil kartı ve yapay zekâ kullanım beyanı |

```
.
├── README.md
├── rapor/
│   ├── BSM429_k1_rapor.pdf
│   ├── BSM429_k1_rapor.md
│   └── sekil/                 # raporun 17 şekli
├── sunum/
│   └── BSM429_k1_sunum.pdf
├── defter/
│   └── k1_ana_defter_v12.ipynb
├── kod/
│   ├── config_denetim.py
│   ├── Adim2_veri_anlayisi.py
│   ├── Adim3_on_isleme.py
│   ├── Adim4_olap.py
│   ├── Adim5_modeller.py
│   ├── Adim6_degerlendirme.py
│   ├── Adim7_kumeleme.py
│   └── Adim8_anomali.py
├── powerbi/
│   ├── k1_powerbi_v1.pbix
│   ├── Adim4_PowerBI_kilavuzu.md
│   └── veri/                  # Power BI'ın okuduğu CSV'ler
├── ciktilar/
│   ├── Adim2_ciktilar.md … Adim7_8_ciktilar.md
│   └── v12_ciktilari/         # Adım 6 ve 8'in tabloları ve grafikleri
└── belgeler/
    ├── KararGunlugu_v2.10.md
    ├── VeriSozlesmesi_v1.2.md
    ├── KuralDefteri_v1.1.md
    ├── VeriProfilKarti.txt
    └── BSM429_k1_YZ_Kullanim_Beyani.pdf
```

## Nereden başlamalı?

- **Projeyi hızlıca anlamak için:** `sunum/BSM429_k1_sunum.pdf` (18 slayt).
- **Bütün gerekçeleri ve sonuçları okumak için:** `rapor/BSM429_k1_rapor.pdf` ya da GitHub'da doğrudan
  `rapor/BSM429_k1_rapor.md`.
- **Kodu görmek ya da çalıştırmak için:** `defter/k1_ana_defter_v12.ipynb`.
- **Bir kararın neden öyle verildiğini bulmak için:** raporda geçen `D-xx` numaralarını
  `belgeler/KararGunlugu_v2.10.md` içinde arayın.

## Nasıl çalıştırılır?

1. `defter/k1_ana_defter_v12.ipynb` dosyasını Google Colab'da açın.
2. **Çalışma zamanı → Tümünü çalıştır.** Defter, Ocak 2024 sarı taksi verisini (`yellow_tripdata_2024-01.parquet`,
   yaklaşık 50 MB) ve bölge tablosunu NYC TLC'nin herkese açık sunucusundan kendisi indirir. Veri bu depoda
   tutulmaz.
3. Son çalıştırma 11 Aralık 2026'da temiz bir Colab oturumunda yapıldı: 89 kod hücresi hatasız çalıştı.
   Her çalıştırmada aynı çıkması gereken kontrol sayıları: orman duyarlılığı **0,8463**, F2 **0,6768**,
   Bronx duyarlılığı **0,4436**, düşük hacimli bölgeler **0/51**, başarı hükmü **3/3**.

Kullanılan başlıca kütüphaneler: `pandas`, `numpy`, `scikit-learn`, `imbalanced-learn`, `matplotlib`, `seaborn`
(Colab'ın hazır ortamı yeterlidir). Power BI dosyasını açmak için Windows'ta **Power BI Desktop** gerekir.

## Kim neyi yaptı?

Proje iki kişilik bir grup çalışmasıdır. Her adımı bir üye yürüttü ve sunumda da o adımı o üye anlattı.
Kaynak: raporun "Kapanış Notları · İş bölümü" bölümü ve Karar Günlüğü D-95.

### Fatih Kaya · [@katze2023](https://github.com/katze2023)

- **Adım 1 · İş problemi:** tahmin anı, başarı ölçütleri ve kısıtlar
- **Adım 2 · Veri anlayışı:** veri setinin incelenmesi ve hedefin (bölge × saat biniş sayısı) türetilmesi
- **Adım 3 · Ön işleme:** veri temizliği, filtreler ve sızıntısız zaman sıralı bölme
- **Adım 5 (model kısmı) · Modeller:** öznitelikler, regresyon ve sınıflandırma modelleri, ek denemeler

### Abdullah Sait Avcı · [@AbdullahSaitAvci](https://github.com/AbdullahSaitAvci)

- **Power BI (tamamı):** yıldız şeması, tablolar arası ilişkiler, hiyerarşiler, DAX ölçüleri, beş rapor sayfası
  ve Power BI sayılarının Colab çıktılarıyla karşılaştırılması (44 sayının 44'ü aynı)
- **Adım 4 · OLAP küpü:** küp tasarımı, yıldız şeması ve beş OLAP işlemi (roll-up, drill-down, slice, dice, pivot)
- **Adım 5 (kural kısmı) · Açıklanabilir model:** sunum ağacı ve EĞER–İSE kuralları
- **Adım 6 · Değerlendirme:** taban modellerle karşılaştırma, başarı hükmü (D-26) ve bölgesel eşitlik analizi
- **Adım 7 · Kümeleme:** bölgelerin saatlik talep profillerine göre kümelenmesi
- **Adım 8 · Anomali tespiti:** şehir geneli saatlik seride olağan dışı saatlerin bulunması
- **Adım 9 · Etik ve mahremiyet:** düşük talepli bölgelerin durumu, öneriler ve mahremiyet
- **Adım 10 · Sınırlar ve teslim:** projenin "neye güvenmiyoruz" bölümü ve teslim paketinin hazırlanması

| Adım | Yürüten |
|---|---|
| Adım 1–3 · İş problemi, veri anlayışı, veri temizliği ve ön işleme | Fatih Kaya |
| Adım 4 · OLAP küpü, yıldız şeması ve **Power BI** | Abdullah Sait Avcı |
| Adım 5 (model kısmı) · Öznitelikler, zaman sıralı bölme, regresyon ve sınıflandırma modelleri | Fatih Kaya |
| Adım 5 (kural kısmı) · Açıklanabilir model (sunum ağacı ve EĞER–İSE kuralları) | Abdullah Sait Avcı |
| Adım 6–8 · Değerlendirme, bölge kümelemesi ve anomali tespiti | Abdullah Sait Avcı |
| Adım 9–10 · Etik, sınırlar, **Power BI raporu** ve teslim | Abdullah Sait Avcı |

## Yapay zekâ kullanımı

Dersin yönergesi yapay zekâ kullanımına izin verir ve beyan edilmesini ister. Bu projede Claude (Anthropic) ve
Gemini (Google) kod taslakları, bağımsız kod denetimi ve rapor taslakları için kullanıldı. Yöntem, eşik ve model
kararlarını grup verdi ve her kararı gerekçesi ve tarihiyle Karar Günlüğü'ne yazdı. Ayrıntılı beyan:
`belgeler/BSM429_k1_YZ_Kullanim_Beyani.pdf` ve raporun son bölümü.

## Veri kaynağı ve lisans notu

- Yolculuk verisi: NYC Taxi & Limousine Commission, "TLC Trip Record Data" (herkese açık). Ham veri bu depoda bulunmaz; defter çalışırken indirilir.
- Bu depo bir ders projesidir. Kodu ve metinleri kendi ödevinizde kullanacaksanız kaynak gösterin.
