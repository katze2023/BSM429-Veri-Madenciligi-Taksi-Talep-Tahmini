# Adim7_kumeleme.py · BSM 429 · k1 · Adım 7: Bölge kümelemesi
# Bu dosya k1_ana_defter_v12.ipynb defterinin ilgili hücrelerinden aynen çıkarılmıştır (kod değiştirilmedi).
# Defterde önceki adımların hücreleri çalıştıktan sonra, aynı oturumda sırayla çalışır.
# "# %%" yeni kod hücresi, "# %% [markdown]" yeni metin hücresidir.

# %% [markdown]
# # Adım 7 · Bölge kümelemesi (H10) · Adim7_kumeleme v1.0
#
# Bu adım, benzer talep profiline sahip aktif bölgeleri k-ortalamalar (k-means) ile gruplar (D-17). Analiz birimi
# bölgedir; öznitelikler yalnız kümeleme penceresinden (8–24 Ocak, CONFIG["kumeleme"]["pencere"]) hesaplanır,
# test haftası hiçbir hesaba girmez (D-93). Adım yalnız Adım 2–4'ün bıraktığı nesneleri okur; Adım 5–6 hiç
# çalışmamış olsa da hatasız çalışır. Bu adımın tanımladığı her üst düzey ad "kum_" ile başlar (tek istisna:
# ADIM7_YEREL). "# ONAYLANDI 11 Aralık: D-1xx" işaretli satırlar grubun 11 Aralık'ta onayladığı yeni kararlara dayanır.

# %% [markdown]
# ## 7.0 · Hazırlık
#
# Bu hücre Adım 2–4'ün nesnelerinin bellekte olduğunu ve CONFIG sürümünü denetler, sonra CONFIG'te olmayan
# ayarları ADIM7_YEREL sözlüğünde toplar (D-17, D-101). Hiçbir veri öğrenilmez.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [7.0] Hazırlık: gerekli nesneler, CONFIG sürümü, ADIM7_YEREL
# ════════════════════════════════════════════════════════════════════════════
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.metrics import (silhouette_score, calinski_harabasz_score,
                             davies_bouldin_score, adjusted_rand_score)

# 1) Adım 2–4'ten gelmesi gereken nesneler (yeniden oluşturulmaz)
kum_gerekli = ["CONFIG", "SUT", "ham", "temiz", "bolge_tablosu", "dusuk_hacim",
               "aktif_bolgeler", "hacim_katmani", "dim_bolge", "ADIM4_YEREL"]
kum_eksik = [ad for ad in kum_gerekli if ad not in globals()]
assert not kum_eksik, f"Bellekte eksik nesne: {kum_eksik}. Defteri baştan 'Tümünü çalıştır' ile çalıştırın (D-95)."
assert CONFIG["CONFIG_SURUM"] == "v1.2", f"Bu adım CONFIG v1.2 için yazıldı; bellekte {CONFIG['CONFIG_SURUM']}."
assert CONFIG["olcekleme"]["kumeleme"] == "z", "D-21: kümelemede z-skoru beklenir."
assert CONFIG["kumeleme"]["yalniz_aktif_bolgeler"], "D-17: yalnız aktif bölgeler kümelenir."

# 2) CONFIG'te olmayan ayarlar
ADIM7_YEREL = {
    "k_araligi": (2, 10),                         # ONAYLANDI 11 Aralık: D-136
    "n_init": 10,                                 # ONAYLANDI 11 Aralık: D-136 (H10 s.13–14: tek başlatma riskli)
    "dilim_etiketleri": ("pay_00_05", "pay_06_10", "pay_11_15", "pay_16_20", "pay_21_23"),
    "hafta_sonu_tanimi": "gunluk_ortalama_orani", # ONAYLANDI 11 Aralık: D-130 (seçenek: "binis_payi")
    "tatil_hesap_disi": True,                     # ONAYLANDI 11 Aralık: D-130 (15 Ocak ne hafta içi ne hafta sonu)
    "uzun_mesafe_medyandan_haric": True,          # ONAYLANDI 11 Aralık: D-131 (D-25 ile tutarlı)
    "k_siluet_fark_esigi": 0.02,                  # ONAYLANDI 11 Aralık: D-132
    "k_grup_secimi": None,                        # ONAYLANDI 11 Aralık: D-132 (None = siluet en yüksek k)
    "siluet_esigi_yapi_yok": 0.25,                # ONAYLANDI 11 Aralık: D-133
    "siluet_esigi_zayif": 0.50,                   # ONAYLANDI 11 Aralık: D-133
    "kucuk_kume_esigi": 5,                        # ONAYLANDI 11 Aralık: D-135 (Strava, D-23)
    "kumelenmedi_etiketi": "kumelenmedi",         # D-17, D-22
    "kume_adi_kalibi": "Küme {}",                 # küme adları raporda (Bölüm 7.3)
    "csv_dosyalari": {"dim": "kum_dim.csv", "profil": "kum_profil.csv"},  # D-22
}

# 3) Sık kullanılan kısa adlar (hepsi CONFIG'ten; "kum_" önekli)
kum_bas, kum_bit = CONFIG["kumeleme"]["pencere"]
kum_tol = CONFIG["denetim"]["tolerans"]
kum_bolge, kum_zaman, kum_y = SUT["bolge"], SUT["zaman"], SUT["hedef"]
kum_aktif = sorted(int(b) for b in aktif_bolgeler)
kum_havalimani = tuple(CONFIG["kumeleme"]["havalimani_bolgeleri"])
assert len(ADIM7_YEREL["dilim_etiketleri"]) == len(CONFIG["kumeleme"]["zaman_dilimleri"])

# 4) Ölçülmüş bilgi: havalimanı bölgeleri aktif mi? (varsayılmaz, yazdırılır)
for kum_b in kum_havalimani:
    print(f"Havalimanı bölgesi {kum_b}: {'aktif → kümelenir' if kum_b in kum_aktif else 'düşük hacimli → kümelenmez'}")
print(f"Kümeleme penceresi: {kum_bas} – {kum_bit} · aktif bölge: {len(kum_aktif)} · düşük hacimli: {len(dusuk_hacim)}")

# %% [markdown]
# ## 7.1 · Öznitelik tablosu (kum_ozellik)
#
# Bu hücre her aktif bölge için beş zaman dilimi payını, hafta sonu oranını, medyan yolculuk mesafesini ve
# havalimanı payını yalnız 8–24 Ocak'tan hesaplar (D-17, D-93). Toplam hacim ayrı bir sütunda tutulur ama
# kümelemeye girmez; girerse kümeler yalnız "büyük bölge / küçük bölge" ayrımına iner (D-17).
# Hafta sonu oranının tanımı (D-130) ve medyan mesafede 100 milden uzun kayıtların dışlanması (D-131) grupça
# 11 Aralık'ta onaylandı.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [7.1] Öznitelik tablosu: kum_ozellik (bir satır = bir aktif bölge)
# ════════════════════════════════════════════════════════════════════════════
# 1) Pencere içindeki ızgara hücreleri, yalnız aktif bölgeler
kum_izg = ham[(ham[kum_zaman] >= kum_bas) & (ham[kum_zaman] <= kum_bit)
              & ham[kum_bolge].isin(kum_aktif)].copy()
assert kum_izg[kum_y].notna().all(), "Pencerede NaN hedef var (kesinti saati?); pay hesabı tanımsız olur."
kum_izg["saat"] = kum_izg[kum_zaman].dt.hour
kum_izg["tarih"] = kum_izg[kum_zaman].dt.normalize()

# 2) Zaman dilimleri: 0–23'ü boşluksuz ve çakışmasız kapsıyor mu?
kum_dilimler = CONFIG["kumeleme"]["zaman_dilimleri"]
kum_kapsanan = [s for (a, b) in kum_dilimler for s in range(a, b + 1)]
assert sorted(kum_kapsanan) == list(range(24)), f"Dilimler 0–23'ü tam bir kez kapsamıyor: {kum_dilimler}"

# 3) Dilim payları: dilimdeki Σy / bölgenin penceredeki Σy
#    uydur: aktif bölgeler, 8–24 Ocak | uygula: aynı bölgeler (betimsel öznitelik, test haftası yok)
kum_toplam = kum_izg.groupby(kum_bolge)[kum_y].sum()
kum_paylar = pd.DataFrame(index=kum_toplam.index)
for kum_dilim_ad, (kum_a, kum_b) in zip(ADIM7_YEREL["dilim_etiketleri"], kum_dilimler):
    kum_dilim_toplam = kum_izg[kum_izg["saat"].between(kum_a, kum_b)].groupby(kum_bolge)[kum_y].sum()
    kum_paylar[kum_dilim_ad] = kum_dilim_toplam.reindex(kum_toplam.index, fill_value=0) / kum_toplam
assert (kum_toplam > 0).all(), f"Pencerede binişi olmayan aktif bölge: {kum_toplam[kum_toplam == 0].index.tolist()}"
assert np.allclose(kum_paylar.sum(axis=1), 1, atol=kum_tol), "Dilim payları 1'e eşit değil"

# 4) Hafta sonu oranı · ONAYLANDI 11 Aralık: D-130
#    (b) hafta sonu günlük ortalaması / hafta içi günlük ortalaması; tatil günleri (15 Ocak) hesap dışı
kum_gunler = pd.date_range(kum_bas.normalize(), kum_bit.normalize(), freq="D")
kum_tatil = set(pd.to_datetime(list(CONFIG["takvim"]["tatil_gunleri"])))
kum_hs_gun = [g for g in kum_gunler if g.dayofweek in CONFIG["takvim"]["hafta_sonu_gunleri"]]
kum_tatil_pencere = [g for g in kum_gunler if g in kum_tatil]
kum_hi_gun = [g for g in kum_gunler if g not in kum_hs_gun
              and not (ADIM7_YEREL["tatil_hesap_disi"] and g in kum_tatil)]
print(f"Pencerede {len(kum_gunler)} gün: hafta sonu {len(kum_hs_gun)} · hafta içi (hesaba giren) {len(kum_hi_gun)} · "
      f"tatil {[g.strftime('%d %b') for g in kum_tatil_pencere]} "
      f"({'hesap dışı' if ADIM7_YEREL['tatil_hesap_disi'] else 'hafta içi sayıldı'})")

kum_gunluk = kum_izg.groupby([kum_bolge, "tarih"])[kum_y].sum().unstack("tarih")  # bölge × gün Σy
if ADIM7_YEREL["hafta_sonu_tanimi"] == "gunluk_ortalama_orani":           # ONAYLANDI 11 Aralık: D-130 (b)
    kum_hi_ort = kum_gunluk[kum_hi_gun].mean(axis=1)
    assert (kum_hi_ort > 0).all(), f"Hafta içi binişi 0 olan bölge: {kum_hi_ort[kum_hi_ort == 0].index.tolist()}"
    kum_hafta_sonu = kum_gunluk[kum_hs_gun].mean(axis=1) / kum_hi_ort
else:                                                                       # seçenek (a): hafta sonu binişlerinin payı
    kum_hafta_sonu = kum_gunluk[kum_hs_gun].sum(axis=1) / kum_gunluk[kum_hs_gun + kum_hi_gun].sum(axis=1)

# 5) Kayıt düzeyindeki öznitelikler: temiz'den, biniş zamanı pencerede ve biniş bölgesi aktif olanlar
kum_saat = temiz[SUT["binis_zamani"]].dt.floor(CONFIG["veri"]["saat_kovasi"])
kum_kayit = temiz.loc[(kum_saat >= kum_bas) & (kum_saat <= kum_bit)
                      & temiz[SUT["binis_bolgesi"]].isin(kum_aktif),
                      [SUT["binis_bolgesi"], SUT["inis_bolgesi"], SUT["mesafe"]]]

#    Kontrol: temiz'deki pencere sayımı ham'daki Σy ile aynı mı (aynı kayıtlardan mı hesaplıyoruz?)
kum_kayit_say = kum_kayit.groupby(SUT["binis_bolgesi"]).size()
kum_kayit_say.index = kum_kayit_say.index.astype(int)
assert kum_kayit_say.reindex(kum_toplam.index, fill_value=0).astype(float).equals(kum_toplam.astype(float)), \
    "temiz'deki pencere sayımı ham'daki Σy ile tutmuyor"

#    Medyan mesafe · ONAYLANDI 11 Aralık: D-131 (> uzun_mesafe_mil kayıtlar medyana girmez; binişte sayılır, D-25)
kum_mesafe_maske = pd.Series(True, index=kum_kayit.index)
if ADIM7_YEREL["uzun_mesafe_medyandan_haric"]:
    kum_mesafe_maske = kum_kayit[SUT["mesafe"]] <= CONFIG["kayit_filtreleri"]["uzun_mesafe_mil"]
print(f"Medyan mesafeden çıkan (> {CONFIG['kayit_filtreleri']['uzun_mesafe_mil']} mil) kayıt: {(~kum_mesafe_maske).sum()}")
#    uydur: aktif bölgelerin 8–24 Ocak kayıtları | uygula: aynı bölgeler
kum_medyan = kum_kayit[kum_mesafe_maske].groupby(SUT["binis_bolgesi"])[SUT["mesafe"]].median()

#    Havalimanı payı: biniş ya da iniş bölgesi havalimanı olan yolculukların payı (Airport_fee kullanılmaz, D-17)
#    uydur: aktif bölgelerin 8–24 Ocak kayıtları | uygula: aynı bölgeler
kum_hv = (kum_kayit[SUT["binis_bolgesi"]].isin(kum_havalimani) | kum_kayit[SUT["inis_bolgesi"]].isin(kum_havalimani))
kum_hv_pay = kum_hv.groupby(kum_kayit[SUT["binis_bolgesi"]]).mean()
for kum_s in (kum_medyan, kum_hv_pay):
    kum_s.index = kum_s.index.astype(int)

# 6) Tablo: 8 öznitelik + ayrı tutulan hacim sütunları
kum_ozellik = kum_paylar.copy()
kum_ozellik["hafta_sonu_orani"] = kum_hafta_sonu
kum_ozellik["medyan_mesafe"] = kum_medyan
kum_ozellik["havalimani_payi"] = kum_hv_pay
kum_oznitelikler = list(kum_ozellik.columns)                 # yalnız bunlar kümelemeye girer
kum_ozellik["toplam_binis"] = kum_toplam                     # D-17: kümelemeye GİRMEZ, profile sonradan eklenir
kum_ozellik["saatlik_ort_binis"] = kum_izg.groupby(kum_bolge)[kum_y].mean()
kum_ozellik.index.name = kum_bolge
assert "toplam_binis" not in kum_oznitelikler and "saatlik_ort_binis" not in kum_oznitelikler

# 7) Assert'ler
assert len(kum_ozellik) == len(kum_aktif) and kum_ozellik.index.is_unique, "Satır sayısı / tekillik"
assert set(kum_ozellik.index) == set(kum_aktif), "kum_ozellik'in bölgeleri aktif bölgelerle aynı değil"
kum_nan = kum_ozellik[kum_ozellik.isna().any(axis=1)]
if len(kum_nan):
    print("NaN olan bölgeler ve sütunlar:")
    display(kum_nan[kum_nan.columns[kum_nan.isna().any()]])
assert not len(kum_nan), "kum_ozellik'te NaN var (yukarıdaki bölgeler); nedeni çözülmeden kümeleme yapılmaz."
for kum_b in kum_havalimani:
    if kum_b in kum_aktif:
        assert abs(kum_ozellik.loc[kum_b, "havalimani_payi"] - 1) <= kum_tol, f"Havalimanı bölgesi {kum_b}'de pay 1 değil"

display(kum_ozellik.describe().T.round(3))

# %% [markdown]
# ## 7.2 · Ölçekleme (z-skoru)
#
# k-ortalamalar uzaklık kullandığı için ölçeklenir; ölçeksiz uzaklıkta en büyük sütun (medyan mesafe)
# belirlerdi [O1, H10-sunum s.17]. Ölçekleyici aktif bölgelerin 8–24 Ocak profillerine katsız fit edilir (D-21);
# küme etiketi tahmin modeline girmediği için doğrulama günlerine sızmaz (D-17, S8). Hücre ölçek farkını
# görmek için ham sütunların standart sapmasını da yazdırır.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [7.2] z-skoru (D-21)
# ════════════════════════════════════════════════════════════════════════════
kum_olcekleyici = StandardScaler()
kum_X = kum_olcekleyici.fit_transform(kum_ozellik[kum_oznitelikler])   # uydur: aktif bölgeler, 8–24 Ocak | uygula: aynı tablo
kum_X_df = pd.DataFrame(kum_X, index=kum_ozellik.index, columns=kum_oznitelikler)

assert np.allclose(kum_X.mean(axis=0), 0, atol=1e-6) and np.allclose(kum_X.std(axis=0), 1, atol=1e-6)
print("Ölçeksiz standart sapmalar (en büyüğü uzaklığı belirlerdi):")
print(kum_ozellik[kum_oznitelikler].std().sort_values(ascending=False).round(3).to_string())

# %% [markdown]
# ## 7.3 · k seçimi (dirsek + siluet)
#
# Bu hücre k'yı ADIM7_YEREL["k_araligi"] içinde dolaşır; her k için SSE (inertia, dirsek), siluet,
# Calinski–Harabasz (↑) ve Davies–Bouldin (↓) hesaplar (D-17, K7). Seçim kuralı (D-132, onaylandı 11 Aralık):
# kod siluetin en yüksek olduğu k'yı seçer; siluet farkı 0,02'den küçük olan k'lar "aday" olarak yazdırılır ve
# grup yorumlanabilirlik gerekçesiyle bunlardan birini seçebilir [H10-sunum s.22, s.24, s.28]. Siluet 0,25'in
# altındaysa kum_ayrik_degil = True olur ve sonuç "bu veride belirgin ayrık segment yok" diye yazılır (D-133).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [7.3] k seçimi
# ════════════════════════════════════════════════════════════════════════════
def kum_yeniden_numarala(etiket, hacim):
    """D-134 (onaylandı 11 Aralık): kümeleri toplam hacme göre büyükten küçüğe 1, 2, … diye numaralar.
    Böylece numaralar her çalıştırmada aynıdır. etiket ve hacim aynı bölge index'ini taşır."""
    sira = hacim.groupby(etiket).sum().sort_values(ascending=False).index
    return etiket.map({eski: yeni for yeni, eski in enumerate(sira, start=1)}).astype(int)

kum_k_min, kum_k_max = ADIM7_YEREL["k_araligi"]
kum_satirlar, kum_etiketler = [], {}
for kum_ki in range(kum_k_min, kum_k_max + 2):                    # k_max + 1: komşu k kararlılığı için (7.4)
    kum_model = KMeans(n_clusters=kum_ki, n_init=ADIM7_YEREL["n_init"], random_state=CONFIG["tohum"])
    kum_et = kum_model.fit_predict(kum_X)                            # uydur: aktif bölgeler (ölçekli), 8–24 Ocak | uygula: aynı tablo
    kum_etiketler[kum_ki] = kum_yeniden_numarala(pd.Series(kum_et, index=kum_X_df.index), kum_ozellik["toplam_binis"])
    if kum_ki <= kum_k_max:
        kum_satirlar.append({"k": kum_ki, "SSE": kum_model.inertia_, "siluet": silhouette_score(kum_X, kum_et),
                             "calinski_harabasz": calinski_harabasz_score(kum_X, kum_et),
                             "davies_bouldin": davies_bouldin_score(kum_X, kum_et),
                             "en_kucuk_kume": int(np.bincount(kum_et).min())})
kum_k_tablo = pd.DataFrame(kum_satirlar).set_index("k")
kum_k_tablo["SSE_dusus_%"] = (-kum_k_tablo["SSE"].pct_change() * 100).round(1)   # dirseği okumak için
display(kum_k_tablo.round(3))

# Grafikler: dirsek ve siluet – k (aynı k ekseni, iki ayrı grafik; çift eksen yok)
kum_fig, kum_ax = plt.subplots(1, 2, figsize=(10, 3.6))
kum_ax[0].plot(kum_k_tablo.index, kum_k_tablo["SSE"], marker="o", color="#2a6fb0", lw=2)
kum_ax[0].set(title="Dirsek: SSE (inertia) – k", xlabel="k", ylabel="SSE")
kum_ax[1].plot(kum_k_tablo.index, kum_k_tablo["siluet"], marker="o", color="#2a6fb0", lw=2)
kum_ax[1].axhline(ADIM7_YEREL["siluet_esigi_yapi_yok"], color="#888", ls="--", lw=1)
kum_ax[1].set(title="Siluet – k (kesikli: 'ayrık segment yok' eşiği)", xlabel="k", ylabel="ortalama siluet")
for kum_a in kum_ax:
    kum_a.set_xticks(list(kum_k_tablo.index)); kum_a.grid(alpha=0.3)
plt.tight_layout()
Path(CONFIG["veri"]["figur_klasoru"]).mkdir(exist_ok=True)
kum_fig.savefig(Path(CONFIG["veri"]["figur_klasoru"]) / "adim7_k_secimi.png", dpi=150)
plt.show()

# k seçimi · ONAYLANDI 11 Aralık: D-132
kum_k_siluet = int(kum_k_tablo["siluet"].idxmax())
kum_adaylar = kum_k_tablo.index[kum_k_tablo["siluet"] >= kum_k_tablo["siluet"].max()
                                - ADIM7_YEREL["k_siluet_fark_esigi"]].tolist()
kum_k = kum_k_siluet if ADIM7_YEREL["k_grup_secimi"] is None else ADIM7_YEREL["k_grup_secimi"]
assert kum_k in kum_adaylar, f"Grubun seçtiği k={kum_k} aday listesinde değil ({kum_adaylar}); D-132'ye aykırı."
kum_siluet = float(kum_k_tablo.loc[kum_k, "siluet"])

# "Ayrık segment yok" bayrağı · ONAYLANDI 11 Aralık: D-133
kum_ayrik_degil = kum_siluet < ADIM7_YEREL["siluet_esigi_yapi_yok"]
kum_siluet_yorum = ("belirgin ayrık segment yok" if kum_ayrik_degil else
                    "zayıf ayrılmış; kararlılıkla birlikte yorumlanır" if kum_siluet < ADIM7_YEREL["siluet_esigi_zayif"]
                    else "makul ayrılmış")
print(f"Siluet en yüksek k = {kum_k_siluet} · aday k'lar (fark < {ADIM7_YEREL['k_siluet_fark_esigi']}): {kum_adaylar}")
print(f"Seçilen k = {kum_k} · siluet = {kum_siluet:.3f} → {kum_siluet_yorum} · kum_ayrik_degil = {kum_ayrik_degil}")

# %% [markdown]
# ## 7.4 · Kararlılık
#
# Bu hücre seçilen k'nın kümelerinin başlangıca, komşu k'ya ve yönteme bağlı olup olmadığını sınar (D-17, D-101,
# Yönerge Adım 7). (a) aynı k, farklı tohum (CONFIG["tohum_kararlilik"]) → ARI; (b) k−1 ve k+1 ile çapraz tablo:
# kümeler bölünüyor mu, birleşiyor mu; (c) aynı k ve aynı ölçekli veriyle Ward bağlantılı hiyerarşik kümeleme
# (agglomerative) → ARI. Hiyerarşik kümelemenin ayrıntısı H11'dedir, ders notu yok [ders dışı] (D-137).
# Her kümenin bölge sayısı yazdırılır; küçük kümeler Strava uyarısıyla işaretlenir (D-23). (d) Havalimanı
# bölgeleri çıkarılınca siluet yeniden hesaplanır: birkaç uç bölgenin siluet ortalamasını şişirip şişirmediği
# görülür; bu yalnız raporlanır, etiketleri değiştirmez (D-138, onaylandı 11 Aralık).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [7.4] Kararlılık
# ════════════════════════════════════════════════════════════════════════════
kum_etiket = kum_etiketler[kum_k].rename("kume")             # son etiketler: bölge → küme no (D-134 sırası)

# (a) Farklı başlangıç
kum_et_43 = KMeans(n_clusters=kum_k, n_init=ADIM7_YEREL["n_init"],
                   random_state=CONFIG["tohum_kararlilik"]).fit_predict(kum_X)  # uydur: aynı ölçekli tablo | uygula: aynı tablo
kum_ari_tohum = adjusted_rand_score(kum_etiket, kum_et_43)

# (b) Komşu k: satır = seçilen k'nın kümesi, sütun = komşu k'nın kümesi
kum_komsu = {}
for kum_kk in (kum_k - 1, kum_k + 1):
    if kum_kk >= 2:
        kum_komsu[kum_kk] = pd.crosstab(kum_etiket, kum_etiketler[kum_kk], rownames=[f"k={kum_k}"], colnames=[f"k={kum_kk}"])
        display(kum_komsu[kum_kk])

# (c) Farklı yöntem: Ward bağlantılı hiyerarşik kümeleme · ONAYLANDI 11 Aralık: D-137 [ders dışı, H11]
kum_et_ward = AgglomerativeClustering(n_clusters=kum_k, linkage="ward").fit_predict(kum_X)  # uydur: aynı ölçekli tablo | uygula: aynı tablo
kum_ari_ward = adjusted_rand_score(kum_etiket, kum_et_ward)
display(pd.crosstab(kum_etiket, kum_et_ward, rownames=["k-ortalamalar"], colnames=["Ward"]))

# Küme büyüklükleri ve Strava işareti · ONAYLANDI 11 Aralık: D-135
kum_boyut = kum_etiket.value_counts().sort_index().rename("bolge_sayisi")
kum_kucuk = kum_boyut[kum_boyut < ADIM7_YEREL["kucuk_kume_esigi"]].index.tolist()
print(f"ARI (tohum {CONFIG['tohum']} ↔ {CONFIG['tohum_kararlilik']}): {kum_ari_tohum:.3f} · "
      f"ARI (k-ortalamalar ↔ Ward): {kum_ari_ward:.3f}")
print("Küme başına bölge sayısı:", kum_boyut.to_dict())
print(f"Küçük küme (< {ADIM7_YEREL['kucuk_kume_esigi']} bölge, D-23 Strava): {kum_kucuk if kum_kucuk else 'yok'}")
assert kum_boyut.sum() == len(kum_aktif)

# (d) Duyarlılık: havalimanı bölgeleri çıkarılınca siluet ne oluyor? · ONAYLANDI 11 Aralık: D-138
#     Havalimanı payı 1 olan birkaç bölge kendi başına küçük bir küme kurup siluet ortalamasını şişirebilir.
#     Bu kontrol yalnız raporlanır; kum_etiket'i değiştirmez.
kum_hv_disi = kum_ozellik.index[~kum_ozellik.index.isin(kum_havalimani)]
kum_X_hvd = StandardScaler().fit_transform(kum_ozellik.loc[kum_hv_disi, kum_oznitelikler])  # uydur: havalimanı dışı aktif bölgeler, 8–24 Ocak | uygula: aynı tablo
kum_siluet_hvd = pd.Series({k: silhouette_score(kum_X_hvd, KMeans(n_clusters=k, n_init=ADIM7_YEREL["n_init"],
                            random_state=CONFIG["tohum"]).fit_predict(kum_X_hvd))  # uydur: aynı tablo | uygula: aynı tablo
                            for k in range(kum_k_min, kum_k_max + 1)}, name="siluet_havalimani_disi")
display(pd.concat([kum_k_tablo["siluet"], kum_siluet_hvd], axis=1).round(3))
print(f"Havalimanı dışı {len(kum_hv_disi)} bölgede siluet en yüksek k = {int(kum_siluet_hvd.idxmax())} "
      f"(siluet {kum_siluet_hvd.max():.3f}); tüm aktif bölgelerde k = {kum_k} (siluet {kum_siluet:.3f}).")

# %% [markdown]
# ## 7.5 · Küme profilleri
#
# Bu hücre her kümeyi ham birimdeki ortalamalarıyla özetler, hacmi burada ekler ve ilçe ile hacim katmanı
# dağılımını verir (D-17). Isı haritası ölçekli değerle (z-skor ortalaması), metin ham değerle verilir; ısı
# haritası yalnız "hangi küme hangi öznitelikte ortalamadan ne kadar uzak" sorusunu cevaplar. Kod her küme için ölçülen
# değerlerden bir profil cümlesi üretir; rapordaki küme adları bu cümlelere dayanır (Bölüm 7.3). Küme etiketi tahmin modeline girmez,
# bu yüzden doğrulama ve test günlerine bilgi taşımaz (D-17, S8).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [7.5] Profiller: kum_profil, ısı haritası, profil cümleleri
# ════════════════════════════════════════════════════════════════════════════
kum_df = kum_ozellik.join(kum_etiket)

# 1) Ham birimde profil tablosu
kum_profil = kum_df.groupby("kume").agg(
    bolge_sayisi=("toplam_binis", "size"),
    **{e: (e, "mean") for e in ADIM7_YEREL["dilim_etiketleri"]},
    hafta_sonu_orani=("hafta_sonu_orani", "mean"),
    medyan_mesafe_medyani=("medyan_mesafe", "median"),
    havalimani_payi=("havalimani_payi", "mean"),
    toplam_binis=("toplam_binis", "sum"),
    saatlik_ort_binis_bolge_basina=("saatlik_ort_binis", "mean"),
)
kum_profil["binis_payi_%"] = 100 * kum_profil["toplam_binis"] / kum_profil["toplam_binis"].sum()
assert kum_profil["bolge_sayisi"].sum() == len(kum_aktif)
assert abs(kum_profil["toplam_binis"].sum() - kum_toplam.sum()) <= kum_tol
display(kum_profil.round(3))

# 2) İlçe ve hacim katmanı dağılımı
kum_ilce = pd.crosstab(kum_df["kume"], bolge_tablosu.set_index(kum_bolge)[SUT["ilce"]].reindex(kum_df.index))
kum_katman = pd.crosstab(kum_df["kume"], hacim_katmani.reindex(kum_df.index).rename("hacim_katmani"))
display(kum_ilce); display(kum_katman)

# 3) Isı haritası: küme × öznitelik, z-skor ortalaması (ıraksak renk, 0 = nötr)
kum_z_ort = kum_X_df.join(kum_etiket).groupby("kume").mean()
kum_sinir = max(1.0, float(np.abs(kum_z_ort.values).max()))
kum_fig2, kum_ax2 = plt.subplots(figsize=(10, 0.6 * kum_k + 1.8))
kum_im = kum_ax2.imshow(kum_z_ort.values, cmap="RdBu_r", vmin=-kum_sinir, vmax=kum_sinir, aspect="auto")
kum_ax2.set_xticks(range(len(kum_oznitelikler))); kum_ax2.set_xticklabels(kum_oznitelikler, rotation=30, ha="right")
kum_ax2.set_yticks(range(kum_k))
kum_ax2.set_yticklabels([f"Küme {c} ({kum_boyut[c]} bölge)" for c in kum_z_ort.index])
for kum_i in range(kum_z_ort.shape[0]):
    for kum_j in range(kum_z_ort.shape[1]):
        kum_z = kum_z_ort.values[kum_i, kum_j]
        kum_ax2.text(kum_j, kum_i, f"{kum_z:.1f}", ha="center", va="center", fontsize=8,
                     color="white" if abs(kum_z) > 0.6 * kum_sinir else "black")   # koyu hücrede okunur yazı
kum_ax2.set_title("Küme profilleri: özniteliklerin z-skor ortalaması (0 = aktif bölgelerin ortalaması)")
plt.colorbar(kum_im, ax=kum_ax2, label="z")
plt.tight_layout()
kum_fig2.savefig(Path(CONFIG["veri"]["figur_klasoru"]) / "adim7_kume_isi_haritasi.png", dpi=150)
plt.show()

# 4) En büyük 3 bölge ve profil cümlesi (ham birimde)
kum_etiket_adi = dim_bolge.set_index(kum_bolge)["bolge_etiketi"]
kum_dilim_adlari = dict(zip(ADIM7_YEREL["dilim_etiketleri"], [f"{a:02d}–{b:02d}" for a, b in kum_dilimler]))
for kum_c, kum_p in kum_profil.iterrows():
    kum_ust3 = kum_df[kum_df["kume"] == kum_c]["toplam_binis"].nlargest(3).index
    kum_baskin = max(ADIM7_YEREL["dilim_etiketleri"], key=lambda e: kum_z_ort.loc[kum_c, e])  # ortalamaya göre en fazla öne çıkan dilim
    print(f"Küme {kum_c} · {int(kum_p['bolge_sayisi'])} bölge · binişin %{kum_p['binis_payi_%']:.1f}'i · "
          f"en büyük 3: {', '.join(kum_etiket_adi.reindex(kum_ust3).tolist())}")
    kum_hs_metin = (f"hafta sonu günlük binişi hafta içinin {kum_p['hafta_sonu_orani']:.2f} katı"
                if ADIM7_YEREL["hafta_sonu_tanimi"] == "gunluk_ortalama_orani"
                else f"binişlerinin %{100 * kum_p['hafta_sonu_orani']:.0f}'i hafta sonunda")
    print(f"   Profil: binişleri en çok {kum_dilim_adlari[kum_baskin]} diliminde öne çıkan (payı %{100 * kum_p[kum_baskin]:.0f}), "
          f"{kum_hs_metin}, medyan yolculuğu {kum_p['medyan_mesafe_medyani']:.1f} mil, "
          f"havalimanı payı %{100 * kum_p['havalimani_payi']:.0f} olan bölgeler")
if kum_ayrik_degil:
    print("UYARI: siluet eşiğin altında (D-133). Yukarıdaki profiller segment hikâyesi olarak yazılmaz; "
          "sonuç 'bu veride belirgin ayrık segment yok' olarak raporlanır (D-17).")

# %% [markdown]
# ## 7.6 · Power BI çıktısı (kum_dim, kum_profil)
#
# Bu hücre 263 bölgenin hepsine bir küme değeri veren kum_dim tablosunu kurar: aktif bölgelerde küme no, düşük
# hacimlilerde "kumelenmedi" (D-17, D-22). kum_dim ve kum_profil, Adım 4'ün klasörüne utf-8-sig ve ondalık
# noktayla yazılır, diskten geri okunup sınanır. Power BI'da kum_dim dim_bolge'ye Power Query'de birleştirilir
# (D-139, onaylandı 11 Aralık).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [7.6] Power BI çıktısı
# ════════════════════════════════════════════════════════════════════════════
kum_etk = ADIM7_YEREL["kumelenmedi_etiketi"]
kum_dim = pd.DataFrame({kum_bolge: dim_bolge[kum_bolge].astype(int).sort_values().to_numpy()})
kum_dim["kume"] = kum_dim[kum_bolge].map(kum_etiket.astype(str)).fillna(kum_etk)
kum_dim["kume_adi"] = [kum_etk if c == kum_etk else ADIM7_YEREL["kume_adi_kalibi"].format(c) for c in kum_dim["kume"]]

assert kum_dim[kum_bolge].is_unique, "kum_dim'de bölge tekrarı var"
assert len(kum_dim) == len(dim_bolge) == len(bolge_tablosu), "kum_dim 263 satır olmalı"
assert (kum_dim["kume"] == kum_etk).sum() == len(dusuk_hacim), "'kumelenmedi' sayısı düşük hacimli bölge sayısına eşit değil"
assert set(kum_dim.loc[kum_dim["kume"] == kum_etk, kum_bolge]) == set(int(b) for b in dusuk_hacim)

# Yazma: Adım 4'ün çıktı klasörü, BOM'lu UTF-8, ondalık nokta
kum_klasor = Path(ADIM4_YEREL["cikti_klasoru"]); kum_klasor.mkdir(parents=True, exist_ok=True)
kum_yollar = {ad: kum_klasor / dosya for ad, dosya in ADIM7_YEREL["csv_dosyalari"].items()}
kum_dim.to_csv(kum_yollar["dim"], index=False, encoding="utf-8-sig")
kum_profil.reset_index().to_csv(kum_yollar["profil"], index=False, encoding="utf-8-sig", float_format="%.6f")

# Diskten geri okuma denetimi
kum_geri = pd.read_csv(kum_yollar["dim"], encoding="utf-8-sig", dtype={"kume": str})
assert kum_geri.shape == kum_dim.shape and (kum_geri["kume"] == kum_dim["kume"]).all()
assert pd.read_csv(kum_yollar["profil"], encoding="utf-8-sig")["bolge_sayisi"].sum() == len(kum_aktif)
print({ad: str(y) for ad, y in kum_yollar.items()})

try:                                                           # Colab'da indirilebilir ver; Colab dışında atlanır
    from google.colab import files as kum_files
    for kum_yol in kum_yollar.values():
        kum_files.download(str(kum_yol))
except ImportError:
    print("Colab dışında: dosyalar yukarıdaki klasörde.")

# %% [markdown]
# ## 7.7 · Devir özeti
#
# Bu hücre Adım 7'nin bıraktığı nesnelerin gerçek boyutlarını, seçilen k'yı, siluet ve ARI değerlerini ve CSV
# adlarını yazdırır; devir notu bu çıktıdan doldurulur. Ad, öbür adımların devir_ozeti fonksiyonlarıyla
# çakışmasın diye "kum_" önekiyle verildi.

# %%
# ════════════════════════════════════════════════════════════════════════════
# [7.7] Devir özeti
# ════════════════════════════════════════════════════════════════════════════
def kum_devir_ozeti():
    print(f"CONFIG {CONFIG['CONFIG_SURUM']} · Adım 7 (kümeleme) devir özeti · pencere {kum_bas:%d %b} – {kum_bit:%d %b %H:%M}")
    for ad, nesne in [("kum_ozellik", kum_ozellik), ("kum_profil", kum_profil), ("kum_dim", kum_dim)]:
        print(f"  {ad:<12} shape={nesne.shape} · sütunlar={list(nesne.columns)}")
    print(f"  k = {kum_k} (siluet en yüksek k = {kum_k_siluet}; adaylar {kum_adaylar}) · siluet = {kum_siluet:.3f} "
          f"→ {kum_siluet_yorum} · kum_ayrik_degil = {kum_ayrik_degil}")
    print(f"  ARI tohum {CONFIG['tohum']}↔{CONFIG['tohum_kararlilik']} = {kum_ari_tohum:.3f} · ARI k-ortalamalar↔Ward = {kum_ari_ward:.3f}")
    print(f"  havalimanı dışı siluet en yüksek k = {int(kum_siluet_hvd.idxmax())} ({kum_siluet_hvd.max():.3f}) · D-138 duyarlılığı")
    print(f"  küme başına bölge: {kum_boyut.to_dict()} · küçük küme (D-135): {kum_kucuk if kum_kucuk else 'yok'}")
    print(f"  CSV: {[p.name for p in kum_yollar.values()]} → {kum_klasor}")
    print(f"  ADIM7_YEREL (CONFIG dışı yerel ayarlar, {len(ADIM7_YEREL)} alan): {list(ADIM7_YEREL)}")

kum_devir_ozeti()

