# Adım 7–8 · gerçek veri çıktıları (k1_ana_defter_v12, 11 Aralık 17:21)
GİRDİLER: k1_ana_defter_v12 çıktılı (Fatih'in Colab koşusu) · kum_dim.csv · kum_profil.csv · adim8_ciktilar.zip · k1_powerbi_csv.zip (dim_bolge) · KararGunlugu_v2.10

Bu dosya Bölüm 7 ve 8'in sayı kaynağıdır. Bütün sayılar defterin çıktısından ya da CSV'lerden; hiçbiri tahmin değil.

## A · Bütünlük kontrolleri (hepsi geçti)
| Kontrol | Sonuç |
|---|---|
| Defter | 190 hücre, 89 kod; hata yok; sayaçlar 1–89 kesintisiz; 6.3 tek sefer |
| Kod | Sentetik veride sınanan v12 paketiyle hücre hücre aynı |
| Adım 6 | Dört sayı aynı (0,8463 · 0,6768 · 0,4436 · 0/51); model izi 7e945ea8… (v10, v11 ile aynı); a6_tahmin_test v11'den en çok 9e-13 farklı |
| Adım 7 penceresi | 8–24 Ocak; test haftası kullanılmadı |
| Adım 7 kapsamı | kum_dim 263 satır = dim_bolge'nin 263 bölgesi; “kumelenmedi” 72 bölgenin hepsi hacim katmanı düşük |
| Adım 8 eşiği | Yalnız 8–24 Ocak artıkları (408 saat); test haftası eşiğe girmedi |
| Adım 8 ham veri | Değişmedi (devir özetindeki assert geçti) |
| Power BI CSV | fact 195.672 satır, Σ biniş 2.920.936, 263 bölge × 744 saat, yinelenen anahtar 0 |

## B · Adım 7 · Kümeleme (k-ortalamalar, H10)
- **Öznitelikler (8, z-skoru):** beş gün içi dilim payı (00–05, 06–10, 11–15, 16–20, 21–23), hafta sonu / hafta içi günlük oranı, medyan mesafe, havalimanı payı. Ölçeklemeden önce en büyük standart sapma medyan mesafededir (3,17); ölçekleme olmasa uzaklığı o belirlerdi [H10 · sayfa?].
- **Pencere:** 8–24 Ocak, 17 gün (hafta sonu 4, hafta içi 12; 15 Ocak tatili hesap dışı). >100 mil yolculuk medyandan çıkarıldı (36 kayıt).
- **k seçimi:**

| k | SSE | Siluet | En küçük küme |
|---|---|---|---|
| 2 | 1090,0 | 0,300 | 94 |
| 3 | 830,4 | 0,326 | 15 |
| **4** | **645,4** | **0,340** | **3** |
| 5 | 559,4 | 0,255 | 3 |

  Siluet en yüksek k = 4; k = 3 ile fark < 0,02 (aday). Siluet 0,340 “zayıf ayrılmış” sınıfındadır, kararlılıkla birlikte yorumlanır.
- **Kararlılık:** tohum 42 ↔ 43 ARI 1,000; k-ortalamalar ↔ Ward ARI 0,609 (orta uyum; Ward büyük kümeleri farklı bölüyor).
- **Havalimanı duyarlılığı (D-138):** havalimanları çıkarılınca (188 bölge) en iyi k = 3 (siluet 0,327). Etiketler değişmez, yalnız raporlanır.

| Küme | Bölge | Binişin payı | Öne çıkan | Hafta sonu / içi | Medyan mesafe | En büyük 3 bölge | İlçe dağılımı |
|---|---|---|---|---|---|---|---|
| 1 | 79 | %82,6 | 11–15 ve 16–20 (%30, %29) | 0,99 | 1,7 mil | Upper East Side South, Midtown Center, Upper East Side North | Manhattan 52, Queens 16, Brooklyn 9, Bronx 2 |
| 2 | 15 | %8,6 | 00–05 (%28), 21–23 (%22) | 2,63 | 2,4 mil | West Village, East Village, Greenwich Village South | Manhattan 8, Brooklyn 5, Queens 2 |
| 3 | 3 | %7,7 | 16–20 (%33) | 0,90 | 9,5 mil | JFK, LaGuardia, Newark | Queens 2, EWR 1 |
| 4 | 94 | %1,1 | 06–10 (%42) | 0,61 | 5,9 mil | Central Harlem North, Hamilton Heights, Crown Heights North | Brooklyn 37, Bronx 30, Queens 24, Manhattan 3 |
| kumelenmedi | 72 | — | — | — | — | — | düşük hacim katmanı |

**Grubun yazacağı (defterde “TASLAK”):** küme adları. Öneri, veriye dayalı: 1 “Merkez iş/alışveriş”, 2 “Gece hayatı”, 3 “Havalimanı”, 4 “Dış ilçe sabah”. Ad seçimi grubundur.

**Raporda dürüst yazılacak üç nokta:**
1. Siluet 0,340: kümeler belirgin ayrışmıyor; yorum profillere ve kararlılığa dayanıyor.
2. Küme 3 yalnız 3 bölge (D-135 küçük küme). Havalimanları doğal olarak ayrı düşüyor; bu bir bulgu, ama k = 4'ü siluetin taşıması kısmen bu üç bölgeden (havalimanı dışı en iyi k = 3).
3. Ward ile uyum orta (0,609): küme sınırları yönteme duyarlı.

## C · Adım 8 · Anomali (H11)
- **Seri:** şehir geneli saatlik biniş; beklenen = bir hafta önceki aynı saat (168 sa). İlk hafta (1–7 Ocak) ısınma, beklenen yok.
- **Eşik (yalnız 8–24 Ocak, 408 artık):** Q1 −148,8 · Q3 650,2 · ÇAA 799,0 → alt −1.347,2 · üst 1.848,8 biniş/saat. z kontrolü: ort 197,5, ss 956,6, |z| > 3.
- **Bulgular:** 23 işaretli saat (ÇAA 23, z 6, ikisi birden 6) → 11 olay; yüksek 13 saat, düşük 10 saat. Hepsi eğitim+doğrulama döneminde; test haftasında 0.
- **Şablon etiketleri (D-141):** yankı 14 saat, keşif (15 Ocak tatili) 3 saat, açıklanamadı 6 saat. Kesinti 0 saat, hata adayı yok.

| Olay | Zaman | Saat | Yön | Artık toplamı | Şablon etiketi |
|---|---|---|---|---|---|
| 1 | 8 Oca 00–04 | 5 | düşük | −25.804 | yankı (1 Ocak gecesinin izi) |
| 2 | 8 Oca 08–10 | 3 | yüksek | +7.408 | yankı |
| 3 | 8 Oca 17–19 | 3 | yüksek | +7.147 | yankı |
| 4 | 9 Oca 17–18 | 2 | yüksek | +5.198 | açıklanamadı |
| 5 | 14 Oca 17 | 1 | yüksek | +1.902 | açıklanamadı |
| 6 | 14 Oca 23 | 1 | yüksek | +2.548 | açıklanamadı |
| 7 | 15 Oca 07–08 | 2 | düşük | −3.391 | keşif (tatil) |
| 8 | 15 Oca 18 | 1 | düşük | −1.565 | keşif (tatil) |
| 9 | 17 Oca 18 | 1 | yüksek | +1.921 | açıklanamadı |
| 10 | 21 Oca 22–23 | 2 | düşük | −3.747 | açıklanamadı |
| 11 | 22 Oca 07–08 | 2 | yüksek | +4.500 | yankı (15 Ocak tatilinin izi) |

- **Günlük düzey:** eşik yalnız 17 günlük artıktan (alt −15.082 · üst 22.510); az veri, eşik kararsız olabilir. İşaretli gün 1: **14 Ocak Pazar** (+26.605, z 2,28).
- **Doğrulama:** 15 Ocak tatili saatlik bulgularda var (3 düşük saat), günlükte yok (−2.893). 22 Ocak'ta ters işaretli yankı var (günlük +8.413; saatlik 2 yüksek saat). 1 Ocak ısınma haftasında olduğu için incelenemez.
- **Bölge düzeyi:** yapılmadı (D-142).

### Grubun karar vermesi gereken tek nokta: 14 ve 21 Ocak'ın yorumu
Şablon, 14 Ocak'ı (günlük + 17:00 ve 23:00) ve 21 Ocak 22–23'ü “açıklanamadı” diye etiketliyor; D-141 kuralı doğru uygulanmış, kod değişmez. Defterdeki “[SONUÇ: hata mı, keşif mi? — grup yazar]” alanına grubun yazacağı yorum için veri:

| Pazar | 7 Oca | 14 Oca | 21 Oca | 28 Oca |
|---|---|---|---|---|
| Günlük toplam | 66.386 | 92.991 | 83.166 | 91.409 |
| 17:00 | 4.208 | 6.110 | 5.503 | 5.235 |
| 22:00 | 2.376 | 3.940 | 2.537 | 2.789 |
| 23:00 | 1.526 | 4.074 | 1.730 | 1.770 |

Seçenekler (karar grubun):
- **(a) Önerim · iki ayrı açıklama.** (1) Günlük 14 Ocak bayrağı büyük ölçüde **beklenen değerin düşük olmasından**: 7 Ocak ayın en düşük pazarı; 14 Ocak öteki pazarlara (28 Ocak 91.409) yakın. Bu bir taban (beklenen değer) etkisidir, 14 Ocak'ın kendisi olağan dışı değil. (2) 14 Ocak 22–23 gerçekten yüksek (öteki pazarların 1,5–2,3 katı). Ertesi gün 15 Ocak resmî tatil; tatil öncesi pazar gecesi cumartesi gecesine benzemiş olabilir. Bu bir **keşif adayıdır** (takvimden), dış veriyle doğrulanmadı [ders dışı yorum]. 21 Ocak 22–23 düşüklüğü bunun ters işaretli **yankısıdır** (beklenen = 14 Ocak). Şablon bunu yakalamaz, çünkü 14 Ocak “bilinen olay” listesinde değil.
- **(b) Şablonda kal.** Hepsi “açıklanamadı, dış veri yok (D-26)” olarak kalır; yukarıdaki tablo yalnız gözlem olarak verilir.

Sunum sorusu olarak hazır olun: “Bir haftalık gecikmeyle beklenen değer kurmanın zayıflığı ne?” Yanıt: taban haftasındaki olağan dışılık, ertesi haftaya ters işaretli iz bırakır (8 Ocak, 21–22 Ocak, günlük 14 Ocak bunun örnekleri).

## D · Power BI için
- `kum_dim.csv`: `kume` sütunu metin (1–4 ve “kumelenmedi”). Önerim: ayrı tablo yapmayın; Power Query'de `dim_bolge` ile **Sorguları birleştir** (anahtar `bolge`, sol dış) ve `kume_adi` sütununu dim_bolge'ye ekleyin. Böylece yıldız şema bozulmaz. Ayrı tablo kurulursa ilişki 1:1 olur ve Power BI 1:1 ilişkiyi her zaman iki yönlü kurar.
- `kum_profil.csv`: ilişkisiz özet tablo.
- `anm_saatlik.csv` → `dim_zaman[zaman]` *:1 tek yönlü; `dim_tarih.csv` yeni tablo, `anm_gunluk.csv` → `dim_tarih[tarih]` *:1; iki anomali tablosu birbirine bağlanmaz (defter 8.7).
- Sayfa 5: artık çizgisi + alt/üst eşik çizgileri, `anomali = 1` bulgular tablosu.
