# Adım 4 · Power BI kılavuzu (Abdullah için)

GİRDİLER: Gemini Adım 4 Parça 5–6 (Power BI modeli, DAX, sayfalar) · Adim4_olap_v1.2.py · k1_powerbi_csv.zip (Colab, gerçek veri, 9 Aralık 2026) · KararGunlugu_v2.4.md (D-16, D-22, D-23, D-109 – D-113)

Bu kılavuz Gemini'nin Power BI adımlarının kontrol edilmiş hâlidir. Her görselin altında, Colab'ın gerçek veride ürettiği **beklenen sayılar** var. Power BI'da aynı sayıyı görmüyorsanız bir adım yanlış uygulanmıştır; ilerlemeden önce düzeltin.

**Gemini'nin metninden farklar (neden):**
1. Yerel ayar en başta, bütün dosya için İngilizce (ABD) yapılır. Sütun sütun "Yerel ayarı kullanarak" adımı gerekmez. Biniş artık dosyaya tam sayı yazılıyor ("8"; "8.0" Türkçe ayarda 80 okunurdu).
2. Bölge hiyerarşilerinin alt düzeyi `bolge_adi` değil, tekil `bolge_etiketi`. Bazı bölgeler aynı adı taşıyor: 56 ve 57 "Corona" (263 ve 10 biniş); `bolge_adi` kullanılırsa Power BI ikisini tek satırda 273 olarak birleştirir.
3. `[Biniş (gösterim)]` ölçüsü D-113'e göre 1–2 değerini **her düzeyde** gizler (grup 9 Aralık'ta onayladı). Biniş sayısı gösteren her görselde bu ölçü kullanılır.
4. Saat × gün matrisinde ve ilçe × gün pivotunda `[Günlük ortalama biniş]` kullanılır. Ocak 2024'te Pazartesi, Salı ve Çarşamba 5'er, öteki günler 4'er kez geçiyor; yalnız toplam bu üç günü yapay olarak yoğun gösterir.
5. Sayfa 1'deki dönem karşılaştırması (7, 17 ve 7 gün) isteğe bağlı değil, zorunlu görsel.
6. Bölge × saat matrisinde sütunlar `zaman` yerine `saat` (tek gün filtresiyle aynı şey, başlıklar kısa olur).

Sayılar Türkçe biçimde yazıldı (binlik nokta, ondalık virgül); Windows'unuz Türkçe ise Power BI da böyle gösterir.

---

## 0 · Hazırlık

1. Fatih'ten `k1_powerbi_csv.zip` dosyasını alın. Bir klasöre açın, örneğin `Belgeler\k1_powerbi\`. İçinde dört dosya olmalı: `fact_saatlik_talep.csv`, `dim_bolge.csv`, `dim_zaman.csv`, `ayarlar.csv`.
2. Bu klasörün yerini sonradan değiştirmeyin; Power BI dosyaların yolunu hatırlar.
3. Power BI Desktop'ı açın → **Boş rapor**.
4. **Dosya → Farklı kaydet** (File → Save as) → ad: `k1_powerbi_v1.pbix` (D-95). Çalışırken sık sık Ctrl+S yapın.

## 1 · Dosya ayarları (veriyi almadan önce)

1. **Dosya → Seçenekler ve ayarlar → Seçenekler** (File → Options and settings → Options).
2. Sol listede **GEÇERLİ DOSYA** (CURRENT FILE) altında:
   - **Bölgesel Ayarlar** (Regional Settings) → **İçeri aktarma için yerel ayar** (Locale for import) = **İngilizce (Amerika Birleşik Devletleri)** / English (United States). Neden: CSV'de ondalık ayırıcı nokta; Türkçe ayarda "30.75" 3075 okunur.
   - **Veri Yükleme** (Data Load) → **Otomatik tarih/saat** (Auto date/time) kutusunun işaretini kaldırın. Neden: zaman hiyerarşisini kendi `dim_zaman` tablomuz verir; gizli tarih tabloları oluşmasın.
3. **Tamam**.

## 2 · Veriyi al (Import modu)

1. **Giriş → Veri al → Metin/CSV** (Home → Get data → Text/CSV) → `fact_saatlik_talep.csv`.
2. Önizlemede kontrol edin: **Dosya Kaynağı** = 65001: Unicode (UTF-8), **Sınırlayıcı** = Virgül. **Yükle** değil, **Verileri Dönüştür** (Transform Data) düğmesine basın. (Import varsayılandır, D-22.)
3. Power Query penceresinde **Giriş → Yeni Kaynak → Metin/CSV** (Home → New Source → Text/CSV) ile sırayla `dim_bolge.csv`, `dim_zaman.csv`, `ayarlar.csv` dosyalarını ekleyin.
4. Soldaki **Sorgular** listesinde `fact_saatlik_talep` → sağ tık → **Yeniden adlandır** → `olgu`. Dört tablonun adı: `olgu`, `dim_bolge`, `dim_zaman`, `ayarlar`. (DAX bu adları kullanır.)
5. `ayarlar` sorgusunda sütun başlıkları `seyrek_hucre_ust` ve `CONFIG_SURUM` değilse: **Giriş → İlk Satırı Üst Bilgi Olarak Kullan** (Use First Row as Headers).
6. Sütun türlerini kontrol edin (başlığın solundaki simge). Yerel ayar 1. bölümde yapıldığı için otomatik "Değiştirilen Tür" adımı doğru olmalı; farklı olanı simgeye tıklayıp düzeltin:

| Tablo | Sütun | Tür |
|---|---|---|
| olgu | bolge, binis_sayisi | Tamsayı (Whole Number) |
| olgu | zaman | Tarih/Saat (Date/Time) |
| olgu | toplam_mesafe | Ondalık Sayı (Decimal Number) |
| dim_bolge | bolge | Tamsayı |
| dim_bolge | bolge_adi, bolge_etiketi, ilce, hizmet_bolgesi, hacim_katmani | Metin (Text) |
| dim_zaman | zaman | Tarih/Saat |
| dim_zaman | tarih | Tarih (Date) |
| dim_zaman | saat, haftanin_gunu, hafta, hafta_sonu, tatil | Tamsayı |
| dim_zaman | gun_adi, donem | Metin |
| ayarlar | seyrek_hucre_ust | Tamsayı |
| ayarlar | CONFIG_SURUM | Metin |

7. Hızlı kontrol: `olgu` önizlemesinde `toplam_mesafe` sütununda 0, 30,75 gibi değerler görmelisiniz; 3075 gibi büyük sayılar görüyorsanız 1. bölümdeki yerel ayar yapılmamıştır. `dim_zaman` önizlemesinde "Isınma", "Çarşamba" doğru görünmeli.
8. **Giriş → Kapat ve Uygula** (Home → Close & Apply).

## 3 · Model: ilişkiler ve sütun ayarları

1. Sol kenarda **Model görünümü** (Model view).
2. Power BI bazı ilişkileri kendiliğinden kurmuş olabilir. **Giriş → İlişkileri yönet** (Manage relationships) penceresinde tam olarak şu iki ilişki kalmalı; fazlasını silin, eksiği **Yeni** ile ekleyin:

| Kimden (çok) | Kime (bir) | Kardinalite | Çapraz filtre | Etkin |
|---|---|---|---|---|
| olgu[bolge] | dim_bolge[bolge] | Çoktan bire (*:1) | Tek (Single) | ✔ |
| olgu[zaman] | dim_zaman[zaman] | Çoktan bire (*:1) | Tek (Single) | ✔ |

   `ayarlar` tablosunun hiçbir ilişkisi olmamalı (D-112). Olgudan zamana tek yol var [H04-ders-notu · s.23].
3. Olgu tablosunun anahtarlarını rapor listesinden gizleyin (görsel kurarken yanlışlıkla bunları sürüklemeyin): sağdaki **Veri** bölmesinde `olgu` → `bolge` sağ tık → **Rapor görünümünde gizle** (Hide in report view); aynısını `olgu` → `zaman` için yapın.
4. Sayı olan kod sütunlarının toplanmasını kapatın: sol kenarda **Tablo görünümü** (Table view) → her biri için sütuna tıklayın → **Sütun araçları → Özetleme** (Column tools → Summarization) = **Özetleme** / Don't summarize: `dim_bolge[bolge]`, `dim_zaman[saat]`, `dim_zaman[haftanin_gunu]`, `dim_zaman[hafta]`, `dim_zaman[hafta_sonu]`, `dim_zaman[tatil]`, `ayarlar[seyrek_hucre_ust]`.
5. Gün sırası: **Tablo görünümü** → `dim_zaman[gun_adi]` sütununa tıklayın → **Sütun araçları → Sütuna göre sırala** (Sort by column) → `haftanin_gunu`. Böylece günler Pazartesi → Pazar sıralanır, alfabetik değil. (`bolge_etiketi` "056 · Corona" biçiminde olduğu için kendiliğinden bölge numarasıyla sıralanır.)

## 4 · Hiyerarşiler (D-16)

Sağdaki **Veri** bölmesinde:

1. **İlçe Hiyerarşisi:** `dim_bolge[ilce]` sağ tık → **Hiyerarşi oluştur** (Create hierarchy) → hiyerarşiyi yeniden adlandırın: `İlçe Hiyerarşisi`. Sonra `bolge_etiketi` sağ tık → **Hiyerarşiye ekle → İlçe Hiyerarşisi**. Sıra: ilce → bolge_etiketi.
2. **Hizmet Bölgesi Hiyerarşisi:** `hizmet_bolgesi` → Hiyerarşi oluştur → ad `Hizmet Bölgesi Hiyerarşisi`; `bolge_etiketi` → Hiyerarşiye ekle. Sıra: hizmet_bolgesi → bolge_etiketi.
   İkisi ayrı kalır, tek zincir yapılmaz: Boro Zone beş ilçeye yayılıyor; Manhattan'da 55 Yellow Zone ve 14 Boro Zone, Queens'te 67 Boro Zone ve 2 Airports bölgesi var.
3. **Zaman Hiyerarşisi:** `dim_zaman[hafta]` → Hiyerarşi oluştur → ad `Zaman Hiyerarşisi`; sonra `tarih`, ardından `saat` → Hiyerarşiye ekle. Sıra: hafta → tarih → saat (D-16'daki saat → gün → hafta; hafta ISO numarası, D-111).

## 5 · DAX ölçüleri

Her biri için: **Veri** bölmesinde `olgu` sağ tık → **Yeni ölçü** (New measure) → metni yapıştırın → Enter. Sonra **Ölçü araçları → Biçim** (Measure tools → Format) ile biçimi ayarlayın. DAX'ta liste ayırıcısı virgüldür (Power BI'ın varsayılanı "standart DAX ayırıcıları"); hata alırsanız Seçenekler → GLOBAL → Bölgesel Ayarlar'da standart ayırıcıları seçin.

```DAX
Biniş = SUM ( olgu[binis_sayisi] )
```
Biçim: tam sayı, binlik ayırıcı açık. Temel, toplanabilir ölçü (H04: olgu tablosunda toplanabilir ölçü).

```DAX
Toplam mesafe =
VAR b = [Biniş]
VAR esik = MAX ( ayarlar[seyrek_hucre_ust] )
RETURN
    IF ( b >= 1 && b <= esik, BLANK (), SUM ( olgu[toplam_mesafe] ) )
```
(v2.2: binişi 1–2 olan hücrede mesafe de boş döner, böylece gizlenen hücre araç ipucundan okunamaz; D-113.)
Biçim: ondalık, 2 basamak. 100 milden uzun 55 yolculuğun mesafesi bu toplama girmez (D-16, D-25).

```DAX
Ortalama mesafe = DIVIDE ( [Toplam mesafe], [Biniş] )
```
Biçim: ondalık, 2 basamak. Ortalama olgu tablosunda saklanmaz, her düzeyde toplamlardan hesaplanır (D-16). Sınırlılık: 100 milden uzun yolculuklar binişlerde (bölende) sayılır ama mesafe toplamına (bölünene) girmez; bu, ortalamayı çok az aşağı çeker (55 / 2.920.936 kayıt).

```DAX
Biniş (gösterim) =
VAR b = [Biniş]
VAR esik = MAX ( ayarlar[seyrek_hucre_ust] )
RETURN
    IF ( b >= 1 && b <= esik, BLANK (), b )
```
Biçim: tam sayı, binlik ayırıcı açık. 1–2 binişli her hücreyi, görselin hangi düzeyinde olursa olsun boş gösterir (D-22, D-23, D-113). Eşik `ayarlar` tablosundan okunur, DAX'a 2 yazılmaz (D-112). 0 gösterilir (hiçbir yolculuğu ele vermez); veri yoksa boş kalır.

```DAX
Günlük ortalama biniş =
DIVIDE ( [Biniş], DISTINCTCOUNT ( dim_zaman[tarih] ) )
```
Biçim: ondalık, 1 basamak. Gün sayısı farklı olan kümeleri karşılaştırmak için: dönemler 7, 17 ve 7 gün; Ocak 2024'te Pazartesi–Çarşamba 5, öteki günler 4 kez geçiyor.

**Kural:** Biniş sayısı gösteren her görselde `[Biniş (gösterim)]` kullanın. `[Biniş]` yalnız öteki ölçülerin içinde kalır.

## 6 · Sayfa 1 · "1. Özet"

Sayfa sekmesine çift tıklayıp adını `1. Özet` yapın.

**1.0 Not kutusu.** **Ekle → Metin kutusu** (Insert → Text box), sayfanın üstüne: "Ocak 2024 binişlerinin betimsel özeti. Test haftası (25–31 Ocak) yalnız gösterilir; hiçbir eşik, ayar ya da model kararına aktarılmaz (D-93). 1–2 binişli hücreler gizlidir (D-113)."

**1.1 Toplam biniş kartı.** Görselleştirmeler → **Kart** (Card) → Değer: `[Biniş (gösterim)]`.
Beklenen (dilimleyici boşken): **2.920.936**. İsterseniz yanına ikinci kart: `[Ortalama mesafe]` → **3,23**.

**1.2 Dönem dilimleyicisi.** **Dilimleyici** (Slicer) → Alan: `dim_zaman[donem]` → Biçim → Dilimleyici ayarları → Stil: Döşeme (Tile). Hiçbir şey seçili bırakmayın.
Beklenen (kartta, dönem seçince): Isınma **599.704** · Eğitim + Doğrulama **1.623.961** · Test **697.271**.

**1.3 Günlük biniş (çizgi).** **Çizgi grafik** → X ekseni: `dim_zaman[tarih]` · Y ekseni: `[Biniş (gösterim)]` · Gösterge (Legend): `dim_zaman[donem]`. Alt başlık: "Test haftası ayrı renkte; betimseldir (D-93)."
Beklenen: en düşük gün 7 Ocak **66.386**, en yüksek 27 Ocak **108.837**; 1 Ocak **79.566**; 17 Ocak **108.728**.

**1.4 Saat × gün matrisi (günlük ortalama).** **Matris** → Satırlar: `dim_zaman[saat]` · Sütunlar: `dim_zaman[gun_adi]` · Değerler: `[Günlük ortalama biniş]` → Değerler'deki alanın oku → **Koşullu biçimlendirme → Arka plan rengi** (gradyan). Başlık: "Saat × gün · günlük ortalama biniş".
Beklenen: en koyu hücre Perşembe 18 **8.367,0**; Pazartesi 8 **3.345,2**; Cumartesi 1 **3.568,5**; en açık Salı 3 **184,4**.
Neden ortalama: toplam kullanılırsa Pazartesi–Çarşamba sütunları 5 günün toplamı olur, ötekiler 4 günün.

**1.5 Dönemlerin günlük ortalaması.** **Kümelenmiş çubuk grafik** → Y ekseni: `dim_zaman[donem]` · X ekseni: `[Günlük ortalama biniş]`. Alt başlık: "Dönemler 7, 17 ve 7 gün; karşılaştırma günlük ortalamayla; betimseldir (D-93)."
Beklenen: Isınma **85.672,0** · Eğitim + Doğrulama **95.527,1** · Test **99.610,1**.

## 7 · Sayfa 2 · "2. Bölgeler" (beş OLAP işlemi)

Alttaki **+** ile yeni sayfa → adı `2. Bölgeler`. Her görselin sayıları Colab'daki 4.3 tablolarıyla aynıdır.

**2.1 Roll-up (bölgeden ilçeye).** **Kümelenmiş çubuk grafik** → Y ekseni: `İlçe Hiyerarşisi` · X ekseni: `[Biniş (gösterim)]` · Araç ipuçları: `[Toplam mesafe]`, `[Ortalama mesafe]` → `[Biniş (gösterim)]`'e göre azalan sırala. Görsel ilçe düzeyinde açılmalı.

| İlçe | Biniş | Toplam mesafe | Ortalama mesafe |
|---|---|---|---|
| Manhattan | 2.621.340 | 5.950.192,88 | 2,27 |
| Queens | 267.379 | 3.297.160,63 | 12,33 |
| Brooklyn | 25.007 | 137.478,26 | 5,50 |
| Bronx | 6.857 | 44.672,16 | 6,51 |
| EWR | 284 | 299,94 | 1,06 |
| Staten Island | 69 | 472,37 | 6,85 |

Sunumda gösterme: görselin üstündeki tek aşağı oku (detaya git modu) açın → Manhattan çubuğuna tıklayın → Manhattan'ın bölgeleri gelir (ilk üç: 161 · Midtown Center **142.010**, 237 · Upper East Side South **141.426**, 236 · Upper East Side North **135.510**) → yukarı ok ile ilçeye dönün; bu dönüş roll-up'tır. Bütün bölgelere inildiğinde ay toplamı 1–2 olan 14 bölge boş, hiç binişi olmayan 5 bölge 0 görünür (D-113).

**2.2 Drill-down (günden saate).** **Kümelenmiş sütun grafik** → X ekseni: `Zaman Hiyerarşisi` · Y ekseni: `[Biniş (gösterim)]` → **Filtreler** bölmesinde "Bu görseldeki filtreler"e `dim_zaman[tarih]` sürükleyin → Temel filtreleme → yalnız **17.01.2024** (D-109) → görselin üstündeki çift aşağı ok (**Hiyerarşide sonraki düzeye git**) ile iki kez inin: saat düzeyi (0–23).
Beklenen: 00 **1.473** · 03 **232** (en düşük) · 08 **5.888** · 17 **8.111** · 18 **9.024** (en yüksek) · 23 **2.741**; günün toplamı **108.728**. Tam liste: Adim4_ciktilar.md, 4.3 bölüm 2.
Sunumda: yukarı okla gün düzeyine çıkıp aşağı okla saatlere inmek, "günden saate inmek"tir (D-16).

**2.3 Slice (yalnız test haftası).**
1. **Dilimleyici** → Alan: `dim_zaman[donem]` → **Test**'i seçin.
2. Yanına **Tablo** → Sütunlar: `dim_bolge[ilce]`, `[Biniş (gösterim)]`, `[Toplam mesafe]`, `[Ortalama mesafe]`.
3. Üstüne **Kart** → `[Biniş (gösterim)]`. Tablo ve kartın alt başlığı: "Betimseldir; hiçbir ayara aktarılmaz (D-93)."
4. Dilimleyici yalnız bu tabloyu ve kartı süzsün: dilimleyiciyi seçin → **Biçim → Etkileşimleri düzenle** (Format → Edit interactions) → tablo ve kartta süzgeç simgesi açık kalsın; 2.1, 2.2, 2.4, 2.5 ve 2.6'nın üstündeki **Yok** (None) simgesine tıklayın → tekrar **Etkileşimleri düzenle** ile kapatın.

| İlçe (Test) | Biniş | Toplam mesafe | Ortalama mesafe |
|---|---|---|---|
| Manhattan | 634.636 | 1.432.945,50 | 2,26 |
| Queens | 55.157 | 667.701,50 | 12,11 |
| Brooklyn | 5.845 | 32.367,61 | 5,54 |
| Bronx | 1.572 | 10.451,16 | 6,65 |
| EWR | 44 | 19,10 | 0,43 |
| Staten Island | 17 | 55,30 | 3,25 |
| **Kart (şehir)** | **697.271** | 2.143.540,17 | 3,07 |

**2.4 Dice (Manhattan × akşam).** **Kümelenmiş sütun grafik** → X ekseni: `dim_zaman[saat]` · Y ekseni: `[Biniş (gösterim)]` · Araç ipuçları: `[Ortalama mesafe]` → Biçim → **Veri etiketleri** açık → "Bu görseldeki filtreler"e `dim_bolge[ilce]` (yalnız Manhattan) ve `dim_zaman[saat]` (yalnız 16, 17, 18, 19, 20; D-110) sürükleyin. Başlık: "Manhattan × akşam (16:00–20:59)".
Beklenen: 16 **166.647** · 17 **184.971** · 18 **192.524** · 19 **162.787** · 20 **140.492**; toplam **847.421**, ortalama mesafe **2,10**. (Dice iki boyutta birden seçimdir; slice tek boyutta [H04-ders-notu · s.18–20].)

**2.5 Pivot (ilçe × haftanın günü).** **Matris** → Satırlar: `dim_bolge[ilce]` · Sütunlar: `dim_zaman[gun_adi]` · Değerler: önce `[Günlük ortalama biniş]`, sonra `[Biniş (gösterim)]`. Satırları Manhattan en üstte olacak biçimde sıralayın. Alt başlık: "Ocak 2024'te Pzt–Çar 5, öteki günler 4 kez; karşılaştırma günlük ortalamayla."

| Satır | Pzt | Sal | Çar | Per | Cum | Cmt | Paz |
|---|---|---|---|---|---|---|---|
| Manhattan · günlük ort. | 69.572,8 | 81.832,2 | 88.016,8 | 95.617,5 | 91.210,3 | 95.809,3 | 73.420,8 |
| Manhattan · toplam | 347.864 | 409.161 | 440.084 | 382.470 | 364.841 | 383.237 | 293.683 |
| Queens · günlük ort. | 9.669,0 | 8.559,4 | 8.533,0 | 8.872,5 | 8.291,8 | 7.049,8 | 9.179,0 |
| Staten Island · toplam | 18 | 9 | 12 | 6 | 7 | 7 | 10 |

Not: Colab Cuma ve Cumartesi için 91.210,2 ve 95.809,2 yazar; Power BI ,3 gösterebilir (değer ,25'te bitiyor, iki program farklı yuvarlıyor). Sayı aynıdır.
Ne gösteriyor: toplamda en yoğun gün Çarşamba görünür; günlük ortalamada Manhattan'ın en yoğun günleri Cumartesi ve Perşembe, en sakini Pazartesi (Pazartesilerin ikisi tatil: 1 ve 15 Ocak).

**2.6 Bölge × saat matrisi (seyrek hücre gizleme).** **Matris** → Satırlar: `dim_bolge[bolge_etiketi]` · Sütunlar: `dim_zaman[saat]` · Değerler: `[Biniş (gösterim)]` → "Bu görseldeki filtreler"e `dim_zaman[tarih]` → yalnız **17.01.2024**. Alt başlık: "17 Ocak · 1–2 binişli hücreler gizli (eşik ayarlar tablosundan; D-23, D-112, D-113)."
Beklenen (örnekler):
- 161 · Midtown Center: 18'de **666**, satır toplamı **6.692**.
- 043 · Central Park: 00'da **boş** (2 biniş), 01'de **0**, 06'da **12**, satır toplamı **1.454**.
- 008 · Astoria Park: satır toplamı **boş** (gün boyu 1 biniş).
- Sütun toplamları 2.2 ile aynı: 00 **1.473**, 18 **9.024**.
- Bu gün 1.040 hücre boş, 3.801 hücre 0, 1.471 hücre 3 ve üstü; satır toplamı 1–2 olan 30 bölgenin toplamı da boş.

Sınırlılık (rapora): gizlenen bir hücre, satır toplamından görünen hücreler çıkarılarak geri hesaplanabilir; bu küçük bir artık risk olarak etik bölümünde yazılır.

## 8 · Kaydet

**Dosya → Kaydet**: `k1_powerbi_v1.pbix`. Sayfa 3–5 (Model, Eşitlik, Segmentler ve anomaliler) şimdi kurulmaz; Adım 6–8'de aynı dosyaya eklenecek (D-22).

## 9 · Denetim (P10) için döküm

Bitince şunları hazırlayıp Fatih'e gönderin; Power BI kısmını Claude denetleyecek.

1. **Ekran görüntüleri** (Windows + Shift + S): Model görünümü (dört tablo ve ilişkiler); Veri bölmesi (üç hiyerarşi açık); Sayfa 1 bütün; Sayfa 2 bütün; 2.1 Manhattan bölgelerine inilmiş hâli; 2.6'nın üst kısmı.
2. **Model dökümü:** sol kenarda **DAX sorgu görünümü** (DAX query view) → aşağıdaki üç sorguyu sırayla yazıp **Çalıştır** (Run) → her sonucu kopyalayıp `powerbi_dokum.txt` adlı bir metin dosyasına yapıştırın:
   ```DAX
   EVALUATE INFO.VIEW.MEASURES()
   ```
   ```DAX
   EVALUATE INFO.VIEW.RELATIONSHIPS()
   ```
   ```DAX
   EVALUATE INFO.VIEW.COLUMNS()
   ```
   Bu görünüm sizin sürümünüzde yoksa: beş ölçünün metnini, **İlişkileri yönet** penceresinin ekran görüntüsünü ve 2. bölümdeki tür tablosunu elle yazın.
3. **Sayı kontrol listesi:** bu kılavuzdaki her "Beklenen" sayının yanına Power BI'da gördüğünüz sayıyı yazın (✔ / ✘). ✘ varsa hangi görsel olduğunu not edin.
4. Gönderilecekler: `k1_powerbi_v1.pbix`, ekran görüntüleri, `powerbi_dokum.txt`, doldurulmuş kontrol listesi.

## Sunumda sorulabilecek beş nokta

1. **Neden birliktelik kuralı değil?** Her satır tek yolculuk; sepet yok (K8, D-16).
2. **Tane nedir?** Olgu tablosunda bir satır = bir bölge × bir takvim saati [H04-ders-notu · s.12]; ortalama bu tabloya konmaz, çünkü ortalamalar toplanamaz (D-16).
3. **Neden iki bölge hiyerarşisi?** Hizmet bölgeleri ilçelerin içinde kalmıyor (Boro Zone beş ilçede).
4. **Neden günlük ortalama?** Ay içindeki gün sayıları eşit değil (Pzt–Çar 5, ötekiler 4; dönemler 7, 17, 7).
5. **1–2'ler neden boş?** Mahremiyet: Strava vakasında küçük toplamlar gizli bir yeri ele vermişti [H10-sunum · s.26]; bu raporda ay toplamı 1–2 olan 14 bölge var (ör. Rikers Island) (D-23, D-113).
