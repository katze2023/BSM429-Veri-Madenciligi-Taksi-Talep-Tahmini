# GİRDİLER: KuralDefteri v1.1 · VeriSozlesmesi v1.2 · KararGunlugu v2.5 · config_denetim v1.2 · Adim5_modeller v1.1 · devir_Adim-3 · devir_Adim-5 · P9_Adim6_prompt (P0–P10)
# Adim6_degerlendirme.py · BSM 429 Veri Madenciliği · k1 (Saatlik talep) · Adım 6: Değerlendirme, tabanlar, test haftası, başarı hükmü · v1.3
# Ana defterde Adım 5'in hemen ardından, aynı oturumda sırayla çalışır. Veri yeniden okunmaz; test haftası yalnız 6.3'te bir kez açılır.
# "# %%" yeni kod hücresi, "# %% [markdown]" yeni metin hücresidir. Yeni üst düzey adlar a6_ önekli (istisna: ADIM6_YEREL, A6_TEST_ACILDI).
# v1.0: Gemini (P9, aşamalı P1–P10) yazdı; hücreler sohbet dökümünden birebir alınıp koordinatör tarafından 6.0–6.11 sırasıyla birleştirildi.
# v1.1 (11 Aralık, koordinatör sınaması sonrası): 6.6'da CV AP Adım 5'in aday tablolarından okunur (AP_ort);
# 6.7'de D-23 cümlesi ölçülen DP'ye göre yazılır; 6.10'da CSV'ler ve Adım 6 görselleri zip'lenip Colab'da indirilir;
# Gemini'nin önerdiği D-152 ve D-153 işaretleri ilgili satırlara yorum olarak eklendi (davranış değişmedi).
# v1.3 (11 Aralık): D-150–D-153 grupça onaylandı; işaretler ve iki yazdırma metni güncellendi, kod davranışı aynı.
# v1.2 (11 Aralık, Claude P10 Adım 6 denetimi A6-01…A6-16): en güçlü tabanla kıyas (A6-01); D-153 (b): pay 0, payda > 0
# iken duyarlılık 0 (A6-02, grup onayı bekliyor); alt grup eşik listesi (A6-03); fit edilmiş model izi (A6-04); test açılış
# kaydı ve kilidin korunması (A6-05); sürüm kopyasının asıl fonksiyonla denkliği ve sürüm kalıcılık F2'si (A6-06); "AP" adı
# (A6-08); temiz ızgarada test/eğitim farkı (A6-11); test yoğun oranı (A6-12); CSV'ye B3 ve satır farkı notu (A6-13);
# bağımsız D-26 ve kapsam assert'leri. Modeller, τ ve eşikler değişmedi; D-26 sayıları v1.1 ile aynıdır.

# %% [markdown]
# ## 6.0 · Hazırlık, bellek denetimi ve dondurulmuş ayar izi
#
# Bu hücre, Adım 2–5'ten bellekte bulunması gereken nesnelerin varlığını, `CONFIG v1.2` sözleşme sürümünü ve test haftası kilidinin (`ADIM5_TEST_AC = False`, `A6_TEST_ACILDI = False`) hâlâ kapalı olduğunu doğrular; eksik nesne varsa sessizce üretmeden durur (D-94, D-95; S6). Adım 6'ya özgü dosya adları, grafik ayarları ve birincil model seçimi (`D-150`, onaylandı) yalnızca `ADIM6_YEREL` sözlüğünde toplanır; `CONFIG` değiştirilmez. Son olarak `secilen_ayarlar` ile `son_modeller` içindeki tüm modellerin parametreleri (`get_params()`) ve dondurulmuş karar eşikleri (`tau`) için `a6_ayar_izi` üretilir; bu iz test açılmadan önce ve Adım 6 sonunda yeniden hesaplanarak ayarların değişmediği kanıtlanır [H09-sunum · s.43–44].

# %%
# ════════════════════════════════════════════════════════════════════════════
# [6.0] Hazırlık: bellek ve CONFIG v1.2 denetimi, ADIM6_YEREL, test kilidi, a6_ayar_izi
# ════════════════════════════════════════════════════════════════════════════
import hashlib
import json
import os
import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import sklearn
from IPython.display import display
from sklearn.metrics import (
    average_precision_score,
    confusion_matrix,
    fbeta_score,
    matthews_corrcoef,
    precision_recall_curve,
    roc_auc_score,
    roc_curve,
)

a6_baslangic = time.perf_counter()   # toplam Adım 6 çalışma süresi takibi (< 10 dk hedefi)

# 1) Önceki adımlardan beklenen bellek nesnelerinin güvenli globals() denetimi (eksik varsa üretme, dur)
a6_gereken_nesneler = (
    # Sözleşme ve çekirdek yardımcıları (config_denetim v1.2)
    "CONFIG", "DEGISIKLIK_GUNLUGU", "sozlesme_denetimi", "model_girdisi_denetimi",
    "model_satirlari", "degerlendirme_satirlari", "oznitelik_adlari", "en_uzun_geriye_bakis",
    "kat_araliklari", "tanimli_katlar", "izgara_bolgeleri", "sure", "_cfg",
    # Adım 2–4 nesneleri
    "SUT", "ham", "ham_surum", "bolge_tablosu", "hacim_katmani", "dusuk_hacim",
    "aktif_bolgeler", "dim_bolge", "ADIM4_YEREL",
    # Adım 5 nesneleri ve referans fonksiyonları
    "TEST_BAS", "ADIM5_TEST_AC", "GIRDI_ZAMANLARI",
    "OZ_SUTUNLARI", "OZ_SUTUNLARI_D", "OZ_SUTUNLARI_PROFIL", "ozl", "ozl_d",
    "ozellik_uret", "kumelere_bol", "sinif_sinirlari", "sinif_etiketi", "taban_ortalamalari",
    "kat_hazirla", "hazirlar", "hazir_son", "hazir_son_d",
    "regresyon_tahmini", "sinif_olasiligi", "etiketle", "model_kur",
    "regresyon_fit", "sinif_fit", "girdi_denetimi",
    "REG_OLCUTLERI", "SIN_OLCUTLERI", "secilen_ayarlar", "son_modeller",
    "cv_tahminleri", "cv_ozet", "deney_gunlugu_df", "ADIM5_YEREL",
)
a6_eksik_nesneler = [a6_ad for a6_ad in a6_gereken_nesneler if a6_ad not in globals()]
assert not a6_eksik_nesneler, (
    f"Adım 6 için önceki adımlardan gelmesi gereken {len(a6_eksik_nesneler)} nesne bellekte yok: "
    f"{a6_eksik_nesneler}. Eksik nesneler sessizce üretilmez; defteri baştan çalıştırın (D-95)."
)

# 2) CONFIG sürümü, günlük tutarlılığı ve temel sözleşme ön koşulları
a6_beklenen_config = "v1.2"
assert CONFIG["CONFIG_SURUM"] == a6_beklenen_config, (
    f"CONFIG_SURUM = {CONFIG['CONFIG_SURUM']!r}: Adım 6, CONFIG {a6_beklenen_config!r} ile uyumludur. "
    f"Sürüm değiştiyse DEGISIKLIK_GUNLUGU satırlarını denetleyin (D-95)."
)
assert DEGISIKLIK_GUNLUGU[-1]["surum"] == CONFIG["CONFIG_SURUM"], (
    f"GN-04 uyumsuzluğu: CONFIG_SURUM={CONFIG['CONFIG_SURUM']} ≠ günlük son satırı={DEGISIKLIK_GUNLUGU[-1]['surum']}."
)
assert CONFIG["olcutler"]["degerlendirme_satirlari"] == "ortak", (
    "DÖ-1 gereği CONFIG['olcutler']['degerlendirme_satirlari'] == 'ortak' olmalıdır."
)
assert "cikti_klasoru" in ADIM4_YEREL, "ADIM4_YEREL içinde 'cikti_klasoru' anahtarı bulunamadı (D-22)."
assert set(CONFIG["kayit_filtreleri"]["surumler"]) <= set(ham_surum), (
    f"D-25 için beklenen ham_surum anahtarları eksik: "
    f"{sorted(set(CONFIG['kayit_filtreleri']['surumler']) - set(ham_surum))}."
)
assert set(CONFIG["bolme"]["katlar"]) <= set(hazirlar), (
    f"hazirlar içinde eksik CV katları var: {sorted(set(CONFIG['bolme']['katlar']) - set(hazirlar))}."
)
assert set(aktif_bolgeler).isdisjoint(dusuk_hacim) and (
    set(aktif_bolgeler) | set(dusuk_hacim) == set(izgara_bolgeleri())
), "aktif_bolgeler ve dusuk_hacim ızgarayı eksiksiz bölmüyor (D-04)."

# 3) Test haftası kilidi kontrolü (henüz açılmamış olmalı; S6, D-93, D-94)
A6_TEST_ACILDI = globals().get("A6_TEST_ACILDI", False)   # v1.2 (A6-05): yeniden çalıştırma kilidi sıfırlamaz
assert not A6_TEST_ACILDI, "Test bu oturumda zaten açıldı; 6.0'ı yeniden çalıştırmak kilidi açmaz (S6, D-94)."
assert ADIM5_TEST_AC is False, "Adım 6 başlangıcında ADIM5_TEST_AC False olmalıdır (S6, D-94)."
assert "test" not in hazir_son["ortak"] and "test" not in hazir_son_d["ortak"], (
    "hazir_son / hazir_son_d içinde test kümesi şimdiden açık; test yalnız P4'te açılır (S6)."
)
assert len(GIRDI_ZAMANLARI) > 0 and max(GIRDI_ZAMANLARI) < TEST_BAS, (
    f"Adım 5 girdi zaman damgası test sınırını ({TEST_BAS}) ihlal etmiş (S6, D-94)."
)

# 4) CONFIG'ten okunan salt-okunur kısa adlar ve CONFIG değişmezlik izi
a6_bolge = CONFIG["sutunlar"]["bolge"]
a6_zaman = CONFIG["sutunlar"]["zaman"]
a6_hedef = CONFIG["sutunlar"]["hedef"]
a6_sinif = CONFIG["sutunlar"]["sinif"]
a6_cv_katlari = tuple(CONFIG["bolme"]["katlar"])
a6_saglamlik_katlari = tuple(CONFIG["bolme"]["saglamlik_katlari"])
a6_son_kat = CONFIG["bolme"]["son_kat_adi"]
a6_config_izi = json.dumps(CONFIG, sort_keys=True, default=str, ensure_ascii=False)

# 5) ADIM6_YEREL: CONFIG'te olmayan Adım 6 ayarları (CONFIG v1.2 değiştirilmez)
ADIM6_YEREL = {
    "birincil": {"reg": "orman", "sin": "orman"},                              # ONAYLANDI 11 Aralık: D-150 · CONFIG v1.3'e taşınacak
    "aciklanabilir": {"reg": "agac", "sin": "agac"},                           # CONFIG v1.3'e taşınacak (her tabloda karşılaştırma modeli)
    "surum_deneyi_modelleri": ("reg_agac", "reg_orman", "sin_agac", "sin_orman"),  # CONFIG v1.3'e taşınacak (D-25 dondurulmuş ana modeller)
    "cikti_klasoru": "adim6_ciktilar",                                         # CONFIG v1.3'e taşınacak
    "csv_kodlama": "utf-8-sig",                                                # CONFIG v1.3'e taşınacak (BOM'lu UTF-8, ondalık nokta)
    "csv_dosyalari": {                                                         # CONFIG v1.3'e taşınacak
        "cv_taban_ozet": "adim6_cv_taban_ozet.csv",
        "saglamlik_r1_r3": "adim6_saglamlik_r1_r3.csv",
        "test_karsilastirma_reg": "adim6_test_karsilastirma_reg.csv",
        "test_karsilastirma_sin": "adim6_test_karsilastirma_sin.csv",
        "basari_hukmu": "adim6_basari_hukmu_D26.csv",
        "esitlik_kirilimlari": "adim6_esitlik_kirilimlari.csv",
        "surum_duyarlilik": "adim6_surum_duyarlilik_D25.csv",
        "pbi_test_tahminleri": "test_tahminleri.csv",
        "pbi_model_ozet": "model_ozet.csv",
        "pbi_esitlik_ozet": "esitlik_ozet.csv",
    },
    "figur_dosyalari": {                                                       # CONFIG v1.3'e taşınacak
        "roc_pr": "adim6_roc_pr.png",
        "karisiklik_matrisi": "adim6_karisiklik_matrisi.png",
        "saatlik_hata": "adim6_saatlik_hata.png",
        "esitlik_hata": "adim6_esitlik_hata.png",
    },
    "grafik": {                                                                # CONFIG v1.3'e taşınacak
        "dpi": 150,
        "boyut_tek": (8, 4.5),
        "boyut_cift": (12, 4.5),
        "yazi_boyutu": 10,
    },
}

# 6) Birincil / sürüm modelleri ile dondurulmuş τ şemasının doğrulanması
assert all(a6_k in son_modeller for a6_k in ADIM6_YEREL["surum_deneyi_modelleri"]), (
    f"son_modeller içinde eksik ana model var: "
    f"{[a6_k for a6_k in ADIM6_YEREL['surum_deneyi_modelleri'] if a6_k not in son_modeller]}."
)
assert (
    f"reg_{ADIM6_YEREL['birincil']['reg']}" in son_modeller
    and f"sin_{ADIM6_YEREL['birincil']['sin']}" in son_modeller
), "ADIM6_YEREL['birincil'] anahtarları son_modeller içinde bulunamadı (D-150)."
assert all(
    a6_k.startswith("sin_")
    and isinstance(son_modeller[a6_k]["tau"], (int, float))
    and son_modeller[a6_k]["tau"] == secilen_ayarlar["siniflandirma"][a6_k[4:]]["tau"]
    for a6_k in son_modeller
    if son_modeller[a6_k]["gorev"] == "sin"
), "son_modeller içindeki sınıflandırma 'tau' değerleri secilen_ayarlar ile uyuşmuyor (D-102)."

# 7) Dondurulmuş ayar izi mekanizması (P4 test açılışı öncesi ve P10/P11 sonunda yeniden doğrulanacak)
def a6_ayar_izi_hesapla():
    """secilen_ayarlar ve son_modeller (get_params + tau + üstveri) için deterministik JSON izi üretir (S6, D-94)."""
    a6_iz = {
        "secilen_ayarlar": secilen_ayarlar,
        "son_modeller": {
            a6_k: {
                "gorev": a6_m["gorev"],
                "tur": a6_m["tur"],
                "profil": a6_m["profil"],
                "hedef_donusumu": a6_m["hedef_donusumu"],
                "sutunlar": list(a6_m["sutunlar"]),
                "ayarlar": a6_m["ayarlar"],
                "tau": a6_m["tau"],
                "params": a6_m["model"].get_params(),
            }
            for a6_k, a6_m in sorted(son_modeller.items())
        },
    }
    return json.dumps(a6_iz, sort_keys=True, default=str, ensure_ascii=False)


a6_ayar_izi = a6_ayar_izi_hesapla()


def a6_model_izi_hesapla(n=2000):
    """v1.2 (A6-04): her son modelin SON eğitimindeki sabit ilk n satırda verdiği tahminler.
    get_params() aynı ayarla yeniden fit'i yakalamaz; bu iz modelin fit edilmiş durumunu yakalar. Test satırı kullanılmaz."""
    iz = {}
    for a6_k in sorted(son_modeller):
        a6_m = son_modeller[a6_k]
        a6_h = hazir_son_d if a6_m["profil"] == "duyarlilik" else hazir_son
        a6_X = a6_h["egitim_model"].head(n)[a6_m["sutunlar"]]            # uygula: SON eğitimi (betimsel; öğrenme yok)
        a6_f = a6_m["model"].predict_proba if a6_m["gorev"] == "sin" else a6_m["model"].predict
        iz[a6_k] = np.asarray(a6_f(a6_X), dtype=float)
    return iz


def a6_model_izi_ayni():
    """Orman tahminleri paralel toplandığı için son basamakta (~1e-13) oynayabilir; karşılaştırma 1e-9 toleransla yapılır."""
    a6_su_an = a6_model_izi_hesapla()
    return a6_su_an.keys() == A6_MODEL_IZI.keys() and all(
        np.allclose(a6_su_an[k], A6_MODEL_IZI[k], rtol=0.0, atol=1e-9) for k in A6_MODEL_IZI)


A6_MODEL_IZI = a6_model_izi_hesapla()
A6_MODEL_IZI_OZET = hashlib.sha256(b"".join(
    k.encode() + np.round(v, 6).tobytes() for k, v in A6_MODEL_IZI.items())).hexdigest()   # açılış kaydı için kısa özet
a6_donmus_taular = {
    a6_k: son_modeller[a6_k]["tau"]
    for a6_k in sorted(son_modeller)
    if son_modeller[a6_k]["gorev"] == "sin"
}

print(
    f"✔ 6.0 hazırlık geçti · CONFIG {CONFIG['CONFIG_SURUM']} · "
    f"scikit-learn {sklearn.__version__} · pandas {pd.__version__} · numpy {np.__version__}"
)
print(
    f"Test kilidi kapalı ✔ (ADIM5_TEST_AC={ADIM5_TEST_AC}, A6_TEST_ACILDI={A6_TEST_ACILDI}, "
    f"son girdi={max(GIRDI_ZAMANLARI)} < {TEST_BAS})"
)
print(
    f"Birincil model (ONAYLANDI 11 Aralık: D-150): {ADIM6_YEREL['birincil']} · "
    f"dondurulmuş τ (son_modeller['*']['tau']): {a6_donmus_taular}"
)
print(
    f"Dondurulmuş izler hazır ✔ · a6_ayar_izi ({len(a6_ayar_izi)} karakter, "
    f"{len(son_modeller)} model) · a6_config_izi ({len(a6_config_izi)} karakter)"
)


# %% [markdown]
# ## 6.1 · K1–K5 doğrulama taban çizgileri, SON eğitim taban ölçümleri ve CV karşılaştırması
#
# Her başarı iddiası basit bir karşılaştırma tabanına (baseline) göre okunur; tabansız doğruluk ya da hata raporlanmaz [O2; H01-ders-notu · s.14; Yönerge · s.29]. Bu hücre, test haftasını açmadan ve yeni model fit etmeden K1–K5 genişleyen pencere (expanding window) doğrulama dilimleri ile SON eğitim diliminin ortak satırlarında (263 bölge, DÖ-1) regresyon (B1, B2a, B2b, B3, MA3, MA24) ve sınıflandırma (`hepsi_cogunluk`, `kalicilik`, `hepsi_yogun`) tabanlarını hesaplar (D-06, D-07, D-13). B2a, B2b, çoğunluk sınıfı ve bölge sınıf sınırları yalnızca ilgili katın eğitim diliminden öğrenilip doğrulama dilimine uygulanır (S1, S10); model satırları `cv_ozet`'ten doğrudan okunur ve tutarlılık için birincil regresyon modelinin K1 MAE'si `cv_tahminleri` üzerinden yeniden hesaplanarak doğrulanır.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [6.1] K1–K5 doğrulama tabanları, SON eğitim taban ölçümleri ve CV karşılaştırması
# Test haftası açılmaz; yeni model fit edilmez; tüm yeni üst düzey adlar a6_ önekli.
# ════════════════════════════════════════════════════════════════════════════
import operator as a6_operator

a6_t0 = time.perf_counter()

# 1) Test kilidi güvencesi (S6, D-94) ve CONFIG'ten salt-okunur taban şeması
assert ADIM5_TEST_AC is False and A6_TEST_ACILDI is False, (
    "6.1 hücresinde test haftası kapalı olmalıdır (S6, D-94)."
)
assert "test" not in hazir_son["ortak"], "hazir_son['ortak'] içinde 'test' bulunmamalıdır (S6)."

a6_oz_ana = oznitelik_adlari("ana")
a6_tab_cfg = CONFIG["tabanlar"]
a6_sin_karsilastir = {">": a6_operator.gt, ">=": a6_operator.ge}[CONFIG["siniflandirma"]["karsilastirma"]]


def a6_taban_tahminleri_uret(hazir, kume):
    """Bir katın ortak satırlarında regresyon ve sınıflandırma taban tahminlerini üretir (D-07, D-13, DÖ-1).
    Öğrenilen değerler (B2a, B2b, çoğunluk sınıfı, sınıf sınırı) yalnız hazir içindeki eğitim diliminden gelir."""
    df = hazir["ortak"][kume]
    if kume == "test":
        assert ADIM5_TEST_AC and A6_TEST_ACILDI, "Test kümesi kilitli iken okunamaz (S6)."
    else:
        assert df[a6_zaman].max() < TEST_BAS, f"[TEST KİLİDİ] {hazir['kat']}/{kume} test haftasına taşıyor (S6)."

    b1_sut = a6_oz_ana["gecikme"][a6_tab_cfg["B1_gecikme"]]               # lag_1 (geçmiş özelliği; öğrenmez)
    b3_sut = a6_oz_ana["gecikme"][a6_tab_cfg["B3_gecikme"]]               # lag_168 (geçmiş özelliği; öğrenmez)
    kal_sut = a6_oz_ana["gecikme"][a6_tab_cfg["kalicilik_gecikmesi"]]     # lag_1 (geçmiş özelliği; öğrenmez)

    # Regresyon tabanları (D-07)
    b2a_deger = float(hazir["tabanlar"]["B2a"])                           # uydur: kat eğitimi | uygula: kat doğrulaması
    b2b_seri = df[a6_bolge].map(hazir["tabanlar"]["B2b"]).astype(float)   # uydur: kat eğitimi | uygula: kat doğrulaması
    reg_ham = {
        "B1": df[b1_sut].to_numpy(dtype=float),
        "B2a": np.full(len(df), b2a_deger, dtype=float),                  # uydur: kat eğitimi | uygula: kat doğrulaması
        "B2b": b2b_seri.to_numpy(dtype=float),                            # uydur: kat eğitimi | uygula: kat doğrulaması
        "B3": df[b3_sut].to_numpy(dtype=float),
    }
    for w in a6_tab_cfg["ma_pencereleri"]:
        reg_ham[f"MA{w}"] = df[a6_oz_ana["ortalama"][w]].to_numpy(dtype=float)

    # Sınıflandırma tabanları (D-07, D-13)
    eg_yogun_orani = float(hazir["ortak"]["egitim"][a6_sinif].mean())     # uydur: kat eğitimi | uygula: kat doğrulaması
    cogunluk_sinif = int(eg_yogun_orani >= 0.5)                           # uydur: kat eğitimi | uygula: kat doğrulaması
    assert cogunluk_sinif == 0, f"{hazir['kat']}: eğitim çoğunluk sınıfı 0 beklenirken {cogunluk_sinif} çıktı."
    bolge_siniri = df[a6_bolge].map(hazir["sinirlar"]).astype(float)      # uydur: kat eğitimi | uygula: kat doğrulaması
    sin_ham = {
        "hepsi_cogunluk": np.full(len(df), cogunluk_sinif, dtype=int),    # uydur: kat eğitimi | uygula: kat doğrulaması
        "kalicilik": a6_sin_karsilastir(df[kal_sut], bolge_siniri).astype(int).to_numpy(),  # uydur: kat eğitimi | uygula: kat doğrulaması
        "hepsi_yogun": np.ones(len(df), dtype=int),
    }

    assert set(reg_ham) == set(a6_tab_cfg["regresyon"]), "Regresyon taban adları CONFIG ile uyuşmuyor."
    assert set(sin_ham) == set(a6_tab_cfg["siniflandirma"]), "Sınıflandırma taban adları CONFIG ile uyuşmuyor."
    reg_tah = {ad: reg_ham[ad] for ad in a6_tab_cfg["regresyon"]}
    sin_tah = {ad: sin_ham[ad] for ad in a6_tab_cfg["siniflandirma"]}
    for ad, dizi in {**reg_tah, **sin_tah}.items():
        assert not np.isnan(dizi).any(), f"{hazir['kat']}/{kume}/{ad}: ortak satırlarda NaN tahmin oluştu."
    return reg_tah, sin_tah


# 2) K1–K5 ortak doğrulama (ve eşli CV eğitim) taban tahminleri ve ölçütleri
a6_cv_taban_parcalar = []
a6_cv_reg_dog_olcut = {a6_ad: {a6_o: {} for a6_o in REG_OLCUTLERI} for a6_ad in a6_tab_cfg["regresyon"]}
a6_cv_sin_dog_olcut = {a6_ad: {a6_o: {} for a6_o in SIN_OLCUTLERI} for a6_ad in a6_tab_cfg["siniflandirma"]}
a6_cv_reg_eg_mae = {a6_ad: [] for a6_ad in a6_tab_cfg["regresyon"]}
a6_cv_sin_eg_f2 = {a6_ad: [] for a6_ad in a6_tab_cfg["siniflandirma"]}

for a6_kat in a6_cv_katlari:
    a6_hazir = hazirlar[a6_kat]
    a6_dog_df = a6_hazir["ortak"]["dogrulama"]
    a6_eg_df = a6_hazir["ortak"]["egitim"]

    # Doğrulama ortak satırlarında taban tahminleri (B2a, B2b, çoğunluk, sınır: uydur: kat eğitimi | uygula: kat doğrulaması)
    a6_reg_dog, a6_sin_dog = a6_taban_tahminleri_uret(a6_hazir, "dogrulama")
    a6_reg_eg, a6_sin_eg = a6_taban_tahminleri_uret(a6_hazir, "egitim")

    a6_y_dog = a6_dog_df[a6_hedef].to_numpy(dtype=float)
    a6_s_dog = a6_dog_df[a6_sinif].to_numpy(dtype=int)
    a6_y_eg = a6_eg_df[a6_hedef].to_numpy(dtype=float)
    a6_s_eg = a6_eg_df[a6_sinif].to_numpy(dtype=int)

    for a6_ad, a6_tah in a6_reg_dog.items():
        for a6_olcut, a6_fn in REG_OLCUTLERI.items():
            a6_cv_reg_dog_olcut[a6_ad][a6_olcut][a6_kat] = float(a6_fn(a6_y_dog, a6_tah))
        a6_cv_reg_eg_mae[a6_ad].append(float(REG_OLCUTLERI["MAE"](a6_y_eg, a6_reg_eg[a6_ad])))

    for a6_ad, a6_etk in a6_sin_dog.items():
        for a6_olcut, a6_fn in SIN_OLCUTLERI.items():
            a6_cv_sin_dog_olcut[a6_ad][a6_olcut][a6_kat] = float(a6_fn(a6_s_dog, a6_etk))
        a6_cv_sin_eg_f2[a6_ad].append(float(SIN_OLCUTLERI["F2"](a6_s_eg, a6_sin_eg[a6_ad])))

    a6_parca = a6_dog_df[[a6_bolge, a6_zaman, a6_hedef, a6_sinif]].copy()
    a6_parca.insert(0, "kat", a6_kat)
    for a6_ad, a6_tah in a6_reg_dog.items():
        a6_parca[f"tab_reg_{a6_ad}"] = a6_tah
    for a6_ad, a6_etk in a6_sin_dog.items():
        a6_parca[f"tab_sin_{a6_ad}"] = a6_etk
    a6_cv_taban_parcalar.append(a6_parca)

a6_cv_taban_tahminleri = pd.concat(a6_cv_taban_parcalar, ignore_index=True)
assert len(a6_cv_taban_tahminleri) == len(cv_tahminleri), (
    f"Taban CV satır sayısı ({len(a6_cv_taban_tahminleri)}) cv_tahminleri ({len(cv_tahminleri)}) ile aynı değil (DÖ-1)."
)
assert a6_cv_taban_tahminleri[["kat", a6_bolge, a6_zaman]].equals(
    cv_tahminleri[["kat", a6_bolge, a6_zaman]]
), "Taban CV satır anahtarları cv_tahminleri ile birebir örtüşmüyor (DÖ-1)."

# 3) SON eğitim ortak satırlarında (8–24 Ocak, 263 bölge) taban ölçümleri
a6_son_eg_df = hazir_son["ortak"]["egitim"]
a6_son_reg_eg, a6_son_sin_eg = a6_taban_tahminleri_uret(hazir_son, "egitim")   # B2a, B2b, çoğunluk, sınır: uydur: SON eğitimi | uygula: SON eğitimi
a6_son_y_eg = a6_son_eg_df[a6_hedef].to_numpy(dtype=float)
a6_son_s_eg = a6_son_eg_df[a6_sinif].to_numpy(dtype=int)

a6_son_egitim_taban_reg = pd.DataFrame([
    {"yontem": a6_ad, **{a6_o: float(a6_fn(a6_son_y_eg, a6_tah)) for a6_o, a6_fn in REG_OLCUTLERI.items()}}
    for a6_ad, a6_tah in a6_son_reg_eg.items()
])
a6_son_egitim_taban_sin = pd.DataFrame([
    {"yontem": a6_ad, **{a6_o: float(a6_fn(a6_son_s_eg, a6_etk)) for a6_o, a6_fn in SIN_OLCUTLERI.items()}}
    for a6_ad, a6_etk in a6_son_sin_eg.items()
])


# 4) cv_ozet şemasıyla birebir uyumlu CV taban özet tabloları (ddof=1 örnek standart sapması)
def a6_taban_ozet_kur(gorev, dog_olcut_sozluk, eg_cv_ana, son_eg_df, olcut_adlari, ana_olcut):
    son_idx = son_eg_df.set_index("yontem")
    satirlar = []
    for yontem, olcut_haritasi in dog_olcut_sozluk.items():
        for olcut in olcut_adlari:
            kat_s = pd.Series(olcut_haritasi[olcut], dtype=float).reindex(list(a6_cv_katlari))
            satirlar.append({
                "yontem": yontem,
                "gorev": gorev,
                "deney_id": "taban",
                "tau": np.nan,
                "olcut": olcut,
                **kat_s.to_dict(),
                "ort": float(kat_s.mean()),
                "ss": float(kat_s.std(ddof=1)),       # n − 1 örnek standart sapması (D-06, H02 s.15)
                "egitim_cv_ort": float(np.mean(eg_cv_ana[yontem])) if olcut == ana_olcut else np.nan,
                "egitim_SON": float(son_idx.loc[yontem, olcut]),
            })
    return pd.DataFrame(satirlar)


a6_cv_taban_reg = a6_taban_ozet_kur(
    "reg", a6_cv_reg_dog_olcut, a6_cv_reg_eg_mae, a6_son_egitim_taban_reg, list(REG_OLCUTLERI), "MAE"
)
a6_cv_taban_sin = a6_taban_ozet_kur(
    "sin", a6_cv_sin_dog_olcut, a6_cv_sin_eg_f2, a6_son_egitim_taban_sin, list(SIN_OLCUTLERI), "F2"
)
a6_cv_taban_ozet = pd.concat([a6_cv_taban_reg, a6_cv_taban_sin], ignore_index=True)

# 5) Tutarlılık denetimi: yalnız bir modelin K1 MAE'sini cv_tahminleri'nden yeniden hesapla ve cv_ozet ile assert et
a6_kontrol_kat = a6_cv_katlari[0]                                             # K1 (CONFIG'ten)
a6_kontrol_yontem = f"tah_reg_{ADIM6_YEREL['birincil']['reg']}_ana"           # birincil regresyon modeli (tah_reg_orman_ana)
a6_k1_cv = cv_tahminleri[cv_tahminleri["kat"] == a6_kontrol_kat].reset_index(drop=True)
a6_k1_ortak = hazirlar[a6_kontrol_kat]["ortak"]["dogrulama"].reset_index(drop=True)
assert a6_k1_cv[[a6_bolge, a6_zaman]].equals(a6_k1_ortak[[a6_bolge, a6_zaman]]), (
    f"cv_tahminleri {a6_kontrol_kat} satırları hazirlar['{a6_kontrol_kat}']['ortak']['dogrulama'] ile uyuşmuyor (DÖ-1)."
)
a6_k1_mae_yeniden = float(REG_OLCUTLERI["MAE"](a6_k1_cv[a6_hedef], a6_k1_cv[a6_kontrol_yontem]))
a6_k1_mae_ozet = float(
    cv_ozet.loc[
        (cv_ozet["yontem"] == a6_kontrol_yontem) & (cv_ozet["olcut"] == "MAE"),
        a6_kontrol_kat,
    ].iloc[0]
)
assert np.isclose(a6_k1_mae_yeniden, a6_k1_mae_ozet, atol=CONFIG["denetim"]["tolerans"]), (
    f"K1 MAE tutarsız ({a6_kontrol_yontem}): cv_tahminleri={a6_k1_mae_yeniden:.8f} ≠ cv_ozet={a6_k1_mae_ozet:.8f}."
)

# 6) Birleşik CV karşılaştırma tabloları (tabanlar + cv_ozet model satırları; modeller yeniden hesaplanmaz)
assert "B1" in a6_tab_cfg["regresyon"] and "kalicilik" in a6_tab_cfg["siniflandirma"]

a6_cv_karsilastirma_reg = pd.concat(
    [a6_cv_taban_reg, cv_ozet[cv_ozet["gorev"] == "reg"].copy()],
    ignore_index=True,
)
a6_b1_kat = a6_cv_taban_reg.loc[
    (a6_cv_taban_reg["yontem"] == "B1") & (a6_cv_taban_reg["olcut"] == "MAE"),
    list(a6_cv_katlari),
].iloc[0].astype(float)
a6_mae_mask = a6_cv_karsilastirma_reg["olcut"] == "MAE"
a6_b1_fark = a6_cv_karsilastirma_reg.loc[a6_mae_mask, list(a6_cv_katlari)].sub(a6_b1_kat, axis=1)
a6_cv_karsilastirma_reg["B1_fark_ort"] = np.nan
a6_cv_karsilastirma_reg["B1_fark_ss"] = np.nan
a6_cv_karsilastirma_reg.loc[a6_mae_mask, "B1_fark_ort"] = a6_b1_fark.mean(axis=1)
a6_cv_karsilastirma_reg.loc[a6_mae_mask, "B1_fark_ss"] = a6_b1_fark.std(axis=1, ddof=1)

a6_cv_karsilastirma_sin = pd.concat(
    [a6_cv_taban_sin, cv_ozet[cv_ozet["gorev"] == "sin"].copy()],
    ignore_index=True,
)
a6_kal_kat = a6_cv_taban_sin.loc[
    (a6_cv_taban_sin["yontem"] == "kalicilik") & (a6_cv_taban_sin["olcut"] == "F2"),
    list(a6_cv_katlari),
].iloc[0].astype(float)
# Q0,90 satırı farklı hedefle (yogun_q90) ölçüldüğü için Q0,75 kalıcılık farkına sokulmaz
a6_f2_mask = (
    (a6_cv_karsilastirma_sin["olcut"] == "F2")
    & (~a6_cv_karsilastirma_sin["yontem"].str.endswith("_q90"))
)
a6_kal_fark = a6_cv_karsilastirma_sin.loc[a6_f2_mask, list(a6_cv_katlari)].sub(a6_kal_kat, axis=1)
a6_cv_karsilastirma_sin["kalicilik_fark_ort"] = np.nan
a6_cv_karsilastirma_sin["kalicilik_fark_ss"] = np.nan
a6_cv_karsilastirma_sin.loc[a6_f2_mask, "kalicilik_fark_ort"] = a6_kal_fark.mean(axis=1)
a6_cv_karsilastirma_sin.loc[a6_f2_mask, "kalicilik_fark_ss"] = a6_kal_fark.std(axis=1, ddof=1)

print(
    f"✔ K1 MAE tutarlılık denetimi geçti ({a6_kontrol_yontem}): "
    f"yeniden={a6_k1_mae_yeniden:.6f} == cv_ozet={a6_k1_mae_ozet:.6f}"
)
print(
    f"✔ K1–K5 ortak doğrulama satırları: {len(a6_cv_taban_tahminleri)} · "
    f"SON eğitim ortak satırları: {len(a6_son_eg_df)} · test kilidi kapalı ✔ · "
    f"süre {time.perf_counter() - a6_t0:.1f} sn"
)
print("\n── Regresyon · K1–K5 CV + SON eğitim (ana ölçüt: MAE · B1_fark < 0 → B1'den iyi) ──")
display(a6_cv_karsilastirma_reg[a6_cv_karsilastirma_reg["olcut"] == "MAE"].round(4))
print("\n── Regresyon tabanları · tüm ölçütler (K1–K5 ort ± ss ve SON eğitim) ──")
display(a6_cv_taban_reg[["yontem", "olcut", *a6_cv_katlari, "ort", "ss", "egitim_SON"]].round(4))
print("\n── Sınıflandırma · K1–K5 CV + SON eğitim (ana ölçüt: F2 · kalicilik_fark > 0 → kalıcılıktan iyi) ──")
display(a6_cv_karsilastirma_sin[a6_cv_karsilastirma_sin["olcut"] == "F2"].round(4))
print("\n── Sınıflandırma tabanları · tüm ölçütler (K1–K5 ort ± ss ve SON eğitim) ──")
display(a6_cv_taban_sin[["yontem", "olcut", *a6_cv_katlari, "ort", "ss", "egitim_SON"]].round(4))


# %% [markdown]
# ## 6.2 · Sağlamlık kontrolü: R1–R3 genişleyen pencere (D-06)
#
# K1–K5'teki 48 saatlik doğrulama dilimleri farklı gün türlerine (hafta içi, hafta sonu, 15 Ocak tatili) düştüğü için, bulguların pencere uzunluğuna duyarlı olup olmadığını sınamak amacıyla `CONFIG["bolme"]["saglamlik_katlari"]` içindeki R1–R3 (3 × 72 saat) düzeni uygulanır (D-06). Bu aşamada hiçbir hiperparametre, hedef dönüşümü veya karar eşiği (decision threshold, τ) yeniden aranmaz; Adım 5'te dondurulmuş `secilen_ayarlar` ile yalnız dört ana model (regresyon ağacı, regresyon ormanı, sınıflandırma ağacı, sınıflandırma ormanı) ile B1 ve `kalicilik` tabanları ortak satırlarda (263 bölge, DÖ-1) değerlendirilir [H09-sunum · s.37, s.51]. R1–R3 sonuçları yalnızca sağlamlık kontrolüdür; ana ayarları değiştirmez ve test haftası bu hücrede de kapalı kalır (S6, D-94).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [6.2] Sağlamlık kontrolü: CONFIG["bolme"]["saglamlik_katlari"] (R1–R3)
# Yalnız dondurulmuş 4 ana model + B1 + kalıcılık; ayar/τ seçimi yok; test kapalı.
# ════════════════════════════════════════════════════════════════════════════
a6_t0 = time.perf_counter()

# 1) Test kilidi ve P1/P2 bağımlılık kontrolü (yeni ayar seçimi ve test açılışı yasak; S6, D-06)
assert ADIM5_TEST_AC is False and A6_TEST_ACILDI is False, (
    "6.2 hücresinde test haftası kapalı olmalıdır (S6, D-94)."
)
assert a6_ayar_izi_hesapla() == a6_ayar_izi, "6.2 öncesinde dondurulmuş ayar izi değişmiş (S6)."
assert all(
    a6_ad in globals()
    for a6_ad in ("a6_taban_tahminleri_uret", "a6_cv_karsilastirma_reg", "a6_cv_karsilastirma_sin")
), "6.1 çıktıları bellekte bulunamadı; önce 6.1 hücresini çalıştırın."

# 2) R1–R3 katlarının CONFIG tarihlerinden hazırlanması (tarih veya 72 sa elle yazılmaz)
a6_r_katlari = list(CONFIG["bolme"]["saglamlik_katlari"])
a6_r_hazirlar = {
    a6_r: kat_hazirla(a6_r, ozl)   # uydur: ilgili R katı eğitim dilimi | uygula: aynı katın doğrulama dilimi
    for a6_r in a6_r_katlari
}

a6_r_plan = pd.DataFrame([
    {
        "kat": a6_r,
        "egitim_basi": a6_h["ortak"]["egitim"][a6_zaman].min(),
        "egitim_sonu": a6_h["ortak"]["egitim"][a6_zaman].max(),
        "dogrulama_basi": a6_h["ortak"]["dogrulama"][a6_zaman].min(),
        "dogrulama_sonu": a6_h["ortak"]["dogrulama"][a6_zaman].max(),
        "dogrulama_ortak_satiri": len(a6_h["ortak"]["dogrulama"]),
        "ortak_disinda_kalan": a6_h["disarida"]["dogrulama"],
    }
    for a6_r, a6_h in a6_r_hazirlar.items()
])
assert (a6_r_plan["dogrulama_sonu"] < TEST_BAS).all(), "R katları test haftasına taşamaz (S6)."
display(a6_r_plan)

# 3) Dondurulmuş ayarların Adım 5 secilen_ayarlar nesnesinden okunması (arama/seçim yok)
a6_r_reg_modeller = (
    ("tah_reg_agac_ana", "agac", secilen_ayarlar["regresyon"]["agac"]),
    ("tah_reg_orman_ana", "orman", secilen_ayarlar["regresyon"]["orman"]),
)
a6_r_sin_modeller = (
    ("etk_sin_agac", "agac", secilen_ayarlar["siniflandirma"]["agac"]),
    ("etk_sin_orman", "orman", secilen_ayarlar["siniflandirma"]["orman"]),
)

a6_r_reg_mae = {a6_ad: {} for a6_ad in ("B1", "B3", *(a6_m[0] for a6_m in a6_r_reg_modeller))}   # v1.2 (A6-01): B3 eklendi
a6_r_sin_f2 = {a6_ad: {} for a6_ad in ("kalicilik", *(a6_m[0] for a6_m in a6_r_sin_modeller))}

# 4) Her R katında B1, kalıcılık ve 4 dondurulmuş ana modelin değerlendirilmesi (263 bölge ortak satırlar)
for a6_r in a6_r_katlari:
    a6_r_hazir = a6_r_hazirlar[a6_r]
    a6_r_dog = a6_r_hazir["ortak"]["dogrulama"]
    a6_y_r = a6_r_dog[a6_hedef].to_numpy(dtype=float)
    a6_s_r = a6_r_dog[a6_sinif].to_numpy(dtype=int)

    # B1 (geçmiş özelliği) ve kalıcılık (sınır: uydur: ilgili R katı eğitim dilimi | uygula: aynı katın doğrulama dilimi)
    a6_r_reg_tab, a6_r_sin_tab = a6_taban_tahminleri_uret(a6_r_hazir, "dogrulama")   # uydur: ilgili R katı eğitim dilimi | uygula: aynı katın doğrulama dilimi
    a6_r_reg_mae["B1"][a6_r] = float(REG_OLCUTLERI["MAE"](a6_y_r, a6_r_reg_tab["B1"]))
    a6_r_reg_mae["B3"][a6_r] = float(REG_OLCUTLERI["MAE"](a6_y_r, a6_r_reg_tab["B3"]))
    a6_r_sin_f2["kalicilik"][a6_r] = float(SIN_OLCUTLERI["F2"](a6_s_r, a6_r_sin_tab["kalicilik"]))

    # Dondurulmuş iki regresyon modeli: budanmış ağaç ve rastgele orman
    for a6_yontem, a6_tur, a6_sec in a6_r_reg_modeller:
        a6_r_model = regresyon_fit(
            model_kur("reg", a6_tur, a6_sec["ayarlar"]),
            a6_r_hazir,
            OZ_SUTUNLARI,
            a6_sec["hedef_donusumu"],
        )   # uydur: ilgili R katı eğitim dilimi | uygula: aynı katın doğrulama dilimi
        a6_r_tah = regresyon_tahmini(
            a6_r_model,
            a6_r_hazir,
            a6_sec["hedef_donusumu"],
            "dogrulama",
            OZ_SUTUNLARI,
        )   # uydur: ilgili R katı eğitim dilimi | uygula: aynı katın doğrulama dilimi
        a6_r_reg_mae[a6_yontem][a6_r] = float(REG_OLCUTLERI["MAE"](a6_y_r, a6_r_tah))

    # Dondurulmuş iki sınıflandırma modeli: budanmış ağaç ve rastgele orman (dondurulmuş τ ile)
    for a6_yontem, a6_tur, a6_sec in a6_r_sin_modeller:
        a6_r_model = sinif_fit(
            model_kur("sin", a6_tur, a6_sec["ayarlar"]),
            a6_r_hazir,
            OZ_SUTUNLARI,
        )   # uydur: ilgili R katı eğitim dilimi | uygula: aynı katın doğrulama dilimi
        a6_r_olas = sinif_olasiligi(
            a6_r_model,
            a6_r_hazir,
            "dogrulama",
            OZ_SUTUNLARI,
        )   # uydur: ilgili R katı eğitim dilimi | uygula: aynı katın doğrulama dilimi
        a6_r_etk = etiketle(a6_r_olas, a6_sec["tau"])
        a6_r_sin_f2[a6_yontem][a6_r] = float(SIN_OLCUTLERI["F2"](a6_s_r, a6_r_etk))

# Bellekte gereksiz geçici model nesnesi tutulmaz
del a6_r_model

# 5) R1–R3 (ort ± ss, ddof=1) ile K1–K5 (P2 tablolarından) yan yana karşılaştırma tabloları
def a6_saglamlik_tablo_kur(gorev, olcut, r_sozluk, k_tablo, dusuk_iyi, tau_haritasi=None):
    k_ref = k_tablo[k_tablo["olcut"] == olcut].set_index("yontem")
    satirlar = []
    for yontem, kat_deger in r_sozluk.items():
        r_s = pd.Series(kat_deger, dtype=float).reindex(a6_r_katlari)
        k_ort = float(k_ref.loc[yontem, "ort"])
        k_ss = float(k_ref.loc[yontem, "ss"])
        r_ort = float(r_s.mean())
        r_ss = float(r_s.std(ddof=1))   # n − 1 örnek standart sapması (D-06)
        satirlar.append({
            "gorev": gorev,
            "yontem": yontem,
            "olcut": olcut,
            "tau": np.nan if tau_haritasi is None else tau_haritasi.get(yontem, np.nan),
            **r_s.to_dict(),
            "R_ort": r_ort,
            "R_ss": r_ss,
            "K_ort": k_ort,
            "K_ss": k_ss,
            "fark_R_eksi_K": r_ort - k_ort,
        })
    df = pd.DataFrame(satirlar)
    df["K_sira"] = df["K_ort"].rank(ascending=dusuk_iyi, method="min").astype(int)
    df["R_sira"] = df["R_ort"].rank(ascending=dusuk_iyi, method="min").astype(int)
    df["sira_degisti"] = df["K_sira"] != df["R_sira"]
    return df.sort_values("K_sira").reset_index(drop=True)


a6_r_tau_haritasi = {a6_y: float(a6_s["tau"]) for a6_y, _, a6_s in a6_r_sin_modeller}
a6_saglamlik_reg = a6_saglamlik_tablo_kur(
    "reg", "MAE", a6_r_reg_mae, a6_cv_karsilastirma_reg, dusuk_iyi=True
)
a6_saglamlik_sin = a6_saglamlik_tablo_kur(
    "sin", "F2", a6_r_sin_f2, a6_cv_karsilastirma_sin, dusuk_iyi=False, tau_haritasi=a6_r_tau_haritasi
)
a6_saglamlik_ozet = pd.concat([a6_saglamlik_reg, a6_saglamlik_sin], ignore_index=True)

# 6) K1–K5 ↔ R1–R3 sıralama kararlılığı raporu (yalnız gerçek sayılara dayanarak)
def a6_siralama_raporla(baslik, tablo, orman_ad, agac_ad, dusuk_iyi):
    t = tablo.set_index("yontem")
    k_liste = tablo.sort_values("K_sira")["yontem"].tolist()
    r_liste = tablo.sort_values("R_sira")["yontem"].tolist()
    k_orman_iyi = (t.loc[orman_ad, "K_ort"] < t.loc[agac_ad, "K_ort"]) if dusuk_iyi else (
        t.loc[orman_ad, "K_ort"] > t.loc[agac_ad, "K_ort"]
    )
    r_orman_iyi = (t.loc[orman_ad, "R_ort"] < t.loc[agac_ad, "R_ort"]) if dusuk_iyi else (
        t.loc[orman_ad, "R_ort"] > t.loc[agac_ad, "R_ort"]
    )
    print(f"── {baslik} sıralama kontrolü ──")
    print(f"  K1–K5 sırası: {k_liste} · R1–R3 sırası: {r_liste}")
    if k_liste == r_liste:
        print("  Genel sıralama (taban dahil): DEĞİŞMEDİ.")
    else:
        print("  UYARI — Genel sıralama (taban dahil): DEĞİŞTİ (yalnız sağlamlık bulgusudur; ana ayarlar değiştirilmez).")
    if k_orman_iyi == r_orman_iyi:
        kazanan = orman_ad if r_orman_iyi else agac_ad
        print(
            f"  Orman/ağaç sıralaması: DEĞİŞMEDİ ({kazanan} önde · "
            f"K1–K5: {orman_ad}={t.loc[orman_ad, 'K_ort']:.4f} vs {agac_ad}={t.loc[agac_ad, 'K_ort']:.4f} · "
            f"R1–R3: {orman_ad}={t.loc[orman_ad, 'R_ort']:.4f} vs {agac_ad}={t.loc[agac_ad, 'R_ort']:.4f})."
        )
    else:
        print(
            f"  UYARI — Orman/ağaç sıralaması DEĞİŞTİ: "
            f"K1–K5'te {orman_ad}={t.loc[orman_ad, 'K_ort']:.4f} vs {agac_ad}={t.loc[agac_ad, 'K_ort']:.4f}; "
            f"R1–R3'te {orman_ad}={t.loc[orman_ad, 'R_ort']:.4f} vs {agac_ad}={t.loc[agac_ad, 'R_ort']:.4f}."
        )


# 7) Değişmezlik ve test kilidi güvencesi (R katları ana ayarları ve CONFIG'i etkilemez; D-06, S6)
assert a6_ayar_izi_hesapla() == a6_ayar_izi, "6.2 sonrasında dondurulmuş ayar izi değişmiş (S6)."
assert json.dumps(CONFIG, sort_keys=True, default=str, ensure_ascii=False) == a6_config_izi, "CONFIG değişmiş."
assert ADIM5_TEST_AC is False and A6_TEST_ACILDI is False, "Test kilidi 6.2 içinde bozulmuş (S6)."

print("\n── Regresyon sağlamlık kontrolü (MAE · K1–K5 vs R1–R3 · ddof=1) ──")
display(a6_saglamlik_reg.round(4))
a6_siralama_raporla("Regresyon (MAE)", a6_saglamlik_reg, "tah_reg_orman_ana", "tah_reg_agac_ana", dusuk_iyi=True)

print("\n── Sınıflandırma sağlamlık kontrolü (F2 · K1–K5 vs R1–R3 · ddof=1) ──")
display(a6_saglamlik_sin.round(4))
a6_siralama_raporla("Sınıflandırma (F2)", a6_saglamlik_sin, "etk_sin_orman", "etk_sin_agac", dusuk_iyi=False)

print(
    f"\n✔ 6.2 sağlamlık kontrolü tamamlandı · toplam 12 fit (3 R katı × 4 dondurulmuş model) · "
    f"ana ayarlar ve test kilidi korundu ✔ · süre {time.perf_counter() - a6_t0:.1f} sn"
)


# %% [markdown]
# ## 6.3 · Test haftasının tek açılışı ve test tahmin tablosu (`a6_test`)
#
# Test bu adımda bir kez açıldı; ayar, τ ve sınır testten önce donduruldu. Bu hücre, test haftası (25–31 Ocak) açılmadan önce P1'de kaydedilen `a6_ayar_izi` ile `CONFIG` değişmezliğini yeniden doğrular, `A6_TEST_ACILDI` kilidini bir kez açar ve `son_modeller` içindeki tüm dondurulmuş modellerle yeniden `fit` yapmaksızın ortak satırlarda (DÖ-1) test tahminlerini üretir (S6, D-93, D-94). Regresyon ve sınıflandırma taban çizgileri (baseline) SON eğitiminden öğrenilmiş değerlerle aynı test satırlarına hizalanır; `son_modeller` içinde yer almayan SMOTE ve Q0,90 denemeleri test tablosuna eklenmez, yalnız CV deneme satırı olarak işaretlenir (D-07, D-13, D-105).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [6.3] Test haftasının tek açılışı ve geniş test tahmin tablosu (a6_test)
# Yeniden fit YOK; ayar, τ ve sınıf sınırı testten önce dondurulmuştur (S6, D-94).
# ════════════════════════════════════════════════════════════════════════════
a6_t0 = time.perf_counter()

# 1) Test açılışı öncesi kilitler ve dondurulmuş ayar izi denetimi (S6, D-94)
assert not globals().get("A6_TEST_ACILDI", False), "Defteri baştan çalıştırın; test bir oturumda bir kez açılır (D-94)"
assert ADIM5_TEST_AC is False, "Test açılışından hemen önce ADIM5_TEST_AC False olmalıdır (S6)."
assert a6_ayar_izi_hesapla() == a6_ayar_izi, (
    "Test açılışı öncesinde dondurulmuş ayar izi (secilen_ayarlar / son_modeller / τ) değişmiş (S6, D-94)."
)
assert json.dumps(CONFIG, sort_keys=True, default=str, ensure_ascii=False) == a6_config_izi, (
    "Test açılışı öncesinde CONFIG değişmiş (D-95)."
)

# 2) Test haftasının tek seferlik açılışı (açılır açılmaz A6_TEST_ACILDI = True)
ADIM5_TEST_AC = True
a6_hazir_test = kat_hazirla(a6_son_kat, ozl)                                      # uydur: SON eğitimi | uygula: test haftası (sınır, B2a/B2b)
a6_hazir_test_d = kat_hazirla(a6_son_kat, ozl_d, "duyarlilik", ozl_ana=ozl)       # uydur: SON eğitimi (duyarlılık) | uygula: test haftası
A6_TEST_ACILDI = True   # Test nesneleri açıldığı anda kilitlenir; aşağıda hata olsa bile açılış tekrarlanamaz (D-94)
os.makedirs(ADIM4_YEREL["cikti_klasoru"], exist_ok=True)
A6_TEST_KAYDI = os.path.join(ADIM4_YEREL["cikti_klasoru"], "test_acilis_kaydi.csv")   # v1.2 (A6-05) · CONFIG v1.3'e taşınacak
pd.DataFrame([{"zaman": pd.Timestamp.now(), "ayar_izi": hashlib.sha256(a6_ayar_izi.encode()).hexdigest(),
               "model_izi": A6_MODEL_IZI_OZET, "birincil": json.dumps(ADIM6_YEREL["birincil"])}]).to_csv(
    A6_TEST_KAYDI, mode="a", index=False, header=not os.path.exists(A6_TEST_KAYDI))

# SON eğitiminden öğrenilen sınırların ve B2a/B2b'nin Adım 5 hazir_son ile birebir aynı olduğu doğrulanır
a6_tol = CONFIG["denetim"]["tolerans"]
assert np.allclose(
    a6_hazir_test["sinirlar"].sort_index().to_numpy(),
    hazir_son["sinirlar"].sort_index().to_numpy(),
    atol=a6_tol,
), "Test açılışı SON sınıf sınırlarını değiştirmiş; sınırlar yalnız SON eğitiminden gelmelidir (S10, D-13)."
assert np.isclose(a6_hazir_test["tabanlar"]["B2a"], hazir_son["tabanlar"]["B2a"], atol=a6_tol), (
    "Test açılışı SON B2a ortalamasını değiştirmiş (S1, D-07)."
)
assert np.allclose(
    a6_hazir_test["tabanlar"]["B2b"].sort_index().to_numpy(),
    hazir_son["tabanlar"]["B2b"].sort_index().to_numpy(),
    atol=a6_tol,
), "Test açılışı SON B2b bölge ortalamalarını değiştirmiş (S1, D-07)."

# 3) Ortak test satırları iskeleti (anahtar ve bağlam sütunları)
a6_ilce = CONFIG["sutunlar"]["ilce"]
a6_test_df = a6_hazir_test["ortak"]["test"].copy()
a6_test_idx = pd.MultiIndex.from_frame(a6_test_df[[a6_bolge, a6_zaman]])
assert a6_test_idx.is_unique, "Test ortak satırlarında yinelenen (bolge, zaman) anahtarı var (GN-05)."
assert a6_test_df[a6_sinif].notna().all(), "Ortak test satırlarında sınıf etiketi (yogun) boş olamaz (DÖ-1)."
assert a6_ilce in a6_test_df.columns and a6_test_df[a6_ilce].notna().all(), (
    f"Ortak test satırlarında '{a6_ilce}' sütunu eksik veya boş (D-11)."
)

# Duyarlılık profili ortak test satırlarının ana profille birebir aynı anahtarda olduğu doğrulanır (DÖ-1)
a6_test_d_idx = pd.MultiIndex.from_frame(a6_hazir_test_d["ortak"]["test"][[a6_bolge, a6_zaman]])
assert set(a6_test_d_idx) == set(a6_test_idx) and len(a6_test_d_idx) == len(a6_test_idx), (
    "Duyarlılık profili test ortak satırları ana profille birebir örtüşmüyor (DÖ-1)."
)

a6_test = a6_test_df[[a6_bolge, a6_zaman, a6_hedef, a6_sinif, a6_ilce]].copy()
a6_test[a6_sinif] = a6_test[a6_sinif].astype(int)
a6_test["hacim_katmani"] = a6_test[a6_bolge].map(hacim_katmani)
a6_test["aktif"] = a6_test[a6_bolge].isin(aktif_bolgeler).astype(int)
a6_test = a6_test[[a6_bolge, a6_zaman, a6_hedef, a6_sinif, "hacim_katmani", a6_ilce, "aktif"]]

# 4) Taban çizgileri (B2a/B2b ve kalıcılık sınırı yalnız SON eğitiminden; B1/B3/MA3/MA24 geçmiş özelliği)
a6_test_reg_tab, a6_test_sin_tab = a6_taban_tahminleri_uret(a6_hazir_test, "test")   # uydur: SON eğitimi | uygula: test haftası
for a6_tab_ad, a6_tab_dizi in a6_test_reg_tab.items():
    a6_test[f"tah_{a6_tab_ad}"] = a6_tab_dizi

# 5) Dondurulmuş regresyon modelleri (yeniden fit YOK; yalnız regresyon_tahmini)
# Adlandırma cv_tahminleri / cv_ozet ile birebir uyumlu: tah_reg_<tur>_ana ve tah_reg_<tur>_<varyant>
a6_reg_anahtarlar = [a6_k for a6_k, a6_m in son_modeller.items() if a6_m["gorev"] == "reg"]
a6_reg_sutun_esleme = {}
for a6_anahtar in a6_reg_anahtarlar:
    a6_m = son_modeller[a6_anahtar]
    a6_hazir_ilgili = a6_hazir_test_d if a6_m["profil"] == "duyarlilik" else a6_hazir_test
    a6_sutun_adi = (
        f"tah_{a6_anahtar}_ana"
        if a6_anahtar in ("reg_agac", "reg_orman")
        else f"tah_{a6_anahtar}"
    )
    a6_tah_seri = regresyon_tahmini(
        a6_m["model"],
        a6_hazir_ilgili,
        a6_m["hedef_donusumu"],
        "test",
        a6_m["sutunlar"],
        a6_m["profil"],
    )   # uydur: SON eğitimi (dondurulmuş) | uygula: test haftası
    a6_test[a6_sutun_adi] = a6_tah_seri.reindex(a6_test_idx).to_numpy(dtype=float)
    assert a6_test[a6_sutun_adi].notna().all(), f"{a6_sutun_adi}: test ortak satırlarında NaN tahmin oluştu."
    a6_reg_sutun_esleme[a6_anahtar] = a6_sutun_adi

# 6) Sınıflandırma tabanları (kalicilik + referans tabanlar) ve dondurulmuş sınıflandırma modelleri
a6_test["hepsi_cogunluk"] = a6_test_sin_tab["hepsi_cogunluk"]   # uydur: SON eğitimi | uygula: test haftası
a6_test["kalicilik"] = a6_test_sin_tab["kalicilik"]             # uydur: SON eğitimi | uygula: test haftası
a6_test["hepsi_yogun"] = a6_test_sin_tab["hepsi_yogun"]

a6_sin_anahtarlar = [a6_k for a6_k, a6_m in son_modeller.items() if a6_m["gorev"] == "sin"]
a6_sin_sutun_esleme = {}
for a6_anahtar in a6_sin_anahtarlar:
    a6_m = son_modeller[a6_anahtar]
    a6_kisa = a6_anahtar[4:]   # "sin_agac" → "agac", "sin_orman" → "orman", "sin_agac_sunum" → "agac_sunum"
    a6_olas_df = sinif_olasiligi(
        a6_m["model"],
        a6_hazir_test,
        "test",
        a6_m["sutunlar"],
        a6_m["profil"],
    )   # uydur: SON eğitimi (dondurulmuş) | uygula: test haftası
    a6_olas_hizali = a6_olas_df.reindex(a6_test_idx)
    a6_etk_dizi = etiketle(a6_olas_hizali, a6_m["tau"])   # uydur: K1–K5 doğrulama τ (dondurulmuş) | uygula: test haftası
    a6_olas_sut = f"olas_sin_{a6_kisa}"
    a6_etk_sut = f"etk_sin_{a6_kisa}"
    a6_test[a6_olas_sut] = a6_olas_hizali["olasilik"].to_numpy(dtype=float)   # düşük hacimli bölgelerde NaN kalır
    a6_test[a6_etk_sut] = a6_etk_dizi.astype(int)                             # düşük hacimli bölgelerde 1[B2b > sınır]
    a6_sin_sutun_esleme[a6_anahtar] = (a6_olas_sut, a6_etk_sut, float(a6_m["tau"]))

# 7) Düşük hacimli bölge kuralları denetimi (D-04, D-13, D-106)
a6_dusuk_mask = (a6_test["aktif"] == 0).to_numpy()
a6_aktif_mask = (a6_test["aktif"] == 1).to_numpy()
a6_sin_kars = {">": a6_operator.gt, ">=": a6_operator.ge}[CONFIG["siniflandirma"]["karsilastirma"]]
a6_dusuk_bekl_sinif = a6_sin_kars(
    a6_test.loc[a6_dusuk_mask, a6_bolge].map(a6_hazir_test["tabanlar"]["B2b"]),
    a6_test.loc[a6_dusuk_mask, a6_bolge].map(a6_hazir_test["sinirlar"]),
).astype(int).to_numpy()

for a6_sut in ("tah_reg_agac_ana", "tah_reg_orman_ana"):
    assert np.allclose(
        a6_test.loc[a6_dusuk_mask, a6_sut].to_numpy(),
        a6_test.loc[a6_dusuk_mask, "tah_B2b"].to_numpy(),
        atol=a6_tol,
    ), f"{a6_sut}: düşük hacimli bölgelerde tahmin SON B2b ile aynı olmalıdır (D-04)."

for a6_anahtar, (a6_olas_sut, a6_etk_sut, _) in a6_sin_sutun_esleme.items():
    assert a6_test.loc[a6_aktif_mask, a6_olas_sut].notna().all(), f"{a6_olas_sut}: aktif bölgelerde eksik olasılık var."
    assert a6_test.loc[a6_dusuk_mask, a6_olas_sut].isna().all(), (
        f"{a6_olas_sut}: düşük hacimli bölgelerde olasılık uydurulmamalı, NaN kalmalıdır (D-13)."
    )
    assert np.array_equal(a6_test.loc[a6_dusuk_mask, a6_etk_sut].to_numpy(), a6_dusuk_bekl_sinif), (
        f"{a6_etk_sut}: düşük hacimli bölgelerde sınıf tahmini 1[B2b > bölge eşiği] kuralıyla uyuşmuyor (D-13)."
    )

# 8) SMOTE ve Q0,90 yalnız CV denemesi kontrolü (son model yok; test tahmini üretilmez)
assert not any(a6_k.endswith(("_smote", "_q90")) for a6_k in son_modeller), (
    "SMOTE veya Q0,90 için son_modeller içinde beklenmeyen bir model bulundu."
)
assert not any(a6_c.endswith(("_smote", "_q90")) for a6_c in a6_test.columns), (
    "a6_test içinde SMOTE veya Q0,90 test tahmini bulunmamalıdır."
)
a6_yalniz_cv_yontemler = pd.DataFrame([
    {
        "yontem": f"etk_sin_{a6_k}",
        "deney_id": secilen_ayarlar["siniflandirma"][a6_k]["deney_id"],
        "tau_cv": secilen_ayarlar["siniflandirma"][a6_k]["tau"],
        "durum": "yalnız CV (deneme satırı)",
        "test_sonucu": np.nan,
    }
    for a6_k in ("agac_smote", "agac_q90")
    if a6_k in secilen_ayarlar["siniflandirma"]
])

# 9) Satır sayısı, bölge/saat kapsamı ve anahtar tekilliği doğrulamaları (CONFIG'ten dinamik)
a6_beklenen_bolgeler = izgara_bolgeleri()
a6_beklenen_test_saatleri = pd.date_range(
    CONFIG["bolme"]["test"][0],
    CONFIG["bolme"]["test"][1],
    freq=CONFIG["veri"]["saat_kovasi"],
)
a6_beklenen_satir = len(a6_beklenen_bolgeler) * len(a6_beklenen_test_saatleri)
a6_disarida_test = int(a6_hazir_test["disarida"]["test"])

assert a6_disarida_test == 0, (
    f"Kesinti listesi boşken test ortak satırlarında dışarıda kalan satır 0 olmalıdır (ölçülen: {a6_disarida_test}; DÖ-1)."
)
assert len(a6_test) == a6_beklenen_satir, (
    f"a6_test satır sayısı ({len(a6_test)}) ≠ bölge sayısı ({len(a6_beklenen_bolgeler)}) × "
    f"test saati sayısı ({len(a6_beklenen_test_saatleri)}) = {a6_beklenen_satir}."
)
assert a6_test[a6_bolge].nunique() == len(a6_beklenen_bolgeler) and set(a6_test[a6_bolge]) == set(a6_beklenen_bolgeler), (
    "a6_test içindeki benzersiz bölge kümesi CONFIG ızgara bölgeleriyle birebir örtüşmüyor."
)
assert (
    a6_test[a6_zaman].nunique() == len(a6_beklenen_test_saatleri)
    and set(a6_test[a6_zaman]) == set(a6_beklenen_test_saatleri)
), "a6_test içindeki benzersiz saat kümesi CONFIG test haftasıyla birebir örtüşmüyor."
assert not a6_test.duplicated([a6_bolge, a6_zaman]).any(), (
    "a6_test içinde yinelenen (bolge, zaman) anahtarı var (GN-05)."
)

# 10) Test açılışı sonrası ayar izi ve CONFIG değişmezlik doğrulaması (hiçbir fit/değişiklik yapılmadı)
assert a6_ayar_izi_hesapla() == a6_ayar_izi, (
    "6.3 sonrasında dondurulmuş ayar izi değişmiş; test açılışından sonra ayar/model değiştirilemez (S6)."
)
assert json.dumps(CONFIG, sort_keys=True, default=str, ensure_ascii=False) == a6_config_izi, (
    "6.3 sonrasında CONFIG değişmiş."
)

assert a6_model_izi_ayni(), "6.3'te son modellerden biri yeniden fit edilmiş (S6, D-94)."
print(
    f"✔ 6.3 tamamlandı · test haftası tek kez açıldı (A6_TEST_ACILDI={A6_TEST_ACILDI}) · "
    f"a6_ayar_izi, model izi ve CONFIG değişmedi ✔"
)
print(
    f"a6_test shape={a6_test.shape} · beklenen={a6_beklenen_satir} "
    f"({len(a6_beklenen_bolgeler)} bölge × {len(a6_beklenen_test_saatleri)} saat) · "
    f"ortak dışında kalan={a6_disarida_test} · yinelenen anahtar=0 ✔ · "
    f"süre {time.perf_counter() - a6_t0:.1f} sn"
)
print(f"a6_test sütunları ({len(a6_test.columns)}): {list(a6_test.columns)}")
print("\n── Yalnız CV (deneme satırı · test tahmini üretilmez) ──")
display(a6_yalniz_cv_yontemler)


# %% [markdown]
# ## 6.4 · Regresyon ve sınıflandırma sonuç tabloları (eğitim, CV, sağlamlık ve test)
#
# Bu hücre, tüm taban çizgilerini (baseline) ve dondurulmuş modelleri aynı ortak değerlendirme satırlarında (263 bölge, DÖ-1) ve aynı hedef ölçeklerinde yan yana özetler; hiçbir model yeniden fit edilmez ve test verisi yeni bir seçim için kullanılmaz [O2, O14, S6; Yönerge · s.12, s.29; H09-sunum · s.57].
#
# - **Regresyon tablosu (birim: biniş/saat):** SON eğitim MAE, K1–K5 CV MAE (`ort ± ss`, `cv_ozet`'ten okunur), R1–R3 sağlamlık MAE (`ort ± ss`), test MAE, test RMSE, test işaretli hata (`tahmin − gerçek`, eksi → az tahmin), test R² ve testte B1'e göre MAE yüzde farkı (`(MAE − B1_MAE) / B1_MAE × 100`, eksi → B1'den düşük hata) raporlanır; sıfır hücre payı yüksek olduğu için MAPE kullanılmaz (D-07, D-15).
# - **Sınıflandırma tablosu:** dondurulmuş karar eşiği (`τ`), SON eğitim F2, K1–K5 CV F2 (`ort ± ss`), R1–R3 F2 (`ort ± ss`), test F2 (ana ölçüt), test duyarlılık (recall), test kesinlik (precision), test MCC, **test AP (ortalama kesinlik; PR eğrisinin özeti, yalnız aktif bölgeler)** ve **test ROC-AUC (yalnız aktif bölgeler)** raporlanır (D-13, D-15, D-102). CSV'de ölçüt anahtarı Power BI uyumu için `PR_AUC_aktif` olarak kalır; değeri AP'dir. Düşük hacimli 72 bölgede sınıflandırıcı olasılığı üretilmediği için AP ve ROC-AUC yalnızca aktif bölgelerin test satırlarında hesaplanır; `son_modeller` içinde yer almayan SMOTE ve Q0,90 denemelerinin test hücreleri boş (`NaN`) bırakılır.
# - **Tabanı geçememe notu [Yönerge · s.29]:** Bir model ilgili zorunlu tabanı (`B1` veya `kalicilik`) test haftasında geçemiyorsa kod bunu yumuşatmadan otomatik not olarak yazdırır. Tabanı geçememe tek başına puan kaybı değildir; görülen farkın olası nedenleri gerçek çalıştırma sonrası raporda `[SONUÇ]` bulgularıyla açıklanacaktır.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [6.4] Regresyon ve sınıflandırma sonuç tabloları + uzun biçimli a6_model_ozet_uzun
# Yeniden fit YOK; CV model skorları cv_ozet'ten okunur; CSV dışa aktarımı P9'da yapılır.
# ════════════════════════════════════════════════════════════════════════════
a6_t0 = time.perf_counter()

# 1) Test açılışı, bağımlılık ve dondurulmuş iz kontrolleri (S6, D-94)
assert A6_TEST_ACILDI is True and ADIM5_TEST_AC is True, "Önce 6.3 hücresi ile test haftası tek kez açılmalıdır (S6)."
assert a6_ayar_izi_hesapla() == a6_ayar_izi, "6.4 öncesinde dondurulmuş ayar izi değişmiş (S6)."
assert json.dumps(CONFIG, sort_keys=True, default=str, ensure_ascii=False) == a6_config_izi, "CONFIG değişmiş."
assert all(
    a6_ad in globals()
    for a6_ad in ("a6_test", "a6_cv_taban_reg", "a6_cv_taban_sin", "a6_saglamlik_reg", "a6_saglamlik_sin")
), "6.1–6.3 tabloları bellekte yok; hücreleri sırayla çalıştırın."
assert "MAPE" not in REG_OLCUTLERI and "MAPE" not in CONFIG["olcutler"]["regresyon"], "D-15 gereği MAPE kullanılmaz."

# 2) Ortak satır ve hedef ölçeği karşılaştırılabilirlik denetimleri (DÖ-1, D-15, D-21)
a6_bolge_sayisi = len(izgara_bolgeleri())
a6_son_eg_ana = hazir_son["ortak"]["egitim"]
a6_son_eg_duy = hazir_son_d["ortak"]["egitim"]
assert a6_son_eg_ana[a6_zaman].max() < TEST_BAS and a6_son_eg_duy[a6_zaman].max() < TEST_BAS, (
    "SON eğitim dilimi test haftasına taşamaz (S6)."
)
assert a6_son_eg_ana[[a6_bolge, a6_zaman]].equals(a6_son_eg_duy[[a6_bolge, a6_zaman]]), (
    "Ana ve duyarlılık profillerinin SON eğitim ortak satırları birebir aynı olmalıdır (DÖ-1)."
)
for a6_kume_ad, a6_kume_df in (
    ("SON_egitim", a6_son_eg_ana),
    ("CV_dogrulama", cv_tahminleri),
    ("test", a6_test),
):
    a6_y_deger = a6_kume_df[a6_hedef]
    assert a6_kume_df[a6_bolge].nunique() == a6_bolge_sayisi, (
        f"{a6_kume_ad}: beklenen {a6_bolge_sayisi} bölge yerine {a6_kume_df[a6_bolge].nunique()} bölge var (DÖ-1)."
    )
    assert a6_y_deger.notna().all() and bool(((a6_y_deger >= 0) & (a6_y_deger == np.floor(a6_y_deger))).all()), (
        f"{a6_kume_ad}: hedef 'y' biniş/saat (negatif olmayan tam sayı) ölçeğinde değil; farklı ölçekler kıyaslanamaz (D-21)."
    )
    assert set(a6_kume_df[a6_sinif].dropna().astype(int).unique()) <= {0, 1}, (
        f"{a6_kume_ad}: sınıf etiketi '{a6_sinif}' ikili {{0, 1}} değil."
    )

# Tüm regresyon test tahminlerinin geri dönüştürülmüş (negatif olmayan) biniş/saat ölçeğinde olduğu doğrulanır
a6_reg_test_sutunlari = [a6_c for a6_c in a6_test.columns if a6_c.startswith("tah_")]
for a6_c in a6_reg_test_sutunlari:
    assert (a6_test[a6_c] >= CONFIG["regresyon"]["negatif_tahmin_alt_siniri"]).all(), (
        f"{a6_c}: negatif regresyon tahmini bulundu (D-21)."
    )

# 3) Yardımcı okuyucular (CV model skorları yalnız cv_ozet'ten okunur; yeniden hesaplanmaz)
a6_cv_reg_mae = pd.concat(
    [
        a6_cv_taban_reg[a6_cv_taban_reg["olcut"] == "MAE"],
        cv_ozet[(cv_ozet["gorev"] == "reg") & (cv_ozet["olcut"] == "MAE")],
    ],
    ignore_index=True,
).set_index("yontem")
a6_cv_sin_f2 = pd.concat(
    [
        a6_cv_taban_sin[a6_cv_taban_sin["olcut"] == "F2"],
        cv_ozet[(cv_ozet["gorev"] == "sin") & (cv_ozet["olcut"] == "F2")],
    ],
    ignore_index=True,
).set_index("yontem")
a6_r_reg_idx = a6_saglamlik_reg.set_index("yontem")
a6_r_sin_idx = a6_saglamlik_sin.set_index("yontem")


def a6_ort_ss_metni(ort, ss):
    return "—" if pd.isna(ort) else f"{ort:.4f} ± {ss:.4f}"


# ════════════════════════════════════════════════════════════════════════════
# A) REGRESYON SONUÇ TABLOSU (birim: biniş/saat · 263 bölge ortak satırlar)
# ════════════════════════════════════════════════════════════════════════════
a6_y_test = a6_test[a6_hedef].to_numpy(dtype=float)
a6_b1_test_mae = float(REG_OLCUTLERI["MAE"](a6_y_test, a6_test["tah_B1"].to_numpy(dtype=float)))
assert a6_b1_test_mae > 0, "B1 test MAE'si 0 olamaz."

a6_reg_satir_tanimi = [
    ("B1",                 "B1 · geçen saatin talebi",                "taban",   "tah_B1"),
    ("B2a",                "B2a · ortalamayı tahmin et (genel)",      "taban",   "tah_B2a"),
    ("B2b",                "B2b · bölge eğitim ortalaması",           "taban",   "tah_B2b"),
    ("B3",                 "B3 · geçen haftanın aynı saati",          "taban",   "tah_B3"),
    ("MA3",                "MA3 · hareketli ortalama modeli (3 sa)",  "taban",   "tah_MA3"),
    ("MA24",               "MA24 · hareketli ortalama modeli (24 sa)","taban",   "tah_MA24"),
    ("tah_reg_agac_V2",    "V2 lag modeli · regresyon ağacı",         "varyant", "tah_reg_agac_V2"),
    ("tah_reg_orman_V2",   "V2 lag modeli · regresyon ormanı",        "varyant", "tah_reg_orman_V2"),
    ("tah_reg_agac_V1",    "V1 MA'sız model · regresyon ağacı",       "varyant", "tah_reg_agac_V1"),
    ("tah_reg_orman_V1",   "V1 MA'sız model · regresyon ormanı",      "varyant", "tah_reg_orman_V1"),
    ("tah_reg_agac_duy",   "Duyarlılık profili · regresyon ağacı",    "varyant", "tah_reg_agac_duy"),
    ("tah_reg_orman_duy",  "Duyarlılık profili · regresyon ormanı",   "varyant", "tah_reg_orman_duy"),
    ("tah_reg_agac_ana",   "Regresyon ağacı (ana, açıklanabilir)",    "model",   "tah_reg_agac_ana"),
    ("tah_reg_orman_ana",  "Regresyon ormanı (ana, birincil D-150)",  "model",   "tah_reg_orman_ana"),
]

a6_reg_satirlar = []
for a6_kod, a6_etiket, a6_grup, a6_test_sut in a6_reg_satir_tanimi:
    if a6_kod not in a6_cv_reg_mae.index or a6_test_sut not in a6_test.columns:
        continue
    a6_cv_r = a6_cv_reg_mae.loc[a6_kod]
    a6_r_ort = float(a6_r_reg_idx.loc[a6_kod, "R_ort"]) if a6_kod in a6_r_reg_idx.index else np.nan
    a6_r_ss = float(a6_r_reg_idx.loc[a6_kod, "R_ss"]) if a6_kod in a6_r_reg_idx.index else np.nan
    a6_tah = a6_test[a6_test_sut].to_numpy(dtype=float)
    a6_t_olcut = {a6_o: float(a6_fn(a6_y_test, a6_tah)) for a6_o, a6_fn in REG_OLCUTLERI.items()}
    a6_b1_yuzde = 100.0 * (a6_t_olcut["MAE"] - a6_b1_test_mae) / a6_b1_test_mae
    a6_reg_satirlar.append({
        "yontem_kodu": a6_kod,
        "yontem": a6_etiket,
        "grup": a6_grup,
        "deney_id": str(a6_cv_r["deney_id"]),
        "birim": "biniş/saat",
        "SON_egitim_MAE": float(a6_cv_r["egitim_SON"]),
        "CV_MAE_ort": float(a6_cv_r["ort"]),
        "CV_MAE_ss": float(a6_cv_r["ss"]),
        "R_MAE_ort": a6_r_ort,
        "R_MAE_ss": a6_r_ss,
        "test_MAE": a6_t_olcut["MAE"],
        "test_RMSE": a6_t_olcut["RMSE"],
        "test_isaretli_hata": a6_t_olcut["isaretli_hata"],
        "test_R2": a6_t_olcut["R2"],
        "test_B1_MAE_fark_yuzde": float(a6_b1_yuzde),
    })

a6_test_reg = pd.DataFrame(a6_reg_satirlar)
assert len(a6_test_reg) >= 8, "Regresyon sonuç tablosunda zorunlu satırlar eksik."
assert np.isclose(
    a6_test_reg.loc[a6_test_reg["yontem_kodu"] == "B1", "test_B1_MAE_fark_yuzde"].iloc[0],
    0.0,
    atol=CONFIG["denetim"]["tolerans"],
), "B1'in kendisine göre yüzde farkı 0 olmalıdır."

a6_test_reg_gorunum = pd.DataFrame({
    "Yöntem": a6_test_reg["yontem"],
    "SON eğitim MAE (biniş/saat)": a6_test_reg["SON_egitim_MAE"].round(4),
    "K1–K5 CV MAE ort ± ss (biniş/saat)": [
        a6_ort_ss_metni(o, s) for o, s in zip(a6_test_reg["CV_MAE_ort"], a6_test_reg["CV_MAE_ss"])
    ],
    "R1–R3 MAE ort ± ss (biniş/saat)": [
        a6_ort_ss_metni(o, s) for o, s in zip(a6_test_reg["R_MAE_ort"], a6_test_reg["R_MAE_ss"])
    ],
    "Test MAE (biniş/saat)": a6_test_reg["test_MAE"].round(4),
    "Test RMSE (biniş/saat)": a6_test_reg["test_RMSE"].round(4),
    "Test işaretli hata (tahmin−gerçek, biniş/saat)": a6_test_reg["test_isaretli_hata"].round(4),
    "Test R²": a6_test_reg["test_R2"].round(4),
    "Test B1 MAE fark (%)": a6_test_reg["test_B1_MAE_fark_yuzde"].round(2),
})

# ════════════════════════════════════════════════════════════════════════════
# B) SINIFLANDIRMA SONUÇ TABLOSU (263 bölge ortak satırlar; ROC/PR yalnız aktif)
# ════════════════════════════════════════════════════════════════════════════
a6_s_test = a6_test[a6_sinif].to_numpy(dtype=int)
a6_aktif_test = (a6_test["aktif"] == 1).to_numpy()
a6_s_test_aktif = a6_s_test[a6_aktif_test]
a6_aktif_bolge_sayisi = int(a6_test.loc[a6_aktif_test, a6_bolge].nunique())
a6_dusuk_bolge_sayisi = int(a6_test.loc[~a6_aktif_test, a6_bolge].nunique())

# Sunum ağacı 5.9a'da 5.8'den sonra eklendiği için cv_ozet['egitim_SON'] NaN olabilir;
# fit etmeden yalnız dondurulmuş SON modelini SON eğitim ortak satırlarında uygula.
a6_son_eg_f2_ek = {}
if "sin_agac_sunum" in son_modeller:
    a6_m_sun = son_modeller["sin_agac_sunum"]
    a6_o_sun_eg = sinif_olasiligi(a6_m_sun["model"], hazir_son, "egitim", a6_m_sun["sutunlar"], a6_m_sun["profil"])  # uydur: SON eğitimi (dondurulmuş) | uygula: SON eğitimi
    a6_e_sun_eg = etiketle(a6_o_sun_eg, a6_m_sun["tau"])
    a6_son_eg_f2_ek["etk_sin_agac_sunum"] = float(
        SIN_OLCUTLERI["F2"](hazir_son["ortak"]["egitim"][a6_sinif].astype(int), a6_e_sun_eg)
    )

a6_sin_satir_tanimi = [
    ("hepsi_cogunluk",       "Hepsi çoğunluk (= 0)",                            "taban",        "hepsi_cogunluk",     None,                  "263 bölge (Q0,75)"),
    ("kalicilik",            "Kalıcılık (geçen saat yoğun)",                    "taban",        "kalicilik",          None,                  "263 bölge (Q0,75)"),
    ("hepsi_yogun",          "Hepsi yoğun (= 1, referans)",                     "taban",        "hepsi_yogun",        None,                  "263 bölge (Q0,75)"),
    ("etk_sin_agac",         "Sınıflandırma ağacı (ana, açıklanabilir)",        "model",        "etk_sin_agac",       "olas_sin_agac",       "263 bölge; ROC/PR yalnız aktif"),
    ("etk_sin_orman",        "Sınıflandırma ormanı (ana, birincil D-150)",      "model",        "etk_sin_orman",      "olas_sin_orman",      "263 bölge; ROC/PR yalnız aktif"),
    ("etk_sin_agac_sunum",   "Sunum ağacı (asıl model değil)",                  "sunum",        "etk_sin_agac_sunum", "olas_sin_agac_sunum", "263 bölge; ROC/PR yalnız aktif"),
    ("etk_sin_agac_smote",   "SMOTE denemesi (yalnız CV)",                      "cv_deneme",    None,                 None,                  "yalnız CV (SON/test yok)"),
    ("etk_sin_agac_q90",     "Q0,90 duyarlılık satırı (yalnız CV, ayrı hedef)", "cv_deneme",    None,                 None,                  "yalnız CV · Q0,90 hedefi (SON/test yok)"),
]

a6_sin_satirlar = []
for a6_kod, a6_etiket, a6_grup, a6_etk_sut, a6_olas_sut, a6_kapsam in a6_sin_satir_tanimi:
    if a6_kod not in a6_cv_sin_f2.index:
        continue
    a6_cv_r = a6_cv_sin_f2.loc[a6_kod]
    a6_eg_son = float(a6_cv_r["egitim_SON"]) if pd.notna(a6_cv_r["egitim_SON"]) else a6_son_eg_f2_ek.get(a6_kod, np.nan)
    a6_eg_cv = float(a6_cv_r["egitim_cv_ort"]) if pd.notna(a6_cv_r["egitim_cv_ort"]) else np.nan
    a6_tau = float(a6_cv_r["tau"]) if pd.notna(a6_cv_r["tau"]) else np.nan
    a6_r_ort = float(a6_r_sin_idx.loc[a6_kod, "R_ort"]) if a6_kod in a6_r_sin_idx.index else np.nan
    a6_r_ss = float(a6_r_sin_idx.loc[a6_kod, "R_ss"]) if a6_kod in a6_r_sin_idx.index else np.nan

    if a6_etk_sut is not None and a6_etk_sut in a6_test.columns:
        a6_etk = a6_test[a6_etk_sut].to_numpy(dtype=int)
        a6_t_f2 = float(SIN_OLCUTLERI["F2"](a6_s_test, a6_etk))
        a6_t_duy = float(SIN_OLCUTLERI["duyarlilik"](a6_s_test, a6_etk))
        a6_t_kes = float(SIN_OLCUTLERI["kesinlik"](a6_s_test, a6_etk))
        a6_t_mcc = float(SIN_OLCUTLERI["MCC"](a6_s_test, a6_etk))
    else:
        # SMOTE ve Q0,90 için SON model yoktur; test hücreleri boş (NaN) kalır
        a6_t_f2 = a6_t_duy = a6_t_kes = a6_t_mcc = np.nan

    if a6_olas_sut is not None and a6_olas_sut in a6_test.columns:
        # ROC-AUC ve PR-AUC YALNIZ aktif bölgelerin test satırlarında hesaplanır (düşük hacim dahil edilmez)
        assert a6_test.loc[a6_aktif_test, a6_olas_sut].notna().all(), f"{a6_olas_sut}: aktif satırlarda NaN var."
        assert a6_test.loc[~a6_aktif_test, a6_olas_sut].isna().all(), f"{a6_olas_sut}: düşük hacimde olasılık olmamalı."
        a6_olas_aktif = a6_test.loc[a6_aktif_test, a6_olas_sut].to_numpy(dtype=float)
        a6_t_pr_auc = float(average_precision_score(a6_s_test_aktif, a6_olas_aktif))   # ONAYLANDI 11 Aralık: D-152 (yalnız aktif)
        a6_t_roc_auc = float(roc_auc_score(a6_s_test_aktif, a6_olas_aktif))
    else:
        a6_t_pr_auc = a6_t_roc_auc = np.nan

    a6_sin_satirlar.append({
        "yontem_kodu": a6_kod,
        "yontem": a6_etiket,
        "grup": a6_grup,
        "deney_id": str(a6_cv_r["deney_id"]),
        "tau": a6_tau,
        "SON_egitim_F2": a6_eg_son,
        "egitim_CV_ort_F2": a6_eg_cv,
        "CV_F2_ort": float(a6_cv_r["ort"]),
        "CV_F2_ss": float(a6_cv_r["ss"]),
        "R_F2_ort": a6_r_ort,
        "R_F2_ss": a6_r_ss,
        "test_F2": a6_t_f2,
        "test_duyarlilik": a6_t_duy,
        "test_kesinlik": a6_t_kes,
        "test_MCC": a6_t_mcc,
        "test_PR_AUC_aktif": a6_t_pr_auc,
        "test_ROC_AUC_aktif": a6_t_roc_auc,
        "kapsam_notu": a6_kapsam,
    })

a6_test_sin = pd.DataFrame(a6_sin_satirlar)
# SMOTE ve Q0,90 test sütunlarının tamamen NaN olduğu doğrulanır
a6_cv_deneme_satir = a6_test_sin["grup"] == "cv_deneme"
assert a6_test_sin.loc[
    a6_cv_deneme_satir,
    ["test_F2", "test_duyarlilik", "test_kesinlik", "test_MCC", "test_PR_AUC_aktif", "test_ROC_AUC_aktif"],
].isna().all().all(), "SMOTE ve Q0,90 deneme satırlarında test sonucu boş (NaN) olmalıdır."

a6_test_sin_gorunum = pd.DataFrame({
    "Yöntem": a6_test_sin["yontem"],
    "τ": a6_test_sin["tau"].round(2),
    "SON eğitim F2": a6_test_sin["SON_egitim_F2"].round(4),
    "K1–K5 CV F2 ort ± ss": [
        a6_ort_ss_metni(o, s) for o, s in zip(a6_test_sin["CV_F2_ort"], a6_test_sin["CV_F2_ss"])
    ],
    "R1–R3 F2 ort ± ss": [
        a6_ort_ss_metni(o, s) for o, s in zip(a6_test_sin["R_F2_ort"], a6_test_sin["R_F2_ss"])
    ],
    "Test F2": a6_test_sin["test_F2"].round(4),
    "Test duyarlılık": a6_test_sin["test_duyarlilik"].round(4),
    "Test kesinlik": a6_test_sin["test_kesinlik"].round(4),
    "Test MCC": a6_test_sin["test_MCC"].round(4),
    f"Test AP (yalnız aktif, {a6_aktif_bolge_sayisi} bölge)": a6_test_sin["test_PR_AUC_aktif"].round(4),
    f"Test ROC-AUC (yalnız aktif, {a6_aktif_bolge_sayisi} bölge)": a6_test_sin["test_ROC_AUC_aktif"].round(4),
    "Kapsam notu": a6_test_sin["kapsam_notu"],
})

# ════════════════════════════════════════════════════════════════════════════
# C) TABANI GEÇEMEYEN MODELLER İÇİN OTOMATİK NOTLAR (Yönerge s.29)
# ════════════════════════════════════════════════════════════════════════════
a6_taban_gecememe_notlari = []
for _, a6_r in a6_test_reg[a6_test_reg["grup"].isin(["model", "varyant"])].iterrows():
    if a6_r["test_MAE"] >= a6_b1_test_mae:
        a6_kisa = a6_r["yontem_kodu"].replace("tah_", "")
        a6_taban_gecememe_notlari.append({
            "gorev": "reg",
            "yontem_kodu": a6_r["yontem_kodu"],
            "taban": "B1",
            "not": (
                f"{a6_kisa} test MAE'si B1'den yüksek/eşit "
                f"({a6_r['test_MAE']:.4f} vs {a6_b1_test_mae:.4f} biniş/saat; "
                f"fark {a6_r['test_B1_MAE_fark_yuzde']:+.2f}%)"
            ),
        })

a6_kal_test_f2 = float(a6_test_sin.loc[a6_test_sin["yontem_kodu"] == "kalicilik", "test_F2"].iloc[0])
a6_hy_test_f2 = float(a6_test_sin.loc[a6_test_sin["yontem_kodu"] == "hepsi_yogun", "test_F2"].iloc[0])
for _, a6_r in a6_test_sin[a6_test_sin["grup"].isin(["model", "sunum"])].iterrows():
    a6_kisa = a6_r["yontem_kodu"].replace("etk_", "")
    if a6_r["test_F2"] <= a6_kal_test_f2:
        a6_taban_gecememe_notlari.append({
            "gorev": "sin",
            "yontem_kodu": a6_r["yontem_kodu"],
            "taban": "kalicilik",
            "not": (
                f"{a6_kisa} test F2'si kalıcılık tabanından düşük/eşit "
                f"({a6_r['test_F2']:.4f} vs {a6_kal_test_f2:.4f}; τ={a6_r['tau']:.2f})"
            ),
        })
    if a6_r["test_F2"] <= a6_hy_test_f2:
        a6_taban_gecememe_notlari.append({
            "gorev": "sin",
            "yontem_kodu": a6_r["yontem_kodu"],
            "taban": "hepsi_yogun",
            "not": (
                f"{a6_kisa} test F2'si 'hepsi yoğun' referansından düşük/eşit "
                f"({a6_r['test_F2']:.4f} vs {a6_hy_test_f2:.4f}; τ={a6_r['tau']:.2f})"
            ),
        })

a6_taban_gecememe_df = pd.DataFrame(
    a6_taban_gecememe_notlari, columns=["gorev", "yontem_kodu", "taban", "not"]
)

# ════════════════════════════════════════════════════════════════════════════
# D) P9 POWER BI / ARŞİV İÇİN UZUN BİÇİM TABLO (a6_model_ozet_uzun; CSV P9'da)
# ════════════════════════════════════════════════════════════════════════════
a6_uzun_satirlar = []
a6_reg_uzun_esleme = [
    ("SON_egitim", "MAE",             "SON_egitim_MAE",         None,        "biniş/saat", "263 bölge"),
    ("CV_K1_K5",   "MAE",             "CV_MAE_ort",             "CV_MAE_ss", "biniş/saat", "263 bölge"),
    ("R_R1_R3",    "MAE",             "R_MAE_ort",              "R_MAE_ss",  "biniş/saat", "263 bölge"),
    ("test",       "MAE",             "test_MAE",               None,        "biniş/saat", "263 bölge"),
    ("test",       "RMSE",            "test_RMSE",              None,        "biniş/saat", "263 bölge"),
    ("test",       "isaretli_hata",   "test_isaretli_hata",     None,        "biniş/saat", "263 bölge"),
    ("test",       "R2",              "test_R2",                None,        "birimsiz",   "263 bölge"),
    ("test",       "B1_MAE_fark_%",   "test_B1_MAE_fark_yuzde", None,        "%",          "263 bölge"),
]
for _, a6_r in a6_test_reg.iterrows():
    for a6_bol, a6_olc, a6_sut, a6_ss_sut, a6_birim, a6_kap in a6_reg_uzun_esleme:
        a6_uzun_satirlar.append({
            "gorev": "reg",
            "yontem_kodu": a6_r["yontem_kodu"],
            "yontem": a6_r["yontem"],
            "grup": a6_r["grup"],
            "deney_id": a6_r["deney_id"],
            "tau": np.nan,
            "bolum": a6_bol,
            "olcut": a6_olc,
            "deger": a6_r[a6_sut],
            "ss": np.nan if a6_ss_sut is None else a6_r[a6_ss_sut],
            "birim": a6_birim,
            "kapsam": a6_kap,
        })

a6_sin_uzun_esleme = [
    ("SON_egitim", "F2",         "SON_egitim_F2",      None,       "oran", "263 bölge"),
    ("CV_K1_K5",   "F2",         "CV_F2_ort",          "CV_F2_ss", "oran", "263 bölge"),
    ("R_R1_R3",    "F2",         "R_F2_ort",           "R_F2_ss",  "oran", "263 bölge"),
    ("test",       "F2",         "test_F2",            None,       "oran", "263 bölge"),
    ("test",       "duyarlilik", "test_duyarlilik",    None,       "oran", "263 bölge"),
    ("test",       "kesinlik",   "test_kesinlik",      None,       "oran", "263 bölge"),
    ("test",       "MCC",        "test_MCC",           None,       "oran", "263 bölge"),
    ("test",       "PR_AUC",     "test_PR_AUC_aktif",  None,       "oran", f"yalnız aktif ({a6_aktif_bolge_sayisi} bölge)"),
    ("test",       "ROC_AUC",    "test_ROC_AUC_aktif", None,       "oran", f"yalnız aktif ({a6_aktif_bolge_sayisi} bölge)"),
]
for _, a6_r in a6_test_sin.iterrows():
    for a6_bol, a6_olc, a6_sut, a6_ss_sut, a6_birim, a6_kap in a6_sin_uzun_esleme:
        a6_kap_son = (
            a6_r["kapsam_notu"] if a6_r["grup"] == "cv_deneme" else a6_kap
        )
        a6_uzun_satirlar.append({
            "gorev": "sin",
            "yontem_kodu": a6_r["yontem_kodu"],
            "yontem": a6_r["yontem"],
            "grup": a6_r["grup"],
            "deney_id": a6_r["deney_id"],
            "tau": a6_r["tau"],
            "bolum": a6_bol,
            "olcut": a6_olc,
            "deger": a6_r[a6_sut],
            "ss": np.nan if a6_ss_sut is None else a6_r[a6_ss_sut],
            "birim": a6_birim,
            "kapsam": a6_kap_son,
        })

a6_model_ozet_uzun = pd.DataFrame(a6_uzun_satirlar)

# 4) Değişmezlik son denetimi ve çıktı gösterimi
assert a6_ayar_izi_hesapla() == a6_ayar_izi, "6.4 sonrasında dondurulmuş ayar izi değişmiş (S6)."
assert json.dumps(CONFIG, sort_keys=True, default=str, ensure_ascii=False) == a6_config_izi, "CONFIG değişmiş."

print(
    f"✔ 6.4 sonuç tabloları hazır · ortak kapsam: {a6_bolge_sayisi} bölge "
    f"({a6_aktif_bolge_sayisi} aktif + {a6_dusuk_bolge_sayisi} düşük hacim) · "
    f"test satırı={len(a6_test)} · süre {time.perf_counter() - a6_t0:.1f} sn"
)
print("\n── A) Regresyon sonuç tablosu (birim: biniş/saat · test B1 fark < 0 → B1'den iyi) ──")
display(a6_test_reg_gorunum)

print(
    f"\n── B) Sınıflandırma sonuç tablosu (263 bölge ortak satırlar · "
    f"ROC-AUC ve AP YALNIZ aktif {a6_aktif_bolge_sayisi} bölgede; "
    f"düşük hacimli {a6_dusuk_bolge_sayisi} bölge olasılık-AUC hesabına dahil edilmedi) ──"
)
display(a6_test_sin_gorunum)

print("\n── C) Taban karşılaştırma otomatik notları (Yönerge s.29) ──")
if len(a6_taban_gecememe_df):
    for a6_not in a6_taban_gecememe_df["not"]:
        print(f"  UYARI · {a6_not}")
else:
    print("  Test haftasında değerlendirilen tüm modeller kendi zorunlu tabanlarını (B1 / kalıcılık) geçti.")

# v1.2 (A6-01): en güçlü tabanla kıyas (O2; Yönerge s.29) · D-26 hükmü B1'e bağlıdır, bu kıyas hükmü değiştirmez
a6_tab_sut = [c for c in a6_test.columns if c.startswith(("tah_B", "tah_MA"))]
a6_mod_sut = [c for c in a6_test.columns if c.startswith("tah_reg_")]
a6_mae_test = {c: float(REG_OLCUTLERI["MAE"](a6_test[a6_hedef], a6_test[c])) for c in a6_tab_sut + a6_mod_sut}
a6_en_guclu_taban = min(a6_tab_sut, key=a6_mae_test.get)
a6_gecemeyen = {c: round(a6_mae_test[c], 4) for c in a6_mod_sut if a6_mae_test[c] >= a6_mae_test[a6_en_guclu_taban]}
print(f"  En güçlü regresyon tabanı (test, {a6_bolge_sayisi} bölge): {a6_en_guclu_taban} MAE={a6_mae_test[a6_en_guclu_taban]:.4f} "
      f"(CV'de en güçlü taban: {a6_cv_taban_reg.loc[a6_cv_taban_reg['olcut'] == 'MAE'].set_index('yontem')['ort'].idxmin()}).")
print(f"  Bu tabanı geçemeyen modeller: {a6_gecemeyen or 'yok'} · nedeni raporda yazılır (Yönerge s.29); D-26 B1'e bağlı olduğu için hüküm değişmez.")
for c in a6_mod_sut:
    if c not in a6_gecemeyen:
        print(f"    {c}: MAE {a6_mae_test[c]:.4f} · en güçlü tabana göre %{100 * (a6_mae_test[c] / a6_mae_test[a6_en_guclu_taban] - 1):+.1f}")

# v1.2 (A6-12): test haftasının yoğun sınıf oranı (D-13: test oranı ayrıca raporlanır)
a6_akt_mask_64 = a6_test["aktif"].astype(bool)
print(f"  Test yoğun oranı: {a6_bolge_sayisi} bölge {a6_test[a6_sinif].mean():.4f} · aktif bölgeler "
      f"{a6_test.loc[a6_akt_mask_64, a6_sinif].mean():.4f} · SON eğitimi aktif {hazir_son['egitim_model'][a6_sinif].mean():.4f} (D-13)")
print(
    f"\nUzun biçimli özet (a6_model_ozet_uzun, P9 CSV dışa aktarımına hazır): shape={a6_model_ozet_uzun.shape}"
)


# %% [markdown]
# ## 6.5 · D-26 test başarı hükmü (Fatih Kaya)
#
# Bu hücre, proje başında dondurulmuş D-26 operasyonel başarı koşullarını (`CONFIG["basari_esikleri"]`) test haftasının ortak satırlarında (tüm ızgara bölgeleri, DÖ-1) değerlendirir; hiçbir model yeniden fit edilmez, karar eşiği (`τ`) ve sınıf sınırları Adım 5'te dondurulmuş hâliyle korunur (D-13, D-26, D-94; S6). **Eşik testte değiştirilmez.** Test haftasına bakılarak karar eşiğinin veya başarı sınırlarının gevşetilmesi iyimser yanlılık (optimistic bias) ve veri sızıntısı doğurur [H09-sunum · s.43–44].
#
# Birincil hüküm, test açılmadan önce seçilen `ADIM6_YEREL["birincil"]` (önerilen karar `D-150`, onaylandı) modelleri üzerinden verilir; açıklanabilir budanmış karar ağacı (`ADIM6_YEREL["aciklanabilir"]`) aynı üç koşulda yalnızca **betimsel karşılaştırma** olarak raporlanır ve birincil başarı hükmü yerine geçmez. **D-24 madde 15 sınırı:** bu üç koşul (`mae_orani_B1`, `duyarlilik_alt`, `f2_kalicilik_farki`) grubun önceden dondurduğu operasyonel varsayımlardır; farklı bir maliyet oranı veya farklı operasyonel eşikler başka bir “başarılı” hükmü üretebilir [O4; H09-sunum · s.8, s.54–55]. Gerçek çalıştırma sonrasında ölçülen birincil hüküm ve ölçüt değerleri `[SONUÇ]` çıktılarından rapora aktarılacaktır.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [6.5] D-26 test başarı hükmü (birincil model + ağaç betimsel karşılaştırma)
# Eşik, τ ve sınıf sınırı testte değiştirilmez (S6, D-26, D-94); yeniden fit YOK.
# ════════════════════════════════════════════════════════════════════════════
a6_t0 = time.perf_counter()

# 1) Test açılışı, P5 bağımlılıkları ve dondurulmuş ayar / sınır / CONFIG değişmezlik denetimleri
assert A6_TEST_ACILDI is True and ADIM5_TEST_AC is True, "Önce 6.3 ve 6.4 hücreleri çalışmalıdır (S6)."
assert all(
    a6_ad in globals() for a6_ad in ("a6_test", "a6_test_reg", "a6_test_sin", "a6_hazir_test")
), "6.3–6.4 çıktıları bellekte bulunamadı."
assert a6_ayar_izi_hesapla() == a6_ayar_izi, (
    "6.5 öncesinde dondurulmuş ayar izi (secilen_ayarlar / son_modeller / τ) değişmiş (S6, D-94)."
)
assert json.dumps(CONFIG, sort_keys=True, default=str, ensure_ascii=False) == a6_config_izi, (
    "6.5 öncesinde CONFIG değişmiş (D-95)."
)
assert np.allclose(
    a6_hazir_test["sinirlar"].sort_index().to_numpy(),
    hazir_son["sinirlar"].sort_index().to_numpy(),
    atol=CONFIG["denetim"]["tolerans"],
), "Test sınıf sınırları Adım 5 SON eğitim sınırlarından sapmış (S10, D-13)."

# 2) D-26 eşiklerinin CONFIG["basari_esikleri"] içinden salt-okunur okunması (elle sabit yazılmaz)
a6_esik_cfg = CONFIG["basari_esikleri"]
a6_mae_orani = float(a6_esik_cfg["mae_orani_B1"])              # 0,90 → test MAE ≤ 0,90 × B1 MAE (en az %10 iyileşme)
a6_mae_iyilesme_yuzde = 100.0 * (1.0 - a6_mae_orani)           # CONFIG'ten türetilen iyileşme yüzdesi
a6_duy_esik = float(a6_esik_cfg["duyarlilik_alt"])             # dondurulmuş τ'da asgari duyarlılık
a6_f2_fark = float(a6_esik_cfg["f2_kalicilik_farki"])          # kalıcılık F2'sine göre asgari artış
a6_kapsam_cfg = a6_esik_cfg["kapsam"]

assert 0.0 < a6_mae_orani < 1.0, f"mae_orani_B1 (0, 1) aralığında olmalıdır; okunan={a6_mae_orani}."
assert 0.0 < a6_duy_esik <= 1.0, f"duyarlilik_alt (0, 1] aralığında olmalıdır; okunan={a6_duy_esik}."
assert a6_f2_fark > 0.0, f"f2_kalicilik_farki pozitif olmalıdır; okunan={a6_f2_fark}."

# 3) Kapsam doğrulaması (263 bölge ortak test satırları; bölge sayısı CONFIG'ten)
a6_bolge_sayisi = len(izgara_bolgeleri())
if a6_kapsam_cfg == "izgaranin_tumu":
    assert a6_test[a6_bolge].nunique() == a6_bolge_sayisi, (
        f"D-26 kapsamı '{a6_kapsam_cfg}' ({a6_bolge_sayisi} bölge) ama a6_test'te "
        f"{a6_test[a6_bolge].nunique()} bölge var (DÖ-1)."
    )

# 4) P5 tablolarından taban değerlerini oku ve a6_test ile çapraz doğrula
a6_reg_idx = a6_test_reg.set_index("yontem_kodu")
a6_sin_idx = a6_test_sin.set_index("yontem_kodu")
a6_b1_mae = float(a6_reg_idx.loc["B1", "test_MAE"])
a6_kal_f2 = float(a6_sin_idx.loc["kalicilik", "test_F2"])

assert np.isclose(
    a6_b1_mae,
    float(REG_OLCUTLERI["MAE"](a6_test[a6_hedef], a6_test["tah_B1"])),
    atol=CONFIG["denetim"]["tolerans"],
), "a6_test_reg B1 MAE'si a6_test ile uyuşmuyor."
assert np.isclose(
    a6_kal_f2,
    float(SIN_OLCUTLERI["F2"](a6_test[a6_sinif], a6_test["kalicilik"])),
    atol=CONFIG["denetim"]["tolerans"],
), "a6_test_sin kalıcılık F2'si a6_test ile uyuşmuyor."


def a6_d26_degerlendir(reg_tur, sin_tur, rol_etiketi):
    """D-26'nın üç dondurulmuş test koşulunu verilen (regresyon, sınıflandırma) çifti için değerlendirir.
    Eşik, τ ve sınıf sınırları değiştirilmez; tüm değerler P5 tablolarından okunup a6_test ile doğrulanır."""
    reg_kod = f"tah_reg_{reg_tur}_ana"
    sin_kod = f"etk_sin_{sin_tur}"
    son_sin_anahtar = f"sin_{sin_tur}"
    assert reg_kod in a6_reg_idx.index and sin_kod in a6_sin_idx.index, (
        f"P5 tablolarında beklenen yöntem bulunamadı: {reg_kod}, {sin_kod}."
    )

    # Dondurulmuş τ eşleşmesi (Adım 5 son_modeller == P5 tablosu; testte değişmedi)
    tau_donmus = float(son_modeller[son_sin_anahtar]["tau"])       # uydur: K1–K5 doğrulama (dondurulmuş) | uygula: test haftası
    assert np.isclose(tau_donmus, float(a6_sin_idx.loc[sin_kod, "tau"]), atol=CONFIG["denetim"]["tolerans"]), (
        f"{sin_kod}: τ değeri Adım 5 son_modeller ile uyuşmuyor (D-102)."
    )

    test_mae = float(a6_reg_idx.loc[reg_kod, "test_MAE"])
    test_duy = float(a6_sin_idx.loc[sin_kod, "test_duyarlilik"])
    test_f2 = float(a6_sin_idx.loc[sin_kod, "test_F2"])

    # a6_test ortak satırlarıyla doğrudan doğrulama (263 bölge)
    tol = CONFIG["denetim"]["tolerans"]
    assert np.isclose(test_mae, float(REG_OLCUTLERI["MAE"](a6_test[a6_hedef], a6_test[reg_kod])), atol=tol)
    assert np.isclose(test_duy, float(SIN_OLCUTLERI["duyarlilik"](a6_test[a6_sinif], a6_test[sin_kod])), atol=tol)
    assert np.isclose(test_f2, float(SIN_OLCUTLERI["F2"](a6_test[a6_sinif], a6_test[sin_kod])), atol=tol)

    # Üç D-26 koşulunun eşik ve sonuç hesabı
    mae_ust_esik = a6_mae_orani * a6_b1_mae                        # CONFIG: test MAE ≤ mae_orani_B1 × B1_MAE (0,90 × B1)
    f2_alt_esik = a6_kal_f2 + a6_f2_fark                           # CONFIG: test F2 ≥ kalicilik_F2 + f2_kalicilik_farki

    k1_gecti = bool(test_mae <= mae_ust_esik)
    k2_gecti = bool(test_duy >= a6_duy_esik)
    k3_gecti = bool(test_f2 >= f2_alt_esik)

    detay = pd.DataFrame([
        {
            "rol": rol_etiketi,
            "model_kodu": reg_kod,
            "tau": np.nan,
            "ölçüt": f"1) Test MAE (en az %{a6_mae_iyilesme_yuzde:.0f} B1 iyileşmesi, biniş/saat)",
            "esik_sayisal": mae_ust_esik,
            "eşik": f"≤ {mae_ust_esik:.4f} ({a6_mae_orani:.2f} × B1={a6_b1_mae:.4f})",
            "deger_sayisal": test_mae,
            "değer": f"{test_mae:.4f}",
            "gecti": k1_gecti,
            "sonuç": "GEÇTİ" if k1_gecti else "GEÇMEDİ",
        },
        {
            "rol": rol_etiketi,
            "model_kodu": sin_kod,
            "tau": tau_donmus,
            "ölçüt": f"2) Test duyarlılığı (dondurulmuş τ = {tau_donmus:.2f})",
            "esik_sayisal": a6_duy_esik,
            "eşik": f"≥ {a6_duy_esik:.2f}",
            "deger_sayisal": test_duy,
            "değer": f"{test_duy:.4f}",
            "gecti": k2_gecti,
            "sonuç": "GEÇTİ" if k2_gecti else "GEÇMEDİ",
        },
        {
            "rol": rol_etiketi,
            "model_kodu": sin_kod,
            "tau": tau_donmus,
            "ölçüt": f"3) Test F2 (kalıcılıktan en az +{a6_f2_fark:.2f}, τ = {tau_donmus:.2f})",
            "esik_sayisal": f2_alt_esik,
            "eşik": f"≥ {f2_alt_esik:.4f} (kalıcılık={a6_kal_f2:.4f} + {a6_f2_fark:.2f})",
            "deger_sayisal": test_f2,
            "değer": f"{test_f2:.4f}",
            "gecti": k3_gecti,
            "sonuç": "GEÇTİ" if k3_gecti else "GEÇMEDİ",
        },
    ])
    gorunum = detay[["ölçüt", "eşik", "değer", "sonuç"]].copy()
    return gorunum, detay


# 5) Birincil model hükmü (ADIM6_YEREL["birincil"] · D-150) ve ağaç betimsel karşılaştırması
a6_basari_hukmu, a6_basari_hukmu_detay = a6_d26_degerlendir(
    ADIM6_YEREL["birincil"]["reg"],
    ADIM6_YEREL["birincil"]["sin"],
    rol_etiketi="birincil hüküm (D-150)",
)
a6_basari_agac_karsilastirma, a6_basari_agac_detay = a6_d26_degerlendir(
    ADIM6_YEREL["aciklanabilir"]["reg"],
    ADIM6_YEREL["aciklanabilir"]["sin"],
    rol_etiketi="betimsel karşılaştırma; birincil başarı hükmü değildir",
)
a6_basari_hukmu_tum = pd.concat(
    [a6_basari_hukmu_detay, a6_basari_agac_detay], ignore_index=True
)


# 6) Makine tarafından üretilen hüküm cümlesi (gerçek test sonuçlarına göre dinamik)
def a6_hukum_cumlesi_uret(detay_df, reg_tur, sin_tur):
    toplam = len(detay_df)
    gecen = int(detay_df["gecti"].sum())
    kalanlar = detay_df.loc[~detay_df["gecti"], "ölçüt"].tolist()
    tau_s = float(detay_df["tau"].dropna().iloc[0])
    if gecen == toplam:
        durum = "BAŞARILI (tüm D-26 koşulları sağlandı)"
        ek = ""
    elif gecen == 0:
        durum = "BAŞARISIZ (hiçbir D-26 koşulu sağlanmadı)"
        ek = f" · geçmeyen ölçütler: {'; '.join(kalanlar)}"
    else:
        durum = "KISMİ BAŞARI (koşulların tamamı sağlanmadı)"
        ek = f" · geçmeyen ölçütler: {'; '.join(kalanlar)}"
    return (
        f"D-26 test başarı hükmü (birincil modeller: reg_{reg_tur} ve sin_{sin_tur} [D-150, onaylandı]; "
        f"kapsam: {a6_bolge_sayisi} bölge ortak test satırları; dondurulmuş τ = {tau_s:.2f}): "
        f"{gecen}/{toplam} koşul GEÇTİ → {durum}{ek}. "
        f"Eşik, τ ve sınıf sınırları testte değiştirilmedi (S6, D-24 m.15)."
    )


a6_hukum_cumlesi = a6_hukum_cumlesi_uret(
    a6_basari_hukmu_detay,
    ADIM6_YEREL["birincil"]["reg"],
    ADIM6_YEREL["birincil"]["sin"],
)
a6_agac_gecen = int(a6_basari_agac_detay["gecti"].sum())
a6_agac_karsilastirma_notu = (
    f"Betimsel karşılaştırma (birincil başarı hükmü değildir) · açıklanabilir ağaçlar "
    f"(reg_{ADIM6_YEREL['aciklanabilir']['reg']} ve sin_{ADIM6_YEREL['aciklanabilir']['sin']}, "
    f"dondurulmuş τ = {float(a6_basari_agac_detay['tau'].dropna().iloc[0]):.2f}): "
    f"{a6_agac_gecen}/{len(a6_basari_agac_detay)} koşul GEÇTİ."
)

# v1.2 · kapsam: 263 bölge × 168 test saati, tekil anahtar (DÖ-1)
assert len(a6_test) == a6_bolge_sayisi * len(pd.date_range(*CONFIG["bolme"]["test"], freq="h")), "Test kapsamı 263 × 168 değil."
assert not a6_test.duplicated([a6_bolge, a6_zaman]).any(), "Test satırlarında yinelenen bölge × saat var."
# v1.2 · D-26'nın bağımsız yeniden hesabı (eşikler CONFIG'ten; mae_orani_B1 bir üst sınır çarpanıdır)
a6_y_65 = a6_test[a6_hedef]
a6_s_65 = a6_test[a6_sinif].astype(int)
a6_bir_r_sut = f"tah_reg_{ADIM6_YEREL['birincil']['reg']}_ana"
a6_bir_s_sut = f"etk_sin_{ADIM6_YEREL['birincil']['sin']}"
a6_kosul_65 = (
    REG_OLCUTLERI["MAE"](a6_y_65, a6_test[a6_bir_r_sut]) <= CONFIG["basari_esikleri"]["mae_orani_B1"] * REG_OLCUTLERI["MAE"](a6_y_65, a6_test["tah_B1"]),
    SIN_OLCUTLERI["duyarlilik"](a6_s_65, a6_test[a6_bir_s_sut].astype(int)) >= CONFIG["basari_esikleri"]["duyarlilik_alt"],
    SIN_OLCUTLERI["F2"](a6_s_65, a6_test[a6_bir_s_sut].astype(int))
    >= SIN_OLCUTLERI["F2"](a6_s_65, a6_test["kalicilik"].astype(int)) + CONFIG["basari_esikleri"]["f2_kalicilik_farki"],
)
assert ("BAŞARILI" in a6_hukum_cumlesi) == all(a6_kosul_65), "Hüküm cümlesi bağımsız D-26 hesabıyla uyuşmuyor."
assert int(a6_basari_hukmu_detay["gecti"].sum()) == sum(a6_kosul_65), "Koşul sayısı bağımsız hesapla uyuşmuyor (D-26)."

# 7) Değişmezlik son denetimi
assert a6_ayar_izi_hesapla() == a6_ayar_izi, "6.5 sonrasında dondurulmuş ayar izi değişmiş (S6)."
assert json.dumps(CONFIG, sort_keys=True, default=str, ensure_ascii=False) == a6_config_izi, "CONFIG değişmiş."

print(f"── D-26 Birincil Başarı Tablosu (reg_{ADIM6_YEREL['birincil']['reg']} & sin_{ADIM6_YEREL['birincil']['sin']} · {a6_bolge_sayisi} bölge) ──")
display(a6_basari_hukmu)
print(f"\nHÜKÜM: {a6_hukum_cumlesi}")

print(
    f"\n── Açıklanabilir Ağaç (reg_{ADIM6_YEREL['aciklanabilir']['reg']} & sin_{ADIM6_YEREL['aciklanabilir']['sin']}) · "
    f"betimsel karşılaştırma; birincil başarı hükmü değildir ──"
)
display(a6_basari_agac_karsilastirma)
print(f"NOT: {a6_agac_karsilastirma_notu}")
print(f"\n✔ 6.5 tamamlandı · süre {time.perf_counter() - a6_t0:.2f} sn")


# %% [markdown]
# ## 6.6 · Sınıflandırma değerlendirmesi: karışıklık matrisleri, ROC ve PR eğrileri (D-15, Y3 m.6)
#
# Bu hücre, test haftasında (25–31 Ocak) hiçbir yeni model eğitmeden ve karar eşiğini (decision threshold, τ) değiştirmeden sınıflandırma performansını iki katmanda inceler (D-13, D-15, S6; Yönerge · s.5). İlk olarak tüm ızgara bölgelerinin ortak test satırlarında (DÖ-1) sınıflandırma ağacı, sınıflandırma ormanı ve kalıcılık tabanı için sayısal karışıklık matrisleri (confusion matrix; satır gerçek, sütun tahmin; scikit-learn düzeninde sol üst DN [H09-sunum · s.7, s.56]) üretilir. Ardından ROC (alıcı işletim karakteristiği) ve PR (kesinlik–duyarlılık) eğrileri ile ROC-AUC ve ortalama kesinlik (average precision, AP) skorları **yalnız aktif bölgelerin test satırlarında** çizilir; düşük hacimli bölgelerde sınıflandırıcı olasılığı üretilmediği için bu bölgeler eğri ve alan hesaplarına dahil edilmez. Her iki eğride de Adım 5'te dondurulmuş τ değerinin aktif bölgelerdeki işletim noktası (duyarlılık, YP oranı ve kesinlik) işaretlenir; yeni bir eşik seçilmez [H09-sunum · s.22–29, s.43–44].

# %%
# ════════════════════════════════════════════════════════════════════════════
# [6.6] Sınıflandırma değerlendirmesi: karışıklık matrisleri (tüm ızgara) +
#       ROC ve PR eğrileri (yalnız aktif bölgeler; dondurulmuş τ işaretli)
# Yeni model eğitimi, rastgele bölme ve testte eşik seçimi YOK (S6, D-15).
# ════════════════════════════════════════════════════════════════════════════
import operator as a6_op_66

a6_t0 = time.perf_counter()

# 1) Test açılışı, bağımlılık ve dondurulmuş iz kontrolleri (S6, D-94)
assert A6_TEST_ACILDI is True and ADIM5_TEST_AC is True, "Önce 6.3–6.5 hücreleri çalışmalıdır (S6)."
assert all(
    a6_ad in globals() for a6_ad in ("a6_test", "a6_test_sin", "deney_gunlugu_df")
), "6.3–6.4 çıktıları veya deney_gunlugu_df bellekte bulunamadı."
assert a6_ayar_izi_hesapla() == a6_ayar_izi, "6.6 öncesinde dondurulmuş ayar izi değişmiş (S6)."
assert json.dumps(CONFIG, sort_keys=True, default=str, ensure_ascii=False) == a6_config_izi, "CONFIG değişmiş."

# 2) Dinamik kapsam sayıları ve dondurulmuş eşik yönü (elle sabit yazılmaz)
a6_tum_bolge_n = int(a6_test[a6_bolge].nunique())
a6_aktif_mask_66 = (a6_test["aktif"] == 1).to_numpy()
a6_aktif_bolge_n = int(a6_test.loc[a6_aktif_mask_66, a6_bolge].nunique())
a6_dusuk_bolge_n = int(a6_test.loc[~a6_aktif_mask_66, a6_bolge].nunique())
assert a6_tum_bolge_n == len(izgara_bolgeleri()) and (a6_aktif_bolge_n + a6_dusuk_bolge_n == a6_tum_bolge_n)

a6_esik_yonu = ADIM5_YEREL["esik_karsilastirma"]
a6_esik_fn = {">": a6_op_66.gt, ">=": a6_op_66.ge}[a6_esik_yonu]

# ════════════════════════════════════════════════════════════════════════════
# A) SAYISAL KARIŞIKLIK MATRİSLERİ (tüm ortak test satırları · tüm ızgara)
#    scikit-learn düzeni: labels=[0, 1] → [[DN, YP], [YN, DP]] (H09 s.7, s.56)
# ════════════════════════════════════════════════════════════════════════════
a6_y_test_tum = a6_test[a6_sinif].to_numpy(dtype=int)
a6_cm_hedefler = [
    (
        "sin_agac",
        "Sınıflandırma ağacı",
        "etk_sin_agac",
        float(son_modeller["sin_agac"]["tau"]),
    ),
    (
        "sin_orman",
        "Sınıflandırma ormanı",
        "etk_sin_orman",
        float(son_modeller["sin_orman"]["tau"]),
    ),
    (
        "kalicilik",
        "Kalıcılık tabanı",
        "kalicilik",
        np.nan,
    ),
]

a6_cm_sozluk = {}
a6_cm_ozet_satirlar = []
for a6_kod, a6_ad, a6_etk_sut, a6_tau in a6_cm_hedefler:
    a6_tah_etk = a6_test[a6_etk_sut].to_numpy(dtype=int)
    a6_cm = confusion_matrix(a6_y_test_tum, a6_tah_etk, labels=[0, 1])   # uygula: test (dondurulmuş etiketler)
    a6_dn, a6_yp, a6_yn, a6_dp = (int(a6_v) for a6_v in a6_cm.ravel())
    assert a6_dn + a6_yp + a6_yn + a6_dp == len(a6_test), f"{a6_kod}: karışıklık matrisi toplamı test satır sayısına eşit değil."

    a6_cm_df = pd.DataFrame(
        a6_cm,
        index=["Gerçek 0 (yoğun değil)", "Gerçek 1 (yoğun)"],
        columns=["Tahmin 0 (yoğun değil)", "Tahmin 1 (yoğun)"],
    )
    a6_cm_sozluk[a6_kod] = a6_cm_df

    a6_duy = a6_dp / (a6_dp + a6_yn) if (a6_dp + a6_yn) > 0 else np.nan
    a6_sec = a6_dn / (a6_dn + a6_yp) if (a6_dn + a6_yp) > 0 else np.nan
    a6_kes = a6_dp / (a6_dp + a6_yp) if (a6_dp + a6_yp) > 0 else np.nan
    a6_f2 = float(fbeta_score(a6_y_test_tum, a6_tah_etk, beta=CONFIG["siniflandirma"]["f_beta"], zero_division=0))
    a6_mcc = float(matthews_corrcoef(a6_y_test_tum, a6_tah_etk))

    a6_cm_ozet_satirlar.append({
        "yontem": a6_ad,
        "tau": a6_tau,
        "kapsam_bolge": a6_tum_bolge_n,
        "satir_sayisi": len(a6_test),
        "DN (TN)": a6_dn,
        "YP (FP)": a6_yp,
        "YN (FN)": a6_yn,
        "DP (TP)": a6_dp,
        "duyarlilik": a6_duy,
        "secicilik": a6_sec,
        "kesinlik": a6_kes,
        "F2": a6_f2,
        "MCC": a6_mcc,
    })

a6_karisiklik_ozet = pd.DataFrame(a6_cm_ozet_satirlar)
print(
    f"── Karışıklık matrisleri özeti · tüm ızgara ({a6_tum_bolge_n} bölge, "
    f"{len(a6_test)} ortak test satırı; sol üst DN) ──"
)
display(a6_karisiklik_ozet.round(4))
for a6_kod, a6_ad, _, a6_tau in a6_cm_hedefler:
    a6_tau_etiket = f" · dondurulmuş τ = {a6_tau:.2f}" if pd.notna(a6_tau) else " · eşiksiz taban"
    print(f"\n[{a6_ad}{a6_tau_etiket}]")
    display(a6_cm_sozluk[a6_kod])

# Karışıklık matrisleri ısı haritası (rapor görseli)
os.makedirs(CONFIG["veri"]["figur_klasoru"], exist_ok=True)
a6_fig_cm, a6_eksen_cm = plt.subplots(
    1,
    len(a6_cm_hedefler),
    figsize=(ADIM6_YEREL["grafik"]["boyut_cift"][0], ADIM6_YEREL["grafik"]["boyut_cift"][1]),
    dpi=ADIM6_YEREL["grafik"]["dpi"],
)
a6_hucre_kod = np.array([["DN", "YP"], ["YN", "DP"]])
for a6_ax, (a6_kod, a6_ad, _, a6_tau) in zip(a6_eksen_cm, a6_cm_hedefler):
    a6_mat = a6_cm_sozluk[a6_kod].to_numpy()
    a6_ax.imshow(a6_mat, cmap="Blues")
    a6_orta = a6_mat.max() / 2.0 if a6_mat.max() > 0 else 0.0
    for a6_i in range(2):
        for a6_j in range(2):
            a6_renk = "white" if a6_mat[a6_i, a6_j] > a6_orta else "black"
            a6_ax.text(
                a6_j,
                a6_i,
                f"{a6_hucre_kod[a6_i, a6_j]}\n{a6_mat[a6_i, a6_j]:,}",
                ha="center",
                va="center",
                color=a6_renk,
                fontsize=ADIM6_YEREL["grafik"]["yazi_boyutu"],
            )
    a6_tau_baslik = f" (τ={a6_tau:.2f})" if pd.notna(a6_tau) else ""
    a6_ax.set_title(f"{a6_ad}{a6_tau_baslik}", fontsize=ADIM6_YEREL["grafik"]["yazi_boyutu"])
    a6_ax.set_xticks([0, 1])
    a6_ax.set_yticks([0, 1])
    a6_ax.set_xticklabels(["Tahmin 0", "Tahmin 1"])
    a6_ax.set_yticklabels(["Gerçek 0", "Gerçek 1"])
a6_fig_cm.suptitle(
    f"Test Haftası Karışıklık Matrisleri · Tüm Izgara ({a6_tum_bolge_n} Bölge, {len(a6_test):,} Satır · Sol Üst DN)",
    fontsize=ADIM6_YEREL["grafik"]["yazi_boyutu"] + 1,
)
a6_fig_cm.tight_layout()
a6_cm_yol = os.path.join(CONFIG["veri"]["figur_klasoru"], ADIM6_YEREL["figur_dosyalari"]["karisiklik_matrisi"])
a6_fig_cm.savefig(a6_cm_yol, bbox_inches="tight", dpi=ADIM6_YEREL["grafik"]["dpi"])
plt.show()

# ════════════════════════════════════════════════════════════════════════════
# B) ROC VE PR EĞRİLERİ · YALNIZ AKTİF BÖLGELERİN TEST SATIRLARI
#    Düşük hacimli bölgelerde model olasılığı yoktur (NaN); eğri/AUC/AP'ye girmez.
# ════════════════════════════════════════════════════════════════════════════
a6_y_test_aktif = a6_test.loc[a6_aktif_mask_66, a6_sinif].to_numpy(dtype=int)
a6_aktif_satir_n = len(a6_y_test_aktif)
a6_aktif_siniflar = np.unique(a6_y_test_aktif)
a6_iki_sinif_var = len(a6_aktif_siniflar) >= 2
a6_pozitif_oran_aktif = float(a6_y_test_aktif.mean())

if not a6_iki_sinif_var:
    print(
        f"UYARI: Aktif bölgelerin test hedefinde yalnız tek sınıf ({a6_aktif_siniflar.tolist()}) bulunuyor. "
        f"ROC eğrisi ve ROC-AUC hesaplanamaz; yapay değer üretilmeyecektir."
    )

# Adım 5 deney_gunlugu_df şemasında CV AP ortalaması denetimi (varsa oku, yoksa üretme → 'doğrulanamadı')
a6_gunluk_ap_sutun = [a6_c for a6_c in deney_gunlugu_df.columns if "ap" in a6_c.lower()]
a6_gunluk_ap_satir = deney_gunlugu_df[deney_gunlugu_df["olcut"].astype(str).str.upper() == "AP"]


def a6_cv_ap_gunlukten_oku(deney_id):
    """deney_gunlugu_df içinde CV AP ortalaması kayıtlıysa okur; yoksa üretmez, 'doğrulanamadı' döner."""
    if a6_gunluk_ap_sutun:
        sat = deney_gunlugu_df.loc[deney_gunlugu_df["deney_id"] == deney_id, a6_gunluk_ap_sutun[0]]
        if len(sat) and pd.notna(sat.iloc[0]):
            return float(sat.iloc[0]), f"deney_gunlugu_df['{a6_gunluk_ap_sutun[0]}']"
    if len(a6_gunluk_ap_satir):
        sat = a6_gunluk_ap_satir.loc[a6_gunluk_ap_satir["deney_id"] == deney_id, "ort"]
        if len(sat) and pd.notna(sat.iloc[0]):
            return float(sat.iloc[0]), "deney_gunlugu_df[olcut=='AP']['ort']"
    # v1.1: Adım 5'in aday tabloları her adayın K1–K5 AP ortalamasını tutar (yalnız aktif bölgeler; testle aynı kapsam)
    for tablo_ad in ("sin_agac_adaylari", "sin_orman_adaylari"):
        tablo = globals().get(tablo_ad)
        if tablo is not None and "AP_ort" in tablo.columns:
            sat = tablo.loc[tablo["deney_id"] == deney_id, "AP_ort"]
            if len(sat) and pd.notna(sat.iloc[0]):
                return float(sat.iloc[0]), f"{tablo_ad}['AP_ort'] (K1–K5 ortalaması, yalnız aktif bölgeler)"
    return None, "doğrulanamadı (deney_gunlugu_df şemasında CV AP alanı/satırı yok; yalnızca F2 kayıtlı)"


a6_egri_modeller = [
    ("sin_agac",  "Sınıflandırma ağacı",  "olas_sin_agac",  "etk_sin_agac",  "tab:blue",   "o"),
    ("sin_orman", "Sınıflandırma ormanı", "olas_sin_orman", "etk_sin_orman", "tab:orange", "s"),
]

a6_roc_pr_ozet_satirlar = []
a6_egri_verisi = {}

for a6_anahtar, a6_etiket, a6_olas_sut, a6_etk_sut, a6_renk, a6_isaret in a6_egri_modeller:
    a6_kisa = a6_anahtar[4:]
    a6_deney_id = secilen_ayarlar["siniflandirma"][a6_kisa]["deney_id"]
    a6_tau = float(son_modeller[a6_anahtar]["tau"])   # uydur: K1–K5 doğrulama (dondurulmuş) | uygula: test haftası

    # Düşük hacimli satırların olasılığının boş (NaN) ve aktif satırların dolu olduğu doğrulanır
    assert a6_test.loc[a6_aktif_mask_66, a6_olas_sut].notna().all(), f"{a6_olas_sut}: aktif satırlarda eksik olasılık var."
    assert a6_test.loc[~a6_aktif_mask_66, a6_olas_sut].isna().all(), f"{a6_olas_sut}: düşük hacimli satırlar NaN olmalıdır."

    a6_p_aktif = a6_test.loc[a6_aktif_mask_66, a6_olas_sut].to_numpy(dtype=float)   # ONAYLANDI 11 Aralık: D-152 (ROC/PR yalnız aktif)

    # Dondurulmuş τ işletim noktası: doğrudan aktif olasılıklara (p_aktif >= tau) uygulanarak üretilir;
    # a6_test[etk_sut] aktif dilimiyle birebir özdeş olduğu assert edilir (yeni τ seçilmez).
    a6_etk_aktif_tau = a6_esik_fn(a6_p_aktif, a6_tau).astype(int)
    assert np.array_equal(
        a6_etk_aktif_tau,
        a6_test.loc[a6_aktif_mask_66, a6_etk_sut].to_numpy(dtype=int),
    ), f"{a6_anahtar}: aktif satırlarda (olasılık {a6_esik_yonu} τ) sonucu a6_test['{a6_etk_sut}'] ile uyuşmuyor."

    a6_dn_a, a6_yp_a, a6_yn_a, a6_dp_a = (
        int(a6_v) for a6_v in confusion_matrix(a6_y_test_aktif, a6_etk_aktif_tau, labels=[0, 1]).ravel()
    )
    a6_tpr_tau = a6_dp_a / (a6_dp_a + a6_yn_a) if (a6_dp_a + a6_yn_a) > 0 else np.nan   # ROC y-ekseni & PR x-ekseni
    a6_fpr_tau = a6_yp_a / (a6_yp_a + a6_dn_a) if (a6_yp_a + a6_dn_a) > 0 else np.nan   # ROC x-ekseni
    a6_kes_tau = a6_dp_a / (a6_dp_a + a6_yp_a) if (a6_dp_a + a6_yp_a) > 0 else np.nan   # PR y-ekseni

    # ROC eğrisi ve ROC-AUC (yalnız aktif bölgelerde her iki sınıf da mevcutsa)
    if a6_iki_sinif_var:
        a6_fpr, a6_tpr, a6_roc_esikler = roc_curve(a6_y_test_aktif, a6_p_aktif)
        a6_roc_auc = float(roc_auc_score(a6_y_test_aktif, a6_p_aktif))
    else:
        a6_fpr, a6_tpr, a6_roc_esikler, a6_roc_auc = None, None, None, np.nan

    # PR eğrisi ve AP (pozitif sınıf varsa hesaplanır; yoksa yapay değer üretilmez)
    if int((a6_y_test_aktif == 1).sum()) > 0:
        a6_pr_kes, a6_pr_duy, a6_pr_esikler = precision_recall_curve(a6_y_test_aktif, a6_p_aktif)
        a6_test_ap = float(average_precision_score(a6_y_test_aktif, a6_p_aktif))
    else:
        print(f"UYARI: {a6_etiket} için aktif test satırlarında pozitif (yogun=1) gözlem yok; AP hesaplanamadı.")
        a6_pr_kes, a6_pr_duy, a6_pr_esikler, a6_test_ap = None, None, None, np.nan

    a6_cv_ap_deger, a6_cv_ap_not = a6_cv_ap_gunlukten_oku(a6_deney_id)

    a6_egri_verisi[a6_anahtar] = {
        "etiket": a6_etiket,
        "renk": a6_renk,
        "isaret": a6_isaret,
        "tau": a6_tau,
        "fpr": a6_fpr,
        "tpr": a6_tpr,
        "roc_auc": a6_roc_auc,
        "pr_kes": a6_pr_kes,
        "pr_duy": a6_pr_duy,
        "test_ap": a6_test_ap,
        "fpr_tau": a6_fpr_tau,
        "tpr_tau": a6_tpr_tau,
        "kes_tau": a6_kes_tau,
    }
    a6_roc_pr_ozet_satirlar.append({
        "model": a6_etiket,
        "deney_id": a6_deney_id,
        "kapsam": f"yalnız aktif ({a6_aktif_bolge_n} bölge, {a6_aktif_satir_n} satır)",
        "skor_sutunu": a6_olas_sut,
        "dondurulmus_tau": a6_tau,
        "esik_kurali": f"{a6_olas_sut} {a6_esik_yonu} {a6_tau:.2f}",
        "aktif_FPR_tau": a6_fpr_tau,
        "aktif_duyarlilik_tau": a6_tpr_tau,
        "aktif_kesinlik_tau": a6_kes_tau,
        "test_ROC_AUC_aktif": a6_roc_auc,
        "test_AP_aktif": a6_test_ap,
        "CV_AP_deney_gunlugu": a6_cv_ap_deger if a6_cv_ap_deger is not None else "doğrulanamadı",
        "CV_AP_kaynak_notu": a6_cv_ap_not,
    })

a6_roc_pr_ozet = pd.DataFrame(a6_roc_pr_ozet_satirlar)
print(
    f"\n── ROC-AUC, Average Precision (AP) ve dondurulmuş τ işletim noktaları · "
    f"YALNIZ AKTİF {a6_aktif_bolge_n} bölge ({a6_aktif_satir_n:,} test satırı) ──"
)
display(a6_roc_pr_ozet.round(4))

# ROC ve PR eğrilerinin yan yana çizimi
a6_fig_rp, (a6_ax_roc, a6_ax_pr) = plt.subplots(
    1,
    2,
    figsize=ADIM6_YEREL["grafik"]["boyut_cift"],
    dpi=ADIM6_YEREL["grafik"]["dpi"],
)

# Sol panel: ROC eğrisi
if a6_iki_sinif_var:
    a6_ax_roc.plot([0, 1], [0, 1], linestyle="--", color="grey", linewidth=1, label="Rastgele (AUC = 0.500)")
    for a6_v in a6_egri_verisi.values():
        a6_ax_roc.plot(
            a6_v["fpr"],
            a6_v["tpr"],
            color=a6_v["renk"],
            linewidth=2,
            label=f"{a6_v['etiket']} (AUC = {a6_v['roc_auc']:.4f})",
        )
        a6_ax_roc.scatter(
            [a6_v["fpr_tau"]],
            [a6_v["tpr_tau"]],
            color=a6_v["renk"],
            edgecolors="black",
            marker=a6_v["isaret"],
            s=75,
            zorder=5,
            label=f"  dondurulmuş τ = {a6_v['tau']:.2f} (YP={a6_v['fpr_tau']:.3f}, Duy={a6_v['tpr_tau']:.3f})",
        )
else:
    a6_ax_roc.text(
        0.5, 0.5,
        "Aktif test hedefinde tek sınıf var:\nROC eğrisi ve ROC-AUC hesaplanamadı.",
        ha="center", va="center", transform=a6_ax_roc.transAxes,
    )
a6_ax_roc.set_title(
    f"Test ROC Eğrisi · Yalnız Aktif Bölgeler ({a6_aktif_bolge_n} Bölge)",
    fontsize=ADIM6_YEREL["grafik"]["yazi_boyutu"],
)
a6_ax_roc.set_xlabel("Yanlış Pozitif Oranı (FPR)")
a6_ax_roc.set_ylabel("Duyarlılık (TPR / Recall)")
a6_ax_roc.set_xlim(-0.02, 1.02)
a6_ax_roc.set_ylim(-0.02, 1.02)
a6_ax_roc.grid(alpha=0.3)
if a6_iki_sinif_var:
    a6_ax_roc.legend(loc="lower right", fontsize=8)

# Sağ panel: PR eğrisi
if int((a6_y_test_aktif == 1).sum()) > 0:
    a6_ax_pr.axhline(
        a6_pozitif_oran_aktif,
        linestyle="--",
        color="grey",
        linewidth=1,
        label=f"Aktif yoğun oranı (rastgele AP = {a6_pozitif_oran_aktif:.4f})",
    )
    for a6_v in a6_egri_verisi.values():
        a6_ax_pr.plot(
            a6_v["pr_duy"],
            a6_v["pr_kes"],
            color=a6_v["renk"],
            linewidth=2,
            label=f"{a6_v['etiket']} (AP = {a6_v['test_ap']:.4f})",
        )
        a6_ax_pr.scatter(
            [a6_v["tpr_tau"]],
            [a6_v["kes_tau"]],
            color=a6_v["renk"],
            edgecolors="black",
            marker=a6_v["isaret"],
            s=75,
            zorder=5,
            label=f"  dondurulmuş τ = {a6_v['tau']:.2f} (Duy={a6_v['tpr_tau']:.3f}, Kes={a6_v['kes_tau']:.3f})",
        )
else:
    a6_ax_pr.text(
        0.5, 0.5,
        "Aktif test hedefinde pozitif sınıf yok:\nPR eğrisi ve AP hesaplanamadı.",
        ha="center", va="center", transform=a6_ax_pr.transAxes,
    )
a6_ax_pr.set_title(
    f"Test PR Eğrisi · Yalnız Aktif Bölgeler ({a6_aktif_bolge_n} Bölge)",
    fontsize=ADIM6_YEREL["grafik"]["yazi_boyutu"],
)
a6_ax_pr.set_xlabel("Duyarlılık (Recall)")
a6_ax_pr.set_ylabel("Kesinlik (Precision)")
a6_ax_pr.set_xlim(-0.02, 1.02)
a6_ax_pr.set_ylim(-0.02, 1.02)
a6_ax_pr.grid(alpha=0.3)
if int((a6_y_test_aktif == 1).sum()) > 0:
    a6_ax_pr.legend(loc="upper right", fontsize=8)

a6_fig_rp.suptitle(
    f"Test Haftası ROC ve PR Eğrileri · Yalnız Aktif {a6_aktif_bolge_n} Bölge ({a6_aktif_satir_n:,} Satır) · Dondurulmuş τ İşaretli",
    fontsize=ADIM6_YEREL["grafik"]["yazi_boyutu"] + 1,
)
a6_fig_rp.text(
    0.5,
    -0.04,
    f"Kapsam notu: Düşük hacimli {a6_dusuk_bolge_n} bölgede sınıflandırıcı olasılığı üretilmediğinden (NaN) "
    f"ROC/PR eğrilerine ve AUC/AP hesaplarına dahil edilmemiştir. İşaretli noktalar Adım 5'te dondurulmuş τ "
    f"değerinin ({a6_esik_yonu} τ) aktif test satırlarındaki işletim noktasıdır; testte yeni eşik seçilmemiştir.",
    ha="center",
    va="top",
    fontsize=8,
)
a6_fig_rp.tight_layout()
a6_rp_yol = os.path.join(CONFIG["veri"]["figur_klasoru"], ADIM6_YEREL["figur_dosyalari"]["roc_pr"])
a6_fig_rp.savefig(a6_rp_yol, bbox_inches="tight", dpi=ADIM6_YEREL["grafik"]["dpi"])
plt.show()

# 3) Değişmezlik son denetimi
assert a6_ayar_izi_hesapla() == a6_ayar_izi, "6.6 sonrasında dondurulmuş ayar izi değişmiş (S6)."
assert json.dumps(CONFIG, sort_keys=True, default=str, ensure_ascii=False) == a6_config_izi, "CONFIG değişmiş."
print(
    f"✔ 6.6 tamamlandı · görseller kaydedildi: {a6_cm_yol}, {a6_rp_yol} · "
    f"süre {time.perf_counter() - a6_t0:.2f} sn"
)


# %% [markdown]
# ## 6.7 · Hacim katmanı ve ilçe kırılımları: eşitlik (fairness) analizi (D-04, D-15, D-23, D-113)
#
# En yoğun bölgeler toplam binişlerin büyük bölümünü taşıdığı için tek bir genel ortalama hata, orta ve düşük hacimli bölgelerdeki performansı gizler (D-04, D-15). Bu hücre test haftasının ortak satırlarında hacim katmanı ve ilçe kırılımlarında B1, regresyon ağacı ve regresyon ormanının MAE ile işaretli hatalarını (`tahmin − gerçek`), bölge bazında medyan MAE değerlerini ve birincil sınıflandırma modelinin (`ADIM6_YEREL["birincil"]["sin"]`) duyarlılık (recall) ile F2 skorlarını hesaplar; pay veya payda sıfır olan alt gruplarda yapay sıfır üretilmez, boş (`NaN`) bırakılıp nedeni yazdırılır.
#
# **D-23 etik ve düşük hacim yorumu:** Düşük hacimli bölgelerde sınıflandırma tahmini `1[B2b > sınır]` kuralı gereği pratikte “yoğun değil” (`0`) çıkar; tabloda bu bölgelerin gerçek yoğun saatleri kaçırma oranı (duyarlılık) doğrudan görünür (D-13, D-23; D-24 m.11). **D-113 seyrek hücre sınırı:** `1`–`CONFIG["olap"]["seyrek_hucre_ust"]` binişli seyrek hücreler mahremiyet nedeniyle biniş sayısı gösteren görsellerde gizlenir [H10-sunum · s.26]; ancak hata ölçülerine (MAE, işaretli hata, duyarlılık, F2) otomatik gizleme uygulanmaz, çünkü seyrek hücreleri hata hesabından çıkarmak düşük hacimli bölgelerin hatasını görünmez kılarak eşitlik analizini ve DÖ-1 ortak satır kuralını bozar. Gerçek kırılım değerleri çalıştırma sonrası `[SONUÇ]` çıktılarından rapora aktarılacaktır.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [6.7] Kırılımlar ve eşitlik: hacim katmanı, bölge medyan MAE, ilçe ve D-23/D-113
# P4 test kilidi yeniden çalıştırılmaz; yeni model fit'i YOK.
# ════════════════════════════════════════════════════════════════════════════
a6_t0 = time.perf_counter()

# 1) Test açılışı ve değişmezlik kontrolleri
assert A6_TEST_ACILDI is True and ADIM5_TEST_AC is True, "Önce 6.3 hücresi çalışmalıdır (S6)."
assert "a6_test" in globals(), "a6_test bellekte bulunamadı."
assert a6_ayar_izi_hesapla() == a6_ayar_izi, "6.7 öncesinde dondurulmuş ayar izi değişmiş (S6)."
assert json.dumps(CONFIG, sort_keys=True, default=str, ensure_ascii=False) == a6_config_izi, "CONFIG değişmiş."

a6_ilce_sut = CONFIG["sutunlar"]["ilce"]
a6_ilk_ad, a6_orta_ad, a6_dusuk_ad = CONFIG["hacim"]["katman_adlari"]
a6_katman_sirasi = [a6_ilk_ad, a6_orta_ad, a6_dusuk_ad]
a6_seyrek_ust = int(CONFIG["olap"]["seyrek_hucre_ust"])
a6_f_beta = CONFIG["siniflandirma"]["f_beta"]

a6_bir_reg_tur = ADIM6_YEREL["birincil"]["reg"]
a6_bir_sin_tur = ADIM6_YEREL["birincil"]["sin"]
a6_bir_sin_sut = f"etk_sin_{a6_bir_sin_tur}"
a6_bir_sin_tau = float(son_modeller[f"sin_{a6_bir_sin_tur}"]["tau"])

a6_reg_modeller_67 = (
    ("B1", "tah_B1"),
    ("reg_agac", "tah_reg_agac_ana"),
    ("reg_orman", "tah_reg_orman_ana"),
)


def a6_reg_grup_metrikleri(df, grup_sut, sira=None):
    """Verilen kırılım sütunu × {B1, reg_agac, reg_orman} için MAE, işaretli hata ve satır/bölge sayısı."""
    satirlar = []
    gruplar = sira if sira is not None else sorted(df[grup_sut].dropna().unique())
    for g_ad in gruplar:
        sub = df[df[grup_sut] == g_ad]
        if sub.empty:
            continue
        y_g = sub[a6_hedef].to_numpy(dtype=float)
        bolge_n = int(sub[a6_bolge].nunique())
        aktif_n = int(sub.loc[sub["aktif"] == 1, a6_bolge].nunique())
        dusuk_n = int(sub.loc[sub["aktif"] == 0, a6_bolge].nunique())
        for m_ad, m_sut in a6_reg_modeller_67:
            t_g = sub[m_sut].to_numpy(dtype=float)
            satirlar.append({
                grup_sut: g_ad,
                "model": m_ad,
                "bolge_sayisi": bolge_n,
                "aktif_bolge": aktif_n,
                "dusuk_bolge": dusuk_n,
                "satir_sayisi": len(sub),
                "MAE": float(REG_OLCUTLERI["MAE"](y_g, t_g)),
                "isaretli_hata": float(REG_OLCUTLERI["isaretli_hata"](y_g, t_g)),
            })
    return pd.DataFrame(satirlar)


# 2) Hacim katmanı × {B1, regresyon ağacı, regresyon ormanı}
a6_kirilim_katman_reg = a6_reg_grup_metrikleri(a6_test, "hacim_katmani", sira=a6_katman_sirasi)

# 3) Bölge başına MAE ve medyan MAE (tüm ızgara geneli + hacim katmanı başına)
a6_bolge_satirlar = []
for a6_b, a6_sub in a6_test.groupby(a6_bolge):
    a6_y_b = a6_sub[a6_hedef].to_numpy(dtype=float)
    a6_kayit = {
        a6_bolge: int(a6_b),
        "hacim_katmani": a6_sub["hacim_katmani"].iloc[0],
        a6_ilce_sut: a6_sub[a6_ilce_sut].iloc[0],
        "aktif": int(a6_sub["aktif"].iloc[0]),
        "satir_sayisi": len(a6_sub),
        "test_toplam_y": float(a6_y_b.sum()),
    }
    for a6_m_ad, a6_m_sut in a6_reg_modeller_67:
        a6_t_b = a6_sub[a6_m_sut].to_numpy(dtype=float)
        a6_kayit[f"MAE_{a6_m_ad}"] = float(REG_OLCUTLERI["MAE"](a6_y_b, a6_t_b))
        a6_kayit[f"isaretli_hata_{a6_m_ad}"] = float(REG_OLCUTLERI["isaretli_hata"](a6_y_b, a6_t_b))
    a6_bolge_satirlar.append(a6_kayit)

a6_bolge_mae = pd.DataFrame(a6_bolge_satirlar)
assert len(a6_bolge_mae) == len(izgara_bolgeleri()), "a6_bolge_mae tüm ızgara bölgelerini içermelidir."

a6_medyan_satirlar = [{
    "kapsam": f"Genel ({len(a6_bolge_mae)} bölge)",
    "bolge_sayisi": len(a6_bolge_mae),
    **{f"medyan_MAE_{a6_m_ad}": float(a6_bolge_mae[f"MAE_{a6_m_ad}"].median()) for a6_m_ad, _ in a6_reg_modeller_67},
}]
for a6_kat_ad in a6_katman_sirasi:
    a6_sub_b = a6_bolge_mae[a6_bolge_mae["hacim_katmani"] == a6_kat_ad]
    a6_medyan_satirlar.append({
        "kapsam": a6_kat_ad,
        "bolge_sayisi": len(a6_sub_b),
        **{f"medyan_MAE_{a6_m_ad}": float(a6_sub_b[f"MAE_{a6_m_ad}"].median()) for a6_m_ad, _ in a6_reg_modeller_67},
    })
a6_bolge_medyan_mae = pd.DataFrame(a6_medyan_satirlar)

# 4) İlçe kırılımı (kaynak boyuttaki ilçeler dinamik okunur; ilçe adı elle yazılmaz)
a6_ilce_bolge_sayilari = a6_bolge_mae.groupby(a6_ilce_sut)[a6_bolge].nunique()
a6_ilce_q25 = float(a6_ilce_bolge_sayilari.quantile(0.25))
a6_ilce_sirasi = a6_ilce_bolge_sayilari.sort_values(ascending=False).index.tolist()
assert set(a6_ilce_sirasi) == set(bolge_tablosu[a6_ilce_sut].unique()), (
    "a6_test ilçeleri bolge_tablosu ilçeleriyle birebir örtüşmüyor."
)


def a6_az_bolge_uyarisi(bolge_n, aktif_n):
    notlar = []
    if bolge_n == 1:
        notlar.append("tek bölgeli ilçe")
    elif bolge_n <= a6_ilce_q25:
        notlar.append("az bölgeli ilçe (≤ Q25)")
    if aktif_n == 0:
        notlar.append("tüm bölgeleri düşük hacimli")
    return "; ".join(notlar) if notlar else "—"


a6_kirilim_ilce_reg = a6_reg_grup_metrikleri(a6_test, a6_ilce_sut, sira=a6_ilce_sirasi)
a6_kirilim_ilce_reg["az_bolge_notu"] = [
    a6_az_bolge_uyarisi(bn, an)
    for bn, an in zip(a6_kirilim_ilce_reg["bolge_sayisi"], a6_kirilim_ilce_reg["aktif_bolge"])
]

# 5) Birincil sınıflandırma modelinin hacim katmanı ve ilçe kırılımları
#    Pay veya payda sıfırsa NaN bırakılır, sıfır gibi gösterilmez; neden sütununa yazılır.
def a6_sin_kirilim_tablosu(df, grup_sut, sira):
    satirlar = []
    for g_ad in sira:
        sub = df[df[grup_sut] == g_ad]
        if sub.empty:
            continue
        y_g = sub[a6_sinif].to_numpy(dtype=int)
        p_g = sub[a6_bir_sin_sut].to_numpy(dtype=int)
        dn, yp, yn, dp = (int(v) for v in confusion_matrix(y_g, p_g, labels=[0, 1]).ravel())
        gercek_yogun = dp + yn
        tahmin_yogun = dp + yp
        bolge_n = int(sub[a6_bolge].nunique())
        aktif_n = int(sub.loc[sub["aktif"] == 1, a6_bolge].nunique())

        nedenler = []
        # Duyarlılık = DP / (DP + YN): payda 0 ise tanımsız (NaN); pay 0 ise pay=0 notu düşülür
        if gercek_yogun == 0:
            duy = np.nan
            nedenler.append("duyarlılık=NaN (payda DP+YN=0: gerçek yoğun saat yok)")
        elif dp == 0:
            duy = 0.0   # ONAYLANDI 11 Aralık: D-153 (b) · v1.2 (A6-02): pay 0, payda > 0 → duyarlılık gerçekten 0'dır
            nedenler.append(
                f"duyarlılık 0: {gercek_yogun} yoğun saatin hiçbiri yakalanmadı (tahmin yoğun={tahmin_yogun})"
            )
        else:
            duy = dp / gercek_yogun

        # F2 = (1 + β²)·DP / ((1 + β²)·DP + β²·YN + YP): pay veya payda sıfırsa (ya da kesinlik/duyarlılık paydası 0 ise) NaN
        f2_pay = (1 + a6_f_beta ** 2) * dp
        f2_payda = f2_pay + (a6_f_beta ** 2) * yn + yp
        if f2_payda == 0:
            f2 = np.nan   # ONAYLANDI 11 Aralık: D-153 (b): NaN yalnız payda 0 iken (gerçek ve tahmin yoğun yok)
            nedenler.append(f"F2=NaN (payda 0: DP={dp}, YN={yn}, YP={yp})")
        else:
            f2 = f2_pay / f2_payda   # pay 0, payda > 0 ise F2 = 0 (Power BI DIVIDE ile aynı)

        satir = {
            grup_sut: g_ad,
            "model": f"sin_{a6_bir_sin_tur}",
            "tau": a6_bir_sin_tau,
            "bolge_sayisi": bolge_n,
            "aktif_bolge": aktif_n,
            "satir_sayisi": len(sub),
            "gercek_yogun": gercek_yogun,
            "tahmin_yogun": tahmin_yogun,
            "DP": dp,
            "YN": yn,
            "YP": yp,
            "DN": dn,
            "gercek_yakalama_orani": (dp / gercek_yogun) if gercek_yogun > 0 else np.nan,
            "duyarlilik": duy,
            "F2": f2,
            "neden_notu": " | ".join(nedenler) if nedenler else "—",
        }
        if grup_sut == a6_ilce_sut:
            satir["az_bolge_notu"] = a6_az_bolge_uyarisi(bolge_n, aktif_n)
        satirlar.append(satir)
    return pd.DataFrame(satirlar)


a6_kirilim_katman_sin = a6_sin_kirilim_tablosu(a6_test, "hacim_katmani", a6_katman_sirasi)
a6_kirilim_ilce_sin = a6_sin_kirilim_tablosu(a6_test, a6_ilce_sut, a6_ilce_sirasi)

# 6) D-23 doğrulaması: düşük hacimli bölgelerde etkin sınıf tahmini ve yakalama oranı
a6_dusuk_sub = a6_test[a6_test["hacim_katmani"] == a6_dusuk_ad]
a6_dusuk_tahmin_1 = int((a6_dusuk_sub[a6_bir_sin_sut] == 1).sum())
a6_dusuk_gercek_1 = int((a6_dusuk_sub[a6_sinif] == 1).sum())
a6_dusuk_dp = int(((a6_dusuk_sub[a6_sinif] == 1) & (a6_dusuk_sub[a6_bir_sin_sut] == 1)).sum())

# 7) D-113 seyrek hücre denetimi (yalnız biniş sayısı görsellerinde gizlenir; hata ölçülerine uygulanmaz)
a6_seyrek_hucre_test = int(((a6_test[a6_hedef] >= 1) & (a6_test[a6_hedef] <= a6_seyrek_ust)).sum())
a6_seyrek_bolge_test = int(
    ((a6_bolge_mae["test_toplam_y"] >= 1) & (a6_bolge_mae["test_toplam_y"] <= a6_seyrek_ust)).sum()
)

# 8) P9 Power BI / arşiv için birleşik eşitlik tablosu (a6_esitlik_ozet)
a6_esitlik_parcalar = []
for a6_ktip, a6_ksut, a6_rdf, a6_sdf in (
    ("hacim_katmani", "hacim_katmani", a6_kirilim_katman_reg, a6_kirilim_katman_sin),
    ("ilce", a6_ilce_sut, a6_kirilim_ilce_reg, a6_kirilim_ilce_sin),
):
    a6_r_tmp = a6_rdf.rename(columns={a6_ksut: "kirilim_degeri"}).assign(
        kirilim_turu=a6_ktip, gorev="reg", tau=np.nan, duyarlilik=np.nan, F2=np.nan,
        gercek_yogun=np.nan, tahmin_yogun=np.nan, neden_notu="—"
    )
    if "az_bolge_notu" not in a6_r_tmp.columns:
        a6_r_tmp["az_bolge_notu"] = "—"
    a6_s_tmp = a6_sdf.rename(columns={a6_ksut: "kirilim_degeri"}).assign(
        kirilim_turu=a6_ktip, gorev="sin", MAE=np.nan, isaretli_hata=np.nan,
        dusuk_bolge=a6_sdf["bolge_sayisi"] - a6_sdf["aktif_bolge"]
    )
    if "az_bolge_notu" not in a6_s_tmp.columns:
        a6_s_tmp["az_bolge_notu"] = "—"
    a6_esitlik_parcalar.extend([a6_r_tmp, a6_s_tmp])

a6_esitlik_sutunlar = [
    "kirilim_turu", "kirilim_degeri", "gorev", "model", "tau",
    "bolge_sayisi", "aktif_bolge", "dusuk_bolge", "satir_sayisi",
    "MAE", "isaretli_hata", "gercek_yogun", "tahmin_yogun",
    "duyarlilik", "F2", "az_bolge_notu", "neden_notu",
]
a6_esitlik_ozet = pd.concat(a6_esitlik_parcalar, ignore_index=True)[a6_esitlik_sutunlar]

# 9) Eşitlik görseli: hacim katmanı ve ilçe kırılımında birincil model ve B1 hatası (hata ölçüsü, biniş sayımı değil)
os.makedirs(CONFIG["veri"]["figur_klasoru"], exist_ok=True)
a6_fig_es, (a6_ax_k, a6_ax_i) = plt.subplots(
    1, 2, figsize=ADIM6_YEREL["grafik"]["boyut_cift"], dpi=ADIM6_YEREL["grafik"]["dpi"]
)
a6_piv_k = a6_kirilim_katman_reg.pivot(index="hacim_katmani", columns="model", values="MAE").reindex(a6_katman_sirasi)
a6_piv_k[["B1", "reg_agac", "reg_orman"]].plot.bar(ax=a6_ax_k)
a6_ax_k.set_title("Hacim Katmanına Göre Test MAE", fontsize=ADIM6_YEREL["grafik"]["yazi_boyutu"])
a6_ax_k.set_xlabel("Hacim katmanı (1–14 Ocak)")
a6_ax_k.set_ylabel("Test MAE (biniş/saat)")
a6_ax_k.tick_params(axis="x", rotation=0)
a6_ax_k.grid(axis="y", alpha=0.3)

a6_piv_i = a6_kirilim_ilce_reg.pivot(index=a6_ilce_sut, columns="model", values="isaretli_hata").reindex(a6_ilce_sirasi)
a6_piv_i[["B1", "reg_agac", "reg_orman"]].plot.bar(ax=a6_ax_i)
a6_ax_i.axhline(0.0, color="black", linewidth=0.8)
a6_ax_i.set_title("İlçeye Göre Test İşaretli Hata (tahmin − gerçek)", fontsize=ADIM6_YEREL["grafik"]["yazi_boyutu"])
a6_ax_i.set_xlabel("İlçe")
a6_ax_i.set_ylabel("Ortalama işaretli hata (biniş/saat)")
a6_ax_i.tick_params(axis="x", rotation=25)
a6_ax_i.grid(axis="y", alpha=0.3)

a6_fig_es.suptitle("Test Haftası Eşitlik Kırılımları (D-15, D-23 · Tüm Ortak Satırlar)", fontsize=ADIM6_YEREL["grafik"]["yazi_boyutu"] + 1)
a6_fig_es.text(
    0.5, -0.04,
    f"D-113 notu: Bu grafik toplulaştırılmış hata ölçülerini gösterir; 1–{a6_seyrek_ust} binişli seyrek hücre gizlemesi "
    f"yalnız biniş sayısı gösteren görsellere uygulanır, hata hesabına otomatik uygulanmaz.",
    ha="center", va="top", fontsize=8,
)
a6_fig_es.tight_layout()
a6_es_yol = os.path.join(CONFIG["veri"]["figur_klasoru"], ADIM6_YEREL["figur_dosyalari"]["esitlik_hata"])
a6_fig_es.savefig(a6_es_yol, bbox_inches="tight", dpi=ADIM6_YEREL["grafik"]["dpi"])
plt.show()

assert a6_ayar_izi_hesapla() == a6_ayar_izi, "6.7 sonrasında dondurulmuş ayar izi değişmiş (S6)."

print("── 1) Hacim katmanı × {B1, regresyon ağacı, regresyon ormanı} (test, biniş/saat) ──")
display(a6_kirilim_katman_reg.round(4))
print("\n── 2) Bölge bazında medyan MAE (genel ve hacim katmanı başına, biniş/saat) ──")
display(a6_bolge_medyan_mae.round(4))
print("\n── 3) İlçe kırılımı · regresyon (otomatik az-bölge / tek-bölge işaretlemeli) ──")
display(a6_kirilim_ilce_reg.round(4))
print(f"\n── 4a) Birincil sınıflandırma (sin_{a6_bir_sin_tur}, τ={a6_bir_sin_tau:.2f}) · hacim katmanı ──")
display(a6_kirilim_katman_sin.round(4))
print(f"\n── 4b) Birincil sınıflandırma (sin_{a6_bir_sin_tur}, τ={a6_bir_sin_tau:.2f}) · ilçe ──")
display(a6_kirilim_ilce_sin.round(4))

print(
    f"\n── 5) D-23 Düşük Hacim Doğrulaması ({a6_dusuk_ad} katmanı, {len(dusuk_hacim)} bölge) ──\n"
    f"  Etkin sınıf tahmini = 1 olan satır sayısı: {a6_dusuk_tahmin_1} / {len(a6_dusuk_sub)} "
    f"(pratikte tümü 'yoğun değil' = 0)\n"
    f"  Test haftasında gerçek yoğun (yogun=1) saat sayısı: {a6_dusuk_gercek_1} · yakalanan (DP): {a6_dusuk_dp}\n"
    + (f"  Sonuç: DP=0 olduğu için tablodaki duyarlılık ve F2 0'dır (D-153 b; neden sütununda yazılı); "
       if a6_dusuk_dp == 0 else
       f"  Sonuç: düşük hacimli katmanda {a6_dusuk_dp} yoğun saat yakalandı (DP > 0); duyarlılık ve F2 tabloda sayıdır; ")
    + f"gerçek yakalama oranı = "
    f"{(f'{a6_dusuk_dp / a6_dusuk_gercek_1:.4f} ({a6_dusuk_dp}/{a6_dusuk_gercek_1})' if a6_dusuk_gercek_1 > 0 else 'tanımsız (gerçek yoğun yok)')}."
)
print(
    f"\n── 6) D-113 Seyrek Hücre Denetimi (eşik: 1–{a6_seyrek_ust} biniş) ──\n"
    f"  Test haftasında 1–{a6_seyrek_ust} binişli (bölge × saat) hücre: {a6_seyrek_hucre_test:,} · "
    f"haftalık toplamı 1–{a6_seyrek_ust} biniş olan bölge: {a6_seyrek_bolge_test}.\n"
    f"  Bu hücreler biniş sayısı görsellerinde gizlenir; hata ölçülerine otomatik gizleme uygulanmadı "
    f"(aksi hâlde düşük hacimli bölgelerin hataları dışlanıp D-23 ve DÖ-1 bozulur)."
)
# v1.2 (A6-03): alt gruplarda D-26 eşiği ve B1 kıyası (betimsel; hüküm değişmez)
a6_esik_67 = CONFIG["basari_esikleri"]["duyarlilik_alt"]
a6_alt_ilce = a6_kirilim_ilce_sin[a6_kirilim_ilce_sin["duyarlilik"].astype(float) < a6_esik_67]
a6_alt_katman = a6_kirilim_katman_sin[a6_kirilim_katman_sin["duyarlilik"].astype(float) < a6_esik_67]
a6_k_piv = a6_kirilim_katman_reg.pivot(index="hacim_katmani", columns="model", values="MAE")
a6_b1_gecemeyen_katman = {f"{k} · {m}": round(float(a6_k_piv.loc[k, m]), 4) for k in a6_k_piv.index
                          for m in a6_k_piv.columns if m != "B1" and a6_k_piv.loc[k, m] >= a6_k_piv.loc[k, "B1"]}
a6_yogun_payi_ilce = (a6_kirilim_ilce_sin.set_index(a6_ilce_sut)["gercek_yogun"] / a6_kirilim_ilce_sin["gercek_yogun"].sum())
print(f"\n── 7) Alt gruplar (A6-03 · D-23, D-24 m.11; betimsel, D-26 hükmünü değiştirmez) ──")
print(f"  Duyarlılığı D-26 eşiğinin ({a6_esik_67}) altında kalan ilçeler: "
      f"{a6_alt_ilce[[a6_ilce_sut, 'duyarlilik', 'gercek_yogun']].round(4).to_dict('records') or 'yok'}")
print(f"  Eşiğin altında kalan hacim katmanları: {a6_alt_katman[['hacim_katmani', 'duyarlilik', 'gercek_yogun']].round(4).to_dict('records') or 'yok'}")
print(f"  B1'i geçemeyen katman · model (MAE): {a6_b1_gecemeyen_katman or 'yok'}")
print(f"  Yoğun saatlerin ilçe payı: {a6_yogun_payi_ilce.round(3).to_dict()}")

# v1.2 · kapsam ve kırılım assert'leri
a6_akt_67 = a6_test["aktif"].astype(bool)
for a6_c in ("olas_sin_agac", "olas_sin_orman"):          # D-152: olasılık yalnız aktif bölgede dolu
    assert a6_test.loc[a6_akt_67, a6_c].notna().all() and a6_test.loc[~a6_akt_67, a6_c].isna().all(), a6_c
for a6_tur_67 in ("agac", "orman"):                       # D-120: etiket = 1[olasılık ≥ dondurulmuş τ] aktif bölgede
    assert ((a6_test.loc[a6_akt_67, f"olas_sin_{a6_tur_67}"] >= son_modeller[f"sin_{a6_tur_67}"]["tau"]).astype(int)
            == a6_test.loc[a6_akt_67, f"etk_sin_{a6_tur_67}"].astype(int)).all(), f"τ kuralı bozuk: sin_{a6_tur_67}"
for a6_t_67 in (a6_kirilim_katman_sin, a6_kirilim_ilce_sin):   # kırılım toplamları genel matrisle tutarlı
    assert a6_t_67["DP"].sum() == int(((a6_test[a6_sinif] == 1) & (a6_test[a6_bir_sin_sut] == 1)).sum())
    assert a6_t_67["YN"].sum() == int(((a6_test[a6_sinif] == 1) & (a6_test[a6_bir_sin_sut] == 0)).sum())
    assert not (a6_t_67["duyarlilik"].isna() & ((a6_t_67["DP"] + a6_t_67["YN"]) > 0)).any(), "D-153 (b): payda > 0 iken NaN olmamalı."
print(f"✔ 6.7 tamamlandı · görsel: {a6_es_yol} · kapsam ve kırılım assert'leri geçti · süre {time.perf_counter() - a6_t0:.2f} sn")


# %% [markdown]
# ## 6.8 · Test günleri toplamları, en yoğun gün, ağaç tavanı ve şehir geneli saatlik çizgi grafiği (D-05, D-12, D-15, D-24 m.7 & m.9)
#
# Test haftası eğitim döneminden %4,3 daha yoğun olduğu ve ağaç tabanlı modeller yaprak ortalaması döndürdüğünden eğitim aralığının üstüne çıkamadığı için zirve saatlerde az tahmin (underprediction) riski taşır [H07-ders-notu · s.7; D-12, D-24 m.7 & m.9]. Bu hücre, test günlerinin her biri için toplam gerçek biniş ile B1, regresyon ağacı ve regresyon ormanı tahminlerini toplayıp işaretli hatalarını (`tahmin − gerçek`) hesaplar ve en yoğun günü veriden otomatik bulur. Ayrıca regresyon ağacının en yüksek yaprak tahmini (tavanı) test hedefindeki en yüksek değerle karşılaştırılır, bu tavanı aşan test hücreleri sayılır ve şehir geneli saatlik toplam gerçek talep ile üç yöntemin saatlik tahminleri aynı ortak satırlar üzerinden çizgi grafiğinde gösterilir.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [6.8] Test günleri toplamları, en yoğun gün, regresyon ağacı tavanı ve
#       şehir geneli saatlik çizgi grafiği (ortak satırlar; yeni fit YOK)
# ════════════════════════════════════════════════════════════════════════════
a6_t0 = time.perf_counter()

assert A6_TEST_ACILDI is True and ADIM5_TEST_AC is True, "Önce 6.3 hücresi çalışmalıdır (S6)."
assert a6_ayar_izi_hesapla() == a6_ayar_izi, "6.8 öncesinde dondurulmuş ayar izi değişmiş (S6)."

a6_bolge_n_68 = len(izgara_bolgeleri())
a6_seyrek_ust_68 = int(CONFIG["olap"]["seyrek_hucre_ust"])

# 1) Test günleri toplamları ve günlük işaretli hatalar (tahmin − gerçek)
a6_gun_tmp = a6_test[[a6_zaman, a6_hedef, "tah_B1", "tah_reg_agac_ana", "tah_reg_orman_ana"]].copy()
a6_gun_tmp["tarih"] = a6_gun_tmp[a6_zaman].dt.normalize()

a6_gunluk_test = (
    a6_gun_tmp.groupby("tarih", as_index=False)
    .agg(
        satir_sayisi=(a6_hedef, "size"),
        gercek_toplam=(a6_hedef, "sum"),
        tahmin_B1=("tah_B1", "sum"),
        tahmin_agac=("tah_reg_agac_ana", "sum"),
        tahmin_orman=("tah_reg_orman_ana", "sum"),
    )
    .sort_values("tarih")
    .reset_index(drop=True)
)
a6_gunluk_test["isaretli_hata_B1"] = a6_gunluk_test["tahmin_B1"] - a6_gunluk_test["gercek_toplam"]
a6_gunluk_test["isaretli_hata_agac"] = a6_gunluk_test["tahmin_agac"] - a6_gunluk_test["gercek_toplam"]
a6_gunluk_test["isaretli_hata_orman"] = a6_gunluk_test["tahmin_orman"] - a6_gunluk_test["gercek_toplam"]
a6_gunluk_test["fark_yuzde_orman"] = 100.0 * a6_gunluk_test["isaretli_hata_orman"] / a6_gunluk_test["gercek_toplam"]

# En yoğun gün veriden dinamik bulunur (tarih elle yazılmaz)
a6_en_yogun_idx = int(a6_gunluk_test["gercek_toplam"].idxmax())
a6_en_yogun_gun = a6_gunluk_test.loc[a6_en_yogun_idx, "tarih"]
a6_gunluk_test["en_yogun_gun"] = a6_gunluk_test["tarih"] == a6_en_yogun_gun

# 2) Regresyon ağacı yaprak tavanı vs test maksimumu ve tavanı aşan hücreler (D-12, D-24 m.9)
a6_m_reg_agac = son_modeller["reg_agac"]
a6_agac_tree = a6_m_reg_agac["model"].tree_
a6_yaprak_mask = a6_agac_tree.children_left == -1
a6_yaprak_ham = a6_agac_tree.value[a6_yaprak_mask, 0, 0].astype(float)
if a6_m_reg_agac["hedef_donusumu"] == "log1p":
    a6_yaprak_birim = np.expm1(a6_yaprak_ham)
else:
    a6_yaprak_birim = a6_yaprak_ham
a6_yaprak_birim = np.maximum(a6_yaprak_birim, CONFIG["regresyon"]["negatif_tahmin_alt_siniri"])

a6_agac_tavan = float(a6_yaprak_birim.max())
a6_egitim_y_maks = float(hazir_son["ortak"]["egitim"][a6_hedef].max())
a6_test_y_maks = float(a6_test[a6_hedef].max())
a6_test_agac_maks = float(a6_test["tah_reg_agac_ana"].max())
a6_test_orman_maks = float(a6_test["tah_reg_orman_ana"].max())

assert a6_test_agac_maks <= a6_agac_tavan + CONFIG["denetim"]["tolerans"], (
    f"Regresyon ağacının test tahmini ({a6_test_agac_maks:.2f}) en yüksek yaprak tavanını ({a6_agac_tavan:.2f}) aşamaz."
)

a6_tavan_asan_mask = a6_test[a6_hedef] > a6_agac_tavan
a6_tavan_asan_n = int(a6_tavan_asan_mask.sum())
a6_eg_maks_asan_n = int((a6_test[a6_hedef] > a6_egitim_y_maks).sum())
a6_tavan_asan_agac_ih = (
    float(REG_OLCUTLERI["isaretli_hata"](a6_test.loc[a6_tavan_asan_mask, a6_hedef],
                                         a6_test.loc[a6_tavan_asan_mask, "tah_reg_agac_ana"]))
    if a6_tavan_asan_n > 0 else np.nan
)
a6_tavan_asan_orman_ih = (
    float(REG_OLCUTLERI["isaretli_hata"](a6_test.loc[a6_tavan_asan_mask, a6_hedef],
                                         a6_test.loc[a6_tavan_asan_mask, "tah_reg_orman_ana"]))
    if a6_tavan_asan_n > 0 else np.nan
)

a6_tavan_ozeti = pd.DataFrame([{
    "egitim_y_maks": a6_egitim_y_maks,
    "agac_yaprak_tavani": a6_agac_tavan,
    "test_y_maks": a6_test_y_maks,
    "test_agac_tahmin_maks": a6_test_agac_maks,
    "test_orman_tahmin_maks": a6_test_orman_maks,
    "tavan_asan_test_hucresi": a6_tavan_asan_n,
    "tavan_asan_pay_yuzde": 100.0 * a6_tavan_asan_n / len(a6_test),
    "egitim_maks_asan_test_hucresi": a6_eg_maks_asan_n,
    "tavan_asan_agac_isaretli_hata": a6_tavan_asan_agac_ih,
    "tavan_asan_orman_isaretli_hata": a6_tavan_asan_orman_ih,
}])

# 3) Şehir geneli saatlik toplam gerçek talep ve B1/ağaç/orman tahminleri (ortak satırlardan)
a6_saatlik_sehir = (
    a6_test.groupby(a6_zaman, as_index=False)
    .agg(
        bolge_sayisi=(a6_bolge, "nunique"),
        gercek_toplam=(a6_hedef, "sum"),
        tahmin_B1=("tah_B1", "sum"),
        tahmin_agac=("tah_reg_agac_ana", "sum"),
        tahmin_orman=("tah_reg_orman_ana", "sum"),
    )
    .sort_values(a6_zaman)
    .reset_index(drop=True)
)
assert (a6_saatlik_sehir["bolge_sayisi"] == a6_bolge_n_68).all(), (
    "Her test saatinde tüm ızgara bölgeleri eksiksiz toplanmalıdır (DÖ-1)."
)
assert np.isclose(
    a6_saatlik_sehir["gercek_toplam"].sum(),
    a6_gunluk_test["gercek_toplam"].sum(),
    atol=CONFIG["denetim"]["tolerans"],
), "Saatlik ve günlük şehir toplamları eşit olmalıdır."

# D-113 seyrek hücre kontrolü: biniş sayısı çizgi grafiğinde 1–seyrek_ust aralığında saat varsa gizlenir
a6_sehir_seyrek_saat = int(
    ((a6_saatlik_sehir["gercek_toplam"] >= 1) & (a6_saatlik_sehir["gercek_toplam"] <= a6_seyrek_ust_68)).sum()
)
a6_gercek_cizim = a6_saatlik_sehir["gercek_toplam"].mask(
    (a6_saatlik_sehir["gercek_toplam"] >= 1) & (a6_saatlik_sehir["gercek_toplam"] <= a6_seyrek_ust_68)
)

# Çizgi grafiği
os.makedirs(CONFIG["veri"]["figur_klasoru"], exist_ok=True)
a6_fig_sa, a6_ax_sa = plt.subplots(
    figsize=ADIM6_YEREL["grafik"]["boyut_cift"], dpi=ADIM6_YEREL["grafik"]["dpi"]
)
a6_ax_sa.plot(a6_saatlik_sehir[a6_zaman], a6_gercek_cizim, label="Gerçek biniş (toplam)", color="black", linewidth=2.0)
a6_ax_sa.plot(a6_saatlik_sehir[a6_zaman], a6_saatlik_sehir["tahmin_B1"], label="B1 (geçen saat)", linestyle=":", linewidth=1.2, alpha=0.8)
a6_ax_sa.plot(a6_saatlik_sehir[a6_zaman], a6_saatlik_sehir["tahmin_agac"], label="Regresyon ağacı", linestyle="--", linewidth=1.3, alpha=0.9)
a6_ax_sa.plot(a6_saatlik_sehir[a6_zaman], a6_saatlik_sehir["tahmin_orman"], label="Regresyon ormanı", linewidth=1.5, alpha=0.95)
a6_ax_sa.axvspan(
    a6_en_yogun_gun,
    a6_en_yogun_gun + pd.Timedelta(days=1),
    color="gold",
    alpha=0.18,
    label=f"En yoğun gün ({a6_en_yogun_gun.date()})",
)
a6_ax_sa.set_title(
    f"Test Haftası Şehir Geneli Saatlik Talep: Gerçek vs B1, Ağaç ve Orman ({a6_bolge_n_68} Bölge Ortak Satırlar)",
    fontsize=ADIM6_YEREL["grafik"]["yazi_boyutu"] + 1,
)
a6_ax_sa.set_xlabel("Zaman (NY yerel saati)")
a6_ax_sa.set_ylabel("Saatlik toplam biniş (biniş/saat)")
a6_ax_sa.grid(alpha=0.3)
a6_ax_sa.legend(loc="upper right", fontsize=8)
a6_fig_sa.autofmt_xdate()
a6_fig_sa.tight_layout()
a6_sa_yol = os.path.join(CONFIG["veri"]["figur_klasoru"], ADIM6_YEREL["figur_dosyalari"]["saatlik_hata"])
a6_fig_sa.savefig(a6_sa_yol, bbox_inches="tight", dpi=ADIM6_YEREL["grafik"]["dpi"])
plt.show()

assert a6_ayar_izi_hesapla() == a6_ayar_izi, "6.8 sonrasında dondurulmuş ayar izi değişmiş (S6)."

print("── 1) Test günleri toplam biniş ve günlük işaretli hatalar (tahmin − gerçek, biniş/gün) ──")
display(a6_gunluk_test.round(2))
a6_ey = a6_gunluk_test.loc[a6_en_yogun_idx]
print(
    f"En yoğun test günü (veriden): {a6_en_yogun_gun.date()} · gerçek toplam={a6_ey['gercek_toplam']:,.0f} · "
    f"işaretli hata: B1={a6_ey['isaretli_hata_B1']:+,.1f}, ağaç={a6_ey['isaretli_hata_agac']:+,.1f}, "
    f"orman={a6_ey['isaretli_hata_orman']:+,.1f} biniş/gün."
)
print("\n── 2) Regresyon ağacı yaprak tavanı ve zirve analizi (D-12, D-24 m.9) ──")
display(a6_tavan_ozeti.round(3))
print(
    f"D-113 kontrolü (şehir geneli saatlik grafik): 1–{a6_seyrek_ust_68} biniş aralığında gizlenen saat sayısı = "
    f"{a6_sehir_seyrek_saat}. Görsel: {a6_sa_yol} · süre {time.perf_counter() - a6_t0:.2f} sn"
)
# v1.2 (A6-11): temiz ızgaradan (ham) günlük toplamlar · D-24 m.7 cümlesi buradaki sayıyla yazılır
a6_gun_68 = ham.groupby(ham[a6_zaman].dt.normalize())[a6_hedef].sum()
a6_test_gun_68 = a6_gun_68[a6_gun_68.index >= pd.Timestamp(TEST_BAS).normalize()]
a6_once_68 = a6_gun_68[a6_gun_68.index < pd.Timestamp(TEST_BAS).normalize()]
a6_son_bas_68 = pd.Timestamp(hazir_son["egitim_model"][a6_zaman].min()).normalize()   # SON eğitiminin ilk günü (8 Ocak)
print(f"Temiz ızgara (A6-11): test günlük ort. {a6_test_gun_68.mean():,.0f} · 1–24 Ocak ort. {a6_once_68.mean():,.0f} "
      f"(fark %{100 * (a6_test_gun_68.mean() / a6_once_68.mean() - 1):+.2f}) · 8–24 Ocak ort. "
      f"{a6_once_68[a6_once_68.index >= a6_son_bas_68].mean():,.0f} (fark %{100 * (a6_test_gun_68.mean() / a6_once_68[a6_once_68.index >= a6_son_bas_68].mean() - 1):+.2f})")
print(f"  Ayın en yoğun iki günü: {[(d.date().isoformat(), int(v)) for d, v in a6_gun_68.nlargest(2).items()]} · "
      f"test haftasının en yoğun iki günü: {[(d.date().isoformat(), int(v)) for d, v in a6_test_gun_68.nlargest(2).items()]}")


# %% [markdown]
# ## 6.9 · D-25 duyarlılık sürümleri: `sifir_mesafesiz` ve `negatifsiz` (D-24 m.4, D-25)
#
# Sıfır mesafeli kayıtları veya eşsiz negatif tutarlı kayıtları dışlamak doğrudan hedef `y`'yi değiştirdiği için, bu kayıt kurallarının model başarımı ve B1 oranı üzerindeki etkisi `ham_surum` içindeki iki alternatif sürümde ölçülür (D-25). Bu hücre, test açılışından sonra izin verilen tek fit istisnasıdır: ana modelin hiperparametreleri, hedef dönüşümü ve dondurulmuş karar eşiği (`τ`) değiştirilmeden yalnızca birincil regresyon ve sınıflandırma modelleri her sürümün kendi SON eğitim diliminde fit edilip kendi SON sınırları ve kendi test hedefleri üzerinde değerlendirilir (S6, D-94).
#
# `a6_kat_hazirla_surum` kopyası, Adım 5'teki `kat_hazirla` ile aynı gövdeyi korur; tek farkı küresel `ham`'ı değiştirmeden parametre olarak verilen sürüm ızgarasını (`ham_v`) sözleşme denetimine iletmesi ve `D-151` gereği ana sürümden sabit tutulan `aktif_bolgeler`/`hacim_katmani` nedeniyle `BO-09`/`BO-10` çakışmasını önlemek üzere bu iki isteğe bağlı denetim argümanını sürüm çağrısında devre dışı bırakmasıdır. Karşılaştırılabilirlik için `aktif_bolgeler` ve `hacim_katmani` ana sürümden sabit bırakılmıştır (`# ONAYLANDI 11 Aralık: D-151`; onaylanmadan kilitli sayılmaz) ve sürüm bazında olası katman kayması ayrıca raporlanır.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [6.9] D-25 duyarlılık sürümleri: sifir_mesafesiz ve negatifsiz
# Test açılışından sonra izinli TEK fit istisnası: yalnız sürümün kendi SON
# eğitim diliminde, dondurulmuş birincil ayarlar ve dondurulmuş τ ile.
# Küresel ham, son_modeller, secilen_ayarlar ve CONFIG DEĞİŞTİRİLMEZ.
# ════════════════════════════════════════════════════════════════════════════
a6_t0 = time.perf_counter()

# 1) Ön kontroller: test açık, ayar izi ve CONFIG sağlam, ham_surum eksiksiz
assert A6_TEST_ACILDI is True and ADIM5_TEST_AC is True, "Önce 6.3 hücresi çalışmalıdır (S6)."
assert a6_ayar_izi_hesapla() == a6_ayar_izi, "6.9 öncesinde dondurulmuş ayar izi değişmiş (S6)."
assert json.dumps(CONFIG, sort_keys=True, default=str, ensure_ascii=False) == a6_config_izi, "CONFIG değişmiş."

a6_ana_surum_ad = CONFIG["kayit_filtreleri"]["ana_surum"]
a6_duy_surum_adlari = [a6_s for a6_s in CONFIG["kayit_filtreleri"]["surumler"] if a6_s != a6_ana_surum_ad]
assert all(a6_s in ham_surum for a6_s in a6_duy_surum_adlari), (
    f"ham_surum içinde eksik sürüm var: {a6_duy_surum_adlari}."
)

# 2) D-151: aktif_bolgeler ve hacim_katmani ana sürümden sabit tutulur (# ONAYLANDI 11 Aralık: D-151)
a6_surum_sabit_bolge_kurali = "ana_surumden_sabit"   # ONAYLANDI 11 Aralık: D-151 · CONFIG v1.3'e taşınacak

# 3) Küresel ham'a dokunmayan izole kat_hazirla kopyası (ham_v parametreli)
def a6_kat_hazirla_surum(kat, ozl_v, ham_v, profil="ana", cfg=CONFIG, ozl_ana=None):
    """kat_hazirla gövdesinin küresel ham yerine ham_v parametresi alan izole kopyası (D-25, D-151).
    Ana sürümden sabit tutulan aktif_bolgeler/hacim_katmani korunduğu için BO-09/BO-10 dışı tüm
    bölünmüş sözleşme kontrolleri (BO-01..BO-06, BO-11..BO-12) ham_v üzerinde çalıştırılır."""
    kumeler = kumelere_bol(ozl_v, kat, profil, cfg)
    sinirlar = sinif_sinirlari(kumeler["egitim"], cfg)      # uydur: sürümün SON eğitimi | uygula: sürümün test haftası
    tabanlar = taban_ortalamalari(kumeler["egitim"], cfg)   # uydur: sürümün SON eğitimi | uygula: sürümün test haftası (B2b)
    for ad in kumeler:
        if ad != "test" or ADIM5_TEST_AC:
            kumeler[ad][a6_sinif] = sinif_etiketi(kumeler[ad], sinirlar, cfg)   # uygula: sürümün eğitim sınırları
    sozlesme_denetimi(
        kumeler,
        "bolunmus",
        profil=profil,
        kat=kat,
        ham=ham_v,
        sinirlar=sinirlar,
        dusuk_hacim=None,       # ONAYLANDI 11 Aralık: D-151 (ana sürümden sabit; kayma aşağıda ayrıca ölçülür)
        hacim_katmani=None,     # ONAYLANDI 11 Aralık: D-151
        taban_ortalamalari=tabanlar,
        config=cfg,
        sessiz=True,
    )
    if "test" in kumeler and not ADIM5_TEST_AC:
        kumeler.pop("test")
    if profil == "ana":
        ortak = {
            ad: degerlendirme_satirlari(k, aktif_bolgeler, cfg).reset_index(drop=True)
            for ad, k in kumeler.items()
        }
    else:
        ana_araliklar = kat_araliklari(kat, "ana", cfg)
        ortak = {}
        for ad, k in kumeler.items():
            b, e = ana_araliklar[ad]
            ana_kume = ozl_ana[(ozl_ana[a6_zaman] >= b) & (ozl_ana[a6_zaman] <= e)]
            anahtar = degerlendirme_satirlari(ana_kume, aktif_bolgeler, cfg)[[a6_bolge, a6_zaman]]
            ortak[ad] = k.merge(anahtar, on=[a6_bolge, a6_zaman], how="inner")
    return {
        "kat": kat,
        "profil": profil,
        "egitim_model": model_satirlari(kumeler["egitim"], aktif_bolgeler, profil, cfg),
        "ortak": ortak,
        "disarida": {ad: len(kumeler[ad]) - len(ortak[ad]) for ad in ortak},
        "sinirlar": sinirlar,
        "tabanlar": tabanlar,
    }


# 4) Dondurulmuş birincil model ayarlarının okunması (seçim veya τ değişikliği YOK)
a6_bir_reg = ADIM6_YEREL["birincil"]["reg"]
a6_bir_sin = ADIM6_YEREL["birincil"]["sin"]
a6_bir_reg_sec = secilen_ayarlar["regresyon"][a6_bir_reg]
a6_bir_sin_sec = secilen_ayarlar["siniflandirma"][a6_bir_sin]
a6_bir_sin_tau_69 = float(son_modeller[f"sin_{a6_bir_sin}"]["tau"])
a6_b1_sut_69 = oznitelik_adlari("ana")["gecikme"][CONFIG["tabanlar"]["B1_gecikme"]]
a6_ham_toplam_ana = float(ham[a6_hedef].sum())

# Ana sürüm referans satırı (yeniden fit YOK; 6.4/6.3 sonuçlarından okunur)
a6_ana_reg_mae = float(a6_test_reg.loc[a6_test_reg["yontem_kodu"] == f"tah_reg_{a6_bir_reg}_ana", "test_MAE"].iloc[0])
a6_ana_b1_mae = float(a6_test_reg.loc[a6_test_reg["yontem_kodu"] == "B1", "test_MAE"].iloc[0])
a6_ana_sin_f2 = float(a6_test_sin.loc[a6_test_sin["yontem_kodu"] == f"etk_sin_{a6_bir_sin}", "test_F2"].iloc[0])
a6_ana_sin_duy = float(a6_test_sin.loc[a6_test_sin["yontem_kodu"] == f"etk_sin_{a6_bir_sin}", "test_duyarlilik"].iloc[0])

a6_surum_satirlar = [{
    "surum": a6_ana_surum_ad,
    "toplam_y": a6_ham_toplam_ana,
    "test_toplam_y": float(a6_test[a6_hedef].sum()),
    "test_MAE_model": a6_ana_reg_mae,
    "test_MAE_B1": a6_ana_b1_mae,
    "model_B1_orani": a6_ana_reg_mae / a6_ana_b1_mae,
    "test_F2": a6_ana_sin_f2,
    "test_duyarlilik": a6_ana_sin_duy,
    "kalicilik_F2": float(SIN_OLCUTLERI["F2"](a6_test[a6_sinif].astype(int), a6_test["kalicilik"].astype(int))),
    "dusuk_hacim_farki_bolge": 0,
    "sure_sn": 0.0,
}]

# v1.2 (A6-06): kopya fonksiyon, ana sürüm verisiyle asıl kat_hazirla'nın 6.3'teki sonucunu birebir vermeli
a6_denk = a6_kat_hazirla_surum(a6_son_kat, ozl, ham, "ana")
assert a6_denk["sinirlar"].equals(a6_hazir_test["sinirlar"]), "Kopya fonksiyonun sınırları asıl fonksiyondan farklı (D-151)."
assert a6_denk["tabanlar"]["B2b"].equals(a6_hazir_test["tabanlar"]["B2b"]), "Kopya fonksiyonun B2b'si asıl fonksiyondan farklı."
for a6_kume_69 in ("egitim", "test"):
    assert a6_denk["ortak"][a6_kume_69][[a6_bolge, a6_zaman, a6_hedef, a6_sinif]].equals(
        a6_hazir_test["ortak"][a6_kume_69][[a6_bolge, a6_zaman, a6_hedef, a6_sinif]]), f"Kopya fonksiyonun {a6_kume_69} ortak satırları farklı."
assert a6_denk["egitim_model"][[a6_bolge, a6_zaman]].equals(a6_hazir_test["egitim_model"][[a6_bolge, a6_zaman]])
del a6_denk
print("✔ a6_kat_hazirla_surum, ana sürüm verisiyle asıl kat_hazirla ile aynı sınırları, B2b'yi ve ortak satırları verdi (A6-06).")

# 5) D-25 duyarlılık sürümleri: sifir_mesafesiz ve negatifsiz
a6_olcum_bas, a6_olcum_bit = CONFIG["hacim"]["olcum_penceresi"]
a6_dusuk_esik = float(CONFIG["hacim"]["dusuk_hacim_esigi"])

for a6_surum in a6_duy_surum_adlari:
    a6_ts = time.perf_counter()
    a6_ham_v = ham_surum[a6_surum]

    # (a) D-151 tanı: sürümde kendi düşük hacim listesi hesaplansaydı kaç bölge değişirdi?
    a6_ort_v = (
        a6_ham_v[(a6_ham_v[a6_zaman] >= a6_olcum_bas) & (a6_ham_v[a6_zaman] <= a6_olcum_bit)]
        .groupby(a6_bolge)[a6_hedef]
        .mean()
    )
    a6_dusuk_v_kendi = set(a6_ort_v.index[a6_ort_v < a6_dusuk_esik])
    a6_dusuk_fark_n = len(a6_dusuk_v_kendi ^ set(dusuk_hacim))

    # (b) Sürümün kendi öznitelik tablosu + sözleşme denetimi (ozellikli: gelecek-bozma dahil)
    a6_ozl_v = ozellik_uret(a6_ham_v, "ana", bolge_tablosu)
    sozlesme_denetimi(
        a6_ozl_v,
        "ozellikli",
        profil="ana",
        ham=a6_ham_v,
        ozellik_fn=lambda h: ozellik_uret(h, "ana", bolge_tablosu),
        sessiz=True,
    )

    # (c) Sürümün kendi SON eğitim ve test dilimi (kendi sınırları, kendi B2b'si, kendi test hedefi)
    a6_hazir_v = a6_kat_hazirla_surum(a6_son_kat, a6_ozl_v, a6_ham_v, "ana")
    assert a6_hazir_v["egitim_model"][a6_zaman].max() < TEST_BAS, (
        f"{a6_surum}: sürüm eğitimi test haftasına taşamaz (S6)."
    )

    # (d) Yalnız birincil regresyon ve birincil sınıflandırma modellerini dondurulmuş ayarlarla fit et
    a6_reg_m_v = regresyon_fit(
        model_kur("reg", a6_bir_reg, a6_bir_reg_sec["ayarlar"]),
        a6_hazir_v,
        OZ_SUTUNLARI,
        a6_bir_reg_sec["hedef_donusumu"],
        "ana",
    )   # uydur: sürümün SON eğitimi (dondurulmuş ayar) | uygula: sürümün test haftası
    a6_reg_tah_v = regresyon_tahmini(
        a6_reg_m_v,
        a6_hazir_v,
        a6_bir_reg_sec["hedef_donusumu"],
        "test",
        OZ_SUTUNLARI,
        "ana",
    )   # uydur: sürümün SON eğitimi | uygula: sürümün test haftası

    a6_sin_m_v = sinif_fit(
        model_kur("sin", a6_bir_sin, a6_bir_sin_sec["ayarlar"]),
        a6_hazir_v,
        OZ_SUTUNLARI,
        "ana",
    )   # uydur: sürümün SON eğitimi (dondurulmuş ayar) | uygula: sürümün test haftası
    a6_sin_olas_v = sinif_olasiligi(
        a6_sin_m_v,
        a6_hazir_v,
        "test",
        OZ_SUTUNLARI,
        "ana",
    )   # uydur: sürümün SON eğitimi | uygula: sürümün test haftası
    a6_sin_etk_v = etiketle(a6_sin_olas_v, a6_bir_sin_tau_69)   # uydur: ana K1–K5 dondurulmuş τ | uygula: sürümün test haftası

    a6_test_v = a6_hazir_v["ortak"]["test"]
    a6_y_test_v = a6_test_v[a6_hedef].to_numpy(dtype=float)
    a6_s_test_v = a6_test_v[a6_sinif].to_numpy(dtype=int)
    a6_b1_test_v = a6_test_v[a6_b1_sut_69].to_numpy(dtype=float)

    a6_mae_mod_v = float(REG_OLCUTLERI["MAE"](a6_y_test_v, a6_reg_tah_v.to_numpy(dtype=float)))
    a6_mae_b1_v = float(REG_OLCUTLERI["MAE"](a6_y_test_v, a6_b1_test_v))
    a6_f2_v = float(SIN_OLCUTLERI["F2"](a6_s_test_v, a6_sin_etk_v))
    a6_duy_v = float(SIN_OLCUTLERI["duyarlilik"](a6_s_test_v, a6_sin_etk_v))
    a6_kal_v = (a6_test_v[a6_b1_sut_69] > a6_test_v[a6_bolge].map(a6_hazir_v["sinirlar"])).astype(int).to_numpy()   # v1.2: sürümün kendi sınırıyla kalıcılık
    a6_kal_f2_v = float(SIN_OLCUTLERI["F2"](a6_s_test_v, a6_kal_v))

    a6_surum_satirlar.append({
        "surum": a6_surum,
        "toplam_y": float(a6_ham_v[a6_hedef].sum()),
        "test_toplam_y": float(a6_y_test_v.sum()),
        "test_MAE_model": a6_mae_mod_v,
        "test_MAE_B1": a6_mae_b1_v,
        "model_B1_orani": a6_mae_mod_v / a6_mae_b1_v,
        "test_F2": a6_f2_v,
        "test_duyarlilik": a6_duy_v,
        "kalicilik_F2": a6_kal_f2_v,
        "dusuk_hacim_farki_bolge": int(a6_dusuk_fark_n),
        "sure_sn": round(time.perf_counter() - a6_ts, 1),
    })

    # Geçici büyük nesneleri bellekten temizle
    del a6_ozl_v, a6_hazir_v, a6_reg_m_v, a6_sin_m_v, a6_reg_tah_v, a6_sin_olas_v

a6_surum_duyarlilik = pd.DataFrame(a6_surum_satirlar)
a6_surum_duyarlilik_gorunum = pd.DataFrame({
    "sürüm": a6_surum_duyarlilik["surum"],
    "Σy": a6_surum_duyarlilik["toplam_y"].round(0).astype(int),
    "test MAE (model)": a6_surum_duyarlilik["test_MAE_model"].round(4),
    "test MAE (B1)": a6_surum_duyarlilik["test_MAE_B1"].round(4),
    "model/B1 oranı": a6_surum_duyarlilik["model_B1_orani"].round(4),
    "test F2": a6_surum_duyarlilik["test_F2"].round(4),
    "kalıcılık F2 (sürüm)": a6_surum_duyarlilik["kalicilik_F2"].round(4),
    "F2 − kalıcılık": (a6_surum_duyarlilik["test_F2"] - a6_surum_duyarlilik["kalicilik_F2"]).round(4),
})

# 6) Değişmezlik doğrulaması: küresel ham, son_modeller, secilen_ayarlar ve CONFIG değişmemiş olmalı
assert float(ham[a6_hedef].sum()) == a6_ham_toplam_ana, "Küresel ham 6.9 içinde değişmiş."
assert a6_model_izi_ayni(), "6.9 son modellerden birini yeniden fit etmiş (S6, D-94)."
assert a6_ayar_izi_hesapla() == a6_ayar_izi, "6.9 sonrasında dondurulmuş ayar izi değişmiş (S6)."
assert json.dumps(CONFIG, sort_keys=True, default=str, ensure_ascii=False) == a6_config_izi, "CONFIG değişmiş."

print(
    f"── D-25 Duyarlılık Sürümleri (birincil modeller: reg_{a6_bir_reg} & sin_{a6_bir_sin}, "
    f"dondurulmuş τ={a6_bir_sin_tau_69:.2f} · D-151 onaylandı) ──"
)
display(a6_surum_duyarlilik_gorunum)
print("\n── Ek tanı (test Σy, duyarlılık ve D-151 düşük hacim farkı) ──")
display(
    a6_surum_duyarlilik[
        ["surum", "test_toplam_y", "test_duyarlilik", "dusuk_hacim_farki_bolge", "sure_sn"]
    ].round(4)
)
print(
    f"✔ 6.9 tamamlandı · toplam 4 duyarlılık fit'i (2 sürüm × 2 birincil model) · "
    f"küresel ham, son_modeller ve CONFIG değişmedi ✔ · süre {time.perf_counter() - a6_t0:.1f} sn"
)


# %% [markdown]
# ## 6.10 · Power BI CSV dışa aktarımı ve geri okuma doğrulaması (D-22, D-23, D-113)
#
# Bu hücre, testi yeniden açmadan, yeni model fit etmeden ve önceki tabloları yeniden hesaplamadan `ADIM4_YEREL["cikti_klasoru"]` içine Power BI Desktop'ın Import modunda okuyacağı iki BOM'lu UTF-8 (`utf-8-sig`, ondalık ayırıcı nokta) CSV dosyası yazar: test haftası tahmin tablosu (`a6_tahmin_test.csv`) ve uzun biçimli karşılaştırma özeti (`a6_model_ozet.csv`) (D-22). Gerçek biniş `y` tam sayı sayım türünü korur; model tahminleri keyfi olarak yuvarlanmaz; düşük hacimli bölgelerdeki eksik sınıflandırıcı olasılıkları (`NaN`) yapay bir değerle doldurulmaz ve test verisi bulunmayan SMOTE/Q0,90 denemelerine sahte test satırı yazılmaz. İki CSV diske yazıldıktan hemen sonra geri okunarak satır/sütun sayısı, gerçek hedef toplamı (`Σy`), tarih/saat ve bölge veri tipleri ile sayısal değerlerin bellekteki kaynaklarla kayıpsız eşleştiği doğrulanır.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [6.10] Power BI CSV dışa aktarımı (ADIM4_YEREL["cikti_klasoru"]) ve
#        diskten geri okuma doğrulamaları
# Test yeniden açılmaz; model fit edilmez; önceki tablolar yeniden hesaplanmaz.
# ════════════════════════════════════════════════════════════════════════════
a6_t0 = time.perf_counter()

# 1) Ön koşullar ve değişmezlik denetimleri (S6, D-94, D-95)
assert A6_TEST_ACILDI is True and ADIM5_TEST_AC is True, "Önce 6.3–6.4 hücreleri çalışmalıdır (S6)."
assert all(
    a6_ad in globals()
    for a6_ad in ("a6_test", "a6_test_reg", "a6_test_sin", "dim_bolge", "ADIM4_YEREL")
), "6.3–6.4 tabloları veya Adım 4 bellek nesneleri (dim_bolge, ADIM4_YEREL) eksik."
assert "cikti_klasoru" in ADIM4_YEREL and str(ADIM4_YEREL["cikti_klasoru"]).strip() != "", (
    "ADIM4_YEREL['cikti_klasoru'] tanımlı olmalıdır (D-22)."
)
assert a6_ayar_izi_hesapla() == a6_ayar_izi, "6.10 öncesinde dondurulmuş ayar izi değişmiş (S6)."
assert json.dumps(CONFIG, sort_keys=True, default=str, ensure_ascii=False) == a6_config_izi, "CONFIG değişmiş."

a6_pbi_klasor = ADIM4_YEREL["cikti_klasoru"]
os.makedirs(a6_pbi_klasor, exist_ok=True)
a6_csv_kodlama = ADIM6_YEREL["csv_kodlama"]   # "utf-8-sig" (BOM'lu UTF-8; ondalık nokta)
a6_tol_610 = CONFIG["denetim"]["tolerans"]

# P9 kesinleşmiş Power BI dosya adları (ADIM6_YEREL["csv_dosyalari"] içindeki P1 taslak adları yerine)
a6_pbi_dosyalari = {
    "tahmin_test": "a6_tahmin_test.csv",   # CONFIG v1.3'e taşınacak
    "model_ozet": "a6_model_ozet.csv",     # CONFIG v1.3'e taşınacak
}
a6_tahmin_test_yol = os.path.join(a6_pbi_klasor, a6_pbi_dosyalari["tahmin_test"])
a6_model_ozet_yol = os.path.join(a6_pbi_klasor, a6_pbi_dosyalari["model_ozet"])

# ════════════════════════════════════════════════════════════════════════════
# A) a6_tahmin_test.csv · test haftası bölge × saat tahmin ve hata tablosu
#    Hata = tahmin − gerçek (D-15); y tam sayı sayım türünde; olasılıklar
#    düşük hacimde boş (NaN) kalır; tahminler keyfi yuvarlanmaz.
# ════════════════════════════════════════════════════════════════════════════
assert a6_test[a6_hedef].notna().all() and bool(
    ((a6_test[a6_hedef] >= 0) & (a6_test[a6_hedef] == np.floor(a6_test[a6_hedef]))).all()
), "a6_test[y] negatif olmayan tam sayı sayım türünde olmalıdır (D-01)."

a6_y_sayim = a6_test[a6_hedef].astype("int64")
a6_tah_b1 = a6_test["tah_B1"].astype("float64")
a6_tah_agac = a6_test["tah_reg_agac_ana"].astype("float64")
a6_tah_orman = a6_test["tah_reg_orman_ana"].astype("float64")

a6_tahmin_test_sutunlari = [
    "bolge", "zaman", "y",
    "tah_B1", "tah_B3", "tah_reg_agac", "tah_reg_orman",
    "hata_B1", "hata_B3", "hata_agac", "hata_orman",
    "yogun", "kalicilik",
    "olas_sin_agac", "etk_sin_agac",
    "olas_sin_orman", "etk_sin_orman",
]
a6_tah_b3 = a6_test["tah_B3"].astype("float64")   # v1.2 (A6-13a): en güçlü taban Model sayfasında da görünsün

a6_tahmin_test = pd.DataFrame({
    "bolge": a6_test[a6_bolge].astype("int64"),
    "zaman": pd.to_datetime(a6_test[a6_zaman]),
    "y": a6_y_sayim,
    "tah_B1": a6_tah_b1,
    "tah_B3": a6_tah_b3,
    "tah_reg_agac": a6_tah_agac,
    "tah_reg_orman": a6_tah_orman,
    "hata_B1": a6_tah_b1 - a6_y_sayim,             # tahmin − gerçek (D-15)
    "hata_B3": a6_tah_b3 - a6_y_sayim,             # tahmin − gerçek (D-15)
    "hata_agac": a6_tah_agac - a6_y_sayim,         # tahmin − gerçek (D-15)
    "hata_orman": a6_tah_orman - a6_y_sayim,       # tahmin − gerçek (D-15)
    "yogun": a6_test[a6_sinif].astype("int64"),
    "kalicilik": a6_test["kalicilik"].astype("int64"),
    "olas_sin_agac": a6_test["olas_sin_agac"].astype("float64"),     # düşük hacimde NaN korunur
    "etk_sin_agac": a6_test["etk_sin_agac"].astype("int64"),
    "olas_sin_orman": a6_test["olas_sin_orman"].astype("float64"),   # düşük hacimde NaN korunur
    "etk_sin_orman": a6_test["etk_sin_orman"].astype("int64"),
})[a6_tahmin_test_sutunlari]

assert not a6_tahmin_test.duplicated(["bolge", "zaman"]).any(), (
    "a6_tahmin_test içinde yinelenen (bolge, zaman) anahtarı var (GN-05)."
)
assert set(a6_tahmin_test["bolge"].unique()) <= set(dim_bolge[a6_bolge].astype("int64").unique()), (
    "a6_tahmin_test[bolge] değerleri dim_bolge[bolge] ile uyuşmuyor (Power BI *:1 ilişkisi bozulur)."
)

# ════════════════════════════════════════════════════════════════════════════
# B) a6_model_ozet.csv · P5 karşılaştırma tablolarının uzun biçimi
#    Sütunlar: gorev, yontem, kume, olcut, deger, ss
#    kume ∈ {'egitim', 'cv', 'R', 'test'} · SMOTE/Q0,90 için sahte test satırı YOK
# ════════════════════════════════════════════════════════════════════════════
a6_izinli_kumeler = {"egitim", "cv", "R", "test"}
a6_ozet_satirlar = []

a6_reg_esleme_610 = (
    ("egitim", "MAE",               "SON_egitim_MAE",         None),
    ("cv",     "MAE",               "CV_MAE_ort",             "CV_MAE_ss"),
    ("R",      "MAE",               "R_MAE_ort",              "R_MAE_ss"),
    ("test",   "MAE",               "test_MAE",               None),
    ("test",   "RMSE",              "test_RMSE",              None),
    ("test",   "isaretli_hata",     "test_isaretli_hata",     None),
    ("test",   "R2",                "test_R2",                None),
    ("test",   "B1_MAE_fark_yuzde", "test_B1_MAE_fark_yuzde", None),
)
for _, a6_r in a6_test_reg.iterrows():
    for a6_kume, a6_olcut, a6_deg_sut, a6_ss_sut in a6_reg_esleme_610:
        a6_deg = a6_r[a6_deg_sut]
        if pd.isna(a6_deg):
            continue   # Ölçülmeyen (ör. R1–R3 dışı varyant/taban) satırlar için sahte değer yazılmaz
        a6_ss = np.nan if a6_ss_sut is None else a6_r[a6_ss_sut]
        a6_ozet_satirlar.append({
            "gorev": "reg",
            "yontem": str(a6_r["yontem"]),
            "kume": a6_kume,
            "olcut": a6_olcut,
            "deger": float(a6_deg),
            "ss": np.nan if pd.isna(a6_ss) else float(a6_ss),
        })

a6_sin_esleme_610 = (
    ("egitim", "F2",            "SON_egitim_F2",      None),
    ("cv",     "F2",            "CV_F2_ort",          "CV_F2_ss"),
    ("R",      "F2",            "R_F2_ort",           "R_F2_ss"),
    ("test",   "F2",            "test_F2",            None),
    ("test",   "duyarlilik",    "test_duyarlilik",    None),
    ("test",   "kesinlik",      "test_kesinlik",      None),
    ("test",   "MCC",           "test_MCC",           None),
    ("test",   "PR_AUC_aktif",  "test_PR_AUC_aktif",  None),
    ("test",   "ROC_AUC_aktif", "test_ROC_AUC_aktif", None),
)
for _, a6_r in a6_test_sin.iterrows():
    for a6_kume, a6_olcut, a6_deg_sut, a6_ss_sut in a6_sin_esleme_610:
        a6_deg = a6_r[a6_deg_sut]
        if pd.isna(a6_deg):
            continue   # SMOTE ve Q0,90 test/SON hücreleri boş olduğundan sahte test değeri yazılmaz
        a6_ss = np.nan if a6_ss_sut is None else a6_r[a6_ss_sut]
        a6_ozet_satirlar.append({
            "gorev": "sin",
            "yontem": str(a6_r["yontem"]),
            "kume": a6_kume,
            "olcut": a6_olcut,
            "deger": float(a6_deg),
            "ss": np.nan if pd.isna(a6_ss) else float(a6_ss),
        })

a6_model_ozet = pd.DataFrame(
    a6_ozet_satirlar, columns=["gorev", "yontem", "kume", "olcut", "deger", "ss"]
)

# Model/metrik kaybı ve sahte test satırı kontrolü
a6_beklenen_yontemler = set(a6_test_reg["yontem"].astype(str)) | set(a6_test_sin["yontem"].astype(str))
a6_beklenen_olcutler = {a6_x[1] for a6_x in a6_reg_esleme_610} | {a6_x[1] for a6_x in a6_sin_esleme_610}
a6_cv_deneme_adlari = set(a6_test_sin.loc[a6_test_sin["grup"] == "cv_deneme", "yontem"].astype(str))

assert set(a6_model_ozet["kume"].unique()) <= a6_izinli_kumeler, (
    f"a6_model_ozet[kume] izin dışı değer içeriyor: {set(a6_model_ozet['kume'].unique()) - a6_izinli_kumeler}"
)
assert set(a6_model_ozet["yontem"].unique()) == a6_beklenen_yontemler, (
    f"a6_model_ozet içinde eksik yöntem var: {a6_beklenen_yontemler - set(a6_model_ozet['yontem'].unique())}"
)
assert a6_beklenen_olcutler <= set(a6_model_ozet["olcut"].unique()), (
    f"a6_model_ozet içinde eksik ölçüt var: {a6_beklenen_olcutler - set(a6_model_ozet['olcut'].unique())}"
)
assert a6_model_ozet[
    a6_model_ozet["yontem"].isin(a6_cv_deneme_adlari) & (a6_model_ozet["kume"] == "test")
].empty, "SMOTE veya Q0,90 için sahte test satırı üretilmemelidir."

# ════════════════════════════════════════════════════════════════════════════
# C) CSV DIŞA AKTARIMI (utf-8-sig, ondalık nokta) VE DİSKTEN GERİ OKUMA ASSERT'LERİ
# ════════════════════════════════════════════════════════════════════════════
a6_tahmin_test.to_csv(a6_tahmin_test_yol, index=False, encoding=a6_csv_kodlama, decimal=".")
a6_model_ozet.to_csv(a6_model_ozet_yol, index=False, encoding=a6_csv_kodlama, decimal=".")

assert os.path.isfile(a6_tahmin_test_yol) and os.path.getsize(a6_tahmin_test_yol) > 0, (
    f"{a6_tahmin_test_yol} diske yazılamadı."
)
assert os.path.isfile(a6_model_ozet_yol) and os.path.getsize(a6_model_ozet_yol) > 0, (
    f"{a6_model_ozet_yol} diske yazılamadı."
)

# Diskten geri okuma
a6_tahmin_test_oku = pd.read_csv(
    a6_tahmin_test_yol,
    encoding=a6_csv_kodlama,
    parse_dates=["zaman"],
)
a6_model_ozet_oku = pd.read_csv(
    a6_model_ozet_yol,
    encoding=a6_csv_kodlama,
)

# 1) a6_tahmin_test.csv geri okuma doğrulamaları (şekil, Σy, tipler, hatalar, NaN maskesi)
assert list(a6_tahmin_test_oku.columns) == a6_tahmin_test_sutunlari, (
    "Geri okunan a6_tahmin_test.csv sütun sırası/adları bellekten farklı."
)
assert a6_tahmin_test_oku.shape == a6_tahmin_test.shape and len(a6_tahmin_test_oku) == len(a6_test), (
    f"a6_tahmin_test.csv şekli uyuşmuyor: disk={a6_tahmin_test_oku.shape} vs bellek={a6_tahmin_test.shape}."
)
assert pd.api.types.is_integer_dtype(a6_tahmin_test_oku["bolge"]), (
    f"Geri okunan bolge sütunu tam sayı değil: {a6_tahmin_test_oku['bolge'].dtype}."
)
assert pd.api.types.is_datetime64_any_dtype(a6_tahmin_test_oku["zaman"]), (
    f"Geri okunan zaman sütunu datetime değil: {a6_tahmin_test_oku['zaman'].dtype}."
)
assert pd.api.types.is_integer_dtype(a6_tahmin_test_oku["y"]), (
    f"Geri okunan y sütunu tam sayı sayım türünü korumadı: {a6_tahmin_test_oku['y'].dtype}."
)
assert a6_tahmin_test_oku["bolge"].equals(a6_tahmin_test["bolge"]), "bolge sütunu CSV dönüşünde kayıp yaşadı."
assert a6_tahmin_test_oku["zaman"].equals(a6_tahmin_test["zaman"]), "zaman sütunu CSV dönüşünde kayıp yaşadı."
assert int(a6_tahmin_test_oku["y"].sum()) == int(a6_test[a6_hedef].sum()), (
    f"Gerçek hedef Σy uyuşmuyor: disk={int(a6_tahmin_test_oku['y'].sum())} vs bellek={int(a6_test[a6_hedef].sum())}."
)
for a6_tam_sut in ("y", "yogun", "kalicilik", "etk_sin_agac", "etk_sin_orman"):
    assert pd.api.types.is_integer_dtype(a6_tahmin_test_oku[a6_tam_sut]), (
        f"Geri okunan {a6_tam_sut} tam sayı tipinde değil."
    )
    assert a6_tahmin_test_oku[a6_tam_sut].equals(a6_tahmin_test[a6_tam_sut]), (
        f"{a6_tam_sut} sütunu CSV geri okumasında birebir eşleşmedi."
    )
for a6_ond_sut in (
    "tah_B1", "tah_reg_agac", "tah_reg_orman",
    "hata_B1", "hata_agac", "hata_orman",
    "olas_sin_agac", "olas_sin_orman",
):
    assert np.allclose(
        a6_tahmin_test_oku[a6_ond_sut].to_numpy(dtype=float),
        a6_tahmin_test[a6_ond_sut].to_numpy(dtype=float),
        atol=a6_tol_610,
        equal_nan=True,
    ), f"{a6_ond_sut} CSV geri okumasında tolerans ({a6_tol_610}) dışında saptı."

# Eksik model olasılıkları (düşük hacimli bölgeler) yapay değerle doldurulmamış olmalı
a6_dusuk_mask_610 = (a6_test["aktif"] == 0).to_numpy()
for a6_olas_sut in ("olas_sin_agac", "olas_sin_orman"):
    assert a6_tahmin_test_oku.loc[a6_dusuk_mask_610, a6_olas_sut].isna().all(), (
        f"{a6_olas_sut}: düşük hacimli satırlarda NaN korunmadı."
    )
    assert a6_tahmin_test_oku.loc[~a6_dusuk_mask_610, a6_olas_sut].notna().all(), (
        f"{a6_olas_sut}: aktif satırlarda beklenmeyen boş değer var."
    )

# Hata = tahmin − gerçek kimliği diskten okunan tabloda da doğrulanır
assert np.allclose(a6_tahmin_test_oku["hata_B1"], a6_tahmin_test_oku["tah_B1"] - a6_tahmin_test_oku["y"], atol=a6_tol_610)
assert np.allclose(a6_tahmin_test_oku["hata_agac"], a6_tahmin_test_oku["tah_reg_agac"] - a6_tahmin_test_oku["y"], atol=a6_tol_610)
assert np.allclose(a6_tahmin_test_oku["hata_orman"], a6_tahmin_test_oku["tah_reg_orman"] - a6_tahmin_test_oku["y"], atol=a6_tol_610)

# 2) a6_model_ozet.csv geri okuma doğrulamaları
assert list(a6_model_ozet_oku.columns) == ["gorev", "yontem", "kume", "olcut", "deger", "ss"], (
    "Geri okunan a6_model_ozet.csv sütunları beklenenden farklı."
)
assert a6_model_ozet_oku.shape == a6_model_ozet.shape, (
    f"a6_model_ozet.csv şekli uyuşmuyor: disk={a6_model_ozet_oku.shape} vs bellek={a6_model_ozet.shape}."
)
assert set(a6_model_ozet_oku["kume"].unique()) <= a6_izinli_kumeler, "Geri okunan kume değerleri izinli küme dışında."
assert a6_model_ozet_oku[["gorev", "yontem", "kume", "olcut"]].equals(
    a6_model_ozet[["gorev", "yontem", "kume", "olcut"]]
), "a6_model_ozet.csv metin anahtarları geri okumada değişmiş."
assert np.allclose(
    a6_model_ozet_oku["deger"].to_numpy(dtype=float),
    a6_model_ozet["deger"].to_numpy(dtype=float),
    atol=a6_tol_610,
    equal_nan=True,
), "a6_model_ozet.csv [deger] sütunu geri okumada tolerans dışında saptı."
assert np.allclose(
    a6_model_ozet_oku["ss"].to_numpy(dtype=float),
    a6_model_ozet["ss"].to_numpy(dtype=float),
    atol=a6_tol_610,
    equal_nan=True,
), "a6_model_ozet.csv [ss] sütunu geri okumada tolerans dışında saptı."

# 3) Dosya varlığı ve geri okuma özet tablosu (Power BI Desktop uygulaması burada çalıştırılmaz)
a6_csv_dogrulama_ozeti = pd.DataFrame([
    {
        "dosya": a6_tahmin_test_yol,
        "var": os.path.isfile(a6_tahmin_test_yol),
        "boyut_KB": round(os.path.getsize(a6_tahmin_test_yol) / 1024.0, 1),
        "satir": len(a6_tahmin_test_oku),
        "sutun": a6_tahmin_test_oku.shape[1],
        "hedef_toplam_disk": int(a6_tahmin_test_oku["y"].sum()),
        "hedef_toplam_bellek": int(a6_test[a6_hedef].sum()),
        "geri_okuma": "GEÇTİ ✔",
    },
    {
        "dosya": a6_model_ozet_yol,
        "var": os.path.isfile(a6_model_ozet_yol),
        "boyut_KB": round(os.path.getsize(a6_model_ozet_yol) / 1024.0, 1),
        "satir": len(a6_model_ozet_oku),
        "sutun": a6_model_ozet_oku.shape[1],
        "hedef_toplam_disk": np.nan,
        "hedef_toplam_bellek": np.nan,
        "geri_okuma": "GEÇTİ ✔",
    },
])

assert a6_ayar_izi_hesapla() == a6_ayar_izi, "6.10 sonrasında dondurulmuş ayar izi değişmiş (S6)."
assert json.dumps(CONFIG, sort_keys=True, default=str, ensure_ascii=False) == a6_config_izi, "CONFIG değişmiş."

print(
    f"✔ 6.10 CSV dışa aktarımı ve geri okuma denetimleri geçti · klasör: {a6_pbi_klasor}/ · "
    f"kodlama: {a6_csv_kodlama} · süre {time.perf_counter() - a6_t0:.2f} sn"
)
display(a6_csv_dogrulama_ozeti)
print("\n── a6_tahmin_test.csv ilk 3 satır (diskten geri okunan) ──")
display(a6_tahmin_test_oku.head(3))
print("\n── a6_model_ozet.csv ilk 6 satır (diskten geri okunan) ──")
display(a6_model_ozet_oku.head(6))

# 4) v1.1 · Colab oturumu kapanınca dosyalar silinir: iki CSV ve Adım 6 görselleri tek zip'te indirilir
import zipfile as a6_zipfile

a6_zip_yolu = os.path.join(a6_pbi_klasor, "adim6_ciktilar.zip")   # CONFIG v1.3'e taşınacak
assert len(a6_model_ozet) == int(a6_model_ozet_uzun["deger"].notna().sum()), "CSV'ye alınmamış ölçülmüş değer var (A6-13b)."
print(f"a6_model_ozet {len(a6_model_ozet)} satır · a6_model_ozet_uzun {len(a6_model_ozet_uzun)} satır: fark "
      f"{len(a6_model_ozet_uzun) - len(a6_model_ozet)} = uzun tablodaki ölçülmeyen (boş) hücreler (ör. tabanların ve CV denemelerinin R1–R3 ya da test hücreleri); "
      f"CSV'ye sahte değer yazılmaz (A6-13b).")
a6_zip_dosyalari = [a6_tahmin_test_yol, a6_model_ozet_yol, A6_TEST_KAYDI] + [
    os.path.join(CONFIG["veri"]["figur_klasoru"], a6_ad) for a6_ad in ADIM6_YEREL["figur_dosyalari"].values()
]
a6_zip_eksik = [a6_y for a6_y in a6_zip_dosyalari if not os.path.isfile(a6_y)]
assert not a6_zip_eksik, f"Zip'e girecek dosyalar eksik: {a6_zip_eksik} (6.6–6.8 görselleri önce üretilmeli)."
with a6_zipfile.ZipFile(a6_zip_yolu, "w", a6_zipfile.ZIP_DEFLATED) as a6_z:
    for a6_y in a6_zip_dosyalari:
        a6_z.write(a6_y, arcname=os.path.basename(a6_y))
with a6_zipfile.ZipFile(a6_zip_yolu) as a6_z:
    assert sorted(a6_z.namelist()) == sorted(os.path.basename(a6_y) for a6_y in a6_zip_dosyalari), "Zip içeriği eksik."
print(f"\nZip: {a6_zip_yolu} · {len(a6_zip_dosyalari)} dosya ({', '.join(os.path.basename(a6_y) for a6_y in a6_zip_dosyalari)})")
try:
    from google.colab import files as a6_colab_files  # Colab yerleşik modülü (ek kütüphane değil)
    a6_colab_files.download(a6_zip_yolu)
except ImportError:
    print(f"Colab ortamı algılanmadı; arşiv yerel yolda hazır: {os.path.abspath(a6_zip_yolu)}")


# %% [markdown]
# ## 6.11 · Adım 6 devir özeti ve son bütünlük denetimi (D-94, D-95)
#
# Bu hücre, Adım 6 boyunca üretilen tüm temel tabloların gerçek çalışma anı boyutlarını (`.shape`), D-26'nın üç koşuluna ait `GEÇTİ`/`GEÇMEDİ` hükümlerini, test haftasına tek açılış (1 bakış) kilidini, Power BI CSV dosya adlarını ve `CONFIG_SURUM` değerini 6–10 satırda özetler. Özet yazdırılmadan önce P1/P4'te kaydedilen `a6_ayar_izi` — `secilen_ayarlar`, `son_modeller` içindeki tüm modellerin `get_params()` parametreleri ve dondurulmuş `tau` eşikleri dahil — yeniden hesaplanarak test açılışından sonra hiçbir ayarın değişmediği doğrulanır (S6, D-94).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [6.11] Adım 6 devir özeti: a6_devir_ozeti() (6–10 satır · çalışma anı hesapları)
# Ayar izi (secilen_ayarlar + get_params + tau) ve CONFIG değişmezliği yeniden assert edilir.
# ════════════════════════════════════════════════════════════════════════════
def a6_devir_ozeti():
    """Adım 6 sonunda 6–10 satırlık devir özeti üretir; şekil, toplam ve hükümleri çalışma anında okur."""
    # 1) Test tek açılış, CONFIG ve dondurulmuş ayar izi (get_params + tau) son denetimleri (S6, D-94)
    assert A6_TEST_ACILDI is True and ADIM5_TEST_AC is True, "Test haftası 6.3'te tek kez açılmış olmalıdır (S6)."
    a6_test_bakis_sayisi = len(pd.read_csv(A6_TEST_KAYDI))   # v1.2 (A6-05): bu oturumun diskteki açılış kaydı
    assert a6_test_bakis_sayisi == 1, f"Bu oturumda test {a6_test_bakis_sayisi} kez açılmış (S6, D-94)."
    assert a6_model_izi_ayni(), "Son modellerden biri test açılışından sonra yeniden fit edilmiş (S6)."
    assert json.dumps(CONFIG, sort_keys=True, default=str, ensure_ascii=False) == a6_config_izi, (
        "CONFIG Adım 6 içinde değişmiş; değişiklik onay ve yeni sürüm gerektirir (D-95)."
    )
    a6_guncel_iz = a6_ayar_izi_hesapla()
    assert a6_guncel_iz == a6_ayar_izi, (
        "Dondurulmuş ayar izi (secilen_ayarlar / son_modeller.get_params() / tau) test açılışından sonra değişmiş (S6)."
    )
    # get_params() ve tau açık çapraz doğrulaması
    a6_iz_sozluk = json.loads(a6_guncel_iz)
    for a6_k, a6_m in son_modeller.items():
        assert json.dumps(a6_m["model"].get_params(), sort_keys=True, default=str) == json.dumps(
            a6_iz_sozluk["son_modeller"][a6_k]["params"], sort_keys=True, default=str
        ), f"{a6_k}: get_params() dondurulmuş izle uyuşmuyor."
        if a6_m["gorev"] == "sin":
            assert a6_m["tau"] == secilen_ayarlar["siniflandirma"][a6_k[4:]]["tau"], (
                f"{a6_k}: dondurulmuş tau değeri secilen_ayarlar ile uyuşmuyor (D-102)."
            )

    # 2) CSV varlık doğrulaması
    assert os.path.isfile(a6_tahmin_test_yol) and os.path.isfile(a6_model_ozet_yol), (
        "6.10 Power BI CSV dosyaları diskte bulunamadı."
    )

    # 3) 9 satırlık özet (6–10 satır aralığında; tüm .shape, hüküm ve sürüm çalışma anından)
    a6_sure_dk = (time.perf_counter() - a6_baslangic) / 60.0
    a6_d26 = a6_basari_hukmu_detay.reset_index(drop=True)
    a6_satirlar = [
        (
            f"CONFIG {CONFIG['CONFIG_SURUM']} · Adım 6 devir özeti · süre {a6_sure_dk:.1f} dk · "
            f"test haftasına bakış sayısı: {a6_test_bakis_sayisi} · "
            f"a6_ayar_izi (get_params + τ), model izi (A6-04) ve CONFIG değişmedi ✔"
        ),
        (
            f"Tablolar (CV/R/Test): a6_cv_taban_ozet={a6_cv_taban_ozet.shape}, "
            f"a6_saglamlik_ozet={a6_saglamlik_ozet.shape}, a6_test={a6_test.shape}, "
            f"a6_test_reg={a6_test_reg.shape}, a6_test_sin={a6_test_sin.shape}"
        ),
        (
            f"Tablolar (Hüküm/Kırılım/D-25): a6_basari_hukmu={a6_basari_hukmu.shape}, "
            f"a6_esitlik_ozet={a6_esitlik_ozet.shape}, a6_gunluk_test={a6_gunluk_test.shape}, "
            f"a6_surum_duyarlilik={a6_surum_duyarlilik.shape}"
        ),
        (
            f"Power BI CSV'leri ({ADIM4_YEREL['cikti_klasoru']}/): "
            f"{a6_pbi_dosyalari['tahmin_test']} {a6_tahmin_test.shape} | "
            f"{a6_pbi_dosyalari['model_ozet']} {a6_model_ozet.shape} (disk doğrulaması ✔)"
        ),
        (
            f"D-26 Koşul 1 ({a6_d26.loc[0, 'ölçüt']}): "
            f"değer={a6_d26.loc[0, 'değer']} | eşik={a6_d26.loc[0, 'eşik']} → {a6_d26.loc[0, 'sonuç']}"
        ),
        (
            f"D-26 Koşul 2 ({a6_d26.loc[1, 'ölçüt']}): "
            f"değer={a6_d26.loc[1, 'değer']} | eşik={a6_d26.loc[1, 'eşik']} → {a6_d26.loc[1, 'sonuç']}"
        ),
        (
            f"D-26 Koşul 3 ({a6_d26.loc[2, 'ölçüt']}): "
            f"değer={a6_d26.loc[2, 'değer']} | eşik={a6_d26.loc[2, 'eşik']} → {a6_d26.loc[2, 'sonuç']}"
        ),
        f"D-26 Hüküm: {a6_hukum_cumlesi}",
        (
            f"Onaylanan yeni kararlar (11 Aralık): D-150 (birincil={ADIM6_YEREL['birincil']}), "
            f"D-151 (D-25 bölge={a6_surum_sabit_bolge_kurali}), "
            f"D-152 (ROC/PR yalnız aktif), D-153 (b: pay 0 → 0, NaN yalnız payda 0)"
        ),
    ]
    assert 6 <= len(a6_satirlar) <= 10, f"Devir özeti 6–10 satır olmalıdır; üretilen={len(a6_satirlar)}."
    print("\n".join(a6_satirlar))


a6_devir_ozeti()
