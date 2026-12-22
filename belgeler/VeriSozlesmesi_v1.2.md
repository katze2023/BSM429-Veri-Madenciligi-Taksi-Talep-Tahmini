GİRDİLER: Veri Sözleşmesi v1.1 · config_denetim v1.2 (.ipynb, .py) · Karar Günlüğü v2.3 · devir_Adim-2 · devir_Adim-3 · P10 denetimleri (Adım 2, Adım 3) · v1.1 kaynakları: Veri Sözleşmesi v1.0 · config_denetim v1.0 · Grup kararları 2026-12-08 · v1.0 kaynakları: Karar Günlüğü v2 · VeriProfilKarti (sürüm belirtilmedi) · KuralDefteri v1.1 · Analiz-Tasarimi denetimi v1

# Veri Sözleşmesi v1.2 · BSM 429 · k1 (Saatlik talep)

## 1. Veri Sözleşmesi (data contract)

Bu tanımlar projenin geri kalanında değişmez. Değişiklik yalnız CONFIG'te yapılır: `CONFIG_SURUM` artar, günlüğe satır yazılır, `sozlesme_denetimi` her aşamada denetler. Parantezde karar ID'si; **(v1.1)** = v1.1'de değişen madde; YENİ KARARLAR karara bağlandı (bölüm 6). v1.2'de (9 Aralık) bu bölümdeki tanımların hiçbiri değişmedi: yalnız Adım 2–3'ün yerel sabitleri CONFIG'e taşındı ve 263 bölgelik one-hot alternatifi için önek eklendi (bölüm 2–5).

| Madde | Tanım |
|---|---|
| Analiz birimi | 1 satır = 1 bölge (PULocationID 1–263) × 1 takvim saati. Karar anı saat başı t, ufuk (horizon) 1 saat: t'de [t−1, t) ve öncesi bilinir, [t, t+1) tahmin edilir (D-01, D-90). |
| Hedef | y(z,t) = #{i ∈ R : PUᵢ = z, ⌊binişᵢ⌋saat = t}; R = filtrelerden geçen kayıtlar; t kesinti saatiyse y = NaN. Birim biniş/saat; yolcu sayısı kullanılmaz (D-01, D-02, D-92). |
| Izgara, sıfır, kesinti | 263 × 744 = 195.672 hücre; 1 Oca 00:00 – 31 Oca 23:00, NY yerel saati, biniş saat başına aşağı yuvarlanır. Kaydı olmayan hücre = 0 ("kayıtlı biniş"). Kesinti (outage): şehir geneli saatlik biniş ≤ 0 → o saat 263 bölgede NaN; NaN gecikmelere taşınır, doldurulmaz; eksik öznitelikli satır o modelden çıkar, sayısı yazılır (D-02, D-100). |
| Dışlanan kayıt **(v1.1)** | Ay dışı biniş · PU 264/265 · süre ≤ 0 · negatif tutar (fare ya da total < 0): (a) VendorID, biniş/iniş zamanı ve bölgesi aynı, negatif olmayan eşi varsa çıkar, tutara bakılmaz (kısmi düzeltme dahil); (b) eşsiz, süre > 0, PU geçerli → sayılır; (c) kalanı çıkar. Sayılır: inişi 264/265, > 180 dk, > 100 mil (mesafesi toplam mesafeye girmez), sıfır mesafe. Duyarlılık sürümleri: sıfır mesafesiz · negatifsiz. Uygulama sırası yazıldığı gibi, her adımın sayısı filtre akış tablosunda (D-03, D-16, D-24, D-25, D-104, DÖ-2). |
| Dışlanan bölge, katman | 264/265 ızgarada yok. Düşük hacim: 1–14 Oca saatlik ortalaması < 0,13 → modele girmez, değerlendirmede kalır. Katman: ilk 10 (aktifler, 1–14 Oca ortalaması; eşitlikte küçük bölge no) / orta / düşük (D-03, D-04, D-106). |
| Zaman kesimleri | Isınma (warm-up) 1 Oca 00:00 – 7 Oca 23:00 · eğitim + doğrulama 8 Oca 00:00 – 24 Oca 23:00 · test 25 Oca 00:00 – 31 Oca 23:00; test bütün seçimler dondurulunca bir kez açılır (D-05, D-94). |
| Çapraz doğrulama | 5 × 48 sa genişleyen pencere (expanding window), ayar ve τ seçimi (gün = 00:00–23:00): K1 8–14 → 15–16 · K2 8–16 → 17–18 · K3 8–18 → 19–20 · K4 8–20 → 21–22 · K5 8–22 → 23–24. Sağlamlık 3 × 72, ayar seçilmez: 8–15 → 16–18 · 8–18 → 19–21 · 8–21 → 22–24. Bir saatin tüm bölgeleri aynı kümede; eğitim sonu < doğrulama başı [H09-sunum · s.37]; ort. ± ss, B1'e fark (D-06). |
| Başlangıç kaybı, bölme sınırı | En uzun geriye bakış 168 sa: bölge başına ilk 168 saat düşer (263 × 168 = 44.184 satır; duyarlılık profilinde 24 sa). Gecikme ve pencereler bölmeden ÖNCE, kesintisiz seride, bölge bölge hesaplanır; doğrulama/test saatinin gecikmesi önceki saatin gerçekleşmiş değeridir (D-08, D-93). |
| Taban çizgileri (baseline) | Regresyon: B1 = y(t−1) [Yönerge · s.29], B2a = eğitim ort. (tüm hücreler), B2b = bölgenin eğitim ort., B3 = y(t−168), son 3 / 24 saatin ort. Sınıflandırma: hepsi çoğunluk, kalıcılık 1[y(t−1) > sınır], "hepsi yoğun" referans. Ortalama ve sınır yalnız eğitimden; aynı katlar, tek tablo (D-07). |
| Sınıf sınırı | sınır(z) = max(Q₀,₇₅(y_eğitim(z)), 1); yoğun = 1[y > sınır], sınıra eşit saat yoğun değil. Q doğrusal ara değerle, NaN saat dışarıda; her katta yalnız o katın eğitim diliminden [çıkarım: H03-ders-notu · s.27, s.34–35]; Q₀,₉₀ yalnız duyarlılık satırı (D-13, D-103). |
| Sınıflandırma | Budanmış karar ağacı + rastgele orman, aktif bölgelerde; düşük hacimli bölgede tahmin = 1[eğitim ort. > sınır]. Sınıf ağırlığı (class weight) "balanced"; yoğun oran < 0,15 ise SMOTE ayrı deneme, yalnız eğitim katında. Karar eşiği (decision threshold) τ ∈ {0,05; 0,10; …; 0,95}: 5 katın ortalama F2'si en yüksek olan seçilip dondurulur (D-13, D-14, D-102, D-105). |
| Regresyon, hedef dönüşümü | Budanmış regresyon ağacı + rastgele orman (+ süre kalırsa kNN). log1p(y) ile ham y CV'de kıyaslanır; expm1 ile geri çevrilir, negatif tahmin 0'a çekilir; ölçütler biniş/saat. Ölçekleme yalnız kNN ve kümelemede, z-skoru, yalnız eğitimden [H03-ders-notu · s.35–36] (D-12, D-21). |
| Ölçütler **(v1.1)** | Regresyon: MAE (ana), RMSE, işaretli hata (tahmin − gerçek), R²; katman ve bölge medyan MAE; MAPE yok. Sınıflandırma: F2 (ana) [H09-sunum · s.11], duyarlılık (recall), kesinlik (precision), karışıklık matrisi, PR, ROC, MCC. Tablodaki bütün yöntemler (tabanlar, duyarlılık profili dahil) **ortak** satırlarda ölçülür: 263 bölge, y ve ana profilin bütün öznitelikleri dolu; dışarıda kalan satır sayısı yazılır; eğitim D-02 [Yönerge · s.12, s.29]. Başarı eşikleri (dondurulmuş, 263 bölge, seçilen τ'da): test MAE ≤ 0,90 × B1 MAE; duyarlılık ≥ 0,80; F2 ≥ F2(kalıcılık) + 0,05; eğitim, CV, test yan yana (D-15, D-26, DÖ-1). |
| Rastgele tohum | 42, her yerde `CONFIG["tohum"]` (D-94, D-101). |

| Öznitelik (ana profil) | Tanım (D-08–D-11) | t'de bilinir? |
|---|---|---|
| lag_k, k ∈ {1, 2, 3, 24, 168} | y(z, t−k), bölge içinde | Evet¹ |
| ma_w (w = 3, 24, 168), roll_std_24h | ort. / ss. (n − 1) y(z, t−w … t−1): shift(1), sonra pencere | Evet |
| lag1_fark | lag_1 − ma_168; iki bileşen de geçmiş | Evet |
| saat, haftanın günü, hafta sonu, tatil | 0–23; Pzt = 0; Cmt/Paz; 1 ve 15 Oca; sin/cos yalnız kNN | Evet (takvim) |
| ilçe, hizmet bölgesi | lookup one-hot; 263 bölge one-hot yalnız CV alternatifi | Evet (sabit) |
| 17 ham sütun, küme etiketi, y(z,t) | kara liste: modele girmez (D-93, D-17) | **Hayır** |
| Duyarlılık profili (aynı katlar) | lag {1, 2, 3, 24}; ma_168, lag1_fark yok; eğitim 2 Oca'tan | Evet |

¹ [t−1, t) t'de kapanmıştır: geçmiş veride tam; canlı kullanımda bitmemiş yolculuklar kayıtlı olmayabilir (D-24 m.10).

---

## 2–5. Kod: CONFIG, denetim, testin testi, değişiklik günlüğü

Kod `config_denetim_v1.2.ipynb` defterinde (aynısı `config_denetim_v1.2.py`). Defter temiz bir çekirdekte (kernel) baştan sona çalıştırıldı; çıktılar içinde. v1.1 dosyaları değiştirilmedi.

| Çıktı | Hücre | İçerik |
|---|---|---|
| 2 · CONFIG | [1] | Tek sözlük; her alanın yanında karar ID'si; 8 Aralık 2026'da onaylanan 14 alan `# ONAYLANDI 2026-12-08: D-1xx` ile işaretli (v1.0'da `# ONAY BEKLİYOR`). **v1.1:** `olcutler.degerlendirme_satirlari = "ortak"` (DÖ-1); `eslesme_tutari`, `eslesme_ondalik` çıktı (DÖ-2); `veri.bolge_tablosu_sutunlari` eklendi (D-11, D-16). **v1.2:** Adım 2–3'ün yerel sabitleri taşındı: `veri`'ye 9 alan (indirme adresleri, payment_type sütunu ve 0 kodu, store_and_fwd_flag, Zone, tutar bileşenleri, bölge tablosundaki eksik metinleri, figür klasörü), `eda`'ya `yarim_sent` ve `caa_ceyrekleri` (D-108, `# ONAYLANDI 2026-12-09`); `bolge_kodlama.alternatif_onek = "bolge_"` (D-11). Değerler aynı; `kesinti_saatleri` Adım 3'te ölçüldü ve boş kaldı. Kara liste, profiller, katlar, eşikler ve öteki adımların (OLAP, kümeleme, anomali, EDA) sabitleri de burada. |
| 3 · `sozlesme_denetimi(df, asama, ...)` | [3] | 48 kodlu assert; mesajlar Türkçe ve kural/karar ID'si içerir. `ham_izgara` (HI-01…16): bölge kümesi, 744 saat, NaN yalnız kesinti saatinde, dışlananlar yok; `kayitlar=` verilirse kayıt filtreleri, hedef formülü ve kesinti listesi de. `ozellikli` (OZ-01…15): saat sayısı = 744 − 168, lag_k = y.shift(k), pencereler shift(1) sonra, lag1_fark, takvim, bölge izolasyonu, gelecek-bozma testi (lag1_fark ve pencereler dahil). `bolunmus` (BO-01…12): eğitim < doğrulama < test, kat tarihleri, bölme sınırında gecikme, sınırlar/ölçekleyici/kodlayıcı/düşük hacim/katman/B2 yalnız eğitimden. Her aşamada GN-01…05: gecikme ≥ 1, kaydırma ≥ 1, ısınma tutarlılığı, CONFIG sürümü, tekil anahtar. **v1.1:** HI-12 beş alanlık anahtarla, tutarsız (DÖ-2). `model_girdisi_denetimi(X, profil, cfg)`: MG-01 hedef, sınıf etiketi, bölge numarası, zaman, ham ilçe/hizmet metni X'te yok; MG-02 X yalnız profilin öznitelikleri + one-hot, kara liste yok. Yardımcılar: `degerlendirme_satirlari(df, aktif_bolgeler)` ortak satırları seçer (DÖ-1); `bolge_tablosu_hazirla(lookup)` eşlemeyi uygular, 1–263'ü süzer, boş ilçe/hizmet bölgesinde durur. Toplam 50 kodlu assert. **v1.2:** `model_girdisi_denetimi(X, alternatif=True)` 263 sütunlu bölge one-hot'una (önek `bolge_`) MG-02'de izin verir; varsayılan (ana model) değişmedi, assert sayısı aynı. |
| 4 · Testin testi | [4], [5] | 5 bölge × 744 saatlik sentetik veri (1 kesinti saati, ay dışı / 264-265 / süre ≤ 0 / negatif / sıfır mesafe kayıtları, sonradan büyüyen bir bölge). Temiz boru hattı bütün aşamalardan geçti; 51 bozma senaryosunun her biri beklenen kodla kırıldı; kaynak koddaki 50 assert'in hepsi en az bir kez kırıldı; denetim kodunda 0 ve 1 dışında sabit sayı yok. **v1.1 ek kontrolleri:** kısmi düzeltme kaydı (a)'da çıkıyor, (b) = 1; ortak satırlar 5 bölgenin hepsini kapsıyor ve aktif kısmı `model_satirlari` ile aynı; model girdisi temiz X'te geçiyor; `bolge_tablosu_hazirla` boş ilçede duruyor. pandas 3.0.5 ve 2.2.3'te çıktı birebir aynı. **v1.2:** temiz X'e bölge one-hot'u eklenince `alternatif=True` ile geçiyor; yeni senaryo: aynı X `alternatif=False` ile → MG-02; GN-04 senaryosunun bozma değeri `"v1.3"`; 52 senaryonun hepsi beklenen kodla kırıldı (Ek A, pandas 2.2.3). |
| 5 · Değişiklik günlüğü | [1] `CONFIG_SURUM`, [2] `DEGISIKLIK_GUNLUGU` | Satır: sürüm · tarih · alan · eski → yeni · karar · gerekçe · yeniden çalıştırılacak adımlar (`etkilenen_adimlar()` doldurur; v1.1 satırları onu çağırdığı için `ETKI_HARITASI` ve `etkilenen_adimlar` günlüğün üstüne taşındı). GN-04, CONFIG_SURUM ile son satır farklıysa durdurur. **v1.2:** 7 satır (yerel sabitler, D-108 çeyrekleri, alternatif önek, kesinti ölçümü, `ETKI_HARITASI`); `ETKI_HARITASI`'nda Adım 2–3'ün çalışırken okuduğu 10 bölüm düzeltildi (P10 Adım 2, B8). |

Testin testi özeti: GN 5/5 · HI 16/16 · OZ 15/15 · BO 12/12 · MG 2/2 assert kendi bozma senaryosunda kırıldı. v1.1 senaryoları: X'e `y` eklemek → MG-01; X'e `trip_distance` eklemek → MG-02. v1.2 senaryosu: bölge one-hot'lu X'i `alternatif=False` ile vermek → MG-02 (toplam 52 senaryo). Örnekler: `fillna(0)` → OZ-05; ma_3'te shift yok → OZ-07 ve OZ-14; lag1_fark = y − ma_168 → OZ-09 ve OZ-14; zamana göre sıralı tabloda groupby'sız shift → OZ-06 ve OZ-12; rastgele bölme → BO-01; gecikmeyi bölmeden sonra hesaplamak → BO-04; etikette `>=` → BO-06; ölçekleyiciyi eğitim + doğrulamaya fit etmek → BO-07; düşük hacim listesini bütün aydan çıkarmak → BO-09.

**v1.1'de kodda değişen yerler** (bütün liste; başka satır değişmedi, `diff` ile denetlendi):

| Hücre · yer | Değişiklik | Madde |
|---|---|---|
| [1] `CONFIG_SURUM` | `"v1.0"` → `"v1.1"` | 1 |
| [1] 14 alanın yorumu | `# ONAY BEKLİYOR: D-1xx` → `# ONAYLANDI 2026-12-08: D-1xx` (D-100, 101, 102, 103, 105, 106, 107) | 1 |
| [1] `olcutler.degerlendirme_satirlari` | `"model_bazinda"` → `"ortak"`, yorum DÖ-1 | DÖ-1 |
| [1] `kayit_filtreleri.eslesme_tutari`, `eslesme_ondalik` | silindi | DÖ-2 |
| [1] `veri.bolge_tablosu_sutunlari` | eklendi | 6a |
| [2] `DEGISIKLIK_GUNLUGU` | 5 satır v1.1; `ETKI_HARITASI` + `etkilenen_adimlar` listenin üstüne taşındı (içerik aynı) | 2 |
| [3] `KONTROLLER` | HI-12 açıklaması; MG-01, MG-02 eklendi | 3, 6b |
| [3] `_pozitif_esi_var`, HI-12 mesajı | eşleşme beş alanlık anahtarla, tutarsız | 3 |
| [3] yeni: `degerlendirme_satirlari`, `bolge_tablosu_hazirla`, `model_girdisi_denetimi` | eklendi | 5, 6a, 6b |
| [4] `kayit_filtrele` | (a) beş alanlık anahtarla; akıştaki DÖ-2 tanı satırı silindi | 3 |
| [4] `sentetik_kayitlar` | kısmi düzeltme kaydının yorumu (b) → (a); veri aynı | 4 |
| [5] testin testi | DÖ-2 assert'i; temiz X ile MG geçişi; `degerlendirme_satirlari` testi; MG-01/MG-02 senaryoları; yeni fonksiyonlar sabit/kapsama taramasında; HI-12, MG örnek mesajları | 4, 5, 6b, 7 |
| [5] `bolge_tablosu_hazirla` kısa kontrolü | eklendi (istenmedi; çıkarılabilir) | 6a |
| [5] GN-04 senaryosu | bozma değeri `"v1.1"` → `"v1.2"`: v1.1 artık geçerli sürüm, eski değerle senaryo kırılmazdı | 7 |
| Başlıklar, belge satırları | GİRDİLER, sürüm etiketleri (v1.0 → v1.1), [1] işaret açıklamasına ONAYLANDI satırı, [3] kod önekleri (MG), kullanım örneğine 3 satır, [2]'deki örnek satır v1.1 → v1.2 | sürüm |

**v1.2'de kodda değişen yerler** (bütün liste; başka satır değişmedi, `diff` ile denetlendi; [4] değişmedi, Adım 3'ün 3.1 kopyalarıyla birebir aynı):

| Hücre · yer | Değişiklik | Neden |
|---|---|---|
| [1] `CONFIG_SURUM` | `"v1.1"` → `"v1.2"` | sürüm |
| [1] `veri` | 9 alan eklendi: `veri_indirme_tabani`, `bolge_indirme_tabani`, `odeme_turu_sutunu`, `odeme_turu_esnek_kodu`, `magaza_bayrak_sutunu`, `bolge_adi_sutunu`, `tutar_bilesenleri`, `bolge_tablosu_eksik_metinleri`, `figur_klasoru` (değerler Adım 2–3'tekiyle aynı) | yerel sabitler tek kaynakta |
| [1] `eda` | `yarim_sent` (0,005) ve `caa_ceyrekleri` ((0,25; 0,75), `# ONAYLANDI 2026-12-09: D-108`) eklendi | D-27 m.6, D-108 |
| [1] `bolge_kodlama` | `alternatif_onek = "bolge_"` eklendi | D-11 |
| [1] işaret açıklaması | `# ONAYLANDI 2026-12-09: D-108` satırı ve v1.2 notu | sürüm |
| [2] `ETKI_HARITASI` | 10 bölümün satırına Adım 2 ve/veya Adım 3 eklendi | P10 Adım 2, B8 |
| [2] `DEGISIKLIK_GUNLUGU` | 7 satır v1.2; örnek satırın gerekçesi "Adım 3 ölçümü (temiz kayıtlar, D-100)" | günlük |
| [3] `model_girdisi_denetimi` | `alternatif=False` parametresi; `True` iken `alternatif_onek` önekli sütunlar MG-02'den geçer | D-11 |
| [3] `KONTROLLER["MG-02"]` | açıklamaya alternatif notu | D-11 |
| [5] testin testi | bölge one-hot'lu X `alternatif=True` ile geçiyor; yeni senaryo `alternatif=False` → MG-02; GN-04 bozma değeri `"v1.3"` | test |
| Başlıklar | GİRDİLER, sürüm etiketleri (v1.1 → v1.2), [3] başlığı ve kullanım örneği | sürüm |

Değişiklik günlüğü (v1.0 + v1.1 + v1.2):

| Sürüm | Tarih | Alan | Eski → yeni | Karar | Gerekçe | Yeniden çalıştır |
|---|---|---|---|---|---|---|
| v1.0 | 2026-12-08 | (tümü) | — → ilk sürüm | D-01…D-27, D-90…D-96; D-100…D-107 onay bekliyor | Karar Günlüğü v2'den ilk CONFIG (P8) | — |
| v1.1 | 2026-12-08 | (onay) 14 alan, CONFIG'te `# ONAYLANDI 2026-12-08` | ONAY BEKLİYOR → ONAYLANDI (değerler aynı) | D-100, D-101, D-102, D-103, D-105, D-106, D-107 | Grup kararı 2026-12-08: önerildiği gibi onaylandı | — (değer değişmedi) |
| v1.1 | 2026-12-08 | `olcutler.degerlendirme_satirlari` | `model_bazinda` → `ortak` | DÖ-1 (D-02) | Karşılaştırma tablosundaki bütün yöntemler (tabanlar, duyarlılık profili dahil) aynı satırlarda ölçülür: 263 bölge, hedef ve ana profilin bütün öznitelikleri dolu; dışarıda kalan satır sayısı tabloya yazılır. Model eğitimi D-02'deki gibi kalır. | Adım 6 + Power BI Model sayfası |
| v1.1 | 2026-12-08 | `kayit_filtreleri.eslesme_tutari` | `toplam_tutar` → — (alan çıkarıldı) | DÖ-2 (D-25 a, D-104) | (a) eşleşmesi beş alanlık anahtarla (VendorID, biniş/iniş zamanı, biniş/iniş bölgesi); tutar şartı kalktı: hedef tutarı değil yolculuğu sayar. Kısmi düzeltme kaydı artık (a)'da çıkar. | Adım 3–8 + Power BI (+ duyarlılık tablosu) |
| v1.1 | 2026-12-08 | `kayit_filtreleri.eslesme_ondalik` | `2` → — (alan çıkarıldı) | DÖ-2 (D-104) | Tutar karşılaştırılmadığı için yuvarlama gereksiz; D-104 yalnız filtre sırası olarak kaldı. | Adım 3–8 + Power BI (+ duyarlılık tablosu) |
| v1.1 | 2026-12-08 | `veri.bolge_tablosu_sutunlari` | — (yeni alan) → `{LocationID: bolge, Borough: ilce, service_zone: hizmet_bolgesi}` | D-11, D-16 | Gerçek bölge tablosunun sütunlarını sözleşme adlarına bağlar (`bolge_tablosu_hazirla`); mevcut bir değeri değiştirmez. | Adım 2–8 + Power BI |
| v1.2 | 2026-12-09 | `veri`: 8 yeni alan (indirme adresleri, `odeme_turu_sutunu`, `odeme_turu_esnek_kodu`, `magaza_bayrak_sutunu`, `bolge_adi_sutunu`, `tutar_bilesenleri`, `figur_klasoru`) | — (Adım 2'de `ADIM2_YEREL`) → aynı değerler | D-04, D-11, D-20, D-27, D-91 | Adım 2'nin ölçüm sabitleri tek kaynağa taşındı; Adım 2 kodu v1.3 bunları CONFIG'ten okur. | — (değer değişmedi) |
| v1.2 | 2026-12-09 | `eda.yarim_sent` | — (`ADIM2_YEREL`) → `0.005` | D-27 m.6 | Adım 2'deki bileşen toplamı tanısının "yuvarlama düzeyi" sınırı ($). | — (değer değişmedi) |
| v1.2 | 2026-12-09 | `veri.bolge_tablosu_eksik_metinleri` | — (Adım 3'te `ADIM3_YEREL`) → `('Unknown', 'N/A')` | D-11, D-20 | Bölge tablosundaki metin kılıklı eksikleri tanır (Adım 3, 3.5). | — (değer değişmedi) |
| v1.2 | 2026-12-09 | `eda.caa_ceyrekleri` | — (`ADIM3_YEREL`) → `(0.25, 0.75)` | D-108 | Hedefte betimsel 1,5 × ÇAA taramasının çeyrekleri (grup kararı 2026-12-09, seçenek A). | — (değer değişmedi) |
| v1.2 | 2026-12-09 | `bolge_kodlama.alternatif_onek` | — (yeni alan) → `'bolge_'` | D-11 | 263 sütunlu bölge one-hot'u yalnız CV alternatifi; `model_girdisi_denetimi(X, alternatif=True)` MG-02'de bu öneke izin verir, varsayılan aynı. | Adım 5–6 (yalnız CV alternatifi) |
| v1.2 | 2026-12-09 | `izgara.kesinti_saatleri` | `[]` → `[]` (ölçüldü, değişmedi) | D-100 | Adım 3 ölçümü (temiz kayıtlar): şehir geneli saatlik toplamı 0 olan saat yok; inceleme listesi de boş. | — (değer değişmedi) |
| v1.2 | 2026-12-09 | `ETKI_HARITASI` ([2]) | Adım 2–3'ün okuduğu bölümler eksik → 10 bölüm düzeltildi | — (P10 Adım 2, B8) | Adım 2–3 çalışırken okunan bölümler kayda alındı. | — (yalnız belge) |

## 6. YENİ KARARLAR (8 Aralık 2026'da karara bağlandı)

| ID | Ne | Önerilen değer | Gerekçe | Onaylandı |
|---|---|---|---|---|
| D-100 | Kesinti saati tanımı (D-02'nin eşiği) | Kesinti = temiz kayıtlarda 1–263 bölgelerinin saatlik biniş toplamı ≤ 0; o saatte bütün bölgeler NaN. Ayrıca toplamı, aynı günün-saatinin 1–24 Oca medyanının 0,10'undan az olan saatler inceleme listesine yazılır (NaN yapılmaz). Ölçümden sonra liste `kesinti_saatleri`'ne girer (v1.1). | "Veri yok"u "talep düşük"ten kesin ayıran tek işaret hiç kaydın olmamasıdır; göreli eşik gerçek bir düşüşü NaN yapıp Adım 8'in arayacağı bulguyu siler (D-19, D-18). Kural öğrenmediği için bölmeden önce uygulanabilir [H03-ders-notu · s.35–36]; inceleme medyanı test haftasını görmez. Eşik değeri derste yok [ders dışı]. Risk: D-02 gereği tek bir kesinti saati, ma_168 yüzünden sonraki 168 saatin satırlarını model dışına iter. Sentetik testte kesinti 10 Ocak 03:00'e konunca K1'in doğrulama dilimindeki (15–16 Ocak) bütün satırlar düştü; eşiği dar tutmanın bir nedeni bu. | ✔ 2026-12-08, önerildiği gibi. `kesinti_saatleri` v1.1'de hâlâ boş; Adım 2–3 ölçümünden sonra ayrı bir sürümle yazılır (önerideki "(v1.1)" notu bu yüzden ileri kaydı). |
| D-101 | Rastgele tohum (random seed) | `tohum = 42` (orman, SMOTE, k-ortalamalar, denetim); kümeleme kararlılığında ikinci başlangıç 43 | D-94 sabit tohum istiyor, değer vermiyor. 42, H09 şablonundaki `train_test_split` örneğiyle aynı [H09-sunum · s.56]; değer önemsiz, tek yerde durması önemli. | ✔ 2026-12-08, önerildiği gibi |
| D-102 | Karar eşiği taraması | τ ∈ {0,05; 0,10; …; 0,95} (19 aday), her model için ayrı; 5 katın doğrulama F2 ortalaması en yüksek τ; F2 263 bölgede (düşük hacimli bölgelerin kural tahmini dahil); eşitlikte küçük τ | Eşik bir iş kararıdır, 0,5 yalnız gelenek [H09-sunum · s.21, s.28]. Kaba ızgara doğrulama dilimine aşırı uymayı sınırlar ve denenen sayı yazılabilir [H01-ders-notu · s.7, s.21, s.25]. 263 bölge D-26 kapsamıyla aynı. Küçük τ duyarlılığı artırır; YN daha pahalı kabul edildi (D-15). | ✔ 2026-12-08, önerildiği gibi |
| D-103 | Yüzdelik hesap yöntemi | `quantile(0.75, interpolation="linear")` (pandas/numpy varsayılanı); NaN saatler dışarıda | Yöntem derste tanımlı değil [ders dışı]. Varsayılan yöntem tekrar üretilebilir ve ek açıklama gerektirmez; "y > sınır" kuralıyla birlikte sınıfı belirler. | ✔ 2026-12-08, önerildiği gibi |
| D-104 | Negatif tutar eşleşmesi (D-25'in uygulaması) | Negatif = fare_amount < 0 ya da total_amount < 0. (a) anahtarı: VendorID, biniş ve iniş zamanı, biniş ve iniş bölgesi ~~+ round(\|total_amount\|, 2)~~ (DÖ-2 ile kalktı); eş = aynı anahtarlı, negatif olmayan kayıt. Sıra: ay dışı → 264/265 → süre ≤ 0 → (a) → (c); her adımın sayısı filtre akış tablosunda. | D-25 "mutlak tutar" diyor, sütun ve yuvarlama vermiyor; total_amount bütün ücret bileşenlerini içerir; ondalık karşılaştırma yuvarlama ister. Not: süre ≤ 0 ve 264/265 önce çıktığı için (c) grubu bu sırayla boş kalır; sayısı yine raporlanır. | Kısmen · 2026-12-08: yalnız filtre sırası kaldı. (a) tutar şartı DÖ-2 ile kalktı; `eslesme_tutari`, `eslesme_ondalik` CONFIG'ten çıktı. Negatif tanımı D-25'ten (`negatif_sutunlar`). |
| D-105 | SMOTE tetikleyicisi | Yoğun oran son eğitim penceresinde (8–24 Oca, aktif bölgeler, son sınırlarla) ölçülür; < 0,15 ise SMOTE'lu yapılandırma CV'de ayrı deneme olur ve günlüğe yazılır; `k_neighbors = 5` (kütüphane varsayılanı); her katta yalnız eğitim katına uygulanır (imblearn Pipeline) | D-13 "oran eğitimde ölçülür" diyor ama kümeyi ve bölgeleri yazmıyor; model aktif bölgelerde eğitildiği için oran oradan. Yeniden örnekleme yalnız eğitim katında, test dengelenmez [H09-sunum · s.49]; SMOTE derste işlendi [H09-sunum · s.49–50]. | ✔ 2026-12-08, önerildiği gibi |
| D-106 | Hacim katmanında sıralama ve eşitlik | "İlk 10": aktif bölgeler içinde 1–14 Oca saatlik ortalamasına göre; eşitlikte küçük PULocationID önce | D-04 sıralama ölçüsünü ve eşitliği yazmıyor; liste her çalıştırmada aynı çıkmalı. | ✔ 2026-12-08, önerildiği gibi |
| D-107 | Denetim ayarları | Bozma büyüklüğü +1.000.000; ondalık tolerans 1e-9; bozma anları K1–K5 doğrulama başları + test başı (CONFIG'ten türetilir) | Sonucu değiştirmez, yalnız denetimin duyarlılığını belirler. Gelecek-bozma testi [ders dışı]; dayanağı: pencere yalnız t'den önceki saatleri görmeli [çıkarım: H03-ders-notu · s.35]. | ✔ 2026-12-08, önerildiği gibi |

## DEĞİŞİKLİK ÖNERİLERİ (8 Aralık 2026'da karara bağlandı)

**DÖ-1 · D-02 (kilitli) · Karşılaştırma tablosunda ortak değerlendirme satırları**
- **Karar (2026-12-08): kabul edildi.** Bütün yöntemler (tabanlar ve duyarlılık profili dahil) ana profilin bütün öznitelikleri ve hedefi dolu olan ortak satırlarda ölçülür; dışarıda kalan satır sayısı tabloya yazılır. Model eğitimi D-02'deki gibi kalır. Uygulama: `olcutler.degerlendirme_satirlari = "ortak"`, `degerlendirme_satirlari(df, aktif_bolgeler)`. Sentetik testte (kesinti 20 Oca 03:00) SON katının test dilimi 840 satırdan 580 ortak satıra iner, 260 satır dışarıda kalır; v1.0 kuralıyla B1 ve duyarlılık profili 840, ana profil 580 satırda ölçülürdü.
- Sorun: D-02'ye göre her model kendi eksik öznitelikli satırlarını çıkarır. Kesinti saati varsa ana profil (lag_168, ma_168) B1'den ve duyarlılık profilinden daha çok satır kaybeder; aynı tablodaki yöntemler farklı satırlarda ölçülmüş olur. Yönerge aynı bölmeyi ve aynı test penceresini istiyor [Yönerge · s.12, s.29].
- Öneri: Model eğitimi D-02'deki gibi kalır. Karşılaştırma tablosundaki bütün yöntemler (tabanlar ve duyarlılık profili dahil) ana profilin bütün öznitelikleri ve hedefi dolu olan **ortak** satırlarda ölçülür; dışarıda kalan satır sayısı tabloya yazılır.
- Etkisi: Kesinti listesi boşsa hiçbir satır değişmez. CONFIG'te `olcutler.degerlendirme_satirlari = "model_bazinda"` (D-02) duruyor; onaylanırsa `"ortak"` olur (v1.1).

**DÖ-2 · D-25 (kilitli) · Kısmi düzeltme kaydı ikinci yolculuk sayılıyor**
- **Karar (2026-12-08): kabul edildi, ölçüm beklenmeden.** D-25 (a) eşleşmesi beş alanlık anahtarla yapılır (VendorID, biniş zamanı, iniş zamanı, biniş bölgesi, iniş bölgesi); tutar şartı kalkar. Grubun gerekçesi: hedef tutarı değil yolculuğu sayar; aynı sağlayıcıda aynı saniyede başlayıp biten ve aynı bölgeler arasındaki iki kayıt aynı yolculuktur. D-104 yalnız filtre sırası olarak kalır. Uygulama: `kayit_filtrele` ve `_pozitif_esi_var` güncellendi, HI-12 mesajı uyduruldu, akış tablosundaki DÖ-2 tanı satırı kaldırıldı. Sentetik testte kısmi düzeltme kaydı artık (a)'da çıkıyor: (a) = 2, (b) = 1 (v1.0'da 2).
- Sorun: (a) eşleşmesi tutar eşitliği istiyor. Aynı VendorID, biniş/iniş zamanı ve bölgesiyle pozitif kaydı olan ama tutarı farklı (ör. kısmi iade) bir negatif kayıt (b)'ye düşer ve aynı yolculuk iki kez sayılır. Sentetik testte bu durum bilerek kuruldu ve kayıt (b)'de sayıldı.
- Öneri: Adım 3'te bu grubu ayrıca sayın (referans `kayit_filtrele` akış tablosundaki "(b) içinde anahtarı eşleşen, tutarı farklı" satırı). Sayı 0 ise kural değişmez. 0 değilse önerim: (a)'yı yalnız beş alanlık anahtarla eşleşecek biçimde genişletmek (tutar şartı kalkar); etkisi D-24'teki duyarlılık tablosuna eklenir.

## Doğrulamalar ve notlar

v1.0 notları (değişmedi):

- **B01 (karar anı):** Karar Günlüğü bunu D-90 ve D-26 ile çözmüş: karar anı saat başı t, ufuk 1 saat. Sözleşme ve denetim buna göre kuruldu (GN-01, OZ-14, OZ-15).
- **Profil kartıyla tutarlılık:** Karar Günlüğü'ndeki sayılar (18; 12.018; 870; 1.983; 59; 60.371; 140.162 + 31.465 = 171.627; %61,1; %39,5; 71; 195.672) kartla aynı. %4,3: 8–24 Oca günlük ortalaması 96.524,9, 25–31 Oca 100.675,1 → %4,30 [hesap: kartın günlük toplamları]. Ay toplamı 2.952.588, kartla aynı.
- **Tek sayfa (v1.0):** 1. bölüm A4'te 9 punto, 12 mm kenar boşluğuyla tek sayfaya sığıyor (pandoc → Chrome PDF ile denetlendi). v1.1 için aşağıya bakın.
- **Kapsam dışı:** Model ayar ızgaraları (α, derinlik, ağaç sayısı, k) ve k-ortalamalar için k aralığı bu sözleşmede yok; deney günlüğünde (D-94) tanımlanıp sayılır.
- **Ölçek denemesi (v1.0 kodu; v1.1'de yinelenmedi):** 263 bölge × 744 saat, yaklaşık 2,57 milyon sentetik kayıtla üç aşama da geçti (pandas 2.2.3): `ham_izgara` + kayıtlar 1,4 sn, `ozellikli` 3,2 sn, `bolunmus` 0,1 sn. Gerçek veri bu oturumda çalıştırılmadı; gerçek veriyle ilgili yeni sayı üretilmedi.
- **Kullanım:** `bolunmus` aşamasına kümeler D-02 satır çıkarmasından önceki hâliyle (bütün bölge-saatler) verilir; modelin gördüğü satırları `model_satirlari()` seçer. `ozellikli` aşaması ozellik_fn'i 8 kez yeniden çalıştırır (izolasyon + 6 kesim anı).

v1.1 notları:

- **Gerçek veri:** Bu oturumda da çalıştırılmadı; v1.1 gerçek veriyle ilgili yeni sayı üretmedi. DÖ-2'nin gerçek veride (a) sayısına etkisi Adım 3'ün filtre akış tablosunda görülecek. Yukarıdaki 840 / 580 / 260 ve (a) = 2, (b) = 1 sayıları sentetik test verisinindir.
- **MG-01 / MG-02 ayrımı:** İstenen iki bozma senaryosunun ayrı assert'lerde kırılması için MG-01 öznitelik tablosunda bulunup modele girmemesi gereken sütunları (hedef, sınıf etiketi, bölge numarası, zaman, ham ilçe/hizmet metni), MG-02 sözleşme dışı her sütunu (kara listedeki 17 ham sütun dahil) yakalar. İkisi tek assert'te birleşseydi `y` ve `trip_distance` aynı kodla kırılır, ikinci assert hiç kırılmazdı. Ek denemelerde (deftere eklenmedi) `bolge`, `zaman`, `ilce`, `hizmet_bolgesi`, `yogun` → MG-01; `lag_5`, `fare_amount`, duyarlılık profilinde `lag_168` → MG-02; öznitelik alt kümesi (kNN seçimi gibi) geçer.
- **Bilinen sınır:** sin/cos takvim sütunları (yalnız kNN, D-10) ve 263 bölgelik one-hot alternatifi (D-11) için CONFIG'te sütun adı ya da önek yok; bu girdiler MG-02'de durur. kNN ya da bölge one-hot denenirse adları CONFIG'e eklemek yeni bir sürüm gerektirir.
- **`degerlendirme_satirlari` girdisi:** Kümenin tamamı verilir (`kumelere_bol` çıktısı). `aktif_bolgeler` satır seçmez; tabloda bölge eksikse hata mesajı eksiklerin hangilerinin düşük hacimli olduğunu söyler (en olası hata: `model_satirlari` çıktısını vermek). `CONFIG` `"ortak"` değilse ya da ana profilin bir özniteliği tabloda yoksa durur.
- **Açık nokta (grubun kararı):** DÖ-2 önerisindeki "etkisi D-24'teki duyarlılık tablosuna eklenir" kısmı 8 Aralık kararında geçmiyor. Akıştaki tanı satırı kaldırıldığı için kısmi düzeltme sayısı artık ayrı görünmüyor; (a) satırı onu tam iptallerle birlikte sayıyor. Etki raporda gösterilecekse ayrı karar gerekir.
- **`bolge_tablosu_hazirla`:** Önce 1–263'ü süzer, sonra boşluk arar; 264/265'in boş alanları durdurmaz. Ham sütun adları `CONFIG["veri"]["bolge_tablosu_sutunlari"]`'nden, hedef adlar `CONFIG["sutunlar"]` anahtarlarından okunur.
- **Tek sayfa (v1.1):** 1. bölüm DÖ-1 ve DÖ-2 metniyle uzadı. pandoc → Chrome PDF, A4, 9 pt Liberation Sans, 12 mm kenarla 6 ayar denendi (satır aralığı 1,15 / 1,2 / 1,25 × hücre dolgusu 1px 3px / 2px 4px): v1.0 altısında da, v1.1 beşinde tek sayfa; satır aralığı 1,25 ve dolgu 2px 4px'te yalnız ¹ dipnotu ikinci sayfaya geçiyor. v1.0 denetiminin tam CSS'i bilinmediği için o koşul birebir yeniden üretilemedi.

v1.2 notları:

- **Gerçek veri (9 Aralık):** Adım 2 ve Adım 3 gerçek veride çalıştı. `ham_izgara` aşamasının üç sözleşme denetimi (ana, sıfır mesafesiz, negatifsiz; `kayitlar=` ile, HI-09…HI-16 dahil) geçti. Temiz kayıtlarda kesinti saati yok, liste boş kaldı. Filtre akışı: (a) 30.935, (b) 6.456, (c) 0 kayıt (Adım 3, 3.3).
- **Değerler aynı:** v1.2'deki bütün yeni alanlar Adım 2–3'te kullanılan değerlerin aynısıdır. Ana defter v4 (CONFIG v1.2 + Adım 2 v1.3 + Adım 3 v1.3) tam boyutlu sentetik veriyle baştan sona çalıştı; 30 hücrenin çıktıları v1.1 ile kurulmuş defterinkilerle aynı. Farklar yalnız sürüm etiketi ve değişiklik günlüğü tablosu.
- **Bilinen sınır (v1.1'den güncellendi):** 263 bölgelik one-hot alternatifinin öneki artık CONFIG'te; MG-02 bu sütunları `alternatif=True` ile kabul ediyor. OZ-11'in "her satırda tam bir 1" kuralı yalnız ilçe ve hizmet bölgesi öneklerine uygulanır; alternatif denenirse bölge one-hot grubunun bütünlüğü Adım 5'te ayrıca sınanmalıdır. sin/cos takvim sütunları (yalnız kNN, D-10) için CONFIG'te hâlâ ad yok; kNN denenirse yeni bir sürüm gerekir.
- **D-108:** Adım 3'ün yeni kararıdır (Karar Günlüğü v2.2'den beri); çeyrekleri `eda.caa_ceyrekleri`'ndedir. Bölüm 6, sözleşme aşamasının (P8) kararlarını listeler; D-108 o listeye eklenmedi.

## Ek A · Testin testi çıktısı (v1.2, pandas 2.2.3)

```text
Kayıt filtre akışı (sentetik):
                                                    filtre     islem  kayit
                                      ay dışı biniş (D-03) çıkarıldı      2
                              biniş bölgesi 264/265 (D-03) çıkarıldı      2
                                           süre ≤ 0 (D-25) çıkarıldı      3
negatif (a): pozitif eşi var → iptal/düzeltme (D-25, DÖ-2) çıkarıldı      2
                        negatif (c): doğrulanamayan (D-25) çıkarıldı      0
                      negatif (b): eşsiz ve geçerli (D-25)   SAYILDI      1

DÖ-2 ✔ kısmi düzeltme kaydı (bölge 3, 2024-01-19 13:30) (a)'da çıktı: (a) = 2 kayıt (tam iptal + kısmi düzeltme), (c) = 0, (b)'de sayılan = 1 (v1.0'da 2)

Düşük hacimli bölgeler (1–14 Ocak): [4, 5] · aktif: [1, 2, 3] · katmanlar: {1: 'ilk10', 2: 'ilk10', 3: 'orta', 4: 'dusuk', 5: 'dusuk'}

── Temiz senaryolar: hepsi geçmeli ──
✔ Sözleşme denetimi geçti · aşama=ham_izgara · profil=ana · CONFIG v1.2
✔ Sözleşme denetimi geçti · aşama=ham_izgara · profil=ana · CONFIG v1.2
✔ Sözleşme denetimi geçti · aşama=ham_izgara · profil=ana · CONFIG v1.2
✔ Sözleşme denetimi geçti · aşama=ozellikli · profil=ana · CONFIG v1.2
✔ Sözleşme denetimi geçti · aşama=ozellikli · profil=duyarlilik · CONFIG v1.2
✔ Sözleşme denetimi geçti · aşama=bolunmus · profil=ana · kat=K1 · CONFIG v1.2
✔ Sözleşme denetimi geçti · aşama=bolunmus · profil=ana · kat=SON · CONFIG v1.2
✔ Model girdisi denetimi geçti · profil=ana · X: 14 öznitelik + 8 one-hot sütun
✔ v1.2 · bölge one-hot'u alternatif=True ile geçti · X: 25 sütun (3 'bolge_' sütunu); alternatif=False ile MG-02'de durur (senaryolar)
✔ DÖ-1 ortak satırlar · SON/test: 840 satır → ortak 580 (5 bölge: aktif [1, 2, 3] + düşük hacim [4, 5]), dışarıda kalan 260. v1.0'da (model bazında) B1 840, duyarlılık profili 840, ana profil 580 satırda ölçülürdü.
✔ bolge_tablosu_hazirla: sütunlar eşlendi, [264, 265] süzüldü; boş ilçede durdu → Bölge tablosunda ilçesi ya da hizmet bölgesi boş kalan 1 bölge var (ör. [2]). Izgaradaki her bölge (1–5) bir ilçe ve bir hizmet bölgesiyle one-hot kodlanır; boş değer bilinmeyen kategori demektir. Tabloyu düzeltin (D-11, D-16).

── Bozma senaryoları ──
  kod                              bozma senaryosu yakalanan durum
GN-01                        profile lag_0 eklendi     GN-01     ✔
GN-02                         pencere kaydırması 0     GN-02     ✔
GN-03  lag_336 eklendi, eğitim başlangıcı unutuldu     GN-03     ✔
GN-04    CONFIG_SURUM artırıldı, günlüğe satır yok     GN-04     ✔
GN-05                 ham ızgarada yinelenen satır     GN-05     ✔
HI-01                                 y sütunu yok     HI-01     ✔
HI-02              saat başına yuvarlanmamış zaman     HI-02     ✔
HI-03                           bölge 264 ızgarada     HI-03     ✔
HI-04                 ay dışı saat (1 Şubat 00:00)     HI-04     ✔
HI-05                         bir bölge-saat eksik     HI-05     ✔
HI-06                      kesinti dışı saatte NaN     HI-06     ✔
HI-07                 kesinti saatinde bir bölge 0     HI-07     ✔
HI-08                                kesirli sayım     HI-08     ✔
HI-09                 ay dışı kayıt temizde kalmış     HI-09     ✔
HI-10               biniş bölgesi 264 kaydı kalmış     HI-10     ✔
HI-11                        süre ≤ 0 kaydı kalmış     HI-11     ✔
HI-12                eşi olan negatif kayıt kalmış     HI-12     ✔
HI-13               negatifsiz sürümde negatif var     HI-13     ✔
HI-14     sıfır mesafesiz sürümde sıfır mesafe var     HI-14     ✔
HI-15                      bir hücrede y bir fazla     HI-15     ✔
HI-16               kesinti listesi boş bırakılmış     HI-16     ✔
OZ-01                            lag_24 sütunu yok     OZ-01     ✔
OZ-02           trip_distance öznitelik tablosunda     OZ-02     ✔
OZ-03                              bir satır eksik     OZ-03     ✔
OZ-04                 ısınma kaybı bir saat kaymış     OZ-04     ✔
OZ-05              tablo fillna(0) ile doldurulmuş     OZ-05     ✔
OZ-06 lag_1 groupby'sız (zamana göre sıralı tablo)     OZ-06     ✔
OZ-07                        ma_3 shift(1) olmadan     OZ-07     ✔
OZ-08                        roll_std_24h ddof = 0     OZ-08     ✔
OZ-09             lag1_fark = y − ma_168 (tabloda)     OZ-09     ✔
OZ-10                         saat UTC'den alınmış     OZ-10     ✔
OZ-11               bir satırda ilçe one-hot'u boş     OZ-11     ✔
OZ-12                 ozellik_fn groupby'sız shift     OZ-12     ✔
OZ-13             ozellik_fn girdisini kullanmıyor     OZ-13     ✔
OZ-14      ozellik_fn lag1_fark'ta y(t) kullanıyor     OZ-14     ✔
OZ-14           ozellik_fn pencereleri kaydırmıyor     OZ-14     ✔
OZ-15      ozellik_fn fazladan bir saat kaydırıyor     OZ-15     ✔
BO-01                               rastgele bölme     BO-01     ✔
BO-02                  test 12 saat erken başlıyor     BO-02     ✔
BO-03                       K1 doğrulaması 72 saat     BO-03     ✔
BO-04        gecikmeler bölmeden sonra hesaplanmış     BO-04     ✔
BO-05               sınırlar eğitim + doğrulamadan     BO-05     ✔
BO-06                         etiket y ≥ sınır ile     BO-06     ✔
BO-07         ölçekleyici eğitim + doğrulamaya fit     BO-07     ✔
BO-08                kodlayıcı bütün bölgelere fit     BO-08     ✔
BO-09              düşük hacim listesi bütün aydan     BO-09     ✔
BO-10                 hacim katmanları bütün aydan     BO-10     ✔
BO-11                    B2a eğitim + doğrulamadan     BO-11     ✔
BO-12                    B2b eğitim + doğrulamadan     BO-12     ✔
MG-01                               X'e y eklenmiş     MG-01     ✔
MG-02                   X'e trip_distance eklenmiş     MG-02     ✔
MG-02         bölge one-hot'u alternatif=False ile     MG-02     ✔

✔ TESTİN TESTİ GEÇTİ: denetim kodundaki 50 assert'in her biri kendi bozma senaryosunda kırıldı (52 senaryo); temiz veri bütün aşamalardan geçti; denetim kodunda 0 ve 1 dışında sabit sayı yok.

Örnek hata mesajı (OZ-14):
[OZ-14] Gelecek-bozma testi: 2024-01-15 00:00:00 ve sonrasındaki y değerleri değiştirildi; 2024-01-15 00:00:00 anına kadarki şu öznitelikler değişti: ['lag1_fark']. Bu sütunlar t anından sonrasını görüyor (shift eksik, ileri/merkezli pencere ya da y(t) kullanımı) (D-90, D-09, D-11).

Örnek hata mesajı (HI-12, v1.1):
[HI-12] Pozitif eşi olan 1 negatif kayıt temiz veride kalmış: 5 alanlık anahtarı (VendorID, tpep_pickup_datetime, tpep_dropoff_datetime, PULocationID, DOLocationID) aynı, negatif olmayan bir kaydı var. D-25 (a) gereği iptal ya da (kısmi) düzeltme kaydıdır; tutarı ne olursa olsun çıkarılır, yolculuk pozitif kayıtla bir kez sayılır (D-25, DÖ-2).

Örnek hata mesajı (MG-01, v1.1):
[MG-01] Model girdisinde öznitelik olmayan sütun var: ['y']. Hedef (y) ya da sınıf etiketi (yogun) X'teyse model cevabı görür; bölge numarası (bolge) sayı olarak modele girmez (D-11); zaman (zaman) anahtardır; ilçe/hizmet bölgesi yalnız one-hot olarak girer (D-01, D-11, D-13).

Örnek hata mesajı (MG-02, v1.1):
[MG-02] Model girdisinde sözleşme dışı sütun var: ['trip_distance'] (kara listedeki ham sütunlar: ['trip_distance']). X yalnız 'ana' profilinin öznitelikleri ve one-hot sütunlarından oluşur; biniş zamanı ve bölgesi dışındaki ham sütunlar olay sonrası alandır, modele girmez (D-93, D-08–D-11).
```
