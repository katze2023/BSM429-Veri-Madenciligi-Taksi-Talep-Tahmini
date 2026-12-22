# GİRDİLER: KuralDefteri v1.1 (1.1, 1.2, H03 kartı, 1.4, 1.5 "Adım 3 · H03", Ek-H03) · VeriSozlesmesi v1.1 · config_denetim v1.1 ([1]–[3]; [4]'ün altı referans fonksiyonu; v1.3'te config_denetim v1.2) · devir_Adim-2 (sürüm belirtilmedi) · Karar Günlüğü v2.1 (istemdeki tam metinler) · Adim2_veri_anlayisi v1.1 (proje dosyası; yalnız nesne adları ve yapısı için) · Adim2_denetim v1 (B1)
# Adim3_on_isleme.py · BSM 429 Veri Madenciliği · k1 (Saatlik talep) · Adım 3: Ön işleme · v1.3
# Güncelleme 2026-12-09: D-108 onaylandı (seçenek A); yalnız işaretler değişti, kodun işleyişi aynı.
# Sürüm v1.1 · 2026-12-09 · ana defter v3'te Adım 2 v1.2'nin ardından tam boyutlu sentetik veriyle sınandı;
#   üç değişiklik: (1) 3.0'a bellek adımı eklendi: Adım 2'nin devretmediği büyük ara nesneler silinir (bu
#   adım olmadan 3.6'nın tepe belleği ≈ 6 GB, sınama ortamında çekirdek düştü; adımla ≈ 3,8 GB). (2) 3.7'ye
#   Karar Günlüğü Tablo 2'deki açık soru eklendi: ayda hiç binişi olmayan ve ilk binişi test haftasında olan
#   bölgeler (yalnız rapor). (3) 3.10 ve 3.11'deki z-skoru satırı kümelemede D-17'ye göre düzeltildi:
#   kümelemenin ölçekleyicisi aktif bölgelerin 8–24 Ocak profillerinden öğrenir; kat yoktur.
# Sürüm v1.2 · 2026-12-09 · P10 denetimi (Gemini) işlendi; sonuçların hiçbiri değişmez: (1) B2: 3.10 girişi,
#   3.9 sonundaki not ve 3.11 satır 17 kümelemenin z-skorunu Adım 7'ye ve D-17'ye göre yazar (küme etiketi
#   tahmin modeline girmez, S8); karar eşiği τ'nun doğrulamada seçildiği açık yazıldı. (2) Önerilen üç assert:
#   kesinti inceleme penceresi ve ÇAA penceresi test haftasından önce biter; her katta eğitimle doğrulama/test
#   arasında boşluk yok. (3) 3.2'nin son satırı sözleşme denetiminin dönüş değerini (True) ekrana basmaz.
#   (4) 3.10 tablosunda z-skoru gerekçesine min-maks'ın aykırıya kırılganlığı eklendi (B4).
# Sürüm v1.3 · 2026-12-09 · CONFIG v1.2: ADIM3_YEREL kaldırıldı; caa_ceyrekleri CONFIG["eda"]'dan,
#   bolge_tablosu_eksik_metinleri ile Adım 2'nin adları (payment_type sütunu ve 0 kodu, Zone) CONFIG["veri"]'den
#   okunur; 3.0 ADIM2_YEREL yerine CONFIG v1.2'yi denetler. Sonuçlar aynı.
# Ana defterde Adım 2'nin hemen ardından, aynı oturumda sırayla çalışır: önce [1] CONFIG, [2] değişiklik
# günlüğü, [3] sozlesme_denetimi ve Adım 2 hücreleri çalışmış olmalıdır. Veri yeniden indirilmez ya da okunmaz.
# "# %%" yeni kod hücresi, "# %% [markdown]" yeni metin hücresidir. Sentetik veriyle sınandı; gerçek veri
# sayıları defter çalışınca çıkar.

# %% [markdown]
# # Adım 3 · Ön İşleme (Data Preprocessing)
#
# **Yürüten ve sunacak grup üyesi:** Fatih Kaya · **Sözleşme sürümü:** `CONFIG v1.2` · **Girdi:** Adım 2'nin nesneleri (aynı oturum)
#
# Bu adım ham yolculuk kayıtlarından hedefi kurar: `y` = bir bölgede bir saat içinde başlayan geçerli
# binişlerin sayısı (D-01). Ardından yönergenin Adım 3 için istediği dört çıktıyı üretir [Yönerge · s.4]:
# eksik değer envanteri ve her eksik sütun için karar, aykırı değer kararı, ölçekleme ve kodlama gerekçesi,
# sızıntı önlemi (hangi adım bölmeden önce, hangisi sonra).
#
# Bu adımda model girdisine giden hiçbir şey veriden öğrenilmez. Ölçekleyici, sınıf sınırı ve taban
# ortalamaları Adım 5'te, bölmeden sonra, her katın eğitim diliminde öğrenilir [H03-ders-notu · s.35–36].
# Burada veriden hesaplanan iki şey var: düşük hacim listesi ve hacim katmanları yalnız 1–14 Ocak'tan
# öğrenilir (D-04); 1,5 × ÇAA taraması yalnız 8–24 Ocak'ta, betimsel olarak yapılır (D-19).
#
# | Hücre | İş | Karar |
# |---|---|---|
# | 3.0 | Adım 2 nesnelerinin denetimi, bellek, parmak izi, kısa adlar, CONFIG v1.2 denetimi | D-95 |
# | 3.1 | Altı referans fonksiyon (config [4]'ten aynen) | D-03, D-04, D-20, D-25, D-100, D-104, D-106 |
# | 3.2 | Hedefin kurulması: kayıt filtreleri → kesinti → tam ızgara → sözleşme denetimi | D-01, D-02, D-03, D-25, D-100, D-104 |
# | 3.3 | Filtre akış tablosu, (a) satırının Adım 2 ile karşılaştırılması | D-104, DÖ-2 |
# | 3.4 | D-20 işaretlemesinin etkisi, mükerrer kayıt | D-20 |
# | 3.5 | Eksik değer envanteri ve kararlar | D-20, D-03 |
# | 3.6 | Duyarlılık sürümleri: kayıt filtresi → ızgara → sözleşme denetimi | D-24, D-25 |
# | 3.6b | Sürüm karşılaştırma tablosu | D-24, D-25 |
# | 3.7 | Düşük hacimli bölgeler ve hacim katmanları | D-04, D-106 |
# | 3.8 | Aykırı değer kararı ve hedefte 1,5 × ÇAA taraması | D-19, D-25 |
# | 3.9 | Zaman bölmesi planı ve k1 soruları | D-05, D-06, D-08–D-10, D-13 |
# | 3.10 | Ölçekleme ve kodlama | D-21, D-11 |
# | 3.11 | Sızıntı önlemi: ön işleme sırası | D-93 |
# | 3.12 | Devir özeti | D-95 |
#
# **Ad notu:** Adım 2'nin devir notunda keşif ızgarası `ham_izgara_eda` adıyla geçiyor. Adım 2 denetimi (B1)
# bunun `kesif_izgarasi` diye yeniden adlandırılmasını önerdi; bu adım `kesif_izgarasi` adını kullanır.
# Defterde eski ad duruyorsa 3.0 hücresi durur ve ne yapılacağını yazar.

# %% [markdown]
# ## 3.0 · Hazırlık
#
# Bu hücre Adım 2'den gelmesi gereken nesnelerin defterde olduğunu denetler ve `kayitlar_ham`'ın parmak
# izini alır; adımın sonunda (3.12) tablonun hiç değişmediği bununla kanıtlanır. Adım 2'nin yalnız kendi
# tabloları için kurduğu, Adım 3'e devretmediği büyük ara nesneler bellekten silinir; devredilenler
# (devir_Adim-2) kalır. Ölçüm sabitlerinin CONFIG v1.2'de olduğu denetlenir (v1.2'den önce `ADIM3_YEREL`; D-95).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [3.0] Hazırlık: Adım 2 nesneleri, bellek, parmak izi, kısa adlar, CONFIG v1.2
# ════════════════════════════════════════════════════════════════════════════
import gc
import numpy as np
import pandas as pd
from IPython.display import display

# 1) Adım 2'den gelen nesneler defterde mi? (Adım 3 veriyi yeniden okumaz)
gereken_nesneler = ["CONFIG", "DEGISIKLIK_GUNLUGU", "sozlesme_denetimi", "kayitlar_ham", "SUT",
                    "lookup", "bolge_tablosu", "kesif_izgarasi", "sure_dk", "eksik_envanteri_df", "birebir_ayni_mi",
                    "n_esli", "n_tam_iptal", "n_kismi_duzeltme"]
eksik_nesneler = [ad for ad in gereken_nesneler if ad not in globals()]
if "kesif_izgarasi" in eksik_nesneler and "ham_izgara_eda" in globals():
    raise NameError("Keşif ızgarası defterde 'ham_izgara_eda' adıyla duruyor. Adım 2 denetiminin (B1) önerdiği "
                    "'kesif_izgarasi' adına Adım 2'de geçin (A2-4, A2-5, A2-12, A2-13 hücreleri), sonra defteri "
                    "baştan çalıştırın (D-95).")
assert not eksik_nesneler, f"Adım 2'den gelmesi gereken nesneler yok: {eksik_nesneler}. Defteri baştan çalıştırın (D-95)."

# 2) Kısa adlar (hepsi CONFIG'ten)
BOLGE, ZAMAN, HEDEF = SUT["bolge"], SUT["zaman"], SUT["hedef"]
DIS_264, DIS_265 = CONFIG["izgara"]["dislanan_bolgeler"]
LOOKUP_ID = [ham_ad for ham_ad, ad in CONFIG["veri"]["bolge_tablosu_sutunlari"].items() if ad == BOLGE][0]  # "LocationID"

# 3) Keşif ızgarası filtresizdir ve hedef adını taşımaz (Adım 2 denetimi, B1)
assert "ham_binis" in kesif_izgarasi.columns and HEDEF not in kesif_izgarasi.columns, \
    "kesif_izgarasi beklenen biçimde değil: sütunlar bolge · zaman · ham_binis olmalı, 'y' olmamalı (B1)."

# 4) Bellek (Colab): Adım 2'nin yalnız kendi tabloları için kurduğu, devretmediği büyük ara nesneler
#    (≥ 100.000 satır) silinir; devir_Adim-2'deki nesneler kalır. Yalnız Adım 3'ün ilk çalışmasında
#    (temiz henüz yokken). Tam boyutlu sentetik denemede bu adım olmadan 3.6'nın tepe belleği ≈ 6 GB'tı.
DEVREDILENLER = {"kayitlar_ham", "lookup", "bolge_tablosu", "kesif_izgarasi", "sure_dk", "eksik_envanteri_df"}
if "temiz" not in globals():
    silinenler = [ad for ad, nesne in list(globals().items())
                  if isinstance(nesne, (pd.DataFrame, pd.Series, pd.Index, np.ndarray)) and np.ndim(nesne) > 0
                  and len(nesne) >= 100_000 and not ad.startswith("_") and ad not in DEVREDILENLER]
    for ad in silinenler:
        del globals()[ad]
    gc.collect()
    print(f"Bellek: Adım 2'nin devretmediği {len(silinenler)} büyük ara nesne silindi: {', '.join(silinenler)}")

# 5) kayitlar_ham'ın parmak izi: 3.12'de değişmediği bununla kanıtlanır
ham_parmak_izi_adim3 = pd.util.hash_pandas_object(kayitlar_ham, index=True).to_numpy()

# 6) CONFIG v1.2: Adım 2–3'ün ölçüm sabitleri CONFIG'te (v1.2'den önce ADIM2_YEREL ve ADIM3_YEREL sözlüklerindeydiler)
assert {"caa_ceyrekleri", "yarim_sent"} <= set(CONFIG["eda"]) and "bolge_tablosu_eksik_metinleri" in CONFIG["veri"], \
    "Defterin [1]–[3] hücreleri CONFIG v1.2'den değil: config_denetim_v1.2'nin [1]–[3] hücrelerini koyup baştan çalıştırın (D-95)."

print(f"CONFIG {CONFIG['CONFIG_SURUM']} · Adım 2 nesneleri hazır ✔ · kayitlar_ham: {kayitlar_ham.shape}")

# %% [markdown]
# ## 3.1 · Referans fonksiyonlar
#
# Bu hücre config_denetim'in [4] hücresindeki altı referans fonksiyonu **olduğu gibi** tanımlar (v1.1 ve v1.2'de aynı);
# testin testi bu tanımlarla geçtiği için yeniden yazılmadı. Fonksiyonlar sabitleri CONFIG'ten okur ve
# yalnız çağrıldıklarında çalışır (D-03, D-04, D-20, D-25, D-100, D-104, D-106).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [3.1] config_denetim [4] hücresinden AYNEN kopyalanan altı referans fonksiyon (v1.1 = v1.2; değiştirilmedi)
# ════════════════════════════════════════════════════════════════════════════
import numpy as np
import pandas as pd


def kayit_filtrele(kayit, surum=None, cfg=None):
    """Adım 3 kayıt filtreleri (D-03, D-20, D-25, D-104). Dönüş: (temiz kayıtlar, filtre akış tablosu).
    Sıra: ay dışı → biniş bölgesi 264/265 → süre ≤ 0 → negatif tutar kuralı → (sürüme göre) sıfır mesafe."""
    cfg = _cfg(cfg)
    s, f, iz = cfg["sutunlar"], cfg["kayit_filtreleri"], cfg["izgara"]
    surum = f["ana_surum"] if surum is None else surum
    v = f["surumler"][surum]
    ilk, son = iz["bolge_araligi"]
    df, akis = kayit.copy(), []

    def cikar(ad, maske):
        nonlocal df
        akis.append((ad, "çıkarıldı", int(maske.sum())))
        df = df[~maske.to_numpy()]

    def sure_dk():
        return (df[s["inis_zamani"]] - df[s["binis_zamani"]]) / pd.Timedelta(1, unit="min")

    def negatif():
        return (df[[s[k] for k in f["negatif_sutunlar"]]] < 0).any(axis=1)

    pu = df[s["binis_zamani"]]
    cikar("ay dışı biniş (D-03)", ~((pu >= cfg["veri"]["ay_baslangic"]) & (pu < cfg["veri"]["ay_bitis"])))
    cikar("biniş bölgesi 264/265 (D-03)", ~df[s["binis_bolgesi"]].between(ilk, son))
    cikar("süre ≤ 0 (D-25)", sure_dk() <= f["sure_alt_siniri_dk"])
    if v["negatif_kurali"] == "hepsini_cikar":
        cikar("negatif tutar, hepsi (duyarlılık sürümü)", negatif())
    else:
        anahtar = [s[k] for k in f["eslesme_anahtari"]]
        neg = negatif()
        # (a) eşleşmesi (DÖ-2): beş alanlık anahtar üzerinden MultiIndex üyeliği, tutar karşılaştırılmaz
        # (denetimdeki merge'den bağımsız yol)
        tablo = df[anahtar]
        poz = pd.MultiIndex.from_frame(tablo[~neg])
        esi_var = pd.Series(pd.MultiIndex.from_frame(tablo).isin(poz), index=df.index) & neg
        cikar("negatif (a): pozitif eşi var → iptal/düzeltme (D-25, DÖ-2)", esi_var)
        neg = negatif()
        gecerli = (sure_dk() > f["sure_alt_siniri_dk"]) & df[s["binis_bolgesi"]].between(ilk, son)
        cikar("negatif (c): doğrulanamayan (D-25)", neg & ~gecerli)
        neg = negatif()
        akis.append(("negatif (b): eşsiz ve geçerli (D-25)", "SAYILDI", int(neg.sum())))
    if v["sifir_mesafe_cikar"]:
        cikar("sıfır mesafe (duyarlılık sürümü)", df[s["mesafe"]] <= 0)
    for k, deger in f["eksik_isaretleri"].items():  # D-20: işaretle, silme
        if s[k] in df.columns:
            df[s[k]] = df[s[k]].mask(df[s[k]] == deger)
    return df, pd.DataFrame(akis, columns=["filtre", "islem", "kayit"])


def kesinti_saatlerini_bul(temiz, cfg=None):
    """D-100: şehir geneli saatlik biniş ≤ kesinti_esigi olan saatler."""
    cfg = _cfg(cfg)
    s, iz = cfg["sutunlar"], cfg["izgara"]
    toplam = temiz[s["binis_zamani"]].dt.floor(cfg["veri"]["saat_kovasi"]).value_counts()
    toplam = toplam.reindex(izgara_saatleri(cfg), fill_value=iz["kayitsiz_hucre"])
    return list(toplam.index[toplam <= iz["kesinti_esigi"]])


def kesinti_inceleme_listesi(temiz, cfg=None):
    """D-100 inceleme raporu (NaN YAPMAZ): saatlik toplamı, aynı günün-saatinin inceleme penceresi
    medyanının kesinti_inceleme_orani katından az olan saatler."""
    cfg = _cfg(cfg)
    s, iz = cfg["sutunlar"], cfg["izgara"]
    toplam = temiz[s["binis_zamani"]].dt.floor(cfg["veri"]["saat_kovasi"]).value_counts()
    toplam = toplam.reindex(izgara_saatleri(cfg), fill_value=iz["kayitsiz_hucre"])
    bas, bit = iz["kesinti_inceleme_penceresi"]
    ref = toplam[(toplam.index >= bas) & (toplam.index <= bit)]
    medyan = ref.groupby(ref.index.hour).median().reindex(toplam.index.hour).to_numpy()
    tablo = pd.DataFrame({"toplam": toplam.to_numpy(), "gunun_saati_medyani": medyan,
                          "oran": toplam.to_numpy() / medyan}, index=toplam.index)
    return tablo[tablo["oran"] < iz["kesinti_inceleme_orani"]]


def izgara_uret(temiz, cfg=None):
    """D-01, D-02, D-92: 263 × 744 tam ızgara; kayıtsız hücre 0; kesinti saati NaN."""
    cfg = _cfg(cfg)
    s, iz = cfg["sutunlar"], cfg["izgara"]
    anahtar = [temiz[s["binis_bolgesi"]].rename(s["bolge"]),
               temiz[s["binis_zamani"]].dt.floor(cfg["veri"]["saat_kovasi"]).rename(s["zaman"])]
    sayim = temiz.groupby(anahtar).size().rename(s["hedef"])
    tam = pd.MultiIndex.from_product([izgara_bolgeleri(cfg), izgara_saatleri(cfg)], names=[s["bolge"], s["zaman"]])
    ham = sayim.reindex(tam, fill_value=iz["kayitsiz_hucre"]).astype("float64").reset_index()
    ham.loc[ham[s["zaman"]].isin(pd.to_datetime(list(iz["kesinti_saatleri"]))), s["hedef"]] = np.nan
    return ham


def dusuk_hacimli_bolgeler(ham, cfg=None):
    """D-04: ölçüm penceresinde saatlik ortalaması eşiğin altında kalan bölgeler."""
    cfg = _cfg(cfg)
    s, h = cfg["sutunlar"], cfg["hacim"]
    ort = ham[ham[s["zaman"]].between(*h["olcum_penceresi"])].groupby(s["bolge"])[s["hedef"]].mean()
    return sorted(ort.index[ort < h["dusuk_hacim_esigi"]])


def hacim_katmanlari(ham, cfg=None):
    """D-04, D-106: ilk n (aktifler içinde ortalamaya göre; eşitlikte küçük bölge no) / orta / düşük."""
    cfg = _cfg(cfg)
    s, h = cfg["sutunlar"], cfg["hacim"]
    ilk_ad, orta_ad, dusuk_ad = h["katman_adlari"]
    ort = ham[ham[s["zaman"]].between(*h["olcum_penceresi"])].groupby(s["bolge"])[s["hedef"]].mean()
    dusuk = set(dusuk_hacimli_bolgeler(ham, cfg))
    sira = sorted((b for b in ort.index if b not in dusuk), key=lambda b: (-ort[b], b))
    ilkler = set(sira[:h["ilk_n"]])
    return pd.Series({b: dusuk_ad if b in dusuk else ilk_ad if b in ilkler else orta_ad for b in ort.index})

# %% [markdown]
# ## 3.2 · Hedefin kurulması: kayıt filtreleri → kesinti → tam ızgara
#
# Bu hücre hedefi kurar: kayıtları D-104 sırasıyla süzer ve D-20 işaretlerini NaN yapar, şehir geneli
# kesinti saatlerini sabit kuralla bulur (D-100), 263 bölge × 744 saatlik ızgarayı sayar (D-01, D-02) ve
# sözleşmeyle denetler. Bu işlemlerin hiçbiri veriden parametre öğrenmez; her kayıt ya da hücre yalnız
# kendine bakar. Bu yüzden bölmeden önce yapılmaları sızıntı değildir [H03-ders-notu · s.35–36].

# %%
# ════════════════════════════════════════════════════════════════════════════
# [3.2] Hedefin kurulması (D-01, D-02, D-03, D-20, D-25, D-100, D-104, DÖ-2)
# ════════════════════════════════════════════════════════════════════════════
# 1) Kayıt filtreleri, sıra D-104: ay dışı → 264/265 → süre ≤ 0 → negatif (a) → (c); sonda D-20 işaretlemesi.
#    kayit_filtrele kayitlar_ham'ın KOPYASI üzerinde çalışır; kayitlar_ham değişmez.
temiz, akis = kayit_filtrele(kayitlar_ham)


def kalan_kayit_ekle(akis_tablosu, n_baslangic):
    """Akış tablosuna kümülatif 'kalan_kayit' sütunu ekler: her 'çıkarıldı' satırı kalan sayıyı azaltır."""
    cikan = akis_tablosu["kayit"].where(akis_tablosu["islem"] == "çıkarıldı", 0)
    return akis_tablosu.assign(kalan_kayit=n_baslangic - cikan.cumsum())


akis = kalan_kayit_ekle(akis, len(kayitlar_ham))
assert akis["kalan_kayit"].iloc[-1] == len(temiz), "Akış tablosunun son 'kalan' sayısı temiz kayıt sayısı değil"

# 2) Kesinti saatleri (D-100): temiz kayıtlarda şehir geneli saatlik biniş ≤ kesinti_esigi.
#    Sabit kural, veriden öğrenmez. Bulunan liste CONFIG'teki listeyle aynı olmalı; değilse DUR.
kesinti_saatleri = kesinti_saatlerini_bul(temiz)
config_kesinti = list(pd.to_datetime(list(CONFIG["izgara"]["kesinti_saatleri"])))
assert set(kesinti_saatleri) == set(config_kesinti), (
    f"DUR (D-100): temiz kayıtlarda şehir geneli biniş ≤ {CONFIG['izgara']['kesinti_esigi']} olan saatler "
    f"{[str(s) for s in kesinti_saatleri]}, CONFIG'teki liste {[str(s) for s in config_kesinti]}. Bu saatler NaN "
    f"olmalı (D-02). Listeyi CONFIG'e yazmak grup onayı ister: CONFIG_SURUM artırılır, değişiklik "
    f"günlüğüne satır eklenir, defter baştan çalıştırılır.")

# 3) İnceleme listesi (D-100): yalnız raporlanır, NaN YAPMAZ.
#    Öğrendiği veri: temiz kayıtların 1–24 Ocak saatlik toplamları, günün saatine göre medyan
#    (CONFIG["izgara"]["kesinti_inceleme_penceresi"]); test haftasını görmez.
assert CONFIG["izgara"]["kesinti_inceleme_penceresi"][1] < CONFIG["bolme"]["test"][0], \
    "Kesinti inceleme penceresi test haftasına giriyor (D-100, D-93)"
kesinti_inceleme = kesinti_inceleme_listesi(temiz)

# 4) Tam ızgara (D-01, D-02, D-92): her bölge × her saat; kaydı olmayan hücre 0; kesinti saati NaN
ham = izgara_uret(temiz)

# 5) Toplam kimliği (Adım 2 denetimi, B1): keşif ızgarası filtresizdir (ay içi + 1–263). Farkı, akışta ay dışı
#    ve 264/265'ten SONRA çıkarılan kayıtlara (süre ≤ 0, negatif (a), negatif (c)) eşit olmalı.
cikarilan = akis[akis["islem"] == "çıkarıldı"]
assert cikarilan["filtre"].iloc[0].startswith("ay dışı") and cikarilan["filtre"].iloc[1].startswith("biniş bölgesi"), \
    "Akışın ilk iki adımı ay dışı ve 264/265 olmalı (D-104)"
sonra_cikan = int(cikarilan["kayit"].iloc[2:].sum())
kimlik_farki = int(kesif_izgarasi["ham_binis"].sum()) - int(ham[HEDEF].sum())
assert kimlik_farki == sonra_cikan, (
    f"Toplam kimliği tutmuyor (B1): keşif ızgarası − y = {kimlik_farki:,}, akışta ay dışı ve 264/265'ten sonra "
    f"çıkarılan kayıt {sonra_cikan:,}. Hedef temiz kayıtlardan kurulmamış (D-01, D-25, D-104).")

# 6) D-20 varsayımı (Adım 2'de ölçüldü): boş blok ile payment_type = 0 birebir aynı satırlar
assert birebir_ayni_mi, "D-20: payment_type = 0 ile boş blok özdeş değil; 'aynı satırlar' varsayımı kullanılamaz."

# 7) Özet (betimsel; bütün ay, hiçbir eşik ya da listeye girmez)
n_bolge, n_saat = ham[BOLGE].nunique(), ham[ZAMAN].nunique()
y_sifir_orani = 100 * (ham[HEDEF] == 0).sum() / ham[HEDEF].notna().sum()
print(f"Temiz kayıt (ana sürüm): {len(temiz):,} / {len(kayitlar_ham):,}")
print(f"Kesinti saati: {len(kesinti_saatleri)} (CONFIG ile aynı ✔) · inceleme listesi: {len(kesinti_inceleme)} saat (NaN yapılmadı)")
print(f"Ham ızgara: {ham.shape} = {n_bolge} bölge × {n_saat} saat · NaN hücre: {int(ham[HEDEF].isna().sum())}")
print(f"Toplam biniş Σy = {int(ham[HEDEF].sum()):,} · sıfır hücre oranı %{y_sifir_orani:.1f} (NaN olmayan hücrelerde)")
print(f"Toplam kimliği ✔: keşif ızgarası − Σy = {kimlik_farki:,} = süre ≤ 0 + negatif (a) + negatif (c)")
if len(kesinti_inceleme):
    display(kesinti_inceleme)

# 8) Hücre sözleşme denetimiyle biter: kayitlar= ZORUNLU; HI-09…HI-16 (filtreler, hedef formülü, kesinti
#    listesi) yalnız bununla çalışır. "_ =": dönüş değeri (True) ayrı çıktı olarak basılmasın.
_ = sozlesme_denetimi(ham, "ham_izgara", kayitlar=temiz)

# %% [markdown]
# ## 3.3 · Filtre akış tablosu ve (a) satırının Adım 2 ile karşılaştırılması
#
# Bu hücre filtre akış tablosunu kümülatif kalan kayıtla gösterir ve (a) satırını Adım 2'nin ön sayısıyla
# karşılaştırır (D-104, DÖ-2). Adım 2 eşli negatifleri (`n_esli`, A2-9) filtre sırası uygulamadan, ay içi bütün
# kayıtlarda saymıştı. Negatif kayıt ile pozitif eşi aynı bölgeyi ve aynı biniş/iniş zamanını taşıdığı için 264/265
# ya da süre ≤ 0 adımında ikisi birlikte çıkar; bu yüzden fark tam olarak o iki adımda çıkan eşli negatiflerdir.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [3.3] Filtre akışı ve (a) karşılaştırması (D-104, DÖ-2)
# ════════════════════════════════════════════════════════════════════════════
print(f"── Filtre akış tablosu · ana sürüm · başlangıç: kayitlar_ham {len(kayitlar_ham):,} kayıt ──")
display(akis)

# 1) Adım 2'nin ön sayısını aynı yöntemle yeniden üret (A2-9): ay içi kayıtlar, filtre sırası yok
kf = CONFIG["kayit_filtreleri"]
pu_zamani = kayitlar_ham[SUT["binis_zamani"]]
ay_ici = (pu_zamani >= CONFIG["veri"]["ay_baslangic"]) & (pu_zamani < CONFIG["veri"]["ay_bitis"])
gerekli_sutunlar = [SUT[k] for k in kf["eslesme_anahtari"]] + [SUT[k] for k in kf["negatif_sutunlar"]]
kay_ay_ici = kayitlar_ham.loc[ay_ici, gerekli_sutunlar]
neg_ay_ici = _negatif_maskesi(kay_ay_ici, CONFIG)
esli_negatif = kay_ay_ici[_pozitif_esi_var(kay_ay_ici, neg_ay_ici, CONFIG)]   # Adım 2'deki "pozitif eşi olan"

# 2) Bu eşli negatiflerden (a)'ya gelmeden, D-104 sırasında önce çıkanlar
ilk_b, son_b = CONFIG["izgara"]["bolge_araligi"]
pu_gecersiz = ~esli_negatif[SUT["binis_bolgesi"]].between(ilk_b, son_b)
sure_gecersiz = ~pu_gecersiz & (sure_dk.loc[esli_negatif.index] <= kf["sure_alt_siniri_dk"])
n_a = int(akis.loc[akis["filtre"].str.startswith("negatif (a)"), "kayit"].iloc[0])
beklenen_a = len(esli_negatif) - int(pu_gecersiz.sum()) - int(sure_gecersiz.sum())

a_karsilastirma = pd.DataFrame({
    "olcu": ["Adım 2 (A2-9): pozitif eşi olan negatif, ay içi, sırasız (n_esli)",
             "  Adım 2: tam iptal (n_tam_iptal)",
             "  Adım 2: kısmi düzeltme (n_kismi_duzeltme)",
             "Aynı ön sayı, burada yeniden üretildi",
             "  önce çıktı: biniş bölgesi 264/265 (eşiyle birlikte)",
             "  önce çıktı: süre ≤ 0 (eşiyle birlikte)",
             "Beklenen (a) = ön sayı − önce çıkanlar",
             "Adım 3 akışındaki (a)"],
    "kayit": [n_esli, n_tam_iptal, n_kismi_duzeltme, len(esli_negatif),
              int(pu_gecersiz.sum()), int(sure_gecersiz.sum()), beklenen_a, n_a],
})
display(a_karsilastirma)
assert len(esli_negatif) == n_esli, "Yeniden üretilen ön sayı Adım 2'deki n_esli ile aynı değil (A2-9)"
assert beklenen_a == n_a, "(a) ile Adım 2 ön sayısı arasındaki fark D-104 sırasıyla açıklanamıyor"
print("(a) satırı tam iptalleri ve kısmi düzeltmeleri birlikte sayar (DÖ-2). Kısmi düzeltmeyi raporda ayrı "
      "göstermek ayrı grup kararı ister (Sözleşme v1.1, açık nokta).")
del kay_ay_ici   # bellek: yalnız bu karşılaştırma içindi

# %% [markdown]
# ## 3.4 · D-20 işaretlemesinin etkisi ve mükerrer kayıt
#
# Bu hücre D-20 işaretlemesini doğrular: `passenger_count = 0` (sahte sıfır) ve `RatecodeID = 99` (nöbetçi
# değer) temiz kayıtlarda NaN olmuş mu ve NaN sayıları temizlikten önce ve sonra kaç [H03-ders-notu · s.5,
# s.37]. Tam mükerrer satır yalnız sayılır, silme yapılmaz; Adım 2 ham veride 0 buldu [H03-ders-notu · s.18].

# %%
# ════════════════════════════════════════════════════════════════════════════
# [3.4] D-20: NaN sayıları temizlikten önce ve sonra · mükerrer satır sayısı
# ════════════════════════════════════════════════════════════════════════════
d20_satirlari = []
for kisa_ad, isaret in CONFIG["kayit_filtreleri"]["eksik_isaretleri"].items():   # yolcu → 0, tarife → 99
    sutun = SUT[kisa_ad]
    once = kayitlar_ham[sutun]                  # temizlikten önce: bütün ham kayıtlar
    sonra = temiz[sutun]                        # temizlikten sonra: filtrelenmiş ve işaretlenmiş
    temizdekilerin_hami = once.loc[temiz.index] # temizde kalan kayıtların ham değerleri
    d20_satirlari.append({
        "sutun": sutun, "isaret": isaret,
        "once_NaN": int(once.isna().sum()), "once_isaret": int((once == isaret).sum()),
        "sonra_NaN": int(sonra.isna().sum()), "sonra_isaret": int((sonra == isaret).sum()),
        "beklenen_sonra_NaN": int((temizdekilerin_hami.isna() | (temizdekilerin_hami == isaret)).sum()),
    })
d20_etkisi = pd.DataFrame(d20_satirlari)
display(d20_etkisi)
assert (d20_etkisi["sonra_isaret"] == 0).all(), "D-20: işaret değeri (0 / 99) temiz kayıtlarda kalmış"
assert (d20_etkisi["sonra_NaN"] == d20_etkisi["beklenen_sonra_NaN"]).all(), "D-20: NaN sayısı beklenenle aynı değil"

n_mukerrer = int(temiz.duplicated().sum())
print(f"Tam mükerrer satır (temiz kayıtlar): {n_mukerrer} · silme yapılmadı (Adım 2: ham veride 0)")

# %% [markdown]
# ## 3.5 · Eksik değer envanteri ve kararlar
#
# Bu hücre Adım 2'nin eksik değer envanterini temel alır; her satıra karar, gerekçe ve eksiklik türünü
# ekler ve 264/265 kodlarını, `payment_type = 0`'ı, bölge tablosundaki metin işaretlerini tabloya katar
# (yönerge 🔴, D-20, D-03). Eksiklik türü yalnız ölçülen bulguya dayanır; ölçülmediyse "belirlenemedi"
# yazılır [H03-ders-notu · s.6, s.13–14].

# %%
# ════════════════════════════════════════════════════════════════════════════
# [3.5] Eksik değer envanteri: sütun · sayı · oran · kılık · karar · gerekçe · eksiklik türü
# ════════════════════════════════════════════════════════════════════════════
n_kayit = len(kayitlar_ham)
PU, DO = SUT["binis_bolgesi"], SUT["inis_bolgesi"]
ODEME, ODEME_0 = CONFIG["veri"]["odeme_turu_sutunu"], CONFIG["veri"]["odeme_turu_esnek_kodu"]
HEDEF_BAGI = ("bu sütun hedefi (bölge × saat biniş sayısı) kurmaz ve modele girmez (D-01, D-93); doldurmak "
              "bilgi eklemez, kaydı silmek ise geçerli bir binişi kaybettirir")

# 1) Adım 2 envanteri (kayitlar_ham üzerinde ölçüldü): sutun · sayi · oran_% · kilik
tablo = eksik_envanteri_df.copy()
bos_mu = tablo["kilik"].str.startswith("boş")          # Adım 2 etiketi: "boş (NaN)"

# 2) Boş (NaN) satırlar: doldurulmaz, kayıt korunur. Eksiklik türü sütun sütun ölçülür:
#    NaN'lar tam olarak payment_type = 0 satırlarındaysa eksiklik gözlenen bir sütuna bağlıdır → MAR
odeme_0 = kayitlar_ham[ODEME] == ODEME_0
blokta = {s: bool((kayitlar_ham[s].isna() == odeme_0).all()) for s in tablo.loc[bos_mu, "sutun"]}
tablo.loc[bos_mu, "karar"] = "Doldurulmaz; kayıt korunur"
tablo.loc[bos_mu, "gerekce"] = "çünkü " + HEDEF_BAGI
tablo.loc[bos_mu, "eksiklik_turu"] = tablo.loc[bos_mu, "sutun"].map(
    lambda s: f"MAR: NaN'lar tam olarak {ODEME} = {ODEME_0} satırlarında (ölçüldü)" if blokta[s] else "belirlenemedi")

# 3) Gizli eksikler (sıfır, nöbetçi değer): 3.2'de kayit_filtrele NaN yaptı; doldurulmaz, kayıt korunur
neden_isaret = {
    SUT["yolcu"]: "çünkü yolcusuz taksi yolculuğu fiziksel olarak olası değil, 0 sahte sıfırdır (O9). Ayrıca ",
    SUT["tarife"]: "çünkü 99 TLC sözlüğünde 'Null/unknown' nöbetçi değeridir [ders dışı · TLC sözlüğü]. Ayrıca ",
}
tablo.loc[~bos_mu, "karar"] = "NaN olarak işaretlenir (D-20); doldurulmaz; kayıt korunur"
tablo.loc[~bos_mu, "gerekce"] = tablo.loc[~bos_mu, "sutun"].map(neden_isaret) + HEDEF_BAGI
tablo.loc[~bos_mu, "eksiklik_turu"] = "belirlenemedi (mekanizma ölçülmedi; karar mekanizmaya bağlı değil)"

# 4) Bölge tablosundaki metin işaretleri: "Unknown" ve "N/A" (read_csv "N/A"yı kendiliğinden NaN okur)
bilgi_sutunlari = [c for c in lookup.columns if c != LOOKUP_ID]
metin_isaretli = lookup[bilgi_sutunlari].isna() | lookup[bilgi_sutunlari].isin(CONFIG["veri"]["bolge_tablosu_eksik_metinleri"])
isaretli_bolgeler = sorted(lookup.loc[metin_isaretli.any(axis=1), LOOKUP_ID].tolist())
print(f"Bölge tablosunda metin/NaN işaretli bölgeler: {isaretli_bolgeler}")
display(lookup[lookup[LOOKUP_ID].isin(isaretli_bolgeler)])
# Izgaradaki (1–263) bölgelerin one-hot sütunlarında metin işareti olmamalı: olursa "Unknown" ayrı bir
# kategori gibi kodlanır (D-11). NaN ve boş metni Adım 2'deki bolge_tablosu_hazirla zaten durdurur.
one_hot_sutunlari = [SUT[kisa_ad] for kisa_ad in CONFIG["bolge_kodlama"]["one_hot"]]
izgarada_metin = bolge_tablosu[one_hot_sutunlari].isin(CONFIG["veri"]["bolge_tablosu_eksik_metinleri"]).any(axis=1)
assert not izgarada_metin.any(), (
    f"DUR: ızgaradaki {bolge_tablosu.loc[izgarada_metin, BOLGE].tolist()} bölgelerinin ilçe/hizmet bölgesi "
    f"'Unknown'/'N/A' metni taşıyor; one-hot'ta ayrı kategori olur (D-11). Grup kararı gerekir (YENİ KARAR).")

# 5) Adım 3'ün eklediği satırlar (sayılar kayitlar_ham ya da lookup üzerinde ölçülür)
yeni_satirlar = [
    {"sutun": PU, "sayi": int((kayitlar_ham[PU] == DIS_264).sum()), "kilik": f"nöbetçi kod {DIS_264} (Unknown)",
     "karar": "Kayıt çıkarılır (D-03)",
     "gerekce": "çünkü biniş bölgesi bilinmeyen kayıt hiçbir bölge-saat hücresine yazılamaz; hedef bölge × saat sayımıdır (D-01, D-03)",
     "eksiklik_turu": "belirlenemedi (mekanizma ölçülmedi)"},
    {"sutun": PU, "sayi": int((kayitlar_ham[PU] == DIS_265).sum()), "kilik": f"kapsam dışı kod {DIS_265} (Outside of NYC)",
     "karar": "Kayıt çıkarılır (D-03)",
     "gerekce": "çünkü şehir dışındaki biniş için karar verilemez, oraya araç gönderilemez; ızgarada hücresi yok (D-03)",
     "eksiklik_turu": "— (eksik değil: konum biliniyor, kapsam dışı)"},
    {"sutun": DO, "sayi": int(kayitlar_ham[DO].isin([DIS_264, DIS_265]).sum()),
     "kilik": f"nöbetçi kod {DIS_264} ve kapsam dışı kod {DIS_265}",
     "karar": "Kayıt korunur (D-03)",
     "gerekce": "çünkü hedef biniş bölgesi ve biniş saatinden kurulur; iniş bölgesi bilinmese de biniş gerçektir. Ayrıca " + HEDEF_BAGI,
     "eksiklik_turu": f"{DIS_264}: belirlenemedi · {DIS_265}: eksik değil (kapsam dışı)"},
    {"sutun": ODEME, "sayi": int(odeme_0.sum()), "kilik": f"kod {ODEME_0} ('Flex Fare trip') · eksik değil",
     "karar": "Korunur; NaN yapılmaz",
     "gerekce": "çünkü 0 sözlükte tanımlı bir yolculuk türüdür [ders dışı · TLC sözlüğü] ve boş bloğun göstergesidir "
                "(birebir_ayni_mi = True, D-20). Ayrıca " + HEDEF_BAGI,
     "eksiklik_turu": "— (eksik değil)"},
]
for satir in yeni_satirlar:
    satir["oran_%"] = round(100 * satir["sayi"] / n_kayit, 3)
yeni_satirlar.append({
    "sutun": f"bölge tablosu ({', '.join(bilgi_sutunlari)})", "sayi": int(metin_isaretli.to_numpy().sum()),
    "oran_%": round(100 * metin_isaretli.to_numpy().mean(), 3),
    "kilik": "metin ('Unknown', 'N/A'; read_csv 'N/A'yı NaN okur) · sayı ve oran tablonun hücreleri üzerinden",
    "karar": "Dokunulmaz; bölge tablosu 1–263'e süzülür (bolge_tablosu_hazirla)",
    "gerekce": f"çünkü işaretli hücreler {isaretli_bolgeler} bölgelerinde; 264/265 ızgarada yok (D-03), 1–263'te ilçe ve "
               f"hizmet bölgesi dolu (bolge_tablosu_hazirla, Adım 2) ve one-hot kategori kümesine girmez (D-11)",
    "eksiklik_turu": "— (kapsam dışı bölgeler)"})

eksik_karar_tablosu = pd.concat([tablo, pd.DataFrame(yeni_satirlar)], ignore_index=True)[
    ["sutun", "sayi", "oran_%", "kilik", "karar", "gerekce", "eksiklik_turu"]]
assert eksik_karar_tablosu[["karar", "gerekce", "eksiklik_turu"]].notna().all().all(), \
    "Kararı ya da gerekçesi yazılmamış eksik satırı var (yönerge 🔴: her eksik sütun için karar + gerekçe)"
with pd.option_context("display.max_colwidth", None):
    display(eksik_karar_tablosu)

# %% [markdown]
# ## 3.6 · Duyarlılık sürümleri
#
# Bu hücre CONFIG'teki öbür iki kayıt sürümünü (negatifsiz, sıfır mesafesiz) aynı fonksiyonlarla kurar ve
# her birini sözleşmeyle denetler (D-24, D-25). Yalnız ızgaralar ve akış tabloları saklanır; temiz kayıt
# kopyaları bellek için silinir. Kesinti listesi her sürümde CONFIG'teki ana listedir.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [3.6] Duyarlılık sürümleri (D-24 m.4, D-25): her sürüm → ızgara → sözleşme denetimi
# ════════════════════════════════════════════════════════════════════════════
ANA = CONFIG["kayit_filtreleri"]["ana_surum"]
ham_surum, akis_surum = {ANA: ham}, {ANA: akis}          # ana sürüm: kopya değil, aynı nesne
for surum in CONFIG["kayit_filtreleri"]["surumler"]:
    if surum == ANA:
        continue
    temiz_v, akis_v = kayit_filtrele(kayitlar_ham, surum=surum)   # aynı sıra + sürümün tek farkı
    ham_surum[surum] = izgara_uret(temiz_v)
    akis_surum[surum] = kalan_kayit_ekle(akis_v, len(kayitlar_ham))
    # Her sürüm sözleşme denetimiyle biter; kayit_surumu= ile HI-09…HI-15 o sürümün filtrelerini sınar
    sozlesme_denetimi(ham_surum[surum], "ham_izgara", kayitlar=temiz_v, kayit_surumu=surum)
    del temiz_v                                            # temiz kayıt kopyası saklanmaz (bellek)

# %% [markdown]
# ## 3.6b · Sürüm karşılaştırma tablosu
#
# Bu hücre üç sürümün ızgaralarını hücre hücre karşılaştırır: kaç kayıt çıktı, toplam biniş ne kadar değişti,
# kaç hücrenin `y`'si değişti (D-24, D-25). Tablo betimseldir; hiçbir eşik ya da listeye aktarılmaz. Sürümlerin
# model başarımına etkisi Adım 5–6'da aynı bölmede ölçülür.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [3.6b] Sürüm karşılaştırma tablosu (betimsel; bütün ay)
# ════════════════════════════════════════════════════════════════════════════
y_ana = ham[HEDEF].to_numpy()
toplam_ana = float(np.nansum(y_ana))
karsilastirma_satirlari = []
for surum, izgara_s in ham_surum.items():
    assert izgara_s[[BOLGE, ZAMAN]].equals(ham[[BOLGE, ZAMAN]]), "Izgaraların hücre sırası farklı"
    mutlak_fark = np.abs(izgara_s[HEDEF].to_numpy() - y_ana)  # kesinti saati her sürümde NaN
    degisen = mutlak_fark > 0                                  # NaN > 0 → False
    toplam_s = float(np.nansum(izgara_s[HEDEF]))
    akis_s = akis_surum[surum]
    karsilastirma_satirlari.append({
        "surum": surum,
        "cikarilan_kayit": int(akis_s.loc[akis_s["islem"] == "çıkarıldı", "kayit"].sum()),
        "toplam_binis": int(toplam_s),
        "fark_adet": int(toplam_s - toplam_ana),
        "fark_%": round(100 * (toplam_s - toplam_ana) / toplam_ana, 3),
        "y_degisen_hucre": int(degisen.sum()),
        "ort_mutlak_fark_tum_hucreler": round(float(np.nanmean(mutlak_fark)), 4),
        "ort_mutlak_fark_degisen_hucrelerde": round(float(mutlak_fark[degisen].mean()), 4) if degisen.any() else 0.0,
    })
surum_karsilastirma = pd.DataFrame(karsilastirma_satirlari)
display(surum_karsilastirma)
for surum in ham_surum:
    if surum != ANA:
        print(f"── Akış tablosu · {surum} ──")
        display(akis_surum[surum])

# %% [markdown]
# ## 3.7 · Düşük hacimli bölgeler ve hacim katmanları
#
# Bu hücre düşük hacimli bölge listesini (1–14 Ocak saatlik ortalaması < 0,13) ve hacim katmanlarını (ilk 10 /
# orta / düşük) kurar (D-04, D-106). İkisi de yalnız 1–14 Ocak'tan öğrenilir; ilk doğrulama günü 15 Ocak
# olduğu için hiçbir doğrulama ya da test gününü görmezler. Bu iddia hücrede assert ile sınanır. Hücrenin
# sonunda Karar Günlüğü Tablo 2'deki açık soru yanıtlanır: temiz kayıtlarda ayda hiç binişi olmayan ve ilk
# binişi test haftasında olan bölgeler. Bu sayım yalnız rapor içindir; hiçbir liste, eşik ya da özniteliğe girmez.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [3.7] Düşük hacim (D-04) ve hacim katmanları (D-04, D-106)
# ════════════════════════════════════════════════════════════════════════════
# 1) Öğrendiği veri: 1–14 Ocak (CONFIG["hacim"]["olcum_penceresi"]); K1 doğrulaması 15 Ocak'ta başladığı
#    için hiçbir doğrulama ya da test gününü görmez.
dusuk_hacim = dusuk_hacimli_bolgeler(ham)

# 2) Öğrendiği veri: 1–14 Ocak (CONFIG["hacim"]["olcum_penceresi"]); K1 doğrulaması 15 Ocak'ta başladığı
#    için hiçbir doğrulama ya da test gününü görmez. Eşitlikte küçük bölge numarası önce (D-106).
hacim_katmani = hacim_katmanlari(ham)
aktif_bolgeler = sorted(set(izgara_bolgeleri()) - set(dusuk_hacim))

# 3) Yorumdaki iddianın kanıtı: ölçüm penceresi en erken doğrulama/test başından önce biter
olcum_bas, olcum_bit = CONFIG["hacim"]["olcum_penceresi"]
ilk_degerlendirme = min(aralik[0] for kat in tanimli_katlar()
                        for kume, aralik in kat_araliklari(kat).items() if kume != "egitim")
assert olcum_bit < ilk_degerlendirme, "Hacim ölçüm penceresi bir doğrulama/test gününe giriyor (D-04)"

# 4) Erken denetim: [3]'teki bağımsız hesapla aynı mı? (Adım 5'te BO-09/BO-10 her katta yineler)
assert set(dusuk_hacim) == _beklenen_dusuk_hacim(ham, CONFIG), "Düşük hacim listesi D-04 kuralına uymuyor (BO-09)"
beklenen_katman = _beklenen_katmanlar(ham, CONFIG)
assert (hacim_katmani.reindex(beklenen_katman.index) == beklenen_katman).all(), "Katmanlar D-04/D-106'ya uymuyor (BO-10)"

katman_adlari = list(CONFIG["hacim"]["katman_adlari"])          # ("ilk10", "orta", "dusuk")
print(f"Düşük hacimli bölge: {len(dusuk_hacim)} · aktif bölge: {len(aktif_bolgeler)} · toplam: {len(izgara_bolgeleri())}")
print(f"Katman başına bölge sayısı: {hacim_katmani.value_counts().reindex(katman_adlari, fill_value=0).to_dict()}")

# 5) "İlk 10" listesi bölge adlarıyla · ortalama yalnız rapor içindir (öğrendiği veri: 1–14 Ocak)
pencere_1_14 = ham[ham[ZAMAN].between(olcum_bas, olcum_bit)]
ort_1_14 = pencere_1_14.groupby(BOLGE)[HEDEF].mean()          # öğrenir: 1–14 Ocak saatlik ortalaması (yalnız rapor)
ilk10 = bolge_tablosu[bolge_tablosu[BOLGE].isin(hacim_katmani.index[hacim_katmani == katman_adlari[0]])].copy()
ilk10["bolge_adi"] = ilk10[BOLGE].map(lookup.set_index(LOOKUP_ID)[CONFIG["veri"]["bolge_adi_sutunu"]])
ilk10["ort_1_14_ocak"] = ilk10[BOLGE].map(ort_1_14)
ilk10 = ilk10.sort_values(["ort_1_14_ocak", BOLGE], ascending=[False, True]).reset_index(drop=True)
display(ilk10.round({"ort_1_14_ocak": 2}))

# 6) Katmanların biniş payı (1–14 Ocak; test haftası yok)
katman_binisi = pencere_1_14.groupby(pencere_1_14[BOLGE].map(hacim_katmani))[HEDEF].sum()
katman_payi = (100 * katman_binisi / katman_binisi.sum()).reindex(katman_adlari, fill_value=0).round(2)
print(f"Katmanların biniş payı (1–14 Ocak, %): {katman_payi.to_dict()}")

# 7) Karar Günlüğü Tablo 2'deki açık soru (D-02, D-04): temiz kayıtlarda ayda hiç binişi olmayan bölgeler ve
#    ilk binişi test haftasında olan bölgeler. Yalnız rapor: hiçbir liste, eşik ya da özniteliğe girmez.
test_baslangici = CONFIG["bolme"]["test"][0]
ay_toplami = ham.groupby(BOLGE)[HEDEF].sum()
test_oncesi_toplam = ham[ham[ZAMAN] < test_baslangici].groupby(BOLGE)[HEDEF].sum()
binissiz_bolgeler = sorted(ay_toplami.index[ay_toplami == 0])
ilk_binisi_testte = sorted(test_oncesi_toplam.index[(test_oncesi_toplam == 0) & (ay_toplami > 0)])
assert set(binissiz_bolgeler) | set(ilk_binisi_testte) <= set(dusuk_hacim), \
    "1–24 Ocak'ta hiç binişi olmayan bir bölge düşük hacim listesinde değil (D-04)"
print(f"Ayda hiç binişi olmayan bölge (temiz kayıtlar): {len(binissiz_bolgeler)} {binissiz_bolgeler} · "
      f"ilk binişi test haftasında olan bölge: {len(ilk_binisi_testte)} {ilk_binisi_testte} · "
      f"hepsi düşük hacim listesinde (D-04)")

# %% [markdown]
# ## 3.8 · Aykırı değer kararı
#
# Bu hücre aykırı değer kararını sayıyla yazar. Silinenler bir ölçüme değil, geçersiz ya da imkânsız kayda
# dayanan kurallardır; saklananlar uç ama olası kayıtlardır, binişin kendisi gerçektir (D-19, D-25). Hedefte
# 1,5 × ÇAA taraması yalnız 8–24 Ocak'ta ve betimseldir: üst sınırı aşan hücrelerin hangi hacim katmanında
# toplandığını gösterir. Hiçbir hücre silinmez, sınır hiçbir yere aktarılmaz [H03-ders-notu · s.14–18].

# %%
# ════════════════════════════════════════════════════════════════════════════
# [3.8] Aykırı değer kararı (D-19, D-25) · hedefte 1,5 × ÇAA taraması (betimsel)
# ════════════════════════════════════════════════════════════════════════════
# 1) Silinenler: akış tablosundaki "çıkarıldı" satırları ve nedenleri
nedenler = {
    "ay dışı biniş (D-03)": "Analiz yalnız Ocak 2024'ü kapsar; ızgarada hücresi yok",
    "biniş bölgesi 264/265 (D-03)": "Biniş bölgesi bilinmiyor ya da şehir dışı; hücreye yazılamaz",
    "süre ≤ 0 (D-25)": "Geçerli bir başlangıç ve bitiş zamanı yok (imkânsız kayıt)",
    "negatif (a): pozitif eşi var → iptal/düzeltme (D-25, DÖ-2)":
        "Aynı yolculuğun iptal ya da düzeltme kaydı; yolculuk pozitif kaydıyla bir kez sayılır",
    "negatif (c): doğrulanamayan (D-25)": "Geçerliliği doğrulanamayan negatif kayıt",
}
silinen = akis.loc[akis["islem"] == "çıkarıldı", ["filtre", "kayit"]].assign(islem="silindi")
silinen["neden"] = silinen["filtre"].map(nedenler)
assert silinen["neden"].notna().all(), "Akışta nedeni yazılmamış bir filtre var"

# 2) Saklananlar: temiz kayıtlarda sayılır (sure_dk Adım 2'den; indeksler aynı)
sure_temiz = sure_dk.loc[temiz.index]
mesafe_temiz = temiz[SUT["mesafe"]]
n_b = int(akis.loc[akis["islem"] == "SAYILDI", "kayit"].sum())
saklanan = pd.DataFrame([
    (f"süre > {kf['uzun_sure_dk']} dk", int((sure_temiz > kf["uzun_sure_dk"]).sum()),
     "Biniş zamanı ve bölgesi geçerli; binişin kendisi gerçek (D-25)"),
    (f"mesafe > {kf['uzun_mesafe_mil']} mil", int((mesafe_temiz > kf["uzun_mesafe_mil"]).sum()),
     "Binişin kendisi gerçek; bu kayıtların mesafesi toplam mesafeye girmez (D-16, D-25)"),
    ("sıfır mesafe (≤ 0)", int((mesafe_temiz <= 0).sum()),
     "Binişin kendisi gerçek; etkisi sıfır mesafesiz sürümle ölçüldü (3.6, D-25)"),
    (f"inişi {DIS_264}/{DIS_265}", int(temiz[DO].isin([DIS_264, DIS_265]).sum()),
     "Hedef biniş bölgesinden kurulur; iniş bölgesi hedefi etkilemez (D-03)"),
    ("negatif (b): eşsiz ve geçerli", n_b, "Süresi pozitif, biniş bölgesi geçerli; gerçek yolculuk (D-25 b)"),
], columns=["filtre", "kayit", "neden"]).assign(islem="saklandı")
aykiri_karar = pd.concat([silinen, saklanan], ignore_index=True)[["islem", "filtre", "kayit", "neden"]]
with pd.option_context("display.max_colwidth", None):
    display(aykiri_karar)

# 3) Hedefte 1,5 × ÇAA taraması: yalnız 8–24 Ocak (test haftası yok), 263 bölgenin hücreleri birlikte
pen_bas, pen_bit = CONFIG["bolme"]["egitim_dogrulama"]
assert pen_bit < CONFIG["bolme"]["test"][0], "ÇAA tarama penceresi test haftasına giriyor (D-108, D-93)"
pencere = ham[ham[ZAMAN].between(pen_bas, pen_bit)]
y_q1, y_q3 = pencere[HEDEF].quantile(list(CONFIG["eda"]["caa_ceyrekleri"]))  # ONAYLANDI 2026-12-09: D-108 · öğrenir: 263 bölgenin 8–24 Ocak hücreleri (NaN dışarıda)
caa_k = CONFIG["eda"]["caa_katsayisi"]
y_alt_sinir, y_ust_sinir = y_q1 - caa_k * (y_q3 - y_q1), y_q3 + caa_k * (y_q3 - y_q1)  # ONAYLANDI 2026-12-09: D-108 · yalnız bu tabloda kullanılır
ustunde = pencere[HEDEF] > y_ust_sinir                                   # NaN hücre → False
katman = pencere[BOLGE].map(hacim_katmani).rename("katman")
caa_tablosu = pd.DataFrame({
    "hucre": pencere[HEDEF].notna().groupby(katman).sum(),
    "ust_sinir_ustu": ustunde.groupby(katman).sum(),
}).reindex(katman_adlari, fill_value=0).astype(int)
caa_tablosu.loc["toplam"] = caa_tablosu.sum()
caa_tablosu["ustu_payi_%"] = (100 * caa_tablosu["ust_sinir_ustu"] / caa_tablosu.loc["toplam", "ust_sinir_ustu"]).round(2)
caa_tablosu["katman_icindeki_orani_%"] = (100 * caa_tablosu["ust_sinir_ustu"] / caa_tablosu["hucre"]).round(2)
print(f"8–24 Ocak · {pencere[BOLGE].nunique()} bölge: Q1 = {y_q1:g}, Q3 = {y_q3:g}, ÇAA = {y_q3 - y_q1:g}, "
      f"alt sınır = {y_alt_sinir:g}, üst sınır = {y_ust_sinir:g} (katsayı {caa_k})")
display(caa_tablosu)
print("Hiçbir hücre silinmedi; sınırlar yalnız bu betimsel tabloda kullanıldı (D-19, D-93).")

# %% [markdown]
# ## 3.9 · Zaman bölmesi planı
#
# Bu hücre bölme planını CONFIG'ten kurar ve doğrular (D-05, D-06, S2): üç ana blok, beş CV katı (ayar ve
# τ), üç sağlamlık katı ve son model katı. Burada veri bölünmez; yalnız planın tutarlılığı assert ile sınanır.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [3.9] Bölme planı (D-05, D-06): bloklar, K1–K5, R1–R3, SON · gün ve saat sayıları
# ════════════════════════════════════════════════════════════════════════════
# 1) Plan tablosu: önce üç ana blok, sonra her katın kümeleri (ana profil)
plan_satirlari = []
for blok in ("isinma", "egitim_dogrulama", "test"):
    bas, bit = CONFIG["bolme"][blok]
    plan_satirlari.append({"kat": "blok", "kume": blok, "baslangic": bas, "bitis": bit})
for kat in tanimli_katlar():                                    # K1–K5, R1–R3, SON
    for kume, (bas, bit) in kat_araliklari(kat).items():
        plan_satirlari.append({"kat": kat, "kume": kume, "baslangic": bas, "bitis": bit})
bolme_plani = pd.DataFrame(plan_satirlari)
bolme_plani["saat"] = [len(izgara_saatleri(bas=b, bit=e)) for b, e in zip(bolme_plani["baslangic"], bolme_plani["bitis"])]
bolme_plani["gun"] = bolme_plani["saat"] // 24
display(bolme_plani)

# 2) Doğrulamalar
izg_bas, izg_bit = CONFIG["izgara"]["baslangic"], CONFIG["izgara"]["bitis"]
test_bas = CONFIG["bolme"]["test"][0]
# a) Bütün aralıklar ızgaranın içinde ve başı sonundan önce
assert ((bolme_plani["baslangic"] >= izg_bas) & (bolme_plani["bitis"] <= izg_bit)
        & (bolme_plani["baslangic"] <= bolme_plani["bitis"])).all(), "Izgara dışında aralık var"
# b) Her katta eğitimin sonu, doğrulamanın ya da testin başından önce (S2) ve arada boşluk yok (D-06)
for kat in tanimli_katlar():
    araliklar = kat_araliklari(kat)
    for kume, (bas, bit) in araliklar.items():
        if kume != "egitim":
            assert araliklar["egitim"][1] < bas, f"{kat}: eğitim sonu {kume} başından önce değil (S2)"
            assert araliklar["egitim"][1] + sure(1) == bas, f"{kat}: eğitim ile {kume} arasında boşluk var (D-06)"
# c) Test hiçbir eğitim ya da doğrulama aralığına girmez (S6)
assert (bolme_plani.loc[bolme_plani["kume"] != "test", "bitis"] < test_bas).all(), "Test haftası eğitim/doğrulamaya karışıyor"
# d) Üç blok ızgarayı boşluksuz ve çakışmasız böler
bloklar = bolme_plani[bolme_plani["kat"] == "blok"]
assert bloklar["saat"].sum() == len(izgara_saatleri()), "Bloklar ızgaranın bütün saatlerini kapsamıyor"
assert (bloklar["bitis"].to_numpy()[:-1] < bloklar["baslangic"].to_numpy()[1:]).all(), "Bloklar çakışıyor"

print("Bölme planı ✔: her katta eğitim < doğrulama/test; test hiçbir eğitim/doğrulama aralığında değil; "
      "bütün aralıklar ızgara içinde.")
print(f"Duyarlılık profili: eğitim {CONFIG['profiller']['duyarlilik']['egitim_baslangic']} başlar; "
      f"doğrulama ve test aralıkları aynıdır (D-08).")

# %% [markdown]
# **Gerçek bölme neden Adım 5'te?** Gecikmeler ve hareketli ortalamalar kesintisiz seride, bölge bölge
# hesaplanmalıdır. Bölmeden sonra her kümede ayrı hesaplanırsa doğrulama ve test diliminin ilk saatlerinin
# gecikmeleri NaN olur; oysa sahada t − 1 saatinin gerçek değeri bilinir (D-08, D-93; sözleşme denetimi
# BO-04). Bu yüzden Adım 3 yalnız planı kurar ve doğrular; öznitelik tablosu Adım 5'te, öznitelikler
# hesaplandıktan **sonra** kümelere ayrılır. Öğrenen işlemler de o zaman yapılır: model dönüşümleri her katın
# eğitim diliminde fit edilir (S1); karar eşiği τ katların doğrulama dilimlerinde seçilip dondurulur (S6; D-102).
#
# **k1 soruları (H3) [Yönerge · s.28]**
#
# 1. **Veri zaman sıralı mı? Eğitim/test bölmesi nasıl yapılmalı?** Evet. Her satır bir bölge × saattir ve
#    tahmin, geçmiş saatlerden gelecek saati bilmek demektir. Rastgele bölmede model geleceği görerek geçmişi
#    tahmin eder (S2) [H03-ders-notu · s.35; H03-sunum · s.49]; bir test saatinin hedefi bir eğitim
#    satırının gecikmesi olarak modele girebilir [çıkarım]. Bu yüzden zamana göre bölüyoruz; yönerge de bunu
#    zorunlu tutar [Yönerge · s.29]: ısınma 1–7, eğitim + doğrulama 8–24, test 25–31 Ocak (D-05). Ayar ve
#    karar eşiği, eğitim penceresinde 5 × 48 saatlik genişleyen pencereli (expanding window) [ders dışı:
#    pencere tipi notlarda yok] zaman sıralı çapraz doğrulamayla seçilir; bir saatin bütün bölgeleri aynı
#    kümededir (D-06).
#    *Uygulama:* plan Adım 3'te (3.9), kümelere ayırma Adım 5'te.
# 2. **Zaman sütunundan hangi öznitelikler türetilebilir?** Biniş zamanından takvim öznitelikleri: saat
#    (0–23), haftanın günü (Pazartesi = 0), hafta sonu, tatil (1 ve 15 Ocak) (D-10) [Yönerge · s.28–29].
#    Zaman sırası üzerinden hedef serisinden: gecikmeler lag_1, 2, 3, 24, 168 (D-08); hareketli ortalamalar
#    ma_3, ma_24, ma_168 ve roll_std_24h, önce bir saat kaydırılarak (D-09; ma_168 D-11); lag1_fark =
#    lag_1 − ma_168 (D-11). Hepsi t saatinin başında bilinir (S4, S7) [H03-ders-notu · s.35]. Saatin sin/cos kodlaması
#    yalnız kNN içindir [ders dışı]. *Uygulama:* Adım 5 (sözleşme denetimi "ozellikli": OZ-06…OZ-15).
# 3. **5. adım sınıflandırma istiyor ama hedef sayı; ne yapacaksınız?** Hedefi bölge başına bir sınırla iki
#    sınıfa ayırıyoruz: sınır(z) = max(Q0,75(y_eğitim(z)), 1), yoğun = 1[y > sınır]; sınıra eşit saat yoğun
#    değildir, alt taban 1 yoğun saat için en az 2 biniş ister (D-13, D-103). Kararı şunlara göre verdik:
#    "yoğun", bölgenin kendi olağan düzeyinin üstü demektir, bu yüzden sınır bölge başınadır (D-11, D-13);
#    sınırı öğrenmek hedefe bakan bir işlemdir, bu yüzden her katta yalnız o katın eğitim diliminden öğrenilir
#    (S10) [çıkarım: H03-ders-notu · s.27, s.34–35]; kaçırılan yoğun saat daha pahalı kabul edildiği için ana
#    ölçüt F2'dir ve karar eşiği τ doğrulamada F2'ye göre seçilir (D-15, D-102). Q0,90 yalnız duyarlılık
#    satırıdır. *Uygulama:* Adım 5 (sözleşme denetimi "bolunmus": BO-05, BO-06).

# %% [markdown]
# ## 3.10 · Ölçekleme ve kodlama
#
# Bu adımda ölçekleme ve kodlama **uygulanmaz**. Tahmin modelleri için uygulama Adım 5'te, bölmeden sonra,
# her katın eğitim diliminde yapılır (D-21, D-11); kümelemenin z-skoru Adım 7'de, aktif bölgelerin 8–24 Ocak
# profillerinde, katsız uygulanır (D-17). Aşağıdaki tablo hangi modelde hangi yöntemin neden kullanılacağını ve
# neyden öğrenileceğini yazar; hücre yalnız one-hot kategori sayılarını sabit bölge tablosundan yazdırır.
#
# | İşlem | Hangi model | Yöntem | Neyden öğrenilir | Nerede uygulanır | Neden |
# |---|---|---|---|---|---|
# | Ölçekleme yok | Budanmış karar/regresyon ağacı, rastgele orman | — | — | — | Ağaç ve orman eşik sorar, uzaklık kullanmaz; ölçeğe duyarsızdır (O1) [H03-ders-notu · s.19–22, s.32] |
# | Z-skoru | kNN (süre kalırsa), kümeleme | (x − ortalama) / std | kNN: her katın eğitim diliminin model satırları · kümeleme: aktif bölgelerin 8–24 Ocak profilleri (D-17; kat yok) | kNN: aynı katın doğrulama/test dilimine yalnız transform · kümeleme: aynı profiller | Uzaklıkta büyük ölçekli sütun sonucu belirler (O1); min-maks aykırı değere kırılgandır ve hedef serisinde uç saatler var (3.8) [H03-ders-notu · s.19–22]; fit yalnız eğitimde (S1) [H03-ders-notu · s.35–36] |
# | Hedef dönüşümü | Regresyon modelleri | log1p(y) ile ham y CV'de kıyaslanır; tahmin expm1 ile geri çevrilir | Öğrenmez (satır bazlı) | Eğitim hedefinde; ölçütler biniş/saat biriminde | Hedef sağa çarpık ve sıfırı çok; log(x+1) sıfırda tanımlı, bedeli yorumlanabilirlik (O12) [H03-ders-notu · s.22–24] |
# | Negatif tahmin | Bütün regresyon modelleri | max(0, ŷ) | Öğrenmez | Tahminde | Negatif talep olamaz (D-21) |
# | One-hot | Bütün modeller | ilçe + hizmet bölgesi | Sabit bölge tablosu: kategori kümesi veriden öğrenilmez; OneHotEncoder kullanılırsa yalnız eğitimde fit (BO-08) | Bütün satırlar | Az kategorili nominal sütun → one-hot (O8) [H03-ders-notu · s.25–26]; bölge numarası sayı olarak modele girmez (MG-01) |
# | 263 bölgelik one-hot | Yalnız CV alternatifi | one-hot | Sabit bölge listesi | CV karşılaştırması | Çok kategorili sütunda boyut patlaması (O8); satır ≥ 10 × sütun [H03-sunum · s.34] |
# | Hedef kodlama | Yalnız denenirse | Bölgenin eğitim ortalaması | Yalnız her katın eğitim dilimi | Doğrulama/test dilimi | Hedefe bakan işlem; bütün veride yapılırsa sızıntı (S5) [H03-ders-notu · s.25, s.27, s.33–36] |
# | ma_168 + lag1_fark | Bütün modeller (bölge düzeyi) | Önce shift(1), sonra 168 saatlik pencere | Öğrenmez (yalnız geçmiş) | Bütün satırlar | Bölgenin olağan düzeyini sızıntısız taşır (D-11, S7) |

# %%
# ════════════════════════════════════════════════════════════════════════════
# [3.10] One-hot kategori sayıları: sabit bölge tablosundan (D-11); kategori kümesi veriden öğrenilmez
# ════════════════════════════════════════════════════════════════════════════
one_hot_sutun_sayisi = 0
for kisa_ad in CONFIG["bolge_kodlama"]["one_hot"]:              # ("ilce", "hizmet_bolgesi")
    kategoriler = sorted(bolge_tablosu[SUT[kisa_ad]].unique())
    one_hot_sutun_sayisi += len(kategoriler)
    print(f"{SUT[kisa_ad]}: {len(kategoriler)} kategori → {kategoriler}")

n_oznitelik = len(oznitelik_adlari("ana")["hepsi"])
son_egitim = bolme_plani[(bolme_plani["kat"] == CONFIG["bolme"]["son_kat_adi"]) & (bolme_plani["kume"] == "egitim")]
en_cok_satir = len(aktif_bolgeler) * int(son_egitim["saat"].iloc[0])
print(f"Model girdisi (ana profil): {n_oznitelik} öznitelik + {one_hot_sutun_sayisi} one-hot sütun")
print(f"Satır ≥ 10 × sütun [H03-sunum · s.34]: SON eğitiminde en çok {en_cok_satir:,} satır (aktif bölge × saat) "
      f"≥ 10 × {n_oznitelik + one_hot_sutun_sayisi} = {10 * (n_oznitelik + one_hot_sutun_sayisi)} → "
      f"{'✔' if en_cok_satir >= 10 * (n_oznitelik + one_hot_sutun_sayisi) else '✘'}")
print(f"263 bölgelik one-hot alternatifi (yalnız CV): {len(izgara_bolgeleri())} sütun")

# %% [markdown]
# ## 3.11 · Sızıntı önlemi: ön işleme sırası
#
# Bu hücre bütün ön işleme adımlarını uygulama sırasıyla tek tabloda toplar: bölmeden önce mi sonra mı,
# veriden öğreniyor mu, neyden öğreniyor, neden sızıntı yok (yönerge 🔴; Kural Defteri S1–S7). Kural:
# öğrenmeyen satır bazlı temizlik bölmeden önce, öğrenen her şey bölmeden sonra yalnız eğitimde
# [H03-ders-notu · s.9, s.35–36]; karar eşiği τ gibi seçimler doğrulamada yapılır, test görülmez (S6).
# Tablo raporda aynen kullanılır.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [3.11] Ön işleme sırası ve sızıntı gerekçesi (D-93; S1–S7)
# ════════════════════════════════════════════════════════════════════════════
sizinti_sirasi = pd.DataFrame([
    ("Ay dışı biniş çıkarma", "önce", "Hayır", "— (sabit tarih aralığı)",
     "Satır bazlı kural; her kayıt yalnız kendi biniş zamanına bakar (S1)", "D-03, D-104"),
    ("Biniş bölgesi 264/265 çıkarma", "önce", "Hayır", "— (sabit kod listesi)",
     "Satır bazlı; yalnız kaydın kendi bölge kodu", "D-03, D-104"),
    ("Süre ≤ 0 çıkarma", "önce", "Hayır", "— (sabit eşik: 0 dk)",
     "Satır bazlı; kaydın kendi biniş ve iniş zamanı", "D-25, D-104"),
    ("Negatif tutar (a) ve (c)", "önce", "Hayır", "— (beş alanlık eşleşme kuralı)",
     "Eş, aynı yolculuğun kaydıdır; başka satırlardan istatistik öğrenilmez", "D-25, D-104, DÖ-2"),
    ("D-20 NaN işaretleme (0, 99)", "önce", "Hayır", "— (sabit işaret değerleri)",
     "İmkânsız ya da nöbetçi değeri NaN yapmak öğrenmeyen temizliktir (S1); sütunlar modele girmez", "D-20, D-93"),
    ("Tam ızgara, kayıtsız hücre = 0", "önce", "Hayır", "— (sabit 263 × 744)",
     "Her hücre yalnız kendi bölge-saatinin kayıtlarını sayar", "D-01, D-02, D-92"),
    ("Kara liste: biniş zamanı ve biniş bölgesi dışındaki ham sütunlar modele girmez", "önce (tasarım)", "Hayır",
     "— (sabit sütun listesi)", "Olay sonrası alanlar (iniş zamanı, mesafe, ücret, ödeme) t anında bilinmez; hedef "
     "yalnız biniş sayımından kurulur (S3; OZ-02, MG-02)", "D-93"),
    ("Kesinti kuralı", "önce", "Hayır (eşik sabit: ≤ 0)", "İnceleme medyanı 1–24 Ocak (yalnız rapor)",
     "Kural öğrenmez; inceleme listesi NaN yapmaz ve test haftasını görmez", "D-100"),
    ("1,5 × ÇAA taraması (betimsel)", "önce, yalnız rapor", "Evet (Q1, Q3)", "8–24 Ocak, 263 bölge",
     "Hiçbir hücre silinmez; sınır hiçbir eşik, liste ya da özniteliğe aktarılmaz; test haftasını görmez", "D-19, D-108"),
    ("Düşük hacim listesi ve hacim katmanları", "önce", "Evet (ortalama, sıralama)", "1–14 Ocak",
     "Pencere ilk doğrulama günü olan 15 Ocak'tan önce biter; doğrulama ve test günlerini görmez (BO-09, BO-10)",
     "D-04, D-106"),
    ("Gecikme ve hareketli ortalamalar (Adım 5)", "önce, kesintisiz seride", "Hayır",
     "Yalnız t'den önceki saatler (shift ≥ 1), bölge bölge",
     "Parametre öğrenmez, yalnız geçmişi taşır; doğrulama/test başındaki gecikme önceki saatin gerçek değeridir "
     "(S7; OZ-14, BO-04)", "D-08, D-09, D-11, D-93"),
    ("Takvim öznitelikleri ve ilçe/hizmet bölgesi one-hot", "önce", "Hayır", "— (takvim; sabit bölge tablosu)",
     "Takvim t'de bilinir; kategori kümesi sabit tablodan gelir, veriden değil", "D-10, D-11"),
    ("log1p(y) / expm1 ve negatif tahmini 0'a çekme", "fark etmez (satır bazlı)", "Hayır", "—",
     "Her değer yalnız kendisiyle dönüştürülür; parametre yok", "D-21"),
    ("Zaman bölmesi", "—", "—", "—",
     "Zamana göre: her katta eğitim sonu < doğrulama başı; test 25–31 Ocak (S2)", "D-05, D-06"),
    ("Sınıf sınırı Q0,75", "sonra, kat içinde", "Evet", "Her katın eğitim dilimi, bölge bölge",
     "Sınır doğrulama ve testi görmez (S10; BO-05)", "D-13, D-103"),
    ("Taban ortalamaları B2a, B2b", "sonra, kat içinde", "Evet", "Her katın eğitim dilimi",
     "Testin ortalaması hesaplanmaz (S1; BO-11, BO-12)", "D-07"),
    ("Z-skoru (kNN, kümeleme)", "sonra, kat içinde (kNN) · Adım 7, 8–24 Ocak, katsız (kümeleme)", "Evet (ortalama, std)",
     "kNN: her katın eğitim diliminin model satırları · kümeleme: aktif bölgelerin 8–24 Ocak profilleri",
     "kNN: eğitimde fit, doğrulama/teste yalnız transform (S1; BO-07) · kümeleme: profiller test haftasını görmez "
     "ve küme etiketi tahmin modeline girmez, bu yüzden doğrulama günlerine de sızmaz (D-17, S8)",
     "D-21, D-17"),
    ("SMOTE (yoğun oran < 0,15 ise)", "sonra, kat içinde", "Evet (komşular)", "Yalnız eğitim katı",
     "Doğrulama ve test asla dengelenmez (S5)", "D-13, D-105"),
    ("Karar eşiği τ", "sonra", "Evet", "5 CV katının doğrulama dilimleri",
     "Test görülmeden seçilir ve dondurulur (S6)", "D-13, D-102"),
    ("Test", "en sonda", "Hayır", "—",
     "Bütün seçimler dondurulduktan sonra bir kez açılır (S6)", "D-94"),
], columns=["islem", "bolmeye_gore", "ogreniyor_mu", "neyden_ogreniyor", "neden_sizinti_yok", "karar"])
sizinti_sirasi.index = range(1, len(sizinti_sirasi) + 1)
with pd.option_context("display.max_colwidth", None):
    display(sizinti_sirasi)

# %% [markdown]
# ## 3.12 · Devir özeti
#
# Bu hücre Adım 4 ve 5'e devredilen nesnelerin gerçek boyutlarını, sütunlarını ve CONFIG sürümünü yazdırır;
# `kayitlar_ham`'ın Adım 3'te hiç değişmediğini 3.0'daki parmak iziyle kanıtlar (D-95). Adım 2'nin
# `devir_ozeti` fonksiyonunun yerine geçer.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [3.12] Adım 3 → Adım 4–5 devir özeti
# ════════════════════════════════════════════════════════════════════════════
def devir_ozeti():
    """Adım 3 sonunda devredilen nesnelerin gerçek boyutları ve sütunları; kayitlar_ham değişmedi mi (D-95)?"""
    assert np.array_equal(pd.util.hash_pandas_object(kayitlar_ham, index=True).to_numpy(), ham_parmak_izi_adim3), \
        "kayitlar_ham Adım 3 içinde değişmiş (D-95)"
    print(f"CONFIG {CONFIG['CONFIG_SURUM']} · kayitlar_ham değişmedi ✔ · kesinti_saatleri = {[str(s) for s in kesinti_saatleri]}")
    for ad, nesne in [("temiz", temiz), ("akis", akis), ("ham", ham), ("kesinti_inceleme", kesinti_inceleme),
                      ("eksik_karar_tablosu", eksik_karar_tablosu), ("aykiri_karar", aykiri_karar), ("caa_tablosu", caa_tablosu),
                      ("surum_karsilastirma", surum_karsilastirma), ("bolme_plani", bolme_plani), ("sizinti_sirasi", sizinti_sirasi)]:
        print(f"  {ad:<20} shape={nesne.shape} · sütunlar={list(nesne.columns)}")
    print(f"  ham_surum: {[(s, h.shape) for s, h in ham_surum.items()]} · dusuk_hacim: {len(dusuk_hacim)} · "
          f"aktif_bolgeler: {len(aktif_bolgeler)} · hacim_katmani: {hacim_katmani.value_counts().to_dict()}")


devir_ozeti()
