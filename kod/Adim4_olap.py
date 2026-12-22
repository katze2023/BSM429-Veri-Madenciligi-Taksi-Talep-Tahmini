# GİRDİLER: KuralDefteri_v1.1.md (1.1, 1.2, H04/H05, Y1, Y3 m.4, 1.5 Adım 4, K8, Ek-H04, Ek-H05) · VeriSozlesmesi_v1.2.md · config_denetim_v1.2.py ([1]–[3]) · KararGunlugu_v2.3.md · devir_Adim-3.txt · Adim3_on_isleme_v1.3.py
# Adim4_olap_v1.3.py · BSM 429 Veri Madenciliği · k1 (Saatlik talep) · Adım 4: OLAP küpü / pivot özeti / Power BI · v1.3
# Yürüten ve sunacak grup üyesi: Abdullah Sait Avcı (D-95) · Sözleşme sürümü: CONFIG v1.2 · Yazan: Gemini (v1.0) · Kontrol: Claude (v1.1–v1.3)
# Ana defterde Adım 3'ün hemen ardından, aynı oturumda sırayla çalışır: önce [1] CONFIG, [2] değişiklik
# günlüğü, [3] sozlesme_denetimi, Adım 2 ve Adım 3 hücreleri çalışmış olmalıdır. Veri yeniden okunmaz.
# "# %%" yeni kod hücresi, "# %% [markdown]" yeni metin hücresidir.
# v1.1 (2026-12-09, Claude kontrolü): v1.0 tam boy deneme verisinde (2,95 milyon kayıt) hatasız çalıştı; dört düzeltme:
#   (1) 4.1: mesafe toplamının birleştirme anahtarlarının türü ham ile eşitlendi (parquet zamanı [us], ızgara [ns]);
#   (2) 4.2a: tekil bolge_etiketi eklendi ("056 · Corona"); lookup'ta 56/57 ve 103/104/105 aynı adı taşır, Power BI
#       hiyerarşisi ada göre gruplarsa bu bölgeleri tek satırda birleştirir;
#   (3) 4.3: pivota gün sayısı ve günlük ortalama eklendi (Ocak 2024'te Pazartesi–Çarşamba 5, öteki günler 4 kez geçer;
#       yalnız toplam, bu günleri yapay olarak %25 yoğun gösterir);
#   (4) 4.4: binis_sayisi tam sayı yazılır ("8.0" Türkçe yerel ayarda 80 okunur), dosyalar BOM'lu UTF-8 (utf-8-sig),
#       olgu dosyasının toplamları diskten geri okunup bellekle sınanır.
# v1.1 gerçek veride Colab'da hatasız çalıştı (9 Aralık 2026, defter v5).
# v1.2 (2026-12-09): grup D-109–D-113'ü onayladı; "ONAY BEKLİYOR" işaretleri "ONAYLANDI 2026-12-09" oldu. D-113 her düzeyde
#   gizleme olarak onaylandı: Power BI'da [Biniş (gösterim)] 1–2 değerini hangi düzeyde olursa olsun gizler, 0'ı gösterir
#   (4.3'teki not buna göre); 4.5'e günlük anomali tablosunun bağlanma notu eklendi. Hesaplar ve sayılar değişmedi.
# v1.3 (2026-12-10, P10 Adım 4 bulguları): B7 4.1'de hücre düzeyinde hizalama assert'leri (mesafe kayıt sayısı ≤ biniş;
#   biniş 0 ise mesafe 0); B8 ADIM4_YEREL'e ayarlar sütun adları, bölge etiketi biçimi ve CSV biçimi (13 alan), D-109 ve
#   D-110'un koşulları assert'li; B2 yeni 4.3b hücresi: rapor notunda ve Power BI kontrolünde kullanılan ek sayıları
#   (seyrek hücre sayıları, tek gizli hücreli satır/sütun, hizmet bölgesi kırılımı, en yoğun bölgeler, günlük çizgi,
#   saat × gün) yazdırır. Mevcut sayılar değişmez.

# %% [markdown]
# # Adım 4 · OLAP Küpü, Pivot Özeti ve Power BI Yıldız Şeması
#
# **Yürüten ve sunacak grup üyesi:** Abdullah Sait Avcı (D-95) · **Sözleşme sürümü:** `CONFIG v1.2` · **Girdi:** Adım 3 bellek nesneleri (aynı oturum)
#
# Bu adım, birliktelik kuralı yerine OLAP küpü (data cube) ve yıldız şeması (star schema) kurar (K8, D-16):
# olgu tablosu (`olgu`), bölge boyutu (`dim_bolge`), zaman boyutu (`dim_zaman`) ve ilişkisiz `ayarlar` tablosu.
# Ardından Power BI `1. Özet` ve `2. Bölgeler` sayfalarıyla sayı sayı karşılaştırılacak beş OLAP işlemini
# (Roll-up, Drill-down, Slice, Dice, Pivot) üretir ve dört tabloyu UTF-8 CSV + tek ZIP olarak dışa aktarır (D-22).
# Bu adımda veriden hiçbir eşik veya istatistik öğrenilmez; test haftasını içeren bütün özetler betimseldir
# ve hiçbir ayara aktarılmaz (D-93).
#
# | Hücre | İş | Karar |
# |---|---|---|
# | 4.0 | Adım 3 bellek nesneleri, CONFIG v1.2 doğrulaması ve `ADIM4_YEREL` | D-11, D-95 |
# | 4.1 | Olgu tablosu (`olgu`: `bolge × zaman`, `binis_sayisi`, `toplam_mesafe`) | D-01, D-02, D-16, D-25, D-92, D-93, D-100 |
# | 4.2a | Bölge boyutu (`dim_bolge`; tekil `bolge_etiketi`, iki ayrı hiyerarşi, küme sütunu yok) | D-04, D-11, D-16, D-17, D-22, D-106 |
# | 4.2b | Zaman boyutu (`dim_zaman`; NY yerel saati, takvim ve dönem etiketleri) | D-05, D-10, D-16, D-22, D-92, D-93, D-111 |
# | 4.2c | Tek satırlı ilişkisiz `ayarlar` tablosu ve yıldız şeması bütünlük denetimi | D-16, D-22, D-23, D-112 |
# | 4.3 | Beş OLAP işleminin pandas özetleri (Roll-up, Drill-down, Slice, Dice, Pivot + günlük ortalama) | D-05, D-10, D-16, D-23, D-93, D-109, D-110, D-113 |
# | 4.4 | Dört CSV ve tek ZIP dışa aktarımı + diskten doğrulama | D-16, D-22, D-95 |
# | 4.5 | Adım 4 devir özeti (`devir_ozeti_adim4`) | D-17, D-22, D-95 |

# %% [markdown]
# ## 4.0 · Hazırlık ve Adım 3 Devir Doğrulaması
#
# Bu hücre, Adım 3'ten bellekte devralınan nesnelerin ve sütunlarının eksiksiz olduğunu ve oturumun
# `CONFIG v1.2` üzerinde çalıştığını doğrular (D-95). `CONFIG` sözlüğünü değiştirmeden, Adım 4'e özgü
# yerel adlar, dosya yolları ve grubun 9 Aralık'ta onayladığı gösterim parametreleri (D-109, D-110) tek noktada
# `ADIM4_YEREL` sözlüğünde toplanır; bu alanlar CONFIG v1.3'e taşınacaktır (D-16, D-22).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [4.0] Hazırlık: Adım 3 nesneleri, CONFIG v1.2 doğrulaması ve ADIM4_YEREL
# ════════════════════════════════════════════════════════════════════════════
import numpy as np
import pandas as pd

# 1) Adım 3'ten bellekte devralınması gereken nesnelerin varlık denetimi (veriler yeniden okunmaz)
gereken_adim3_nesneleri = [
    "CONFIG", "DEGISIKLIK_GUNLUGU", "SUT",
    "BOLGE", "ZAMAN", "HEDEF", "LOOKUP_ID",
    "ham", "temiz", "lookup", "bolge_tablosu",
    "hacim_katmani", "dusuk_hacim", "aktif_bolgeler", "kesinti_saatleri",
]
eksik_adim3_nesneleri = [ad for ad in gereken_adim3_nesneleri if ad not in globals()]
assert not eksik_adim3_nesneleri, (
    f"Adım 3'ten bellekte bulunması gereken nesneler eksik: {eksik_adim3_nesneleri}. "
    f"Defteri baştan sona temiz oturumda çalıştırın (D-95)."
)

# 2) CONFIG v1.2 sürüm, değişiklik günlüğü ve alternatif_onek denetimi (CONFIG değiştirilmez)
assert CONFIG["CONFIG_SURUM"] == "v1.2", (
    f"Beklenen CONFIG sürümü 'v1.2', bellekteki sürüm '{CONFIG['CONFIG_SURUM']}' (D-95)."
)
assert DEGISIKLIK_GUNLUGU[-1]["surum"] == CONFIG["CONFIG_SURUM"], (
    f"CONFIG_SURUM ('{CONFIG['CONFIG_SURUM']}') değişiklik günlüğünün son sürümüyle "
    f"('{DEGISIKLIK_GUNLUGU[-1]['surum']}') uyuşmuyor (GN-04)."
)
assert "alternatif_onek" in CONFIG["bolge_kodlama"], (
    "CONFIG['bolge_kodlama'] içinde 'alternatif_onek' yok; oturum CONFIG v1.2 hücreleriyle "
    "başlatılmamış (D-11, D-95)."
)

# 3) Kısa adlar ile devralınan tabloların sütun ve bütünlük doğrulamaları
assert SUT == CONFIG["sutunlar"], "Bellekteki SUT sözlüğü CONFIG['sutunlar'] ile uyuşmuyor."
assert (BOLGE, ZAMAN, HEDEF) == (SUT["bolge"], SUT["zaman"], SUT["hedef"]), (
    "BOLGE/ZAMAN/HEDEF kısa adları CONFIG['sutunlar'] ile uyuşmuyor."
)
assert {BOLGE, ZAMAN, HEDEF}.issubset(ham.columns), (
    f"ham tablosunda zorunlu sütunlar eksik: {list(ham.columns)} (D-01)."
)
temiz_gerekli_sutunlar = {SUT["binis_bolgesi"], SUT["binis_zamani"], SUT["mesafe"]}
assert temiz_gerekli_sutunlar.issubset(temiz.columns), (
    f"temiz tablosunda Adım 4 için gerekli sütunlar eksik: {sorted(temiz_gerekli_sutunlar - set(temiz.columns))}."
)
bolge_gerekli_sutunlar = {BOLGE, SUT["ilce"], SUT["hizmet_bolgesi"]}
assert bolge_gerekli_sutunlar.issubset(bolge_tablosu.columns), (
    f"bolge_tablosu zorunlu sütunları taşımıyor: {list(bolge_tablosu.columns)} (D-11, D-16)."
)
lookup_gerekli_sutunlar = {LOOKUP_ID, CONFIG["veri"]["bolge_adi_sutunu"]}
assert lookup_gerekli_sutunlar.issubset(lookup.columns), (
    f"lookup tablosunda zorunlu sütunlar eksik: {sorted(lookup_gerekli_sutunlar - set(lookup.columns))}."
)
assert set(hacim_katmani.unique()).issubset(set(CONFIG["hacim"]["katman_adlari"])), (
    f"hacim_katmani değerleri CONFIG['hacim']['katman_adlari'] dışında: {hacim_katmani.unique().tolist()} (D-04)."
)
assert set(dusuk_hacim).isdisjoint(set(aktif_bolgeler)), (
    "dusuk_hacim ve aktif_bolgeler kesişiyor; bir bölge aynı anda iki grupta olamaz (D-04)."
)
assert (set(dusuk_hacim) | set(aktif_bolgeler)) == set(bolge_tablosu[BOLGE]), (
    "dusuk_hacim ve aktif_bolgeler birleşimi bolge_tablosu bölgelerini tam kapsamıyor (D-04)."
)
assert set(pd.to_datetime(list(kesinti_saatleri))) == set(
    pd.to_datetime(list(CONFIG["izgara"]["kesinti_saatleri"]))
), "Bellekteki kesinti_saatleri ile CONFIG['izgara']['kesinti_saatleri'] uyuşmuyor (D-100)."

# 4) CONFIG dışı yerel sabitler (tek noktadan yönetim; yalnız kodda etkin okunan 13 alan; CONFIG değiştirilmez)
ADIM4_YEREL = {
    "cikti_klasoru": "powerbi_csv",                       # CONFIG v1.3'e taşınacak · Power BI Import CSV klasörü
    "zip_dosyasi": "k1_powerbi_csv.zip",                  # CONFIG v1.3'e taşınacak · toplu indirme arşivi
    "csv_dosyalari": {                                    # CONFIG v1.3'e taşınacak · yıldız şeması CSV adları (D-22)
        "olgu": "fact_saatlik_talep.csv",
        "bolge": "dim_bolge.csv",
        "zaman": "dim_zaman.csv",
        "ayarlar": "ayarlar.csv",
    },
    "gun_adlari_tr": {                                    # CONFIG v1.3'e taşınacak · Pazartesi=0 Türkçe gün adları (D-10, D-16)
        0: "Pazartesi", 1: "Salı", 2: "Çarşamba", 3: "Perşembe",
        4: "Cuma", 5: "Cumartesi", 6: "Pazar",
    },
    "donem_etiketleri": {                                 # CONFIG v1.3'e taşınacak · CONFIG["bolme"] blok gösterim adları (D-05, D-16)
        "isinma": "Isınma",
        "egitim_dogrulama": "Eğitim + Doğrulama",
        "test": "Test",
    },
    "dim_bolge_sutunlari": {                              # CONFIG v1.3'e taşınacak · dim_bolge ek sütun adları (D-16, D-22)
        "bolge_adi": "bolge_adi",
        "bolge_etiketi": "bolge_etiketi",                 # v1.1: tekil gösterim etiketi ("056 · Corona"), Power BI hiyerarşileri için
        "hacim_katmani": "hacim_katmani",
    },
    "dim_zaman_sutunlari": {                              # CONFIG v1.3'e taşınacak · dim_zaman hiyerarşi/etiket sütunları (D-16, D-22)
        "tarih": "tarih",
        "gun_adi": "gun_adi",
        "hafta": "hafta",
        "donem": "donem",
    },
    "drill_down_gunu": pd.Timestamp("2024-01-17"),        # CONFIG v1.3'e taşınacak · # ONAYLANDI 2026-12-09: D-109 (Çarşamba; hafta içi, tatil değil, test dışı)
    "dice_ilce": "Manhattan",                             # CONFIG v1.3'e taşınacak · Dice ilçesi (D-16)
    "ayarlar_sutunlari": ("seyrek_hucre_ust", "CONFIG_SURUM"),  # D-112 · Power BI DAX bu adlara bağlı
    "bolge_etiketi_bicimi": "{:03d} · {}",                # tekil bölge etiketi ("056 · Corona")
    "csv_bicimi": {"encoding": "utf-8-sig", "sep": ",", "decimal": "."},  # Power BI ile CSV sözleşmesi (D-22)
    "dice_aksam_saatleri": (16, 20),                      # CONFIG v1.3'e taşınacak · # ONAYLANDI 2026-12-09: D-110 (iki uç dahil = 16:00–20:59; D-17'nin 16–20 dilimi)
}

assert set(ADIM4_YEREL["donem_etiketleri"]).issubset(set(CONFIG["bolme"])), (
    "ADIM4_YEREL['donem_etiketleri'] anahtarları CONFIG['bolme'] içinde tanımlı olmalı."
)

print(
    f"CONFIG {CONFIG['CONFIG_SURUM']} ✔ · Adım 3 nesneleri doğrulandı ✔ · "
    f"ham={ham.shape} · temiz={temiz.shape} · bolge_tablosu={bolge_tablosu.shape} · "
    f"kesinti_saatleri={len(kesinti_saatleri)}"
)

# %% [markdown]
# ## 4.1 · Olgu Tablosu (`fact_saatlik_talep`)
#
# Olgu tablosunda bir satır = bir bölge × bir takvim saati (H04 ders notu, s.12; D-01 ve D-16). Biniş
# sayısı Adım 3'teki `ham` ızgarasından doğrudan alınır; toplam mesafe ise `temiz` kayıtlarından mesafesi
# `CONFIG` üst sınırına eşit veya küçük olanların bölge × saat toplamıyla hesaplanır ve ortalama sütunu
# olgu tablosuna eklenmez (D-02, D-16, D-25, D-92, D-100). Küp ayın tamamını kapsadığı için bu hesap
# betimseldir ve test haftası hiçbir eşik ya da ayara aktarılmaz (D-93).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [4.1] Olgu tablosu: bolge × zaman tanesinde binis_sayisi ve toplam_mesafe
#       (D-01, D-02, D-16, D-25, D-92, D-93, D-100) · betimsel; hiçbir ayara aktarılmaz (D-93)
# ════════════════════════════════════════════════════════════════════════════
# 1) Olgu şema adları doğrudan CONFIG["olap"] ve SUT üzerinden kurulur (sabit ad yazılmaz)
TANE_SUTUNLARI = [SUT[k] for k in CONFIG["olap"]["olgu_tanesi"]]   # ['bolge', 'zaman']
OLCU_BINIS, OLCU_MESAFE = CONFIG["olap"]["olculer"]                # 'binis_sayisi', 'toplam_mesafe'
OLGU_SUTUNLARI = [*TANE_SUTUNLARI, OLCU_BINIS, OLCU_MESAFE]

uzun_mesafe_esigi = CONFIG["kayit_filtreleri"]["uzun_mesafe_mil"]
saat_kovasi = CONFIG["veri"]["saat_kovasi"]
tol = CONFIG["denetim"]["tolerans"]

# 2) İskelet ve biniş sayısı doğrudan ham ızgarasından alınır (temiz yeniden sayılmaz; D-01, D-02)
olgu = (
    ham[[BOLGE, ZAMAN, HEDEF]]
    .rename(columns={HEDEF: OLCU_BINIS})
    .sort_values(TANE_SUTUNLARI)
    .reset_index(drop=True)
)

# 3) Toplam mesafe: mesafesi eksik olmayan ve <= uzun_mesafe_mil olan temiz kayıtların bölge × saat toplamı
#    > uzun_mesafe_mil kayıtlar binis_sayisi içinde kalır, mesafeleri toplam_mesafe'ye girmez (D-16, D-25)
mesafe_serisi = temiz[SUT["mesafe"]]
mesafe_eksik_sayisi = int(mesafe_serisi.isna().sum())
uzun_mesafe_sayisi = int((mesafe_serisi > uzun_mesafe_esigi).sum())
mesafe_uygun_maske = mesafe_serisi.notna() & (mesafe_serisi <= uzun_mesafe_esigi)

# Biniş zamanı NY yerel saatinde saat başına aşağı yuvarlanır; saat dilimi dönüşümü yapılmaz (D-92)
mesafe_kayit = temiz.loc[mesafe_uygun_maske, [SUT["binis_bolgesi"], SUT["binis_zamani"], SUT["mesafe"]]]
# v1.1: anahtar türleri ham ile eşitlenir (parquet'te zaman mikro saniye [us], ızgarada nano saniye [ns];
#       bölge int32 ↔ int64). pandas farklı türleri de eşleştirir; eşitlemek sürüm farklarına karşı güvencedir.
mesafe_anahtar = [
    mesafe_kayit[SUT["binis_bolgesi"]].astype(ham[BOLGE].dtype).rename(BOLGE),
    mesafe_kayit[SUT["binis_zamani"]].dt.floor(saat_kovasi).astype(ham[ZAMAN].dtype).rename(ZAMAN),
]
mesafe_ozet = (
    mesafe_kayit[SUT["mesafe"]]
    .groupby(mesafe_anahtar)
    .agg(["sum", "size"])                                   # v1.3: toplam ve kayıt sayısı (hizalama sınaması için)
    .rename(columns={"sum": OLCU_MESAFE, "size": "_mesafe_kayit"})
    .reset_index()
)
del mesafe_kayit  # bellek: geçici alt tablo bırakılır

# 4) Sol birleştirme: kayıtsız hücrede binis_sayisi ham'daki 0 olarak kalır, toplam_mesafe 0.0 olur;
#    kesinti saatlerinde (varsa) iki ölçü de NaN korunur (D-02, D-100)
olgu = olgu.merge(mesafe_ozet, on=TANE_SUTUNLARI, how="left")
kesinti_ts = pd.to_datetime(list(kesinti_saatleri))
kesinti_maskesi = olgu[ZAMAN].isin(kesinti_ts)

olgu[OLCU_MESAFE] = olgu[OLCU_MESAFE].fillna(0.0).astype("float64")
if kesinti_maskesi.any():
    olgu.loc[kesinti_maskesi, [OLCU_BINIS, OLCU_MESAFE]] = np.nan

# v1.3 · Hizalama: mesafe yanlış hücreye kaymışsa toplam değişmez; hücre düzeyinde sınanır (D-01, D-92)
olgu["_mesafe_kayit"] = olgu["_mesafe_kayit"].fillna(0)
assert int(olgu["_mesafe_kayit"].sum()) == int(mesafe_uygun_maske.sum()), "Mesafe kaydı birleşimde kayboldu."
assert (olgu.loc[~kesinti_maskesi, "_mesafe_kayit"] <= olgu.loc[~kesinti_maskesi, OLCU_BINIS]).all(), (
    "Mesafesi sayılan kayıt sayısı binişi aşan hücre var: birleştirme anahtarı kaymış (D-01, D-92)."
)
assert (olgu.loc[~kesinti_maskesi, OLCU_MESAFE] >= 0).all(), "Negatif toplam mesafe (D-25)."
assert ((olgu[OLCU_BINIS] > 0) | (olgu[OLCU_MESAFE] == 0) | kesinti_maskesi).all(), (
    "Binişi 0 olan hücrede mesafe var: anahtar kayması (D-01)."
)
olgu = olgu[OLGU_SUTUNLARI]

# ── Sözleşme ve bütünlük denetimleri (assert'ler) ──────────────────────────
# Assert 1: Satır sayısı = bütün bölgeler × tam saat dizisi (başlangıç–bitiş arası eksiksiz saatler)
beklenen_bolgeler = sorted(bolge_tablosu[BOLGE].unique())
beklenen_saatler = pd.date_range(
    CONFIG["izgara"]["baslangic"],
    CONFIG["izgara"]["bitis"],
    freq=saat_kovasi,
)
beklenen_satir_sayisi = len(beklenen_bolgeler) * len(beklenen_saatler)
assert len(olgu) == beklenen_satir_sayisi, (
    f"Olgu satır sayısı ({len(olgu)}) beklenen bölge × tam saat sayısına "
    f"({len(beklenen_bolgeler)} × {len(beklenen_saatler)} = {beklenen_satir_sayisi}) eşit değil (D-01, D-02)."
)

# Assert 2: (bolge, zaman) anahtarı tekildir ve beklenen tüm kombinasyonları birebir kapsar
assert not olgu.duplicated(subset=TANE_SUTUNLARI).any(), (
    "Olgu tablosunda yinelenen (bolge, zaman) anahtarı var (D-01, D-16)."
)
beklenen_kombinasyon = pd.MultiIndex.from_product(
    [beklenen_bolgeler, beklenen_saatler], names=TANE_SUTUNLARI
)
assert pd.MultiIndex.from_frame(olgu[TANE_SUTUNLARI]).equals(beklenen_kombinasyon), (
    "Olgu tablosunun (bolge, zaman) kombinasyonları beklenen tam ızgarayla birebir örtüşmüyor (D-02)."
)

# Assert 3: binis_sayisi toplam kimliği — sum(olgu["binis_sayisi"]) == ham[HEDEF].sum() == len(temiz)
#           binis_sayisi float64'te tutulan tam sayılardır (~3M < 2^53 tam temsil); yine de tam sayı kontrolü yapılır
binis_dolu = olgu[OLCU_BINIS].dropna()
assert bool(((binis_dolu >= 0) & (binis_dolu == np.floor(binis_dolu))).all()), (
    "binis_sayisi negatif veya tam sayı olmayan değer içeriyor (D-01)."
)
olgu_binis_toplam = olgu[OLCU_BINIS].sum()
ham_hedef_toplam = ham[HEDEF].sum()
temiz_kayit_sayisi = len(temiz)
assert olgu_binis_toplam == ham_hedef_toplam, (
    f"Olgu biniş toplamı ({olgu_binis_toplam}) ham hedef toplamına ({ham_hedef_toplam}) eşit değil (D-01)."
)
assert int(olgu_binis_toplam) == temiz_kayit_sayisi, (
    f"Olgu biniş toplamı ({int(olgu_binis_toplam)}) temiz kayıt sayısına ({temiz_kayit_sayisi}) eşit değil (D-01)."
)

# Assert 4: toplam_mesafe toplamı, temiz'deki eşik altı (<= uzun_mesafe_mil) kayıtların toplamıyla tolerans içinde eşit
olgu_mesafe_toplam = float(olgu[OLCU_MESAFE].sum())
beklenen_mesafe_toplam = float(temiz.loc[mesafe_uygun_maske, SUT["mesafe"]].sum())
assert np.isclose(olgu_mesafe_toplam, beklenen_mesafe_toplam, rtol=tol, atol=tol), (
    f"Olgu toplam_mesafe ({olgu_mesafe_toplam}) beklenen temiz mesafe toplamıyla "
    f"({beklenen_mesafe_toplam}) CONFIG toleransı ({tol}) içinde uyuşmuyor (D-16, D-25)."
)

# Assert 5: Anahtarlarda NaN yok; ölçülerde NaN yalnızca kesinti_saatleri içinde ve o saatte tüm bölgelerde
assert olgu[TANE_SUTUNLARI].notna().all().all(), "Olgu anahtar sütunlarında (bolge, zaman) NaN var."
for olcu_sutunu in (OLCU_BINIS, OLCU_MESAFE):
    assert olgu.loc[~kesinti_maskesi, olcu_sutunu].notna().all(), (
        f"Kesinti dışı saatlerde '{olcu_sutunu}' sütununda NaN var (D-02, D-100)."
    )
    if len(kesinti_ts) > 0:
        assert int(kesinti_maskesi.sum()) == len(kesinti_ts) * len(beklenen_bolgeler), (
            "Kesinti saatleri tüm bölgelerde eksiksiz temsil edilmiyor (D-02)."
        )
        assert olgu.loc[kesinti_maskesi, olcu_sutunu].isna().all(), (
            f"Kesinti saatinde '{olcu_sutunu}' sütununda NaN olmayan hücre var (D-02, D-100)."
        )

# Assert 6: Sütun adları ve sırası CONFIG["olap"] sözleşmesiyle birebir aynı (ortalama sütunu yok)
assert list(olgu.columns) == OLGU_SUTUNLARI, (
    f"Olgu sütunları beklenen sırada/adlarda değil: {list(olgu.columns)} != {OLGU_SUTUNLARI} (D-16)."
)

# 5) Betimsel özet · test haftası dahil; betimsel; hiçbir ayara aktarılmaz (D-93)
atlanan_hucre_sayisi = int(olgu[OLCU_BINIS].isna().sum())
print(
    f"Olgu tablosu hazır ✔ (betimsel; hiçbir ayara aktarılmaz, D-93) · shape={olgu.shape} · "
    f"sütunlar={list(olgu.columns)}"
)
print(
    f"  Σ{OLCU_BINIS} = {int(olgu_binis_toplam):,} (= ham Σy = len(temiz)) · "
    f"Σ{OLCU_MESAFE} = {olgu_mesafe_toplam:,.2f} mil"
)
print(
    f"  Mesafe toplamından hariç tutulanlar: >{uzun_mesafe_esigi} mil = {uzun_mesafe_sayisi:,} kayıt "
    f"(binişte korundu, D-25) · eksik mesafe = {mesafe_eksik_sayisi:,} kayıt"
)
print(
    f"  Atlanan (kesinti / NaN) hücre sayısı: {atlanan_hucre_sayisi:,} "
    f"(kesinti saati: {len(kesinti_ts)}; D-02, D-100)"
)

# %% [markdown]
# ## 4.2a · Bölge Boyut Tablosu (`dim_bolge`)
#
# Bu hücre, Adım 3'ten devralınan `bolge_tablosu` ve `lookup` tablolarını gerçek anahtar eşleşmesiyle
# birleştirerek bölge boyutunu oluşturur ve iki ayrı hiyerarşiyi (`bolge → ilce`, `bolge → hizmet_bolgesi`)
# korur (D-11, D-16, D-22). `hacim_katmani` sütunu 1–14 Ocak verisinden Adım 3'te üretilen `hacim_katmani`
# nesnesinden yeniden hesaplanmadan alınır; küme sütunu bu aşamada eklenmez (D-04, D-17, D-106).
# Bazı bölgeler aynı adı taşıdığı için (Corona: 56 ve 57) hiyerarşilerde tekil `bolge_etiketi` ("056 · Corona") kullanılır.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [4.2a] dim_bolge: bolge, bolge_adi, bolge_etiketi, ilce, hizmet_bolgesi, hacim_katmani
#        (D-04, D-11, D-16, D-17, D-22, D-106)
# ════════════════════════════════════════════════════════════════════════════
# 1) Lookup anahtar eşleşmesi ve sütun adları CONFIG + ADIM4_YEREL üzerinden okunur
bolge_esleme = CONFIG["veri"]["bolge_tablosu_sutunlari"]
assert bolge_esleme.get(LOOKUP_ID) == BOLGE, (
    f"Lookup anahtarı '{LOOKUP_ID}', CONFIG['veri']['bolge_tablosu_sutunlari'] içinde '{BOLGE}' "
    f"ile eşleşmiyor (D-11, D-16)."
)
assert lookup[LOOKUP_ID].is_unique, f"lookup tablosunda '{LOOKUP_ID}' anahtarı tekil değil."

zone_kaynak_sutunu = CONFIG["veri"]["bolge_adi_sutunu"]
bolge_adi_sutunu = ADIM4_YEREL["dim_bolge_sutunlari"]["bolge_adi"]
hacim_sutunu = ADIM4_YEREL["dim_bolge_sutunlari"]["hacim_katmani"]
etiket_sutunu = ADIM4_YEREL["dim_bolge_sutunlari"]["bolge_etiketi"]
ilce_sutunu = SUT["ilce"]
hizmet_sutunu = SUT["hizmet_bolgesi"]

DIM_BOLGE_SUTUNLARI = [BOLGE, bolge_adi_sutunu, etiket_sutunu, ilce_sutunu, hizmet_sutunu, hacim_sutunu]

# 2) bolge_tablosu + lookup bölge adı birleştirmesi (küme sütunu eklenmez; Adım 7'ye bırakılır, D-17)
lookup_ad = lookup[[LOOKUP_ID, zone_kaynak_sutunu]].rename(
    columns={zone_kaynak_sutunu: bolge_adi_sutunu}
)
dim_bolge = bolge_tablosu[[BOLGE, ilce_sutunu, hizmet_sutunu]].merge(
    lookup_ad,
    left_on=BOLGE,
    right_on=LOOKUP_ID,
    how="left",
)
if LOOKUP_ID != BOLGE:
    dim_bolge = dim_bolge.drop(columns=[LOOKUP_ID])

# 3) hacim_katmani Adım 3 Series'inden doğrudan eşlenir (1–14 Ocak verisinden; yeniden hesaplanmaz, D-04)
dim_bolge[hacim_sutunu] = dim_bolge[BOLGE].map(hacim_katmani)

# 4) v1.1 · Tekil gösterim etiketi: lookup'ta bazı bölge adları birden çok bölgede aynıdır (ör. Corona: 56 ve 57).
#    Power BI bir hiyerarşiyi ada göre gruplarsa bu bölgeleri tek satırda birleştirir; etiket bölge numarasını taşır
#    ve 3 haneyle yazıldığı için alfabetik sıra bölge numarası sırasıyla aynıdır ("056 · Corona", "057 · Corona").
dim_bolge[etiket_sutunu] = [
    ADIM4_YEREL["bolge_etiketi_bicimi"].format(b, a)
    for b, a in zip(dim_bolge[BOLGE], dim_bolge[bolge_adi_sutunu].astype(str))
]
ayni_adli_bolge_sayisi = int(dim_bolge[bolge_adi_sutunu].duplicated(keep=False).sum())
dim_bolge = dim_bolge[DIM_BOLGE_SUTUNLARI].sort_values(BOLGE).reset_index(drop=True)

# ── dim_bolge doğrulamaları (assert'ler) ───────────────────────────────────
assert len(dim_bolge) == len(bolge_tablosu), (
    f"dim_bolge satır sayısı ({len(dim_bolge)}) bolge_tablosu ({len(bolge_tablosu)}) ile aynı değil."
)
assert dim_bolge[BOLGE].is_unique, "dim_bolge[bolge] anahtarı tekil değil (D-16)."
assert dim_bolge[DIM_BOLGE_SUTUNLARI].notna().all().all(), (
    "dim_bolge içinde eksik (NaN) değer var; lookup veya hacim_katmani eşleşmesi eksik (D-11, D-16)."
)
assert dim_bolge[etiket_sutunu].is_unique, "dim_bolge['bolge_etiketi'] tekil değil; Power BI hiyerarşisi bölgeleri birleştirir."
for metin_sut in (bolge_adi_sutunu, etiket_sutunu, ilce_sutunu, hizmet_sutunu):
    assert dim_bolge[metin_sut].astype("string").str.strip().ne("").all(), (
        f"dim_bolge['{metin_sut}'] sütununda boş metin var (D-11, D-16)."
    )
assert set(dim_bolge[hacim_sutunu].unique()).issubset(set(CONFIG["hacim"]["katman_adlari"])), (
    "dim_bolge hacim katmanı değerleri CONFIG['hacim']['katman_adlari'] dışında (D-04)."
)
katman_sirasi = list(CONFIG["hacim"]["katman_adlari"])
dim_katman_sayim = dim_bolge[hacim_sutunu].value_counts().reindex(katman_sirasi, fill_value=0)
kaynak_katman_sayim = hacim_katmani.value_counts().reindex(katman_sirasi, fill_value=0)
assert dim_katman_sayim.equals(kaynak_katman_sayim), (
    f"dim_bolge hacim katmanı sayımları ({dim_katman_sayim.to_dict()}) Adım 3 hacim_katmani "
    f"({kaynak_katman_sayim.to_dict()}) ile uyuşmuyor (D-04, D-106)."
)
assert (
    dim_bolge.set_index(BOLGE)[hacim_sutunu]
    .equals(hacim_katmani.reindex(dim_bolge[BOLGE]))
), "dim_bolge içindeki bölge → hacim_katmani eşleşmesi Adım 3 Series'i ile birebir aynı değil (D-04)."
assert "kume" not in dim_bolge.columns, "D-17 gereği Adım 4'te dim_bolge içine küme sütunu eklenmez."
assert list(dim_bolge.columns) == DIM_BOLGE_SUTUNLARI, "dim_bolge sütun sırası/adları beklenenle aynı değil."

print(
    f"dim_bolge hazır ✔ · shape={dim_bolge.shape} · sütunlar={list(dim_bolge.columns)} · "
    f"hacim_katmani={dim_katman_sayim.to_dict()}"
)
print(
    f"  Aynı adı taşıyan bölge: {ayni_adli_bolge_sayisi} · Power BI hiyerarşilerinde tekil '{etiket_sutunu}' "
    f"kullanılır (ör. {dim_bolge[etiket_sutunu].iloc[0]!r})"
)

# %% [markdown]
# ## 4.2b · Zaman Boyut Tablosu (`dim_zaman`)
#
# Bu hücre, `ham` ızgarasındaki benzersiz saat anahtarlarından New York yerel saatini dönüştürmeden zaman
# boyutunu (`saat → tarih → hafta`) ve takvim etiketlerini üretir (D-10, D-16, D-22, D-92). Hafta sonu,
# resmî tatil ve dönem (`Isınma`, `Eğitim + Doğrulama`, `Test`) sınırları doğrudan `CONFIG["takvim"]` ve
# `CONFIG["bolme"]` üzerinden okunur; test haftası etiketi yalnız betimsel gösterim içindir ve hiçbir
# ayara aktarılmaz (D-05, D-93).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [4.2b] dim_zaman: zaman, tarih, saat, haftanin_gunu, gun_adi, hafta,
#        hafta_sonu, tatil, donem (D-05, D-10, D-16, D-22, D-92, D-93)
#        betimsel; hiçbir ayara aktarılmaz (D-93)
# ════════════════════════════════════════════════════════════════════════════
tk = CONFIG["takvim"]
blm = CONFIG["bolme"]
saat_kovasi = CONFIG["veri"]["saat_kovasi"]

tarih_sut = ADIM4_YEREL["dim_zaman_sutunlari"]["tarih"]
gun_adi_sut = ADIM4_YEREL["dim_zaman_sutunlari"]["gun_adi"]
hafta_sut = ADIM4_YEREL["dim_zaman_sutunlari"]["hafta"]
donem_sut = ADIM4_YEREL["dim_zaman_sutunlari"]["donem"]

saat_sut = tk["saat"]
haftanin_gunu_sut = tk["haftanin_gunu"]
hafta_sonu_sut = tk["hafta_sonu"]
tatil_sut = tk["tatil"]

DIM_ZAMAN_SUTUNLARI = [
    ZAMAN, tarih_sut, saat_sut, haftanin_gunu_sut,
    gun_adi_sut, hafta_sut, hafta_sonu_sut, tatil_sut, donem_sut,
]

# 1) Benzersiz zaman anahtarları ham[ZAMAN] üzerinden sıralı alınır; saat dilimi dönüştürülmez (D-92)
dim_zaman = pd.DataFrame({
    ZAMAN: ham[ZAMAN].drop_duplicates().sort_values().reset_index(drop=True)
})

# 2) Takvim alanları: sabit tarih/gün kümesi yazmadan CONFIG["takvim"] ve ADIM4_YEREL okunur (D-10)
dim_zaman[tarih_sut] = dim_zaman[ZAMAN].dt.normalize()
dim_zaman[saat_sut] = dim_zaman[ZAMAN].dt.hour.astype("int64")
dim_zaman[haftanin_gunu_sut] = dim_zaman[ZAMAN].dt.dayofweek.astype("int64")       # Pazartesi = 0
dim_zaman[gun_adi_sut] = dim_zaman[haftanin_gunu_sut].map(ADIM4_YEREL["gun_adlari_tr"])
dim_zaman[hafta_sut] = dim_zaman[ZAMAN].dt.isocalendar().week.astype("int64")      # ONAYLANDI 2026-12-09: D-111 (ISO hafta; 1 Ocak 2024 Pazartesi → 1. hafta = 1–7 Ocak)
dim_zaman[hafta_sonu_sut] = dim_zaman[haftanin_gunu_sut].isin(tk["hafta_sonu_gunleri"]).astype("int64")

tatil_gunleri = pd.to_datetime(list(tk["tatil_gunleri"])).normalize()
dim_zaman[tatil_sut] = dim_zaman[tarih_sut].isin(tatil_gunleri).astype("int64")

# 3) Dönem etiketi: CONFIG["bolme"] sınırları iki uç dahil (inclusive="both") uygulanır (D-05)
#    Test haftası etiketi betimsel; hiçbir ayara aktarılmaz (D-93)
donem_serisi = pd.Series(pd.NA, index=dim_zaman.index, dtype="object")
donem_eslesme_sayisi = pd.Series(0, index=dim_zaman.index, dtype="int64")
for blok_anahtar, donem_etiketi in ADIM4_YEREL["donem_etiketleri"].items():
    bas, bit = blm[blok_anahtar]
    maske = dim_zaman[ZAMAN].between(bas, bit, inclusive="both")
    donem_eslesme_sayisi = donem_eslesme_sayisi + maske.astype("int64")
    donem_serisi = donem_serisi.mask(maske, donem_etiketi)
dim_zaman[donem_sut] = donem_serisi

dim_zaman = dim_zaman[DIM_ZAMAN_SUTUNLARI]

# ── dim_zaman doğrulamaları (assert'ler) ───────────────────────────────────
beklenen_saatler_zaman = pd.date_range(
    CONFIG["izgara"]["baslangic"],
    CONFIG["izgara"]["bitis"],
    freq=saat_kovasi,
)
assert dim_zaman[ZAMAN].is_unique, "dim_zaman[zaman] anahtarı tekil değil (D-16)."
assert dim_zaman[ZAMAN].dt.tz == ham[ZAMAN].dt.tz, (
    "dim_zaman saat dilimi ham[ZAMAN] ile aynı değil; saat dilimi dönüştürülmemeli (D-92)."
)
assert pd.Index(dim_zaman[ZAMAN]).equals(beklenen_saatler_zaman), (
    "dim_zaman tam saat kapsamını (izgara baslangic–bitis) eksiksiz ve sıralı temsil etmiyor (D-02)."
)
assert dim_zaman[DIM_ZAMAN_SUTUNLARI].notna().all().all(), "dim_zaman içinde eksik (NaN) değer var."
assert dim_zaman[saat_sut].between(0, 23).all(), "saat alanı 0–23 aralığı dışında değer içeriyor (D-10)."
assert dim_zaman[haftanin_gunu_sut].between(0, 6).all(), "haftanin_gunu 0–6 aralığı dışında değer içeriyor (D-10)."
assert set(dim_zaman[hafta_sonu_sut].unique()).issubset({0, 1}), "hafta_sonu 0/1 dışında değer içeriyor (D-10)."
assert set(dim_zaman[tatil_sut].unique()).issubset({0, 1}), "tatil 0/1 dışında değer içeriyor (D-10)."
assert (donem_eslesme_sayisi == 1).all(), (
    f"dim_zaman içinde boşta kalan ({int((donem_eslesme_sayisi == 0).sum())}) veya "
    f"birden çok döneme atanan ({int((donem_eslesme_sayisi > 1).sum())}) saat var (D-05)."
)
donem_saat_ozeti = {}
for blok_anahtar, donem_etiketi in ADIM4_YEREL["donem_etiketleri"].items():
    bas, bit = blm[blok_anahtar]
    beklenen_blok_saat = len(pd.date_range(bas, bit, freq=saat_kovasi))
    gercek_blok_saat = int((dim_zaman[donem_sut] == donem_etiketi).sum())
    assert gercek_blok_saat == beklenen_blok_saat, (
        f"'{donem_etiketi}' dönemi saat sayısı ({gercek_blok_saat}) CONFIG['bolme']['{blok_anahtar}'] "
        f"aralığıyla ({beklenen_blok_saat}) uyuşmuyor (D-05)."
    )
    donem_saat_ozeti[donem_etiketi] = gercek_blok_saat
assert list(dim_zaman.columns) == DIM_ZAMAN_SUTUNLARI, "dim_zaman sütun sırası/adları beklenenle aynı değil."

print(
    f"dim_zaman hazır ✔ (betimsel; hiçbir ayara aktarılmaz, D-93) · shape={dim_zaman.shape} · "
    f"sütunlar={list(dim_zaman.columns)}"
)
print(f"  Dönem saat dağılımı: {donem_saat_ozeti} · tatil saati: {int(dim_zaman[tatil_sut].sum())}")

# %% [markdown]
# ## 4.2c · Ayarlar Tablosu (`ayarlar`) ve Yıldız Şeması Anahtar Doğrulaması
#
# Bu hücre, Power BI'da diğer tablolarla ilişkisiz kalacak tek satırlı `ayarlar` tablosunu `CONFIG`'teki
# seyrek hücre üst sınırı ve sürüm bilgisinden üretir (D-22, D-23). Ardından olgu tablosundaki tüm bölge
# ve zaman anahtarlarının boyut tablolarında eksiksiz ve tekil biçimde bulunduğunu yıldız şeması
# (star schema) bütünlüğü açısından doğrular (H04 ders notu, s.14–15; D-16).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [4.2c] ayarlar (tek satırlı, ilişkisiz) ve yıldız şeması bütünlük denetimi
#        (D-16, D-22, D-23)
# ════════════════════════════════════════════════════════════════════════════
# 1) Tek satırlı ayarlar tablosu: her iki alan da CONFIG'te açıkça tanımlıdır (Parça 0 doğrulaması).
#    Power BI'da diğer tablolarla ilişkisiz kalır; DAX seyrek hücre eşiğini buradan okur (D-22, D-23).
_ayar_esik_ad, _ayar_surum_ad = ADIM4_YEREL["ayarlar_sutunlari"]
ayarlar = pd.DataFrame([{
    _ayar_esik_ad: CONFIG["olap"]["seyrek_hucre_ust"],
    _ayar_surum_ad: CONFIG["CONFIG_SURUM"],
}])  # ONAYLANDI 2026-12-09: D-112 (tek satırlı, Power BI'da ilişkisiz ayarlar tablosu)

# 2) ayarlar tablosu denetimi
assert len(ayarlar) == 1, f"ayarlar tablosu tek satırlı olmalı; mevcut satır sayısı: {len(ayarlar)}."
assert list(ayarlar.columns) == list(ADIM4_YEREL["ayarlar_sutunlari"]), (
    f"ayarlar sütunları beklenenle uyuşmuyor: {list(ayarlar.columns)}."
)
assert ayarlar["seyrek_hucre_ust"].iloc[0] == CONFIG["olap"]["seyrek_hucre_ust"], (
    "ayarlar['seyrek_hucre_ust'] değeri CONFIG['olap']['seyrek_hucre_ust'] ile aynı değil (D-23)."
)
assert ayarlar["CONFIG_SURUM"].iloc[0] == CONFIG["CONFIG_SURUM"], (
    "ayarlar['CONFIG_SURUM'] değeri CONFIG['CONFIG_SURUM'] ile aynı değil."
)
assert ayarlar.notna().all().all(), "ayarlar tablosunda eksik (NaN) değer var."

# 3) Yıldız şeması referans bütünlüğü: olgu anahtarları boyut tablolarında eksiksiz bulunur
olgu_bolge_kumesi = set(olgu[BOLGE].unique())
dim_bolge_kumesi = set(dim_bolge[BOLGE].unique())
assert olgu_bolge_kumesi.issubset(dim_bolge_kumesi), (
    f"olgu içinde dim_bolge'de bulunmayan bölge anahtarı var: {sorted(olgu_bolge_kumesi - dim_bolge_kumesi)}."
)
assert olgu_bolge_kumesi == dim_bolge_kumesi, (
    f"olgu ve dim_bolge bölge kümeleri birebir örtüşmüyor: "
    f"fark={sorted(olgu_bolge_kumesi ^ dim_bolge_kumesi)} (D-02, D-16)."
)

olgu_zaman_kumesi = set(olgu[ZAMAN].unique())
dim_zaman_kumesi = set(dim_zaman[ZAMAN].unique())
assert olgu_zaman_kumesi.issubset(dim_zaman_kumesi), (
    f"olgu içinde dim_zaman'da bulunmayan zaman anahtarı var: {len(olgu_zaman_kumesi - dim_zaman_kumesi)}."
)
assert olgu_zaman_kumesi == dim_zaman_kumesi, (
    f"olgu ve dim_zaman zaman kümeleri birebir örtüşmüyor: "
    f"fark={len(olgu_zaman_kumesi ^ dim_zaman_kumesi)} (D-02, D-16)."
)

print(
    f"ayarlar hazır ✔ · shape={ayarlar.shape} · değerler={ayarlar.iloc[0].to_dict()}"
)
print(
    f"Yıldız şeması bütünlüğü ✔ · olgu={olgu.shape} · dim_bolge={dim_bolge.shape} · "
    f"dim_zaman={dim_zaman.shape} · ayarlar={ayarlar.shape}"
)

# %% [markdown]
# ## 4.3 · Beş OLAP İşleminin Pandas Özetleri
#
# Bu hücre, yıldız şeması (`olgu`, `dim_bolge`, `dim_zaman`) üzerinde D-16'da tanımlanan beş OLAP
# işlemini (Roll-up, Drill-down, Slice, Dice, Pivot) Power BI'daki ilk iki sayfayla sayı sayı
# karşılaştırılabilecek biçimde üretir (H04 ders notu, s.18–20; D-16, D-22). Drill-down günü (D-109) ve
# Dice akşam saatleri (D-110) grubun 9 Aralık'ta onayladığı kararlardır; değerler CONFIG v1.3'e taşınana
# kadar `ADIM4_YEREL`'den okunur. Test haftasını
# içeren bütün hesaplar betimseldir; hiçbir ayara aktarılmaz (D-93). Ocak 2024'te her gün adı aynı sayıda
# geçmediği için pivotta toplamın yanında gün sayısı ve günlük ortalama da verilir.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [4.3] Beş OLAP işlemi: Roll-up, Drill-down, Slice, Dice, Pivot
#       (H04 s.18–20; D-05, D-10, D-16, D-22, D-23, D-93)
#       Betimseldir; hiçbir ayara aktarılmaz (D-93).
# ════════════════════════════════════════════════════════════════════════════
from IPython.display import display

# 1) Sütun ve sözleşme adları CONFIG, SUT ve ADIM4_YEREL'den okunur (sabit yazılmaz)
OLCU_BINIS, OLCU_MESAFE = CONFIG["olap"]["olculer"]
ilce_sut = SUT["ilce"]
tarih_sut = ADIM4_YEREL["dim_zaman_sutunlari"]["tarih"]
saat_sut = CONFIG["takvim"]["saat"]
haftanin_gunu_sut = CONFIG["takvim"]["haftanin_gunu"]
donem_sut = ADIM4_YEREL["dim_zaman_sutunlari"]["donem"]
tol = CONFIG["denetim"]["tolerans"]
seyrek_ust = CONFIG["olap"]["seyrek_hucre_ust"]


def _oranli_ort_mesafe(toplam_mesafe, toplam_binis):
    """Power BI DAX DIVIDE([Toplam mesafe], [Biniş]) karşılığı (D-16).
    Yalnız özet düzeyinde toplanan pay / toplanan payda ile hesaplanır; olgu tablosuna konmaz."""
    return np.where(toplam_binis > 0, toplam_mesafe / toplam_binis, np.nan)


# 2) Yıldız şeması birleşimi: tane korunumu için many_to_one zorunlu (çoğalan kayıt/tane karışıklığı engellenir)
olap_birlesik = (
    olgu
    .merge(dim_bolge, on=BOLGE, how="left", validate="many_to_one")
    .merge(dim_zaman, on=ZAMAN, how="left", validate="many_to_one")
)
assert len(olap_birlesik) == len(olgu), (
    f"Yıldız şeması birleşiminde satır sayısı değişti: {len(olap_birlesik)} != {len(olgu)} (H04 s.13, D-16)."
)
assert olap_birlesik[OLCU_BINIS].sum() == olgu[OLCU_BINIS].sum(), (
    "Birleşim sonrası toplam biniş olgu tablosuyla uyuşmuyor (tane karışıklığı / çoğalan kayıt riski)."
)
assert np.isclose(olap_birlesik[OLCU_MESAFE].sum(), olgu[OLCU_MESAFE].sum(), rtol=tol, atol=tol), (
    "Birleşim sonrası toplam mesafe olgu tablosuyla tolerans içinde uyuşmuyor."
)

# ── 1) ROLL-UP: bölge → ilçe düzeyine toplam biniş ve toplam mesafe (D-16) ──
#    Ayın tamamı (test haftası dahil): betimseldir; hiçbir ayara aktarılmaz (D-93).
olap_rollup = (
    olap_birlesik
    .groupby(ilce_sut, as_index=False)[[OLCU_BINIS, OLCU_MESAFE]]
    .sum()
    .sort_values([OLCU_BINIS, ilce_sut], ascending=[False, True])
    .reset_index(drop=True)
)
olap_rollup["ort_mesafe_mil"] = _oranli_ort_mesafe(olap_rollup[OLCU_MESAFE], olap_rollup[OLCU_BINIS])
olap_rollup["binis_payi_%"] = 100.0 * olap_rollup[OLCU_BINIS] / olap_rollup[OLCU_BINIS].sum()

assert olap_rollup[OLCU_BINIS].sum() == olgu[OLCU_BINIS].sum(), (
    "Roll-up ilçe biniş toplamı olgu toplamına eşit değil (D-16)."
)
assert np.isclose(olap_rollup[OLCU_MESAFE].sum(), olgu[OLCU_MESAFE].sum(), rtol=tol, atol=tol), (
    "Roll-up ilçe mesafe toplamı olgu toplamına eşit değil (D-16)."
)
assert set(olap_rollup[ilce_sut]) == set(dim_bolge[ilce_sut].unique()), (
    "Roll-up tablosu dim_bolge içindeki tüm ilçeleri kapsamıyor (D-16)."
)

# ── 2) DRILL-DOWN: seçilen gün için saatlik biniş (D-16) ───────────────────
#    Gün D-109'la onaylandı (9 Aralık); CONFIG v1.3'e taşınana kadar ADIM4_YEREL'den okunur.
drill_gun = pd.Timestamp(ADIM4_YEREL["drill_down_gunu"]).normalize()  # ONAYLANDI 2026-12-09: D-109
assert drill_gun in set(dim_zaman[tarih_sut]), (
    f"Seçilen drill-down günü ({drill_gun.date()}) dim_zaman içinde bulunmuyor (D-109)."
)
# v1.3 · D-109'un kendi koşulları: hafta içi, tatil değil, test haftası dışında
_t_bas, _t_bit = CONFIG["bolme"]["test"]
assert not (_t_bas.normalize() <= drill_gun <= _t_bit.normalize()), "D-109: drill-down günü test haftasında olamaz."
assert drill_gun.dayofweek not in CONFIG["takvim"]["hafta_sonu_gunleri"], "D-109: drill-down günü hafta içi olmalı."
assert drill_gun not in pd.to_datetime(list(CONFIG["takvim"]["tatil_gunleri"])).normalize(), "D-109: tatil günü olamaz."
beklenen_gun_saatleri = sorted(dim_zaman.loc[dim_zaman[tarih_sut] == drill_gun, saat_sut].unique())

olap_drilldown = (
    olap_birlesik[olap_birlesik[tarih_sut] == drill_gun]
    .groupby(saat_sut, as_index=False)[[OLCU_BINIS, OLCU_MESAFE]]
    .sum()
    .set_index(saat_sut)
    .reindex(beklenen_gun_saatleri, fill_value=0.0)
    .reset_index()
)
olap_drilldown["ort_mesafe_mil"] = _oranli_ort_mesafe(
    olap_drilldown[OLCU_MESAFE], olap_drilldown[OLCU_BINIS]
)

assert len(olap_drilldown) == len(beklenen_gun_saatleri), (
    f"Drill-down saat satırı sayısı ({len(olap_drilldown)}) günün beklenen saat sayısına "
    f"({len(beklenen_gun_saatleri)}) eşit değil."
)
assert olap_drilldown[OLCU_BINIS].sum() == olap_birlesik.loc[
    olap_birlesik[tarih_sut] == drill_gun, OLCU_BINIS
].sum(), "Drill-down saatlik toplamı seçilen günün toplam binişine eşit değil."

# ── 3) SLICE: yalnızca test haftası (ilçe toplamları ve şehir toplamı) ─────
#    Dönem sınırı doğrudan CONFIG["bolme"]["test"] üzerinden alınır (D-05, D-16).
#    Betimseldir; hiçbir ayara aktarılmaz (D-93).
test_bas, test_bit = CONFIG["bolme"]["test"]
test_etiketi = ADIM4_YEREL["donem_etiketleri"]["test"]
slice_maske_config = olap_birlesik[ZAMAN].between(test_bas, test_bit, inclusive="both")
slice_maske_dim = olap_birlesik[donem_sut] == test_etiketi
assert slice_maske_config.equals(slice_maske_dim), (
    "Test haftası CONFIG['bolme']['test'] filtresi ile dim_zaman['donem'] etiketi birebir örtüşmüyor (D-05)."
)

olap_slice_ilce = (
    olap_birlesik[slice_maske_config]
    .groupby(ilce_sut, as_index=False)[[OLCU_BINIS, OLCU_MESAFE]]
    .sum()
    .sort_values([OLCU_BINIS, ilce_sut], ascending=[False, True])
    .reset_index(drop=True)
)
olap_slice_ilce["ort_mesafe_mil"] = _oranli_ort_mesafe(
    olap_slice_ilce[OLCU_MESAFE], olap_slice_ilce[OLCU_BINIS]
)
olap_slice_ilce["binis_payi_%"] = 100.0 * olap_slice_ilce[OLCU_BINIS] / olap_slice_ilce[OLCU_BINIS].sum()

olap_slice_sehir = pd.DataFrame([{
    "kapsam": f"Şehir toplamı ({test_etiketi}: {test_bas.date()} – {test_bit.date()})",
    OLCU_BINIS: olap_slice_ilce[OLCU_BINIS].sum(),
    OLCU_MESAFE: olap_slice_ilce[OLCU_MESAFE].sum(),
    "ort_mesafe_mil": float(_oranli_ort_mesafe(
        olap_slice_ilce[OLCU_MESAFE].sum(), olap_slice_ilce[OLCU_BINIS].sum()
    )),
}])

assert olap_slice_ilce[OLCU_BINIS].sum() == olap_slice_sehir[OLCU_BINIS].iloc[0], (
    "Slice ilçe toplamlarının toplamı şehir toplamına eşit değil."
)
assert olap_slice_ilce[OLCU_BINIS].sum() == olgu.loc[
    olgu[ZAMAN].between(test_bas, test_bit, inclusive="both"), OLCU_BINIS
].sum(), "Slice toplamı olgu tablosunun test haftası toplamıyla uyuşmuyor (D-05, D-16)."

# ── 4) DICE: Manhattan × akşam saatleri (D-16) ─────────────────────────────
#    Akşam = 16, 17, 18, 19 ve 20 saat kovaları, iki uç dahil (inclusive="both") = 16:00–20:59
#    (D-110, 9 Aralık'ta onaylandı; D-17'nin 16–20 dilimiyle aynı). CONFIG v1.3'e taşınana kadar ADIM4_YEREL'den okunur.
#    Ayın tamamını kapsar (test haftası dahil): betimseldir; hiçbir ayara aktarılmaz (D-93).
dice_ilce = ADIM4_YEREL["dice_ilce"]
dice_bas, dice_bit = ADIM4_YEREL["dice_aksam_saatleri"]  # ONAYLANDI 2026-12-09: D-110
assert (dice_bas, dice_bit) in [tuple(x) for x in CONFIG["kumeleme"]["zaman_dilimleri"]], (
    "D-110: akşam saatleri D-17'nin zaman dilimlerinden biriyle uyuşmuyor (iki kaynak ayrıştı)."
)
assert dice_ilce in set(dim_bolge[ilce_sut].unique()), (
    f"ADIM4_YEREL['dice_ilce'] ('{dice_ilce}') dim_bolge içinde bulunmuyor (D-16)."
)
assert 0 <= dice_bas <= dice_bit <= 23, (
    f"ADIM4_YEREL['dice_aksam_saatleri'] geçersiz saat aralığı: ({dice_bas}, {dice_bit}) (D-110)."
)

dice_maske = (
    (olap_birlesik[ilce_sut] == dice_ilce)
    & olap_birlesik[saat_sut].between(dice_bas, dice_bit, inclusive="both")
)
beklenen_dice_saatleri = list(range(dice_bas, dice_bit + 1))

olap_dice = (
    olap_birlesik[dice_maske]
    .groupby([ilce_sut, saat_sut], as_index=False)[[OLCU_BINIS, OLCU_MESAFE]]
    .sum()
    .sort_values(saat_sut)
    .reset_index(drop=True)
)
olap_dice["ort_mesafe_mil"] = _oranli_ort_mesafe(olap_dice[OLCU_MESAFE], olap_dice[OLCU_BINIS])

olap_dice_toplam = pd.DataFrame([{
    "kapsam": f"{dice_ilce} × saat {dice_bas}–{dice_bit} (dahil)",
    OLCU_BINIS: olap_dice[OLCU_BINIS].sum(),
    OLCU_MESAFE: olap_dice[OLCU_MESAFE].sum(),
    "ort_mesafe_mil": float(_oranli_ort_mesafe(
        olap_dice[OLCU_MESAFE].sum(), olap_dice[OLCU_BINIS].sum()
    )),
}])

# Seyrek hücre bilgi notu (D-23, D-113 · ONAYLANDI 2026-12-09): Power BI'da [Biniş (gösterim)] 1..seyrek_hucre_ust
# değerini hangi düzeyde olursa olsun gizler (BLANK), 0'ı gösterir. Aşağıdaki iki sayı bu dilimde gizlenecek hücreleri
# sayar: bölge × saat ayrıntısına inildiğinde ve görselin kendi (ilçe × saat) hücrelerinde.
dice_ham_hucre = olap_birlesik.loc[dice_maske, OLCU_BINIS]
dice_seyrek_detay_sayisi = int(((dice_ham_hucre >= 1) & (dice_ham_hucre <= seyrek_ust)).sum())
dice_seyrek_gorsel_sayisi = int(((olap_dice[OLCU_BINIS] >= 1) & (olap_dice[OLCU_BINIS] <= seyrek_ust)).sum())

assert list(olap_dice[saat_sut]) == beklenen_dice_saatleri, (
    f"Dice saat ekseni beklenen aralıkla ({beklenen_dice_saatleri}) uyuşmuyor (D-110)."
)
assert olap_dice[OLCU_BINIS].sum() == olap_birlesik.loc[dice_maske, OLCU_BINIS].sum(), (
    "Dice saatlik toplamı filtrelenen olgu dilimiyle uyuşmuyor."
)

# ── 5) PIVOT: ilçe × haftanın günü toplam biniş tablosu (D-16) ─────────────
#    Gün sıralaması haftanin_gunu (0–6) sırasına dayanır; alfabetik sıralama KULLANILMAZ.
#    Ayın tamamını kapsar (test haftası dahil): betimseldir; hiçbir ayara aktarılmaz (D-93).
gun_kodlari = sorted(ADIM4_YEREL["gun_adlari_tr"])
gun_adlari_sirali = [ADIM4_YEREL["gun_adlari_tr"][g] for g in gun_kodlari]

olap_pivot = (
    olap_birlesik
    .pivot_table(
        index=ilce_sut,
        columns=haftanin_gunu_sut,
        values=OLCU_BINIS,
        aggfunc="sum",
        fill_value=0.0,
    )
    .reindex(columns=gun_kodlari, fill_value=0.0)
    .rename(columns=ADIM4_YEREL["gun_adlari_tr"])
)
olap_pivot = olap_pivot.loc[olap_rollup[ilce_sut]]  # satırlar Roll-up ilçe sırasıyla tutarlı

assert list(olap_pivot.columns) == gun_adlari_sirali, (
    f"Pivot gün sütunları 0–6 sırasıyla eşleşmiyor: {list(olap_pivot.columns)} != {gun_adlari_sirali}."
)
assert olap_pivot.to_numpy().sum() == olgu[OLCU_BINIS].sum(), (
    "Pivot tablosundaki tüm hücrelerin toplamı olgu biniş toplamına eşit değil (D-16)."
)
assert np.allclose(
    olap_pivot.sum(axis=1).to_numpy(),
    olap_rollup.set_index(ilce_sut).loc[olap_pivot.index, OLCU_BINIS].to_numpy(),
    rtol=tol, atol=tol,
), "Pivot satır toplamları Roll-up ilçe toplamlarıyla uyuşmuyor."

# v1.1 · Gün sayısı ve günlük ortalama: bir gün adının ayda kaç kez geçtiği dim_zaman'dan sayılır (elle yazılmaz).
#        Ocak 2024'te Pazartesi–Çarşamba 5, öteki günler 4 kez geçer; yalnız toplam bu günleri yapay olarak yoğun
#        gösterir. Günlük ortalama = toplam ÷ gün sayısı (Power BI: [Günlük ortalama biniş]).
gun_sayisi = dim_zaman.groupby(haftanin_gunu_sut)[tarih_sut].nunique().reindex(gun_kodlari)
assert gun_sayisi.notna().all() and int(gun_sayisi.sum()) == dim_zaman[tarih_sut].nunique(), (
    "Gün adlarının ayda geçme sayıları ayın gün sayısıyla tutarsız (D-10)."
)
olap_pivot_gunluk = olap_pivot / gun_sayisi.to_numpy()
assert np.isclose(
    (olap_pivot_gunluk * gun_sayisi.to_numpy()).to_numpy().sum(), olap_pivot.to_numpy().sum(), rtol=tol, atol=tol
), "Günlük ortalama pivotu toplam pivotuna geri dönmüyor."
gun_sayisi_tablosu = gun_sayisi.rename(index=ADIM4_YEREL["gun_adlari_tr"]).rename("gun_sayisi").to_frame().T

# ── Gösterim (betimsel; hiçbir ayara aktarılmaz, D-93) ─────────────────────
print("── 1) ROLL-UP · İlçe düzeyinde toplam biniş ve mesafe (Betimseldir; hiçbir ayara aktarılmaz, D-93) ──")
display(olap_rollup.round({OLCU_MESAFE: 2, "ort_mesafe_mil": 3, "binis_payi_%": 2}))

print(f"\n── 2) DRILL-DOWN · Seçilen gün: {drill_gun.date()} (D-109) ──")
display(olap_drilldown.round({OLCU_MESAFE: 2, "ort_mesafe_mil": 3}))

print("\n── 3) SLICE · Yalnızca test haftası (Betimseldir; hiçbir ayara aktarılmaz, D-93) ──")
display(olap_slice_ilce.round({OLCU_MESAFE: 2, "ort_mesafe_mil": 3, "binis_payi_%": 2}))
display(olap_slice_sehir.round({OLCU_MESAFE: 2, "ort_mesafe_mil": 3}))

print(
    f"\n── 4) DICE · {dice_ilce} × akşam saatleri {dice_bas}–{dice_bit} dahil "
    f"(D-110 · Betimseldir; hiçbir ayara aktarılmaz, D-93) ──"
)
display(olap_dice.round({OLCU_MESAFE: 2, "ort_mesafe_mil": 3}))
display(olap_dice_toplam.round({OLCU_MESAFE: 2, "ort_mesafe_mil": 3}))
print(
    f"  Not (D-23, D-113): Power BI'da [Biniş (gösterim)] 1–{seyrek_ust} değerini her düzeyde gizler, 0'ı gösterir. "
    f"Bu dilimin bölge × saat ayrıntısında {dice_seyrek_detay_sayisi:,} hücre gizlenir; görseldeki ilçe × saat "
    f"hücrelerinde gizlenen: {dice_seyrek_gorsel_sayisi}."
)

print("\n── 5) PIVOT · İlçe × haftanın günü (0–6 sırası · Betimseldir; hiçbir ayara aktarılmaz, D-93) ──")
print("Toplam biniş:")
display(olap_pivot)
print("Gün adının ayda kaç kez geçtiği (toplamı karşılaştırmadan önce bakın):")
display(gun_sayisi_tablosu)
print("Günlük ortalama biniş = toplam ÷ gün sayısı (Power BI: [Günlük ortalama biniş]):")
display(olap_pivot_gunluk.round(1))

# %% [markdown]
# ## 4.3b · Rapor notu ve Power BI kontrolündeki ek sayılar
#
# Rapor notunda ve Power BI kontrol sorgusunda kullanılan, 4.3'ün tablolarında olmayan sayıları yazdırır:
# seyrek hücre sayıları (D-23, D-113), 17 Ocak bölge × saat matrisinde toplamdan kesin geri hesaplanabilen
# gizli hücreler (raporun sınırlılık paragrafı), hizmet bölgesi kırılımı, en yoğun bölgeler, günlük çizgi ve
# saat × gün günlük ortalaması. Hiçbir şey öğrenmez; test haftasını içeren sayılar betimseldir (D-93).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [4.3b] Rapor notu ve Power BI kontrol listesindeki ek sayılar · betimsel; hiçbir ayara aktarılmaz (D-93)
# ════════════════════════════════════════════════════════════════════════════
esik = CONFIG["olap"]["seyrek_hucre_ust"]
_b = olgu[OLCU_BINIS]
print(f"bölge × saat hücresi: 1–{esik} binişli = {int(_b.between(1, esik).sum()):,} · 0 = {int((_b == 0).sum()):,} · toplam = {len(_b):,}")
_bg = olap_birlesik.groupby([BOLGE, tarih_sut])[OLCU_BINIS].sum()
print(f"bölge × gün hücresi: 1–{esik} binişli = {int(_bg.between(1, esik).sum()):,}")
_ay = olgu.groupby(BOLGE)[OLCU_BINIS].sum()
print(f"ay toplamı 1–{esik} olan bölge = {int(_ay.between(1, esik).sum())} · binişsiz bölge = {int((_ay == 0).sum())}")

# P2.6 · 17 Ocak bölge × saat matrisi; satır/sütun toplamı görünür ve tek gizli hücre varsa o hücre kesin bulunur
_m = (olap_birlesik[olap_birlesik[tarih_sut] == drill_gun]
      .pivot_table(index=BOLGE, columns=saat_sut, values=OLCU_BINIS, aggfunc="sum"))
_gizli = (_m >= 1) & (_m <= esik)
print(f"{drill_gun.date()} bölge × saat: boş (gizli) = {int(_gizli.values.sum()):,} · 0 = {int((_m == 0).values.sum()):,} · "
      f"{esik + 1} ve üstü = {int((_m > esik).values.sum()):,}")
_satir_tek = (_gizli.sum(axis=1) == 1) & (_m.sum(axis=1) > esik)
_sutun_tek = (_gizli.sum(axis=0) == 1) & (_m.sum(axis=0) > esik)
_satir_cok = (_gizli.sum(axis=1) > 1) & (_m.sum(axis=1) > esik)
print(f"tek gizli hücreli satır (N) = {int(_satir_tek.sum())} · tek gizli hücreli sütun (M) = {int(_sutun_tek.sum())} · "
      f"birden çok gizli hücreli satır = {int(_satir_cok.sum())} · satır toplamı da gizli bölge = {int(_m.sum(axis=1).between(1, esik).sum())}")

# §3–4 · hizmet bölgesi kırılımı, ilçe × hizmet bölgesi bölge sayıları, en yoğun bölgeler
print("İlçe × hizmet bölgesi · biniş:")
display(olap_birlesik.groupby([ilce_sut, SUT["hizmet_bolgesi"]])[OLCU_BINIS].sum().to_frame())
print("İlçe × hizmet bölgesi · bölge sayısı:")
display(dim_bolge.groupby([ilce_sut, SUT["hizmet_bolgesi"]]).size().rename("bolge_sayisi").to_frame())
print("En yoğun 5 bölge (ay toplamı):")
display(olap_birlesik.groupby(etiket_sutunu)[OLCU_BINIS].sum().nlargest(5).to_frame())

# P1.3 · günlük çizgi · P1.4 · saat × gün günlük ortalaması
_gunluk = olap_birlesik.groupby(tarih_sut)[OLCU_BINIS].sum()
print(f"günlük biniş: en düşük {_gunluk.idxmin().date()} {_gunluk.min():,.0f} · en yüksek {_gunluk.idxmax().date()} "
      f"{_gunluk.max():,.0f} · {_gunluk.index[0].date()} {_gunluk.iloc[0]:,.0f}")
_sg = (olap_birlesik.groupby([saat_sut, haftanin_gunu_sut])[OLCU_BINIS].sum()
       .div(gun_sayisi, level=haftanin_gunu_sut))
_ad = ADIM4_YEREL["gun_adlari_tr"]
print(f"saat × gün günlük ortalaması: en yüksek {_ad[_sg.idxmax()[1]]} {_sg.idxmax()[0]:02d}:00 = {_sg.max():,.1f} · "
      f"en düşük {_ad[_sg.idxmin()[1]]} {_sg.idxmin()[0]:02d}:00 = {_sg.min():,.1f}")

# %% [markdown]
# ## 4.4 · Power BI Import Modu İçin CSV ve ZIP Dışa Aktarımı
#
# Bu hücre, yıldız şemasını oluşturan dört tabloyu (`olgu`, `dim_bolge`, `dim_zaman`, `ayarlar`)
# `ADIM4_YEREL` içinde tanımlanan adlarla BOM'lu UTF-8 (Power BI ve Excel Türkçe harfleri doğru tanısın diye),
# nokta ondalık ayırıcı ve başlık satırı içeren CSV
# dosyalarına aktarır ve tek bir ZIP arşivinde toplar (D-22, D-95). Yazılan her CSV dosyasının satır
# sayısı ve sütun sırası diskten geri okunarak doğrulanır; biniş sayısı tam sayı yazılır. Türkçe yerel ayarlı
# Power BI'da nokta ondalık ayırıcısı binlik ayırıcı sanılır ("3.25" → 325); bu yüzden içe aktarmada
# yerel ayar `English (United States)` seçilir (D-16, D-22).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [4.4] CSV ve ZIP dışa aktarımı + dosya bütünlük doğrulaması (D-16, D-22, D-95)
#       Ek kütüphane kullanılmaz: yalnızca pandas, standart kütüphane ve Colab files
# ════════════════════════════════════════════════════════════════════════════
from pathlib import Path
import zipfile

# 1) Klasör ve dosya adları ADIM4_YEREL'den okunur (CONFIG değiştirilmez)
cikti_klasoru = Path(ADIM4_YEREL["cikti_klasoru"])
cikti_klasoru.mkdir(parents=True, exist_ok=True)
csv_adlari = ADIM4_YEREL["csv_dosyalari"]
zip_yolu = cikti_klasoru / ADIM4_YEREL["zip_dosyasi"]

# v1.1: binis_sayisi tam sayı (Int64) yazılır: float "8.0" Türkçe yerel ayarlı Power BI'da 80 okunur; "8" her yerde 8'dir.
#       Bellekteki olgu değişmez (ham ile aynı float64 kalır); yalnız dosyaya yazılan kopya tam sayıdır.
disa_aktarilacaklar = [
    ("olgu", olgu.astype({OLCU_BINIS: "Int64"}), csv_adlari["olgu"]),
    ("dim_bolge", dim_bolge, csv_adlari["bolge"]),
    ("dim_zaman", dim_zaman, csv_adlari["zaman"]),
    ("ayarlar", ayarlar, csv_adlari["ayarlar"]),
]

# 2) CSV dışa aktarımı: BOM'lu UTF-8 (utf-8-sig), başlık satırı, virgül sütun ayırıcı, nokta ondalık ayırıcı
#    (v1.1: BOM, Power BI'ın "Dosya kaynağı"nı 65001 UTF-8 olarak tanımasını sağlar; Isınma, Çarşamba bozulmaz)
yazilan_dosyalar = {}
for nesne_adi, tablo, dosya_adi in disa_aktarilacaklar:
    hedef_yol = cikti_klasoru / dosya_adi
    tablo.to_csv(
        hedef_yol,
        index=False,
        header=True,
        **ADIM4_YEREL["csv_bicimi"],
    )
    yazilan_dosyalar[nesne_adi] = hedef_yol

    # 3) Diskten geri okuma doğrulaması: sütun sırası ve satır sayısı bellekteki tabloyla birebir aynı olmalı
    assert hedef_yol.is_file() and hedef_yol.stat().st_size > 0, (
        f"'{hedef_yol}' dosyası oluşturulamadı veya boş."
    )
    okunan_baslik = pd.read_csv(hedef_yol, nrows=0, **ADIM4_YEREL["csv_bicimi"]).columns.tolist()
    assert okunan_baslik == list(tablo.columns), (
        f"{dosya_adi}: sütun sırası/adları uyuşmuyor ({okunan_baslik} != {list(tablo.columns)})."
    )
    okunan_satir_sayisi = len(pd.read_csv(hedef_yol, usecols=[0], **ADIM4_YEREL["csv_bicimi"]))
    assert okunan_satir_sayisi == len(tablo), (
        f"{dosya_adi}: satır sayısı uyuşmuyor ({okunan_satir_sayisi} != {len(tablo)})."
    )

# 3b) v1.1 · Olgu dosyasının sayıları diskten okunup bellekle karşılaştırılır (Power BI'ın okuyacağı sayılar bunlardır)
geri_olgu = pd.read_csv(cikti_klasoru / csv_adlari["olgu"], **ADIM4_YEREL["csv_bicimi"])
if geri_olgu[OLCU_BINIS].notna().all():
    assert pd.api.types.is_integer_dtype(geri_olgu[OLCU_BINIS]), (
        "binis_sayisi dosyaya tam sayı olarak yazılmamış (\"8.0\" Türkçe yerel ayarda 80 okunur)."
    )
assert int(geri_olgu[OLCU_BINIS].sum()) == int(olgu[OLCU_BINIS].sum()), (
    "Dosyadaki biniş toplamı bellektekiyle aynı değil."
)
assert np.isclose(geri_olgu[OLCU_MESAFE].sum(), olgu[OLCU_MESAFE].sum(), rtol=tol, atol=tol), (
    "Dosyadaki toplam mesafe bellektekiyle aynı değil."
)
del geri_olgu

# 4) Dört CSV dosyasının tek ZIP arşivinde toplanması ve arşiv içeriği doğrulaması
with zipfile.ZipFile(zip_yolu, mode="w", compression=zipfile.ZIP_DEFLATED) as arsiv:
    for _, _, dosya_adi in disa_aktarilacaklar:
        arsiv.write(cikti_klasoru / dosya_adi, arcname=dosya_adi)

assert zip_yolu.is_file() and zip_yolu.stat().st_size > 0, f"'{zip_yolu}' arşivi oluşturulamadı veya boş."
with zipfile.ZipFile(zip_yolu, mode="r") as arsiv:
    arsiv_dosyalari = arsiv.namelist()
beklenen_csv_listesi = [dosya_adi for _, _, dosya_adi in disa_aktarilacaklar]
assert arsiv_dosyalari == beklenen_csv_listesi, (
    f"ZIP içeriği beklenen dört CSV ile eşleşmiyor: {arsiv_dosyalari} != {beklenen_csv_listesi}."
)

print(f"CSV ve ZIP dışa aktarımı tamamlandı · klasör='{cikti_klasoru}' · arşiv='{zip_yolu.name}'")
for nesne_adi, tablo, dosya_adi in disa_aktarilacaklar:
    print(f"  {dosya_adi:<24} ({nesne_adi:<9}) · shape={tablo.shape} · sütunlar={list(tablo.columns)}")
print("  Diskten geri okuma ✔ · olgu dosyasındaki Σbinis_sayisi ve Σtoplam_mesafe bellektekiyle aynı; biniş tam sayı")
print(
    "Power BI yerel ayar notu: CSV'de ondalık ayırıcı '.'. Türkçe yerel ayarlı Power BI'da veriyi almadan önce "
    "Dosya → Seçenekler ve ayarlar → Seçenekler → GEÇERLİ DOSYA → Bölgesel ayarlar → İçeri aktarma yerel ayarı = "
    "İngilizce (Amerika Birleşik Devletleri) seçin (File → Options and settings → Options → CURRENT FILE → "
    "Regional Settings → Locale for import = English (United States))."
)

# 5) Colab yerleşik indirme işlemi (Colab dışı ortamda hata vermeden yerel yolu bildirir)
try:
    from google.colab import files as colab_files  # Colab yerleşik modülü (ek kütüphane değil)
    colab_files.download(str(zip_yolu))
except ImportError:
    print(f"Colab ortamı algılanmadı; arşiv yerel yolda hazır: {zip_yolu.resolve()}")

# %% [markdown]
# ## 4.5 · Adım 4 Devir Özeti (`devir_ozeti_adim4`)
#
# Bu hücre, Adım 4 sonunda üretilen yıldız şeması tablolarının gerçek boyutlarını, sütunlarını, CSV/ZIP
# çıktı adlarını, `CONFIG` sürümünü ve `ADIM4_YEREL` içindeki `CONFIG v1.3` adaylarını tek bir özet
# çıktısında raporlar (D-17, D-22, D-95). Ayrıca `dim_bolge` küme sütununun Adım 7'de nasıl ekleneceğini
# ve Adım 6–8'deki test tahminleri ile anomali tablolarının mevcut şemaya nasıl bağlanacağını belgeler.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [4.5] Adım 4 → Power BI ve Adım 5–8 devir özeti (çalıştırıldığında 9 satır üretir)
# ════════════════════════════════════════════════════════════════════════════
def devir_ozeti_adim4():
    """Adım 4 sonunda gerçek boyut, sütun, dosya, CONFIG sürümü ve şema genişleme özetini yazdırır (D-95)."""
    csv_ad = ADIM4_YEREL["csv_dosyalari"]
    print(f"CONFIG {CONFIG['CONFIG_SURUM']} · Adım 4 (OLAP / Power BI v1) devir özeti · ZIP: {ADIM4_YEREL['zip_dosyasi']}")
    print(f"  olgu      shape={olgu.shape} · sütunlar={list(olgu.columns)} · dosya={csv_ad['olgu']}")
    print(f"  dim_bolge shape={dim_bolge.shape} · sütunlar={list(dim_bolge.columns)} · dosya={csv_ad['bolge']}")
    print(f"  dim_zaman shape={dim_zaman.shape} · sütunlar={list(dim_zaman.columns)} · dosya={csv_ad['zaman']}")
    print(f"  ayarlar   shape={ayarlar.shape} · sütunlar={list(ayarlar.columns)} · dosya={csv_ad['ayarlar']}")
    print(f"  ADIM4_YEREL (CONFIG v1.3'e taşınacak, {len(ADIM4_YEREL)} alan): {list(ADIM4_YEREL.keys())}")
    print("  dim_bolge küme notu (D-17): küme sütunu bu adımda eklenmedi; Adım 7'de aktif bölgelere eklenecek, düşük hacimliler 'kümelenmedi' olacak.")
    print("  Şema genişleme (D-22, Adım 6–8): test_tahminleri (bolge, zaman) → dim_bolge ve dim_zaman'a *:1; saatlik anomali (zaman) → dim_zaman'a *:1.")
    print("  Günlük anomali tablosu dim_zaman[tarih]'e bağlanamaz (her tarih 24 kez geçer, tekil değil); gerekirse ayrı, tekil bir tarih boyutu eklenir.")


devir_ozeti_adim4()
