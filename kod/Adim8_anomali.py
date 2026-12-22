# Adim8_anomali.py · BSM 429 · k1 · Adım 8: Anomali tespiti
# Bu dosya k1_ana_defter_v12.ipynb defterinin ilgili hücrelerinden aynen çıkarılmıştır (kod değiştirilmedi).
# Defterde önceki adımların hücreleri çalıştıktan sonra, aynı oturumda sırayla çalışır.
# "# %%" yeni kod hücresi, "# %% [markdown]" yeni metin hücresidir.

# %% [markdown]
# # Adım 8 · Anomali tespiti (H11)
#
# Şehir genelinde saatlik ve günlük binişin geçen haftanın aynı saatine göre olağan dışı sapmaları aranır; eşik yalnız 8–24 Ocak artıklarından (D-18, D-93). Yeni adlar `anm_` önekli; kararlar D-140 – D-143 (grupça onaylandı, 11 Aralık).

# %% [markdown]
# Adim8_anomali.py · BSM 429 Veri Madenciliği · k1 (Saatlik talep) · Adım 8: Anomali tespiti · v1.0
# Defterde Adım 7'nin (7.7) ardından yer alır. Yalnız Adım 2–4'ün nesnelerine dayanır (CONFIG, ham, dim_zaman, ADIM4_YEREL);
# Adım 5–7'nin hiçbir nesnesini okumaz. Her yeni üst düzey ad "anm_" ile başlar; tek istisna ADIM8_YEREL.
# Bu adımda alınan yeni kararlara dayanan değerler "# ONAYLANDI 11 Aralık: D-14x" ile işaretlidir.

# %% [markdown]
# ## 8.0 · Hazırlık ve dört soru (Yönerge Adım 8, Y3 madde 8)
#
# Bu hücre Adım 2–4'ün nesnelerinin bellekte olduğunu ve CONFIG'in v1.2 olduğunu denetler; CONFIG'te olmayan adları
# `ADIM8_YEREL`'de toplar (D-95). Yönergenin dört sorusu (D-18):
# **(1) Aranan aykırılık:** şehir genelinde bir saatteki (ve bir gündeki) toplam binişin, geçen haftanın aynı saatine göre
# beklenenden çok yüksek ya da çok düşük olması. **(2) Doğrulayacak karşılık:** resmî tatil takvimi (15 Ocak; 1 Ocak ısınma
# haftasında kaldığı için incelenemez, D-10) ve veri kesintisi listesi (D-02, D-100). **(3) Kaç satır:** 744 saat ve 31 gün;
# eşik 8–24 Ocak'ın artıklarından hesaplanır (sayıları kod yazdırır). **(4) Eşik:** yalnız 8–24 Ocak artıklarından
# 1,5 × ÇAA kuralı [H02/H03 aykırı değer satırı]; |z| > 3 kontrol olarak ayrıca uygulanır (D-18, D-93).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [8.0] Hazırlık: bellek ve CONFIG denetimi, ADIM8_YEREL
# ════════════════════════════════════════════════════════════════════════════
import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from IPython.display import display

anm_gereken = ("CONFIG", "ham", "dim_zaman", "ADIM4_YEREL")
anm_eksik = [a for a in anm_gereken if a not in globals()]
assert not anm_eksik, f"Adım 8 için gereken nesneler bellekte yok: {anm_eksik}. Defteri baştan çalıştırın (D-95)."
assert CONFIG["CONFIG_SURUM"] == "v1.2", f"CONFIG_SURUM = {CONFIG['CONFIG_SURUM']}; Adım 8 v1.2'ye göre yazıldı."

ADIM8_YEREL = {
    "gunluk_beklenen_gecikme_gun": 7,                       # D-18: günlük düzeyde "geçen haftanın aynı günü"
    "olay_kurali": "ayni_tarih_ayni_yon_ardisik_saat",      # ONAYLANDI 11 Aralık: D-140
    "z_ss_ddof": 1,                                         # ONAYLANDI 11 Aralık: D-143 (örneklem standart sapması)
    "bulgu_kurali": "caa_veya_z",                           # ONAYLANDI 11 Aralık: D-143 (ana kural ÇAA, z kontrol; ikisi ayrı bayrak)
    "bolge_duzeyi": False,                                  # ONAYLANDI 11 Aralık: D-142 (yapılmadı: süre)
    "yorum_siniflari": {                                    # ONAYLANDI 11 Aralık: D-141
        "kesinti": "hata adayı (veri kesintisi)",
        "tatil": "keşif (takvim: tatil)",
        "yanki": "yankı (bir hafta önceki olayın ters işaretli izi)",
        "aciklanamadi": "açıklanamadı, dış veri yok (D-26)",
    },
    "yon_etiketleri": {1: "yüksek", -1: "düşük"},
    "sutunlar": {"toplam": "toplam", "beklenen": "beklenen", "artik": "artik"},
    "csv_dosyalari": {"saatlik": "anm_saatlik.csv", "gunluk": "anm_gunluk.csv",
                      "dim_tarih": "dim_tarih.csv"},        # (Power BI, D-22)
    "figur_dosyalari": {"seri": "adim8_seri.png", "artik": "adim8_artik_esik.png"},
    "csv_kodlama": "utf-8-sig",                             # (Adım 4 ile aynı)
}

# Kısa adlar (CONFIG'ten; Adım 2–4'ün tol, bas, bit gibi kısa adlarına güvenilmez)
anm_bolge, anm_zaman, anm_hedef = CONFIG["sutunlar"]["bolge"], CONFIG["sutunlar"]["zaman"], CONFIG["sutunlar"]["hedef"]
anm_A = CONFIG["anomali"]
anm_tol = CONFIG["denetim"]["tolerans"]
anm_kova = pd.Timedelta(1, unit=CONFIG["veri"]["saat_kovasi"])
anm_esik_bas, anm_esik_bit = anm_A["esik_penceresi"]
anm_isinma_bas, anm_isinma_bit = CONFIG["bolme"]["isinma"]
anm_test_bas, anm_test_bit = CONFIG["bolme"]["test"]
anm_uygulama_bas, anm_uygulama_bit = anm_esik_bas, anm_test_bit          # eşik 8–31 Ocak'ın bütün saatlerine uygulanır
anm_tatiller = pd.to_datetime(list(CONFIG["takvim"]["tatil_gunleri"]))
anm_yanki_gunleri = pd.to_datetime(list(anm_A["yanki_gunleri"]))
anm_kesinti = pd.to_datetime(list(CONFIG["izgara"]["kesinti_saatleri"]))
anm_figur = CONFIG["veri"]["figur_klasoru"]
os.makedirs(anm_figur, exist_ok=True)

# D-19: bu adım hiçbir satırı silmez ve ham'ı değiştirmez → önce/sonra izi
anm_ham_iz = (ham.shape, float(ham[anm_hedef].sum()))
assert dim_zaman[anm_zaman].is_unique and len(dim_zaman) == ham[anm_zaman].nunique(), "dim_zaman saat başına tek satır olmalı (Adım 4)."
print(f"✔ 8.0 · CONFIG {CONFIG['CONFIG_SURUM']} · ham {ham.shape} · Σy = {anm_ham_iz[1]:,.0f} · dim_zaman {dim_zaman.shape}")
print(f"Eşik penceresi {anm_esik_bas:%d %b %H:%M} – {anm_esik_bit:%d %b %H:%M} · uygulama {anm_uygulama_bas:%d %b} – "
      f"{anm_uygulama_bit:%d %b} · beklenen gecikme {anm_A['beklenen_gecikme']} sa · kesinti saati {len(anm_kesinti)}")

# %% [markdown]
# ## 8.1 · Şehir geneli saatlik seri ve artık (D-18, D-07)
#
# Şehir geneli saatlik toplam `ham`'dan hesaplanır. Beklenen değer geçen haftanın aynı saatidir (B3 tabanı, gecikme 168):
# model tahmini kullanılmaz, çünkü eğitimde iyi uyan bir modelin artıkları dar çıkar ve fazla yanlış alarm üretir (D-18).
# 1–7 Ocak için beklenen değer yoktur (Aralık indirilmedi, D-91); bu saatler NaN kalır, doldurulmaz.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [8.1] anm_saatlik: toplam, beklenen (t − 168), artık
# ════════════════════════════════════════════════════════════════════════════
anm_S = ADIM8_YEREL["sutunlar"]
anm_saatlik = (ham.groupby(anm_zaman, as_index=False)[anm_hedef].sum()
               .rename(columns={anm_hedef: anm_S["toplam"]}).sort_values(anm_zaman).reset_index(drop=True))
anm_saatlik[anm_S["beklenen"]] = anm_saatlik[anm_S["toplam"]].shift(anm_A["beklenen_gecikme"])   # öğrenmez: geçmiş değer
anm_saatlik[anm_S["artik"]] = anm_saatlik[anm_S["toplam"]] - anm_saatlik[anm_S["beklenen"]]
anm_saatlik = anm_saatlik.merge(dim_zaman[[anm_zaman, "tarih", "saat", "gun_adi", "hafta_sonu", "tatil", "donem"]],
                                on=anm_zaman, how="left", validate="one_to_one")

# Assert'ler: 744 satır, tekil ve kesintisiz saat; Σ korunuyor; NaN beklenen tam olarak ısınma haftası
anm_beklenen_saatler = pd.date_range(ham[anm_zaman].min(), ham[anm_zaman].max(), freq=CONFIG["veri"]["saat_kovasi"])
assert len(anm_saatlik) == len(anm_beklenen_saatler) and anm_saatlik[anm_zaman].is_unique, "Saatlik seri tekil değil ya da eksik."
assert (anm_saatlik[anm_zaman].diff().dropna() == anm_kova).all(), "Saatlik seride boşluk var."
assert abs(anm_saatlik[anm_S["toplam"]].sum() - anm_ham_iz[1]) <= anm_tol * max(1.0, anm_ham_iz[1]), "Σ toplam ≠ Σ ham[y]."
anm_nan_saatler = anm_saatlik.loc[anm_saatlik[anm_S["beklenen"]].isna(), anm_zaman]
assert anm_nan_saatler.min() == anm_isinma_bas and anm_nan_saatler.max() == anm_isinma_bit \
    and len(anm_nan_saatler) == anm_A["beklenen_gecikme"], "Beklenen'in NaN olduğu saatler ısınma haftasıyla aynı değil (D-91)."
assert anm_saatlik[["tarih", "donem"]].notna().all().all(), "dim_zaman eşleşmesi eksik."
print(f"✔ 8.1 · anm_saatlik {anm_saatlik.shape} · beklenen NaN: {len(anm_nan_saatler)} saat "
      f"({anm_nan_saatler.min():%d %b} – {anm_nan_saatler.max():%d %b %H:%M}, ısınma)")

anm_fig, anm_ax = plt.subplots(figsize=(13, 4))
anm_ax.plot(anm_saatlik[anm_zaman], anm_saatlik[anm_S["toplam"]], lw=0.8, label="Gerçek (şehir geneli)")
anm_ax.plot(anm_saatlik[anm_zaman], anm_saatlik[anm_S["beklenen"]], lw=0.8, ls="--", label="Beklenen (geçen haftanın aynı saati)")
for anm_t in anm_tatiller:
    anm_ax.axvspan(anm_t, anm_t + pd.Timedelta(days=1), color="orange", alpha=0.25)
anm_ax.axvspan(anm_test_bas, anm_test_bit + anm_kova, color="grey", alpha=0.15, label="Test haftası")
anm_ax.set_title("Şehir geneli saatlik biniş · turuncu: tatil · gri: test haftası (eşik hesabına girmez)")
anm_ax.set_ylabel("biniş/saat")
anm_ax.legend(loc="upper left", fontsize=8)
plt.tight_layout()
plt.savefig(os.path.join(anm_figur, ADIM8_YEREL["figur_dosyalari"]["seri"]), bbox_inches="tight")
plt.show()

# %% [markdown]
# ## 8.2 · Eşik: yalnız 8–24 Ocak artıklarından (D-18, D-93, D-103)
#
# Q1 ve Q3 doğrusal ara değerle hesaplanır (D-103); alt = Q1 − 1,5·ÇAA, üst = Q3 + 1,5·ÇAA. Kontrol kuralı: aynı
# pencerenin ortalaması ve standart sapmasıyla z; |z| > 3. Test haftası (25–31 Ocak) eşiğin hesabına girmez, eşik oraya
# yalnız uygulanır (S6). Bu adım hiçbir modele ya da ayara sayı aktarmaz; betimseldir.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [8.2] Eşik ve z (uydur: 8–24 Ocak artıkları | uygula: 8–31 Ocak)
# ════════════════════════════════════════════════════════════════════════════
def anm_esik_hesapla(artiklar):
    """1,5 × ÇAA sınırları ve z için ort/ss; yalnız verilen artıklardan (D-18, D-103)."""
    q1, q3 = (artiklar.quantile(q, interpolation=CONFIG["siniflandirma"]["yuzdelik_yontemi"])
              for q in CONFIG["eda"]["caa_ceyrekleri"])
    caa = q3 - q1
    return {"n": int(artiklar.notna().sum()), "q1": q1, "q3": q3, "caa": caa,
            "alt": q1 - anm_A["caa_katsayisi"] * caa, "ust": q3 + anm_A["caa_katsayisi"] * caa,
            "ort": artiklar.mean(), "ss": artiklar.std(ddof=ADIM8_YEREL["z_ss_ddof"])}   # ONAYLANDI 11 Aralık: D-143 (ddof)


def anm_bayrakla(tablo, esik, zaman_sutunu, bas, bit):
    """Eşiği [bas, bit] içindeki satırlara uygular; dışarıdakiler NaN kalır (ısınma haftası incelenemez)."""
    icinde = tablo[zaman_sutunu].between(bas, bit) & tablo[anm_S["artik"]].notna()
    tablo["alt"], tablo["ust"] = esik["alt"], esik["ust"]
    tablo["z"] = np.where(icinde, (tablo[anm_S["artik"]] - esik["ort"]) / esik["ss"], np.nan)   # uygula
    caa = (tablo[anm_S["artik"]] < esik["alt"]) | (tablo[anm_S["artik"]] > esik["ust"])
    zb = tablo["z"].abs() > anm_A["z_esigi"]
    tablo["caa_bayragi"] = pd.array(np.where(icinde, caa.astype(int), pd.NA), dtype="Int64")
    tablo["z_bayragi"] = pd.array(np.where(icinde, zb.astype(int), pd.NA), dtype="Int64")
    tablo["anomali"] = pd.array(np.where(icinde, (caa | zb).astype(int), pd.NA), dtype="Int64")   # ONAYLANDI 11 Aralık: D-143
    yon = np.sign(tablo[anm_S["artik"]]).map(ADIM8_YEREL["yon_etiketleri"])
    tablo["yon"] = yon.where(tablo["anomali"].fillna(0).astype(bool))
    return tablo


anm_esik_artik = anm_saatlik.loc[anm_saatlik[anm_zaman].between(anm_esik_bas, anm_esik_bit), anm_S["artik"]]
anm_esik_zaman = anm_saatlik.loc[anm_esik_artik.index, anm_zaman]
assert anm_esik_zaman.max() <= anm_esik_bit and anm_esik_zaman.min() >= anm_esik_bas, "Eşik hesabına pencere dışı saat girdi (S6)."
assert anm_esik_artik.notna().all(), "Eşik penceresinde artığı boş saat var."
anm_esik = anm_esik_hesapla(anm_esik_artik)                    # uydur: 8–24 Ocak artıkları | uygula: 8–31 Ocak
anm_saatlik = anm_bayrakla(anm_saatlik, anm_esik, anm_zaman, anm_uygulama_bas, anm_uygulama_bit)

print(f"✔ 8.2 · eşik {anm_esik['n']} artıktan (en geç {anm_esik_zaman.max():%d %b %H:%M} ≤ pencere sonu)")
print(f"Q1 = {anm_esik['q1']:,.1f} · Q3 = {anm_esik['q3']:,.1f} · ÇAA = {anm_esik['caa']:,.1f} → "
      f"alt = {anm_esik['alt']:,.1f} · üst = {anm_esik['ust']:,.1f} biniş/saat")
print(f"z kontrolü: ort = {anm_esik['ort']:,.1f} · ss = {anm_esik['ss']:,.1f} (ddof = {ADIM8_YEREL['z_ss_ddof']}) · |z| > {anm_A['z_esigi']}")

# %% [markdown]
# ## 8.3 · Saatlik bulgular ve olaylar (D-18, D-19)
#
# ÇAA kuralını ya da z kuralını aşan saatler `anm_bulgular` tablosunda toplanır; iki bayrak ayrı sütunlardadır (D-143). Aynı tarihte, aynı yönde, art arda gelen saatler tek **olay** sayılır; arada tek normal saat varsa ayrı olaydır
# (D-140). Olay ve saat sayıları ayrı yazılır. Hiçbir satır silinmez, `ham` değişmez (D-19).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [8.3] anm_bulgular: işaretli saatler, bağlam sütunları, olay numarası
# ════════════════════════════════════════════════════════════════════════════
def anm_baglam_ekle(bulgular, tablo, zaman_sutunu, adim):
    """Doğrulama karşılıkları: tatil, yankı günü, bir hafta önce bilinen olay, kesinti (D-18, D-02)."""
    tarih = pd.to_datetime(bulgular[zaman_sutunu]).dt.normalize()
    bulgular["tatil"] = tarih.isin(anm_tatiller).astype(int)
    bulgular["yanki_gunu"] = tarih.isin(anm_yanki_gunleri).astype(int)
    bir_hafta_once = pd.to_datetime(bulgular[zaman_sutunu]) - adim
    isaretli = set(tablo.loc[tablo["anomali"].fillna(0).astype(bool), zaman_sutunu])
    bulgular["bilinen_olaydan_bir_hafta_sonra"] = (bir_hafta_once.isin(isaretli)
                                                   | bir_hafta_once.dt.normalize().isin(anm_tatiller)).astype(int)
    if zaman_sutunu == anm_zaman:
        bulgular["kesinti"] = bulgular[zaman_sutunu].isin(anm_kesinti).astype(int)
    else:
        bulgular["kesinti"] = tarih.isin(anm_kesinti.normalize()).astype(int)
    # D-141 şablonu (onaylandı 11 Aralık): kesinti → hata adayı; tatil → keşif; yankı → yankı; hiçbiri → açıklanamadı
    Y = ADIM8_YEREL["yorum_siniflari"]
    bulgular["yorum_taslagi"] = np.select(
        [bulgular["kesinti"] == 1, bulgular["tatil"] == 1,
         (bulgular["yanki_gunu"] == 1) | (bulgular["bilinen_olaydan_bir_hafta_sonra"] == 1)],
        [Y["kesinti"], Y["tatil"], Y["yanki"]], default=Y["aciklanamadi"])
    bulgular["yorum"] = "yorum ve sınıf: rapor, Bölüm 8.2 (D-141)"
    return bulgular


def anm_olaylari_numarala(bulgular, zaman_sutunu, adim):
    """D-140 (onaylandı 11 Aralık): aynı tarih + aynı yön + kesintisiz ardışık birim = 1 olay."""
    b = bulgular.sort_values(zaman_sutunu).reset_index(drop=True)
    yeni = ((b[zaman_sutunu].diff() != adim)
            | (b["tarih"] != b["tarih"].shift())
            | (b["yon"] != b["yon"].shift()))
    b["olay_no"] = yeni.cumsum().astype(int)
    return b


anm_bulgu_sutunlari = [anm_zaman, "tarih", "gun_adi", "saat", anm_S["toplam"], anm_S["beklenen"], anm_S["artik"], "z", "yon",
                       "caa_bayragi", "z_bayragi", "donem", "tatil", "yanki_gunu", "bilinen_olaydan_bir_hafta_sonra",
                       "kesinti", "yorum_taslagi", "yorum"]
anm_bulgular = anm_saatlik.loc[anm_saatlik["anomali"] == 1].drop(columns=["tatil"]).copy()
anm_bulgular = anm_baglam_ekle(anm_bulgular, anm_saatlik, anm_zaman, pd.Timedelta(hours=anm_A["beklenen_gecikme"]))
anm_bulgular = anm_olaylari_numarala(anm_bulgular, anm_zaman, anm_kova)
anm_bulgular = anm_bulgular[["olay_no"] + anm_bulgu_sutunlari]

anm_olaylar = (anm_bulgular.groupby("olay_no")
               .agg(baslangic=(anm_zaman, "min"), bitis=(anm_zaman, "max"), saat_sayisi=(anm_zaman, "size"),
                    yon=("yon", "first"), donem=("donem", "first"), artik_toplami=(anm_S["artik"], "sum"),
                    en_buyuk_abs_z=("z", lambda z: z.abs().max()), yorum_taslagi=("yorum_taslagi", "first"))
               .reset_index())

assert ham.shape == anm_ham_iz[0] and abs(float(ham[anm_hedef].sum()) - anm_ham_iz[1]) <= anm_tol * anm_ham_iz[1], \
    "ham değişti (D-19)."
print(f"✔ 8.3 · işaretli saat: {len(anm_bulgular)} (ÇAA: {int(anm_bulgular['caa_bayragi'].sum())}, "
      f"z: {int(anm_bulgular['z_bayragi'].sum())}, ikisi birden: "
      f"{int(((anm_bulgular['caa_bayragi'] == 1) & (anm_bulgular['z_bayragi'] == 1)).sum())}) · olay: {len(anm_olaylar)}")
print("Dönemlere göre saat:", anm_bulgular["donem"].value_counts().to_dict(), "· yön:", anm_bulgular["yon"].value_counts().to_dict())
display(anm_olaylar)

anm_fig, anm_ax = plt.subplots(figsize=(13, 4))
anm_g = anm_saatlik[anm_saatlik[anm_S["artik"]].notna()]
anm_ax.plot(anm_g[anm_zaman], anm_g[anm_S["artik"]], lw=0.7, color="steelblue", label="Artık (gerçek − beklenen)")
anm_ax.axhline(anm_esik["ust"], color="red", ls="--", lw=1, label="1,5 × ÇAA sınırları (8–24 Ocak)")
anm_ax.axhline(anm_esik["alt"], color="red", ls="--", lw=1)
anm_ax.scatter(anm_bulgular[anm_zaman], anm_bulgular[anm_S["artik"]], color="red", s=14, zorder=3, label="İşaretli saat")
anm_ax.axvspan(anm_test_bas, anm_test_bit + anm_kova, color="grey", alpha=0.15, label="Test haftası (yalnız uygulama)")
anm_ax.set_title("Saatlik artık ve eşik · eşik yalnız 8–24 Ocak artıklarından")
anm_ax.set_ylabel("biniş/saat")
anm_ax.legend(loc="lower left", fontsize=8)
plt.tight_layout()
plt.savefig(os.path.join(anm_figur, ADIM8_YEREL["figur_dosyalari"]["artik"]), bbox_inches="tight")
plt.show()

# %% [markdown]
# ## 8.4 · Günlük düzey (D-18: "sonra günlük toplamlarda")
#
# Aynı yöntem günlük toplamlara uygulanır: beklenen = 7 gün önceki aynı gün. Eşik yine yalnız 8–24 Ocak günlerinden
# hesaplanır; bu yalnız 17 günlük artık demektir, bu yüzden günlük eşik kararsız olabilir ve sonuçlar ihtiyatla okunur (D-24).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [8.4] anm_gunluk ve anm_gunluk_bulgular (uydur: 8–24 Ocak günleri | uygula: 8–31 Ocak)
# ════════════════════════════════════════════════════════════════════════════
anm_gun = pd.Timedelta(days=1)
anm_gunluk = (anm_saatlik.groupby("tarih", as_index=False)[anm_S["toplam"]].sum().sort_values("tarih").reset_index(drop=True))
anm_gunluk["tarih"] = pd.to_datetime(anm_gunluk["tarih"])
anm_gunluk[anm_S["beklenen"]] = anm_gunluk[anm_S["toplam"]].shift(ADIM8_YEREL["gunluk_beklenen_gecikme_gun"])
anm_gunluk[anm_S["artik"]] = anm_gunluk[anm_S["toplam"]] - anm_gunluk[anm_S["beklenen"]]
assert len(anm_gunluk) == anm_saatlik["tarih"].nunique() and (anm_gunluk["tarih"].diff().dropna() == anm_gun).all()
assert abs(anm_gunluk[anm_S["toplam"]].sum() - anm_ham_iz[1]) <= anm_tol * anm_ham_iz[1], "Günlük Σ ≠ Σ ham[y]."

anm_esik_g = anm_esik_hesapla(
    anm_gunluk.loc[anm_gunluk["tarih"].between(anm_esik_bas.normalize(), anm_esik_bit.normalize()), anm_S["artik"]])  # uydur: 8–24 Ocak günleri
anm_gunluk = anm_bayrakla(anm_gunluk, anm_esik_g, "tarih", anm_uygulama_bas.normalize(), anm_uygulama_bit.normalize())  # uygula: 8–31 Ocak
anm_gunluk = anm_gunluk.merge(
    dim_zaman.assign(tarih=pd.to_datetime(dim_zaman["tarih"]))
             .drop_duplicates("tarih")[["tarih", "gun_adi", "hafta_sonu", "tatil", "donem"]],
    on="tarih", how="left", validate="one_to_one")

anm_gunluk_bulgular = anm_gunluk.loc[anm_gunluk["anomali"] == 1].drop(columns=["tatil"]).copy()
anm_gunluk_bulgular = anm_baglam_ekle(anm_gunluk_bulgular, anm_gunluk, "tarih", pd.Timedelta(days=ADIM8_YEREL["gunluk_beklenen_gecikme_gun"]))
anm_gunluk_bulgular["saat"] = pd.NA
anm_gunluk_bulgular = anm_olaylari_numarala(anm_gunluk_bulgular.assign(**{anm_zaman: anm_gunluk_bulgular["tarih"]}), "tarih", anm_gun)
anm_gunluk_bulgular = anm_gunluk_bulgular[["olay_no"] + anm_bulgu_sutunlari]

print(f"✔ 8.4 · anm_gunluk {anm_gunluk.shape} · eşik {anm_esik_g['n']} günlük artıktan (az: eşik kararsız olabilir, D-24)")
print(f"alt = {anm_esik_g['alt']:,.0f} · üst = {anm_esik_g['ust']:,.0f} biniş/gün · z: ort = {anm_esik_g['ort']:,.0f}, "
      f"ss = {anm_esik_g['ss']:,.0f} · işaretli gün: {len(anm_gunluk_bulgular)}")
display(anm_gunluk_bulgular)

# %% [markdown]
# ## 8.5 · Doğrulama karşılaştırması ve "hata mı, keşif mi?" (D-18, D-26)
#
# Bulgular karşılıklarıyla yan yana konur: tatil (15 Ocak; 1 Ocak incelenemez), kesinti listesi ve yankı günleri (8 ve
# 22 Ocak). Sorulara kod cevap verir; yorumlar raporun 8.2 bölümündedir. Şablon (D-141): kesinti → "hata adayı";
# tatil → "keşif (takvim)"; yankı günü ya da bir hafta önce bilinen olay → "yankı"; hiçbiri → "açıklanamadı, dış veri
# yok (D-26)". Dış bir olay (hava, etkinlik) kaynaksız neden diye yazılmaz: "olası açıklama, doğrulanmadı".

# %%
# ════════════════════════════════════════════════════════════════════════════
# [8.5] anm_dogrulama: karşılıklar × bulgular
# ════════════════════════════════════════════════════════════════════════════
def anm_gun_ozeti(gun):
    """Bir gün için saatlik ve günlük bulgu özeti; beklenen yoksa 'incelenemez'."""
    gun = pd.Timestamp(gun).normalize()
    s = anm_saatlik[pd.to_datetime(anm_saatlik["tarih"]) == gun]
    g = anm_gunluk[anm_gunluk["tarih"] == gun]
    if s[anm_S["beklenen"]].isna().all():
        return {"incelenebilir": False, "saatlik_isaretli": np.nan, "saatlik_yon": "—", "gunluk_isaretli": np.nan,
                "gunluk_artik": np.nan, "gunluk_yon": "—"}
    b = anm_bulgular[pd.to_datetime(anm_bulgular["tarih"]) == gun]
    return {"incelenebilir": True, "saatlik_isaretli": len(b),
            "saatlik_yon": ", ".join(f"{k}: {v}" for k, v in b["yon"].value_counts().items()) or "—",
            "gunluk_isaretli": int(g["anomali"].fillna(0).iloc[0]), "gunluk_artik": float(g[anm_S["artik"]].iloc[0]),
            "gunluk_yon": g["yon"].iloc[0] if pd.notna(g["yon"].iloc[0]) else "—"}


anm_dogrulama = pd.DataFrame(
    [{"karsilik": "tatil", "gun": t, **anm_gun_ozeti(t)} for t in anm_tatiller]
    + [{"karsilik": "yankı günü", "gun": t, **anm_gun_ozeti(t)} for t in anm_yanki_gunleri])
anm_dogrulama["not"] = np.where(~anm_dogrulama["incelenebilir"], "ısınma haftası: beklenen değer yok (D-91, D-24 m.14)", "")
display(anm_dogrulama)

# Sorulara kod cevap verir (yorum metni raporda, Bölüm 8.2)
anm_t15 = anm_tatiller[anm_tatiller >= anm_esik_bas.normalize()]
anm_yanki_sonra = {t: t + pd.Timedelta(days=ADIM8_YEREL["gunluk_beklenen_gecikme_gun"]) for t in anm_t15}
for anm_t, anm_y in anm_yanki_sonra.items():
    anm_o_t, anm_o_y = anm_gun_ozeti(anm_t), anm_gun_ozeti(anm_y)
    anm_ters = (np.sign(anm_o_t["gunluk_artik"]) != np.sign(anm_o_y["gunluk_artik"])) if anm_o_t["incelenebilir"] and anm_o_y["incelenebilir"] else None
    print(f"{anm_t:%d %b} (tatil) bulgular arasında mı? saatlik {anm_o_t['saatlik_isaretli']} saat ({anm_o_t['saatlik_yon']}), "
          f"günlük {'evet' if anm_o_t['gunluk_isaretli'] else 'hayır'} (artık {anm_o_t['gunluk_artik']:+,.0f}).")
    print(f"{anm_y:%d %b} (bir hafta sonra) ters işaretli yankı var mı? günlük artık {anm_o_y['gunluk_artik']:+,.0f} → "
          f"{'işaret ters' if anm_ters else 'işaret aynı'}; saatlik {anm_o_y['saatlik_isaretli']} işaretli saat ({anm_o_y['saatlik_yon']}).")
print(f"Kesinti listesi: {len(anm_kesinti)} saat → {'hiçbir bulgu kesintiyle açıklanamaz' if len(anm_kesinti) == 0 else 'karşılaştır'} (D-02, D-100).")
print("Yorum sınıfları (saatlik):", anm_bulgular["yorum_taslagi"].value_counts().to_dict())

# %% [markdown]
# ## 8.6 · Bölge düzeyi (D-18: "süre kalırsa")
#
# Bölge düzeyinde anomali tespiti **yapılmadı, nedeni süre** (D-142). D-18 bunu "süre kalırsa" koşuluna bağladığı
# için kararla çelişmez. Yapılsaydı aynı yöntem aktif bölgelerin saatlik serilerine ayrı ayrı uygulanır, eşik yine yalnız
# 8–24 Ocak'tan hesaplanırdı; bölge sayısı kadar test yapıldığı için yanlış alarm sayısı da artardı [ders dışı].

# %%
# ════════════════════════════════════════════════════════════════════════════
# [8.6] Bölge düzeyi: yapılmadı (D-142, onaylandı 11 Aralık)
# ════════════════════════════════════════════════════════════════════════════
assert ADIM8_YEREL["bolge_duzeyi"] is False, "Bölge düzeyi analiz bu sürümde yazılmadı (D-142)."
print("8.6 · bölge düzeyi anomali tespiti yapılmadı (süre; D-18 'süre kalırsa', D-142).")

# %% [markdown]
# ## 8.7 · Power BI CSV'leri (D-22)
#
# Saatlik tablo (744 satır) `dim_zaman[zaman]`'a *:1 bağlanır. Günlük tablo saatlik zaman boyutunun tarih sütununa
# bağlanamaz (her tarih 24 kez geçer); bu yüzden ayrı ve tekil bir tarih boyutu (`dim_tarih`, 31 satır) yazılır. İki olgu
# tablosu birbirine bağlanmaz. Isınma haftasında anomali sütunu boştur (incelenemez), 0 değildir.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [8.7] anm_saatlik_tablo, anm_gunluk_tablo, anm_dim_tarih → CSV (utf-8-sig, ondalık nokta)
# ════════════════════════════════════════════════════════════════════════════
anm_ps = [anm_zaman, anm_S["toplam"], anm_S["beklenen"], anm_S["artik"], "alt", "ust", "z", "anomali", "yon"]
anm_saatlik_tablo = anm_saatlik[anm_ps].copy()
anm_gunluk_tablo = anm_gunluk[["tarih"] + anm_ps[1:]].copy()
anm_dim_tarih = anm_gunluk[["tarih", "gun_adi", "hafta_sonu", "tatil"]].copy()
assert anm_dim_tarih["tarih"].is_unique and len(anm_dim_tarih) == anm_saatlik["tarih"].nunique(), "dim_tarih tekil değil."
assert len(anm_saatlik_tablo) == len(dim_zaman) and set(anm_saatlik_tablo[anm_zaman]) == set(dim_zaman[anm_zaman]), \
    "Saatlik tablo dim_zaman ile birebir eşleşmeli (*:1)."

anm_klasor = ADIM4_YEREL["cikti_klasoru"]
os.makedirs(anm_klasor, exist_ok=True)
anm_csvler = {}
for anm_ad, anm_tablo in (("saatlik", anm_saatlik_tablo), ("gunluk", anm_gunluk_tablo), ("dim_tarih", anm_dim_tarih)):
    anm_yol = os.path.join(anm_klasor, ADIM8_YEREL["csv_dosyalari"][anm_ad])
    anm_tablo.to_csv(anm_yol, index=False, encoding=ADIM8_YEREL["csv_kodlama"])
    anm_geri = pd.read_csv(anm_yol, encoding=ADIM8_YEREL["csv_kodlama"])
    assert anm_geri.shape == anm_tablo.shape, f"{anm_yol} geri okunamadı."
    anm_csvler[anm_yol] = anm_tablo.shape
print("✔ 8.7 · CSV:", anm_csvler)
print("Power BI: (1) anm_saatlik.csv → dim_zaman[zaman] *:1 tek yönlü; (2) dim_tarih.csv yeni tablo; anm_gunluk.csv → "
      "dim_tarih[tarih] *:1; iki olgu tablosu birbirine bağlanmaz; (3) Sayfa 5: artık + alt/üst çizgi grafiği ve bulgular tablosu.")

# Colab oturumu kapanınca dosyalar silinir: üç CSV ve iki görsel tek zip'te indirilir (Adım 6 ile aynı yol)
import zipfile as anm_zipfile

anm_zip_yolu = os.path.join(anm_klasor, "adim8_ciktilar.zip")
anm_zip_dosyalari = list(anm_csvler) + [os.path.join(anm_figur, f) for f in ADIM8_YEREL["figur_dosyalari"].values()]
assert all(os.path.isfile(f) for f in anm_zip_dosyalari), "Zip'e girecek dosyalardan biri yok."
with anm_zipfile.ZipFile(anm_zip_yolu, "w", anm_zipfile.ZIP_DEFLATED) as anm_z:
    for anm_f in anm_zip_dosyalari:
        anm_z.write(anm_f, arcname=os.path.basename(anm_f))
print(f"✔ {anm_zip_yolu} ({len(anm_zip_dosyalari)} dosya)")
try:
    from google.colab import files as anm_files
    anm_files.download(anm_zip_yolu)
except ImportError:
    print("Colab dışında: zip yukarıdaki klasörde.")

# %% [markdown]
# ## 8.8 · Devir özeti
#
# Rapor ve devir notundaki sayılar bu çıktıdan alınır.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [8.8] anm_devir_ozeti()
# ════════════════════════════════════════════════════════════════════════════
def anm_devir_ozeti():
    assert ham.shape == anm_ham_iz[0] and abs(float(ham[anm_hedef].sum()) - anm_ham_iz[1]) <= anm_tol * anm_ham_iz[1], "ham değişti (D-19)."
    print(f"CONFIG {CONFIG['CONFIG_SURUM']} · Adım 8 devir özeti · ham değişmedi ✔")
    print(f"Tablolar: anm_saatlik {anm_saatlik.shape} · anm_bulgular {anm_bulgular.shape} · anm_olaylar {anm_olaylar.shape} · "
          f"anm_gunluk {anm_gunluk.shape} · anm_gunluk_bulgular {anm_gunluk_bulgular.shape} · anm_dogrulama {anm_dogrulama.shape}")
    print(f"Saatlik eşik ({anm_esik['n']} artık, 8–24 Ocak): alt {anm_esik['alt']:,.1f} · üst {anm_esik['ust']:,.1f} · "
          f"z ort {anm_esik['ort']:,.1f}, ss {anm_esik['ss']:,.1f}")
    print(f"Günlük eşik ({anm_esik_g['n']} artık): alt {anm_esik_g['alt']:,.0f} · üst {anm_esik_g['ust']:,.0f}")
    print(f"Bulgular: {len(anm_bulgular)} saat / {len(anm_olaylar)} olay (eğitim+doğrulama: "
          f"{int((anm_bulgular['donem'] != ADIM4_YEREL['donem_etiketleri']['test']).sum())} saat, test: "
          f"{int((anm_bulgular['donem'] == ADIM4_YEREL['donem_etiketleri']['test']).sum())} saat) · günlük: {len(anm_gunluk_bulgular)} gün")
    print(f"CSV ({ADIM4_YEREL['cikti_klasoru']}/): {', '.join(os.path.basename(k) for k in anm_csvler)} · "
          f"görseller: {', '.join(ADIM8_YEREL['figur_dosyalari'].values())}")
    print("Onaylanan yeni kararlar (11 Aralık): D-140 (olay kuralı), D-141 (yorum şablonu), D-142 (bölge düzeyi yok), D-143 (ÇAA ∪ z, ddof = 1)")


anm_devir_ozeti()

