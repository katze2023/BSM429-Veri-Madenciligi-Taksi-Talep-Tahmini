# GİRDİLER: KuralDefteri v1.1 (1.1, 1.2, H02, 1.4, Ek-H02) · VeriSozlesmesi v1.2 · config_denetim v1.2 · VeriProfilKarti (sürüm belirtilmedi) · Karar Günlüğü v2.3 · TLC Data Dictionary – Yellow Taxi Trip Records (18 Mart 2025)
# Adim2_veri_anlayisi_v1.3.py · BSM 429 Veri Madenciliği · k1 (Saatlik talep)
# Not: Bu dosya, defterin en üstünde sırayla [1] CONFIG, [2] DEGISIKLIK_GUNLUGU ve [3] sozlesme_denetimi
# hücreleri (CONFIG v1.2) çalıştırıldıktan sonra sırayla çalıştırılmak üzere "# %%" hücrelerine bölünmüştür.
# Sürüm v1.1 (2026-12-08, Claude denetimi) · Gemini'nin v1.0'ına göre değişenler (hesap yöntemleri aynı):
#   1) Veri dosyası P4'teki gibi tarayıcı kimliğiyle indirilir (sunucu varsayılan Python isteğini reddedebilir).
#   2) Ana tablolar Colab'da okunur tablo olarak gösterilir (display).
#   3) ÇAA = 0 olan sütunlar ÇAA tablosunda ve G4'te işaretlenir; kutu bıyıkları CONFIG'teki katsayıyı kullanır.
#   4) G1'in tarih ekseni 1–31 Ocak ile sınırlandı (kenarlarda "31 Oca" / "01 Oca" diye görünen 31 Aralık ve 1 Şubat çıktı).
#   5) Kalite cümlelerinden ölçülmeden yazılmış yorumlar çıkarıldı: eksiklerin "aynı satırlarda" olduğu yalnız
#      doğrulanınca yazılır (D-20); sağlayıcı payları yorumsuz verilir; sınır değerleri CONFIG'ten okunur.
#   6) Profil kartı tablosunda tam sayılar ondalıksız ve 73 satırın hepsi gösterilir.
# Sürüm v1.2 (2026-12-09, P10 denetimi Adim2_denetim_v1 bulguları) · hesap yöntemleri aynı:
#   B1  Filtresiz keşif ızgarasının adı kesif_izgarasi oldu; hedef adını taşımadığı ve kayıt kaybetmediği assert edilir;
#       devir özeti onu "hedef değildir" diye etiketler.
#   B2  Doğruluk cümlesi ay içi kayıtlarla (profil kartı ve D-104 kapsamı); ay dışı negatifler ayrıca yazılır.
#   B3  passenger_count = 0 yalnız Bütünlük'te; "çift" yerine "kayıt"; sağlayıcı payları 3 ondalık.
#   B4  Bileşen toplamı ile total_amount farkı sağlayıcıya ve fark büyüklüğüne göre ayrıştırılır (yalnız tanı).
#   B5  Profil kartı mesajı yalnız kartta karşılığı olan ölçüleri kapsar; uyuşmazlıkta defter durur;
#       kayitlar_ham'ın değişmediği satır parmak iziyle (hash) doğrulanır.
#   B6  Veri sözlüğünde 264/265 bölge kodları, payment_type = 0 ve bölge tablosundaki ham metin işaretleri yazılır.
#   B7  En büyük Pearson–Spearman farkı için saçılım grafiği (G7) ve 1,5 × ÇAA kutusu içindeki katsayılar (O7).
#   B9  CONFIG'te karşılığı olan değerler (kayıtsız hücre, test haftası, tatiller, ilk_n, 1 saat) CONFIG'ten okunur.
#   B10 G3'teki "en yoğun 10" listesinin D-04 hacim katmanı olmadığı başlıkta yazılır.
#   B11 Açılışta k1 sorusu cevaplanır: bir satır neyi temsil ediyor, hedef nasıl üretilecek.
#   GN-04 CONFIG sürümünün değişiklik günlüğüyle aynı olduğu A2-1'de assert edilir.
# Sürüm v1.3 (2026-12-09, CONFIG v1.2) · hesap yöntemleri ve çıktılar aynı:
#   ADIM2_YEREL sözlüğü kaldırıldı; dokuz ölçüm sabiti CONFIG'ten okunur: sekizi CONFIG["veri"]'de
#   (indirme adresleri, payment_type sütunu ve 0 kodu, store_and_fwd_flag, Zone, tutar bileşenleri, figür klasörü),
#   yarim_sent CONFIG["eda"]'da. Açılıştaki k1 cevabında "0 = talep sıfır" ifadesi "kayıtlı biniş sıfır
#   (karşılanan talep)" oldu (D-02, D-23; P10 Adım 3, B3 ile tutarlılık).

# %% [markdown]
# # Adım 2 · Veri Anlayışı (Data Understanding)
#
# **Yürüten ve sunacak grup üyesi:** Fatih Kaya · **Sözleşme sürümü:** `CONFIG v1.2`
#
# **Veri kümesi ve neden bu veri (D-26, D-91):**
# Kaynak, New York City Taxi and Limousine Commission (NYC TLC) tarafından yayımlanan sarı taksi
# yolculuk kayıtlarıdır (*Yellow Taxi Trip Records*, Ocak 2024; `yellow_tripdata_2024-01.parquet`)
# ve resmi bölge eşleme tablosudur (`taxi_zone_lookup.csv`). Bu veri, k1 görevinde istenen
# bölge × saat kırılımındaki talep tahminini kurmak ve D-26'daki iş problemini (filo operasyon
# merkezinin saat başında bir sonraki saat için bölgeleri tahmini talebe göre sıralaması)
# çözmek için seçilmiştir; yönergedeki boyut uyarısı ve D-91 gereği yalnız Ocak 2024 ayı
# indirilir.
#
# **Kapsam ve sözleşme denetimi notu:**
# Adım 2 yalnız okur ve özetler (hiçbir kaydı silmez, değiştirmez, NaN işaretlemez); bu adımda
# sözleşme aşamalarından (`ham_izgara`, `ozellikli`, `bolunmus`) hiçbiri oluşmadığı için
# `sozlesme_denetimi` çağrılmaz.
#
# **Bir satır neyi temsil ediyor? (k1 sorusu):** Ham tabloda bir satır bir taksimetre (TPEP) yolculuk
# kaydıdır; iptal ve düzeltme kayıtları ayrı satırdır (A2-9). Tahmin edilen büyüklük tabloda sütun olarak
# durmaz, biz üretiriz (D-01): (1) **neyi sayıyoruz:** D-03, D-25 ve D-104 filtrelerinden geçen biniş
# kayıtlarını (yolcu sayısını değil); (2) **hangi birimde:** TLC taksi bölgesi (PULocationID, 1–263) ×
# takvim saati (biniş zamanı saat başına yuvarlanır, D-92); (3) **kaydı olmayan hücre:** 0 = kayıtlı biniş sıfır (karşılanan talep, gerçek talep değil; D-02, D-23);
# şehir genelinde hiç kayıt olmayan saat (kesinti) NaN = veri yok (D-02, D-100). A2-4'teki keşif ızgarası
# bu tanımın filtresiz öncülüdür; hedef değildir.

# %% [markdown]
# ## [A2-1] Veri İndirme ve Yükleme
#
# Bu hücre ölçüm sabitlerini CONFIG v1.2'den okur (`CONFIG["veri"]`, `CONFIG["eda"]`; v1.2'den önce
# `ADIM2_YEREL` sözlüğündeydiler), veri dosyaları oturumda yoksa resmi TLC adresinden indirir ve ham
# kayıtları `kayitlar_ham` adıyla yükler (D-27 m.1, D-91). Bölge tablosu `bolge_tablosu_hazirla` ile doğrulanır ve türetilmiş
# yolculuk süresi `kayitlar_ham`'a eklenmeden ayrı bir `Series` olarak hesaplanır (D-11, D-16, D-25).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [A2-1] Kütüphaneler, dosya indirme ve ham veriyi yükleme
# ════════════════════════════════════════════════════════════════════════════
import os
import urllib.request

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from IPython.display import display

# Ölçüm sabitleri CONFIG v1.2'de (v1.2'den önce ADIM2_YEREL sözlüğündeydiler; değerler aynı):
# CONFIG["veri"]: veri_indirme_tabani, bolge_indirme_tabani, odeme_turu_sutunu, odeme_turu_esnek_kodu,
# magaza_bayrak_sutunu, bolge_adi_sutunu, tutar_bilesenleri, figur_klasoru · CONFIG["eda"]: yarim_sent
assert "yarim_sent" in CONFIG["eda"] and "tutar_bilesenleri" in CONFIG["veri"], \
    "Defterin [1]–[3] hücreleri CONFIG v1.2'den değil: config_denetim_v1.2'nin [1]–[3] hücrelerini koyup baştan çalıştırın (D-95)."

# Görsel klasörünü hazırla ve grafik stilini ayarla
os.makedirs(CONFIG["veri"]["figur_klasoru"], exist_ok=True)
plt.rcParams["figure.dpi"] = 120
plt.rcParams["axes.grid"] = True
plt.rcParams["grid.alpha"] = 0.3

# Veri dosyaları yoksa TLC adresinden indir, varsa yeniden indirme
veri_dosyasi = CONFIG["veri"]["dosya"]
bolge_dosyasi = CONFIG["veri"]["bolge_tablosu"]

for dosya, taban_url in [
    (veri_dosyasi, CONFIG["veri"]["veri_indirme_tabani"]),
    (bolge_dosyasi, CONFIG["veri"]["bolge_indirme_tabani"]),
]:
    if not os.path.exists(dosya):
        url = taban_url + dosya
        print(f"İndiriliyor: {url}")
        # P4'teki gibi tarayıcı kimliğiyle indir (sunucu varsayılan Python isteğini reddedebilir)
        istek = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(istek) as yanit, open(dosya, "wb") as f:
            f.write(yanit.read())
    else:
        print(f"Mevcut dosya kullanılıyor: {dosya}")

# Ham veriyi ve bölge tablosunu oku (hiçbir satır silinmez, değiştirilmez)
kayitlar_ham = pd.read_parquet(veri_dosyasi)
lookup = pd.read_csv(bolge_dosyasi)

# Sözleşme yardımcısı gerçek veride ilk kez çalışır; hata verirse mesajı olduğu gibi görünür
bolge_tablosu = bolge_tablosu_hazirla(lookup)

# Sütun adlarını CONFIG'ten oku
SUT = CONFIG["sutunlar"]

# Yolculuk süresi (dakika): kayitlar_ham'a eklenmez, ayrı Series'te tutulur
sure_dk = (
    kayitlar_ham[SUT["inis_zamani"]] - kayitlar_ham[SUT["binis_zamani"]]
) / pd.Timedelta(1, unit="min")
sure_dk.name = "sure_dk"

# Ay içi kayıtlar (D-03 aralığı: [ay_baslangic, ay_bitis)) — yalnız ölçüm için görünüm
ay_ici_maske = (
    (kayitlar_ham[SUT["binis_zamani"]] >= CONFIG["veri"]["ay_baslangic"])
    & (kayitlar_ham[SUT["binis_zamani"]] < CONFIG["veri"]["ay_bitis"])
)
kayitlar_ay_ici = kayitlar_ham[ay_ici_maske]
sure_dk_ay_ici = sure_dk[ay_ici_maske]

# Temel özet bilgileri yazdır
bellek_mb = kayitlar_ham.memory_usage(deep=True).sum() / (1024 ** 2)
print(f"\nCONFIG sürümü          : {CONFIG['CONFIG_SURUM']}")
print(f"Ham kayıt boyutu       : {kayitlar_ham.shape[0]:,} satır × {kayitlar_ham.shape[1]} sütun")
print(f"Bellek kullanımı       : {bellek_mb:.1f} MB")
print(f"Biniş zaman aralığı    : {kayitlar_ham[SUT['binis_zamani']].min()} → {kayitlar_ham[SUT['binis_zamani']].max()}")
print(f"Lookup tablosu         : {lookup.shape[0]} satır × {lookup.shape[1]} sütun")
print(f"Hazır bolge_tablosu    : {bolge_tablosu.shape[0]} bölge (1–263 doğrulandı)")

# CONFIG sürümü değişiklik günlüğünün son sürümüyle aynı olmalı (GN-04)
assert CONFIG["CONFIG_SURUM"] == DEGISIKLIK_GUNLUGU[-1]["surum"], "[GN-04] CONFIG_SURUM değişiklik günlüğünün son sürümü değil"
# Ham tablonun satır parmak izi (her satır için bir özet sayı); A2-13 Adım 2'nin tabloyu değiştirmediğini bununla doğrular
_ham_parmak_izi = pd.util.hash_pandas_object(kayitlar_ham, index=True).to_numpy()

# %% [markdown]
# ## [A2-2] Veri Sözlüğü (Data Dictionary)
#
# Bu hücre 19 ham sütunun (`CONFIG["veri"]["ham_sutunlar"]` sırasıyla), türetilmiş yolculuk
# süresinin (`sure_dk`) ve bölge tablosundaki 4 sütunun veri sözlüğünü üretir (D-27 m.2, H02).
# Kod anlamları resmi TLC sözlüğünden (*Data Dictionary – Yellow Taxi Trip Records, 18 Mart 2025*)
# alınır; veride sözlükte olmayan bir kod çıkarsa "sözlükte tanımsız" olarak işaretlenir ve
# her sütunun modele girip girmediği kara liste kuralına (D-93) göre gösterilir.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [A2-2] Veri sözlüğü: 19 ham sütun + türetilmiş sure_dk + 4 lookup sütunu
# Kaynak: Data Dictionary – Yellow Taxi Trip Records, 18 Mart 2025
# Notlar:
#  • cbd_congestion_fee 5 Ocak 2025'te başladığı için Ocak 2024 verisinde yoktur.
#  • Sözlükte "airport_fee", Ocak 2024 verisinde "Airport_fee" adıyla geçer.
#  • Sözlük veriden yeni olduğu için kod anlamları "sözlüğe göre" notuyla verilir.
# ════════════════════════════════════════════════════════════════════════════

# 18 Mart 2025 TLC sözlüğüne göre nominal kod karşılıkları
TLC_KODLARI = {
    SUT["saglayici"]: {
        1: "Creative Mobile Technologies, LLC",
        2: "Curb Mobility, LLC",
        6: "Myle Technologies Inc",
        7: "Helix",
    },
    SUT["tarife"]: {
        1: "Standard rate",
        2: "JFK",
        3: "Newark",
        4: "Nassau or Westchester",
        5: "Negotiated fare",
        6: "Group ride",
        99: "Null/unknown",
    },
    CONFIG["veri"]["magaza_bayrak_sutunu"]: {
        "Y": "store and forward trip",
        "N": "not a store and forward trip",
    },
    CONFIG["veri"]["odeme_turu_sutunu"]: {
        0: "Flex Fare trip",
        1: "Credit card",
        2: "Cash",
        3: "No charge",
        4: "Dispute",
        5: "Unknown",
        6: "Voided trip",
    },
}

# Ölçek türlerine göre ham sütun grupları (H02: nominal, aralık, oran)
NOMINAL_SUTUNLAR = [
    SUT["saglayici"],
    SUT["tarife"],
    CONFIG["veri"]["magaza_bayrak_sutunu"],
    SUT["binis_bolgesi"],
    SUT["inis_bolgesi"],
    CONFIG["veri"]["odeme_turu_sutunu"],
]
ARALIK_SUTUNLAR = [
    SUT["binis_zamani"],
    SUT["inis_zamani"],
]
ORAN_SUTUNLAR = [
    c for c in CONFIG["veri"]["ham_sutunlar"]
    if c not in NOMINAL_SUTUNLAR and c not in ARALIK_SUTUNLAR
]

# Her ham sütunun (ne ölçüyor, birim, ölçek türü) açıklamaları — TLC 18 Mart 2025 sözlüğüne göre
SOZLUK_BILGI = {
    "VendorID": (
        "Kaydı üreten TPEP sağlayıcı kodu (sözlüğe göre: 1=Creative Mobile, 2=Curb Mobility, 6=Myle, 7=Helix)",
        "kod (birimsiz)", "nominal",
    ),
    "tpep_pickup_datetime": (
        "Taksimetrenin açıldığı biniş tarih ve saati (NY yerel saati, D-92)",
        "tarih-saat", "aralık",
    ),
    "tpep_dropoff_datetime": (
        "Taksimetrenin kapandığı iniş tarih ve saati (NY yerel saati)",
        "tarih-saat", "aralık",
    ),
    "passenger_count": (
        "Araçtaki yolcu sayısı (sürücü tarafından girilen sayım)",
        "kişi", "oran",
    ),
    "trip_distance": (
        "Taksimetrenin bildirdiği yolculuk mesafesi",
        "mil", "oran",
    ),
    "RatecodeID": (
        "Yolculuk sonundaki tarife kodu (sözlüğe göre: 1=Standart, 2=JFK, 3=Newark, 4=Nassau/Westchester, 5=Pazarlık, 6=Grup, 99=Null/unknown)",
        "kod (birimsiz)", "nominal",
    ),
    "store_and_fwd_flag": (
        "Bağlantı yokken kaydın araç belleğinde tutulup sonradan gönderilme bayrağı (sözlüğe göre: Y=evet, N=hayır)",
        "ikili bayrak", "nominal",
    ),
    "PULocationID": (
        "Taksimetrenin açıldığı TLC taksi bölgesi kimliği (1–263 geçerli; 264/265 bilinmeyen/NYC dışı)",
        "bölge kodu", "nominal",
    ),
    "DOLocationID": (
        "Taksimetrenin kapandığı TLC taksi bölgesi kimliği (1–265)",
        "bölge kodu", "nominal",
    ),
    "payment_type": (
        "Ödeme yöntemi kodu (sözlüğe göre: 0=Flex Fare trip, 1=Kredi kartı, 2=Nakit, 3=Ücretsiz, 4=İtiraz, 5=Bilinmeyen, 6=İptal)",
        "kod (birimsiz)", "nominal",
    ),
    "fare_amount": (
        "Taksimetrenin zaman ve mesafeye göre hesapladığı temel ücret",
        "ABD doları ($)", "oran",
    ),
    "extra": (
        "Çeşitli ek ücretler ve sürşarjlar (yoğun saat / gece eki)",
        "ABD doları ($)", "oran",
    ),
    "mta_tax": (
        "Tarife koduna göre otomatik uygulanan MTA vergisi",
        "ABD doları ($)", "oran",
    ),
    "tip_amount": (
        "Bahşiş tutarı (sözlüğe göre kredi kartı bahşişleri otomatik girer, nakit bahşiş dahil değildir)",
        "ABD doları ($)", "oran",
    ),
    "tolls_amount": (
        "Yolculukta ödenen köprü/otoyol geçiş ücretleri toplamı",
        "ABD doları ($)", "oran",
    ),
    "improvement_surcharge": (
        "Taksimetre açılışında uygulanan iyileştirme ek ücreti",
        "ABD doları ($)", "oran",
    ),
    "total_amount": (
        "Yolcudan tahsil edilen toplam tutar (sözlüğe göre nakit bahşiş dahil değildir)",
        "ABD doları ($)", "oran",
    ),
    "congestion_surcharge": (
        "New York Eyaleti (NYS) trafik yoğunluğu ek ücreti",
        "ABD doları ($)", "oran",
    ),
    "Airport_fee": (
        "Yalnız LaGuardia ve JFK binişlerinde alınan havalimanı ücreti (sözlükte 'airport_fee', veride 'Airport_fee')",
        "ABD doları ($)", "oran",
    ),
}

# Gizli eksik eşlemelerini CONFIG["kayit_filtreleri"]["eksik_isaretleri"]'nden al
gizli_eksik_sutun = {
    SUT[anahtar]: deger
    for anahtar, deger in CONFIG["kayit_filtreleri"]["eksik_isaretleri"].items()
}
kara_set = set(kara_liste(CONFIG))

# Veride sözlükte olmayan kod var mı kontrol et
print("── Sözlükte tanımsız kod kontrolü (TLC 18 Mart 2025) ──")
for sutun, kod_sozlugu in TLC_KODLARI.items():
    benzersiz = sorted(kayitlar_ham[sutun].dropna().unique().tolist())
    tanimsiz = [v for v in benzersiz if v not in kod_sozlugu]
    durum = "tümü sözlükte tanımlı" if not tanimsiz else f"SÖZLÜKTE TANIMSIZ: {tanimsiz}"
    print(f"  {sutun:<20}: gözlenen={benzersiz} → {durum}")

# Ham sütunlar sözlüğü tablosunu oluştur
sozluk_satirlari = []
for sutun in CONFIG["veri"]["ham_sutunlar"]:
    seri = kayitlar_ham[sutun]
    aciklama, birim, olcek = SOZLUK_BILGI[sutun]
    nan_sayisi = int(seri.isna().sum())

    # Eksik işaretleme açıklaması (koddan gerçek sayılarla)
    parcalar = []
    if nan_sayisi > 0:
        parcalar.append(f"Boş/NaN ({nan_sayisi:,})")
    if sutun in gizli_eksik_sutun:
        isaret = gizli_eksik_sutun[sutun]
        gizli_sayi = int((seri == isaret).sum())
        etiket = "gizli eksik" if isaret == 0 else "yer tutucu"
        parcalar.append(f"{isaret} = {etiket} ({gizli_sayi:,}, D-20)")
    # Nöbetçi kodlar (B6): 264/265 bölge kodları ve payment_type = 0
    if sutun in (SUT["binis_bolgesi"], SUT["inis_bolgesi"]):  # TLC: 264 bilinmeyen, 265 NYC dışı (D-03)
        dis = list(CONFIG["izgara"]["dislanan_bolgeler"])
        parcalar.append(f"{dis} = bilinmeyen / NYC dışı ({int(seri.isin(dis).sum()):,}, D-03)")
    if sutun == CONFIG["veri"]["odeme_turu_sutunu"]:
        k0 = CONFIG["veri"]["odeme_turu_esnek_kodu"]
        parcalar.append(f"{k0} = Flex Fare ({int((seri == k0).sum()):,}); boş blokla örtüşmesi A2-8'de ölçülür (D-20)")
    if nan_sayisi == 0 and parcalar:
        parcalar.insert(0, "Boş/NaN yok")
    eksik_metin = " · ".join(parcalar) if parcalar else "Boş/NaN yok (0)"

    # Modele girme durumu (D-93)
    if sutun in kara_set:
        model_durum = "Hayır (kara liste, D-93)"
    else:
        model_durum = "Hedef/anahtar kurar; ham hâli girmez (D-01, D-93)"

    # Veriden gelen benzersiz değerler ya da aralık
    if olcek == "nominal":
        n_tekil = int(seri.nunique(dropna=True))
        if n_tekil <= 10:
            degerler = sorted(seri.dropna().unique().tolist())
            aralik_metin = f"{n_tekil} değer: {degerler}"
        else:
            aralik_metin = f"{n_tekil} benzersiz kod ({int(seri.min())}–{int(seri.max())})"
    elif olcek == "aralık":
        aralik_metin = f"{seri.min()} … {seri.max()}"
    else:
        aralik_metin = f"[{seri.min():.2f}, {seri.max():.2f}]"

    sozluk_satirlari.append({
        "sutun": sutun,
        "ne_olcuyor": aciklama,
        "birim": birim,
        "olcek_turu": olcek,
        "eksik_isareti": eksik_metin,
        "modele_girer_mi": model_durum,
        "verideki_deger_araligi": aralik_metin,
    })

# Türetilmiş süre sütununu ayrı satırda ekle ("türetilmiş" notuyla)
sozluk_satirlari.append({
    "sutun": "sure_dk (türetilmiş)",
    "ne_olcuyor": "Yolculuk süresi = iniş − biniş (kayitlar_ham'a eklenmez, ayrı Series)",
    "birim": "dakika",
    "olcek_turu": "oran",
    "eksik_isareti": f"Boş/NaN ({int(sure_dk.isna().sum())}); ≤ 0 dk geçersiz aday (D-25)",
    "modele_girer_mi": "Hayır (türetilmiş; iniş olay sonrası alan, D-93)",
    "verideki_deger_araligi": f"[{sure_dk.min():.2f}, {sure_dk.max():.2f}]",
})

veri_sozlugu_df = pd.DataFrame(sozluk_satirlari)
print("\n── 1. Veri Sözlüğü (19 Ham Sütun + Türetilmiş sure_dk) ──")
with pd.option_context("display.max_colwidth", None):
    display(veri_sozlugu_df.set_index("sutun"))

# Bölge tablosunun (taxi_zone_lookup.csv) dört sütunu için ikinci sözlük
lookup_bilgi = {
    "LocationID": ("TLC taksi bölgesi tekil kimlik numarası (1–263 geçerli; 264–265 dışlanan)", "bölge kodu", "nominal"),
    "Borough": ("Bölgenin bağlı olduğu New York ilçesi (Manhattan, Queens vb.)", "ilçe adı", "nominal"),
    "Zone": ("Taksi bölgesinin mahalle/alan adı (görsellerde kullanılır)", "bölge adı", "nominal"),
    "service_zone": ("TLC hizmet sınıfı (Yellow Zone, Boro Zone, Airports, EWR)", "hizmet sınıfı", "nominal"),
}
# Ham metin işaretleri (B6): pandas "N/A" gibi metinleri okurken NaN'a çevirir; dosyadaki asıl yazımı görmek için
# tablo bir kez de metin olarak okunur ve dışlanan bölgelerin (264/265) satırlarındaki değerler gösterilir.
lookup_metin = pd.read_csv(bolge_dosyasi, keep_default_na=False, dtype=str)
lookup_id_sutunu = [k for k, v in CONFIG["veri"]["bolge_tablosu_sutunlari"].items() if v == "bolge"][0]
dis_kimlik = [str(b) for b in CONFIG["izgara"]["dislanan_bolgeler"]]
dis_satirlar = lookup_metin[lookup_metin[lookup_id_sutunu].isin(dis_kimlik)].set_index(lookup_id_sutunu)

lookup_sozluk_satirlari = []
for sutun in lookup.columns:
    aciklama, birim, olcek = lookup_bilgi.get(sutun, ("sözlükte tanımsız", "—", "nominal"))
    nan_s = int(lookup[sutun].isna().sum())
    ham_isaret = "" if sutun == lookup_id_sutunu else f" · 264/265 satırlarındaki ham metin: {dis_satirlar[sutun].to_dict()}"
    n_tekil = int(lookup[sutun].nunique(dropna=True))
    ornek_ozet = (
        f"{n_tekil} değer: {sorted(lookup[sutun].dropna().unique().tolist())}"
        if n_tekil <= 10
        else f"{n_tekil} benzersiz değer"
    )
    lookup_sozluk_satirlari.append({
        "sutun": sutun,
        "ne_olcuyor": aciklama,
        "birim": birim,
        "olcek_turu": olcek,
        "eksik_isareti": f"Boş/NaN ({nan_s}){ham_isaret}",
        "verideki_deger_araligi": ornek_ozet,
    })

lookup_sozlugu_df = pd.DataFrame(lookup_sozluk_satirlari)
print("\n── 2. Bölge Tablosu Sözlüğü (taxi_zone_lookup.csv) ──")
with pd.option_context("display.max_colwidth", None):
    display(lookup_sozlugu_df.set_index("sutun"))

# %% [markdown]
# ## [A2-3] Özet İstatistikler, Beş Sayı Özeti ve 1,5 × ÇAA Aykırı Taraması
#
# Bu hücre özet istatistikleri ölçek türüne göre ayırır: aralık/oran sütunları ile `sure_dk` için
# sayı, ortalama, standart sapma ($n - 1$), beş sayı özeti (Min, Q1, Medyan, Q3, Maks) ve
# `CONFIG["eda"]["caa_katsayisi"]` (1,5 × ÇAA) sınır dışı taraması yapılır (D-27 m.4, H02). Nominal
# kod sütunlarının ortalaması alınmaz, sıklık tabloları verilir; aykırı görülen hiçbir kayıt
# silinmez (D-19).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [A2-3] Ölçek türüne göre özet istatistikler, beş sayı özeti ve 1,5 × ÇAA taraması
# Kapsam: bütün ham kayıtlar (kayitlar_ham ve sure_dk); hiçbir kayıt silinmez (D-19).
# ════════════════════════════════════════════════════════════════════════════

# 1) Oran sütunları + türetilmiş sure_dk için sayısal özet ve 1,5 × ÇAA taraması
caa_k = CONFIG["eda"]["caa_katsayisi"]
sayisal_seriler = {c: kayitlar_ham[c] for c in ORAN_SUTUNLAR}
sayisal_seriler["sure_dk"] = sure_dk

ozet_satirlari = []
caa_satirlari = []

for ad, seri in sayisal_seriler.items():
    temiz_seri = seri.dropna()
    n = int(len(temiz_seri))
    q1 = float(temiz_seri.quantile(0.25))
    medyan = float(temiz_seri.quantile(0.50))
    q3 = float(temiz_seri.quantile(0.75))
    caa = q3 - q1
    alt_sinir = q1 - caa_k * caa
    ust_sinir = q3 + caa_k * caa

    alt_disi = int((temiz_seri < alt_sinir).sum())
    ust_disi = int((temiz_seri > ust_sinir).sum())
    toplam_disi = alt_disi + ust_disi

    ozet_satirlari.append({
        "sutun": ad,
        "sayi": n,
        "ortalama": round(float(temiz_seri.mean()), 2),
        "std": round(float(temiz_seri.std(ddof=1)), 2),
        "Min": round(float(temiz_seri.min()), 2),
        "Q1": round(q1, 2),
        "Medyan": round(medyan, 2),
        "Q3": round(q3, 2),
        "Maks": round(float(temiz_seri.max()), 2),
    })

    caa_satirlari.append({
        "sutun": ad,
        "Q1": round(q1, 2),
        "Q3": round(q3, 2),
        "CAA": round(caa, 2),
        "alt_sinir": round(alt_sinir, 2),
        "ust_sinir": round(ust_sinir, 2),
        "alt_disi": alt_disi,
        "ust_disi": ust_disi,
        "toplam_disi": toplam_disi,
        "disi_oran_%": round(100.0 * toplam_disi / n, 2),
        "not": "ÇAA = 0: moddan farklı her değer işaretlenir" if caa == 0 else "",
    })

sayisal_ozet_df = pd.DataFrame(ozet_satirlari)
caa_tarama_df = pd.DataFrame(caa_satirlari)

print("── Oran Sütunları ve sure_dk: Özet İstatistikler ve Beş Sayı Özeti ──")
display(sayisal_ozet_df.set_index("sutun"))

print(f"\n── {caa_k} × ÇAA Aykırı Değer Taraması (Hiçbir kayıt silinmez, D-19) ──")
display(caa_tarama_df.set_index("sutun"))
print(
    "Not: ÇAA = 0 olan sütunlarda değerlerin çoğu tek bir değerde (ör. sabit ücret) toplanır; 1,5 × ÇAA kuralı "
    "bu sütunlarda moddan farklı her değeri 'aykırı' sayar, bu yüzden oranları ayrıca yorumlanmalıdır (H02, O10)."
)

# 2) Aralık (zaman damgası) sütunları için beş sayı özeti (ortalama/std yerine zaman çeyrekleri)
zaman_ozet = []
for ad in ARALIK_SUTUNLAR:
    s_t = kayitlar_ham[ad].dropna()
    zaman_ozet.append({
        "sutun": ad,
        "sayi": int(len(s_t)),
        "Min": s_t.min(),
        "Q1": s_t.quantile(0.25),
        "Medyan": s_t.quantile(0.50),
        "Q3": s_t.quantile(0.75),
        "Maks": s_t.max(),
    })
print("\n── Aralık (Tarih-Saat) Sütunları: Beş Sayı Özeti ──")
print(pd.DataFrame(zaman_ozet).to_string(index=False))

# 3) Nominal kod sütunları: ortalama alınmaz, sıklık tablosu verilir (H02)
print("\n── Nominal Kod Sütunları: Sıklık Tabloları (Ortalama alınmaz, H02) ──")
bolge_id_lookup = [
    k for k, v in CONFIG["veri"]["bolge_tablosu_sutunlari"].items() if v == "bolge"
][0]
bolge_ad_haritasi = lookup.set_index(bolge_id_lookup)[CONFIG["veri"]["bolge_adi_sutunu"]].to_dict()

for sutun in NOMINAL_SUTUNLAR:
    siklik = kayitlar_ham[sutun].value_counts(dropna=False)
    oran = (siklik / len(kayitlar_ham) * 100).round(3)
    tablo = pd.DataFrame({"sayi": siklik, "oran_%": oran})

    if sutun in TLC_KODLARI:
        tablo["sozluk_anlami"] = [
            "Boş/NaN" if pd.isna(k) else TLC_KODLARI[sutun].get(k, "sözlükte tanımsız")
            for k in tablo.index
        ]
        print(f"\n[{sutun}] (benzersiz: {kayitlar_ham[sutun].nunique(dropna=True)})")
        print(tablo.to_string())
    else:
        # PULocationID ve DOLocationID çok kategorilidir: ilk 10 bölgeyi adlarıyla göster
        tablo["bolge_adi"] = [bolge_ad_haritasi.get(k, "sözlükte tanımsız") for k in tablo.index]
        print(f"\n[{sutun}] (benzersiz: {kayitlar_ham[sutun].nunique(dropna=True)}, ilk 10 bölge)")
        print(tablo.head(10).to_string())

# %% [markdown]
# ## [A2-4] Keşif Izgarası ve Zaman Görselleri (G1 ve G2)
#
# Bu hücre profil kartındaki tam ızgara tanımıyla (ay içi biniş ve 1–263 biniş bölgeleri; başka
# filtre yok) saatlik biniş sayılarını özetler ve G1 (1–31 Ocak saatlik şehir geneli biniş,
# test haftası gölgeli, tatiller işaretli) ile G2 (haftanın günü × saat ısı haritası) grafiklerini
# üretir (D-27 m.3, D-92, D-93). Bu ızgaranın adı `kesif_izgarasi`dır ve hedef değildir: resmî hedef `y`
# Adım 3'te bütün kayıt filtrelerinden sonra temiz kayıtlardan kurulur.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [A2-4] Keşif amaçlı tam ızgara (ay içi + PU 1–263) · Görseller G1 ve G2
# ════════════════════════════════════════════════════════════════════════════
ilk_b, son_b = CONFIG["izgara"]["bolge_araligi"]
kova = CONFIG["veri"]["saat_kovasi"]
bolge_listesi = izgara_bolgeleri(CONFIG)
saat_listesi = izgara_saatleri(CONFIG)

# Profil kartı tam ızgara tanımı: ay içi + biniş bölgesi 1–263 (başka filtre yok)
ay_ici_1_263 = kayitlar_ay_ici[kayitlar_ay_ici[SUT["binis_bolgesi"]].between(ilk_b, son_b)]
binis_saati = ay_ici_1_263[SUT["binis_zamani"]].dt.floor(kova)

# Bölge × saat tam ızgarası (263 × 744 = 195.672 hücre; kayıtsız hücre = 0)
sayim_eda = ay_ici_1_263.groupby([ay_ici_1_263[SUT["binis_bolgesi"]], binis_saati]).size()
tam_indeks = pd.MultiIndex.from_product([bolge_listesi, saat_listesi], names=[SUT["bolge"], SUT["zaman"]])
kesif_izgarasi = (
    sayim_eda.reindex(tam_indeks, fill_value=CONFIG["izgara"]["kayitsiz_hucre"])
    .rename("ham_binis")
    .reset_index()
)
# Keşif ızgarası filtresizdir, hedef değildir (B1): kayıt kaybetmediğini ve hedef adını taşımadığını doğrula
assert int(kesif_izgarasi["ham_binis"].sum()) == len(ay_ici_1_263), "Keşif ızgarası kayıt kaybetti"
assert SUT["hedef"] not in kesif_izgarasi.columns, "Keşif ızgarası hedef adını taşımaz: filtresizdir (D-01, D-25)"

# Şehir geneli saatlik toplam (744 saat)
sehir_saatlik = (
    kesif_izgarasi.groupby(SUT["zaman"])["ham_binis"]
    .sum()
    .reindex(saat_listesi, fill_value=CONFIG["izgara"]["kayitsiz_hucre"])
)

# ── G1: Saatlik şehir geneli biniş sayısı (1–31 Ocak) ──────────────────────
fig, ax = plt.subplots(figsize=(14, 4.8))
ax.plot(sehir_saatlik.index, sehir_saatlik.values, linewidth=1.2, color="#1f4e79", label="Saatlik biniş (1–263 bölge)")

# Test haftasını gölgele (D-05, D-93)
test_bas, test_bit = CONFIG["bolme"]["test"]
ax.axvspan(test_bas, test_bit + sure(1), color="#d9534f", alpha=0.14,
           label=f"Test haftası ({test_bas.day}–{test_bit.day} Oca, D-05)")

# Tatil günlerini işaretle (D-10)
tatil_metni = " ve ".join(str(g.day) for g in CONFIG["takvim"]["tatil_gunleri"])
for i, tatil_gunu in enumerate(CONFIG["takvim"]["tatil_gunleri"]):
    etiket = f"Resmî tatil ({tatil_metni} Oca, D-10)" if i == 0 else None
    ax.axvspan(tatil_gunu, tatil_gunu + pd.Timedelta(days=1), color="#f0ad4e", alpha=0.22, label=etiket)
    ax.axvline(tatil_gunu, color="#d58512", linestyle="--", linewidth=0.9)

ax.set_title("G1 · Saatlik Şehir Geneli Biniş Sayısı (Ocak 2024 · 1–263 Bölge · Ön Filtresiz Keşif)")
ax.set_xlabel("Tarih (New York yerel saati, saat başına yuvarlanmış)")
ax.set_ylabel("Biniş sayısı (yolculuk / saat)")
ax.set_xlim(saat_listesi[0], saat_listesi[-1])  # eksen yalnız 1–31 Ocak (ayın ilk ve son saati)
ax.xaxis.set_major_locator(mdates.DayLocator(bymonthday=range(1, 32, 2)))  # 1, 3, …, 31 Ocak
ax.xaxis.set_major_formatter(mdates.DateFormatter("%d Oca"))
plt.xticks(rotation=45)
ax.legend(loc="upper left")
plt.tight_layout()
fig.savefig(os.path.join(CONFIG["veri"]["figur_klasoru"], "G1_saatlik_binis.png"), dpi=150, bbox_inches="tight")
plt.show()

# ── G2: Haftanın günü × günün saati ortalama saatlik biniş ısı haritası ────
gun_adlari = ["Pzt", "Sal", "Çar", "Per", "Cum", "Cmt", "Paz"]
isi_df = pd.DataFrame({
    "gun": sehir_saatlik.index.dayofweek,
    "saat": sehir_saatlik.index.hour,
    "binis": sehir_saatlik.values,
})
isi_pivot = isi_df.pivot_table(index="gun", columns="saat", values="binis", aggfunc="mean")
isi_pivot.index = [gun_adlari[g] for g in isi_pivot.index]

fig, ax = plt.subplots(figsize=(14, 4.8))
sns.heatmap(
    isi_pivot,
    cmap="YlOrRd",
    linewidths=0.3,
    cbar_kws={"label": "Ortalama biniş (yolculuk / saat)"},
    ax=ax,
)
ax.set_title("G2 · Haftanın Günü × Günün Saati Ortalama Şehir Geneli Biniş (Ocak 2024 · Ön Filtresiz Keşif)")
ax.set_xlabel("Günün saati (0–23, New York yerel saati)")
ax.set_ylabel("Haftanın günü")
plt.tight_layout()
fig.savefig(os.path.join(CONFIG["veri"]["figur_klasoru"], "G2_gun_saat_isi_haritasi.png"), dpi=150, bbox_inches="tight")
plt.show()

# %% [markdown]
# ## [A2-5] Bölge Yoğunlaşması (G3) ve Tam Izgara Dağılımı (G6)
#
# Bu hücre bölge bazında aylık biniş yoğunlaşmasını (kümülatif pay eğrisi, en yoğun 10 bölge
# adlarıyla ve ilçe bazında paylar — G3) ile `263 × 744` tam ızgaradaki sıfırlar dahil ham
# sayım dağılımını (G6) çizer (D-27 m.3, D-02, D-04). Bütün sayımlar ön filtresiz keşif
# ızgarası üzerindendir; resmî hedef Adım 3'te kurulur.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [A2-5] Görsel G3 (Bölge yoğunlaşması) ve Görsel G6 (Tam ızgara dağılımı)
# ════════════════════════════════════════════════════════════════════════════
bolge_toplam = (
    kesif_izgarasi.groupby(SUT["bolge"])["ham_binis"]
    .sum()
    .sort_values(ascending=False)
)
toplam_binis = bolge_toplam.sum()
kumulatif_pay = bolge_toplam.cumsum() / toplam_binis * 100.0

# İlk 10 bölgeyi adları ve ilçeleriyle hazırla (bölge adları lookup'tan, ilçe bolge_tablosu'ndan)
ilce_haritasi = bolge_tablosu.set_index(SUT["bolge"])[SUT["ilce"]].to_dict()
ilk_n = CONFIG["hacim"]["ilk_n"]
ilk_n_seri = bolge_toplam.head(ilk_n)
ilk_n_pay = float(ilk_n_seri.sum() / toplam_binis * 100.0)
ilk_n_etiket = [
    f"{b} · {bolge_ad_haritasi.get(b, 'Tanımsız')} ({ilce_haritasi.get(b, '?')})"
    for b in ilk_n_seri.index
]

# İlçe bazında biniş payı (ilçe bolge_tablosu'ndan)
ilce_binis = (
    kesif_izgarasi.merge(bolge_tablosu[[SUT["bolge"], SUT["ilce"]]], on=SUT["bolge"], how="left")
    .groupby(SUT["ilce"])["ham_binis"]
    .sum()
    .sort_values(ascending=True)
)
ilce_pay = ilce_binis / toplam_binis * 100.0

# ── G3: Üç panelli bölge yoğunlaşma grafiği ────────────────────────────────
fig = plt.figure(figsize=(15, 9))
gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.1])

# Panel 1: Kümülatif pay eğrisi
ax1 = fig.add_subplot(gs[0, 0])
x_sira = np.arange(1, len(kumulatif_pay) + 1)
ax1.plot(x_sira, kumulatif_pay.values, color="#1f4e79", linewidth=2)
ax1.axvline(ilk_n, color="#d9534f", linestyle="--", linewidth=1.2)
ax1.axhline(ilk_n_pay, color="#d9534f", linestyle="--", linewidth=1.2)
ax1.scatter([ilk_n], [ilk_n_pay], color="#d9534f", zorder=5)
ax1.annotate(
    f"İlk {ilk_n} bölge: %{ilk_n_pay:.1f}",
    xy=(ilk_n, ilk_n_pay),
    xytext=(ilk_n + 25, ilk_n_pay - 12),
    arrowprops={"arrowstyle": "->", "color": "#d9534f"},
    fontsize=9,
)
ax1.set_title("Bölgelere Göre Kümülatif Biniş Payı (263 Bölge)")
ax1.set_xlabel("Bölge sırası (en yoğundan en seyreğe)")
ax1.set_ylabel("Kümülatif biniş payı (%)")
ax1.set_ylim(0, 105)

# Panel 2: İlçeye göre biniş payı
ax2 = fig.add_subplot(gs[0, 1])
barlar = ax2.barh(ilce_pay.index, ilce_pay.values, color="#2e8b57")
for bar, p in zip(barlar, ilce_pay.values):
    ax2.text(p + max(ilce_pay.values) * 0.015, bar.get_y() + bar.get_height() / 2, f"%{p:.2f}", va="center", fontsize=9)
ax2.set_title("İlçeye Göre Aylık Biniş Payı (bolge_tablosu)")
ax2.set_xlabel("Biniş payı (%)")
ax2.set_ylabel("İlçe (Borough)")
ax2.set_xlim(0, max(ilce_pay.values) * 1.15)

# Panel 3: En yoğun ilk 10 bölge (adlarıyla)
ax3 = fig.add_subplot(gs[1, :])
ax3.barh(ilk_n_etiket[::-1], ilk_n_seri.values[::-1], color="#3b7ddd")
for y_i, deger in enumerate(ilk_n_seri.values[::-1]):
    ax3.text(deger + max(ilk_n_seri.values) * 0.012, y_i, f"{int(deger):,} (%{deger / toplam_binis * 100:.1f})", va="center", fontsize=9)
olc_bas, olc_bit = CONFIG["hacim"]["olcum_penceresi"]
ax3.set_title(f"En Yoğun İlk {ilk_n} Taksi Bölgesi · TÜM AY, betimsel (D-04 hacim katmanı değildir: "
              f"o {olc_bas.day}–{olc_bit.day} Oca ortalamasıyla belirlenir)")
ax3.set_xlabel("Aylık biniş sayısı (yolculuk / ay)")
ax3.set_ylabel("Taksi bölgesi (ID · Ad · İlçe)")
ax3.set_xlim(0, max(ilk_n_seri.values) * 1.18)

fig.suptitle("G3 · Bölge Yoğunlaşması ve İlçe Dağılımı (Ocak 2024 · Ön Filtresiz Keşif)", fontsize=13, y=1.01)
plt.tight_layout()
fig.savefig(os.path.join(CONFIG["veri"]["figur_klasoru"], "G3_bolge_yogunlasma.png"), dpi=150, bbox_inches="tight")
plt.show()

# ── G6: 1–263 bölge × 744 saat tam ızgara ham sayım dağılımı ───────────────
hucre_deger = kesif_izgarasi["ham_binis"]
sifir_orani = float((hucre_deger == 0).mean() * 100.0)
pozitif_hucre = hucre_deger[hucre_deger > 0]

fig, axes = plt.subplots(1, 2, figsize=(14, 4.5))

# Sol: tüm 195.672 hücre (sıfırlar dahil, log y-ekseni)
axes[0].hist(hucre_deger, bins=50, color="#1f4e79", edgecolor="white")
axes[0].set_yscale("log")
axes[0].set_title(f"Tüm Hücreler (n={len(hucre_deger):,}; sıfır oranı %{sifir_orani:.1f})")
axes[0].set_xlabel("Saatlik biniş sayısı (yolculuk / bölge-saat)")
axes[0].set_ylabel("Hücre sayısı (log ölçek)")

# Sağ: yalnız biniş > 0 hücreler (sağa çarpıklık)
axes[1].hist(pozitif_hucre, bins=50, color="#d97706", edgecolor="white")
axes[1].set_yscale("log")
axes[1].axvline(pozitif_hucre.median(), color="#111111", linestyle="--", label=f"Medyan = {pozitif_hucre.median():.0f}")
axes[1].axvline(pozitif_hucre.mean(), color="#d9534f", linestyle=":", label=f"Ortalama = {pozitif_hucre.mean():.1f}")
axes[1].set_title(f"Yalnız Biniş > 0 Hücreler (n={len(pozitif_hucre):,})")
axes[1].set_xlabel("Saatlik biniş sayısı (yolculuk / bölge-saat)")
axes[1].set_ylabel("Hücre sayısı (log ölçek)")
axes[1].legend()

fig.suptitle("G6 · 1–263 Bölge × 744 Saat Tam Izgara Ham Sayım Dağılımı (Ön Filtresiz Keşif)", fontsize=12)
plt.tight_layout()
fig.savefig(os.path.join(CONFIG["veri"]["figur_klasoru"], "G6_tam_izgara_dagilim.png"), dpi=150, bbox_inches="tight")
plt.show()

# %% [markdown]
# ## [A2-6] Kutu Grafikleri ve 1,5 × ÇAA Sınırları (G4)
#
# Bu hücre oran ölçeğindeki 11 ham sütun ve türetilmiş `sure_dk` için kutu grafiklerini
# (`boxplot`) `1,5 × ÇAA` sınır çizgileriyle birlikte çizer (D-27 m.3–4, D-19). Negatif değerler
# ile çok büyük uç değerler bir arada bulunduğundan dikey eksende simetrik logaritmik ölçek
# (`symlog`) kullanılır; hiçbir gözlem gizlenmez ya da silinmez.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [A2-6] Görsel G4: Oran sütunları ve sure_dk kutu grafikleri (1,5 × ÇAA ile)
# ════════════════════════════════════════════════════════════════════════════
birim_haritasi = {k: v[1] for k, v in SOZLUK_BILGI.items()}
birim_haritasi["sure_dk"] = "dakika"

sutun_listesi = list(sayisal_seriler.keys())  # 11 oran sütunu + sure_dk = 12 grafik
caa_indeksli = caa_tarama_df.set_index("sutun")

fig, axes = plt.subplots(3, 4, figsize=(16, 10))
axes = axes.ravel()

for ax, ad in zip(axes, sutun_listesi):
    degerler = sayisal_seriler[ad].dropna().to_numpy()
    alt_s = caa_indeksli.loc[ad, "alt_sinir"]
    ust_s = caa_indeksli.loc[ad, "ust_sinir"]
    oran_disi = caa_indeksli.loc[ad, "disi_oran_%"]
    caa_sifir = " · ÇAA = 0" if caa_indeksli.loc[ad, "CAA"] == 0 else ""

    # Bıyıklar da CONFIG'teki katsayıyla (1,5 × ÇAA) çizilir; kırmızı çizgilerle aynı sınır
    ax.boxplot(degerler, whis=caa_k, flierprops={"marker": ".", "markersize": 2, "alpha": 0.25})
    ax.axhline(alt_s, color="#d9534f", linestyle="--", linewidth=1.0, label="Alt/Üst 1,5×ÇAA")
    ax.axhline(ust_s, color="#d9534f", linestyle="--", linewidth=1.0)
    ax.set_yscale("symlog", linthresh=1.0)
    ax.set_title(f"{ad}\n(sınır dışı: %{oran_disi:.1f}{caa_sifir})", fontsize=9.5)
    ax.set_ylabel(birim_haritasi.get(ad, "değer"), fontsize=8.5)
    ax.set_xticks([])

fig.suptitle(
    f"G4 · Oran Sütunları ve sure_dk Kutu Grafikleri ({caa_k} × ÇAA Sınırları · symlog Eksen · D-19)",
    fontsize=12.5,
)
plt.tight_layout()
fig.savefig(os.path.join(CONFIG["veri"]["figur_klasoru"], "G4_kutu_grafikleri.png"), dpi=150, bbox_inches="tight")
plt.show()

# %% [markdown]
# ## [A2-7] Korelasyon Analizi (Spearman ve Pearson) ve Isı Haritası (G5)
#
# Bu hücre aralık/oran sayısal sütunları ile `sure_dk` arasında hem Spearman (monoton ilişki,
# D-27 m.5) hem Pearson (doğrusal ilişki, `CONFIG["eda"]["korelasyon_turleri"]`) korelasyon
# matrislerini hesaplar ve mutlak değeri `CONFIG["eda"]["korelasyon_esigi"]` (0,95) ya da üstü
# çiftleri listeler (D-96, H02). Bu ham sütunlar kara listede olduğundan (D-93) sonuçlar yalnız
# veri anlayışı içindir; model özniteliklerinin korelasyonu Adım 5'te incelenir. İki ölçünün en çok
# ayrıştığı çift için saçılım grafiği (G7) ve 1,5 × ÇAA sınırları içindeki katsayılar da verilir
# (H02 · O7: "fark büyükse saçılıma bak"). Mekanizma: fare_amount, total_amount'un bir bileşenidir
# (aralarındaki yüksek korelasyon tanım gereğidir); ücret taksimetrede mesafe ve süreden hesaplanır.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [A2-7] Spearman ve Pearson korelasyon matrisleri · Görsel G5
# ════════════════════════════════════════════════════════════════════════════
kor_df = pd.DataFrame(sayisal_seriler)
esik = CONFIG["eda"]["korelasyon_esigi"]
turler = CONFIG["eda"]["korelasyon_turleri"]

kor_matrisleri = {}
for tur in turler:
    kor_matrisleri[tur] = kor_df.corr(method=tur)

# Eşiği (|r| >= 0,95) aşan benzersiz çiftleri listele
yuksek_ciftler = []
sutunlar_kor = list(kor_df.columns)
for i in range(len(sutunlar_kor)):
    for j in range(i + 1, len(sutunlar_kor)):
        c1, c2 = sutunlar_kor[i], sutunlar_kor[j]
        for tur in turler:
            r_deger = float(kor_matrisleri[tur].loc[c1, c2])
            if abs(r_deger) >= esik:
                yuksek_ciftler.append({
                    "tur": tur,
                    "sutun_1": c1,
                    "sutun_2": c2,
                    "korelasyon": round(r_deger, 4),
                })

print(f"── |r| ≥ {esik} Olan Sütun Çiftleri (Bilgi amaçlı; ham sütunlar kara listededir, D-93) ──")
if yuksek_ciftler:
    print(pd.DataFrame(yuksek_ciftler).to_string(index=False))
else:
    print("Eşiği aşan çift bulunmadı.")

# H02 (O7): Spearman ile Pearson arasındaki farkın en büyük olduğu ilk 5 çift
fark_satirlari = []
for i in range(len(sutunlar_kor)):
    for j in range(i + 1, len(sutunlar_kor)):
        c1, c2 = sutunlar_kor[i], sutunlar_kor[j]
        r_p = float(kor_matrisleri["pearson"].loc[c1, c2])
        r_s = float(kor_matrisleri["spearman"].loc[c1, c2])
        fark_satirlari.append({
            "sutun_1": c1,
            "sutun_2": c2,
            "pearson": round(r_p, 4),
            "spearman": round(r_s, 4),
            "mutlak_fark": round(abs(r_s - r_p), 4),
        })
fark_df = pd.DataFrame(fark_satirlari).sort_values("mutlak_fark", ascending=False)
print("\n── Spearman ve Pearson Farkının En Büyük Olduğu İlk 5 Çift (H02 · O7) ──")
print(fark_df.head(5).to_string(index=False))

# ── G5: Spearman korelasyon ısı haritası ───────────────────────────────────
fig, ax = plt.subplots(figsize=(11, 8.5))
sns.heatmap(
    kor_matrisleri["spearman"],
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    vmin=-1,
    vmax=1,
    center=0,
    linewidths=0.4,
    cbar_kws={"label": "Spearman korelasyon katsayısı (ρ)"},
    ax=ax,
)
ax.set_title("G5 · Spearman Korelasyon Isı Haritası (Oran Sütunları ve sure_dk · D-27, D-93)")
ax.set_xlabel("Öznitelik (birimsiz korelasyon)")
ax.set_ylabel("Öznitelik (birimsiz korelasyon)")
plt.tight_layout()
fig.savefig(os.path.join(CONFIG["veri"]["figur_klasoru"], "G5_spearman_korelasyon.png"), dpi=150, bbox_inches="tight")
plt.show()

# ── G7 (B7, H02 · O7 "fark büyükse saçılıma bak"): Pearson–Spearman farkı en büyük çift ─────
# ÇAA = 0 olan sütunlarda kutu tek bir değerdir; bu yüzden iki sütunun da ÇAA'sı > 0 olan çiftlere bakılır
caa_pozitif = (fark_df["sutun_1"].map(caa_indeksli["CAA"]).gt(0)
               & fark_df["sutun_2"].map(caa_indeksli["CAA"]).gt(0))
c1, c2 = fark_df[caa_pozitif].iloc[0][["sutun_1", "sutun_2"]]
xy = kor_df[[c1, c2]].dropna()
kutu_ici = (xy[c1].between(caa_indeksli.loc[c1, "alt_sinir"], caa_indeksli.loc[c1, "ust_sinir"])
            & xy[c2].between(caa_indeksli.loc[c2, "alt_sinir"], caa_indeksli.loc[c2, "ust_sinir"]))
ic = xy[kutu_ici]
r_ic = {m: ic[c1].corr(ic[c2], method=m) for m in turler}
print(f"\n── G7 · {c1} – {c2}: {caa_k} × ÇAA sınırları içinde n={len(ic):,} (tüm değerlerin %{100 * len(ic) / len(xy):.1f}) ──")
for m, r in r_ic.items():
    print(f"  {m:<9}: tüm değerler {kor_matrisleri[m].loc[c1, c2]:.3f} → sınırlar içi {r:.3f}")

fig, axes = plt.subplots(1, 2, figsize=(13, 4.5))
for ax, d, baslik in [(axes[0], xy, "Tüm değerler"), (axes[1], ic, f"{caa_k} × ÇAA sınırları içi")]:
    ax.plot(d[c1], d[c2], ",", alpha=0.2, rasterized=True)
    ax.set_title(f"{baslik} (n={len(d):,})")
    ax.set_xlabel(f"{c1} ({birim_haritasi.get(c1, 'değer')})")
    ax.set_ylabel(f"{c2} ({birim_haritasi.get(c2, 'değer')})")
fig.suptitle(f"G7 · {c1} – {c2} Saçılımı (tüm değerlerde Pearson {kor_matrisleri['pearson'].loc[c1, c2]:.2f} · "
             f"Spearman {kor_matrisleri['spearman'].loc[c1, c2]:.2f})")
plt.tight_layout()
fig.savefig(os.path.join(CONFIG["veri"]["figur_klasoru"], "G7_pearson_spearman_sacilim.png"), dpi=150, bbox_inches="tight")
plt.show()

# %% [markdown]
# ## [A2-8] Eksik Değer Envanteri ve D-20 Örtüşme Ölçümleri
#
# Bu hücre boş (`NaN`), gizli sıfır ve nöbetçi değer kılıklarındaki eksiklikleri veriden
# ölçerek envanter tablosunu üretir (D-20, D-24 m.3, D-27 m.6). Eksik satırların beş sütunda
# birebir aynı satırlar olup olmadığı, `payment_type = 0` satırlarıyla iki yönlü örtüşmesi ve
# sağlayıcı (`VendorID`) dağılımı yalnız ölçüm amaçlı raporlanır; hiçbir değer değiştirilmez.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [A2-8] Eksik değer envanteri ve D-20 ölçümleri (yalnız ölçüm; NaN yazılmaz)
# ════════════════════════════════════════════════════════════════════════════
n_ham = len(kayitlar_ham)
envanter_satirlari = []

# 1) Boş (NaN) sütunları veriden dinamik olarak bul (elle yazılmaz)
nan_sayilari = kayitlar_ham.isna().sum()
nan_sutunlar = nan_sayilari[nan_sayilari > 0].index.tolist()

for sutun in nan_sutunlar:
    sayi = int(nan_sayilari[sutun])
    envanter_satirlari.append({
        "sutun": sutun,
        "sayi": sayi,
        "oran_%": round(100.0 * sayi / n_ham, 3),
        "kilik": "boş (NaN)",
    })

# 2) Gizli eksikler CONFIG["kayit_filtreleri"]["eksik_isaretleri"]'nden okunur
for anahtar, isaret in CONFIG["kayit_filtreleri"]["eksik_isaretleri"].items():
    sutun = SUT[anahtar]
    sayi = int((kayitlar_ham[sutun] == isaret).sum())
    kilik = "sıfır (gizli eksik)" if isaret == 0 else f"nöbetçi değer ({isaret})"
    envanter_satirlari.append({
        "sutun": sutun,
        "sayi": sayi,
        "oran_%": round(100.0 * sayi / n_ham, 3),
        "kilik": kilik,
    })

eksik_envanteri_df = pd.DataFrame(envanter_satirlari)
print("── Eksik Değer Envanteri (Adım 3 bu tabloya karar ve gerekçe ekleyecek, D-20) ──")
display(eksik_envanteri_df)

# 3) NaN içeren sütunların hepsi aynı satırlarda mı?
if nan_sutunlar:
    nan_matris = kayitlar_ham[nan_sutunlar].isna()
    herhangi_nan = nan_matris.any(axis=1)
    hepsi_nan = nan_matris.all(axis=1)
    ayni_satirlar_mi = bool((herhangi_nan == hepsi_nan).all())

    # 4) payment_type = 0 ile iki yönlü örtüşme (D-20, D-24 m.3)
    odeme_sut = CONFIG["veri"]["odeme_turu_sutunu"]
    odeme_kod = CONFIG["veri"]["odeme_turu_esnek_kodu"]
    odeme_sifir = kayitlar_ham[odeme_sut] == odeme_kod

    ortusen = int((herhangi_nan & odeme_sifir).sum())
    n_nan_satir = int(herhangi_nan.sum())
    n_odeme_sifir = int(odeme_sifir.sum())
    birebir_ayni_mi = bool((herhangi_nan == odeme_sifir).all())

    print("\n── D-20 Örtüşme Ölçümleri ──")
    print(f"NaN bulunan sütun sayısı                        : {len(nan_sutunlar)} ({nan_sutunlar})")
    print(f"En az bir sütunda NaN olan satır                : {n_nan_satir:,}")
    print(f"Bütün NaN sütunlarında birden NaN olan satır    : {int(hepsi_nan.sum()):,}")
    print(f"Eksikler tüm sütunlarda birebir aynı satır mı?  : {ayni_satirlar_mi}")
    print(f"{odeme_sut} == {odeme_kod} olan satır sayısı          : {n_odeme_sifir:,}")
    print(f"Eksik satırların kaçında {odeme_sut} == {odeme_kod}    : {ortusen:,} / {n_nan_satir:,} (%{100 * ortusen / max(n_nan_satir, 1):.2f})")
    print(f"{odeme_sut} == {odeme_kod} satırlarının kaçı eksik    : {ortusen:,} / {n_odeme_sifir:,} (%{100 * ortusen / max(n_odeme_sifir, 1):.2f})")
    print(f"İki küme birebir özdeş mi?                      : {birebir_ayni_mi}")

    # 5) VendorID'ye göre dağılım
    sag_sut = SUT["saglayici"]
    vendor_eksik = pd.DataFrame({
        "toplam_kayit": kayitlar_ham[sag_sut].value_counts().sort_index(),
        "nan_blogu_kayit": kayitlar_ham.loc[herhangi_nan, sag_sut].value_counts().sort_index(),
        "odeme_0_kayit": kayitlar_ham.loc[odeme_sifir, sag_sut].value_counts().sort_index(),
    }).fillna(0).astype(int)
    vendor_eksik["nan_orani_%"] = (vendor_eksik["nan_blogu_kayit"] / vendor_eksik["toplam_kayit"] * 100).round(2)
    print(f"\n── Eksik Blok ve {odeme_sut} == {odeme_kod} Sağlayıcı ({sag_sut}) Dağılımı ──")
    print(vendor_eksik.to_string())
else:
    print("\nVeride boş (NaN) değer bulunmadı.")

# %% [markdown]
# ## [A2-9] Negatif Tutarlı Kayıtların İncelenmesi (D-25 ve DÖ-2)
#
# Bu hücre ay içi kayıtlarda negatif tutarlı (`fare_amount < 0` veya `total_amount < 0`) satırları
# sözleşme yardımcıları (`_negatif_maskesi`, `_pozitif_esi_var`) ile inceler (D-25, DÖ-2, D-24 m.4).
# Sağlayıcı, ödeme türü, süre, mesafe, ücret bileşenleri ve olası yinelenen kayıtlar raporlanır;
# pozitif eşi bulunanlar tam iptal ve kısmi düzeltme (DÖ-2 etkisi) diye ayrılır ve eşli sayı
# `assert` ile doğrulanır.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [A2-9] Negatif tutarlı kayıt incelemesi (ay içi kayıtlar; yalnız ölçüm)
# Not: Bunlar ham ay içi sayılardır; resmî (a)/(b)/(c) sayıları Adım 3'te
# D-104 filtre sırasından (ay dışı → 264/265 → süre ≤ 0) sonra hesaplanır
# ve biraz farklı olabilir.
# ════════════════════════════════════════════════════════════════════════════
kay = kayitlar_ay_ici
neg = _negatif_maskesi(kay, CONFIG)
esi_var = _pozitif_esi_var(kay, neg, CONFIG)

neg_kayit = kay[neg]
neg_sure = sure_dk_ay_ici[neg]

n_neg = int(neg.sum())
n_ucret_neg = int((kay[SUT["ucret"]] < 0).sum())
n_toplam_neg = int((kay[SUT["toplam_tutar"]] < 0).sum())
n_sure_le0 = int((neg_sure <= CONFIG["kayit_filtreleri"]["sure_alt_siniri_dk"]).sum())
n_mesafe_0 = int((neg_kayit[SUT["mesafe"]] == 0).sum())
n_esli = int(esi_var.sum())
n_essiz = int((neg & ~esi_var).sum())
n_neg_mukerrer = int(neg_kayit.duplicated().sum())

# Eşi olanları tam iptal / kısmi düzeltme olarak ayır (5 alanlık anahtar + total_amount toleransı)
anahtar = [SUT[k] for k in CONFIG["kayit_filtreleri"]["eslesme_anahtari"]]
tutar_sut = SUT["toplam_tutar"]
tol = CONFIG["denetim"]["tolerans"]

neg_es_df = kay.loc[neg, anahtar + [tutar_sut]].copy()
neg_es_df["_neg_id"] = neg_es_df.index
neg_es_df = neg_es_df.rename(columns={tutar_sut: "_neg_tutar"})

poz_es_df = (
    kay.loc[~neg, anahtar + [tutar_sut]]
    .drop_duplicates()
    .rename(columns={tutar_sut: "_poz_tutar"})
)

birlesik = neg_es_df.merge(poz_es_df, on=anahtar, how="inner")
birlesik["_tam_iptal"] = (birlesik["_neg_tutar"].abs() - birlesik["_poz_tutar"]).abs() <= tol

# Birden çok pozitif eş varsa biri tutarda eşitse tam iptal say
es_ozet = birlesik.groupby("_neg_id")["_tam_iptal"].any()

# Zorunlu tutarlılık kontrolü: birleştirme sonucu == _pozitif_esi_var sonucu
assert len(es_ozet) == n_esli, (
    f"Eşli negatif sayısı uyuşmuyor: birleştirme={len(es_ozet)}, _pozitif_esi_var={n_esli}"
)

n_tam_iptal = int(es_ozet.sum())
n_kismi_duzeltme = int((~es_ozet).sum())

neg_ozet_df = pd.DataFrame([
    ("Toplam negatif kayıt (fare < 0 veya total < 0)", n_neg),
    ("  fare_amount < 0", n_ucret_neg),
    ("  total_amount < 0", n_toplam_neg),
    ("Negatif kayıtlarda süre ≤ 0 dk", n_sure_le0),
    ("Negatif kayıtlarda mesafe == 0 mil", n_mesafe_0),
    ("Negatif kayıtlarda tam mükerrer satır", n_neg_mukerrer),
    ("Pozitif eşi olan (5 alanlık anahtar, assert ✔)", n_esli),
    ("  → Tam iptal (|neg_total| ≈ poz_total)", n_tam_iptal),
    ("  → Kısmi düzeltme (tutarı farklı — DÖ-2 etkisi)", n_kismi_duzeltme),
    ("Pozitif eşi olmayan (eşsiz negatif)", n_essiz),
], columns=["olcu", "kayit_sayisi"])

print("── Negatif Tutarlı Kayıtlar Özeti (Ay İçi · Ön Filtresiz Ham Sayılar) ──")
display(neg_ozet_df.set_index("olcu"))

# Ödeme türü × Sağlayıcı çapraz tablosu
odeme_sut = CONFIG["veri"]["odeme_turu_sutunu"]
sag_sut = SUT["saglayici"]
print(f"\n── Negatif Kayıtların {sag_sut} × {odeme_sut} Dağılımı ──")
print(pd.crosstab(neg_kayit[sag_sut], neg_kayit[odeme_sut], margins=True).to_string())

# Ücret bileşenlerinin negatif kayıtlardaki özeti (D-25)
bilesen_listesi = list(CONFIG["veri"]["tutar_bilesenleri"]) + [SUT["toplam_tutar"]]
bilesen_listesi = list(dict.fromkeys(bilesen_listesi))
print("\n── Negatif Kayıtlarda Ücret Bileşenleri Özeti (Min / Medyan / Maks) ──")
print(neg_kayit[bilesen_listesi].agg(["count", "min", "median", "max"]).T.round(2).to_string())
print(
    "\nNot: Yukarıdaki sayılar ham ay içi kayıtlardandır; resmî (a)/(b)/(c) sayıları Adım 3'te "
    "D-104 sırasıyla (ay dışı → 264/265 → süre ≤ 0 sonrası) hesaplanır ve biraz farklı olabilir."
)

# %% [markdown]
# ## [A2-10] Altı Veri Kalitesi Boyutu (H02)
#
# Bu hücre ders notlarındaki altı veri kalitesi boyutunu (doğruluk, bütünlük, tutarlılık,
# güncellik, inanılırlık, yorumlanabilirlik) ham veri üzerinde ölçer ve her boyut için tek
# cümlelik özet üretir (D-27 m.6, H02 · K10). Son iki boyut kurumsaldır; sayısal bulgulara ek
# olarak kaynak ve sözlük gerekçeleriyle değerlendirilir.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [A2-10] Altı veri kalitesi boyutu ölçümleri (H02 adlarıyla)
# ════════════════════════════════════════════════════════════════════════════
kf = CONFIG["kayit_filtreleri"]
tol = CONFIG["denetim"]["tolerans"]

# 1) Doğruluk ölçümleri (ay içi kayıtlar: profil kartı, A2-9 ve D-104 sırasıyla aynı kapsam)
n_neg_ay = n_neg  # A2-9
n_neg_ay_disi = int(_negatif_maskesi(kayitlar_ham[~ay_ici_maske], CONFIG).sum())
n_sure_le0_ay = int((sure_dk_ay_ici <= kf["sure_alt_siniri_dk"]).sum())
n_sure_uzun_ay = int((sure_dk_ay_ici > kf["uzun_sure_dk"]).sum())
n_mesafe_0_ay = int((kayitlar_ay_ici[SUT["mesafe"]] <= 0).sum())
n_mesafe_uzun_ay = int((kayitlar_ay_ici[SUT["mesafe"]] > kf["uzun_mesafe_mil"]).sum())
n_yolcu_0_ham = int((kayitlar_ham[SUT["yolcu"]] == kf["eksik_isaretleri"]["yolcu"]).sum())  # Bütünlük'te (D-20)

# 2) Bütünlük ölçümleri
n_nan_blok = int(kayitlar_ham[nan_sutunlar].isna().any(axis=1).sum()) if nan_sutunlar else 0
n_tarife_99 = int((kayitlar_ham[SUT["tarife"]] == kf["eksik_isaretleri"]["tarife"]).sum())
gozlenen_gecerli_bolge = set(ay_ici_1_263[SUT["binis_bolgesi"]].unique())
bos_gecerli_bolge = sorted(set(bolge_listesi) - gozlenen_gecerli_bolge)

# 3) Tutarlılık ölçümleri
n_inis_once = int((kayitlar_ham[SUT["inis_zamani"]] < kayitlar_ham[SUT["binis_zamani"]]).sum())

# Tutar bileşenleri toplamı ile total_amount farkı (NaN'lı satırlar ayrı sayılır)
bilesenler = list(CONFIG["veri"]["tutar_bilesenleri"])
bilesen_nan_satir = kayitlar_ham[bilesenler + [SUT["toplam_tutar"]]].isna().any(axis=1)
n_bilesen_nan = int(bilesen_nan_satir.sum())
dolu_satir = kayitlar_ham[~bilesen_nan_satir]
tutar_fark = (dolu_satir[bilesenler].sum(axis=1) - dolu_satir[SUT["toplam_tutar"]]).abs()
n_tutar_tutarsiz = int((tutar_fark > tol).sum())

# 3b) Tutarlılık ayrıntısı (B4, yalnız tanı): fark hangi sağlayıcıda ve ne büyüklükte?
tutarsiz = tutar_fark > tol
fark_isaretli = (dolu_satir[bilesenler].sum(axis=1) - dolu_satir[SUT["toplam_tutar"]]).round(2)  # $, sente yuvarlı
print("── Tutarlılık ayrıntısı: bileşen toplamı − total_amount ──")
print(pd.crosstab(dolu_satir[SUT["saglayici"]], tutarsiz.rename("tutarsız"), margins=True).to_string())
en_sik_fark = fark_isaretli[tutarsiz].value_counts().head(10)
print("En sık 10 fark ($, işaretli; + = bileşen toplamı büyük):", en_sik_fark.to_dict())
n_yarim_sent = int((tutarsiz & (tutar_fark < CONFIG["eda"]["yarim_sent"])).sum())
print(f"Yarım sentten küçük fark (yuvarlama düzeyi): {n_yarim_sent:,}\n")
tutarsiz_sag = dolu_satir.loc[tutarsiz, SUT["saglayici"]].value_counts()
oran_tutarsiz = 100.0 * n_tutar_tutarsiz / max(len(dolu_satir), 1)
if n_tutar_tutarsiz:
    fark_metin = (f"bu satırlarda {SUT['saglayici']} {tutarsiz_sag.idxmax()} payı %{100.0 * tutarsiz_sag.max() / n_tutar_tutarsiz:.1f}, "
                  f"en sık fark {en_sik_fark.index[0]:+.2f} $ ({int(en_sik_fark.iloc[0]):,} satır)")
else:
    fark_metin = "fark yok"

# 4) Güncellik ölçümleri
ay_disi_kayit = kayitlar_ham[~ay_ici_maske]
n_ay_disi = int(len(ay_disi_kayit))
ay_disi_dagilim = (
    ay_disi_kayit[SUT["binis_zamani"]].dt.to_period("M").value_counts().sort_index().to_dict()
)
ay_disi_metin = ", ".join(f"{str(k)}: {v}" for k, v in ay_disi_dagilim.items())

# 2b) Eksik blok aynı satırlarda mı, payment_type = 0 ile örtüşme (D-20: doğrulanmadan "aynı" denmez)
odeme0 = kayitlar_ham[CONFIG["veri"]["odeme_turu_sutunu"]] == CONFIG["veri"]["odeme_turu_esnek_kodu"]
if nan_sutunlar:
    nan_satir = kayitlar_ham[nan_sutunlar].isna().any(axis=1)
    blok_ayni_mi = bool((nan_satir == kayitlar_ham[nan_sutunlar].isna().all(axis=1)).all())
    blok_odeme0_orani = 100.0 * float((nan_satir & odeme0).sum()) / max(n_nan_blok, 1)
else:
    nan_satir = pd.Series(False, index=kayitlar_ham.index)
    blok_ayni_mi, blok_odeme0_orani = True, 0.0
if blok_ayni_mi:
    blok_metin = f"{len(nan_sutunlar)} sütundaki boş değerler aynı {n_nan_blok:,} satırda"
else:
    blok_metin = f"{len(nan_sutunlar)} sütunun en az birinde boş değer olan {n_nan_blok:,} satır var; boşluklar aynı satırlarda değil"
blok_metin += f" (bu satırlarda payment_type = {CONFIG["veri"]['odeme_turu_esnek_kodu']} oranı %{blok_odeme0_orani:.1f})"

# 5) İnanılırlık ölçümleri: sağlayıcı (VendorID) payları — yorum çalıştırmadan sonra rapora yazılır
sag_sut = SUT["saglayici"]


def _pay(seri):
    """Sağlayıcı başına yüzde pay (3 ondalık: küçük sağlayıcı %0,0 diye görünmesin)."""
    return (seri / seri.sum() * 100).round(3).to_dict() if seri.sum() > 0 else {}


genel_pay = _pay(kayitlar_ham[sag_sut].value_counts().sort_index())
nan_pay = _pay(kayitlar_ham.loc[nan_satir, sag_sut].value_counts().sort_index())
neg_pay = _pay(kay.loc[neg, sag_sut].value_counts().sort_index())

# 6) Yorumlanabilirlik ölçümleri (sözlük farkları ve belirsiz kodlar)
n_odeme_0_ham = int((kayitlar_ham[CONFIG["veri"]["odeme_turu_sutunu"]] == CONFIG["veri"]["odeme_turu_esnek_kodu"]).sum())

kalite_tablosu = pd.DataFrame([
    (
        "Doğruluk",
        f"Ay içi kayıtlarda {n_neg_ay:,} negatif tutarlı (ay dışında ayrıca {n_neg_ay_disi:,}), "
        f"{n_sure_le0_ay:,} süresi ≤ {kf['sure_alt_siniri_dk']} dk, {n_mesafe_0_ay:,} mesafesi ≤ 0 mil, "
        f"{n_mesafe_uzun_ay:,} kayıtta > {kf['uzun_mesafe_mil']} mil ve {n_sure_uzun_ay:,} kayıtta "
        f"> {kf['uzun_sure_dk']} dk değer saptanmıştır.",
    ),
    (
        "Bütünlük",
        f"Ham veride {blok_metin}; ayrıca {n_yolcu_0_ham:,} gizli eksik yolcu (passenger_count = "
        f"{kf['eksik_isaretleri']['yolcu']}), {n_tarife_99:,} yer tutucu tarife (RatecodeID = "
        f"{kf['eksik_isaretleri']['tarife']}) ve Ocak 2024'te hiç binişi olmayan "
        f"{len(bos_gecerli_bolge)} geçerli bölge ({bos_gecerli_bolge}) bulunmaktadır.",
    ),
    (
        "Tutarlılık",
        f"Ham veride iniş zamanı binişten önce olan {n_inis_once:,} kayıt var; bileşeni boş olmayan "
        f"{len(dolu_satir):,} satırdan {n_tutar_tutarsiz:,} tanesinde bileşen toplamı total_amount'u tutmuyor "
        f"(oran %{oran_tutarsiz:.1f}; {fark_metin}); ay içinde beş alanlık anahtarla pozitif eşi bulunan "
        f"{n_esli:,} negatif kayıt gözlenmiştir.",
    ),
    (
        "Güncellik",
        f"Veri yalnızca tek bir kış ayını (Ocak 2024) kapsar, {n_ay_disi:,} ay dışı biniş içerir "
        f"({ay_disi_metin}) ve kullanılan TLC veri sözlüğü (18 Mart 2025) veriden daha yenidir.",
    ),
    (
        "İnanılırlık (kurumsal)",
        f"Veri resmî NYC TLC kaynağından gelir ama kayıtları TPEP sağlayıcıları üretir; {sag_sut} payları (%) "
        f"bütün kayıtlarda {genel_pay}, eksik blokta {nan_pay}, ay içi negatif kayıtlarda {neg_pay}.",
    ),
    (
        "Yorumlanabilirlik (kurumsal)",
        f"Resmî veri sözlüğü mevcuttur; ancak RatecodeID = {kf['eksik_isaretleri']['tarife']} ({n_tarife_99:,}) ve veriden "
        f"yeni 2025 sözlüğünde 'Flex Fare trip' olarak tanımlanan payment_type = "
        f"{CONFIG["veri"]['odeme_turu_esnek_kodu']} ({n_odeme_0_ham:,}) kodları ile "
        f"sözlükteki 'airport_fee' / verideki 'Airport_fee' ad farkı ek açıklama gerektirir.",
    ),
], columns=["kalite_boyutu", "degerlendirme"])

print("── Altı Veri Kalitesi Boyutu (H02 · Tek Cümlelik Özet) ──")
for _, satir in kalite_tablosu.iterrows():
    print(f"- {satir['kalite_boyutu']}: {satir['degerlendirme']}")

# %% [markdown]
# ## [A2-11] D-100 Kesinti Saati Ön Bakışı
#
# Bu hücre keşif ızgarasındaki 744 saat içinde şehir geneli biniş sayısının en düşük olduğu 5
# saati listeler ve `CONFIG["izgara"]["kesinti_esigi"]` (≤ 0) eşiğine düşen saat olup olmadığını
# gösterir (D-100). Resmî kesinti listesi Adım 3'te temiz kayıtlarla üretilir (2026-12-09 ölçümü: boş; CONFIG
# v1.2'de liste değişmedi); Adım 2 `CONFIG`'i değiştirmez.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [A2-11] D-100 ön bakışı: şehir geneli binişin en küçük 5 saati
# ════════════════════════════════════════════════════════════════════════════
en_kucuk_5 = sehir_saatlik.nsmallest(5).reset_index()
en_kucuk_5.columns = ["tarih_saat", "sehir_geneli_binis"]
kesinti_adayi = int((sehir_saatlik <= CONFIG["izgara"]["kesinti_esigi"]).sum())

print("── D-100 Ön Bakışı: Şehir Geneli En Küçük 5 Saat (1–263 Bölge · Ön Filtresiz) ──")
print(en_kucuk_5.to_string(index=False))
print(
    f"\nBiniş ≤ {CONFIG['izgara']['kesinti_esigi']} olan saat sayısı: {kesinti_adayi}. "
    f"Resmî kesinti listesi Adım 3'te temiz kayıtlarla çıkarılır; CONFIG değiştirilmedi."
)

# %% [markdown]
# ## [A2-12] Veri Profil Kartıyla Doğrulama (D-27 Madde 7)
#
# Bu hücre Adım 2'de hesaplanan temel ölçüleri `VeriProfilKarti.txt` içindeki değerlerle
# (boyut, mükerrer satır, sütun eksikleri, ay dışı biniş, 264/265 bölgeleri, kayıt kalitesi
# sayıları, ödeme türü dağılımı, tam ızgara toplamı, ilk 10 bölge payı ve 31 günlük toplam)
# birebir karşılaştırır (D-27 m.7). `PROFIL_KARTI` sözlüğü yalnız doğrulama içindir, `CONFIG`
# değildir.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [A2-12] Profil kartıyla doğrulama tablosu (D-27 madde 7)
# Kaynak: VeriProfilKarti.txt — yalnız karşılaştırma içindir, CONFIG değildir.
# ════════════════════════════════════════════════════════════════════════════
PROFIL_KARTI = {
    "satir_sayisi": 2964624,
    "sutun_sayisi": 19,
    "tam_mukerrer": 0,
    "eksikler": {
        "VendorID": 0, "tpep_pickup_datetime": 0, "tpep_dropoff_datetime": 0,
        "passenger_count": 140162, "trip_distance": 0, "RatecodeID": 140162,
        "store_and_fwd_flag": 140162, "PULocationID": 0, "DOLocationID": 0,
        "payment_type": 0, "fare_amount": 0, "extra": 0, "mta_tax": 0,
        "tip_amount": 0, "tolls_amount": 0, "improvement_surcharge": 0,
        "total_amount": 0, "congestion_surcharge": 140162, "Airport_fee": 140162,
    },
    "ay_disi_binis": 18,
    "dislanan_bolge_binis": 12018,
    "dislanan_bolge_inis": 28083,
    "bos_gecerli_bolge": 5,
    "sure_le_0_ay_ici": 870,
    "sure_gt_180_ay_ici": 1983,
    "mesafe_le_0_ay_ici": 60371,
    "mesafe_gt_100_ay_ici": 59,
    "ucret_lt_0_ay_ici": 37447,
    "toplam_lt_0_ay_ici": 35503,
    "toplam_eq_0_ay_ici": 416,
    "yolcu_0_veya_eksik_ay_ici": 171627,
    "odeme_turu_ay_ici": {0: 140162, 1: 2319036, 2: 439185, 3: 19595, 4: 46628},
    "tam_izgara_toplam": 2952588,
    "tam_izgara_sifir_orani_%": 61.1,
    "en_yogun_10_bolge_payi_%": 39.5,
    "gunluk_toplamlar": {
        "2024-01-01": 80620, "2024-01-02": 75171, "2024-01-03": 82049,
        "2024-01-04": 102451, "2024-01-05": 102721, "2024-01-06": 96705,
        "2024-01-07": 67221, "2024-01-08": 79705, "2024-01-09": 93646,
        "2024-01-10": 94678, "2024-01-11": 104570, "2024-01-12": 103300,
        "2024-01-13": 104377, "2024-01-14": 94046, "2024-01-15": 76673,
        "2024-01-16": 92646, "2024-01-17": 109770, "2024-01-18": 109889,
        "2024-01-19": 95608, "2024-01-20": 108333, "2024-01-21": 84144,
        "2024-01-22": 85264, "2024-01-23": 99485, "2024-01-24": 104790,
        "2024-01-25": 109880, "2024-01-26": 105375, "2024-01-27": 110086,
        "2024-01-28": 92473, "2024-01-29": 84250, "2024-01-30": 100856,
        "2024-01-31": 101806,
    },
}

dis_bolgeler = list(CONFIG["izgara"]["dislanan_bolgeler"])
kf = CONFIG["kayit_filtreleri"]
odeme_sut = CONFIG["veri"]["odeme_turu_sutunu"]

# Bu defterde hesaplanan karşılık değerler (profil kartı tanımlarına birebir uygun)
dogrulama_satirlari = []


def _ekle(olcu, kart_val, defter_val):
    durum = "✔" if kart_val == defter_val else "✘"
    dogrulama_satirlari.append({
        "olcu": olcu,
        "profil_karti": kart_val,
        "bu_defter": defter_val,
        "durum": durum,
    })


_ekle("Boyut: satır sayısı", PROFIL_KARTI["satir_sayisi"], int(kayitlar_ham.shape[0]))
_ekle("Boyut: sütun sayısı", PROFIL_KARTI["sutun_sayisi"], int(kayitlar_ham.shape[1]))
_ekle("Tam mükerrer satır", PROFIL_KARTI["tam_mukerrer"], int(kayitlar_ham.duplicated().sum()))

for sut in CONFIG["veri"]["ham_sutunlar"]:
    _ekle(f"Eksik sayısı · {sut}", PROFIL_KARTI["eksikler"][sut], int(kayitlar_ham[sut].isna().sum()))

_ekle("Ay dışı biniş", PROFIL_KARTI["ay_disi_binis"], int((~ay_ici_maske).sum()))
_ekle(f"{dis_bolgeler} biniş", PROFIL_KARTI["dislanan_bolge_binis"],
      int(kayitlar_ham[SUT["binis_bolgesi"]].isin(dis_bolgeler).sum()))
_ekle(f"{dis_bolgeler} iniş", PROFIL_KARTI["dislanan_bolge_inis"],
      int(kayitlar_ham[SUT["inis_bolgesi"]].isin(dis_bolgeler).sum()))
_ekle("Ayda hiç binişi olmayan geçerli bölge (1–263)", PROFIL_KARTI["bos_gecerli_bolge"],
      int(len(bos_gecerli_bolge)))

# Ay içi kayıt kalitesi ölçüleri (sınırlar CONFIG["kayit_filtreleri"]'nden)
_ekle(f"Ay içi süre ≤ {kf['sure_alt_siniri_dk']} dk", PROFIL_KARTI["sure_le_0_ay_ici"],
      int((sure_dk_ay_ici <= kf["sure_alt_siniri_dk"]).sum()))
_ekle(f"Ay içi süre > {kf['uzun_sure_dk']} dk", PROFIL_KARTI["sure_gt_180_ay_ici"],
      int((sure_dk_ay_ici > kf["uzun_sure_dk"]).sum()))
_ekle("Ay içi trip_distance ≤ 0", PROFIL_KARTI["mesafe_le_0_ay_ici"],
      int((kayitlar_ay_ici[SUT["mesafe"]] <= 0).sum()))
_ekle(f"Ay içi trip_distance > {kf['uzun_mesafe_mil']} mil", PROFIL_KARTI["mesafe_gt_100_ay_ici"],
      int((kayitlar_ay_ici[SUT["mesafe"]] > kf["uzun_mesafe_mil"]).sum()))
_ekle("Ay içi fare_amount < 0", PROFIL_KARTI["ucret_lt_0_ay_ici"],
      int((kayitlar_ay_ici[SUT["ucret"]] < 0).sum()))
_ekle("Ay içi total_amount < 0", PROFIL_KARTI["toplam_lt_0_ay_ici"],
      int((kayitlar_ay_ici[SUT["toplam_tutar"]] < 0).sum()))
_ekle("Ay içi total_amount == 0", PROFIL_KARTI["toplam_eq_0_ay_ici"],
      int((kayitlar_ay_ici[SUT["toplam_tutar"]] == 0).sum()))

yolcu_isaret = kf["eksik_isaretleri"]["yolcu"]
yolcu_sorun = kayitlar_ay_ici[SUT["yolcu"]].isna() | (kayitlar_ay_ici[SUT["yolcu"]] == yolcu_isaret)
_ekle("Ay içi passenger_count 0 veya eksik", PROFIL_KARTI["yolcu_0_veya_eksik_ay_ici"], int(yolcu_sorun.sum()))

odeme_dag = kayitlar_ay_ici[odeme_sut].value_counts().to_dict()
for kod, beklenen_s in PROFIL_KARTI["odeme_turu_ay_ici"].items():
    _ekle(f"Ay içi {odeme_sut} == {kod}", beklenen_s, int(odeme_dag.get(kod, 0)))

_ekle("1–263 tam ızgara biniş toplamı", PROFIL_KARTI["tam_izgara_toplam"], int(kesif_izgarasi["ham_binis"].sum()))
_ekle("1–263 tam ızgara sıfır oranı (%)", PROFIL_KARTI["tam_izgara_sifir_orani_%"], round(sifir_orani, 1))
_ekle(f"En yoğun {ilk_n} bölgenin payı (%, tüm ay)", PROFIL_KARTI["en_yogun_10_bolge_payi_%"], round(ilk_n_pay, 1))

# 31 günlük toplamların tamamı (1–263 bölgeler)
gunluk_defter = (
    kesif_izgarasi.groupby(kesif_izgarasi[SUT["zaman"]].dt.strftime("%Y-%m-%d"))["ham_binis"]
    .sum()
    .to_dict()
)
for gun, beklenen_g in PROFIL_KARTI["gunluk_toplamlar"].items():
    _ekle(f"Günlük toplam · {gun}", beklenen_g, int(gunluk_defter.get(gun, 0)))

dogrulama_df = pd.DataFrame(dogrulama_satirlari, dtype=object)  # tam sayılar ondalıksız kalsın
uyusan = int((dogrulama_df["durum"] == "✔").sum())
uyusmayan = dogrulama_df[dogrulama_df["durum"] == "✘"]

print(f"── Profil Kartıyla Doğrulama ({uyusan} / {len(dogrulama_df)} ✔) ──")
with pd.option_context("display.max_rows", None):
    display(dogrulama_df)

if len(uyusmayan) > 0:
    print("\n⚠ Uyuşmayan (✘) satırlar — olası nedenleri (dosya güncellemesi, yuvarlama, kapsam) inceleyin:")
    print(uyusmayan.to_string(index=False))
else:
    print(f"\n✔ Profil kartında karşılığı olan {len(dogrulama_df)} ölçünün tümü birebir doğrulandı. Kartta karşılığı "
          "olmayan ölçüler (ÇAA sayıları, korelasyonlar, A2-9 eş dökümü, iniş < biniş, bileşen toplamı farkı, "
          "RatecodeID = 99) yalnız ham veriden hesaplandı; kartla doğrulanmadı.")

# Uyuşmazlık varsa defter burada durur (D-27 m.7)
assert uyusmayan.empty, f"Profil kartıyla {len(uyusmayan)} ölçü uyuşmuyor (D-27 m.7)"

# %% [markdown]
# ## [A2-13] Adım 3'e Devir Özeti
#
# Bu hücre Adım 2'de oluşturulan ana nesnelerin gerçek boyutlarını, sütun listelerini ve
# kullanılan `CONFIG` sürümünü yazdırır; `kayitlar_ham` tablosunun hiç değiştirilmediğini
# doğrulayarak Adım 3'e temiz devir sağlar (D-95).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [A2-13] Devir özeti fonksiyonu (Adım 3'e devredilecek nesneler)
# ════════════════════════════════════════════════════════════════════════════
def devir_ozeti():
    """Adım 2 sonunda oluşan nesnelerin gerçek boyut ve sütunlarını raporlar."""
    assert list(kayitlar_ham.columns) == list(CONFIG["veri"]["ham_sutunlar"]), "kayitlar_ham değiştirilmiş!"
    # "Adım 2 yalnız okur" iddiasının kanıtı: satır parmak izi A2-1'dekiyle aynı (B5)
    assert np.array_equal(pd.util.hash_pandas_object(kayitlar_ham, index=True).to_numpy(), _ham_parmak_izi), (
        "kayitlar_ham Adım 2 içinde değişmiş (değer, satır ya da sıra); Adım 2 yalnız okur (D-27, D-20)")
    print(f"CONFIG sürümü: {CONFIG['CONFIG_SURUM']} · kayitlar_ham değişmedi ✔ (sütunlar ve satır parmak izi aynı)")
    for ad, nesne in [("kayitlar_ham", kayitlar_ham), ("lookup", lookup), ("bolge_tablosu", bolge_tablosu)]:
        print(f"  {ad:<16} shape={nesne.shape} · sütunlar={list(nesne.columns)}")
    print(f"  {'kesif_izgarasi':<16} shape={kesif_izgarasi.shape} · YALNIZ KARŞILAŞTIRMA: filtresiz keşif ızgarası, "
          f"hedef ({SUT['hedef']}) DEĞİLDİR; {SUT['hedef']} Adım 3'te temiz kayıtlardan kurulur (D-01, D-25, D-104)")
    print(f"  {'sure_dk':<16} shape={sure_dk.shape} · dtype={sure_dk.dtype} (ayrı Series)")


devir_ozeti()
