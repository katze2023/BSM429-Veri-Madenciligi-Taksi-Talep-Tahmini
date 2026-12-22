# GİRDİLER: KuralDefteri v1.1 (O1, O3, O5, O7, O14 · S1–S7, S9, S10 · H06–H08 kartları, H09 ölçüt satırları · Y1, Y3 · 1.5 "Adım 5" · K5, K6, K6b · Ek-H06–H08 · Ç5–Ç9) · VeriSozlesmesi v1.2 · config_denetim v1.2 ([1]–[3]; [4]'ün beş fonksiyonu) · Karar Günlüğü v2.5 · devir_Adim-3 · devir_Adim-4 · Adim3_on_isleme v1.3 (yalnız adlar) · BSM429 k1 Uygulama Kılavuzu (4 Aralık 2026)
# Adim5_modeller.py · BSM 429 Veri Madenciliği · k1 (Saatlik talep) · Adım 5: Öznitelikler, bölme, regresyon ve sınıflandırma · v1.3
# v1.3 (11 Aralık): D-115–D-129 ve D-144 grupça onaylandı; yalnız işaretler değişti, kod davranışı aynı.
# v1.1 (10 Aralık, koordinatör sınaması sonrası): 5.9b'de export_text'in "class" etiketi ile τ'daki karar ayrımı; uç uyarısı
# iki uçta; ADIM5_YEREL'de belge alanları işaretlendi.
# v1.2 (11 Aralık): Gemini P10 Adım 5 bulguları (B-01, B-03, B-06–B-09, B-12; Abdullah'ın oturumunda kapatıldı) v1.1'e işlendi:
# test kilidi korumaları, kural dili ("yoğunluk uyarısı", ağırlıklı sınıf skoru, taban oran ve lift), sunum ağacının eğitim skoru,
# MDI yorum sınırı, şekil adı adim5_mdi_onemi.png. Kural seçimi kararı D-144 (eski D-130; Adım 7/8'in D-130–D-143'üyle çakışıyordu).
# Hiçbir değişiklik modeli, ayarı ya da τ'yu değiştirmez; test sonuçları v1.1 ile aynıdır.
# Ana defterde Adım 4'ün hemen ardından, aynı oturumda sırayla çalışır: [1] CONFIG, [2] değişiklik günlüğü,
# [3] sozlesme_denetimi, Adım 2, Adım 3 ve Adım 4 hücreleri önce çalışmış olmalıdır. Veri yeniden okunmaz.
# "# %%" yeni kod hücresi, "# %% [markdown]" yeni metin hücresidir.
# Tam boyutlu sentetik veriyle (263 × 744) Colab'a benzer sürümlerde (Python 3.13 · pandas 2.2.3 · scikit-learn 1.6.1)
# 2 çekirdekte baştan sona sınandı; gerçek veri sayıları defter çalışınca çıkar. Test haftası bu adımda AÇILMAZ.

# %% [markdown]
# # Adım 5 · Öznitelikler, zaman sıralı çapraz doğrulama, regresyon ve sınıflandırma
#
# **Yürüten ve sunacak:** Fatih Kaya (5.0–5.8, 5.10–5.11) · **Açıklanabilir ağacın kural hücresi:** Abdullah Sait Avcı (5.9) · **Sözleşme:** `CONFIG v1.2`
#
# Bu adım dört iş yapar: (1) gecikme ve hareketli ortalama özniteliklerini bölmeden önce kurar (D-08–D-11);
# (2) her çapraz doğrulama (CV) katını hazırlar: sınıf sınırı ve taban ortalamaları yalnız o katın eğitiminden (D-13, D-07);
# (3) iki regresyon ve iki sınıflandırma modelinin ayarlarını ve karar eşiğini (τ) K1–K5 katlarında seçip dondurur
# (D-12–D-14, D-102); (4) dondurulmuş dört modeli yalnız 8–24 Ocak'a fit eder, kuralları ve önemleri çıkarır.
#
# **Test haftası (25–31 Ocak) bu adımda hiç açılmaz.** Test tahmini, taban çizgisi tablosu, ROC/PR ve başarı hükmü
# Adım 6'nın işidir (D-94; S6: test bir kez ve en sonda açılır).
#
# | Hücre | İş | Karar |
# |---|---|---|
# | 5.0 | Önceki adımların nesneleri, CONFIG v1.2, `ADIM5_YEREL`, test kilidi | D-95, D-94 |
# | 5.0b | config [4]'ten aynen kopyalanan beş fonksiyon | D-07, D-08–D-11, D-13 |
# | 5.1 | Öznitelikler (ana ve duyarlılık profili) + sözleşme denetimi | D-08–D-11, D-90, D-93 |
# | 5.2 | İlişkili öznitelikler (Pearson, Spearman) | D-96 |
# | 5.3 | `kat_hazirla`: katlar, sınırlar, tabanlar, ortak satırlar; yoğun oranı | D-05, D-06, D-07, D-13, D-105, DÖ-1 |
# | 5.4 | Ölçütler, tahmin yardımcıları, deney günlüğü | D-04, D-13, D-15, D-21, D-94 |
# | 5.5 | Regresyon ayar seçimi: ağaç, orman | D-12, D-21 |
# | 5.6 | Regresyon ek denemeleri: MA'sız, yalnız gecikme, duyarlılık profili | D-08, D-09, D-11 |
# | 5.7 | Sınıflandırma ayar ve τ seçimi; SMOTE; 90. yüzdelik satırı | D-13, D-14, D-102, D-105 |
# | 5.8 | Son modeller (8–24 Ocak) ve eğitim skorları | D-12–D-15 |
# | 5.9 | Açıklanabilir ağaç: sunum ağacı, kurallar, öznitelik önemi | D-14, D-96 |
# | 5.10 | Adım 6'ya hazırlık: `cv_tahminleri`, `cv_ozet`, `deney_gunlugu`, CSV | D-15, D-94 |
# | 5.11 | Devir özeti | D-95 |

# %% [markdown]
# ## 5.0 · Hazırlık
#
# Bu hücre Adım 2–4'ten gelmesi gereken nesneleri ve sözleşme sürümünü denetler, kısa adları CONFIG'ten yeniden
# kurar ve CONFIG'te olmayan bütün Adım 5 ayarlarını `ADIM5_YEREL` sözlüğünde toplar (D-95). Karar Günlüğü'nde
# dayanağı olmayan her değer `# ONAY BEKLİYOR` ile işaretliydi; grup 11 Aralık'ta hepsini onayladı (işaret: ONAYLANDI 11 Aralık).
#
# **Test kilidi (S6):** test haftası bir kez ve en sonda, bütün seçimler dondurulduktan sonra açılır; bu adımda hiç
# açılmaz. `test_gormedi(df)` her fit'ten ve her predict'ten önce çağrılır; tabloda test haftasından bir saat bile varsa durur.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [5.0] Hazırlık: önceki adımların nesneleri, CONFIG sürümü, ADIM5_YEREL, test kilidi
# ════════════════════════════════════════════════════════════════════════════
import copy
import itertools
import json
import operator
import os
import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import sklearn
from IPython.display import display

ADIM5_BASLANGIC = time.perf_counter()   # 5.11'deki toplam süre için

# 1) Önceki adımlardan gelen nesneler (bu adım bunları yeniden oluşturmaz)
gereken_nesneler = ["CONFIG", "DEGISIKLIK_GUNLUGU", "SUT", "ham", "bolge_tablosu", "hacim_katmani", "dusuk_hacim",
                    "aktif_bolgeler", "kesinti_saatleri", "bolme_plani", "sizinti_sirasi",
                    "sozlesme_denetimi", "model_girdisi_denetimi", "model_satirlari", "degerlendirme_satirlari",
                    "oznitelik_adlari", "en_uzun_geriye_bakis", "kat_araliklari", "tanimli_katlar",
                    "izgara_bolgeleri", "sure", "_cfg"]
eksik_nesneler = [ad for ad in gereken_nesneler if ad not in globals()]
assert not eksik_nesneler, f"Önceki adımlardan gelmesi gereken nesneler yok: {eksik_nesneler}. Defteri baştan çalıştırın (D-95)."

BEKLENEN_CONFIG = "v1.2"   # bu kodun yazıldığı sözleşme sürümü (veri sabiti değil; CONFIG v1.3'te güncellenir)
assert CONFIG["CONFIG_SURUM"] == BEKLENEN_CONFIG, (
    f"CONFIG {CONFIG['CONFIG_SURUM']}: Adım 5 CONFIG {BEKLENEN_CONFIG} ile yazıldı. Sürüm değiştiyse değişiklik günlüğünde "
    f"Adım 5'i etkileyen satırları okuyun ve bu denetimi güncelleyin (D-95).")

# 2) Kısa adlar: hepsi CONFIG'ten yeniden kurulur (Adım 2–4'teki tol, bas, bit, tk, blm, maske adlarına güvenilmez)
SUT = CONFIG["sutunlar"]
BOLGE, ZAMAN, HEDEF, SINIF = SUT["bolge"], SUT["zaman"], SUT["hedef"], SUT["sinif"]
SC, RC = CONFIG["siniflandirma"], CONFIG["regresyon"]
TOHUM = CONFIG["tohum"]                               # D-101: her rastgele işlemde
CV_KATLARI = list(CONFIG["bolme"]["katlar"])          # K1…K5: ayar ve τ YALNIZ bunlarda seçilir (D-06)
SON_KAT = CONFIG["bolme"]["son_kat_adi"]              # "SON": eğitim 8–24 Ocak → test (Adım 6)

# 3) Bölge listeleri birbiriyle ve CONFIG'le tutarlı mı? (Adım 3'ten olduğu gibi kullanılır)
assert set(aktif_bolgeler).isdisjoint(dusuk_hacim) and \
    set(aktif_bolgeler) | set(dusuk_hacim) == set(izgara_bolgeleri()), "aktif_bolgeler ve dusuk_hacim ızgarayı tam bölmüyor (D-04)."
assert set(hacim_katmani.index) == set(izgara_bolgeleri()), "hacim_katmani her bölge için bir katman taşımalı (D-04)."
assert list(pd.to_datetime(list(kesinti_saatleri))) == list(pd.to_datetime(list(CONFIG["izgara"]["kesinti_saatleri"]))), \
    "kesinti_saatleri CONFIG'teki listeyle aynı değil (D-100)."
CONFIG_IZI = json.dumps(CONFIG, sort_keys=True, default=str)   # 5.11'de "CONFIG bu adımda değişmedi" kanıtı
print(f"scikit-learn {sklearn.__version__} · pandas {pd.__version__} · numpy {np.__version__} · CONFIG {CONFIG['CONFIG_SURUM']}")

# 4) CONFIG'te olmayan Adım 5 ayarları · hepsi CONFIG v1.3'e taşınacak
#    Izgaralar SADEDEN KARMAŞIĞA yazılır: ortalama ölçüt eşitse ızgarada önce gelen aday seçilir (D-119).
ADIM5_YEREL = {                                                                # CONFIG v1.3'e taşınacak
    "reg_agac_izgarasi": {"max_depth": (4, 6, 8, 10, 12, 15),                  # ONAYLANDI 11 Aralık: D-115
                          "min_samples_leaf": (100, 50, 20, 5)},               # ONAYLANDI 11 Aralık: D-115
    "reg_orman_izgarasi": {"min_samples_leaf": (20, 5),                        # ONAYLANDI 11 Aralık: D-116
                           "max_features": (0.33, 0.66)},                      # ONAYLANDI 11 Aralık: D-116
    "orman_agac_sayisi": 100,                                                  # ONAYLANDI 11 Aralık: D-116 (n_estimators, sabit)
    "orman_log1p": "yalniz_en_iyi_ham_ayar",                                   # ONAYLANDI 11 Aralık: D-116 · belge (kodu yönetmez)
    "sin_agac_izgarasi": {"max_depth": (3, 4, 5, 6, 8, 10),                    # ONAYLANDI 11 Aralık: D-117
                          "ccp_alpha": (0.001, 0.0005, 0.0001, 0.0)},          # ONAYLANDI 11 Aralık: D-117
    "sin_orman_izgarasi": {"min_samples_leaf": (20, 5),                        # ONAYLANDI 11 Aralık: D-118
                           "max_features": ("sqrt", 0.33)},                    # ONAYLANDI 11 Aralık: D-118
    "esitlik_kirma": "izgarada_once_gelen, sonra kucuk_tau",                   # ONAYLANDI 11 Aralık: D-119 · belge (kodu yönetmez)
    "esik_karsilastirma": ">=",                                                # ONAYLANDI 11 Aralık: D-120 (olasılık ≥ τ → yoğun)
    "sinif_ayar_secimi": "a",                                                  # ONAYLANDI 11 Aralık: D-121 ("a" | "b")
    "varyantlar": {"V1": ("kisa_ortalamalar", "std"),                          # ONAYLANDI 11 Aralık: D-122 (MA'sız)
                   "V2": ("ortalama", "std", "fark")},                         # ONAYLANDI 11 Aralık: D-122 (yalnız gecikme = "lag modeli")
    "orman_ek_denemeleri": True,                                               # ONAYLANDI 11 Aralık: D-123
    "sunum_agaci_secimi": "sinif_ayar_secimi ile aynı kural, α asıl ağaçla aynı",  # ONAYLANDI 11 Aralık: D-124 · belge (kodu yönetmez)
    "bolge_one_hot_263": False,                                                # ONAYLANDI 11 Aralık: D-125 (yapılmadı: süre) · belge (kodu yönetmez)
    "knn": False,                                                              # ONAYLANDI 11 Aralık: D-126 (uygulanmadı) · belge (kodu yönetmez)
    "permutasyon_onemi": False,                                                # ONAYLANDI 11 Aralık: D-127 (yapılmadı: süre) · belge (kodu yönetmez)
    "q90_tau": "kendi_tau",                                                    # ONAYLANDI 11 Aralık: D-128 · belge (kodu yönetmez)
    "kural_secimi": {"yogun": 2, "yogun_degil": 1},                            # ONAYLANDI 11 Aralık: D-144 (kapsamaya göre; eski no D-130, Adım 7/8 ile çakıştığı için taşındı)
    "son_egitim_satirlari": "ortak",                                           # ONAYLANDI 11 Aralık: D-129 · belge (kodu yönetmez)
    "cikti_klasoru": "adim5_ciktilar",                                         # CONFIG v1.3'e taşınacak (sonucu değiştirmez)
    "csv_dosyalari": {"cv_tahminleri": "adim5_cv_tahminleri.csv", "cv_ozet": "adim5_cv_ozet.csv",
                      "deney_gunlugu": "adim5_deney_gunlugu.csv"},             # CONFIG v1.3'e taşınacak
    "csv_kodlama": "utf-8-sig",                                                # Adım 4 ile aynı (BOM'lu UTF-8, ondalık nokta)
}
ESIK_KARSILASTIR = {">": operator.gt, ">=": operator.ge}[ADIM5_YEREL["esik_karsilastirma"]]

# 5) Test kilidi (S6, D-94)
TEST_BAS = CONFIG["bolme"]["test"][0]
ADIM5_TEST_AC = False      # Adım 6 test haftasını açarken True yapar; Adım 5'te HEP False
GIRDI_ZAMANLARI = []       # fit/predict'e giren her tablonun en geç zamanı (5.11'de "test açılmadı" kanıtı)


def test_gormedi(df):
    assert df[ZAMAN].max() < TEST_BAS, f"[TEST KİLİDİ] Tabloda {df[ZAMAN].max()} var; test haftası ({TEST_BAS}'ten sonrası) Adım 5'te açılmaz (S6, D-94)."


print(f"Test kilidi kuruldu: fit/predict'e giren hiçbir satır {TEST_BAS} ve sonrası olamaz · ADIM5_TEST_AC = {ADIM5_TEST_AC}")

# %% [markdown]
# ## 5.0b · Referans fonksiyonlar
#
# Bu hücre config_denetim'in [4] hücresindeki beş fonksiyonu **olduğu gibi** tanımlar: `ozellik_uret`, `kumelere_bol`,
# `sinif_sinirlari`, `sinif_etiketi`, `taban_ortalamalari`. Testin testi bu tanımlarla geçtiği için yeniden yazılmadı
# (D-07, D-08–D-11, D-13). Fonksiyonlar yalnız çağrıldıklarında çalışır.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [5.0b] config_denetim [4] hücresinden AYNEN kopyalanan beş referans fonksiyon (v1.2; değiştirilmedi)
# ════════════════════════════════════════════════════════════════════════════
import operator

import numpy as np
import pandas as pd


def ozellik_uret(ham, profil="ana", bolge_tablosu=None, cfg=None):
    """D-08–D-11: gecikmeler, hareketli pencereler (önce shift), lag1_fark, takvim, ilçe/hizmet one-hot.
    Bölmeden ÖNCE, kesintisiz seride, bölge bölge (groupby); NaN doldurulmaz; ilk L saat düşer."""
    cfg = _cfg(cfg)
    s, o, tk = cfg["sutunlar"], cfg["oznitelik"], cfg["takvim"]
    z, t, y = s["bolge"], s["zaman"], s["hedef"]
    ad = oznitelik_adlari(profil, cfg)
    df = ham.sort_values([z, t]).reset_index(drop=True)
    g = df.groupby(z, sort=False)[y]
    for k, n in ad["gecikme"].items():
        df[n] = g.shift(k)
    for w, n in ad["ortalama"].items():
        df[n] = g.transform(lambda x: x.shift(o["pencere_kaydirma"]).rolling(w).mean())
    for w, n in ad["std"].items():
        df[n] = g.transform(lambda x: x.shift(o["pencere_kaydirma"]).rolling(w).std(ddof=o["std_ddof"]))
    if ad["fark"]:
        b = o["lag1_fark_bilesenleri"]
        df[ad["fark"]] = df[ad["gecikme"][b["gecikme"]]] - df[ad["ortalama"][b["ortalama_penceresi"]]]
    df[tk["saat"]] = df[t].dt.hour
    df[tk["haftanin_gunu"]] = df[t].dt.dayofweek
    df[tk["hafta_sonu"]] = df[t].dt.dayofweek.isin(tk["hafta_sonu_gunleri"]).astype(int)
    df[tk["tatil"]] = df[t].dt.normalize().isin(pd.to_datetime(list(tk["tatil_gunleri"]))).astype(int)
    if bolge_tablosu is not None:  # D-11: sabit lookup tablosu; kategori kümesi bölmeden etkilenmez
        df = df.merge(bolge_tablosu, on=z, how="left")
        bk = cfg["bolge_kodlama"]
        for sut, onek in zip(bk["one_hot"], bk["one_hot_onekleri"]):
            df = pd.concat([df, pd.get_dummies(df[s[sut]], prefix="", prefix_sep="").add_prefix(onek).astype(int)],
                           axis=1)
    ilk = cfg["izgara"]["baslangic"] + sure(en_uzun_geriye_bakis(profil, cfg), cfg)
    return df[df[t] >= ilk].reset_index(drop=True)


def kumelere_bol(ozl, kat, profil="ana", cfg=None):
    """D-05, D-06: katın kümeleri (zamana göre; bütün bölgeler, D-02 satır çıkarmasından önce)."""
    cfg = _cfg(cfg)
    t = cfg["sutunlar"]["zaman"]
    return {ad: ozl[(ozl[t] >= b) & (ozl[t] <= e)].reset_index(drop=True)
            for ad, (b, e) in kat_araliklari(kat, profil, cfg).items()}


def sinif_sinirlari(egitim, cfg=None):
    """D-13, D-103: sınır(z) = max(eğitimdeki yüzdelik, alt taban); yalnız verilen eğitim diliminden."""
    cfg = _cfg(cfg)
    s, sc = cfg["sutunlar"], cfg["siniflandirma"]
    q = egitim.groupby(s["bolge"])[s["hedef"]].quantile(sc["yuzdelik"], interpolation=sc["yuzdelik_yontemi"])
    return np.maximum(q, sc["sinir_alt_tabani"])


def sinif_etiketi(df, sinirlar, cfg=None):
    """D-13: yoğun = 1[y > sınır]; y NaN ise etiket NaN."""
    cfg = _cfg(cfg)
    s, sc = cfg["sutunlar"], cfg["siniflandirma"]
    karsilastir = {">": operator.gt, ">=": operator.ge}[sc["karsilastirma"]]
    e = karsilastir(df[s["hedef"]], df[s["bolge"]].map(sinirlar)).astype("float64")
    return e.where(df[s["hedef"]].notna())


def taban_ortalamalari(egitim, cfg=None):
    """D-07: B2a = eğitimdeki bütün hücrelerin ortalaması; B2b = bölgenin eğitim ortalaması."""
    cfg = _cfg(cfg)
    s = cfg["sutunlar"]
    return {"B2a": egitim[s["hedef"]].mean(), "B2b": egitim.groupby(s["bolge"])[s["hedef"]].mean()}

# %% [markdown]
# ## 5.1 · Öznitelikler (D-08–D-11)
#
# Bu hücre öznitelik tablosunu iki profil için kurar ve sözleşmeyle denetler: ana profil (gecikmeler 1, 2, 3, 24, 168;
# ma_3, ma_24, ma_168, roll_std_24h, lag1_fark) ve duyarlılık profili (lag_168, ma_168 ve lag1_fark yok; eğitim 2 Ocak'tan).
#
# - **Neden önce bölge bölge `shift(1)`, sonra pencere (S7, D-09):** karar anı saat başı t'dir; t'de yalnız t−1 ve
#   öncesi bilinir (D-90). Pencere kaydırılmadan alınsaydı t saatinin kendi binişini, yani hedefi içerirdi. Gruplama
#   bölge bölge yapılır; yapılmasaydı bir bölgenin ilk gecikmesi önceki bölgenin son saatinden gelirdi.
# - **Neden bölmeden önce ve kesintisiz seride (D-08):** gecikme hiçbir şey öğrenmez, yalnız geçmişi taşır. Her kümede
#   ayrı hesaplansaydı doğrulamanın ilk 168 saati NaN olurdu; kesintisiz seride doğrulama başındaki `lag_1` bir önceki
#   saatin gerçek değeridir (BO-04 bunu her katta denetler).
# - **Test saatinin gecikmesi neden sızıntı değildir (D-90, D-93):** 25 Ocak 10:00'un `lag_1`'i 09:00'un binişidir;
#   saat 10:00'da bu sayı kapanmıştır ve karar anında bilinir. Sızıntı, t'nin kendisini ya da sonrasını görmektir;
#   gelecek-bozma testi (OZ-14) bunu her CV katının başında ve test başında sınar.
# - **One-hot neden sabit `bolge_tablosu`'ndan (Ç7, Ç8, D-11):** scikit-learn ağacı sayısal girdi ister, kategoriler
#   one-hot kodlanır [H06-sunum · s.29] (Ç7). Bölge numarası satır kimliği gibi atılmaz ama sayı olarak da girmez (Ç8,
#   MG-01); ilçe ve hizmet bölgesi sabit bölge tablosundan gelir. Kategori kümesi veriden öğrenilmediği için bölmeden
#   önce kodlamak sızıntı değildir; eğitimde görülmeyen kategori sorunu da doğmaz.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [5.1] Öznitelik tablosu: ana ve duyarlılık profili (bölmeden ÖNCE, kesintisiz seride, bölge bölge)
# ════════════════════════════════════════════════════════════════════════════
t0 = time.perf_counter()
ozl = ozellik_uret(ham, "ana", bolge_tablosu)            # öğrenmez: yalnız geçmişi kaydırır (D-08–D-11)
ozl_d = ozellik_uret(ham, "duyarlilik", bolge_tablosu)   # D-08 duyarlılık denemesi: 2 Ocak'tan başlar

# Sözleşme denetimi: sütunlar, saat sayıları, lag_k = y.shift(k), pencereler, bölge izolasyonu, gelecek-bozma testi
sozlesme_denetimi(ozl, "ozellikli", profil="ana", ham=ham,
                  ozellik_fn=lambda h: ozellik_uret(h, "ana", bolge_tablosu))
sozlesme_denetimi(ozl_d, "ozellikli", profil="duyarlilik", ham=ham,
                  ozellik_fn=lambda h: ozellik_uret(h, "duyarlilik", bolge_tablosu))

# Model sütunlarının SABİT listesi: profilin öznitelikleri + ilçe/hizmet one-hot (ham metin sütunları hariç)
HAM_METIN = [SUT[k] for k in CONFIG["bolge_kodlama"]["one_hot"]]          # "ilce", "hizmet_bolgesi": modele girmez (MG-01)
ONEKLER = CONFIG["bolge_kodlama"]["one_hot_onekleri"]                     # "ilce_", "hizmet_"
ONE_HOT = {onek: [c for c in ozl.columns if str(c).startswith(onek) and c not in HAM_METIN] for onek in ONEKLER}
OZ_SUTUNLARI = oznitelik_adlari("ana")["hepsi"] + [c for onek in ONEKLER for c in ONE_HOT[onek]]
OZ_SUTUNLARI_D = oznitelik_adlari("duyarlilik")["hepsi"] + [c for onek in ONEKLER for c in ONE_HOT[onek]]
OZ_SUTUNLARI_PROFIL = {"ana": OZ_SUTUNLARI, "duyarlilik": OZ_SUTUNLARI_D}

# One-hot: her satırda ilçe grubunda tam bir 1, hizmet bölgesi grubunda tam bir 1 (D-11)
for tablo_adi, tablo in [("ozl", ozl), ("ozl_d", ozl_d)]:
    for onek in ONEKLER:
        toplam = tablo[ONE_HOT[onek]].sum(axis=1)
        assert (toplam == 1).all(), f"{tablo_adi}: '{onek}*' grubunda {int((toplam != 1).sum())} satırın toplamı 1 değil (D-11)."
assert all(c in ozl_d.columns for c in OZ_SUTUNLARI_D), "Duyarlılık tablosunda one-hot sütunları eksik (D-11)."

print(f"ozl   shape={ozl.shape} · ozl_d shape={ozl_d.shape} · ilk zaman: ana {ozl[ZAMAN].min()} · duyarlılık {ozl_d[ZAMAN].min()}")
print(f"Ana profil model sütunları ({len(OZ_SUTUNLARI)} = {len(oznitelik_adlari('ana')['hepsi'])} öznitelik + "
      f"{len(OZ_SUTUNLARI) - len(oznitelik_adlari('ana')['hepsi'])} one-hot): {OZ_SUTUNLARI}")
print(f"Duyarlılık profili ({len(OZ_SUTUNLARI_D)}): {OZ_SUTUNLARI_D}")
print(f"One-hot satır toplamları her satırda 1 ✔ · süre {time.perf_counter() - t0:.1f} sn")

# %% [markdown]
# ## 5.2 · İlişkili öznitelikler (D-96)
#
# Bu hücre SON eğitim diliminde (8–24 Ocak) ve aktif bölgelerin model satırlarında Pearson ve Spearman korelasyon
# matrislerini hesaplar; |r| ≥ CONFIG eşiği olan çiftleri listeler [H02-detay · s.5; O7]. **Betimseldir; bir ayara
# aktarılmaz, kNN kurulmadığı için eleme yoktur.** Ağaç ve ormanda hiçbir sütun silinmez (D-96); tablo yalnız 5.9'daki
# önem yorumunu gruplamak içindir: ilişkili iki sütun önemi aralarında bölüşür [H07-ders-notu · s.11].

# %%
# ════════════════════════════════════════════════════════════════════════════
# [5.2] Pearson ve Spearman: SON eğitim dilimi, aktif bölgelerin model satırları (betimsel)
# ════════════════════════════════════════════════════════════════════════════
son_bas, son_bit = kat_araliklari(SON_KAT)["egitim"]                 # 8 Ocak 00:00 – 24 Ocak 23:00
son_egitim = ozl[(ozl[ZAMAN] >= son_bas) & (ozl[ZAMAN] <= son_bit)]
test_gormedi(son_egitim)
M_kor = model_satirlari(son_egitim, aktif_bolgeler)[OZ_SUTUNLARI]
sabit_sutunlar = [c for c in OZ_SUTUNLARI if M_kor[c].nunique() <= 1]  # varyansı 0: korelasyon tanımsız
kor_sutunlari = [c for c in OZ_SUTUNLARI if c not in sabit_sutunlar]
pearson = M_kor[kor_sutunlari].corr(method="pearson")     # uydur: SON eğitimi | uygula: — (betimsel)
spearman = M_kor[kor_sutunlari].corr(method="spearman")   # uydur: SON eğitimi | uygula: — (betimsel)

KOR_ESIGI = CONFIG["eda"]["korelasyon_esigi"]
ciftler = []
for i, a in enumerate(kor_sutunlari):
    for b in kor_sutunlari[i + 1:]:
        p, s = pearson.loc[a, b], spearman.loc[a, b]
        if max(abs(p), abs(s)) >= KOR_ESIGI:
            ciftler.append({"sutun_1": a, "sutun_2": b, "pearson": round(p, 3), "spearman": round(s, 3)})
iliskili_ciftler = pd.DataFrame(ciftler, columns=["sutun_1", "sutun_2", "pearson", "spearman"])
print(f"SON eğitimi: {len(M_kor)} model satırı · {len(kor_sutunlari)} sütun · varyansı 0 olan sütun: {sabit_sutunlar or 'yok'}")
print(f"|r| ≥ {KOR_ESIGI} (Pearson ya da Spearman) olan çift sayısı: {len(iliskili_ciftler)} · hiçbir sütun silinmez (D-96)")
display(iliskili_ciftler)

# %% [markdown]
# ## 5.3 · Kat hazırlığı (D-05, D-06, D-07, D-13, DÖ-1)
#
# `kat_hazirla` her katta aynı sırayı izler: zamana göre böl → sınıf sınırını ve B2a/B2b'yi **yalnız eğitim dilimden**
# hesapla → etiketi eğitime ve doğrulamaya uygula → sözleşme denetimi → modelin eğitim satırlarını (`model_satirlari`,
# aktif bölgeler) ve karşılaştırmanın ortak satırlarını (`degerlendirme_satirlari`, 263 bölge) ayır. Adım 6 da bu
# fonksiyonu kullanır.
#
# **SON katı:** sözleşme denetimi (BO-02, BO-03) test penceresinin sınırını denetlediği için test kümesini görür; bu
# öğrenme değildir. Test kümesine etiket eklenmez ve denetimden hemen sonra sözlükten çıkarılır. Adım 6
# `ADIM5_TEST_AC = True` yapınca aynı fonksiyon testi etiketler (SON sınırlarıyla) ve ortak test satırlarını döndürür.
#
# **Duyarlılık profili:** eğitim 2 Ocak'tan başlar (`kat_araliklari` profilden okur), ama değerlendirme ana profilin
# ortak satırlarında yapılır; iki tablo (bolge, zaman) anahtarıyla birleştirilir (DÖ-1).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [5.3] kat_hazirla: bölme, sınırlar, tabanlar, etiket, sözleşme denetimi, model ve ortak satırlar
# ════════════════════════════════════════════════════════════════════════════
ANAHTAR = [BOLGE, ZAMAN]


def kat_hazirla(kat, ozl, profil="ana", cfg=CONFIG, ozl_ana=None):
    """Bir katı modele hazırlar. Öğrenen her şey (sınır, B2a, B2b) yalnız katın eğitim diliminden (S1, S10).
    Dönüş: {'kat', 'profil', 'egitim_model', 'ortak': {küme: tablo}, 'disarida', 'sinirlar', 'tabanlar'}."""
    kumeler = kumelere_bol(ozl, kat, profil, cfg)
    assert ADIM5_TEST_AC or kumeler["egitim"][ZAMAN].max() < TEST_BAS, f"[TEST KİLİDİ] {kat} eğitim diliminde test haftası var (S6)."
    GIRDI_ZAMANLARI.append(kumeler["egitim"][ZAMAN].max())   # sınır ve B2a/B2b'yi hesaplayan dilimin en geç zamanı
    sinirlar = sinif_sinirlari(kumeler["egitim"], cfg)       # uydur: eğitim | uygula: eğitim, doğrulama (Adım 6: test)
    tabanlar = taban_ortalamalari(kumeler["egitim"], cfg)    # uydur: eğitim | uygula: B2b → düşük hacimli bölgelerin tahmini
    for ad in kumeler:
        if ad != "test" or ADIM5_TEST_AC:                    # Adım 5'te test etiketlenmez
            kumeler[ad][SINIF] = sinif_etiketi(kumeler[ad], sinirlar, cfg)   # uygula: eğitimden gelen sınır
    sozlesme_denetimi(kumeler, "bolunmus", profil=profil, kat=kat, ham=ham, sinirlar=sinirlar,
                      dusuk_hacim=dusuk_hacim, hacim_katmani=hacim_katmani, taban_ortalamalari=tabanlar,
                      config=cfg, sessiz=True)
    if "test" in kumeler and not ADIM5_TEST_AC:
        kumeler.pop("test")                                  # Adım 5'te test kümesi bundan sonra hiçbir yerde yok (S6)
    if profil == "ana":                                      # DÖ-1: 263 bölge ∩ y dolu ∩ ana profilin öznitelikleri dolu
        ortak = {ad: degerlendirme_satirlari(k, aktif_bolgeler, cfg).reset_index(drop=True) for ad, k in kumeler.items()}
    else:                                                    # başka profil: ana profilin ortak satırlarında ölçülür
        ana_araliklar = kat_araliklari(kat, "ana", cfg)
        ortak = {}
        for ad, k in kumeler.items():
            b, e = ana_araliklar[ad]
            ana_kume = ozl_ana[(ozl_ana[ZAMAN] >= b) & (ozl_ana[ZAMAN] <= e)]
            anahtar = degerlendirme_satirlari(ana_kume, aktif_bolgeler, cfg)[ANAHTAR]
            ortak[ad] = k.merge(anahtar, on=ANAHTAR, how="inner")
            assert ortak[ad].set_index(ANAHTAR).sort_index().index.equals(anahtar.set_index(ANAHTAR).sort_index().index), \
                f"{kat}/{ad} ({profil}): ortak satırlar ana profille birebir aynı değil (DÖ-1)."
    return {"kat": kat, "profil": profil,
            "egitim_model": model_satirlari(kumeler["egitim"], aktif_bolgeler, profil, cfg),  # D-02 + D-04
            "ortak": ortak, "disarida": {ad: len(kumeler[ad]) - len(ortak[ad]) for ad in ortak},
            "sinirlar": sinirlar, "tabanlar": tabanlar}


t0 = time.perf_counter()
hazirlar = {kat: kat_hazirla(kat, ozl) for kat in CV_KATLARI}   # K1–K5, ana profil
hazir_son = kat_hazirla(SON_KAT, ozl)                              # SON: eğitim 8–24 Ocak; test denetimden sonra çıkarıldı
assert "test" not in hazir_son["ortak"], "Test kümesi Adım 5'te açık kalmış (S6)."

satir_tablosu = pd.DataFrame([{
    "kat": h["kat"], "egitim_basi": h["egitim_model"][ZAMAN].min(), "egitim_sonu": h["egitim_model"][ZAMAN].max(),
    "egitim_model_satiri": len(h["egitim_model"]), "egitim_ortak_satiri": len(h["ortak"]["egitim"]),
    "dogrulama_ortak_satiri": len(h["ortak"]["dogrulama"]) if "dogrulama" in h["ortak"] else None,
    "ortak_disinda_kalan": sum(h["disarida"].values()),
    "yogun_orani_egitim_aktif": round(h["egitim_model"][SINIF].mean(), 4),
    "yogun_orani_dogrulama_263": round(h["ortak"]["dogrulama"][SINIF].mean(), 4) if "dogrulama" in h["ortak"] else None,
} for h in [*hazirlar.values(), hazir_son]])
display(satir_tablosu)

# D-105: yoğun oranı SON eğitiminde (8–24 Ocak), aktif bölgelerde, SON sınırlarıyla ölçülür
yogun_orani_son = hazir_son["egitim_model"][SINIF].mean()        # uydur: SON eğitimi | uygula: SMOTE denemesinin tetiklenmesi
smote_gerekli = bool(yogun_orani_son < SC["smote_oran_esigi"])
print(f"D-105: SON eğitimi yoğun oranı = {yogun_orani_son:.4f} · eşik {SC['smote_oran_esigi']} → "
      f"{'SMOTE ayrı deneme olarak yapılacak (5.7d)' if smote_gerekli else 'SMOTE gerekmedi'} · süre {time.perf_counter() - t0:.1f} sn")

# %% [markdown]
# ## 5.4 · Ölçütler, tahmin yardımcıları ve deney günlüğü (D-04, D-13, D-15, D-21, D-94)
#
# Bu hücre bütün denemelerin kullandığı küçük yardımcıları tanımlar. Regresyonda MAE ana ölçüttür; RMSE, işaretli hata
# (tahmin − gerçek) ve R² yardımcıdır; MAPE yoktur (D-15). Sınıflandırmada F2 ana ölçüttür; duyarlılık, kesinlik ve MCC
# yardımcıdır. **Her ölçüt 263 bölgenin ortak satırlarında** hesaplanır: aktif bölgelerde modelin tahmini, düşük hacimli
# bölgelerde o katın B2b'si (regresyon) ya da 1[B2b > sınır] kuralı (sınıflandırma, τ'dan bağımsız; D-04, D-13, D-102).
#
# Her fit ve predict'ten önce `girdi_denetimi` üç şeyi denetler: `model_girdisi_denetimi` (MG-01, MG-02), test kilidi ve
# X'in sütunlarının sabit listeyle (`OZ_SUTUNLARI`) aynı sırada olması. Her yapılandırma `deney_gunlugu`'ne bir
# kimlikle yazılır (D-94).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [5.4] Ölçütler, model kurucu, fit/tahmin yardımcıları, τ ile etiketleme, deney günlüğü
# ════════════════════════════════════════════════════════════════════════════
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.metrics import (average_precision_score, fbeta_score, matthews_corrcoef, mean_absolute_error,
                             mean_squared_error, precision_score, r2_score, recall_score)
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor, export_text

# Ölçütler (D-15) · birim: biniş/saat
REG_OLCUTLERI = {
    "MAE": lambda y, t: mean_absolute_error(y, t),
    "RMSE": lambda y, t: float(np.sqrt(mean_squared_error(y, t))),
    "isaretli_hata": lambda y, t: float(np.mean(np.asarray(t) - np.asarray(y))),   # tahmin − gerçek; eksi → az tahmin
    "R2": lambda y, t: r2_score(y, t),
}
SIN_OLCUTLERI = {
    "F2": lambda y, e: fbeta_score(y, e, beta=SC["f_beta"], zero_division=0),
    "duyarlilik": lambda y, e: recall_score(y, e, zero_division=0),
    "kesinlik": lambda y, e: precision_score(y, e, zero_division=0),
    "MCC": lambda y, e: matthews_corrcoef(y, e),
}
assert tuple(REG_OLCUTLERI) == tuple(CONFIG["olcutler"]["regresyon"]), "Regresyon ölçütleri CONFIG'le aynı değil (D-15)."

# Karar eşiği adayları (D-102): 0,05 … 0,95, adım 0,05 → 19 aday
_tb, _ts, _ta = SC["esik_taramasi"]
TAULAR = np.round(np.linspace(_tb, _ts, int(round((_ts - _tb) / _ta)) + 1), int(np.ceil(-np.log10(_ta))))  # adımın basamağına yuvarlanır


def model_kur(gorev, tur, ayarlar):
    """gorev: 'reg' | 'sin' · tur: 'agac' | 'orman'. Ölçekleme yok (D-21); rastgelelik CONFIG tohumuyla (D-101)."""
    n_agac = ADIM5_YEREL["orman_agac_sayisi"]
    if gorev == "reg" and tur == "agac":
        return DecisionTreeRegressor(random_state=TOHUM, **ayarlar)
    if gorev == "reg":
        return RandomForestRegressor(n_estimators=n_agac, n_jobs=-1, random_state=TOHUM, **ayarlar)
    if tur == "agac":
        return DecisionTreeClassifier(class_weight=SC["sinif_agirligi"], random_state=TOHUM, **ayarlar)
    return RandomForestClassifier(n_estimators=n_agac, class_weight=SC["sinif_agirligi"], n_jobs=-1,
                                  random_state=TOHUM, **ayarlar)


def girdi_denetimi(df, sutunlar, profil="ana"):
    """Her fit/predict'ten önce: MG-01/MG-02, test kilidi, sabit sütun sırası. X'i döndürür."""
    X = df[sutunlar]
    model_girdisi_denetimi(X, profil)
    if not ADIM5_TEST_AC:
        test_gormedi(df)
    assert list(X.columns) == [c for c in OZ_SUTUNLARI_PROFIL[profil] if c in set(sutunlar)], \
        "X'in sütunları sabit OZ_SUTUNLARI sırasında değil."
    GIRDI_ZAMANLARI.append(df[ZAMAN].max())
    return X


def regresyon_fit(model, hazir, sutunlar, hedef_donusumu, profil="ana"):
    """Model YALNIZ katın eğitim diliminde, aktif bölgelerin model satırlarında fit edilir (D-04, D-02)."""
    assert hedef_donusumu in RC["hedef_donusumleri"]
    M = hazir["egitim_model"]
    X = girdi_denetimi(M, sutunlar, profil)
    y = M[HEDEF] if hedef_donusumu == "ham" else np.log1p(M[HEDEF])   # log1p satır bazlı, öğrenmez (D-21)
    return model.fit(X, y)                                            # uydur: katın eğitimi | uygula: doğrulama (Adım 6: test)


def sinif_fit(model, hazir, sutunlar, profil="ana"):
    """Sınıflandırıcı YALNIZ katın eğitim diliminde, aktif bölgelerin model satırlarında fit edilir (D-13)."""
    M = hazir["egitim_model"]
    X = girdi_denetimi(M, sutunlar, profil)
    return model.fit(X, M[SINIF].astype(int))                         # uydur: katın eğitimi | uygula: doğrulama (Adım 6: test)


def regresyon_tahmini(model, hazir, hedef_donusumu, kume="dogrulama", sutunlar=None, profil="ana"):
    """Ortak satırlarda (263 bölge) tek tahmin serisi: aktif bölgede model (log1p ise expm1, sonra 0 alt sınırı),
    düşük hacimli bölgede o katın B2b'si (D-04, D-21). İndeks: (bolge, zaman)."""
    sutunlar = OZ_SUTUNLARI_PROFIL[profil] if sutunlar is None else sutunlar
    df = hazir["ortak"][kume]
    assert ADIM5_TEST_AC or df[ZAMAN].max() < TEST_BAS, f"[TEST KİLİDİ] {kume} ortak satırlarında test haftası var: {df[ZAMAN].max()} (S6)."
    GIRDI_ZAMANLARI.append(df[ZAMAN].max())                                      # düşük hacimli bölge satırları dahil (263 bölge)
    aktif = df[BOLGE].isin(aktif_bolgeler).to_numpy()
    tahmin = np.empty(len(df))
    X = girdi_denetimi(df[aktif], sutunlar, profil)
    assert list(model.feature_names_in_) == list(X.columns)
    t = model.predict(X)                                                         # uygula: aktif bölgeler
    if hedef_donusumu == "log1p":
        t = np.expm1(t)                                                          # biniş/saat birimine dönüş (D-21)
    tahmin[aktif] = np.maximum(t, RC["negatif_tahmin_alt_siniri"])               # negatif tahmin 0'a çekilir
    tahmin[~aktif] = df.loc[~aktif, BOLGE].map(hazir["tabanlar"]["B2b"]).to_numpy()  # B2b: uydur: katın eğitimi | uygula: düşük hacimli
    assert not np.isnan(tahmin).any(), "Tahminde NaN var (ortak satırlarda olmamalı)."
    return pd.Series(tahmin, index=pd.MultiIndex.from_frame(df[ANAHTAR]), name="tahmin")


def sinif_olasiligi(model, hazir, kume="dogrulama", sutunlar=None, profil="ana"):
    """Ortak satırlarda (263 bölge): aktif bölgede predict_proba[:, 1]; düşük hacimli bölgede τ'dan bağımsız sabit
    etiket 1[B2b > sınır] (D-13). İndeks: (bolge, zaman)."""
    sutunlar = OZ_SUTUNLARI_PROFIL[profil] if sutunlar is None else sutunlar
    df = hazir["ortak"][kume]
    assert ADIM5_TEST_AC or df[ZAMAN].max() < TEST_BAS, f"[TEST KİLİDİ] {kume} ortak satırlarında test haftası var: {df[ZAMAN].max()} (S6)."
    GIRDI_ZAMANLARI.append(df[ZAMAN].max())                                      # düşük hacimli bölge satırları dahil (263 bölge)
    aktif = df[BOLGE].isin(aktif_bolgeler).to_numpy()
    olasilik = np.full(len(df), np.nan)
    X = girdi_denetimi(df[aktif], sutunlar, profil)
    olasilik[aktif] = model.predict_proba(X)[:, list(model.classes_).index(1)]  # uygula: aktif bölgeler
    karsilastir = {">": operator.gt, ">=": operator.ge}[SC["karsilastirma"]]
    kural = karsilastir(df[BOLGE].map(hazir["tabanlar"]["B2b"]), df[BOLGE].map(hazir["sinirlar"]))  # D-13 · B2b ve sınır: uydur: katın eğitimi | uygula: düşük hacimli bölgeler
    sabit = np.where(aktif, np.nan, kural.astype(float))
    return pd.DataFrame({"aktif": aktif, "olasilik": olasilik, "sabit_etiket": sabit},
                        index=pd.MultiIndex.from_frame(df[ANAHTAR]))


def etiketle(olas, tau):
    """τ'da etiket: aktif bölgede olasılık ≥ τ → yoğun (D-120); düşük hacimli bölgede sabit etiket (her τ'da aynı)."""
    return np.where(olas["aktif"], ESIK_KARSILASTIR(olas["olasilik"], tau), olas["sabit_etiket"]).astype(int)


deney_gunlugu = []


def deney_kaydet(model, profil, hedef_donusumu, varyant, ayarlar, olcut, kat_degerleri, egitim_skoru, sure_sn, tau=None):
    """D-94: her yapılandırma bir kimlikle; K1…K5, ort, ss (n − 1), eğitim skoru, süre, tohum."""
    d = pd.Series(kat_degerleri)[CV_KATLARI]
    deney_gunlugu.append({
        "deney_id": f"A5-{len(deney_gunlugu) + 1:03d}", "model": model, "profil": profil,
        "hedef_donusumu": hedef_donusumu, "oznitelik_varyanti": varyant,
        "ayarlar": json.dumps(ayarlar, ensure_ascii=False, sort_keys=True), "olcut": olcut, "tau": tau,
        **d.to_dict(), "ort": d.mean(), "ss": d.std(), "egitim_skoru": egitim_skoru,
        "sure_sn": round(sure_sn, 1), "tohum": TOHUM})
    return deney_gunlugu[-1]["deney_id"]


def reg_cv(tur, ayarlar, hedef_donusumu, katlar, sutunlar=None, profil="ana", varyant="ana"):
    """Bir regresyon yapılandırmasını K1–K5'te çalıştırır: her katta yalnız eğitimde fit, doğrulamanın ortak satırlarında ölç."""
    t_bas = time.perf_counter()
    sutunlar = OZ_SUTUNLARI_PROFIL[profil] if sutunlar is None else sutunlar
    olcut, egitim_mae, tahminler = {}, [], []
    for kat in CV_KATLARI:
        hazir = katlar[kat]
        model = regresyon_fit(model_kur("reg", tur, ayarlar), hazir, sutunlar, hedef_donusumu, profil)
        t_dog = regresyon_tahmini(model, hazir, hedef_donusumu, "dogrulama", sutunlar, profil)
        t_eg = regresyon_tahmini(model, hazir, hedef_donusumu, "egitim", sutunlar, profil)
        olcut[kat] = {ad: f(hazir["ortak"]["dogrulama"][HEDEF], t_dog) for ad, f in REG_OLCUTLERI.items()}
        egitim_mae.append(REG_OLCUTLERI["MAE"](hazir["ortak"]["egitim"][HEDEF], t_eg))
        tahminler.append(t_dog)
    olcut = pd.DataFrame(olcut).T
    deney_id = deney_kaydet(f"reg_{tur}", profil, hedef_donusumu, varyant, ayarlar, "MAE", olcut["MAE"],
                            float(np.mean(egitim_mae)), time.perf_counter() - t_bas)
    return {"deney_id": deney_id, "olcut": olcut, "egitim_MAE": float(np.mean(egitim_mae)),
            "tahmin": pd.concat(tahminler)}


def sin_cv(tur, ayarlar, katlar, sutunlar=None, profil="ana", varyant="ana", smote=False):
    """Bir sınıflandırma yapılandırmasını K1–K5'te çalıştırır; her katta 19 τ için F2, duyarlılık, kesinlik (263 bölge)."""
    sutunlar = OZ_SUTUNLARI_PROFIL[profil] if sutunlar is None else sutunlar
    egri, ap, olasiliklar = [], {}, []
    for kat in CV_KATLARI:
        hazir = katlar[kat]
        model = smote_modeli(tur, ayarlar) if smote else model_kur("sin", tur, ayarlar)
        model = sinif_fit(model, hazir, sutunlar, profil)
        o_dog = sinif_olasiligi(model, hazir, "dogrulama", sutunlar, profil)
        assert o_dog.index.equals(pd.MultiIndex.from_frame(hazir["ortak"]["dogrulama"][ANAHTAR])), f"{kat}: doğrulama dizini bozulmuş (S5)."
        o_eg = sinif_olasiligi(model, hazir, "egitim", sutunlar, profil)
        y_dog = hazir["ortak"]["dogrulama"][SINIF].astype(int).to_numpy()
        y_eg = hazir["ortak"]["egitim"][SINIF].astype(int).to_numpy()
        ap[kat] = average_precision_score(y_dog[o_dog["aktif"]], o_dog.loc[o_dog["aktif"], "olasilik"])  # yalnız aktif (D-121 b)
        for tau in TAULAR:
            e = etiketle(o_dog, tau)
            egri.append({"kat": kat, "tau": tau, **{ad: f(y_dog, e) for ad, f in SIN_OLCUTLERI.items()},
                         "F2_egitim": SIN_OLCUTLERI["F2"](y_eg, etiketle(o_eg, tau))})
        olasiliklar.append(o_dog)
    return {"egri": pd.DataFrame(egri), "AP": pd.Series(ap), "olasilik": pd.concat(olasiliklar)}


def en_iyi_tau(egri_ort):
    """D-102: beş katın ortalama F2'si en yüksek τ; eşitlikte küçük τ."""
    return egri_ort.sort_values(["F2", "tau"], ascending=[False, True]).iloc[0]


def sin_kaydet(sonuc, model_adi, ayarlar, sure_sn, varyant="ana", profil="ana"):
    """Bir sınıflandırma adayını deney günlüğüne en iyi τ'sıyla yazar (F2, K1…K5, eğitim F2)."""
    ort = sonuc["egri"].groupby("tau", as_index=False)[["F2", "duyarlilik", "kesinlik", "MCC", "F2_egitim"]].mean()
    tau = en_iyi_tau(ort)["tau"]
    kat_f2 = sonuc["egri"][sonuc["egri"]["tau"] == tau].set_index("kat")["F2"]
    egitim_f2 = float(ort.loc[ort["tau"] == tau, "F2_egitim"].iloc[0])
    return deney_kaydet(model_adi, profil, "—", varyant, ayarlar, "F2", kat_f2, egitim_f2, sure_sn, tau=float(tau))


def smote_modeli(tur, ayarlar):
    """D-105: SMOTE yalnız eğitim katında (imblearn Pipeline fit sırasında örnekler; predict'te örnekleme yok)."""
    return ImbPipeline([("smote", SMOTE(k_neighbors=SC["smote_k_komsu"], random_state=TOHUM)),
                        ("model", model_kur("sin", tur, ayarlar))])


secilen_ayarlar = {"regresyon": {}, "siniflandirma": {}, "varyantlar": {},
                   "sinif_ayar_secimi": ADIM5_YEREL["sinif_ayar_secimi"]}


def dondur(bolum, ad, deger):
    """Seçilen ayarı dondurur; aynı ad farklı bir değerle yeniden yazılamaz (D-94)."""
    if ad in secilen_ayarlar[bolum]:
        assert secilen_ayarlar[bolum][ad] == deger, f"{bolum}/{ad} zaten donduruldu; değiştirilemez (D-94)."
    secilen_ayarlar[bolum][ad] = deger


def uc_uyarisi(ayarlar, izgara):
    """Seçilen değer ızgaranın bir ucundaysa yazar (ilk değer: sade uç, son değer: karmaşık uç; D-119 sırası).
    Izgarayı genişletmek yeni bir deneme sayılır ve deney günlüğüne yazılır (D-94)."""
    for uc_adi, sira in (("sade", 0), ("karmaşık", -1)):
        uclar = [k for k, v in ayarlar.items() if k in izgara and len(izgara[k]) > 1 and v == izgara[k][sira]]
        if uclar:
            print(f"NOT: seçilen {uclar} ızgaranın {uc_adi} ucunda; ızgara genişletilirse yeni denemeler deney günlüğüne yazılır (D-94).")


cv_sutunlari = {}   # 5.10'daki geniş tablonun sütunları: ad → (bolge, zaman) indeksli seri
print(f"Yardımcılar hazır · τ adayları: {len(TAULAR)} ({TAULAR[0]:.2f} … {TAULAR[-1]:.2f}) · τ yönü: olasılık "
      f"{ADIM5_YEREL['esik_karsilastirma']} τ → yoğun")

# %% [markdown]
# ## 5.5 · Regresyon ayar seçimi (D-12, D-21)
#
# **5.5a · Budanmış regresyon ağacı.** Izgara `max_depth × min_samples_leaf`, her aday ham ve log1p hedefle (D-21).
# Budama ön budamadır [H06-sunum · s.20]: α (`ccp_alpha`) yerine yaprak büyüklüğü kullanıldı, çünkü regresyonda α'nın
# birimi hedefin karesidir; ham ve log1p hedefte aynı α iki ayrı budama demek olurdu (D-115). Seçim ölçütü 5 katın
# ortak satırlardaki MAE ortalamasıdır; eşitlikte ızgarada önce gelen, yani daha sığ ağaç ve daha büyük yaprak, ham
# hedef seçilir (D-119).
#
# **Fit sayısı = aday × kat = (6 derinlik × 4 yaprak × 2 hedef) × 5 kat = 240** (her fit'in ardından eğitim ve doğrulama tahmini).
#
# **Ağaç ve orman eğitimdeki en yüksek değerin üstünü tahmin edemez:** yaprak, eğitimdeki değerlerin ortalamasını
# döndürür [H07-ders-notu · s.7]. Test haftası eğitimden %4,3 daha yoğun olduğu için zirve saatlerde az tahmin riski
# vardır (D-12); işaretli hata (tahmin − gerçek) bunu ölçmek için tutulur (D-15).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [5.5a] Regresyon ağacı: max_depth × min_samples_leaf × {ham, log1p} · K1–K5
# ════════════════════════════════════════════════════════════════════════════
t0 = time.perf_counter()


def izgara_adaylari(izgara):
    """Izgaranın bütün adayları, yazıldığı sırayla (sadeden karmaşığa; D-119)."""
    return [dict(zip(izgara, degerler)) for degerler in itertools.product(*izgara.values())]


def aday_satiri(sonuc, sira, ayarlar, hedef_donusumu):
    return {"deney_id": sonuc["deney_id"], "sira": sira, "hedef_donusumu": hedef_donusumu,
            "ayarlar": json.dumps(ayarlar), **ayarlar,
            "MAE_ort": sonuc["olcut"]["MAE"].mean(), "MAE_ss": sonuc["olcut"]["MAE"].std(),
            "MAE_egitim": sonuc["egitim_MAE"], "isaretli_hata_ort": sonuc["olcut"]["isaretli_hata"].mean()}


reg_sonuclari = {}
adaylar = izgara_adaylari(ADIM5_YEREL["reg_agac_izgarasi"])
print(f"fit sayısı = {len(adaylar) * len(RC['hedef_donusumleri'])} aday × {len(CV_KATLARI)} kat = "
      f"{len(adaylar) * len(RC['hedef_donusumleri']) * len(CV_KATLARI)}")
satirlar = []
for ayarlar in adaylar:
    for hedef_donusumu in RC["hedef_donusumleri"]:                  # "ham" önce (eşitlikte sade olan, D-119)
        s = reg_cv("agac", ayarlar, hedef_donusumu, hazirlar)        # uydur: her katın eğitimi | uygula: o katın doğrulaması
        reg_sonuclari[s["deney_id"]] = s
        satirlar.append(aday_satiri(s, len(satirlar), ayarlar, hedef_donusumu))
reg_agac_adaylari = pd.DataFrame(satirlar).sort_values(["MAE_ort", "sira"])   # seçim: 5 kat MAE ortalaması (D-12, D-15)
secilen = reg_agac_adaylari.iloc[0]                                           # uydur: K1–K5 doğrulama | uygula: SON modeli, Adım 6 testi
dondur("regresyon", "agac", {"ayarlar": json.loads(secilen["ayarlar"]),
                             "hedef_donusumu": secilen["hedef_donusumu"], "deney_id": secilen["deney_id"],
                             "MAE_ort": float(secilen["MAE_ort"]), "MAE_ss": float(secilen["MAE_ss"])})
print(f"Seçim ölçütü: {RC['ayar_secim_olcutu']} · ortak satırlar (263 bölge) · ilk 5 aday:")
display(reg_agac_adaylari.head(5).round(4))
uc_uyarisi(secilen_ayarlar["regresyon"]["agac"]["ayarlar"], ADIM5_YEREL["reg_agac_izgarasi"])
print(f"DONDURULDU · regresyon ağacı: {secilen_ayarlar['regresyon']['agac']} · süre {time.perf_counter() - t0:.1f} sn")

# %% [markdown]
# **5.5b · Rastgele orman (regresyon).** Küçük ızgara `min_samples_leaf × max_features`, ağaç sayısı sabit (D-116).
# `max_features` 0,33 regresyon ormanında önerilen p/3'tür [H07-detay · s.4, ek okuma]; 0,66 daha az rastgele bir
# ormandır. log1p yalnız ham hedefte en iyi çıkan ayarla denenir; bütçe ızgaranın tamamına yetmez (D-116).
# Orman ölçeklemeye duyarsızdır (D-21, O1) ve OOB skoru zaman sırasını gözetmediği için ayar ölçütü olarak kullanılmaz (Ç5, S9).
#
# **Fit sayısı = aday × kat = (2 yaprak × 2 öznitelik payı + 1 log1p) × 5 kat = 25** (her fit 100 ağaç).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [5.5b] Regresyon ormanı: min_samples_leaf × max_features (ham) + en iyi ayar log1p ile · K1–K5
# ════════════════════════════════════════════════════════════════════════════
t0 = time.perf_counter()
adaylar = izgara_adaylari(ADIM5_YEREL["reg_orman_izgarasi"])
print(f"fit sayısı = {len(adaylar) + 1} aday × {len(CV_KATLARI)} kat = {(len(adaylar) + 1) * len(CV_KATLARI)}")
satirlar = []
for ayarlar in adaylar:
    s = reg_cv("orman", ayarlar, "ham", hazirlar)                     # uydur: her katın eğitimi | uygula: o katın doğrulaması
    reg_sonuclari[s["deney_id"]] = s
    satirlar.append(aday_satiri(s, len(satirlar), ayarlar, "ham"))
en_iyi_ham = pd.DataFrame(satirlar).sort_values(["MAE_ort", "sira"]).iloc[0]
ayarlar = json.loads(en_iyi_ham["ayarlar"])
s = reg_cv("orman", ayarlar, "log1p", hazirlar)                       # D-116 · uydur: her katın eğitimi | uygula: o katın doğrulaması
reg_sonuclari[s["deney_id"]] = s
satirlar.append(aday_satiri(s, len(satirlar), ayarlar, "log1p"))
reg_orman_adaylari = pd.DataFrame(satirlar).sort_values(["MAE_ort", "sira"])
secilen = reg_orman_adaylari.iloc[0]                                  # uydur: K1–K5 doğrulama | uygula: SON modeli, Adım 6 testi
dondur("regresyon", "orman", {"ayarlar": json.loads(secilen["ayarlar"]),
                              "n_estimators": ADIM5_YEREL["orman_agac_sayisi"],
                              "hedef_donusumu": secilen["hedef_donusumu"], "deney_id": secilen["deney_id"],
                              "MAE_ort": float(secilen["MAE_ort"]), "MAE_ss": float(secilen["MAE_ss"])})
display(reg_orman_adaylari.head(5).round(4))
uc_uyarisi(secilen_ayarlar["regresyon"]["orman"]["ayarlar"], ADIM5_YEREL["reg_orman_izgarasi"])
print(f"DONDURULDU · regresyon ormanı: {secilen_ayarlar['regresyon']['orman']} · süre {time.perf_counter() - t0:.1f} sn")

for tur in ("agac", "orman"):                                         # 5.10'un geniş tablosu için doğrulama tahminleri
    cv_sutunlari[f"tah_reg_{tur}_ana"] = reg_sonuclari[secilen_ayarlar["regresyon"][tur]["deney_id"]]["tahmin"]

# %% [markdown]
# ## 5.6 · Regresyon ek denemeleri (D-08, D-09, D-11)
#
# Dondurulmuş ayarlarla ve aynı katlarda üç ek deneme. Ayarlar yeniden seçilmez; değişen tek şey öznitelik kümesidir.
#
# - **V1 "MA'sız":** ma_3, ma_24 ve roll_std_24h çıkar; ma_168, lag1_fark ve bölge sütunları kalır. MA'nın katkısı aynı
#   bölge sütunlarıyla ölçülür (D-09).
# - **V2 "yalnız gecikme":** bütün pencere sütunları (ma_*, roll_std_*, lag1_fark) çıkar; gecikmeler, takvim ve bölge
#   sütunları kalır. Kılavuzun Adım 6 tablosundaki "lag modeli" satırı budur (D-122).
# - **Duyarlılık profili (D-08):** gecikmeler {1, 2, 3, 24}, eğitim 2 Ocak'tan; lag_168, ma_168 ve lag1_fark yok.
#   Değerlendirme ana profilin ortak satırlarında yapılır (DÖ-1). Düşük hacimli bölgelerde bu profilin tahmini kendi
#   eğitim penceresinin (2 Ocak'tan) B2b'sidir; bu yüzden farkın çok küçük bir kısmı model dışından gelir.
#
# Fark katlar arası standart sapmanın içindeyse belirleyici sayılmaz [H09-sunum · s.51]. Varyantlar ve duyarlılık
# hem ağaçla hem ormanla çalışır (D-123). D-11'deki 263 sütunlu bölge one-hot'u **yapılmadı, nedeni süre** (D-125);
# kNN regresyonu **uygulanmadı** (D-126).
#
# **Fit sayısı = aday × kat = (3 deneme × 2 model) × 5 kat = 30.**

# %%
# ════════════════════════════════════════════════════════════════════════════
# [5.6] Ek denemeler: V1 (MA'sız), V2 (yalnız gecikme), duyarlılık profili · dondurulmuş ayarlar · K1–K5
# ════════════════════════════════════════════════════════════════════════════
t0 = time.perf_counter()


def varyant_sutunlari(varyant):
    """ADIM5_YEREL'deki grup adlarından çıkarılacak sütunları çözer; kalan sütunlar OZ_SUTUNLARI sırasındadır (D-122)."""
    ad = oznitelik_adlari("ana")
    fark_penceresi = CONFIG["oznitelik"]["lag1_fark_bilesenleri"]["ortalama_penceresi"]   # ma_168 (D-11)
    gruplar = {"kisa_ortalamalar": [n for w, n in ad["ortalama"].items() if w != fark_penceresi],   # D-09: ma_3, ma_24
               "ortalama": list(ad["ortalama"].values()), "std": list(ad["std"].values()),
               "fark": [ad["fark"]] if ad["fark"] else []}
    cikar = {c for g in ADIM5_YEREL["varyantlar"][varyant] for c in gruplar[g]}
    return [c for c in OZ_SUTUNLARI if c not in cikar]


for varyant in ADIM5_YEREL["varyantlar"]:
    dondur("varyantlar", varyant, varyant_sutunlari(varyant))
dondur("varyantlar", "duyarlilik", OZ_SUTUNLARI_D)
hazirlar_d = {kat: kat_hazirla(kat, ozl_d, "duyarlilik", ozl_ana=ozl) for kat in CV_KATLARI}   # eğitim 2 Ocak'tan
print("Duyarlılık ortak satırlar (K1–K5 doğrulama / dışarıda):",
      {k: (len(h["ortak"]["dogrulama"]), h["disarida"]["dogrulama"]) for k, h in hazirlar_d.items()},
      "· ana profil:", {k: len(h["ortak"]["dogrulama"]) for k, h in hazirlar.items()})

turler = ["agac", "orman"] if ADIM5_YEREL["orman_ek_denemeleri"] else ["agac"]
print(f"fit sayısı = {(len(ADIM5_YEREL['varyantlar']) + 1) * len(turler)} aday × {len(CV_KATLARI)} kat = "
      f"{(len(ADIM5_YEREL['varyantlar']) + 1) * len(turler) * len(CV_KATLARI)}")
ek_satirlar = []
for tur in turler:
    sec = secilen_ayarlar["regresyon"][tur]
    ana = reg_sonuclari[sec["deney_id"]]
    ek_satirlar.append({"model": f"reg_{tur}", "varyant": "ana", "deney_id": sec["deney_id"],
                        "sutun_sayisi": len(OZ_SUTUNLARI), "MAE_ort": ana["olcut"]["MAE"].mean(),
                        "MAE_ss": ana["olcut"]["MAE"].std(), "fark_ort": 0.0, "fark_ss": 0.0,
                        "isaretli_hata_ort": ana["olcut"]["isaretli_hata"].mean()})
    denemeler = [(v, hazirlar, secilen_ayarlar["varyantlar"][v], "ana") for v in ADIM5_YEREL["varyantlar"]]
    denemeler.append(("duyarlilik", hazirlar_d, OZ_SUTUNLARI_D, "duyarlilik"))
    for varyant, katlar, sutunlar, profil in denemeler:
        s = reg_cv(tur, sec["ayarlar"], sec["hedef_donusumu"], katlar, sutunlar, profil, varyant)  # uydur: kat eğitimi | uygula: kat doğrulaması
        reg_sonuclari[s["deney_id"]] = s
        fark = s["olcut"]["MAE"] - ana["olcut"]["MAE"]               # aynı katlarda eşli fark (+ → ana daha iyi)
        ek_satirlar.append({"model": f"reg_{tur}", "varyant": varyant, "deney_id": s["deney_id"],
                            "sutun_sayisi": len(sutunlar), "MAE_ort": s["olcut"]["MAE"].mean(),
                            "MAE_ss": s["olcut"]["MAE"].std(), "fark_ort": fark.mean(), "fark_ss": fark.std(),
                            "isaretli_hata_ort": s["olcut"]["isaretli_hata"].mean()})
        kisa = "duy" if varyant == "duyarlilik" else varyant
        cv_sutunlari[f"tah_reg_{tur}_{kisa}"] = s["tahmin"]
reg_ek_denemeler = pd.DataFrame(ek_satirlar)
display(reg_ek_denemeler.round(4))
print("fark = MAE(varyant) − MAE(ana), aynı katlarda: artı → çıkarılan sütunlar MAE'yi düşürüyordu. "
      f"V1 sütunları: {secilen_ayarlar['varyantlar']['V1']}")
print(f"V2 (lag modeli) sütunları: {secilen_ayarlar['varyantlar']['V2']} · süre {time.perf_counter() - t0:.1f} sn")

# %% [markdown]
# ## 5.7 · Sınıflandırma ayar ve τ seçimi (D-13, D-14, D-102)
#
# **5.7a · Budanmış karar ağacı.** Izgara `max_depth × ccp_alpha` (D-14, D-117); sınıf ağırlığı CONFIG'ten (balanced,
# D-13). Model yalnız aktif bölgelerin model satırlarında eğitilir; her aday ve her τ için 5 katın doğrulama F2'si 263
# bölgede hesaplanır (düşük hacimli bölgelerin kural tahmini dahil; D-102). Dengesizlik yolu eşik → sınıf ağırlığı →
# yeniden örnekleme sırasıyladır [O3; H07-ders-notu · s.10; H09-sunum · s.49–50].
#
# Ayar seçim ölçütü Karar Günlüğü'nde yok (**D-121, 11 Aralık'ta onaylandı**); kod iki seçeneği `ADIM5_YEREL["sinif_ayar_secimi"]`
# bayrağıyla çalıştırır:
# - **(a)** (ayar, τ) çiftlerinde 5 kat ortalama F2'nin en büyüğü; eşitlikte ızgarada önce gelen, sonra küçük τ.
# - **(b)** ayar eşikten bağımsız ortalama kesinlikle (average precision, AP; PR eğrisinin özeti [H09-sunum · s.29]),
#   τ sonra F2 ile (D-102). AP yalnız aktif bölgelerde hesaplanır, çünkü düşük hacimli bölgelerin puanı yoktur, yalnız kural etiketi vardır.
#
# **Önerim (a):** başarı ölçütü (D-26) ve τ kuralı (D-102) zaten F2 üzerinden ve 263 bölgede tanımlı; (a) aynı ölçütü
# aynı kapsamda kullanır, sunumda tek cümleyle anlatılır. (b)'nin AP'si 263 bölgede tanımlanamaz; ayarı başka bir
# kapsamda, eşiği başka bir ölçütle seçmek iki ayrı hedef demektir. (a)'nın bedeli çoklu karşılaştırmadır (6 × 4 × 19
# çift); bu yüzden deneme sayısı raporlanır (O6, D-94).
#
# **Fit sayısı = aday × kat = (6 derinlik × 4 α) × 5 kat = 120.**

# %%
# ════════════════════════════════════════════════════════════════════════════
# [5.7a] Sınıflandırma ağacı: max_depth × ccp_alpha · class_weight · K1–K5 · 19 τ
# ════════════════════════════════════════════════════════════════════════════
t0 = time.perf_counter()
KIP = ADIM5_YEREL["sinif_ayar_secimi"]                      # ONAYLANDI 11 Aralık: D-121
assert KIP in ("a", "b")
sin_sonuclari = {}


def sinif_izgarasi(tur, izgara_adi):
    """Bir sınıflandırma ızgarasını K1–K5'te çalıştırır; aday tablosu ve bütün (aday, τ) ortalamalarını döndürür."""
    adaylar = izgara_adaylari(ADIM5_YEREL[izgara_adi])
    print(f"fit sayısı = {len(adaylar)} aday × {len(CV_KATLARI)} kat = {len(adaylar) * len(CV_KATLARI)}")
    aday_satirlari, egriler = [], []
    for sira, ayarlar in enumerate(adaylar):
        t_bas = time.perf_counter()
        s = sin_cv(tur, ayarlar, hazirlar)                   # uydur: her katın eğitimi | uygula: o katın doğrulaması
        deney_id = sin_kaydet(s, f"sin_{tur}", ayarlar, time.perf_counter() - t_bas)
        sin_sonuclari[deney_id] = s
        egriler.append(s["egri"].assign(deney_id=deney_id, sira=sira))
        aday_satirlari.append({"deney_id": deney_id, "sira": sira, "ayarlar": json.dumps(ayarlar), **ayarlar,
                               "AP_ort": s["AP"].mean(), "AP_ss": s["AP"].std()})
    egri_ort = (pd.concat(egriler).groupby(["deney_id", "sira", "tau"], as_index=False)
                [["F2", "duyarlilik", "kesinlik", "MCC", "F2_egitim"]].mean())
    return pd.DataFrame(aday_satirlari), egri_ort


def sinif_sec(aday_tablosu, egri_ort, kip=KIP):
    """D-121: (a) (ayar, τ) çiftinde en yüksek ort. F2 · (b) ayar en yüksek AP, τ sonra F2 (D-102). Eşitlik: D-119."""
    if kip == "a":
        sec = egri_ort.sort_values(["F2", "sira", "tau"], ascending=[False, True, True]).iloc[0]
        return sec["deney_id"], float(sec["tau"])
    deney_id = aday_tablosu.sort_values(["AP_ort", "sira"], ascending=[False, True]).iloc[0]["deney_id"]
    return deney_id, float(en_iyi_tau(egri_ort[egri_ort["deney_id"] == deney_id])["tau"])


def sinif_dondur(ad, tur, aday_tablosu, egri_ort):
    """Seçilen ayarı ve τ'yu dondurur; geniş tablo sütunlarını kaydeder; ilk 5 adayı yazdırır."""
    deney_id, tau = sinif_sec(aday_tablosu, egri_ort)       # uydur: K1–K5 doğrulama | uygula: Adım 6 testi
    satir = aday_tablosu[aday_tablosu["deney_id"] == deney_id].iloc[0]
    ort = egri_ort[(egri_ort["deney_id"] == deney_id) & (egri_ort["tau"] == tau)].iloc[0]
    kat_f2 = sin_sonuclari[deney_id]["egri"]
    kat_f2 = kat_f2[kat_f2["tau"] == tau]["F2"]
    dondur("siniflandirma", ad, {"ayarlar": json.loads(satir["ayarlar"]), "tau": tau, "deney_id": deney_id, "tur": tur,
                                 "F2_ort": float(ort["F2"]), "F2_ss": float(kat_f2.std()),
                                 "duyarlilik_ort": float(ort["duyarlilik"]), "kesinlik_ort": float(ort["kesinlik"])})
    olas = sin_sonuclari[deney_id]["olasilik"]
    cv_sutunlari[f"olas_sin_{ad}"] = olas["olasilik"]
    cv_sutunlari[f"etk_sin_{ad}"] = pd.Series(etiketle(olas, tau), index=olas.index)
    en_iyi = (egri_ort.sort_values(["F2", "sira", "tau"], ascending=[False, True, True])
              .drop_duplicates("deney_id").merge(aday_tablosu, on=["deney_id", "sira"]).head(5))
    display(en_iyi.round(4))
    print(f"DONDURULDU · {ad}: {secilen_ayarlar['siniflandirma'][ad]}")


sin_agac_adaylari, sin_agac_egri = sinif_izgarasi("agac", "sin_agac_izgarasi")
sinif_dondur("agac", "agac", sin_agac_adaylari, sin_agac_egri)
uc_uyarisi(secilen_ayarlar["siniflandirma"]["agac"]["ayarlar"], ADIM5_YEREL["sin_agac_izgarasi"])
print(f"Seçim kipi: ({KIP}) · süre {time.perf_counter() - t0:.1f} sn")

# %% [markdown]
# **5.7b · Rastgele orman (sınıflandırma).** Küçük ızgara `min_samples_leaf × max_features` (D-118): `"sqrt"`
# sınıflandırmada önerilen √p'dir [H07-detay · s.4, ek okuma], 0,33 daha az rastgele bir ormandır. Aynı sınıf ağırlığı,
# aynı seçim kuralı, τ ormanın kendi τ'su olarak ayrıca dondurulur (D-102). Orman ikinci modeldir; açıklanabilir model
# değildir [H07-ders-notu · s.14] (K6).
#
# **Fit sayısı = aday × kat = (2 yaprak × 2 öznitelik payı) × 5 kat = 20** (her fit 100 ağaç).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [5.7b] Sınıflandırma ormanı: min_samples_leaf × max_features · class_weight · K1–K5 · 19 τ
# ════════════════════════════════════════════════════════════════════════════
t0 = time.perf_counter()
sin_orman_adaylari, sin_orman_egri = sinif_izgarasi("orman", "sin_orman_izgarasi")
sinif_dondur("orman", "orman", sin_orman_adaylari, sin_orman_egri)
uc_uyarisi(secilen_ayarlar["siniflandirma"]["orman"]["ayarlar"], ADIM5_YEREL["sin_orman_izgarasi"])
print(f"süre {time.perf_counter() - t0:.1f} sn")

# %% [markdown]
# **5.7c · τ eğrisi.** Seçilen iki modelin 263 bölgeli doğrulama ortalamaları: F2, duyarlılık ve kesinlik τ'ya göre.
# τ düştükçe duyarlılık artar, kesinlik düşer; F2 duyarlılığa daha çok ağırlık verir (β = 2; [H09-sunum · s.11]).
# Dikey çizgi dondurulmuş τ'dur. D-26'daki duyarlılık eşiği burada yalnız **betimsel** olarak gösterilir; hüküm Adım
# 6'da test haftasında verilir. F2 eşiği kalıcılık tabanına bağlıdır, tabanlar Adım 6'da hesaplanır.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [5.7c] τ eğrisi (ortalama F2, duyarlılık, kesinlik) · seçilen ağaç ve orman · 263 bölge
# ════════════════════════════════════════════════════════════════════════════
os.makedirs(CONFIG["veri"]["figur_klasoru"], exist_ok=True)
fig, eksenler = plt.subplots(1, 2, figsize=(12, 4), sharey=True)
for eksen, (ad, egri_ort) in zip(eksenler, [("agac", sin_agac_egri), ("orman", sin_orman_egri)]):
    sec = secilen_ayarlar["siniflandirma"][ad]
    e = egri_ort[egri_ort["deney_id"] == sec["deney_id"]]
    for olcut in ("F2", "duyarlilik", "kesinlik"):
        eksen.plot(e["tau"], e[olcut], marker="o", markersize=3, label=olcut)
    eksen.axvline(sec["tau"], color="grey", linestyle="--", label=f"dondurulmuş τ = {sec['tau']:.2f}")
    eksen.axhline(CONFIG["basari_esikleri"]["duyarlilik_alt"], color="lightgrey", linestyle=":",
                  label="D-26 duyarlılık eşiği (betimsel)")
    eksen.set_title(f"Sınıflandırma {'ağacı' if ad == 'agac' else 'ormanı'} · {sec['deney_id']} · 5 kat ortalaması, 263 bölge")
    eksen.set_xlabel("karar eşiği τ")
    eksen.legend(fontsize=8)
eksenler[0].set_ylabel("doğrulama ölçütü (K1–K5 ortalaması)")
plt.tight_layout()
plt.savefig(os.path.join(CONFIG["veri"]["figur_klasoru"], "adim5_tau_egrisi.png"), bbox_inches="tight")
plt.show()
for ad in ("agac", "orman"):
    sec = secilen_ayarlar["siniflandirma"][ad]
    print(f"{ad}: τ = {sec['tau']:.2f} · CV F2 {sec['F2_ort']:.4f} ± {sec['F2_ss']:.4f} · duyarlılık {sec['duyarlilik_ort']:.4f} "
          f"(betimsel: D-26 eşiği {CONFIG['basari_esikleri']['duyarlilik_alt']} · hüküm Adım 6'da) · kesinlik {sec['kesinlik_ort']:.4f}")

# %% [markdown]
# **5.7d · SMOTE denemesi (D-105).** Yoğun oran SON eğitiminde, aktif bölgelerde CONFIG eşiğinin altındaysa seçilen ağaç
# (dondurulmuş ayarlarla) bir de SMOTE ile denenir: `imblearn` Pipeline'ı SMOTE'u yalnız fit sırasında, yalnız eğitim
# katına uygular; doğrulama dengelenmez (S5). τ bu deneme için D-102 kuralıyla ayrıca seçilir. Sonuç bir **deneme**dir;
# ana modelin yerine geçmesi grubun kararıdır. Not: SMOTE one-hot sütunlarında 0 ile 1 arasında ara değer üretir; ağaç
# 0,5 eşiğinde ayırdığı için etkisi sınırlıdır, SMOTENC [ders dışı] kullanılmadı. Oran eşiğin üstündeyse hücre yalnız
# ölçülen oranı yazar.
#
# **Fit sayısı = 1 aday × 5 kat = 5** (yalnız koşul sağlanırsa).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [5.7d] SMOTE (D-105): yalnız koşul sağlanırsa, yalnız eğitim katında
# ════════════════════════════════════════════════════════════════════════════
t0 = time.perf_counter()
if smote_gerekli:
    try:
        from imblearn.over_sampling import SMOTE
        from imblearn.pipeline import Pipeline as ImbPipeline
    except ImportError:                                      # Colab'da yoksa yalnız bu koşulda kurulur
        import subprocess
        import sys
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "imbalanced-learn"], check=True)
        from imblearn.over_sampling import SMOTE
        from imblearn.pipeline import Pipeline as ImbPipeline
    sec = secilen_ayarlar["siniflandirma"]["agac"]
    s = sin_cv("agac", sec["ayarlar"], hazirlar, smote=True)                 # uydur: SMOTE + ağaç yalnız kat eğitiminde
    deney_id = sin_kaydet(s, "sin_agac_smote", {**sec["ayarlar"], "smote_k": SC["smote_k_komsu"]}, time.perf_counter() - t0, "smote")
    sin_sonuclari[deney_id] = s
    smote_egri = s["egri"].groupby("tau", as_index=False)[["F2", "duyarlilik", "kesinlik", "MCC"]].mean()
    tau = float(en_iyi_tau(smote_egri)["tau"])                               # uydur: K1–K5 doğrulama | uygula: — (deneme)
    dondur("siniflandirma", "agac_smote", {"ayarlar": sec["ayarlar"], "smote_k": SC["smote_k_komsu"], "tau": tau,
                                           "deney_id": deney_id, "F2_ort": float(smote_egri.loc[smote_egri["tau"] == tau, "F2"].iloc[0])})
    cv_sutunlari["olas_sin_agac_smote"] = s["olasilik"]["olasilik"]
    cv_sutunlari["etk_sin_agac_smote"] = pd.Series(etiketle(s["olasilik"], tau), index=s["olasilik"].index)
    print(f"SMOTE denemesi: F2 {secilen_ayarlar['siniflandirma']['agac_smote']['F2_ort']:.4f} (τ = {tau:.2f}) · "
          f"SMOTE'suz ağaç {secilen_ayarlar['siniflandirma']['agac']['F2_ort']:.4f}")
else:
    print(f"D-105: SON eğitimi yoğun oranı {yogun_orani_son:.4f} ≥ {SC['smote_oran_esigi']} → SMOTE gerekmedi; "
          f"dengesizlik sınıf ağırlığı ({SC['sinif_agirligi']}) ve τ taramasıyla ele alındı (O3).")
print(f"süre {time.perf_counter() - t0:.1f} sn")

# %% [markdown]
# **5.7e · 90. yüzdelik duyarlılık satırı (D-13).** Seçilen ağaç dondurulmuş ayarlarla, sınırları CONFIG'teki duyarlılık
# yüzdeliğiyle yeniden hesaplanmış etiketlerde CV'de çalıştırılır. CONFIG'in bir kopyası (`copy.deepcopy`) kullanılır;
# asıl CONFIG değişmez. Etiketler değiştiği için τ bu satırın kendi τ'sudur (D-102 kuralıyla; D-128); dondurulmuş τ'daki
# değer de yanında yazılır. Sınırlar yine her katın yalnız eğitim diliminden hesaplanır (S10).
#
# **Fit sayısı = 1 aday × 5 kat = 5.**

# %%
# ════════════════════════════════════════════════════════════════════════════
# [5.7e] 90. yüzdelik duyarlılık satırı: aynı ağaç, Q0,90 sınırlarıyla yeniden etiketlenmiş katlar
# ════════════════════════════════════════════════════════════════════════════
t0 = time.perf_counter()
CONFIG_Q90 = copy.deepcopy(CONFIG)
CONFIG_Q90["siniflandirma"]["yuzdelik"] = SC["duyarlilik_yuzdeligi"]       # yalnız kopyada; asıl CONFIG aynı kalır
assert CONFIG["siniflandirma"]["yuzdelik"] != CONFIG_Q90["siniflandirma"]["yuzdelik"]
hazirlar_q90 = {kat: kat_hazirla(kat, ozl, "ana", CONFIG_Q90) for kat in CV_KATLARI}   # sınır: uydur: kat eğitimi (Q0,90)
sec = secilen_ayarlar["siniflandirma"]["agac"]
s = sin_cv("agac", sec["ayarlar"], hazirlar_q90)
deney_id = sin_kaydet(s, "sin_agac_q90", {**sec["ayarlar"], "yuzdelik": SC["duyarlilik_yuzdeligi"]}, time.perf_counter() - t0, "q90")
sin_sonuclari[deney_id] = s
q90_egri = s["egri"].groupby("tau", as_index=False)[["F2", "duyarlilik", "kesinlik", "MCC"]].mean()
tau_q90 = float(en_iyi_tau(q90_egri)["tau"])                              # uydur: K1–K5 doğrulama | uygula: — (duyarlılık satırı)
f2_donmus_tau = float(q90_egri.loc[q90_egri["tau"] == sec["tau"], "F2"].iloc[0])
dondur("siniflandirma", "agac_q90", {"ayarlar": sec["ayarlar"], "yuzdelik": SC["duyarlilik_yuzdeligi"], "tau": tau_q90,
                                     "deney_id": deney_id, "F2_ort": float(q90_egri.loc[q90_egri["tau"] == tau_q90, "F2"].iloc[0]),
                                     "F2_ort_donmus_tau": f2_donmus_tau})
cv_sutunlari["yogun_q90"] = pd.concat([h["ortak"]["dogrulama"].set_index(ANAHTAR)[SINIF] for h in hazirlar_q90.values()])
cv_sutunlari["olas_sin_agac_q90"] = s["olasilik"]["olasilik"]
cv_sutunlari["etk_sin_agac_q90"] = pd.Series(etiketle(s["olasilik"], tau_q90), index=s["olasilik"].index)
q90_oran = hazirlar_q90[CV_KATLARI[-1]]["egitim_model"][SINIF].mean()
print(f"Q0,90 satırı: kendi τ = {tau_q90:.2f} → F2 {secilen_ayarlar['siniflandirma']['agac_q90']['F2_ort']:.4f} · "
      f"dondurulmuş τ = {sec['tau']:.2f} → F2 {f2_donmus_tau:.4f} · Q0,75 ağacı F2 {sec['F2_ort']:.4f} · "
      f"K5 eğitiminde yoğun oranı {q90_oran:.4f} · süre {time.perf_counter() - t0:.1f} sn")

# %% [markdown]
# ## 5.8 · Son modeller (D-12–D-15)
#
# Dondurulmuş dört model SON katının eğitim diliminde (8–24 Ocak, aktif bölgelerin model satırları, SON sınırları) fit
# edilir: regresyon ağacı, regresyon ormanı, sınıflandırma ağacı, sınıflandırma ormanı. Adım 6'nın test tablosundaki
# "lag modeli" ve öteki varyant satırları için varyant modelleri de aynı dilimde, dondurulmuş ayarlarla fit edilir (D-123).
# Eğitim skorları ortak satırlarda hesaplanır (D-129); sınıflandırmada dondurulmuş τ'da. **Test tahmini yapılmaz.**
# Eğitim ve CV skorları yan yana okunur: eğitim çok iyi, CV kötüyse varyans (aşırı öğrenme) vardır [O14; H09-sunum · s.46].
#
# **Fit sayısı = 4 ana model + 2 varyant × 2 model + 2 duyarlılık modeli = 10** (her biri bir kez, SON eğitiminde).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [5.8] Son modeller: yalnız SON eğitimi (8–24 Ocak) · eğitim skorları · test tahmini YOK
# ════════════════════════════════════════════════════════════════════════════
t0 = time.perf_counter()
hazir_son_d = kat_hazirla(SON_KAT, ozl_d, "duyarlilik", ozl_ana=ozl)     # duyarlılık modeli için (eğitim 2 Ocak'tan)
assert "test" not in hazir_son_d["ortak"], "Duyarlılık SON katında test kümesi açık kalmış (S6)."
print(f"SON duyarlılık eğitim ortak satırı: {len(hazir_son_d['ortak']['egitim'])} (ana: {len(hazir_son['ortak']['egitim'])}) "
      f"· dışarıda: {hazir_son_d['disarida']['egitim']}")
son_modeller = {}


def son_model(anahtar, gorev, tur, ayarlar, hazir, sutunlar, profil="ana", hedef_donusumu=None, tau=None):
    """Dondurulmuş ayarla SON eğitiminde fit eder; Adım 6'nın ihtiyaç duyduğu her şeyi modelle birlikte saklar."""
    model = model_kur(gorev, tur, ayarlar)
    if gorev == "reg":
        regresyon_fit(model, hazir, sutunlar, hedef_donusumu, profil)    # uydur: SON eğitimi (8–24 Ocak) | uygula: Adım 6 testi
    else:
        sinif_fit(model, hazir, sutunlar, profil)                        # uydur: SON eğitimi (8–24 Ocak) | uygula: Adım 6 testi
    son_modeller[anahtar] = {"model": model, "gorev": gorev, "tur": tur, "ayarlar": ayarlar, "sutunlar": list(sutunlar),
                             "profil": profil, "hedef_donusumu": hedef_donusumu, "tau": tau}


for tur in ("agac", "orman"):
    sec = secilen_ayarlar["regresyon"][tur]
    son_model(f"reg_{tur}", "reg", tur, sec["ayarlar"], hazir_son, OZ_SUTUNLARI, hedef_donusumu=sec["hedef_donusumu"])
    for varyant in (ADIM5_YEREL["varyantlar"] if (tur == "agac" or ADIM5_YEREL["orman_ek_denemeleri"]) else []):
        son_model(f"reg_{tur}_{varyant}", "reg", tur, sec["ayarlar"], hazir_son, secilen_ayarlar["varyantlar"][varyant],
                  hedef_donusumu=sec["hedef_donusumu"])
    if tur == "agac" or ADIM5_YEREL["orman_ek_denemeleri"]:
        son_model(f"reg_{tur}_duy", "reg", tur, sec["ayarlar"], hazir_son_d, OZ_SUTUNLARI_D, "duyarlilik", sec["hedef_donusumu"])
    sec = secilen_ayarlar["siniflandirma"][tur]
    son_model(f"sin_{tur}", "sin", tur, sec["ayarlar"], hazir_son, OZ_SUTUNLARI, tau=sec["tau"])

# Eğitim skorları: SON eğitiminin ortak satırları (263 bölge); sınıflandırmada dondurulmuş τ
son_egitim_skorlari = []
for anahtar, m in son_modeller.items():
    hazir = hazir_son_d if m["profil"] == "duyarlilik" else hazir_son
    if m["gorev"] == "reg":
        t = regresyon_tahmini(m["model"], hazir, m["hedef_donusumu"], "egitim", m["sutunlar"], m["profil"])
        y = hazir["ortak"]["egitim"][HEDEF]
        son_egitim_skorlari.append({"model": anahtar, **{o: f(y, t) for o, f in REG_OLCUTLERI.items()}})
    else:
        o = sinif_olasiligi(m["model"], hazir, "egitim", m["sutunlar"], m["profil"])
        e = etiketle(o, m["tau"])
        y = hazir["ortak"]["egitim"][SINIF].astype(int)
        son_egitim_skorlari.append({"model": anahtar, "tau": m["tau"], **{a: f(y, e) for a, f in SIN_OLCUTLERI.items()}})
son_egitim_skorlari = pd.DataFrame(son_egitim_skorlari)
cv_ort = {"reg_agac": secilen_ayarlar["regresyon"]["agac"]["MAE_ort"], "reg_orman": secilen_ayarlar["regresyon"]["orman"]["MAE_ort"],
          "sin_agac": secilen_ayarlar["siniflandirma"]["agac"]["F2_ort"], "sin_orman": secilen_ayarlar["siniflandirma"]["orman"]["F2_ort"]}
son_egitim_skorlari["CV_ana_olcut_ort"] = son_egitim_skorlari["model"].map(cv_ort)   # MAE (reg) ya da F2 (sin)
display(son_egitim_skorlari.round(4))
print(f"Son modeller: {list(son_modeller)} · eğitim dilimi {hazir_son['egitim_model'][ZAMAN].min()} – "
      f"{hazir_son['egitim_model'][ZAMAN].max()} · test tahmini YAPILMADI · süre {time.perf_counter() - t0:.1f} sn")

# %% [markdown]
# ## 5.9 · Açıklanabilir ağaç (D-14) · Abdullah Sait Avcı
#
# **5.9a · Derinlik ve sunum ağacı.** SON sınıflandırma ağacının gerçek derinliği ve yaprak sayısı yazdırılır. Derinlik
# CONFIG eşiğini aşıyorsa sunum için ayrıca daha sığ bir ağaç kurulur: derinlik CONFIG'teki adaylardan, α asıl ağaçla
# aynı; derinlik ve τ aynı CV kuralıyla seçilir (D-124). **Sunum ağacı asıl model değildir**; CV skoru asıl ağacın
# yanında verilir ki sadeleştirmenin bedeli görülsün [H06-sunum · s.23, s.30].
#
# **Fit sayısı = (sunum ağacı gerekirse) 2 derinlik × 5 kat + 1 son fit = 11.**

# %%
# ════════════════════════════════════════════════════════════════════════════
# [5.9a] Asıl ağacın derinliği · gerekirse sunum ağacı (derinlik ve τ CV'de, α aynı)
# ════════════════════════════════════════════════════════════════════════════
t0 = time.perf_counter()
asil_agac = son_modeller["sin_agac"]["model"]
derinlik, yaprak = asil_agac.get_depth(), asil_agac.get_n_leaves()
print(f"Asıl sınıflandırma ağacı: derinlik {derinlik} · yaprak {yaprak} · ayarlar {secilen_ayarlar['siniflandirma']['agac']['ayarlar']}")
sunum_gerekli = derinlik > SC["sunum_agaci_derinlik_esigi"]
if sunum_gerekli:
    alfa = secilen_ayarlar["siniflandirma"]["agac"]["ayarlar"]["ccp_alpha"]
    aday_satirlari, egriler = [], []
    for sira, d in enumerate(SC["sunum_agaci_derinligi"]):              # sığdan derine (eşitlikte sığ olan, D-119)
        ayarlar = {"max_depth": d, "ccp_alpha": alfa}
        t_bas = time.perf_counter()
        s = sin_cv("agac", ayarlar, hazirlar)                            # uydur: her katın eğitimi | uygula: o katın doğrulaması
        deney_id = sin_kaydet(s, "sin_agac_sunum", ayarlar, time.perf_counter() - t_bas, "sunum")
        sin_sonuclari[deney_id] = s
        egriler.append(s["egri"].assign(deney_id=deney_id, sira=sira))
        aday_satirlari.append({"deney_id": deney_id, "sira": sira, "ayarlar": json.dumps(ayarlar), **ayarlar,
                               "AP_ort": s["AP"].mean(), "AP_ss": s["AP"].std()})
    sunum_egri = (pd.concat(egriler).groupby(["deney_id", "sira", "tau"], as_index=False)
                  [["F2", "duyarlilik", "kesinlik", "MCC", "F2_egitim"]].mean())
    sinif_dondur("agac_sunum", "agac", pd.DataFrame(aday_satirlari), sunum_egri)
    sec = secilen_ayarlar["siniflandirma"]["agac_sunum"]
    son_model("sin_agac_sunum", "sin", "agac", sec["ayarlar"], hazir_son, OZ_SUTUNLARI, tau=sec["tau"])  # uydur: SON eğitimi
    _o_sunum = sinif_olasiligi(son_modeller["sin_agac_sunum"]["model"], hazir_son, "egitim", OZ_SUTUNLARI)   # uygula: SON eğitimi (eğitim skoru; 5.8'den sonra fit edildiği için burada)
    _y_sunum = hazir_son["ortak"]["egitim"][SINIF].astype(int)
    son_egitim_skorlari = pd.concat([son_egitim_skorlari, pd.DataFrame([{
        "model": "sin_agac_sunum", "tau": sec["tau"], "CV_ana_olcut_ort": sec["F2_ort"],
        **{a: f(_y_sunum, etiketle(_o_sunum, sec["tau"])) for a, f in SIN_OLCUTLERI.items()}}])], ignore_index=True)
    print(f"Sunum ağacı (ASIL MODEL DEĞİLDİR): derinlik {sec['ayarlar']['max_depth']} · τ {sec['tau']:.2f} · CV F2 "
          f"{sec['F2_ort']:.4f} ± {sec['F2_ss']:.4f} · asıl ağaç CV F2 {secilen_ayarlar['siniflandirma']['agac']['F2_ort']:.4f} ± "
          f"{secilen_ayarlar['siniflandirma']['agac']['F2_ss']:.4f}")
else:
    print(f"Derinlik {derinlik} ≤ {SC['sunum_agaci_derinlik_esigi']}: sunum ağacı gerekmedi; kurallar asıl ağaçtan okunur.")
print(f"süre {time.perf_counter() - t0:.1f} sn")

# %% [markdown]
# **5.9b · Ağacın metin çıktısı ve kurallar.** `export_text` çıktısı öznitelik adlarıyla yazdırılır. **Dikkat:**
# export_text'teki "class" yaprağın ağırlıklı çoğunluk sınıfıdır, yani 0,5 eşiğindeki karardır; model ise dondurulmuş
# τ'da karar verir. τ < 0,5 olduğunda "class: 0" yazan bazı yapraklar modelde "yoğun"dur; bu yapraklar çıktının
# altında ayrıca listelenir ve sunumda yaprağın sınıfı bu listeden ya da kurallardan okunur, "class" satırından okunmaz.
# **One-hot sütunda "<= 0.50" "değil", "> 0.50" "evet" demektir** [H06-sunum · s.29;
# H06-defter · s.4] (K6). Kökten her yaprağa giden yol bir EĞER … İSE kuralıdır [H06-sunum · s.23].
#
# Rapor için yollar kapsamaya göre seçilir: en çok eğitim satırını kapsayan 2 "yoğun" yaprağı ve 1 "yoğun değil" yaprağı
# (D-144). Aynı öznitelikteki koşullar tek aralığa indirilir (ağaçtan çıkan kurallarda ortak koşullar tekrarlanır,
# [H06-sunum · s.23]). Her kural için kapsama (kaç satır) ve doğruluk (bu satırların gerçekte yüzde kaçı yoğun)
# SON eğitiminde verilir [H08-sunum · s.32]. Yaprak değeri sınıf ağırlıklı bir skordur (balanced), gerçek olasılık DEĞİLDİR: yoğun sınıfın ağırlığı büyük
# olduğu için bu sayı gerçek yoğun oranından yüksektir; kuralın gerçek oranı ayrıca yazılır. Sayıların hepsi modelden
# okunur; rapor metni [SONUÇ] yer tutucularıyla yazılır.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [5.9b] export_text ve EĞER … İSE kuralları (sayılar modelden; kapsama ve doğruluk SON eğitiminde)
# ════════════════════════════════════════════════════════════════════════════
ad_ana = oznitelik_adlari("ana")
_fark = CONFIG["oznitelik"]["lag1_fark_bilesenleri"]
OKUNUR_AD = {**{n: f"{k} saat önceki biniş" for k, n in ad_ana["gecikme"].items()},
             **{n: f"son {w} saatin ortalama binişi" for w, n in ad_ana["ortalama"].items()},
             **{n: f"son {w} saatin biniş standart sapması" for w, n in ad_ana["std"].items()},
             ad_ana["fark"]: f"{_fark['gecikme']} saat önceki biniş − son {_fark['ortalama_penceresi']} saatin ortalaması",
             CONFIG["takvim"]["saat"]: "saat", CONFIG["takvim"]["haftanin_gunu"]: "haftanın günü (Pzt = 0)"}
IKILI = {CONFIG["takvim"]["hafta_sonu"]: ("hafta sonu", "hafta içi"), CONFIG["takvim"]["tatil"]: ("tatil günü", "tatil değil")}
ONE_HOT_GRUP = {c: (SUT[kaynak], c[len(onek):]) for kaynak, onek in zip(CONFIG["bolge_kodlama"]["one_hot"], ONEKLER)
                for c in ONE_HOT[onek]}
TAM_SAYI = set(ad_ana["gecikme"].values()) | {CONFIG["takvim"]["saat"], CONFIG["takvim"]["haftanin_gunu"]}


def yol_kosullari(agac, yaprak, sutunlar):
    """Kökten yaprağa giden yolun koşulları; aynı öznitelikteki koşullar tek aralığa iner: {sütun: (alt, üst)} → alt < x ≤ üst."""
    t = agac.tree_
    ebeveyn = {}
    for d in range(t.node_count):
        if t.children_left[d] != -1:
            ebeveyn[t.children_left[d]] = (d, True)
            ebeveyn[t.children_right[d]] = (d, False)
    yol, d = [], yaprak
    while d in ebeveyn:
        yol.append(ebeveyn[d])
        d = ebeveyn[d][0]
    araliklar = {}
    for dugum, sol in reversed(yol):                       # kökten yaprağa
        sut, esik = sutunlar[t.feature[dugum]], t.threshold[dugum]
        alt, ust = araliklar.get(sut, (-np.inf, np.inf))
        araliklar[sut] = (alt, min(ust, esik)) if sol else (max(alt, esik), ust)
    return araliklar


def kosul_metni(sut, alt, ust):
    """Bir aralığı iş diline çevirir (one-hot: evet/değil; tam sayılar: a–b aralığı)."""
    if sut in ONE_HOT_GRUP:
        kaynak, deger = ONE_HOT_GRUP[sut]
        return f"{kaynak} = {deger}" if alt >= 0.5 else f"{kaynak} ≠ {deger}"
    if sut in IKILI:
        return IKILI[sut][0] if alt >= 0.5 else IKILI[sut][1]
    ad = OKUNUR_AD.get(sut, sut)
    if sut in TAM_SAYI:
        a = None if np.isinf(alt) else int(np.floor(alt)) + 1
        b = None if np.isinf(ust) else int(np.floor(ust))
        if a is not None and b is not None:
            return f"{ad} {a}–{b} arasında (uçlar dahil, {sut})" if a != b else f"{ad} = {a} ({sut})"
        return f"{ad} ≥ {a} ({sut})" if a is not None else f"{ad} ≤ {b} ({sut})"
    parcalar = ([f"> {alt:.2f}"] if not np.isinf(alt) else []) + ([f"≤ {ust:.2f}"] if not np.isinf(ust) else [])
    return f"{ad} {' ve '.join(parcalar)} ({sut})"


def yaprak_tablosu(agac, hazir, sutunlar, tau):
    """Her yaprak: kapsama (SON eğitimindeki aktif model satırı), gerçek yoğun oranı, ağırlıklı sınıf skoru (gerçek olasılık değil), τ'daki tahmin."""
    M = hazir["egitim_model"]
    X = girdi_denetimi(M, sutunlar)
    yapraklar = agac.apply(X)                                             # uygula: SON eğitimi (betimsel kapsama; öğrenme yok)
    tablo = pd.DataFrame({"yaprak": yapraklar, "yogun": M[SINIF].to_numpy()}).groupby("yaprak")["yogun"].agg(["size", "mean"])
    tablo.columns = ["kapsama", "gercek_yogun_orani"]
    deger = agac.tree_.value[tablo.index, 0, :]
    tablo["olasilik"] = deger[:, list(agac.classes_).index(1)] / deger.sum(axis=1)   # ağırlıklı (balanced) sınıf skoru; gerçek olasılık değil (B-01)
    tablo["tahmin"] = ESIK_KARSILASTIR(tablo["olasilik"], tau).astype(int)
    tablo["kapsama_payi"] = tablo["kapsama"] / len(M)
    return tablo


def kurallari_yaz(baslik, anahtar):
    m = son_modeller[anahtar]
    tablo = yaprak_tablosu(m["model"], hazir_son, m["sutunlar"], m["tau"])
    taban = float(hazir_son["egitim_model"][SINIF].astype(int).mean())   # taban yoğun oranı: SON eğitimi, aktif model satırları
    secim = ADIM5_YEREL["kural_secimi"]                                   # ONAYLANDI 11 Aralık: D-144
    secilenler = pd.concat([tablo[tablo["tahmin"] == 1].nlargest(secim["yogun"], "kapsama"),
                            tablo[tablo["tahmin"] == 0].nlargest(secim["yogun_degil"], "kapsama")])
    print(f"\n── {baslik} · τ = {m['tau']:.2f} · kurallar (sayılar modelden; kapsama ve doğruluk SON eğitiminde, aktif bölgeler) ──")
    for no, (yaprak_no, r) in enumerate(secilenler.iterrows(), 1):
        kosullar = " VE ".join(kosul_metni(s, a, u) for s, (a, u) in yol_kosullari(m["model"], yaprak_no, m["sutunlar"]).items())
        sonuc = "bu saat için YOĞUNLUK UYARISI verilir" if r["tahmin"] == 1 else "yoğunluk uyarısı verilmez"
        print(f"KURAL {no} · EĞER {kosullar} İSE {sonuc} (yaprağın ağırlıklı sınıf skoru {r['olasilik']:.2f}, τ = {m['tau']:.2f}; "
              f"gerçek olasılık değildir). Kapsama: {int(r['kapsama'])} satır (eğitim satırlarının %{100 * r['kapsama_payi']:.1f}'i); "
              f"gerçek yoğun oranı %{100 * r['gercek_yogun_orani']:.1f} (taban %{100 * taban:.1f}, lift {r['gercek_yogun_orani'] / taban:.2f}).")
    return secilenler


kural_agaclari = [("Asıl sınıflandırma ağacı", "sin_agac")] + ([("Sunum ağacı (asıl model DEĞİL)", "sin_agac_sunum")]
                                                               if "sin_agac_sunum" in son_modeller else [])
for baslik, anahtar in kural_agaclari[::-1]:                              # önce okunacak ağaç (sunum varsa o)
    m = son_modeller[anahtar]
    kesik = m["model"].get_depth() > SC["sunum_agaci_derinlik_esigi"]
    print(f"══ {baslik} · export_text{' (ilk ' + str(SC['sunum_agaci_derinlik_esigi']) + ' katman, KESİK gösterim)' if kesik else ''} ══")
    print(export_text(m["model"], feature_names=list(m["sutunlar"]), decimals=2,
                      max_depth=SC["sunum_agaci_derinlik_esigi"] if kesik else m["model"].get_depth()))
    yt = yaprak_tablosu(m["model"], hazir_son, m["sutunlar"], m["tau"])      # uygula: SON eğitimi (betimsel; öğrenme yok)
    ayrisan = yt[(yt["olasilik"] > 0.5).astype(int) != yt["tahmin"]]        # 0,5: export_text'in çoğunluk sınıfı
    print(f"export_text 'class' = 0,5 eşiğindeki sınıf · model τ = {m['tau']:.2f}'de karar verir · ayrışan yaprak: "
          f"{len(ayrisan)} / {len(yt)} (bunlarda doğru sınıf 'tahmin' sütunudur)")
    if len(ayrisan):
        display(ayrisan.round(3))
kural_tablolari = {anahtar: kurallari_yaz(baslik, anahtar) for baslik, anahtar in kural_agaclari}

# %% [markdown]
# **5.9c · Regresyon ağacından karşılaştırma kuralı (D-14).** Regresyon ağacının yaprağı bir sayı döndürür: o yapraktaki
# eğitim satırlarının ortalaması [H07-ders-notu · s.4]. En yüksek tahmini veren yaprağın kuralı yazdırılır; bu sayı
# ağacın verebileceği **en yüksek** tahmindir. Eğitimdeki en yüksek y ile yan yana konunca D-12'deki "eğitim aralığının
# dışına çıkamaz" sınırı somutlaşır [H07-ders-notu · s.7].

# %%
# ════════════════════════════════════════════════════════════════════════════
# [5.9c] Regresyon ağacı: en yüksek tahminin kuralı (zirve) ve ağacın tavanı
# ════════════════════════════════════════════════════════════════════════════
m = son_modeller["reg_agac"]
M = hazir_son["egitim_model"]
yapraklar = m["model"].apply(girdi_denetimi(M, m["sutunlar"]))       # uygula: SON eğitimi (betimsel; öğrenme yok)
yaprak_deger = pd.Series(m["model"].tree_.value[:, 0, 0])
if m["hedef_donusumu"] == "log1p":
    yaprak_deger = np.expm1(yaprak_deger)                                 # biniş/saat birimine
kapsama = pd.Series(yapraklar).value_counts()
zirve = yaprak_deger[kapsama.index].idxmax()
kosullar = " VE ".join(kosul_metni(s, a, u) for s, (a, u) in yol_kosullari(m["model"], zirve, m["sutunlar"]).items())
print(f"Regresyon ağacı (derinlik {m['model'].get_depth()}, yaprak {m['model'].get_n_leaves()}, hedef {m['hedef_donusumu']}):")
print(f"KURAL · EĞER {kosullar} İSE tahmin = {yaprak_deger[zirve]:.1f} biniş/saat "
      f"(kapsama {kapsama[zirve]} satır; bu satırlarda gerçek ortalama {M[HEDEF].to_numpy()[yapraklar == zirve].mean():.1f}).")
print(f"Ağacın tavanı: {yaprak_deger[zirve]:.1f} biniş/saat · eğitimdeki en yüksek y: {M[HEDEF].max():.0f} → ağaç bu değerin "
      f"üstünü hiçbir saatte tahmin edemez (D-12).")

# %% [markdown]
# **5.9d · Öznitelik önemi (MDI), gruplara göre (D-14, D-96).** Önem, ağaçta bir özniteliğin sağladığı ağırlıklı saflık
# (Gini/SSE) azalmasının payıdır ve **eğitimde** hesaplanır [H07-ders-notu · s.11; H07-detay · s.5]. 5.2'deki ilişkili
# çiftler önemi aralarında bölüşür; bu yüzden tek tek sütunlar değil gruplar yorumlanır: gecikme, pencere (ma ve std),
# lag1_fark, takvim, ilçe one-hot, hizmet one-hot (D-96). **Önem neden-sonuç değildir** [O5; H07-ders-notu · s.11]:
# "lag_1 önemli" demek "geçen saatin binişi bu saatin binişine yol açar" demek değildir; yalnız tahminde işe yaradığını söyler.
#
# Permütasyon önemi [H07-detay · s.5, ek okuma] **hesaplanmadı (süre; D-127)**; MDI'ın eğitimde hesaplanması ve
# ilişkili sütunlarda önemi bölmesi bu yüzden sınır olarak yazılır.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [5.9d] MDI önemi · öznitelik gruplarına göre toplam · dört son model
# ════════════════════════════════════════════════════════════════════════════
GRUP = {**{n: "gecikme" for n in ad_ana["gecikme"].values()},
        **{n: "pencere (ma, std)" for n in [*ad_ana["ortalama"].values(), *ad_ana["std"].values()]},
        ad_ana["fark"]: "lag1_fark", **{n: "takvim" for n in ad_ana["takvim"]},
        **{c: f"{onek.rstrip('_')} one-hot" for onek in ONEKLER for c in ONE_HOT[onek]}}
assert set(GRUP) == set(OZ_SUTUNLARI), "Her model sütunu tam bir gruba girmeli."
onem_sutun = pd.DataFrame({anahtar: pd.Series(son_modeller[anahtar]["model"].feature_importances_, index=OZ_SUTUNLARI)
                           for anahtar in ("sin_agac", "sin_orman", "reg_agac", "reg_orman")})   # MDI: SON eğitiminden
onem_grup = onem_sutun.groupby(onem_sutun.index.map(GRUP)).sum().sort_values("sin_agac", ascending=False)
display(onem_grup.round(3))
print("En önemli 10 sütun (4 modelden herhangi birinde en yüksek payı alanlar):")
display(onem_sutun.loc[onem_sutun.max(axis=1).nlargest(10).index].round(3))   # her sütun en yüksek olduğu modelle sıralanır
onem_grup.rename(columns={"sin_agac": "sınıflandırma ağacı", "sin_orman": "sınıflandırma ormanı",
                          "reg_agac": "regresyon ağacı", "reg_orman": "regresyon ormanı"}).plot.barh(figsize=(9, 4))
plt.xlabel("MDI önemi (grup toplamı; her modelde toplam 1)")
plt.title("Öznitelik grubu önemi · SON eğitimi · önem neden-sonuç değildir")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig(os.path.join(CONFIG["veri"]["figur_klasoru"], "adim5_mdi_onemi.png"), bbox_inches="tight")
plt.show()
if len(iliskili_ciftler):
    ic = iliskili_ciftler.assign(grup_1=iliskili_ciftler["sutun_1"].map(GRUP), grup_2=iliskili_ciftler["sutun_2"].map(GRUP))
    print(f"5.2'deki {len(ic)} ilişkili çift önemi aralarında bölüşür; {int((ic['grup_1'] == ic['grup_2']).sum())} çift aynı "
          f"grupta, {int((ic['grup_1'] != ic['grup_2']).sum())} çift farklı gruplarda (bunlarda gruplar arası karşılaştırma da dikkatle okunur):")
    display(ic)
print("Önem neden-sonuç değildir (O5, H07-ders-notu s.11) · permütasyon önemi hesaplanmadı (D-127).")
print("MDI yorum sınırları (B-03): (1) pencere grubu ma_168 ve ma_3'ün lag_1–3 ile bölünme paylaşımını yansıtır; kısa MA'ların katkısı V1 ablasyonunda "
      "ayrı ölçülür (5.6) ve sınıflandırmada MA ablasyonu yapılmamıştır. (2) Aktif bölgelerde sabit sütunların önemi yapısal sıfırdır:")
_sabit = [c for c in OZ_SUTUNLARI if hazir_son["egitim_model"][c].nunique() == 1]
print("   sabit model sütunları:", _sabit if _sabit else "yok")
if any(c.startswith(tuple(ONEKLER)) for c in _sabit):
    print("   Bu sütunların bütün bölgeleri düşük hacimlidir (ör. Staten Island): ana modele girmezler, B2b / 'yoğun değil' kuralıyla yönetilirler (D-04, D-23).")

# %% [markdown]
# ## 5.10 · Adım 6'ya hazırlık (D-15, D-94)
#
# Bu hücre CV sonuçlarını Adım 6'nın tek tabloda karşılaştırabileceği biçime getirir. **Tabanlar (B1, B2a, B2b, B3, MA3,
# MA24, hepsi çoğunluk, kalıcılık, hepsi yoğun) burada hesaplanmaz;** Adım 6 bunları `kat_hazirla` ile aynı katlarda üretir.
#
# `cv_tahminleri` geniş tablodur: her satır bir K1–K5 doğrulama ortak satırı (263 bölge). Sütun adlandırma kuralı:
# - Anahtar ve bağlam: `kat`, `bolge`, `zaman`, `y`, `yogun` (o katın sınırlarıyla), `hacim_katmani`, `aktif` (0/1).
# - Regresyon tahmini: `tah_reg_<model>_<varyant>`; model ∈ {agac, orman}, varyant ∈ {ana, V1, V2, duy}. Biniş/saat;
#   düşük hacimli satırda o katın B2b'si.
# - Sınıflandırma: `olas_sin_<ad>` (aktif bölgede class_weight='balanced' ağırlıklı yoğun skoru; kalibre olasılık değil, düşük hacimli satırda boş) ve `etk_sin_<ad>`
#   (dondurulmuş τ'da etiket; düşük hacimli satırda 1[B2b > sınır]); ad ∈ {agac, orman, agac_sunum, agac_smote, agac_q90}.
#   263 bölgeli ROC/PR çizilecekse düşük hacimli satırların puanı olarak `etk_*` kullanılır (D-13, τ'dan bağımsız).
# - `yogun_q90`: 90. yüzdelik satırının gerçek etiketi (o katın Q0,90 sınırlarıyla).
#
# `cv_ozet`, yöntem × ölçüt satırlarında K1…K5, ort, ss ve eğitim skorlarını yan yana verir; değerler geniş tablodan
# yeniden hesaplanır ve deney günlüğüyle karşılaştırılır (tutarlılık denetimi). İki tablo arşiv için CSV olarak da
# yazılır; Power BI'ın Model sayfası test tahminlerini Adım 6'da alacak.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [5.10] cv_tahminleri (geniş), cv_ozet, deney_gunlugu · CSV (arşiv)
# ════════════════════════════════════════════════════════════════════════════
t0 = time.perf_counter()
taban = pd.concat([h["ortak"]["dogrulama"][[BOLGE, ZAMAN, HEDEF, SINIF]].assign(kat=k) for k, h in hazirlar.items()],
                  ignore_index=True)
taban["hacim_katmani"] = taban[BOLGE].map(hacim_katmani)
taban["aktif"] = taban[BOLGE].isin(aktif_bolgeler).astype(int)
taban = taban.set_index(ANAHTAR)
assert taban.index.is_unique, "Doğrulama dilimleri örtüşmemeli (D-06)."
for ad, seri in cv_sutunlari.items():
    taban[ad] = seri.reindex(taban.index).to_numpy()
    if ad.startswith(("tah_", "etk_", "yogun_")):
        assert taban[ad].notna().all(), f"{ad}: ortak satırlarda boş değer var."
cv_tahminleri = taban.reset_index()[["kat", BOLGE, ZAMAN, HEDEF, SINIF, "hacim_katmani", "aktif", *cv_sutunlari]]
assert cv_tahminleri[ZAMAN].max() < TEST_BAS

# cv_ozet: geniş tablodan yöntem × ölçüt × kat (deney günlüğüyle tutarlılık denetimi)
deney_gunlugu_df = pd.DataFrame(deney_gunlugu)
yontemler = {f"tah_reg_{t}_ana": ("reg", secilen_ayarlar["regresyon"][t]["deney_id"], f"reg_{t}", None) for t in ("agac", "orman")}
for _, r in deney_gunlugu_df[deney_gunlugu_df["oznitelik_varyanti"] != "ana"].iterrows():
    if r["model"].startswith("reg_"):
        kisa = "duy" if r["oznitelik_varyanti"] == "duyarlilik" else r["oznitelik_varyanti"]
        yontemler[f"tah_{r['model']}_{kisa}"] = ("reg", r["deney_id"], f"{r['model']}_{kisa}", None)
for ad, sec in secilen_ayarlar["siniflandirma"].items():
    yontemler[f"etk_sin_{ad}"] = ("sin", sec["deney_id"], f"sin_{ad}", sec["tau"])
ozet = []
egitim_son = son_egitim_skorlari.set_index("model")
for sutun, (gorev, deney_id, son_anahtar, tau) in yontemler.items():
    gercek = "yogun_q90" if sutun.endswith("_q90") else (HEDEF if gorev == "reg" else SINIF)
    olcutler = REG_OLCUTLERI if gorev == "reg" else SIN_OLCUTLERI
    ana_olcut = "MAE" if gorev == "reg" else "F2"
    gunluk = deney_gunlugu_df.set_index("deney_id").loc[deney_id]
    for olcut, f in olcutler.items():
        kat_deger = pd.Series({k: f(g[gercek].astype(float if gorev == "reg" else int), g[sutun])
                               for k, g in cv_tahminleri.groupby("kat")})[CV_KATLARI]
        if olcut == ana_olcut:                                               # tutarlılık: deney günlüğüyle aynı mı?
            assert np.allclose(kat_deger.to_numpy(), gunluk[CV_KATLARI].astype(float).to_numpy(),
                               atol=CONFIG["denetim"]["tolerans"]), f"{sutun}: deney günlüğüyle uyuşmuyor."
        ozet.append({"yontem": sutun, "gorev": gorev, "deney_id": deney_id, "tau": tau, "olcut": olcut, **kat_deger.to_dict(),
                     "ort": kat_deger.mean(), "ss": kat_deger.std(),
                     "egitim_cv_ort": gunluk["egitim_skoru"] if olcut == ana_olcut else np.nan,
                     "egitim_SON": egitim_son.loc[son_anahtar, olcut] if son_anahtar in egitim_son.index else np.nan})
cv_ozet = pd.DataFrame(ozet)
display(cv_ozet[cv_ozet["olcut"].isin(["MAE", "F2"])].round(4))

# CSV (arşiv; BOM'lu UTF-8, ondalık nokta)
os.makedirs(ADIM5_YEREL["cikti_klasoru"], exist_ok=True)
for ad, tablo in [("cv_tahminleri", cv_tahminleri), ("cv_ozet", cv_ozet), ("deney_gunlugu", deney_gunlugu_df)]:
    yol = os.path.join(ADIM5_YEREL["cikti_klasoru"], ADIM5_YEREL["csv_dosyalari"][ad])
    tablo.to_csv(yol, index=False, encoding=ADIM5_YEREL["csv_kodlama"])
    assert len(pd.read_csv(yol, encoding=ADIM5_YEREL["csv_kodlama"])) == len(tablo), f"{yol} geri okunamadı."
n_tau_cifti = sum(len(TAULAR) for r in deney_gunlugu if r["olcut"] == "F2")
print(f"cv_tahminleri {cv_tahminleri.shape} · cv_ozet {cv_ozet.shape} · deney günlüğü: {len(deney_gunlugu_df)} yapılandırma "
      f"({(deney_gunlugu_df['olcut'] == 'MAE').sum()} regresyon, {(deney_gunlugu_df['olcut'] == 'F2').sum()} sınıflandırma; "
      f"sınıflandırmada {n_tau_cifti} (ayar, τ) çifti değerlendirildi) · CSV: {ADIM5_YEREL['cikti_klasoru']}/ · "
      f"süre {time.perf_counter() - t0:.1f} sn")

# %% [markdown]
# ## 5.11 · Devir özeti (D-95)
#
# Bu hücre Adım 6'ya devredilen nesnelerin gerçek boyutlarını, dondurulmuş ayarların tamamını, deney sayısını, toplam
# süreyi ve CONFIG sürümünü yazdırır; bu adımda fit/predict'e giren en geç zaman damgasının test başından önce olduğunu
# kanıtlar (test haftası açılmadı). Adım 3'ün `devir_ozeti` ve Adım 4'ün `devir_ozeti_adim4` fonksiyonlarına dokunmaz.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [5.11] Adım 5 → Adım 6 devir özeti
# ════════════════════════════════════════════════════════════════════════════
def devir_ozeti_adim5():
    """Adım 5 sonunda devredilen nesneler, dondurulmuş ayarlar, deney sayısı, süre ve test kilidinin kanıtı (D-95)."""
    en_gec = max(GIRDI_ZAMANLARI)
    assert en_gec < TEST_BAS and not ADIM5_TEST_AC, "Test haftası Adım 5'te açılmış (S6)."
    assert json.dumps(CONFIG, sort_keys=True, default=str) == CONFIG_IZI, "CONFIG Adım 5 içinde değişmiş; değişiklik onay ister."
    print(f"CONFIG {CONFIG['CONFIG_SURUM']} · Adım 5 devir özeti · toplam süre {(time.perf_counter() - ADIM5_BASLANGIC) / 60:.1f} dk · "
          f"deney sayısı {len(deney_gunlugu)} · CONFIG değişmedi ✔ · test haftası açılmadı ✔ (fit/predict'e giren en geç zaman {en_gec} < {TEST_BAS})")
    for ad, nesne in [("ozl", ozl), ("ozl_d", ozl_d), ("cv_tahminleri", cv_tahminleri), ("cv_ozet", cv_ozet),
                      ("deney_gunlugu_df", deney_gunlugu_df), ("iliskili_ciftler", iliskili_ciftler)]:
        print(f"  {ad:<17} shape={nesne.shape} · sütunlar={list(nesne.columns)}")
    print(f"  OZ_SUTUNLARI ({len(OZ_SUTUNLARI)}): {OZ_SUTUNLARI}")
    print(f"  son_modeller: {[(k, m['tur'], m['profil'], m['hedef_donusumu'], m['tau']) for k, m in son_modeller.items()]}")
    print(f"  secilen_ayarlar: {json.dumps(secilen_ayarlar, ensure_ascii=False, default=str)}")
    print(f"  ADIM5_YEREL (CONFIG v1.3'e taşınacak, {len(ADIM5_YEREL)} alan): {list(ADIM5_YEREL)} · smote_gerekli={smote_gerekli} "
          f"(yoğun oranı {yogun_orani_son:.4f}) · ADIM5_TEST_AC={ADIM5_TEST_AC}")


devir_ozeti_adim5()
