# GİRDİLER: config_denetim v1.1 · Veri Sözleşmesi v1.1 · Karar Günlüğü v2.3 · devir_Adim-2 · devir_Adim-3 · Adim2_veri_anlayisi v1.2 · Adim3_on_isleme v1.2 · P10 denetimleri (Adım 2, Adım 3) · v1.1 kaynakları: config_denetim v1.0 · Veri Sözleşmesi v1.0 · Grup kararları 2026-12-08 · Karar Günlüğü v2 · VeriProfilKarti (sürüm belirtilmedi) · KuralDefteri v1.1
# config_denetim_v1.2.py · config_denetim_v1.2.ipynb ile aynı kod

# %% [markdown]
# GİRDİLER: config_denetim v1.1 · Veri Sözleşmesi v1.1 · Karar Günlüğü v2.3 · devir_Adim-2 · devir_Adim-3 · Adim2_veri_anlayisi v1.2 · Adim3_on_isleme v1.2 · P10 denetimleri (Adım 2, Adım 3) · v1.1 kaynakları: config_denetim v1.0 · Veri Sözleşmesi v1.0 · Grup kararları 2026-12-08 · Karar Günlüğü v2 · VeriProfilKarti (sürüm belirtilmedi) · KuralDefteri v1.1
#
# # Veri Sözleşmesi v1.2 · CONFIG · denetim · BSM 429 · k1 (Saatlik talep)
#
# Bu defter, Veri Sözleşmesi'ni (data contract) kodda tek yere bağlar. Ana defterin **en üstüne** sırayla
# [1] CONFIG, [2] değişiklik günlüğü ve [3] `sozlesme_denetimi` hücrelerini koyun. [4] ve [5] yalnız
# denetimin kendisini sınar (testin testi); ana defterde bir kez çalışması yeterlidir.
#
# | Hücre | İçerik | Çıktı no |
# |---|---|---|
# | [1] | `CONFIG` sözlüğü, her alanın yanında karar ID'si; `# ONAYLANDI 2026-12-08: D-1xx` = onaylanan YENİ KARAR | 2, 5 |
# | [2] | `DEGISIKLIK_GUNLUGU` (tarih · alan · eski → yeni · karar · gerekçe · yeniden çalıştırılacak adımlar) | 5 |
# | [3] | `sozlesme_denetimi(df, asama, ...)`: `ham_izgara` / `ozellikli` / `bolunmus`, 48 kodlu kontrol · v1.1: `model_girdisi_denetimi(X)` (MG-01, MG-02), `degerlendirme_satirlari` (DÖ-1), `bolge_tablosu_hazirla` · v1.2: `model_girdisi_denetimi(X, alternatif=True)` 263 sütunlu bölge one-hot'una izin verir (D-11, yalnız CV alternatifi) | 3 |
# | [4] | Referans boru hattı (kayıt filtresi, ızgara, öznitelik, bölme, sınır) ve 5 bölgelik sentetik veri | 4 |
# | [5] | Testin testi: her assert bilerek bozulmuş bir girdide kırılıyor mu? | 4 |
#
# Ana defterde kullanım:
#
# ```python
# bolge_tablosu = bolge_tablosu_hazirla(pd.read_csv(CONFIG["veri"]["bolge_tablosu"]))  # D-11, D-16
# sozlesme_denetimi(ham, "ham_izgara", kayitlar=temiz)                       # Adım 3 sonu
# sozlesme_denetimi(ozl, "ozellikli", ham=ham,
#                   ozellik_fn=lambda h: ozellik_uret(h, "ana", bolge_tablosu))  # öznitelikten sonra
# for kat in tanimli_katlar():                                                  # her katta, model eğitiminden önce
#     kumeler = kumelere_bol(ozl, kat)
#     sozlesme_denetimi(kumeler, "bolunmus", kat=kat, ham=ham, sinirlar=..., olcekleyici=..., kodlayici=...)
# model_girdisi_denetimi(X)                        # her fit/predict'ten önce: X yalnız öznitelik + one-hot (MG)
# E = degerlendirme_satirlari(kume, aktif)         # karşılaştırma tablosu satırları (DÖ-1); len(kume) − len(E) yazılır
# ```

# %%
# ════════════════════════════════════════════════════════════════════════════
# [1] CONFIG · BSM 429 · k1 (Saatlik talep) · defterin EN ÜST hücresi
# GİRDİLER: Karar Günlüğü v2.3 · VeriProfilKarti (sürüm belirtilmedi) · Veri Sözleşmesi v1.2 · Grup kararları 2026-12-08 ve 2026-12-09
#
# Veri Sözleşmesi (data contract) sabitlerinin TEK kaynağıdır.
#  • Buradaki hiçbir değer kodun başka bir yerinde yeniden yazılmaz; her yerde CONFIG[...] okunur.
#  • Bir değer değişirse: CONFIG_SURUM artırılır ve [2] DEGISIKLIK_GUNLUGU'ne satır eklenir
#    (sozlesme_denetimi GN-04 ile bunu denetler).
#  • "# ONAY BEKLİYOR: D-1xx" = Karar Günlüğü'nde sayısı olmayan, grubun onayını bekleyen sabit.
#  • "# ONAYLANDI 2026-12-08: D-1xx" = grubun 8 Aralık 2026'da onayladığı YENİ KARAR (değer v1.0'dakiyle aynı).
#  • "# ONAYLANDI 2026-12-09: D-108" = grubun 9 Aralık 2026'da onayladığı YENİ KARAR (Adım 3).
#  • v1.2: Adım 2–3'ün yerel sabitleri (ADIM2_YEREL, ADIM3_YEREL) "veri" ve "eda" bölümlerine taşındı; değerler aynı.
#  • Bütün tarih/saatler New York yerel saatidir (D-92).
# ════════════════════════════════════════════════════════════════════════════
import pandas as pd

_T = pd.Timestamp  # kısaltma

CONFIG = {
    "CONFIG_SURUM": "v1.2",  # değişiklik günlüğünün (changelog) son satırındaki sürümle aynı olmalı

    # ── Veri kaynağı ────────────────────────────────────────────────────────
    "veri": {
        "dosya": "yellow_tripdata_2024-01.parquet",  # D-91: yalnız Ocak 2024; Aralık indirilmez
        "bolge_tablosu": "taxi_zone_lookup.csv",     # D-11, D-16: ilçe ve hizmet bölgesi
        "bolge_tablosu_sutunlari": {"LocationID": "bolge", "Borough": "ilce",  # D-11, D-16: lookup sütunu →
                                    "service_zone": "hizmet_bolgesi"},         # CONFIG["sutunlar"] anahtarı
        "ay_baslangic": _T("2024-01-01 00:00"),      # D-03: ay içi = [ay_baslangic, ay_bitis)
        "ay_bitis": _T("2024-02-01 00:00"),          # D-03
        "saat_dilimi": "America/New_York",           # D-92: kayıtlı yerel saat; dönüştürülmez
        "saat_kovasi": "h",                          # D-92: biniş zamanı saat başına aşağı yuvarlanır
        "ham_sutunlar": (                            # VPK: 19 sütun (D-93 kara listesinin kaynağı)
            "VendorID", "tpep_pickup_datetime", "tpep_dropoff_datetime", "passenger_count",
            "trip_distance", "RatecodeID", "store_and_fwd_flag", "PULocationID", "DOLocationID",
            "payment_type", "fare_amount", "extra", "mta_tax", "tip_amount", "tolls_amount",
            "improvement_surcharge", "total_amount", "congestion_surcharge", "Airport_fee"),
        # v1.2: Adım 2'nin (ADIM2_YEREL) ve Adım 3'ün (ADIM3_YEREL) ölçüm sabitleri; değerler aynı
        "veri_indirme_tabani": "https://d37ci6vzurychx.cloudfront.net/trip-data/",  # D-91: TLC resmî adresi (Adım 2)
        "bolge_indirme_tabani": "https://d37ci6vzurychx.cloudfront.net/misc/",      # D-11: bölge tablosunun adresi (Adım 2)
        "odeme_turu_sutunu": "payment_type",           # D-20: boş blokla birebir aynı satırların göstergesi
        "odeme_turu_esnek_kodu": 0,                    # D-20: TLC sözlüğünde "Flex Fare trip"; eksik değil, NaN yapılmaz
        "magaza_bayrak_sutunu": "store_and_fwd_flag",  # D-20: boş bloktaki beş sütundan biri (veri sözlüğü, Adım 2)
        "bolge_adi_sutunu": "Zone",                    # D-04: bölge adı, yalnız gösterim (Adım 2 G3, Adım 3 ilk 10)
        "tutar_bilesenleri": ("fare_amount", "extra", "mta_tax", "tip_amount", "tolls_amount",
                              "improvement_surcharge", "congestion_surcharge", "Airport_fee"),  # D-27 m.6: bileşen toplamı ↔ total_amount (Adım 2)
        "bolge_tablosu_eksik_metinleri": ("Unknown", "N/A"),  # D-11, D-20: bölge tablosundaki "metin" kılıklı eksik (Adım 3)
        "figur_klasoru": "figurler",                   # görsellerin kaydedildiği klasör (sonucu değiştirmez)
    },

    # ── Sütun adları (ham ve türetilmiş) ────────────────────────────────────
    "sutunlar": {
        "binis_zamani": "tpep_pickup_datetime",   # D-01
        "inis_zamani": "tpep_dropoff_datetime",   # D-25: süre = iniş − biniş
        "binis_bolgesi": "PULocationID",          # D-01
        "inis_bolgesi": "DOLocationID",           # D-03
        "saglayici": "VendorID",                  # D-25 (a): eşleşme anahtarı
        "mesafe": "trip_distance",                # D-16, D-25
        "ucret": "fare_amount",                   # D-25
        "toplam_tutar": "total_amount",           # D-25
        "yolcu": "passenger_count",               # D-20
        "tarife": "RatecodeID",                   # D-20
        "bolge": "bolge",                         # ızgara anahtarı (= PULocationID) · D-01
        "zaman": "zaman",                         # ızgara anahtarı (saat başı) · D-01, D-92
        "hedef": "y",                             # D-01: bölge × saatte başlayan geçerli yolculuk sayısı
        "sinif": "yogun",                         # D-13: 1 = yoğun saat
        "ilce": "ilce",                           # D-11: lookup Borough
        "hizmet_bolgesi": "hizmet_bolgesi",       # D-11: lookup service_zone
    },

    # ── Kayıt filtreleri · Adım 3 (öğrenmeyen satır kuralları, bölmeden önce) ─
    "kayit_filtreleri": {
        "sure_alt_siniri_dk": 0,        # D-25: süre ≤ 0 dk çıkar (VPK: 870)
        "uzun_sure_dk": 180,            # D-25: > 180 dk SAYILIR; yalnız raporlanır (VPK: 1.983)
        "uzun_mesafe_mil": 100,         # D-25, D-16: > 100 mil SAYILIR; mesafesi toplam mesafeye girmez (VPK: 59)
        "negatif_sutunlar": ("ucret", "toplam_tutar"),  # D-25: biri < 0 ise negatif tutarlı kayıt
        "eslesme_anahtari": ("saglayici", "binis_zamani", "inis_zamani",
                             "binis_bolgesi", "inis_bolgesi"),  # D-25 (a)
        "ana_surum": "ana",                # D-25: ana analiz
        "surumler": {                      # D-25, D-24: duyarlılık tablosu (tek etken değişir)
            "ana":             {"sifir_mesafe_cikar": False, "negatif_kurali": "eslesme"},       # D-25
            "sifir_mesafesiz": {"sifir_mesafe_cikar": True,  "negatif_kurali": "eslesme"},       # D-25
            "negatifsiz":      {"sifir_mesafe_cikar": False, "negatif_kurali": "hepsini_cikar"}, # D-25, D-24
        },
        "eksik_isaretleri": {"yolcu": 0, "tarife": 99},  # D-20: NaN sayılır; hedefi etkilemez
    },

    # ── Izgara ve hedef ─────────────────────────────────────────────────────
    "izgara": {
        "bolge_araligi": (1, 263),             # D-02, D-26: kapsam 263 bölge
        "dislanan_bolgeler": (264, 265),       # D-03: binişi 264/265 olan çıkar (VPK: 12.018)
        "baslangic": _T("2024-01-01 00:00"),   # D-02
        "bitis": _T("2024-01-31 23:00"),       # D-02: dahil → 744 saat
        "kayitsiz_hucre": 0,                   # D-02: kaydı olmayan hücre = "kayıtlı biniş 0"
        "kesinti_esigi": 0,                    # ONAYLANDI 2026-12-08: D-100 — şehir geneli saatlik biniş ≤ eşik → kesinti (outage), NaN
        "kesinti_inceleme_orani": 0.10,        # ONAYLANDI 2026-12-08: D-100 — yalnız raporlanır, NaN yapmaz
        "kesinti_inceleme_penceresi": (_T("2024-01-01 00:00"), _T("2024-01-24 23:00")),  # ONAYLANDI 2026-12-08: D-100
        "kesinti_saatleri": [],                # D-02, D-100: Adım 2–3 ölçümünden sonra yazılır (HI-16 denetler)
    },

    # ── Düşük hacim ve hacim katmanları ─────────────────────────────────────
    "hacim": {
        "olcum_penceresi": (_T("2024-01-01 00:00"), _T("2024-01-14 23:00")),  # D-04: doğrulama/testi görmez
        "dusuk_hacim_esigi": 0.13,             # D-04: saatlik ortalama < 0,13 → düşük hacimli
        "ilk_n": 10,                           # D-04, D-15: "ilk 10" katmanı
        "katman_adlari": ("ilk10", "orta", "dusuk"),  # D-04
        "esitlik_kirma": "kucuk_bolge_no_once",        # ONAYLANDI 2026-12-08: D-106
    },

    # ── Zaman kesimleri ve çapraz doğrulama ─────────────────────────────────
    "bolme": {
        "isinma": (_T("2024-01-01 00:00"), _T("2024-01-07 23:00")),            # D-05: ısınma (warm-up)
        "egitim_dogrulama": (_T("2024-01-08 00:00"), _T("2024-01-24 23:00")),  # D-05
        "test": (_T("2024-01-25 00:00"), _T("2024-01-31 23:00")),              # D-05, D-94: bir kez açılır
        "son_kat_adi": "SON",                  # son model: eğitim → test
        "katlar": {                            # D-06: 5 × 48 sa genişleyen pencere (expanding window); ayar ve τ seçimi
            "K1": {"egitim_bitis": _T("2024-01-14 23:00"), "dogrulama": (_T("2024-01-15 00:00"), _T("2024-01-16 23:00"))},
            "K2": {"egitim_bitis": _T("2024-01-16 23:00"), "dogrulama": (_T("2024-01-17 00:00"), _T("2024-01-18 23:00"))},
            "K3": {"egitim_bitis": _T("2024-01-18 23:00"), "dogrulama": (_T("2024-01-19 00:00"), _T("2024-01-20 23:00"))},
            "K4": {"egitim_bitis": _T("2024-01-20 23:00"), "dogrulama": (_T("2024-01-21 00:00"), _T("2024-01-22 23:00"))},
            "K5": {"egitim_bitis": _T("2024-01-22 23:00"), "dogrulama": (_T("2024-01-23 00:00"), _T("2024-01-24 23:00"))},
        },
        "saglamlik_katlari": {                 # D-06: 3 × 72 sa; YALNIZ sağlamlık kontrolü, ayar seçilmez
            "R1": {"egitim_bitis": _T("2024-01-15 23:00"), "dogrulama": (_T("2024-01-16 00:00"), _T("2024-01-18 23:00"))},
            "R2": {"egitim_bitis": _T("2024-01-18 23:00"), "dogrulama": (_T("2024-01-19 00:00"), _T("2024-01-21 23:00"))},
            "R3": {"egitim_bitis": _T("2024-01-21 23:00"), "dogrulama": (_T("2024-01-22 00:00"), _T("2024-01-24 23:00"))},
        },
    },

    # ── Öznitelik profilleri ────────────────────────────────────────────────
    "profiller": {
        "ana": {                                   # D-08, D-09, D-11
            "gecikmeler": (1, 2, 3, 24, 168),      # D-08: gecikme (lag) kümesi
            "ortalama_pencereleri": (3, 24, 168),  # D-09: ma_3, ma_24 · D-11: ma_168
            "std_pencereleri": (24,),              # D-09: roll_std_24h
            "lag1_fark": True,                     # D-11: lag1_fark = lag_1 − ma_168
            "egitim_baslangic": _T("2024-01-08 00:00"),  # D-05: 168 sa ısınmadan sonra
        },
        "duyarlilik": {                            # D-08: duyarlılık denemesi (ayrı profil)
            "gecikmeler": (1, 2, 3, 24),           # D-08: lag_168 yok
            "ortalama_pencereleri": (3, 24),       # D-08: ma_168 yok
            "std_pencereleri": (24,),              # D-09
            "lag1_fark": False,                    # D-08: lag1_fark yok
            "egitim_baslangic": _T("2024-01-02 00:00"),  # D-08: eğitim 2 Ocak'tan
        },
    },
    "oznitelik": {
        "ad_kaliplari": {"gecikme": "lag_{}", "ortalama": "ma_{}",
                         "std": "roll_std_{}h", "fark": "lag1_fark"},  # D-08, D-09, D-11
        "pencere_kaydirma": 1,                 # D-09: önce shift(1), SONRA pencere
        "std_ddof": 1,                         # D-09: std'de n − 1
        "lag1_fark_bilesenleri": {"gecikme": 1, "ortalama_penceresi": 168},  # D-11
        "kara_liste_disi": ("binis_zamani", "binis_bolgesi"),  # D-93: bu ikisi dışındaki 17 ham sütun modele girmez
    },
    "takvim": {
        "saat": "saat",                        # D-10: 0–23
        "haftanin_gunu": "haftanin_gunu",      # D-10: 0–6, Pazartesi = 0
        "hafta_sonu": "hafta_sonu",            # D-10: 0/1
        "hafta_sonu_gunleri": (5, 6),          # D-10: Cumartesi, Pazar
        "tatil": "tatil",                      # D-10: 0/1
        "tatil_gunleri": (_T("2024-01-01"), _T("2024-01-15")),  # D-10, D-18
        "sin_cos_yalniz_knn": True,            # D-10
    },
    "bolge_kodlama": {
        "one_hot": ("ilce", "hizmet_bolgesi"), # D-11: ilçe + hizmet bölgesi one-hot
        "one_hot_onekleri": ("ilce_", "hizmet_"),  # D-11
        "alternatif_onek": "bolge_",               # D-11: 263 sütunlu bölge one-hot'u, yalnız CV alternatifi; MG-02 yalnız alternatif=True ile kabul eder
        "alternatif": "PULocationID one-hot (263 sütun), yalnız CV karşılaştırması",  # D-11
    },

    # ── Taban çizgileri (baseline) ──────────────────────────────────────────
    "tabanlar": {
        "regresyon": ("B1", "B2a", "B2b", "B3", "MA3", "MA24"),  # D-07
        "B1_gecikme": 1,                       # D-07, D-26: geçen saatin talebi (zorunlu; Yönerge s.29)
        "B3_gecikme": 168,                     # D-07: geçen haftanın aynı saati
        "ma_pencereleri": (3, 24),             # D-07, D-09: son 3 / 24 saatin ortalaması
        "siniflandirma": ("hepsi_cogunluk", "kalicilik", "hepsi_yogun"),  # D-07, D-13
        "kalicilik_gecikmesi": 1,              # D-13: geçen saat yoğunsa bu saat de yoğun
    },

    # ── Sınıflandırma · Adım 5 ──────────────────────────────────────────────
    "siniflandirma": {
        "yuzdelik": 0.75,                      # D-13: bölge başına eğitimdeki 75. yüzdelik (percentile)
        "yuzdelik_yontemi": "linear",          # ONAYLANDI 2026-12-08: D-103
        "sinir_alt_tabani": 1,                 # D-13: sınır = max(Q75, 1) → yoğun için en az 2 biniş
        "karsilastirma": ">",                  # D-13: y > sınır → 1 (sınıra eşit saat yoğun DEĞİL)
        "duyarlilik_yuzdeligi": 0.90,          # D-13: yalnız duyarlılık satırı
        "modeller": ("budanmis_karar_agaci", "rastgele_orman"),  # D-13, D-14
        "egitim_bolgeleri": "aktif",           # D-04, D-13: düşük hacimli bölgede model yok
        "dusuk_hacim_tahmini": "egitim_ortalamasi > sinir",  # D-13
        "sinif_agirligi": "balanced",          # D-13: sınıf ağırlığı (class weight)
        "smote_oran_esigi": 0.15,              # D-13: yoğun oran < %15 → SMOTE yalnız eğitim katında denenir
        "smote_oran_olcumu": "son_egitim_aktif_bolgeler",  # ONAYLANDI 2026-12-08: D-105
        "smote_k_komsu": 5,                    # ONAYLANDI 2026-12-08: D-105 (kütüphane varsayılanı)
        "f_beta": 2,                           # D-15: F2 ana ölçüt
        "esik_taramasi": (0.05, 0.95, 0.05),   # ONAYLANDI 2026-12-08: D-102 — karar eşiği (τ): başlangıç, bitiş, adım
        "esik_secimi": "5 katın doğrulama F2 ortalaması en yüksek; dondurulur",  # D-13, D-26
        "esik_esitlik_kirma": "kucuk_esik",    # ONAYLANDI 2026-12-08: D-102
        "esik_f2_kapsami": "izgaranin_tumu",   # ONAYLANDI 2026-12-08: D-102 (D-26 kapsamıyla aynı)
        "sunum_agaci_derinlik_esigi": 4,       # D-14: daha derinse ayrıca sunum ağacı
        "sunum_agaci_derinligi": (3, 4),       # D-14
    },

    # ── Regresyon, hedef dönüşümü, ölçekleme ────────────────────────────────
    "regresyon": {
        "modeller": ("budanmis_regresyon_agaci", "rastgele_orman"),  # D-12
        "ek_model_sure_kalirsa": "olcekli_knn",  # D-12
        "egitim_bolgeleri": "aktif",           # D-04: düşük hacimli bölgede tahmin = eğitim ortalaması (B2b)
        "hedef_donusumleri": ("ham", "log1p"), # D-21: CV'de kıyaslanır; ölçütler biniş/saat biriminde
        "negatif_tahmin_alt_siniri": 0,        # D-21: negatif tahmin 0'a çekilir
        "ayar_secim_olcutu": "MAE (5 kat ortalaması)",  # D-12, D-15
    },
    "olcekleme": {"agac": None, "orman": None, "knn": "z", "kumeleme": "z"},  # D-21: z-skoru yalnız eğitimden

    # ── Ölçütler ve dondurulmuş başarı eşikleri ─────────────────────────────
    "olcutler": {
        "regresyon": ("MAE", "RMSE", "isaretli_hata", "R2"),   # D-15: MAE ana; MAPE yok
        "isaretli_hata": "tahmin − gerçek",    # D-15: eksi → az tahmin
        "regresyon_kirilim": ("hacim_katmani", "bolge_medyan_MAE"),  # D-15
        "siniflandirma": ("karisiklik_matrisi", "duyarlilik", "kesinlik", "F2", "PR", "ROC", "MCC"),  # D-15
        "raporlama": ("egitim", "cv_ort_ss", "test"),  # D-15: yan yana
        "degerlendirme_satirlari": "ortak",            # ONAYLANDI 2026-12-08: DÖ-1 — tablo ortak satırlarda; eğitim D-02
    },
    "basari_esikleri": {                       # D-26: testten ÖNCE donduruldu
        "mae_orani_B1": 0.90,                  # test MAE ≤ 0,90 × B1 MAE
        "duyarlilik_alt": 0.80,                # dondurulmuş τ'da
        "f2_kalicilik_farki": 0.05,            # F2 ≥ F2(kalıcılık) + 0,05
        "kapsam": "izgaranin_tumu",            # 263 bölge
    },

    # ── Öteki adımlar ───────────────────────────────────────────────────────
    "anomali": {                               # Adım 8
        "duzeyler": ("sehir_saatlik", "sehir_gunluk"),  # D-18
        "beklenen_gecikme": 168,               # D-18: artık = y − y(t−168)
        "esik_penceresi": (_T("2024-01-08 00:00"), _T("2024-01-24 23:00")),  # D-18
        "caa_katsayisi": 1.5,                  # D-18: 1,5 × ÇAA
        "z_esigi": 3,                          # D-18: |z| > 3 kontrol
        "yanki_gunleri": (_T("2024-01-08"), _T("2024-01-22")),  # D-18
    },
    "kumeleme": {                              # Adım 7
        "pencere": (_T("2024-01-08 00:00"), _T("2024-01-24 23:00")),  # D-17
        "zaman_dilimleri": ((0, 5), (6, 10), (11, 15), (16, 20), (21, 23)),  # D-17
        "havalimani_bolgeleri": (1, 132, 138), # D-17: Newark, JFK, LaGuardia
        "yalniz_aktif_bolgeler": True,         # D-17, D-04
    },
    "olap": {                                  # Adım 4 ve Power BI
        "olgu_tanesi": ("bolge", "zaman"),     # D-16, D-22
        "olculer": ("binis_sayisi", "toplam_mesafe"),  # D-16: toplam mesafe uzun_mesafe_mil üstünü içermez
        "seyrek_hucre_ust": 2,                 # D-22, D-23: 1–2 binişli hücre raporda gizlenir
    },
    "eda": {
        "caa_katsayisi": 1.5,                  # D-27
        "korelasyon_esigi": 0.95,              # D-96: |r| ≈ 0,95 işaretlenir
        "korelasyon_turleri": ("pearson", "spearman"),  # D-96, D-27
        "yarim_sent": 0.005,                   # D-27 m.6: tutar farkında "yuvarlama düzeyi" sınırı ($), yalnız tanı (Adım 2)
        "caa_ceyrekleri": (0.25, 0.75),        # ONAYLANDI 2026-12-09: D-108 — hedefte betimsel 1,5 × ÇAA taramasının çeyrekleri (Adım 3)
    },

    # ── Tohum ve denetim ayarları ───────────────────────────────────────────
    "tohum": 42,                               # ONAYLANDI 2026-12-08: D-101 — rastgele tohum (random seed), D-94
    "tohum_kararlilik": 43,                    # ONAYLANDI 2026-12-08: D-101 — D-17 "farklı başlangıç"
    "denetim": {
        "bozma_buyuklugu": 1_000_000,          # ONAYLANDI 2026-12-08: D-107 — gelecek-bozma testinde eklenen değer
        "tolerans": 1e-9,                      # ONAYLANDI 2026-12-08: D-107 — ondalık karşılaştırma toleransı
        "mesaj_ornek": 5,                      # hata mesajında gösterilen örnek sayısı (sonucu değiştirmez)
    },
}

# %%
# ════════════════════════════════════════════════════════════════════════════
# [2] DEĞİŞİKLİK GÜNLÜĞÜ (changelog) · CONFIG'in sürüm geçmişi
# Kural: CONFIG'te bir değer değişince (1) CONFIG_SURUM'u artırın (ör. v1.2 → v1.3),
#        (2) aşağıya bir satır ekleyin, (3) "yeniden_calistir" sütunundaki adımları baştan çalıştırın.
# sozlesme_denetimi her aşamada CONFIG_SURUM'un son satırla aynı olduğunu denetler (GN-04).
# ════════════════════════════════════════════════════════════════════════════
import pandas as pd

# Bir CONFIG bölümü değişince hangi adımlar baştan çalışır ("yeniden_calistir" sütununu doldurmak için)
# v1.2: Adım 2–3'ün çalışırken okuduğu bölümler kayda alınarak eklendi (P10 Adım 2, B8)
ETKI_HARITASI = {
    "veri": "Adım 2–8 + Power BI", "sutunlar": "Adım 2–8 + Power BI",
    "kayit_filtreleri": "Adım 2–8 + Power BI (+ duyarlılık tablosu)",
    "izgara": "Adım 2–8 + Power BI",
    "hacim": "Adım 2 (G3), Adım 3 (düşük hacim, katmanlar), Adım 5–7 + Power BI Eşitlik sayfası",
    "bolme": "Adım 2–3 (betimsel pencereler, bölme planı) + Adım 5–6 (CV, τ, test)",
    "profiller": "Adım 3 (sözleşme denetimi, bölme planı) + Adım 5–6",
    "oznitelik": "Adım 2 (kara liste), Adım 3 (sözleşme denetimi) + Adım 5–6",
    "takvim": "Adım 2–6", "bolge_kodlama": "Adım 2–3 (bölge tablosu, one-hot sayıları) + Adım 5–6",
    "tabanlar": "Adım 5–6",
    "siniflandirma": "Adım 5–6", "regresyon": "Adım 5–6", "olcekleme": "Adım 5–7",
    "olcutler": "Adım 6 + Power BI Model sayfası", "basari_esikleri": "Adım 6 (yalnız hüküm)",
    "anomali": "Adım 8 + Power BI", "kumeleme": "Adım 7 + Power BI", "olap": "Adım 4 + Power BI",
    "eda": "Adım 2, Adım 3 (ÇAA tablosu) (+ kNN öznitelik seçimi, Adım 5)", "tohum": "Adım 5–7",
    "tohum_kararlilik": "Adım 7", "denetim": "denetim hücreleri + her sözleşme denetimi + Adım 2 (tolerans)",
}


def etkilenen_adimlar(alan):
    """'izgara.kesinti_saatleri' gibi bir alan adından yeniden çalıştırılacak adımları döndürür."""
    return ETKI_HARITASI.get(alan.split(".")[0], "bilinmiyor: ETKI_HARITASI'na ekleyin")


DEGISIKLIK_GUNLUGU = [
    {"surum": "v1.0", "tarih": "2026-12-08", "alan": "(tümü)", "eski": "—",
     "yeni": "ilk sürüm",
     "karar": "D-01…D-27, D-90…D-96; D-100…D-107 ONAY BEKLİYOR",
     "gerekce": "Karar Günlüğü v2'den ilk CONFIG (P8)",
     "yeniden_calistir": "—"},
    # ── v1.1 · grup kararları 2026-12-08 ──
    {"surum": "v1.1", "tarih": "2026-12-08", "alan": "(onay) 14 alan · CONFIG'te '# ONAYLANDI 2026-12-08'",
     "eski": "ONAY BEKLİYOR", "yeni": "ONAYLANDI (değerler aynı)",
     "karar": "D-100, D-101, D-102, D-103, D-105, D-106, D-107",
     "gerekce": "Grup kararı 2026-12-08: önerildiği gibi onaylandı",
     "yeniden_calistir": "— (değer değişmedi)"},
    {"surum": "v1.1", "tarih": "2026-12-08", "alan": "olcutler.degerlendirme_satirlari",
     "eski": "model_bazinda", "yeni": "ortak", "karar": "DÖ-1 (D-02)",
     "gerekce": "Karşılaştırma tablosundaki bütün yöntemler (tabanlar, duyarlılık profili dahil) aynı satırlarda "
                "ölçülür: 263 bölge, hedef ve ana profilin bütün öznitelikleri dolu; dışarıda kalan satır sayısı "
                "tabloya yazılır. Model eğitimi D-02'deki gibi kalır.",
     "yeniden_calistir": etkilenen_adimlar("olcutler.degerlendirme_satirlari")},
    {"surum": "v1.1", "tarih": "2026-12-08", "alan": "kayit_filtreleri.eslesme_tutari",
     "eski": "toplam_tutar", "yeni": "— (alan çıkarıldı)", "karar": "DÖ-2 (D-25 a, D-104)",
     "gerekce": "(a) eşleşmesi beş alanlık anahtarla (VendorID, biniş/iniş zamanı, biniş/iniş bölgesi); tutar "
                "şartı kalktı: hedef tutarı değil yolculuğu sayar. Kısmi düzeltme kaydı artık (a)'da çıkar.",
     "yeniden_calistir": etkilenen_adimlar("kayit_filtreleri.eslesme_tutari")},
    {"surum": "v1.1", "tarih": "2026-12-08", "alan": "kayit_filtreleri.eslesme_ondalik",
     "eski": "2", "yeni": "— (alan çıkarıldı)", "karar": "DÖ-2 (D-104)",
     "gerekce": "Tutar karşılaştırılmadığı için yuvarlama gereksiz; D-104 yalnız filtre sırası olarak kaldı.",
     "yeniden_calistir": etkilenen_adimlar("kayit_filtreleri.eslesme_ondalik")},
    {"surum": "v1.1", "tarih": "2026-12-08", "alan": "veri.bolge_tablosu_sutunlari",
     "eski": "— (yeni alan)", "yeni": "{LocationID: bolge, Borough: ilce, service_zone: hizmet_bolgesi}",
     "karar": "D-11, D-16",
     "gerekce": "Gerçek bölge tablosunun sütunlarını sözleşme adlarına bağlar (bolge_tablosu_hazirla); "
                "mevcut bir değeri değiştirmez.",
     "yeniden_calistir": etkilenen_adimlar("veri.bolge_tablosu_sutunlari")},
    # ── v1.2 · Adım 2–3'ten sonra (2026-12-09): yerel sabitler CONFIG'e taşındı, hiçbir değer değişmedi ──
    {"surum": "v1.2", "tarih": "2026-12-09",
     "alan": "veri: 8 yeni alan (veri_indirme_tabani, bolge_indirme_tabani, odeme_turu_sutunu, odeme_turu_esnek_kodu, "
             "magaza_bayrak_sutunu, bolge_adi_sutunu, tutar_bilesenleri, figur_klasoru)",
     "eski": "— (yeni alanlar; Adım 2'de ADIM2_YEREL)", "yeni": "aynı değerler", "karar": "D-04, D-11, D-20, D-27, D-91",
     "gerekce": "Adım 2'nin ölçüm sabitleri tek kaynağa taşındı (devir_Adim-2, CONFIG v1.2 listesi); Adım 2 kodu "
                "v1.3 bunları CONFIG'ten okur.",
     "yeniden_calistir": "— (değer değişmedi)"},
    {"surum": "v1.2", "tarih": "2026-12-09", "alan": "eda.yarim_sent", "eski": "— (yeni alan; ADIM2_YEREL)",
     "yeni": "0.005", "karar": "D-27 m.6",
     "gerekce": "Adım 2'deki bileşen toplamı tanısının \"yuvarlama düzeyi\" sınırı ($); yerel sabit CONFIG'e taşındı.",
     "yeniden_calistir": "— (değer değişmedi)"},
    {"surum": "v1.2", "tarih": "2026-12-09", "alan": "veri.bolge_tablosu_eksik_metinleri",
     "eski": "— (yeni alan; Adım 3'te ADIM3_YEREL)", "yeni": "('Unknown', 'N/A')", "karar": "D-11, D-20",
     "gerekce": "Bölge tablosundaki metin kılıklı eksikleri tanır (Adım 3, 3.5); yerel sabit CONFIG'e taşındı.",
     "yeniden_calistir": "— (değer değişmedi)"},
    {"surum": "v1.2", "tarih": "2026-12-09", "alan": "eda.caa_ceyrekleri",
     "eski": "— (yeni alan; Adım 3'te ADIM3_YEREL)", "yeni": "(0.25, 0.75)", "karar": "D-108",
     "gerekce": "Hedefte betimsel 1,5 × ÇAA taramasının çeyrekleri (grup kararı 2026-12-09, seçenek A); yerel sabit "
                "CONFIG'e taşındı.",
     "yeniden_calistir": "— (değer değişmedi)"},
    {"surum": "v1.2", "tarih": "2026-12-09", "alan": "bolge_kodlama.alternatif_onek", "eski": "— (yeni alan)",
     "yeni": "'bolge_'", "karar": "D-11",
     "gerekce": "263 sütunlu bölge one-hot'u yalnız CV alternatifidir. model_girdisi_denetimi(X, alternatif=True) bu "
                "önekli sütunlara MG-02'de izin verir; varsayılanda (ana model) kural aynıdır.",
     "yeniden_calistir": "Adım 5–6 (yalnız CV alternatifi)"},
    {"surum": "v1.2", "tarih": "2026-12-09", "alan": "izgara.kesinti_saatleri", "eski": "[]",
     "yeni": "[] (ölçüldü, değişmedi)", "karar": "D-100",
     "gerekce": "Adım 3 ölçümü (temiz kayıtlar, D-100): şehir geneli saatlik biniş toplamı 0 olan saat yok; "
                "inceleme listesi de boş.",
     "yeniden_calistir": "— (değer değişmedi)"},
    {"surum": "v1.2", "tarih": "2026-12-09", "alan": "ETKI_HARITASI ([2])",
     "eski": "Adım 2–3'ün okuduğu bölümler eksik", "yeni": "10 bölümün satırına Adım 2 ve/veya Adım 3 eklendi",
     "karar": "— (P10 Adım 2, B8)",
     "gerekce": "Bir bölüm değişince yeniden çalıştırılacak adımlar eksik yazılıyordu; Adım 2–3 çalışırken okunan "
                "bölümler kayda alınarak düzeltildi.",
     "yeniden_calistir": "— (yalnız belge)"},
    # Örnek satır biçimi (ileride bir kesinti saati bulunursa):
    # {"surum": "v1.x", "tarih": "...", "alan": "izgara.kesinti_saatleri", "eski": "[]",
    #  "yeni": "[...]", "karar": "D-100", "gerekce": "Adım 3 ölçümü (temiz kayıtlar, D-100)",
    #  "yeniden_calistir": etkilenen_adimlar("izgara")},
]


def gunluk_tablosu():
    """Değişiklik günlüğünü tablo olarak gösterir: tarih · alan · eski → yeni · karar · gerekçe · adımlar."""
    return pd.DataFrame(DEGISIKLIK_GUNLUGU)[
        ["surum", "tarih", "alan", "eski", "yeni", "karar", "gerekce", "yeniden_calistir"]]


gunluk_tablosu()

# %%
# ════════════════════════════════════════════════════════════════════════════
# [3] sozlesme_denetimi · Veri Sözleşmesi v1.2'nin kurallarını assert eder
#
#   sozlesme_denetimi(ham, "ham_izgara", kayitlar=temiz_kayitlar)
#   sozlesme_denetimi(ozl, "ozellikli", ham=ham, ozellik_fn=lambda h: ozellik_uret(h, "ana"))
#   sozlesme_denetimi({"egitim": tr, "dogrulama": va}, "bolunmus", kat="K1", ham=ham,
#                     sinirlar=..., olcekleyici=..., kodlayici=..., dusuk_hacim=..., ...)
#   model_girdisi_denetimi(X, profil="ana")   # v1.1: her fit/predict'ten önce (MG-01, MG-02)
#   model_girdisi_denetimi(X, alternatif=True)  # v1.2: yalnız 263 sütunlu bölge one-hot'u denenirken (D-11)
#
# Her kontrolün kodu hata mesajının başındadır: GN = her aşamada · HI = ham_izgara ·
# OZ = ozellikli · BO = bolunmus · MG = model_girdisi_denetimi. Bozulan kural AssertionError fırlatır (Türkçe mesaj).
# Denetim, beklenen değerleri boru hattından BAĞIMSIZ yeniden hesaplar (pivot tablo ile);
# hiçbir sabit burada yazılmaz, hepsi CONFIG'ten okunur.
# Sızıntı (leakage) testleri: bölge izolasyonu (OZ-12/13) ve gelecek-bozma testi
# (future-perturbation test, OZ-14/15): t'den sonraki y değiştirilince t'ye kadarki öznitelikler değişmemeli.
# ════════════════════════════════════════════════════════════════════════════
import operator

import numpy as np
import pandas as pd

ASAMALAR = ("ham_izgara", "ozellikli", "bolunmus")
KUME_ADLARI = ("egitim", "dogrulama", "test")

KONTROLLER = {  # kod → ne denetlenir (Veri Sözleşmesi maddesi)
    "GN-01": "gecikme ≥ 1 (D-08, D-90)",
    "GN-02": "pencereler önce en az 1 saat kaydırılır (D-09)",
    "GN-03": "profilin eğitim başlangıcı = ızgara başı + en uzun geriye bakış (D-05, D-08)",
    "GN-04": "CONFIG_SURUM = değişiklik günlüğünün son sürümü",
    "GN-05": "(bölge, zaman) anahtarı tekil (D-01)",
    "HI-01": "ham ızgarada bolge, zaman, y var",
    "HI-02": "zaman datetime, saat başı, NY yerel saati (D-92)",
    "HI-03": "bölge kümesi tam olarak 1–263; 264/265 yok (D-02, D-03)",
    "HI-04": "zaman 1 Ocak 00:00 – 31 Ocak 23:00 içinde (D-03)",
    "HI-05": "her bölgede 744 saat (D-02)",
    "HI-06": "hedefte NaN yalnız kesinti saatlerinde (D-02, D-100)",
    "HI-07": "kesinti saatinde bütün bölgeler NaN (D-02)",
    "HI-08": "hedef negatif olmayan tam sayı (D-01)",
    "HI-09": "temiz kayıtlarda ay dışı biniş yok (D-03)",
    "HI-10": "temiz kayıtlarda biniş bölgesi 1–263 (D-03)",
    "HI-11": "temiz kayıtlarda süre > 0 (D-25)",
    "HI-12": "beş alanlık anahtarla pozitif eşi olan negatif kayıt kalmamış; tutar karşılaştırılmaz (D-25 a, DÖ-2)",
    "HI-13": "negatifsiz sürümde negatif tutar yok (D-25, D-24)",
    "HI-14": "sıfır mesafesiz sürümde sıfır mesafe yok (D-25)",
    "HI-15": "hedef formülü: y = (bölge, saat başı) kayıt sayısı (D-01, D-02)",
    "HI-16": "kesinti listesi D-100 kuralıyla aynı",
    "OZ-01": "sözleşmedeki öznitelik sütunları var (D-08–D-11)",
    "OZ-02": "kara listedeki 17 ham sütun yok (D-93)",
    "OZ-03": "her bölgede saat sayısı = 744 − en uzun geriye bakış (D-08)",
    "OZ-04": "başlangıç kaybı ızgaranın başında (D-05, D-08)",
    "OZ-05": "y ham ızgarayla aynı (NaN doldurulmamış) (D-02)",
    "OZ-06": "lag_k = y.shift(k), bölge içinde (D-08)",
    "OZ-07": "ma_w = shift(1) sonra pencere ortalaması, bölge içinde (D-09)",
    "OZ-08": "roll_std = shift(1) sonra pencere std'si, ddof = 1 (D-09)",
    "OZ-09": "lag1_fark = lag_1 − ma_168 (D-11)",
    "OZ-10": "takvim öznitelikleri zamandan (D-10)",
    "OZ-11": "one-hot gruplarında satır başına tam bir 1 (D-11)",
    "OZ-12": "bölge izolasyonu: başka bölgenin y'si öznitelikleri değiştirmez",
    "OZ-13": "bölge izolasyon testinin gücü (ozellik_fn girdisini kullanıyor)",
    "OZ-14": "gelecek-bozma: t'den sonrası değişince t'ye kadarki öznitelikler aynı (lag1_fark dahil)",
    "OZ-15": "gelecek-bozma testinin gücü: y(t) değişince lag_1(t+1) değişir",
    "BO-01": "eğitimin son zamanı < doğrulamanın ilk zamanı (D-06)",
    "BO-02": "testten önceki kümelerin son zamanı < testin ilk zamanı (D-05)",
    "BO-03": "küme aralıkları CONFIG kat tanımıyla aynı (D-05, D-06)",
    "BO-04": "bölme sınırında gecikmeler kesintisiz seriden (D-08)",
    "BO-05": "sınıf sınırları bölge bölge yalnız eğitimden (D-13)",
    "BO-06": "etiket = 1[y > sınır] (D-13)",
    "BO-07": "ölçekleyici yalnız eğitimden uydurulmuş (D-21)",
    "BO-08": "kodlayıcı yalnız eğitimden uydurulmuş (D-21)",
    "BO-09": "düşük hacim listesi 1–14 Ocak kuralıyla (D-04)",
    "BO-10": "hacim katmanları 1–14 Ocak kuralıyla (D-04)",
    "BO-11": "B2a eğitimden (D-07)",
    "BO-12": "B2b eğitimden (D-07)",
    "MG-01": "model girdisinde hedef, sınıf etiketi, bölge numarası, zaman, ham ilçe/hizmet metni yok (D-01, D-11, D-13)",
    "MG-02": "model girdisi yalnız profilin öznitelikleri + one-hot; kara listedeki ham sütunlar yok (D-08–D-11, D-93); 263 bölge one-hot'u yalnız alternatif=True ile (D-11)",
}


# ── CONFIG okuyucuları (boru hattı da bunları kullanabilir; veri görmezler) ──
def _cfg(cfg):
    return CONFIG if cfg is None else cfg


def sure(n, cfg=None):
    """n saatlik süre (birim CONFIG'teki saat kovası)."""
    return pd.Timedelta(n, unit=_cfg(cfg)["veri"]["saat_kovasi"])


def izgara_saatleri(cfg=None, bas=None, bit=None):
    """Izgaranın saatleri (uçlar dahil, saat başı)."""
    cfg = _cfg(cfg)
    iz = cfg["izgara"]
    return pd.date_range(iz["baslangic"] if bas is None else bas,
                         iz["bitis"] if bit is None else bit, freq=cfg["veri"]["saat_kovasi"])


def izgara_bolgeleri(cfg=None):
    ilk, son = _cfg(cfg)["izgara"]["bolge_araligi"]
    return list(range(ilk, son + 1))


def kara_liste(cfg=None):
    """D-93: biniş zamanı ve biniş bölgesi dışındaki bütün ham sütunlar."""
    cfg = _cfg(cfg)
    disi = {cfg["sutunlar"][k] for k in cfg["oznitelik"]["kara_liste_disi"]}
    return [c for c in cfg["veri"]["ham_sutunlar"] if c not in disi]


def oznitelik_adlari(profil="ana", cfg=None):
    """Profilin sözleşmedeki öznitelik sütunları: {'gecikme': {k: ad}, 'ortalama', 'std', 'fark', 'takvim', 'gecmis', 'hepsi'}."""
    cfg = _cfg(cfg)
    p, ad, tk = cfg["profiller"][profil], cfg["oznitelik"]["ad_kaliplari"], cfg["takvim"]
    a = {"gecikme": {k: ad["gecikme"].format(k) for k in p["gecikmeler"]},
         "ortalama": {w: ad["ortalama"].format(w) for w in p["ortalama_pencereleri"]},
         "std": {w: ad["std"].format(w) for w in p["std_pencereleri"]},
         "fark": ad["fark"] if p["lag1_fark"] else None,
         "takvim": [tk["saat"], tk["haftanin_gunu"], tk["hafta_sonu"], tk["tatil"]]}
    a["gecmis"] = [*a["gecikme"].values(), *a["ortalama"].values(), *a["std"].values()] + \
        ([a["fark"]] if a["fark"] else [])
    a["hepsi"] = a["gecmis"] + a["takvim"]
    return a


def en_uzun_geriye_bakis(profil="ana", cfg=None):
    """En uzun gecikme ya da (kaydırma + pencere − 1): ilk bu kadar saat öznitelikte NaN olur."""
    cfg = _cfg(cfg)
    p, kay = cfg["profiller"][profil], cfg["oznitelik"]["pencere_kaydirma"]
    pencereler = tuple(p["ortalama_pencereleri"]) + tuple(p["std_pencereleri"])
    return max(max(p["gecikmeler"]), max(w + kay - 1 for w in pencereler))


def tanimli_katlar(cfg=None):
    b = _cfg(cfg)["bolme"]
    return [*b["katlar"], *b["saglamlik_katlari"], b["son_kat_adi"]]


def kat_araliklari(kat, profil="ana", cfg=None):
    """Katın küme aralıkları: CV katı → {'egitim', 'dogrulama'}; son kat → {'egitim', 'test'}."""
    cfg = _cfg(cfg)
    b, bas = cfg["bolme"], cfg["profiller"][profil]["egitim_baslangic"]
    if kat == b["son_kat_adi"]:
        return {"egitim": (bas, b["egitim_dogrulama"][1]), "test": b["test"]}
    tum = {**b["katlar"], **b["saglamlik_katlari"]}
    if kat not in tum:
        raise ValueError(f"'{kat}' katı CONFIG'te tanımlı değil; tanımlı katlar: {tanimli_katlar(cfg)}")
    return {"egitim": (bas, tum[kat]["egitim_bitis"]), "dogrulama": tum[kat]["dogrulama"]}


def bozma_anlari(cfg=None):
    """Gelecek-bozma testinin kesim anları: her CV katının doğrulama başı + test başı."""
    b = _cfg(cfg)["bolme"]
    return sorted({k["dogrulama"][0] for k in b["katlar"].values()} | {b["test"][0]})


def model_satirlari(df, aktif_bolgeler, profil="ana", cfg=None):
    """D-02 + D-04: modelin gördüğü satırlar = aktif bölgeler ∩ hedef dolu ∩ profilin bütün öznitelikleri dolu."""
    cfg = _cfg(cfg)
    s = cfg["sutunlar"]
    sut = [s["hedef"]] + [c for c in oznitelik_adlari(profil, cfg)["hepsi"] if c in df.columns]
    return df[df[s["bolge"]].isin(list(aktif_bolgeler)) & df[sut].notna().all(axis=1)]


def degerlendirme_satirlari(df, aktif_bolgeler, cfg=None):
    """DÖ-1: karşılaştırma tablosunun ORTAK satırları = ızgaranın bütün bölgeleri (aktif ya da düşük hacimli)
    ∩ hedef dolu ∩ ana profilin bütün öznitelikleri dolu. Tablodaki her yöntem (tabanlar, duyarlılık profili
    dahil) bu satırlarda ölçülür; dışarıda kalan satır sayısı = len(df) − len(sonuç), tabloya yazılır.
    Model eğitimi D-02'deki gibi model_satirlari ile seçilir; ortak satırların aktif bölgelerdeki kısmı onunla
    aynıdır. aktif_bolgeler satır SEÇMEZ: df'te bölge eksikse hangilerinin düşük hacimli olduğunu söyler."""
    cfg = _cfg(cfg)
    s = cfg["sutunlar"]
    kip = cfg["olcutler"]["degerlendirme_satirlari"]
    if kip != "ortak":
        raise ValueError(f"CONFIG['olcutler']['degerlendirme_satirlari'] = '{kip}': bu yardımcı yalnız 'ortak' kipi "
                         f"içindir (DÖ-1); 'model_bazinda' kipinde her yöntem kendi satırlarında ölçülür (D-02).")
    sut = [s["hedef"]] + oznitelik_adlari("ana", cfg)["hepsi"]
    eksik = [c for c in sut if c not in df.columns]
    if eksik:
        raise ValueError(f"Ortak satırlar ana profilin bütün özniteliklerini ister; tabloda yok: {eksik} (DÖ-1).")
    yok = sorted(set(izgara_bolgeleri(cfg)) - set(df[s["bolge"]]))
    if yok:
        dusuk = [b for b in yok if b not in set(aktif_bolgeler)]
        raise ValueError(f"Tabloda {len(yok)} bölge yok (ör. {_ornek(yok, cfg)}; bunlardan düşük hacimli: "
                         f"{_ornek(dusuk, cfg)}). Ortak satırlar aktif ya da düşük hacimli bütün bölgeleri kapsar "
                         f"(D-04, D-26): model_satirlari çıktısını değil, kümenin tamamını verin.")
    return df[df[sut].notna().all(axis=1)]


def bolge_tablosu_hazirla(lookup, cfg=None):
    """D-11, D-16: bölge tablosunu (taxi_zone_lookup.csv) sözleşme adlarına çevirir: CONFIG['veri']
    ['bolge_tablosu_sutunlari'] eşlemesini uygular, ızgara bölgelerini (1–263) süzer. Izgaradaki bir bölgenin
    ilçesi ya da hizmet bölgesi boş kalırsa (satırı yok, NaN ya da boş metin) Türkçe mesajla durur."""
    cfg = _cfg(cfg)
    s, esle = cfg["sutunlar"], cfg["veri"]["bolge_tablosu_sutunlari"]
    eksik = [c for c in esle if c not in lookup.columns]
    if eksik:
        raise ValueError(f"Bölge tablosunda sütun yok: {eksik}; beklenen {list(esle)} (D-11, D-16).")
    ilk, son = cfg["izgara"]["bolge_araligi"]
    tab = lookup[list(esle)].rename(columns={k: s[v] for k, v in esle.items()})
    tab = tab[tab[s["bolge"]].between(ilk, son)].reset_index(drop=True)
    bilgi = [s[k] for k in cfg["bolge_kodlama"]["one_hot"]]
    dolu = tab[bilgi].apply(lambda c: c.astype("string").str.strip().fillna("").ne("")).all(axis=1)
    bos = sorted(set(izgara_bolgeleri(cfg)) - set(tab.loc[dolu, s["bolge"]]))
    if bos:
        raise ValueError(f"Bölge tablosunda ilçesi ya da hizmet bölgesi boş kalan {len(bos)} bölge var (ör. "
                         f"{_ornek(bos, cfg)}). Izgaradaki her bölge ({ilk}–{son}) bir ilçe ve bir hizmet bölgesiyle "
                         f"one-hot kodlanır; boş değer bilinmeyen kategori demektir. Tabloyu düzeltin (D-11, D-16).")
    return tab


# ── Küçük yardımcılar ───────────────────────────────────────────────────────
def _esit(a, b, tol):
    """Öğe öğe eşitlik; NaN = NaN sayılır; sayısal sütunda tolerans kullanılır."""
    a = pd.Series(a).reset_index(drop=True)
    b = pd.Series(b).reset_index(drop=True)
    if not all(pd.api.types.is_numeric_dtype(x) or pd.api.types.is_bool_dtype(x) for x in (a, b)):
        return ((a == b) | (a.isna() & b.isna())).to_numpy()
    af, bf = a.astype("float64").to_numpy(), b.astype("float64").to_numpy()
    return (np.isnan(af) & np.isnan(bf)) | np.isclose(af, bf, rtol=tol, atol=tol)


def _ornek(seq, cfg):
    return list(seq)[:cfg["denetim"]["mesaj_ornek"]]


def _anahtar_tekil(df, cfg, yer):
    s = cfg["sutunlar"]
    tekrar = int(df.duplicated([s["bolge"], s["zaman"]]).sum())
    assert tekrar == 0, (f"[GN-05] {yer}: {tekrar} satırda (bölge, zaman) anahtarı tekrar ediyor; "
                         f"bir bölge-saat tek satırdır (D-01, D-16).")


def _hedef_pivotu(ham, cfg):
    """Ham ızgaradan zaman × bölge hedef tablosu (her sütun bir bölgenin kesintisiz serisi)."""
    s = cfg["sutunlar"]
    return ham.pivot(index=s["zaman"], columns=s["bolge"], values=s["hedef"]).reindex(
        index=izgara_saatleri(cfg), columns=izgara_bolgeleri(cfg))


def _gecmis_oznitelik_farklari(df, ham, cfg, profil):
    """Gecikme, pencere ve lag1_fark sütunlarını ham seriden bölge bölge yeniden hesaplar;
    uyuşmayan sütunları türüne göre döndürür. shift ve rolling pivotun SÜTUNLARINDA (bölgelerde) ayrı çalışır."""
    s, tol = cfg["sutunlar"], cfg["denetim"]["tolerans"]
    kay, ddof = cfg["oznitelik"]["pencere_kaydirma"], cfg["oznitelik"]["std_ddof"]
    ad = oznitelik_adlari(profil, cfg)
    Y = _hedef_pivotu(ham, cfg)
    r, c = Y.index.get_indexer(df[s["zaman"]]), Y.columns.get_indexer(df[s["bolge"]])

    def uymayan(sutun, E):
        return sutun in df.columns and not _esit(df[sutun], E.to_numpy()[r, c], tol).all()

    f = {"gecikme": [n for k, n in ad["gecikme"].items() if uymayan(n, Y.shift(k))],
         "ortalama": [n for w, n in ad["ortalama"].items() if uymayan(n, Y.shift(kay).rolling(w).mean())],
         "std": [n for w, n in ad["std"].items() if uymayan(n, Y.shift(kay).rolling(w).std(ddof=ddof))],
         "fark": []}
    if ad["fark"]:
        b = cfg["oznitelik"]["lag1_fark_bilesenleri"]
        E = Y.shift(b["gecikme"]) - Y.shift(kay).rolling(b["ortalama_penceresi"]).mean()
        f["fark"] = [ad["fark"]] if uymayan(ad["fark"], E) else []
    return f


def _hacim_ortalamasi(ham, cfg):
    s, (bas, bit) = cfg["sutunlar"], cfg["hacim"]["olcum_penceresi"]
    m = (ham[s["zaman"]] >= bas) & (ham[s["zaman"]] <= bit)
    return ham[m].groupby(s["bolge"])[s["hedef"]].mean()


def _beklenen_dusuk_hacim(ham, cfg):
    ort = _hacim_ortalamasi(ham, cfg)
    return set(ort.index[ort < cfg["hacim"]["dusuk_hacim_esigi"]])


def _beklenen_katmanlar(ham, cfg):
    s, h = cfg["sutunlar"], cfg["hacim"]
    ilk_ad, orta_ad, dusuk_ad = h["katman_adlari"]
    ort = _hacim_ortalamasi(ham, cfg)
    aktif = ort[ort >= h["dusuk_hacim_esigi"]].rename(s["hedef"]).reset_index()
    sira = aktif.sort_values([s["hedef"], s["bolge"]], ascending=[False, True])[s["bolge"]].tolist()
    k = pd.Series(dusuk_ad, index=ort.index)
    k[sira[:h["ilk_n"]]] = ilk_ad
    k[sira[h["ilk_n"]:]] = orta_ad
    return k


# ── Aşamalar ───────────────────────────────────────────────────────────────
def _genel_denetim(cfg, profil, gunluk):
    p = cfg["profiller"][profil]
    gec = tuple(p["gecikmeler"])
    assert all(int(k) == k and k >= 1 for k in gec), (
        f"[GN-01] '{profil}' profilinde 1'den küçük ya da tam sayı olmayan gecikme var: {gec}. "
        f"lag_0 aynı saatin hedefidir, karar anında (saat başı t) bilinmez (D-08, D-90).")
    kay = cfg["oznitelik"]["pencere_kaydirma"]
    assert int(kay) == kay and kay >= 1, (
        f"[GN-02] Pencere kaydırması {kay}: hareketli ortalama/std önce en az 1 saat kaydırılmalı, "
        f"yoksa pencere t saatinin kendi hedefini içerir (D-09).")
    L = en_uzun_geriye_bakis(profil, cfg)
    beklenen = cfg["izgara"]["baslangic"] + sure(L, cfg)
    assert p["egitim_baslangic"] == beklenen, (
        f"[GN-03] '{profil}' profilinin eğitim başlangıcı {p['egitim_baslangic']}, ama en uzun geriye "
        f"bakış {L} saat olduğundan {beklenen} olmalı. Gecikme/pencere değiştiyse eğitim başlangıcını da "
        f"güncelleyin (D-05, D-08).")
    son = gunluk[-1]["surum"]
    assert cfg["CONFIG_SURUM"] == son, (
        f"[GN-04] CONFIG_SURUM = {cfg['CONFIG_SURUM']}, değişiklik günlüğünün son sürümü {son}. "
        f"CONFIG değiştiyse günlüğe satır ekleyin; satır eklediyseniz sürümü eşitleyin.")


def _ham_denetim(df, cfg, kayitlar, kayit_surumu):
    s, iz, kova = cfg["sutunlar"], cfg["izgara"], cfg["veri"]["saat_kovasi"]
    z, t, y = s["bolge"], s["zaman"], s["hedef"]
    eksik = [c for c in (z, t, y) if c not in df.columns]
    assert not eksik, f"[HI-01] Ham ızgarada zorunlu sütun yok: {eksik} (D-01)."
    _anahtar_tekil(df, cfg, "ham_izgara")
    zt = df[t]
    tarih_mi = pd.api.types.is_datetime64_any_dtype(zt)
    dilim_ok = tarih_mi and (zt.dt.tz is None or str(zt.dt.tz) == cfg["veri"]["saat_dilimi"])
    assert tarih_mi and dilim_ok and bool((zt == zt.dt.floor(kova)).all()), (
        f"[HI-02] '{t}' datetime değil, saat dilimi {cfg['veri']['saat_dilimi']} değil ya da saat başına "
        f"yuvarlanmamış değer içeriyor; biniş zamanı NY yerel saatinde saat başına aşağı yuvarlanır (D-92).")
    beklenen_b, var_b = set(izgara_bolgeleri(cfg)), set(df[z].unique())
    assert var_b == beklenen_b, (
        f"[HI-03] Bölge kümesi sözleşmeye uymuyor: fazladan {_ornek(sorted(var_b - beklenen_b), cfg)}, "
        f"eksik {_ornek(sorted(beklenen_b - var_b), cfg)}. Izgara {min(beklenen_b)}–{max(beklenen_b)}; "
        f"{iz['dislanan_bolgeler']} dışarıda (D-02, D-03).")
    disari = df[(zt < iz["baslangic"]) | (zt > iz["bitis"])]
    assert disari.empty, (
        f"[HI-04] Izgara aralığı ({iz['baslangic']} – {iz['bitis']}) dışında {len(disari)} satır var "
        f"(ör. {_ornek(disari[t], cfg)}); ay dışı tarih kalmış (D-03, D-91).")
    n_saat = len(izgara_saatleri(cfg))
    sayim = df.groupby(z).size()
    bozuk = sayim[sayim != n_saat]
    assert bozuk.empty, (
        f"[HI-05] Her bölgede {n_saat} saat olmalı; {len(bozuk)} bölgede farklı "
        f"(ör. {_ornek(bozuk.items(), cfg)}). Kaydı olmayan hücreler {iz['kayitsiz_hucre']} ile eklenmeli (D-02).")
    kesinti = set(pd.to_datetime(list(iz["kesinti_saatleri"])))
    yasak = sorted(set(zt[df[y].isna()]) - kesinti)
    assert not yasak, (
        f"[HI-06] Hedefte kesinti listesinde olmayan {len(yasak)} saatte NaN var (ör. {_ornek(yasak, cfg)}). "
        f"Kaydı olmayan hücre {iz['kayitsiz_hucre']}'dır; NaN yalnız CONFIG['izgara']['kesinti_saatleri'] "
        f"saatlerinde olur (D-02, D-100).")
    if kesinti:
        dolu = df[zt.isin(list(kesinti)) & df[y].notna()]
        assert dolu.empty, (
            f"[HI-07] Kesinti saatlerinde {len(dolu)} bölge-saat NaN değil (ör. {_ornek(dolu[t], cfg)}); "
            f"şehir geneli kesintide o saatin bütün bölgeleri NaN olur (D-02).")
    deger = df[y].dropna()
    tam_ok = bool(((deger >= 0) & (deger == np.floor(deger))).all())
    assert tam_ok, (f"[HI-08] Hedef bir sayımdır: negatif ya da tam sayı olmayan değer var "
                    f"(ör. {_ornek(deger[(deger < 0) | (deger != np.floor(deger))], cfg)}) (D-01).")
    if kayitlar is not None:
        _kayit_denetimi(df, kayitlar, cfg, kayit_surumu)


def _negatif_maskesi(kay, cfg):
    s = cfg["sutunlar"]
    m = pd.Series(False, index=kay.index)
    for k in cfg["kayit_filtreleri"]["negatif_sutunlar"]:
        m = m | (kay[s[k]] < 0)
    return m


def _pozitif_esi_var(kay, neg, cfg):
    """D-25 (a), DÖ-2: beş alanlık anahtarı (sağlayıcı, biniş/iniş zamanı, biniş/iniş bölgesi) aynı, negatif
    OLMAYAN bir eşi bulunan negatif kayıtlar; tutar karşılaştırılmaz."""
    s, f = cfg["sutunlar"], cfg["kayit_filtreleri"]
    anahtar = [s[k] for k in f["eslesme_anahtari"]]
    tablo = kay[anahtar].copy()
    poz = tablo[~neg.to_numpy()].drop_duplicates()
    poz["_es"] = True
    esli = tablo[neg.to_numpy()].merge(poz, on=anahtar, how="left")["_es"].notna()
    sonuc = pd.Series(False, index=kay.index)
    sonuc[kay.index[neg.to_numpy()]] = esli.to_numpy()
    return sonuc


def _kayit_denetimi(izgara, kay, cfg, surum):
    s, f, iz, kova = cfg["sutunlar"], cfg["kayit_filtreleri"], cfg["izgara"], cfg["veri"]["saat_kovasi"]
    if surum not in f["surumler"]:
        raise ValueError(f"kayit_surumu '{surum}' tanımlı değil: {list(f['surumler'])}")
    v = f["surumler"][surum]
    gerekli = [s[k] for k in ("binis_zamani", "inis_zamani", "binis_bolgesi", "mesafe")] + \
              [s[k] for k in f["negatif_sutunlar"]] + [s[k] for k in f["eslesme_anahtari"]]
    eksik = [c for c in dict.fromkeys(gerekli) if c not in kay.columns]
    if eksik:
        raise ValueError(f"kayitlar tablosunda sütun yok: {eksik}")
    pu = kay[s["binis_zamani"]]
    ay_disi = ~((pu >= cfg["veri"]["ay_baslangic"]) & (pu < cfg["veri"]["ay_bitis"]))
    assert not ay_disi.any(), (
        f"[HI-09] Temiz kayıtlarda {int(ay_disi.sum())} ay dışı biniş var (ör. {_ornek(pu[ay_disi], cfg)}); "
        f"çıkarılmalı (D-03).")
    ilk, son = iz["bolge_araligi"]
    gecersiz = ~kay[s["binis_bolgesi"]].between(ilk, son)
    assert not gecersiz.any(), (
        f"[HI-10] Temiz kayıtlarda biniş bölgesi {ilk}–{son} dışında {int(gecersiz.sum())} kayıt var "
        f"({iz['dislanan_bolgeler']} çıkarılır; yalnız inişi bu bölgelerde olan sayılır) (D-03).")
    sure_dk = (kay[s["inis_zamani"]] - pu) / pd.Timedelta(1, unit="min")
    kisa = sure_dk <= f["sure_alt_siniri_dk"]
    assert not kisa.any(), (
        f"[HI-11] Temiz kayıtlarda süresi ≤ {f['sure_alt_siniri_dk']} dk olan {int(kisa.sum())} kayıt var; "
        f"çıkarılmalı (D-25).")
    neg = _negatif_maskesi(kay, cfg)
    if v["negatif_kurali"] == "eslesme":
        esli = _pozitif_esi_var(kay, neg, cfg)
        assert not esli.any(), (
            f"[HI-12] Pozitif eşi olan {int(esli.sum())} negatif kayıt temiz veride kalmış: "
            f"{len(f['eslesme_anahtari'])} alanlık anahtarı ({', '.join(s[k] for k in f['eslesme_anahtari'])}) aynı, "
            f"negatif olmayan bir kaydı var. D-25 (a) gereği iptal ya da (kısmi) düzeltme kaydıdır; tutarı ne olursa "
            f"olsun çıkarılır, yolculuk pozitif kayıtla bir kez sayılır (D-25, DÖ-2).")
    else:
        assert not neg.any(), (
            f"[HI-13] '{surum}' sürümünde bütün negatif tutarlı kayıtlar çıkar; {int(neg.sum())} kayıt kalmış "
            f"(D-25, D-24).")
    if v["sifir_mesafe_cikar"]:
        sifir = kay[s["mesafe"]] <= 0
        assert not sifir.any(), (
            f"[HI-14] '{surum}' sürümünde sıfır mesafeli kayıt kalmaz; {int(sifir.sum())} kayıt var (D-25).")
    # Hedef formülü: y(z,t) = #{kayıt : PULocationID = z ve ⌊biniş⌋_saat = t}; kayıtsız = 0; kesinti = NaN
    sayim = kay.groupby([kay[s["binis_bolgesi"]].rename("_z"), pu.dt.floor(kova).rename("_t")]).size()
    tam = pd.MultiIndex.from_product([izgara_bolgeleri(cfg), izgara_saatleri(cfg)], names=["_z", "_t"])
    beklenen = sayim.reindex(tam, fill_value=iz["kayitsiz_hucre"]).astype("float64")
    kesinti = pd.to_datetime(list(iz["kesinti_saatleri"]))
    beklenen[beklenen.index.get_level_values("_t").isin(kesinti)] = np.nan
    gercek = izgara.set_index([s["bolge"], s["zaman"]])[s["hedef"]].reindex(tam)
    fark = ~_esit(gercek, beklenen, cfg["denetim"]["tolerans"])
    assert not fark.any(), (
        f"[HI-15] Hedef formülü tutmuyor: {int(fark.sum())} hücrede y ≠ (bölge, saat başı) kayıt sayısı "
        f"(ör. {_ornek(tam[fark], cfg)}). Tanım: y(z,t) = #{{kayıt: PULocationID = z, ⌊biniş⌋ = t}}; "
        f"kayıtsız hücre {iz['kayitsiz_hucre']}, kesinti saati NaN (D-01, D-02, D-92).")
    if surum == f["ana_surum"]:
        toplam = sayim.groupby(level="_t").sum().reindex(izgara_saatleri(cfg), fill_value=iz["kayitsiz_hucre"])
        kurala_gore = set(toplam.index[toplam <= iz["kesinti_esigi"]])
        listede = set(kesinti)
        assert kurala_gore == listede, (
            f"[HI-16] Kesinti listesi D-100 kuralıyla uyuşmuyor: kurala göre kesinti olup listede olmayan "
            f"{_ornek(sorted(kurala_gore - listede), cfg)}, listede olup kurala uymayan "
            f"{_ornek(sorted(listede - kurala_gore), cfg)}. Kural: şehir geneli saatlik biniş ≤ "
            f"{iz['kesinti_esigi']}. Listeyi CONFIG'te güncelleyin, sürümü artırın.")


def _ozellikli_denetim(df, cfg, profil, ham, ozellik_fn):
    if ham is None or ozellik_fn is None:
        raise ValueError("ozellikli aşaması bölge izolasyonu ve gelecek-bozma testleri için ham= (ham ızgara) "
                         "ve ozellik_fn= (ham ızgara → öznitelik tablosu) ister.")
    s, tol = cfg["sutunlar"], cfg["denetim"]["tolerans"]
    z, t, y = s["bolge"], s["zaman"], s["hedef"]
    ad = oznitelik_adlari(profil, cfg)
    eksik = [c for c in [z, t, y] + ad["hepsi"] if c not in df.columns]
    assert not eksik, f"[OZ-01] Öznitelik tablosunda sözleşme sütunu eksik: {eksik} ('{profil}' profili; D-08–D-11)."
    _anahtar_tekil(df, cfg, "ozellikli")
    kara = [c for c in kara_liste(cfg) if c in df.columns]
    assert not kara, (f"[OZ-02] Kara listedeki ham sütun öznitelik tablosunda: {kara}. Biniş zamanı ve bölgesi "
                      f"dışındaki ham sütunlar olay sonrası alandır, modele girmez (D-93).")
    L = en_uzun_geriye_bakis(profil, cfg)
    n_saat = len(izgara_saatleri(cfg))
    sayim = df.groupby(z).size()
    bozuk = sayim[sayim != n_saat - L]
    eksik_b = sorted(set(izgara_bolgeleri(cfg)) - set(sayim.index))
    assert bozuk.empty and not eksik_b, (
        f"[OZ-03] Her bölgede {n_saat} − {L} = {n_saat - L} saat olmalı (en uzun geriye bakış {L} sa); "
        f"uymayan: {_ornek(bozuk.items(), cfg)}, hiç olmayan bölge: {_ornek(eksik_b, cfg)} (D-08, D-02).")
    ilk = cfg["izgara"]["baslangic"] + sure(L, cfg)
    uc = df.groupby(z)[t].agg(["min", "max"])
    yanlis = uc[(uc["min"] != ilk) | (uc["max"] != cfg["izgara"]["bitis"])]
    assert yanlis.empty, (
        f"[OZ-04] Başlangıç kaybı yanlış yerde: her bölge {ilk} – {cfg['izgara']['bitis']} aralığını kapsamalı; "
        f"yalnız ilk {L} saat düşer, sondan satır düşmez (ör. bölge {_ornek(yanlis.index, cfg)}) (D-05, D-08).")
    Y = _hedef_pivotu(ham, cfg)
    y_bekl = Y.to_numpy()[Y.index.get_indexer(df[t]), Y.columns.get_indexer(df[z])]
    assert _esit(df[y], y_bekl, tol).all(), (
        f"[OZ-05] Öznitelik tablosundaki y ham ızgaradakiyle aynı değil; hedef değiştirilmiş ya da kesinti "
        f"NaN'ı doldurulmuş. NaN sıfırla doldurulmaz (D-02).")
    f = _gecmis_oznitelik_farklari(df, ham, cfg, profil)
    assert not f["gecikme"], (
        f"[OZ-06] Gecikme sütunu bölge içinde y.shift(k) değil: {f['gecikme']}. lag_k(z,t) = y(z, t−k); "
        f"bölgeye göre gruplanmadan ya da yanlış k ile kaydırılmış (D-08).")
    kay, ddof = cfg["oznitelik"]["pencere_kaydirma"], cfg["oznitelik"]["std_ddof"]
    assert not f["ortalama"], (
        f"[OZ-07] Hareketli ortalama (moving average) sözleşmeye uymuyor: {f['ortalama']}. ma_w(z,t) = "
        f"ort(y(z,t−w) … y(z,t−1)): önce shift({kay}), sonra pencere, bölge bölge, NaN doldurulmadan (D-09, D-02).")
    assert not f["std"], (
        f"[OZ-08] Hareketli std sözleşmeye uymuyor: {f['std']}. Önce shift({kay}), sonra pencere, "
        f"ddof = {ddof} (n − 1), bölge bölge (D-09).")
    assert not f["fark"], (
        f"[OZ-09] {ad['fark']} ≠ lag_1 − ma_168. İki bileşen de geçmişten gelir; y(t) kullanılırsa hedef "
        f"sızar (D-11).")
    tk, zt = cfg["takvim"], df[t]
    bekl = {tk["saat"]: zt.dt.hour, tk["haftanin_gunu"]: zt.dt.dayofweek,
            tk["hafta_sonu"]: zt.dt.dayofweek.isin(tk["hafta_sonu_gunleri"]).astype(int),
            tk["tatil"]: zt.dt.normalize().isin(pd.to_datetime(list(tk["tatil_gunleri"]))).astype(int)}
    bozuk_t = [c for c, e in bekl.items() if not _esit(df[c], e, tol).all()]
    assert not bozuk_t, (
        f"[OZ-10] Takvim özniteliği zamandan türemiyor: {bozuk_t}. saat 0–23, haftanın günü Pzt = 0, hafta sonu "
        f"Cmt/Paz, tatil {[str(g.date()) for g in pd.to_datetime(list(tk['tatil_gunleri']))]}; "
        f"NY yerel saati (D-10, D-92).")
    ham_kategori = {s[k] for k in cfg["bolge_kodlama"]["one_hot"]}  # one-hot'un kaynağı olan metin sütunları
    for onek in cfg["bolge_kodlama"]["one_hot_onekleri"]:
        grup = [c for c in df.columns if str(c).startswith(onek) and c not in ham_kategori]
        if grup:
            toplam = df[grup].astype("float64").sum(axis=1)
            assert (toplam == 1).all(), (
                f"[OZ-11] '{onek}*' one-hot grubunda her satırda tam bir 1 olmalı; {int((toplam != 1).sum())} "
                f"satır uymuyor (eksik ya da bilinmeyen kategori) (D-11).")
    # Bölge izolasyonu ve gelecek-bozma testi: ozellik_fn yeniden çalıştırılır
    buyuk = cfg["denetim"]["bozma_buyuklugu"]
    taban = ozellik_fn(ham.copy())
    korunan = {z, t, y, s["sinif"]}
    oz_sut = [c for c in taban.columns if c not in korunan]
    A = taban.set_index([z, t]).sort_index()

    def yeniden(h):
        return ozellik_fn(h).set_index([z, t]).sort_index().reindex(A.index)

    z0 = izgara_bolgeleri(cfg)[0]
    h2 = ham.copy()
    m = h2[z] == z0
    h2.loc[m, y] = h2.loc[m, y] + buyuk
    B = yeniden(h2)
    diger = A.index.get_level_values(z) != z0
    kendi = [c for c in ad["gecmis"] if c in A.columns]  # kaydırma/pencere sütunları
    degisen = [c for c in kendi if not _esit(A.loc[diger, c], B.loc[diger, c], tol).all()]
    assert not degisen, (
        f"[OZ-12] Bölge izolasyonu bozuk: yalnız {z0} numaralı bölgenin y'si değiştirildi, başka bölgelerin şu "
        f"öznitelikleri değişti: {degisen}. Kaydırma ve pencereler bölgeye göre gruplanmalı (D-08, D-09).")
    assert any(not _esit(A.loc[~diger, c], B.loc[~diger, c], tol).all() for c in kendi), (
        f"[OZ-13] Bölge izolasyon testi güçsüz: {z0} bölgesinin y'si değiştiği hâlde kendi gecikme/pencere "
        f"öznitelikleri değişmedi. ozellik_fn verilen tabloyu kullanmıyor (ör. dışarıdaki bir df'yi okuyor); "
        f"test sonucu anlamsız.")
    lag_ilk = ad["gecikme"][min(ad["gecikme"])]
    for an in bozma_anlari(cfg):
        h3 = ham.copy()
        m = h3[t] >= an
        h3.loc[m, y] = h3.loc[m, y] + buyuk
        C = yeniden(h3)
        once = A.index.get_level_values(t) <= an
        degisen = [c for c in oz_sut if not _esit(A.loc[once, c], C.loc[once, c], tol).all()]
        assert not degisen, (
            f"[OZ-14] Gelecek-bozma testi: {an} ve sonrasındaki y değerleri değiştirildi; {an} anına kadarki "
            f"şu öznitelikler değişti: {degisen}. Bu sütunlar t anından sonrasını görüyor (shift eksik, ileri/"
            f"merkezli pencere ya da y(t) kullanımı) (D-90, D-09, D-11).")
        if ham.loc[ham[t] == an, y].notna().any():
            sonra = A.index.get_level_values(t) == an + sure(min(ad["gecikme"]), cfg)
            assert not _esit(A.loc[sonra, lag_ilk], C.loc[sonra, lag_ilk], tol).all(), (
                f"[OZ-15] Gelecek-bozma testi güçsüz: {an} saatindeki y değiştiği hâlde bir sonraki saatin "
                f"{lag_ilk} değeri değişmedi. ozellik_fn {lag_ilk}'i y(t−1)'den üretmiyor (fazladan kaydırma "
                f"ya da girdi kullanılmıyor).")


def _bolunmus_denetim(kumeler, cfg, profil, kat, ham, sinirlar, olcekleyici, olcekleyici_sutunlari,
                      kodlayici, dusuk_hacim, hacim_katmani, taban_ortalamalari):
    if not isinstance(kumeler, dict) or "egitim" not in kumeler or not set(kumeler) <= set(KUME_ADLARI):
        raise ValueError("bolunmus aşamasında df = {'egitim': ..., 'dogrulama': ..., 'test': ...} sözlüğüdür "
                         "('egitim' zorunlu); kümeler D-02 satır çıkarmasından ÖNCEKİ hâliyle verilir.")
    if kat is None or ham is None:
        raise ValueError(f"bolunmus aşaması kat= ({tanimli_katlar(cfg)}) ve ham= (ham ızgara) ister.")
    s, sc, tol = cfg["sutunlar"], cfg["siniflandirma"], cfg["denetim"]["tolerans"]
    z, t, y = s["bolge"], s["zaman"], s["hedef"]
    araliklar = kat_araliklari(kat, profil, cfg)
    for ad_, k in kumeler.items():
        _anahtar_tekil(k, cfg, f"bolunmus/{ad_}")
    sira = [a for a in KUME_ADLARI if a in kumeler]
    tr = kumeler["egitim"]
    if "dogrulama" in kumeler:
        va = kumeler["dogrulama"]
        assert tr[t].max() < va[t].min(), (
            f"[BO-01] Eğitimin en son zamanı ({tr[t].max()}) doğrulamanın en erken zamanından ({va[t].min()}) "
            f"önce değil: zaman sırası bozuk ya da rastgele bölme. Zaman serisi zamana göre bölünür (D-06).")
    if "test" in kumeler:
        once = pd.concat([kumeler[a][t] for a in sira if a != "test"])
        assert once.max() < kumeler["test"][t].min(), (
            f"[BO-02] Testten önceki kümelerin en son zamanı ({once.max()}) testin en erken zamanından "
            f"({kumeler['test'][t].min()}) önce değil: test penceresi eğitime/doğrulamaya karışmış (D-05, D-93).")
    uyumsuz = [a for a in sira if a not in araliklar or
               set(kumeler[a][t].unique()) != set(izgara_saatleri(cfg, *araliklar[a]))]
    eksik_k = [a for a in araliklar if a not in kumeler]
    assert not uyumsuz and not eksik_k, (
        f"[BO-03] Kümeler '{kat}' katının CONFIG tanımına uymuyor: uyumsuz {uyumsuz}, eksik {eksik_k}. "
        f"Beklenen aralıklar: { {a: (str(b), str(e)) for a, (b, e) in araliklar.items()} }. Kümeler D-02 satır "
        f"çıkarmasından ÖNCEKİ hâliyle (bütün bölge-saatler) verilir (D-05, D-06).")
    birlesik = pd.concat([kumeler[a] for a in sira], ignore_index=True)
    f = _gecmis_oznitelik_farklari(birlesik, ham, cfg, profil)
    sinir_bozuk = f["gecikme"] + f["ortalama"] + f["std"] + f["fark"]
    assert not sinir_bozuk, (
        f"[BO-04] Bölme sınırında gecikme/pencere sözleşmeye uymuyor: {sinir_bozuk}. Gecikmeler bölmeden ÖNCE "
        f"kesintisiz seride, bölge bölge hesaplanır; doğrulama/test saatinin gecikmesi önceki saatin gerçek "
        f"değeridir, NaN değildir (D-08, D-93).")
    q = tr.groupby(z)[y].quantile(sc["yuzdelik"], interpolation=sc["yuzdelik_yontemi"])
    sinir_bekl = q.clip(lower=sc["sinir_alt_tabani"])
    if sinirlar is not None:
        verilen = pd.Series(sinirlar).reindex(sinir_bekl.index)
        fark = ~_esit(verilen, sinir_bekl, tol)
        assert not fark.any(), (
            f"[BO-05] Sınıf sınırları yalnız eğitimden hesaplanmamış: {int(fark.sum())} bölgede sınır ≠ "
            f"max(eğitimdeki {sc['yuzdelik']} yüzdeliği, {sc['sinir_alt_tabani']}) (ör. bölge "
            f"{_ornek(sinir_bekl.index[fark], cfg)}). Sınır her katta yalnız o katın eğitim diliminden, "
            f"bölge bölge hesaplanır (D-13, D-07).")
    karsilastir = {">": operator.gt, ">=": operator.ge}[sc["karsilastirma"]]
    yanlis_etiket = {}
    for a in sira:
        k = kumeler[a]
        if s["sinif"] in k.columns:
            dolu = k[y].notna()
            bekl = karsilastir(k.loc[dolu, y], k.loc[dolu, z].map(sinir_bekl)).astype(int)
            n = int((k.loc[dolu, s["sinif"]].astype("float64") != bekl).sum())
            if n:
                yanlis_etiket[a] = n
    assert not yanlis_etiket, (
        f"[BO-06] Sınıf etiketi kuralı bozuk: {yanlis_etiket} satırda {s['sinif']} ≠ 1[y {sc['karsilastirma']} "
        f"sınır]. Sınıra eşit saat yoğun DEĞİLDİR; '>' yerine '>=' yazmak sayımı sessizce bozar (D-13).")
    aktif = set(izgara_bolgeleri(cfg)) - _beklenen_dusuk_hacim(ham, cfg)
    if olcekleyici is not None:
        sut = list(olcekleyici_sutunlari) if olcekleyici_sutunlari is not None else \
            list(getattr(olcekleyici, "feature_names_in_", []))
        if not sut:
            raise ValueError("Ölçekleyicinin sütun adları yok: olcekleyici_sutunlari= verin.")
        M = model_satirlari(tr, aktif, profil, cfg)[sut]
        ok = _esit(olcekleyici.mean_, M.mean().to_numpy(), tol).all()
        if getattr(olcekleyici, "var_", None) is not None:
            ok = ok and _esit(olcekleyici.var_, M.var(ddof=0).to_numpy(), tol).all()
        assert ok, (
            f"[BO-07] Ölçekleyici (scaler) yalnız eğitimden uydurulmamış: ortalama/varyansı eğitimdeki model "
            f"satırlarınınkine (aktif bölgeler, eksiksiz satırlar) eşit değil; sütunlar {sut}. Her katta yalnız "
            f"eğitim dilimine fit, doğrulama/teste yalnız transform (D-21).")
    if kodlayici is not None:
        adlar = list(getattr(kodlayici, "feature_names_in_", []))
        if not adlar:
            raise ValueError("Kodlayıcı DataFrame ile fit edilmeli (feature_names_in_ gerekli).")
        M = model_satirlari(tr, aktif, profil, cfg)
        fazla = {a: sorted(set(map(str, k_)) ^ set(map(str, M[a].dropna().unique())))
                 for a, k_ in zip(adlar, kodlayici.categories_)}
        fazla = {a: v for a, v in fazla.items() if v}
        assert not fazla, (
            f"[BO-08] Kodlayıcı (encoder) yalnız eğitimden uydurulmamış: kategoriler eğitimdeki model "
            f"satırlarındaki değerlerle aynı değil, fark {fazla} (D-21).")
    if dusuk_hacim is not None:
        bekl, ver = _beklenen_dusuk_hacim(ham, cfg), set(dusuk_hacim)
        assert ver == bekl, (
            f"[BO-09] Düşük hacim listesi D-04 kuralına uymuyor: fazladan {_ornek(sorted(ver - bekl), cfg)}, eksik "
            f"{_ornek(sorted(bekl - ver), cfg)}. Liste yalnız {cfg['hacim']['olcum_penceresi'][0].date()} – "
            f"{cfg['hacim']['olcum_penceresi'][1].date()} verisinden, saatlik ortalama < "
            f"{cfg['hacim']['dusuk_hacim_esigi']} ile çıkar; doğrulama/test günlerini görmez (D-04).")
    if hacim_katmani is not None:
        bekl = _beklenen_katmanlar(ham, cfg)
        ver = pd.Series(hacim_katmani).reindex(bekl.index)
        yanlis = bekl.index[(ver != bekl).to_numpy()]
        assert len(yanlis) == 0, (
            f"[BO-10] Hacim katmanı D-04 kuralına uymuyor: {len(yanlis)} bölge (ör. {_ornek(yanlis, cfg)}). "
            f"İlk {cfg['hacim']['ilk_n']}: aktif bölgeler içinde ölçüm penceresi ortalamasına göre; eşitlikte "
            f"küçük bölge numarası (D-04, D-106).")
    if taban_ortalamalari is not None:
        b2a = tr[y].mean()
        assert _esit([taban_ortalamalari["B2a"]], [b2a], tol).all(), (
            f"[BO-11] B2a (eğitimdeki bütün hücrelerin ortalaması) eğitimden hesaplanmamış: "
            f"{taban_ortalamalari['B2a']} ≠ {b2a} (D-07).")
        b2b = tr.groupby(z)[y].mean()
        ver = pd.Series(taban_ortalamalari["B2b"]).reindex(b2b.index)
        fark = ~_esit(ver, b2b, tol)
        assert not fark.any(), (
            f"[BO-12] B2b (bölgenin eğitim ortalaması) eğitimden hesaplanmamış: {int(fark.sum())} bölgede fark "
            f"(ör. {_ornek(b2b.index[fark], cfg)}) (D-07, D-04).")


def sozlesme_denetimi(df, asama, *, profil="ana", kat=None, ham=None, kayitlar=None, kayit_surumu=None,
                      ozellik_fn=None, sinirlar=None, olcekleyici=None, olcekleyici_sutunlari=None,
                      kodlayici=None, dusuk_hacim=None, hacim_katmani=None, taban_ortalamalari=None,
                      config=None, gunluk=None, sessiz=False):
    """Veri Sözleşmesi v1.2 denetimi. Kural bozulursa kodlu, Türkçe AssertionError fırlatır.

    asama="ham_izgara": df = ham ızgara (bolge, zaman, y). kayitlar= verilirse kayıt filtreleri,
        hedef formülü ve kesinti listesi de denetlenir (kayit_surumu: "ana" | "sifir_mesafesiz" | "negatifsiz").
    asama="ozellikli": df = öznitelik tablosu; ham= ve ozellik_fn= zorunlu (izolasyon ve gelecek-bozma testi).
    asama="bolunmus": df = {"egitim", "dogrulama"/"test"} sözlüğü, kat= ("K1"…"K5", "R1"…"R3", "SON"), ham=
        zorunlu; sinirlar, olcekleyici, kodlayici, dusuk_hacim, hacim_katmani, taban_ortalamalari isteğe bağlı.
    Her aşamada: GN-01…GN-04 (gecikme ≥ 1, kaydırma ≥ 1, ısınma tutarlılığı, CONFIG sürümü) ve GN-05;
    bölgeye göre gruplama OZ-06…OZ-09, OZ-12 ve BO-04'te yeniden hesaplanarak denetlenir.
    """
    cfg = _cfg(config)
    gunluk = DEGISIKLIK_GUNLUGU if gunluk is None else gunluk
    if asama not in ASAMALAR:
        raise ValueError(f"asama {ASAMALAR} içinden biri olmalı, '{asama}' verildi.")
    if profil not in cfg["profiller"]:
        raise ValueError(f"profil {list(cfg['profiller'])} içinden biri olmalı, '{profil}' verildi.")
    _genel_denetim(cfg, profil, gunluk)
    if asama == "ham_izgara":
        _ham_denetim(df, cfg, kayitlar, cfg["kayit_filtreleri"]["ana_surum"] if kayit_surumu is None
                     else kayit_surumu)
    elif asama == "ozellikli":
        _ozellikli_denetim(df, cfg, profil, ham, ozellik_fn)
    else:
        _bolunmus_denetim(df, cfg, profil, kat, ham, sinirlar, olcekleyici, olcekleyici_sutunlari,
                          kodlayici, dusuk_hacim, hacim_katmani, taban_ortalamalari)
    if not sessiz:
        ek = f" · kat={kat}" if kat else ""
        print(f"✔ Sözleşme denetimi geçti · aşama={asama} · profil={profil}{ek} · CONFIG {cfg['CONFIG_SURUM']}")
    return True


def model_girdisi_denetimi(X, profil="ana", cfg=None, alternatif=False):
    """v1.1 · model girdisi X (her fit/predict'ten hemen önce): sütunlar yalnız profilin sözleşmedeki
    öznitelikleri (oznitelik_adlari(profil)['hepsi']) ve ilçe/hizmet bölgesi one-hot sütunlarıdır (D-08–D-11).
    MG-01: hedef, sınıf etiketi, bölge numarası, zaman ve ham ilçe/hizmet metni X'te yok.
    MG-02: X'te sözleşme dışı sütun yok (kara listedeki ham sütunlar dahil, D-93).
    v1.2 · alternatif=True yalnız D-11'deki 263 sütunlu bölge one-hot'u (CV alternatifi) denenirken verilir:
    o zaman CONFIG["bolge_kodlama"]["alternatif_onek"] önekli sütunlara da izin verilir."""
    cfg = _cfg(cfg)
    if profil not in cfg["profiller"]:
        raise ValueError(f"profil {list(cfg['profiller'])} içinden biri olmalı, '{profil}' verildi.")
    if not hasattr(X, "columns"):
        raise ValueError("X sütun adları olan bir DataFrame olmalı; dizide (array) sütun denetlenemez.")
    s, bk = cfg["sutunlar"], cfg["bolge_kodlama"]
    ham_metin = [s[k] for k in bk["one_hot"]]
    yasak = [s["hedef"], s["sinif"], s["bolge"], s["zaman"], *ham_metin]
    girmis = [c for c in X.columns if c in yasak]
    assert not girmis, (
        f"[MG-01] Model girdisinde öznitelik olmayan sütun var: {girmis}. Hedef ({s['hedef']}) ya da sınıf etiketi "
        f"({s['sinif']}) X'teyse model cevabı görür; bölge numarası ({s['bolge']}) sayı olarak modele girmez (D-11); "
        f"zaman ({s['zaman']}) anahtardır; ilçe/hizmet bölgesi yalnız one-hot olarak girer (D-01, D-11, D-13).")
    izinli = set(oznitelik_adlari(profil, cfg)["hepsi"])
    onekler = tuple(bk["one_hot_onekleri"]) + ((bk["alternatif_onek"],) if alternatif else ())
    one_hot = [c for c in X.columns if str(c).startswith(onekler) and c not in ham_metin]
    disari = [c for c in X.columns if c not in izinli and c not in one_hot]
    kara = [c for c in disari if c in kara_liste(cfg)]
    assert not disari, (
        f"[MG-02] Model girdisinde sözleşme dışı sütun var: {disari} (kara listedeki ham sütunlar: {kara}). X yalnız "
        f"'{profil}' profilinin öznitelikleri ve one-hot sütunlarından oluşur; biniş zamanı ve bölgesi dışındaki ham "
        f"sütunlar olay sonrası alandır, modele girmez (D-93, D-08–D-11).")
    return True

# %% [markdown]
# ## Testin testi
#
# Denetim fonksiyonu da bir koddur ve yanlış olabilir. Aşağıdaki iki hücre 5 bölge × 744 saatlik
# sentetik veri kurar (1 şehir geneli kesinti saati, ay dışı / 264-265 / süre ≤ 0 / negatif tutar /
# sıfır mesafe kayıtları ve 15 Ocak'tan sonra büyüyen bir bölge dahil), temiz boru hattının bütün
# aşamalardan geçtiğini gösterir, sonra **her kontrol kodu için bir girdiyi bilerek bozar** ve
# denetimin tam o kodla kırıldığını doğrular. Sonda iki kural daha denetlenir: kaynak koddaki her
# `assert` en az bir senaryoda kırılmış olmalı ve denetim kodunda 0 ve 1 dışında sabit sayı
# olmamalı (sabitler yalnız CONFIG'te).

# %%
# ════════════════════════════════════════════════════════════════════════════
# [4] Referans boru hattı + sentetik veri (testin testi bunlarla kurulur)
# Fonksiyonlar sözleşmeyi groupby ile uygular; denetim [3] beklenen değerleri pivot tabloyla
# AYRICA hesaplar, yani ikisi birbirini doğrular. Defterin asıl boru hattı bunları kullanabilir.
# Sabitlerin hepsi CONFIG'ten; SENTETIK yalnız test verisinin ayarıdır (proje sabiti değildir).
# ════════════════════════════════════════════════════════════════════════════
import operator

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


# ── Sentetik veri (yalnız testin testi) ────────────────────────────────────
SENTETIK = {
    "bolge_sayisi": 5,                       # 263 yerine 5 bölge (hız için)
    "ilk_n": 2,                              # 5 bölgede "ilk 10" yerine ilk 2
    "oranlar": {1: 25.0, 2: 10.0, 3: 3.0, 4: 1.0, 5: 0.03},  # saatte ortalama biniş
    "gec_buyuyen": (4, pd.Timestamp("2024-01-15"), 0.08),    # bölge 4: 15 Ocak'a kadar 0,08/sa → D-04'e göre düşük hacim
    "gunluk_genlik": 0.6, "hafta_sonu_carpani": 1.2,
    "kesinti_saati": pd.Timestamp("2024-01-20 03:00"),       # şehir geneli kayıt yok → D-100 kesinti
    "sirada_saat": pd.Timestamp("2024-01-12 15:00"),         # bozma senaryoları için sıradan bir saat
    "utc_farki_saat": 5,                                     # Ocak'ta New York = UTC − 5 (bozma senaryosu)
    "bolge_tablosu": {1: ("Manhattan", "Yellow Zone"), 2: ("Manhattan", "Yellow Zone"),
                      3: ("Brooklyn", "Boro Zone"), 4: ("Queens", "Airports"), 5: ("EWR", "EWR")},
}


def sentetik_bolge_tablosu(cfg):
    s = cfg["sutunlar"]
    return pd.DataFrame([(b, i, h) for b, (i, h) in SENTETIK["bolge_tablosu"].items()],
                        columns=[s["bolge"], s["ilce"], s["hizmet_bolgesi"]])


def sentetik_kayitlar(cfg):
    """Poisson sayımlardan yolculuk kayıtları + D-03/D-25'i sınayan özel kayıtlar."""
    s = cfg["sutunlar"]
    rng = np.random.default_rng(cfg["tohum"])
    saatler = izgara_saatleri(cfg)
    desen = (1 + SENTETIK["gunluk_genlik"] * np.sin(2 * np.pi * (saatler.hour - 9) / 24)) * \
        np.where(saatler.dayofweek >= 5, SENTETIK["hafta_sonu_carpani"], 1.0)
    parcalar = []
    for b in izgara_bolgeleri(cfg):
        oran = np.full(len(saatler), SENTETIK["oranlar"][b])
        gb, tarih, once = SENTETIK["gec_buyuyen"]
        if b == gb:
            oran[saatler < tarih] = once
        n = rng.poisson(oran * desen)
        n[saatler == SENTETIK["kesinti_saati"]] = 0
        bas = np.repeat(saatler.to_numpy(), n)
        parcalar.append(pd.DataFrame({s["binis_bolgesi"]: b, "_saat": bas}))
    k = pd.concat(parcalar, ignore_index=True)
    m = len(k)
    k[s["binis_zamani"]] = k.pop("_saat") + pd.to_timedelta(rng.integers(0, 3600, m), unit="s")
    k[s["inis_zamani"]] = k[s["binis_zamani"]] + pd.to_timedelta(rng.integers(180, 2400, m), unit="s")
    k[s["saglayici"]] = rng.choice([1, 2], m)
    k[s["inis_bolgesi"]] = rng.choice(izgara_bolgeleri(cfg), m)
    k[s["mesafe"]] = rng.uniform(0.3, 8, m).round(2)
    k[s["ucret"]] = (3 + 2.5 * k[s["mesafe"]]).round(2)
    k[s["toplam_tutar"]] = k[s["ucret"]] + 4.5
    k[s["yolcu"]] = 1.0
    k[s["tarife"]] = 1.0

    def kayit(pu, saat, dk=12.0, do=None, mesafe=2.0, ucret=12.0, toplam=16.5, saglayici=2):
        b = pd.Timestamp(saat)
        return {s["binis_bolgesi"]: pu, s["binis_zamani"]: b, s["inis_zamani"]: b + pd.Timedelta(minutes=dk),
                s["saglayici"]: saglayici, s["inis_bolgesi"]: pu if do is None else do, s["mesafe"]: mesafe,
                s["ucret"]: ucret, s["toplam_tutar"]: toplam, s["yolcu"]: 1.0, s["tarife"]: 1.0}

    ozel = [kayit(1, "2023-12-31 23:50"), kayit(1, "2024-02-01 00:05"),                # ay dışı (çıkar)
            kayit(264, "2024-01-05 12:10"), kayit(265, "2024-01-20 08:30"),            # PU 264/265 (çıkar)
            kayit(2, "2024-01-12 10:00", do=265),                                      # DO 265 (SAYILIR)
            kayit(1, "2024-01-09 14:05", dk=0), kayit(3, "2024-01-18 07:20", dk=-5),   # süre ≤ 0 (çıkar)
            kayit(1, "2024-01-16 18:12", dk=15, ucret=19.0, toplam=23.5),              # pozitif kayıt
            kayit(1, "2024-01-16 18:12", dk=15, ucret=-19.0, toplam=-23.5),            # (a) eşi var (çıkar)
            kayit(2, "2024-01-22 09:40", ucret=-10.0, toplam=-14.5),                   # (b) eşsiz (SAYILIR)
            kayit(3, "2024-01-19 13:30", dk=20, ucret=25.0, toplam=30.0),              # pozitif kayıt
            kayit(3, "2024-01-19 13:30", dk=20, ucret=-4.0, toplam=-5.0),              # (a) kısmi düzeltme, tutar farklı (çıkar, DÖ-2)
            kayit(1, "2024-01-27 03:15", dk=0, ucret=-5.0, toplam=-9.5),               # negatif + süre 0 (çıkar)
            kayit(1, "2024-01-11 11:11", mesafe=0.0), kayit(3, "2024-01-26 16:45", mesafe=0.0)]  # sıfır mesafe
    return pd.concat([k, pd.DataFrame(ozel)], ignore_index=True)

# %%
# ════════════════════════════════════════════════════════════════════════════
# [5] TESTİN TESTİ · her assert bilerek bozulmuş bir girdide gerçekten kırılıyor mu?
# 5 bölge × 744 saatlik sentetik veri (1 kesinti saati dahil) → temiz boru hattı denetimden geçer →
# her kontrol kodu için bir bozma senaryosu beklenen kodla kırılmalı → kapsama: kaynak koddaki
# her assert en az bir senaryoda kırıldı. Test CONFIG'i yalnız bölge sayısını, "ilk n"i ve kesinti
# listesini sentetik veriye uyarlar; denetim kodu aynıdır.
# ════════════════════════════════════════════════════════════════════════════
import ast
import copy
import inspect
import re
import textwrap

from sklearn.preprocessing import OneHotEncoder, StandardScaler

cfg_t = copy.deepcopy(CONFIG)
cfg_t["izgara"]["bolge_araligi"] = (1, SENTETIK["bolge_sayisi"])
cfg_t["hacim"]["ilk_n"] = SENTETIK["ilk_n"]
cfg_t["izgara"]["kesinti_saatleri"] = [SENTETIK["kesinti_saati"]]

s_ = cfg_t["sutunlar"]
z, t, y, SINIF = s_["bolge"], s_["zaman"], s_["hedef"], s_["sinif"]
ad = oznitelik_adlari("ana", cfg_t)
LAG1 = ad["gecikme"][min(ad["gecikme"])]
FARK_MA = ad["ortalama"][cfg_t["oznitelik"]["lag1_fark_bilesenleri"]["ortalama_penceresi"]]
KES, SIRADAN = SENTETIK["kesinti_saati"], SENTETIK["sirada_saat"]
ANA = cfg_t["kayit_filtreleri"]["ana_surum"]
SURUMLER = [v for v in cfg_t["kayit_filtreleri"]["surumler"] if v != ANA]


def cfg_ile(yol, deger):
    """cfg_t'nin kopyasında 'a.b.c' yolundaki değeri değiştirir."""
    c = copy.deepcopy(cfg_t)
    d, (*ust, son) = c, yol.split(".")
    for k in ust:
        d = d[k]
    d[son] = deger
    return c


# ── Temiz boru hattı ───────────────────────────────────────────────────────
ham_kayit = sentetik_kayitlar(cfg_t)
temiz, akis = kayit_filtrele(ham_kayit, cfg=cfg_t)
assert kesinti_saatlerini_bul(temiz, cfg_t) == [KES]
ham = izgara_uret(temiz, cfg_t)
lookup = sentetik_bolge_tablosu(cfg_t)


def ozf(h):  # doğru ozellik_fn
    return ozellik_uret(h, "ana", lookup, cfg_t)


ozl = ozf(ham)
dusuk = dusuk_hacimli_bolgeler(ham, cfg_t)
aktif = sorted(set(izgara_bolgeleri(cfg_t)) - set(dusuk))
K = kumelere_bol(ozl, "K1", cfg=cfg_t)
sinir = sinif_sinirlari(K["egitim"], cfg_t)
for a_ in K:
    K[a_][SINIF] = sinif_etiketi(K[a_], sinir, cfg_t)
OLC = [LAG1, *ad["ortalama"].values()]
KOD = [s_[k] for k in cfg_t["bolge_kodlama"]["one_hot"]]
M = model_satirlari(K["egitim"], aktif, cfg=cfg_t)
olc = StandardScaler().fit(M[OLC])
kod = OneHotEncoder(handle_unknown="ignore").fit(M[KOD])
katman = hacim_katmanlari(ham, cfg_t)
tab = taban_ortalamalari(K["egitim"], cfg_t)
BOL = dict(kat="K1", ham=ham, sinirlar=sinir, olcekleyici=olc, kodlayici=kod, dusuk_hacim=dusuk,
           hacim_katmani=katman, taban_ortalamalari=tab, config=cfg_t, sessiz=True)
S = kumelere_bol(ozl, cfg_t["bolme"]["son_kat_adi"], cfg=cfg_t)

print("Kayıt filtre akışı (sentetik):")
print(akis.to_string(index=False))

# ── DÖ-2 (v1.1): kısmi düzeltme kaydı artık (a)'da çıkar ───────────────────
# Bölge 3, 2024-01-19 13:30: beş alanlık anahtarı pozitif kaydıyla aynı, tutarı farklı (−5,00 / 30,00).
KISMI = ham_kayit.index[(ham_kayit[s_["binis_bolgesi"]] == 3)
                        & (ham_kayit[s_["binis_zamani"]] == pd.Timestamp("2024-01-19 13:30"))
                        & (ham_kayit[s_["toplam_tutar"]] < 0)]
harf = akis["filtre"].str.extract(r"^negatif \((\w)\)", expand=False)
adim = dict(zip(harf[harf.notna()], akis.loc[harf.notna(), "kayit"]))
assert (len(KISMI) == 1 and not temiz.index.isin(KISMI).any()
        and _pozitif_esi_var(ham_kayit, _negatif_maskesi(ham_kayit, cfg_t), cfg_t)[KISMI].all()
        and (adim["a"], adim["c"], adim["b"]) == (2, 0, 1)), \
    f"DÖ-2: kısmi düzeltme kaydı (a)'da çıkmadı ya da (b) sayısı 1 değil; negatif adımları: {adim}"
print(f"\nDÖ-2 ✔ kısmi düzeltme kaydı (bölge 3, 2024-01-19 13:30) (a)'da çıktı: (a) = {adim['a']} kayıt "
      f"(tam iptal + kısmi düzeltme), (c) = {adim['c']}, (b)'de sayılan = {adim['b']} (v1.0'da 2)")
print(f"\nDüşük hacimli bölgeler (1–14 Ocak): {dusuk} · aktif: {aktif} · katmanlar: {katman.to_dict()}\n")
print("── Temiz senaryolar: hepsi geçmeli ──")
sozlesme_denetimi(ham, "ham_izgara", kayitlar=temiz, config=cfg_t)
for v_ in SURUMLER:
    tz_, _ = kayit_filtrele(ham_kayit, v_, cfg_t)
    sozlesme_denetimi(izgara_uret(tz_, cfg_t), "ham_izgara", kayitlar=tz_, kayit_surumu=v_, config=cfg_t)
sozlesme_denetimi(ozl, "ozellikli", ham=ham, ozellik_fn=ozf, config=cfg_t)
sozlesme_denetimi(ozellik_uret(ham, "duyarlilik", lookup, cfg_t), "ozellikli", profil="duyarlilik", ham=ham,
                  ozellik_fn=lambda h: ozellik_uret(h, "duyarlilik", lookup, cfg_t), config=cfg_t)
sozlesme_denetimi(K, "bolunmus", **{**BOL, "sessiz": False})
sozlesme_denetimi(S, "bolunmus", kat=cfg_t["bolme"]["son_kat_adi"], ham=ham, config=cfg_t)

# ── v1.1: model girdisi, ortak değerlendirme satırları, bölge tablosu ────────
OH = [c for c in ozl.columns if str(c).startswith(tuple(cfg_t["bolge_kodlama"]["one_hot_onekleri"])) and c not in KOD]
X = M[[*ad["hepsi"], *OH]]  # eğitimdeki model satırlarından model girdisi
model_girdisi_denetimi(X, cfg=cfg_t)
print(f"✔ Model girdisi denetimi geçti · profil=ana · X: {len(ad['hepsi'])} öznitelik + {len(OH)} one-hot sütun")

# ── v1.2: 263 sütunlu bölge one-hot'u (D-11, yalnız CV alternatifi) yalnız alternatif=True ile geçer ──
ALT = cfg_t["bolge_kodlama"]["alternatif_onek"]
X_alt = X.join(pd.DataFrame({f"{ALT}{b}": (M[z] == b).astype(float) for b in sorted(M[z].unique())}, index=M.index))
model_girdisi_denetimi(X_alt, cfg=cfg_t, alternatif=True)
print(f"✔ v1.2 · bölge one-hot'u alternatif=True ile geçti · X: {X_alt.shape[1]} sütun "
      f"({X_alt.shape[1] - X.shape[1]} '{ALT}' sütunu); alternatif=False ile MG-02'de durur (senaryolar)")

E = degerlendirme_satirlari(S["test"], aktif, cfg_t)  # DÖ-1: SON katının test dilimi
ANA_SUT, DUY_SUT = [y, *ad["hepsi"]], [y, *oznitelik_adlari("duyarlilik", cfg_t)["hepsi"]]


def dolu_satir(sut):
    return int(S["test"][sut].notna().all(axis=1).sum())


assert set(E[z]) == set(izgara_bolgeleri(cfg_t)), "DÖ-1: ortak satırlar aktif ve düşük hacimli bütün bölgeleri kapsamalı."
assert len(E) == dolu_satir(ANA_SUT) and E[ANA_SUT].notna().all().all(), "DÖ-1: ortak satır = y ve ana öznitelikler dolu."
assert E[E[z].isin(aktif)].equals(model_satirlari(S["test"], aktif, cfg=cfg_t)), \
    "DÖ-1: ortak satırların aktif kısmı ana modelin satırlarıyla (D-02) aynı olmalı."
for yanlis in (lambda: degerlendirme_satirlari(model_satirlari(S["test"], aktif, cfg=cfg_t), aktif, cfg_t),
               lambda: degerlendirme_satirlari(S["test"].drop(columns=[FARK_MA]), aktif, cfg_t),
               lambda: degerlendirme_satirlari(S["test"], aktif,
                                               cfg_ile("olcutler.degerlendirme_satirlari", "model_bazinda"))):
    try:
        yanlis()
        raise AssertionError("degerlendirme_satirlari yanlış girdide durmadı.")
    except ValueError:
        pass
print(f"✔ DÖ-1 ortak satırlar · SON/test: {len(S['test'])} satır → ortak {len(E)} ({E[z].nunique()} bölge: aktif "
      f"{sorted(set(E[z]) & set(aktif))} + düşük hacim {sorted(set(E[z]) - set(aktif))}), dışarıda kalan "
      f"{len(S['test']) - len(E)}. v1.0'da (model bazında) B1 {dolu_satir([y, LAG1])}, duyarlılık profili "
      f"{dolu_satir(DUY_SUT)}, ana profil {dolu_satir(ANA_SUT)} satırda ölçülürdü.")

# bolge_tablosu_hazirla: ham lookup sütun adları → sözleşme adları; ızgara dışı bölgeler süzülür
ters = {s_[v]: k for k, v in cfg_t["veri"]["bolge_tablosu_sutunlari"].items()}
dis = list(cfg_t["izgara"]["dislanan_bolgeler"])
ham_lookup = pd.concat([lookup.rename(columns=ters),
                        pd.DataFrame({ters[z]: dis, ters[s_["ilce"]]: [np.nan] * len(dis),
                                      ters[s_["hizmet_bolgesi"]]: [np.nan] * len(dis)})], ignore_index=True)
assert bolge_tablosu_hazirla(ham_lookup, cfg_t).values.tolist() == lookup.values.tolist()
try:
    bolge_tablosu_hazirla(ham_lookup.assign(**{ters[s_["ilce"]]: ham_lookup[ters[s_["ilce"]]].where(
        ham_lookup[ters[z]] != 2)}), cfg_t)
    raise AssertionError("bolge_tablosu_hazirla boş ilçede durmadı.")
except ValueError as e:
    print(f"✔ bolge_tablosu_hazirla: sütunlar eşlendi, {dis} süzüldü; boş ilçede durdu → {e}")


# ── Bozma senaryoları ──────────────────────────────────────────────────────
def H(df=None, **kw):
    return sozlesme_denetimi(ham if df is None else df, "ham_izgara", **{"config": cfg_t, "sessiz": True, **kw})


def O(df=None, **kw):
    return sozlesme_denetimi(ozl if df is None else df, "ozellikli",
                             **{"ham": ham, "ozellik_fn": ozf, "config": cfg_t, "sessiz": True, **kw})


def B(kumeler=None, **kw):
    return sozlesme_denetimi(K if kumeler is None else kumeler, "bolunmus", **{**BOL, **kw})


def degis(df, maske, sutun, deger):
    d = df.copy()
    d.loc[maske(d), sutun] = deger
    return d


def ekle(df, satirlar):
    return pd.concat([df, satirlar], ignore_index=True)


def ozl_ile(sutun, deger_fn):
    d = ozl.copy()
    d[sutun] = deger_fn(d)
    return d


def ozf_gruplamasiz(h):  # zamana göre sıralı tabloda groupby'sız shift → komşu bölgenin değeri
    d = ozf(h)
    tum = h.sort_values([t, z]).reset_index(drop=True)
    tum["_l"] = tum[y].shift(min(ad["gecikme"]))
    return d.drop(columns=[LAG1]).merge(tum[[z, t, "_l"]].rename(columns={"_l": LAG1}), on=[z, t])


def ozf_girdisiz(h):  # verilen tabloyu değil, dışarıdaki ham'ı okuyor
    return ozf(ham)


def ozf_lag1fark_sizinti(h):  # lag1_fark = y − ma_168 (y(t) kullanıyor)
    d = ozf(h)
    d[ad["fark"]] = d[y] - d[FARK_MA]
    return d


def ozf_kaydirmasiz(h):  # pencereler shift(1) olmadan
    return ozellik_uret(h, "ana", lookup, cfg_ile("oznitelik.pencere_kaydirma", 0))


def ozf_cift_kaydirma(h):  # hedef önce bir saat kaydırılmış → lag_1 aslında y(t−2)
    hh = h.sort_values([z, t]).copy()
    hh[y] = hh.groupby(z)[y].shift(min(ad["gecikme"]))
    return ozellik_uret(hh, "ana", lookup, cfg_ile("oznitelik.pencere_kaydirma", cfg_t["oznitelik"]["pencere_kaydirma"]))


def sonradan_lag(kumeler):  # gecikmeler bölmeden SONRA, her kümede ayrı hesaplanmış
    out = {}
    for a, d in kumeler.items():
        d = d.sort_values([z, t]).copy()
        for k, n in ad["gecikme"].items():
            d[n] = d.groupby(z)[y].shift(k)
        out[a] = d
    return out


def ay_boyu(ham_):  # D-04 ölçüm penceresi yerine bütün ay (doğrulama/test günlerini görür)
    return cfg_ile("hacim.olcum_penceresi", (cfg_t["izgara"]["baslangic"], cfg_t["izgara"]["bitis"]))


TV = ekle(K["egitim"], K["dogrulama"])
pu_, tut_ = s_["binis_zamani"], s_["toplam_tutar"]
ozel = lambda kosul: ham_kayit[kosul(ham_kayit)]  # noqa: E731
iz_ = cfg_t["izgara"]

SENARYOLAR = [
    ("GN-01", "profile lag_0 eklendi", lambda: H(config=cfg_ile("profiller.ana.gecikmeler", (0, 1, 2, 3, 24, 168)))),
    ("GN-02", "pencere kaydırması 0", lambda: H(config=cfg_ile("oznitelik.pencere_kaydirma", 0))),
    ("GN-03", "lag_336 eklendi, eğitim başlangıcı unutuldu",
     lambda: H(config=cfg_ile("profiller.ana.gecikmeler", (1, 2, 3, 24, 336)))),
    ("GN-04", "CONFIG_SURUM artırıldı, günlüğe satır yok", lambda: H(config=cfg_ile("CONFIG_SURUM", "v1.3"))),
    ("GN-05", "ham ızgarada yinelenen satır", lambda: H(ekle(ham, ham.iloc[[0]]))),
    ("HI-01", "y sütunu yok", lambda: H(ham.drop(columns=[y]))),
    ("HI-02", "saat başına yuvarlanmamış zaman", lambda: H(degis(ham, lambda d: d.index == 0, t,
                                                                 ham[t].iloc[0] + pd.Timedelta(minutes=30)))),
    ("HI-03", "bölge 264 ızgarada", lambda: H(degis(ham, lambda d: d[z] == max(izgara_bolgeleri(cfg_t)), z,
                                                    iz_["dislanan_bolgeler"][0]))),
    ("HI-04", "ay dışı saat (1 Şubat 00:00)", lambda: H(degis(ham, lambda d: d.index == 0, t,
                                                              cfg_t["veri"]["ay_bitis"]))),
    ("HI-05", "bir bölge-saat eksik", lambda: H(ham.drop(index=ham.index[1]))),
    ("HI-06", "kesinti dışı saatte NaN", lambda: H(degis(ham, lambda d: (d[t] == SIRADAN) & (d[z] == 1), y, np.nan))),
    ("HI-07", "kesinti saatinde bir bölge 0", lambda: H(degis(ham, lambda d: (d[t] == KES) & (d[z] == 1), y, 0.0))),
    ("HI-08", "kesirli sayım", lambda: H(degis(ham, lambda d: (d[t] == SIRADAN) & (d[z] == 1), y, 2.5))),
    ("HI-09", "ay dışı kayıt temizde kalmış",
     lambda: H(kayitlar=ekle(temiz, ozel(lambda k: k[pu_] < cfg_t["veri"]["ay_baslangic"])))),
    ("HI-10", "biniş bölgesi 264 kaydı kalmış",
     lambda: H(kayitlar=ekle(temiz, ozel(lambda k: k[s_["binis_bolgesi"]].isin(iz_["dislanan_bolgeler"]))))),
    ("HI-11", "süre ≤ 0 kaydı kalmış",
     lambda: H(kayitlar=ekle(temiz, ozel(lambda k: (k[s_["inis_zamani"]] <= k[pu_]) & (k[tut_] > 0))))),
    ("HI-12", "eşi olan negatif kayıt kalmış",
     lambda: H(kayitlar=ekle(temiz, ozel(lambda k: (k[tut_] < 0) & (k[pu_] == pd.Timestamp("2024-01-16 18:12")))))),
    ("HI-13", "negatifsiz sürümde negatif var", lambda: H(kayitlar=temiz, kayit_surumu="negatifsiz")),
    ("HI-14", "sıfır mesafesiz sürümde sıfır mesafe var", lambda: H(kayitlar=temiz, kayit_surumu="sifir_mesafesiz")),
    ("HI-15", "bir hücrede y bir fazla",
     lambda: H(degis(ham, lambda d: (d[t] == SIRADAN) & (d[z] == 1), y,
                     ham.loc[(ham[t] == SIRADAN) & (ham[z] == 1), y].iloc[0] + 1), kayitlar=temiz)),
    ("HI-16", "kesinti listesi boş bırakılmış",
     lambda: H(izgara_uret(temiz, cfg_ile("izgara.kesinti_saatleri", [])), kayitlar=temiz,
               config=cfg_ile("izgara.kesinti_saatleri", []))),
    ("OZ-01", "lag_24 sütunu yok", lambda: O(ozl.drop(columns=[ad["gecikme"][24]]))),
    ("OZ-02", "trip_distance öznitelik tablosunda", lambda: O(ozl_ile(s_["mesafe"], lambda d: 1.0))),
    ("OZ-03", "bir satır eksik", lambda: O(ozl.drop(index=ozl.index[0]))),
    ("OZ-04", "ısınma kaybı bir saat kaymış", lambda: O(ozl_ile(t, lambda d: d[t] - sure(1, cfg_t)))),
    ("OZ-05", "tablo fillna(0) ile doldurulmuş", lambda: O(ozl.fillna(0))),
    ("OZ-06", "lag_1 groupby'sız (zamana göre sıralı tablo)", lambda: O(ozf_gruplamasiz(ham))),
    ("OZ-07", "ma_3 shift(1) olmadan", lambda: O(ozl_ile(ad["ortalama"][3], lambda d: d.groupby(z)[y].transform(
        lambda x: x.rolling(3).mean())))),
    ("OZ-08", "roll_std_24h ddof = 0", lambda: O(ozl_ile(ad["std"][24], lambda d: ozellik_uret(
        ham, "ana", lookup, cfg_ile("oznitelik.std_ddof", 0))[ad["std"][24]]))),
    ("OZ-09", "lag1_fark = y − ma_168 (tabloda)", lambda: O(ozf_lag1fark_sizinti(ham))),
    ("OZ-10", "saat UTC'den alınmış", lambda: O(ozl_ile(cfg_t["takvim"]["saat"],
                                                       lambda d: (d[t] + sure(SENTETIK["utc_farki_saat"], cfg_t)).dt.hour))),
    ("OZ-11", "bir satırda ilçe one-hot'u boş", lambda: O(degis(ozl, lambda d: d.index == 0,
                                                               [c for c in ozl if c.startswith(cfg_t["bolge_kodlama"]["one_hot_onekleri"][0])
                                                                and c != s_["ilce"]], 0))),
    ("OZ-12", "ozellik_fn groupby'sız shift", lambda: O(ozellik_fn=ozf_gruplamasiz)),
    ("OZ-13", "ozellik_fn girdisini kullanmıyor", lambda: O(ozellik_fn=ozf_girdisiz)),
    ("OZ-14", "ozellik_fn lag1_fark'ta y(t) kullanıyor", lambda: O(ozellik_fn=ozf_lag1fark_sizinti)),
    ("OZ-14", "ozellik_fn pencereleri kaydırmıyor", lambda: O(ozellik_fn=ozf_kaydirmasiz)),
    ("OZ-15", "ozellik_fn fazladan bir saat kaydırıyor", lambda: O(ozellik_fn=ozf_cift_kaydirma)),
    ("BO-01", "rastgele bölme", lambda: B({"egitim": TV.sample(frac=1, random_state=cfg_t["tohum"]).iloc[:len(K["egitim"])],
                                           "dogrulama": TV.sample(frac=1, random_state=cfg_t["tohum"]).iloc[len(K["egitim"]):]})),
    ("BO-02", "test 12 saat erken başlıyor",
     lambda: B({"egitim": S["egitim"], "test": ozl[ozl[t] >= S["test"][t].min() - sure(12, cfg_t)]},
               kat=cfg_t["bolme"]["son_kat_adi"], sinirlar=None, olcekleyici=None, kodlayici=None,
               dusuk_hacim=None, hacim_katmani=None, taban_ortalamalari=None)),
    ("BO-03", "K1 doğrulaması 72 saat",
     lambda: B({"egitim": K["egitim"], "dogrulama": ozl[(ozl[t] >= K["dogrulama"][t].min())
                                                         & (ozl[t] <= K["dogrulama"][t].max() + sure(24, cfg_t))]})),
    ("BO-04", "gecikmeler bölmeden sonra hesaplanmış", lambda: B(sonradan_lag(K))),
    ("BO-05", "sınırlar eğitim + doğrulamadan", lambda: B(sinirlar=sinif_sinirlari(TV, cfg_t))),
    ("BO-06", "etiket y ≥ sınır ile", lambda: B({a: d.assign(**{SINIF: (d[y] >= d[z].map(sinir)).astype(float)})
                                                 for a, d in K.items()})),
    ("BO-07", "ölçekleyici eğitim + doğrulamaya fit", lambda: B(olcekleyici=StandardScaler().fit(
        model_satirlari(TV, aktif, cfg=cfg_t)[OLC]))),
    ("BO-08", "kodlayıcı bütün bölgelere fit", lambda: B(kodlayici=OneHotEncoder(handle_unknown="ignore").fit(
        K["egitim"][KOD]))),
    ("BO-09", "düşük hacim listesi bütün aydan", lambda: B(dusuk_hacim=dusuk_hacimli_bolgeler(ham, ay_boyu(ham)))),
    ("BO-10", "hacim katmanları bütün aydan", lambda: B(hacim_katmani=hacim_katmanlari(ham, ay_boyu(ham)))),
    ("BO-11", "B2a eğitim + doğrulamadan", lambda: B(taban_ortalamalari={**tab, "B2a": TV[y].mean()})),
    ("BO-12", "B2b eğitim + doğrulamadan", lambda: B(taban_ortalamalari={**tab, "B2b": TV.groupby(z)[y].mean()})),
    ("MG-01", "X'e y eklenmiş", lambda: model_girdisi_denetimi(X.assign(**{y: M[y]}), cfg=cfg_t)),
    ("MG-02", "X'e trip_distance eklenmiş", lambda: model_girdisi_denetimi(X.assign(**{s_["mesafe"]: 1.0}), cfg=cfg_t)),
    ("MG-02", "bölge one-hot'u alternatif=False ile", lambda: model_girdisi_denetimi(X_alt, cfg=cfg_t)),
]

satirlar, ornek_mesaj = [], {}
for beklenen, aciklama, calistir in SENARYOLAR:
    try:
        calistir()
        yakalanan = "KIRILMADI"
    except AssertionError as e:
        m = re.match(r"\[([A-Z]{2}-\d{2})\]", str(e))
        yakalanan = m.group(1) if m else "KODSUZ"
        ornek_mesaj.setdefault(yakalanan, str(e))
    satirlar.append((beklenen, aciklama, yakalanan, "✔" if yakalanan == beklenen else "✘"))

sonuc = pd.DataFrame(satirlar, columns=["kod", "bozma senaryosu", "yakalanan", "durum"])
print("\n── Bozma senaryoları ──")
print(sonuc.to_string(index=False))

# ── Kapsama ve CONFIG kuralı ──────────────────────────────────────────────
DENETIM_FONKSIYONLARI = [sozlesme_denetimi, _genel_denetim, _anahtar_tekil, _ham_denetim, _kayit_denetimi,
                         _ozellikli_denetim, _bolunmus_denetim, _gecmis_oznitelik_farklari, _hedef_pivotu,
                         _hacim_ortalamasi, _beklenen_dusuk_hacim, _beklenen_katmanlar, _negatif_maskesi,
                         _pozitif_esi_var, _esit, _ornek, sure, izgara_saatleri, izgara_bolgeleri, kara_liste,
                         oznitelik_adlari, en_uzun_geriye_bakis, tanimli_katlar, kat_araliklari, bozma_anlari,
                         model_satirlari, degerlendirme_satirlari, bolge_tablosu_hazirla, model_girdisi_denetimi]
agaclar = [ast.parse(textwrap.dedent(inspect.getsource(f))) for f in DENETIM_FONKSIYONLARI]
assert_kodlari = [re.match(r"\[([A-Z]{2}-\d{2})\]", "".join(
    p.value for p in ast.walk(n.msg) if isinstance(p, ast.Constant) and isinstance(p.value, str))).group(1)
    for a in agaclar for n in ast.walk(a) if isinstance(n, ast.Assert)]
sabitler = sorted({n.value for a in agaclar for n in ast.walk(a) if isinstance(n, ast.Constant)
                   and type(n.value) in (int, float) and n.value not in (0, 1)})

assert (sonuc["durum"] == "✔").all(), "Bazı senaryolar beklenen kodla kırılmadı (yukarıdaki ✘ satırları)."
assert len(assert_kodlari) == len(set(assert_kodlari)), "Aynı kod birden çok assert'te kullanılmış."
assert set(assert_kodlari) == set(KONTROLLER), "KONTROLLER listesi ile koddaki assert'ler farklı."
assert set(sonuc["yakalanan"]) == set(assert_kodlari), \
    f"Hiç kırılmamış assert: {sorted(set(assert_kodlari) - set(sonuc['yakalanan']))}"
assert not sabitler, f"Denetim kodunda CONFIG dışı sabit sayı var: {sabitler}"
print(f"\n✔ TESTİN TESTİ GEÇTİ: denetim kodundaki {len(assert_kodlari)} assert'in her biri kendi bozma "
      f"senaryosunda kırıldı ({len(SENARYOLAR)} senaryo); temiz veri bütün aşamalardan geçti; "
      f"denetim kodunda 0 ve 1 dışında sabit sayı yok.")
print("\nÖrnek hata mesajı (OZ-14):\n" + ornek_mesaj["OZ-14"])
for k_ in ("HI-12", "MG-01", "MG-02"):
    print(f"\nÖrnek hata mesajı ({k_}, v1.1):\n" + ornek_mesaj[k_])
