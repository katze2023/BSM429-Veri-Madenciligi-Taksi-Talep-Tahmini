GİRDİLER: P3_prompt_hazir.txt (H01–H10 doğrulanmış hafta kartları + kalibrasyon cevapları; sürüm belirtilmedi) · PROJE-yonerge-ve-katalog.pdf (32 s.; sürüm belirtilmedi) · dogrulama/H01-H02_kart-dogrulama_v1 · dogrulama/H03_kart-dogrulama_v1 · dogrulama/H06-H08_kart-dogrulama_v1 · dogrulama/H10_kart-dogrulama_v1 · kartlar/H04-H05_hafta-kartlari_v1 · kartlar/H09_hafta-karti_v1 · Karar Günlüğü: verilmedi · Veri Profil Kartı: verilmedi

# 1. Kural Defteri v1.1 — BSM 429 · k1 (Saatlik talep)

Bölüm 1: 3990 kelime (atıflar dahil, noktalama hariç; Ek, Bölüm 2 ve 3 sayılmadı). Sığmayan ayrıntılar dosya sonundaki **Ek: kart dışı ayrıntılar**'dadır.

## 1.0 Okuma kılavuzu

- **Etiketler:** kartlardaki [ek okuma], [süre kalırsa slaytı], [çıkarım], [doğrulanamadı: …] ve [ders dışı] korunur; yönerge bilgisi [Yönerge · s.N], proje talimatı [proje talimatı] diye işaretlidir. Ders kuralı yalnız kartlardan alındı.
- **Atıf:** dosya adsız [s.N], hafta bloğunda başlıktaki ana dosyaya (H03'te [s.35] = [H03-ders-notu · s.35]), öteki bölümlerde aynı maddedeki önceki dosya adlı atfa aittir.
- **Kodlar:** O ortak, S sızıntı, K kalibrasyon, Ç çelişki, Y yönerge.

## 1.1 Haftalar arası ortak kurallar

- **O1 Ölçekleme.** Uzaklık ya da çarpım kullanan yöntemden (kNN, KNNImputer, k-ortalamalar, hiyerarşik, PCA, Lasso, DVM, YSA) önce ölçekle; ağaç, orman, NB, birliktelik duyarsızdır; seçim karardır, gerekçesi yazılır [H02-ders-notu · s.17–19; H03-ders-notu · s.19–22, s.32; H06-sunum · s.5; H08-sunum · s.24, s.31; H10-sunum · s.17]. Min-maks aykırıya kırılgan, robust dayanıklı [H03-ders-notu · s.19–22]. Ölçeksiz uzaklıkta en büyük sütun belirler [H02-ders-notu · s.17–19; H08-sunum · s.23–24; H10-sunum · s.17]. Fit yeri → S1.
- **O2 Karşılaştırma tabanı.** Her başarı iddiası tabana göre okunur; tabansız doğruluk raporlanmaz [H01-ders-notu · s.14, s.25, s.28]. Sınıflandırmada "hepsi çoğunluk" [H09-sunum · s.15], regresyonda "ortalamayı tahmin et" [s.57]; k1'de "geçen saatin talebi" zorunlu [Yönerge · s.29] → Ç4.
- **O3 Dengesiz sınıf.** Doğruluk yanıltır, tek ölçüt olmaz [H01-ders-notu · s.14, s.22; H07-ders-notu · s.10; H09-sunum · s.15, s.57]. Yollar pratik sırayla: eşik → sınıf ağırlığı (class_weight='balanced') → yeniden örnekleme; ayrıca maliyete duyarlı öğrenme [H07-ders-notu · s.10; H09-sunum · s.49–50] → S5.
- **O4 Ölçütü iş belirler.** Başarı ölçütü sayı ve tarihle yazılır; ölçüt "hangi hata daha pahalı?" cevabından çıkar; kısıt çıktı biçimini belirler [H01-ders-notu · s.10–13; H09-sunum · s.8]; ölçüt hedefin vekilidir, küçük farkla kazanmak işte kazanmak değildir [H09-sunum · s.54–55].
- **O5 Korelasyon ≠ nedensellik.** Korelasyon tahmine yeter, müdahaleye yetmez [H01-ders-notu · s.19]; birliktelik nedensellik bildirmez [H05-tum-materyal · s.5, s.7]; önem sebep değildir [H07-ders-notu · s.11]; güçlü korelasyonun mekanizmasını yaz, yazamıyorsan güvenme ya da "mekanizmasını bilmiyorum" de [H02-ders-notu · s.25]; gizli değişkeni ara [H02-ders-notu · s.21].
- **O6 Keşif ≠ doğrulama.** Aramayı sınırla, çok denemede eşiği yükselt, bulguyu başka dönemde sına, denenen sayıyı yaz [H01-ders-notu · s.7, s.21, s.25]; dokuz kırılımdan sonra bulunan onuncusu keşif değildir [H02-ders-notu · s.22]; alt gruplarda sına (Simpson) [H05-tum-materyal · s.24]; kararlılık testi: profil başka seçimde de çıkıyorsa bulgudur [H10-sunum · s.25, s.28].
- **O7 İlişkili öznitelikler.** Spearman'ı da hesapla, fark büyükse saçılıma bak [H02-detay · s.5; H02-ders-notu · s.16, s.21]; yüksek korelasyon ≠ sil, yorumlanması kolay olanı tut [H03-ders-notu · s.19]; önemden önce korelasyona bak, ilişkilileri birlikte yorumla [H07-ders-notu · s.11; H07-detay · s.6].
- **O8 Nominal kodlar.** Sayı kodlu nominal sütuna aritmetik, sıralama, uzaklık uygulama; dtype=str, baştaki sıfırı koru, mod/frekans raporla [H02-ders-notu · s.9, s.22–23; H02-detay · s.5]. Sıralı → etiket, az kategorili → one-hot, çok kategorili → hedef kodlama (dikkatle, S5); boyut patlamasına "Diğer", kavram hiyerarşisi, hedef kodlama, ağaç [H03-ders-notu · s.25–26]; kategoriyi 0/1/2 kodlayıp k-ortalamalara verme [süre kalırsa slaytı] [H10-sunum · s.19] → Ç9.
- **O9 Eksik ve sahte sıfır.** Her sütunda eksik işaretini sor; 0 ortalamayı sessizce çeker, işaretler standart değildir [H02-ders-notu · s.4; H02-detay · s.5]; 0'ın ölçüm mü ölçülememe mi olduğunu alan bilgisi söyler; sahte sıfırı ve nöbetçi değeri NaN yap [H03-ders-notu · s.5, s.37].
- **O10 Aykırı değer.** 1,5 × ÇAA aday belirler (çarpıkta varsayılan), |z| > 3 yaklaşık simetrikte [H02-ders-notu · s.15; H03-ders-notu · s.14–17; H03-sunum · s.20]; otomatik silme, 4 karar sorusunu sor, öncesi/sonrası istatistiği kaydet [H03-ders-notu · s.14, s.17–18]; anomali tespitinde aykırı aranan şeydir [H01-ders-notu · s.8, s.24]; ortalama aykırıya çekilir, k-medoids dayanıklıdır [H10-sunum · s.16, s.18].
- **O11 Destek ve lift.** lift = dilimdeki oran ÷ genel oran = güven ÷ destek(Y); 1 bağımsız [H01-ders-notu · s.14–15; H05-tum-materyal · s.8–10]; kazanç lift'i [H09-sunum · s.31–32]; lift dilimsiz yazılmaz [H01-ders-notu · s.16].
- **O12 Çarpık dağılım.** Sağa çarpık adet/tutarda medyan raporla, merkez ölçüsü bir iddiadır [H02-ders-notu · s.14–15]; medyanla doldur, log(x+1) dönüştür [H03-ders-notu · s.8–9, s.22–24]; GaussianNB çarpıkta yanıltır [H08-sunum · s.18].
- **O13 Etik ve mahremiyet.** Mahalle/gelir gibi değişkenleri modele koyma, yüksek riske yardımcı eylem bağla; ayrımcılığı eylem yapar [H01-ders-notu · s.11–12]; COMPAS: farklı taban oranında "aynı puan aynı risk" ile eşit hata oranı birlikte olmaz [H06-sunum · s.28]; vekil öznitelik silineni geri kurar (Amazon) [H07-ders-notu · s.15]; "adları sildik" yetmez (AOL) [H08-sunum · s.39–41]; Strava: küme konumu ve çevresinden farkıyla bilgi sızdırır, kimi açığa çıkaracağını önceden sor [H10-sunum · s.26].
- **O14 Yanlılık–varyans.** Basit model yanlı, derin ağaç varyanslı [H07-ders-notu · s.12, s.17]; eğitim ve doğrulama düşükse yanlılık, eğitim yüksek doğrulama düşükse varyans; en iyi ayar doğrulama eğrisinin tepesi [H09-sunum · s.46, s.48]; yalnız eğitim doğruluğu aşırı öğrenmeyi gizler [H06-sunum · s.19, s.30].
- **O15 Boyut laneti.** Yüksek boyutta en yakın–en uzak farkı küçülür [H02-detay · s.3–4; H08-sunum · s.29]; kNN'de birkaç düzineden çok öznitelikte önce seçim/indirgeme [H08-sunum · s.29].

## 1.2 Sızıntı kuralları

- **S0 Tanım.** Modelin eğitimde, sahada elinde olmayacak bilgiye erişmesi; ön işlemede doğar, test skoru baştan şişer; iki tür: hedeften sızıntı, bölme sızıntısı [H03-ders-notu · s.34, s.40; H03-detay · s.6]. → Y2, Y5.
- **S1 Fit/transform.** Bölmeden önce yalnız öğrenmeyen satır bazlı temizlik (birim çevirme, yazım düzeltme, mükerrer satır silme, imkânsızı NaN yapma); öğrenen her şey (doldurma, ölçekleme, kodlama, ayrıklaştırma, seçim) bölmeden sonra yalnız eğitimde fit, aynı değerlerle teste transform; Pipeline bunu zorlar; testin ortalaması asla hesaplanmaz [H03-ders-notu · s.9, s.35–36; H03-sunum · s.50–51; H08-sunum · s.24, s.42–43; H09-sunum · s.57]. Normalizasyon sınırları tüm veriden alınmaz; testte 1'i aşan değer hata değildir, teste fit edilmez [H02-detay · s.4; H03-sunum · s.51–52].
- **S2 Zamana göre bölme.** Zaman serisi rastgele değil zamana göre bölünür; aksi hâlde model geleceği görerek geçmişi tahmin eder [H03-ders-notu · s.35; H03-sunum · s.49]; katlar zaman sırasıyla: geçmişte eğit, gelecekte test et [H09-sunum · s.37]; k1'de zorunlu [Yönerge · s.8, s.29].
- **S3 Hedeften türeyen öznitelik** modele girmez [H03-ders-notu · s.35, s.38]; olay sonrası dolan tarih alanları hedefi ele verir [H03-detay · s.6]; türetilen hedefin özniteliklerden gelmediği gösterilir [Yönerge · s.4].
- **S4 "Tahmin anında elimde olacak mı?"** Hayır ya da "emin değilim" ise modele alma [H03-ders-notu · s.35]; zaman damgası sızıntı savunmasıdır [H04-ders-notu · s.22].
- **S5 Hedefe bakan işlemler** (hedef kodlama, denetimli ayrıklaştırma, öznitelik seçimi, GA) yalnız eğitimde ya da her ÇD katlamasında; tüm veride seçim sahte doğruluk üretir [H03-ders-notu · s.25, s.27, s.33–36]. Yeniden örnekleme yalnız eğitim katında, test asla dengelenmez [H09-sunum · s.49].
- **S6 Test bir kez, en sonda.** k, derinlik, α, eşik, model türü doğrulamada seçilir; teste bakarak seçim sızıntıdır (iyimser yanlılık); OOB testin yerini tutmaz; "ayar yaptığın veriyle raporlama" [H06-sunum · s.3, s.22; H07-ders-notu · s.13, s.16; H08-sunum · s.27; H09-sunum · s.5, s.43–44, s.58].
- **S7 Kaydırılmamış pencere.** Gecikme ve hareketli ortalama yalnız t'den önceki saatleri görmeli [çıkarım: H03-ders-notu · s.35, S3 ve S4'ten].
- **S8 Kümeleme etiketleri.** Hedef kümelemeye girmez, profilde sonradan bakılır [H10-sunum · s.27–28]. Küme etiketi modele girecekse kümeleme yalnız eğitim penceresine fit edilir: H10 kartında yok (doğrulamada BULUNAMADI); dayanak S1, uygulama [çıkarım].
- **S9 Zamanı gözetmeyen araçlar.** cv=5 örneği [H03-ders-notu · s.36], eğitim içi 10 katlı ÇD [H06-sunum · s.22], OOB [H07-ders-notu · s.16], shuffle=True/tabakalı şablon [H09-sunum · s.56] k1'e aynen uygulanmaz [çıkarım: kartların k1 satırları] → Ç1, Ç2, Ç5.
- **S10 Hedefi sınıfa çevirme.** Sınıf sınırları yalnız eğitim penceresinden [çıkarım: ayrıklaştırma öğrenen adımdır, H03-ders-notu · s.27, s.34–35].
- **S11 Şüphe refleksi.** Beklenmedik yüksek skorda önce sızıntı ara [H03-ders-notu · s.34, s.38]; sızıntılı %99, dürüst %78'den az alır [Yönerge · s.7].
- **S12 Sızıntı ≠ kavram kayması (concept drift):** belirti ortak, teşhis hatta ve zamana bakarak [H03-ders-notu · s.39–40].

## 1.3 Hafta kartları

### H01 — Giriş ve keşif süreci · H01-ders-notu
- **Ana kavramlar:** veri → enformasyon → bilgi → karar [s.3–4]; VTBK (KDD), CRISP-DM (döngüsel), SEMMA (metodoloji değil) [s.5, s.9–10, s.16–18]; kestirimci ↔ tanımlayıcı [s.8]; hipotez çıktıdır [s.7]; çoklu karşılaştırma problemi [s.19–20].
- **Yöntemler:** sınıflandırma, regresyon ("kaç adet?"), kümeleme, birliktelik (uygulanabilirlik kısıt şartıdır), anomali [s.8, s.15–16, s.24, s.26]; özetleme [s.9]; A/B testi ders kapsamı dışı [s.19, s.28].
- **Kurallar:** veriye bakmadan üç soru (karar, başarı ölçütü, kısıt) [s.10–13]; 1.1 ile 1.3 ayrı, riskler ve B planı [s.13]; önce "etiket var mı?" [s.24]; "cevaplanamaz" ise 1. kutuya dön [s.10]; örnekleme gerekçeli karardır, kör örnekleme nadir sınıfı seyreltir [s.17; H01-detay · s.7]; "kim ölçtü, hangi veride, sonra ne oldu?" [s.26].
- **Uyarılan hatalar:** karar sorusuz analiz [s.10, s.24–25]; keşifsel bulguyu doğrulanmış sunmak [s.7, s.25]; istatistiksel ≠ pratik anlamlılık [s.19]; kendini gerçekleştiren tahmin, uygulanamaz kural [s.12, s.16, s.22]; O2, O3.
- **Formüller ve eşikler:** 1 − 0,95ⁿ; Bonferroni %5 ÷ n; C(k,2) [s.20–21]; O11; %70–80 kuralı [s.9].

### H02 — Veri, öznitelikler, benzerlik · H02-ders-notu
- **Ana kavramlar:** veri sözlüğü [s.4]; nominal, sıralı, aralık, oran [s.4–7]; saat aralık ölçeğidir [s.5–6]; sayma verisi oran ama sürekli değil [H02-detay · s.2] → Ç3; sıralı veride kayıtlar bağımsız değil [s.10]; dik üç eksen [s.9–10]; asimetrik ikili [s.11]; dayanıklı ölçü [s.14–15]; metrik [s.17].
- **Yöntemler:** Öklid, Manhattan, Minkowski, Chebyshev, kosinüs, SMC, Jaccard, Hamming, Gower [s.17, s.19–20; H02-detay · s.3]; Pearson, Spearman, Kendall [H02-detay · s.5]; görseller, ısı haritası dahil [s.21–22].
- **Kurallar:** ölçek merdiveninde aşağı serbest, yukarı yasak [s.8–9]; sıralıda ortalama alınırsa eşit aralık varsayımı yazılır [s.7–8]; aralıkta farkların oranı [s.5–6]; her sütuna bak [s.16; H02-detay · s.4–5]; ölçek türünü bağlam söyler, describe() kodu sayı sanar [H02-detay · s.3; s.23]; O5, O7–O9, O12.
- **Uyarılan hatalar:** asimetrik ikilide SMC şişirmesi [s.12–13]; tek başına Pearson [s.16, s.21]; büyük veri kibri [s.24–25].
- **Formüller ve eşikler:** ÇAA ve aday sınırları [s.15]; s² (n − 1) [s.15]; min-maks, z-skoru [s.19]; SMC, Jaccard, Hamming [s.20]; NPS [s.27].

### H03 — Veri ön işleme · H03-ders-notu
- **Ana kavramlar:** GIGO [s.3]; dört iş [s.4, s.18]; MCAR, MAR, MNAR [s.6]; gürültü ↔ aykırı ("tekrarlanabilir mi?") [s.14]; seçim ↔ çıkarım [s.29]; S0, S12.
- **Yöntemler:** eksik: silme, doldurma (sınıf içi/kNN/regresyon MAR'ı düzeltir), gösterge, "Bilinmiyor"; hepsi veriden öğrenir [s.6, s.8–13]; MICE kapsam dışı not [H03-detay · s.3]; log [s.22–24]; ayrıklaştırma → K4; tabakalı örnekleme, filtre → gömülü → sarmalayıcı, PCA [s.28–34; H03-detay · s.7]; kavram hiyerarşisi ek sütun olarak [s.28].
- **Kurallar:** eksikte 5 adım; MCAR değilse silme [s.13–14]; temizlemeden önce kirliliği ölç [H03-sunum · s.4]; std'de n − 1, eşikli kuralda bölen ve n < 30 yazılır [s.16–17]; O1, O7–O10; S1–S5, S11.
- **Uyarılan hatalar:** mükerrer kaydı bırakmak [s.18]; Lasso'yu ölçeksiz ya da ilişkili sütunda seçim aracı sanmak [s.32]; test aralık dışındayken sorunu ölçeklemede aramak (sorun temsil gücü) [H03-sunum · s.52].
- **Formüller ve eşikler:** eksik eşikleri < %5 / %5–30 / > %50–60 (uzlaşı) [s.8, s.13]; 1,5 × ÇAA, |z| > 3 [s.15–16]; artıklık |r| ≈ 0,95 [s.19]; robust, ondalık [s.20]; one-hot için satır ≥ 10 × sütun [H03-sunum · s.34]; Lasso, Ridge, GA, entropi → Ek.

### H04 — Veri ambarı ve OLAP · H04-ders-notu
- **Ana kavramlar:** şemayı soru belirler [s.3]; OLTP ↔ OLAP [s.5–6]; veri ambarı [s.7]; olgu, boyut, tane (grain) [s.11–12]; küp, küboid [s.18, s.20].
- **Yöntemler:** ETL/ELT [s.9–10]; SCD Tip 1/2/3 [s.10–11]; yıldız, kar tanesi, takımyıldız [s.15–16]; roll-up, drill-down, slice, dice, pivot, drill-across [s.18–20]; ROLAP/MOLAP/HOLAP, Power BI Import/DirectQuery, pivot öznitelik seçiminin ilk adımı [s.20–23; H04-detay · s.5].
- **Kurallar:** şemadan önce "olgu tablosunda bir satır = …"; toplanabilir ölçü olguya [s.12]; "eski değer o zaman doğru muydu?" → Tip 2 / Tip 1 [s.8, s.11]; vekil anahtar [s.15]; diski ve süreyi ölç [s.17]; kur, birim, kod eşleme kararını yaz [s.7–8]; roll-up'ta anormallik, drill-down'da sebep [s.19]; ayrı Tarih boyutu, ana olay tarihi etkin [s.23; H04-sunum · s.44].
- **Uyarılan hatalar:** gerçek değişiklikte Tip 1 [s.11]; tane belirsizken SUM iki kat [s.13]; özet tane ayrıntı kaybeder, filtre hatası sayımı sessizce bozar [s.12; H04-sunum · s.20]; uyumsuz boyutlar, drill-across'ta toplama [s.16, s.19]; veri gölü ön işlemeyi erteler [s.9, s.21–22]; ölçüm şekli yazılmadan bulgu [s.25].
- **Formüller ve eşikler:** 2ⁿ küboid, hiyerarşide düzey + 1 [s.20]; yıldızda birleştirme = boyut sayısı [s.14]; kar tanesi ölçümü → Ek.

### H05 — Birliktelik kuralları · H05-tum-materyal
- **Ana kavramlar:** sık ≠ ilginç [s.4]; işlem, öğe, öğe kümesi, var/yok [s.6–7]; X → Y denetimsiz [s.5, s.7]; anti-monotonluk [s.12–13]; kapalı, maksimal küme [s.21]; null işlem [s.12].
- **Yöntemler:** Apriori, FP-Growth, ECLAT [s.16, s.19–21]; çok düzeyli, çok boyutlu, sayısal öznitelikte önce ayrıklaştırma, sıralı örüntü [s.22–23].
- **Kurallar:** destek–güven–lift üçlüsü, lift < 1 ayıklanır, güven ve lift (nadirde Kulczynski) sıralamaları karşılaştırılır [s.18, s.24, s.26, s.58–59, s.67]; "kurum gerçekte ne yapabilir?" [s.23, s.26, s.51]; eşik gerekçelendirilir [s.26]; kapalı küme tercih edilir [s.22]; K8.
- **Uyarılan hatalar:** yalnız güven [s.9–10, s.24]; payda karışıklığı [s.9]; alt kümeleri sık olan kümeyi saymadan sık saymak [s.13]; null işlemle şişen lift [s.11–12].
- **Formüller ve eşikler:** güven = P(Y | X); lift simetrik [s.8–10]; Kulczynski [s.11]; küme ve kural sayıları [s.12, s.16]; min_sup %25, min_conf %60 [s.8–9]; O11.

### H06 — Karar ağaçları · H06-sunum (ders notu, detay yok)
- **Ana kavramlar:** hedefin türü sınıflandırma/regresyonu belirler ("talep miktarı") [s.2]; ağaç parçaları [s.4]; Gini, entropi, kazanç oranı [s.7, s.14, s.16]; budama, ufuk etkisi [s.20–22]; Occam [s.22].
- **Yöntemler:** Hunt [s.6]; CART, ccp_alpha [s.6, s.22]; one-hot algoritmada gerekmez, scikit-learn'de gerekir [s.5, s.9, s.29; H06-defter · s.3–4] → Ç7; ID3, C4.5 [s.6, s.16, s.23, s.26]; budama parametreleri [s.20, s.22].
- **Kurallar:** ayar doğrulamada: %60/%20/%20 ya da eğitim içi 10 katlı ÇD, test bir kez [s.3, s.22; H06-defter · s.8] → Ç5; kimlik sütununu at [s.16]; eşik ardışık değerlerin ortası [s.11]; çapraz sınırda yeni sütun [s.24]; yapraktan EĞER–İSE kuralı, doğrulamada sadeleştir [s.13, s.23]; raporda eğitim + test doğruluğu, doğrulamayla seçilen derinlik/α, alan diliyle kural [s.30].
- **Uyarılan hatalar:** teste bakarak α seçmek [s.22; H06-defter · s.8]; kararsızlık [s.25]; O13, O14.
- **Formüller ve eşikler:** Gini ve azalması [s.7–8]; entropi, bilgi kazancı, kazanç oranı [s.14, s.16]; Maliyet(T) = Hata(T) + α × yaprak [s.22].

### H07 — CART, regresyon ağacı, orman · H07-ders-notu (defter yok)
- **Ana kavramlar:** CART (regresyonda SSE), vekil bölme (surrogate split) [s.3–4, s.9]; yaprak = ortalama, basamaklı tahmin [s.4, s.7]; en zayıf halka [s.7–8]; öznitelik önemi (MDI [ek okuma]) [s.11; H07-detay · s.5]; bootstrap, bagging, OOB, orman, boosting [s.13–14, s.17]; O14.
- **Yöntemler:** DecisionTreeRegressor [s.4, s.7]; M5 (süre kalırsa) [s.7]; maliyet-karmaşıklık, 1-SE [ek okuma] [s.8–9; H07-detay · s.2]; class_weight [s.10]; orman [s.13–14]; boosting (süre kalırsa; BSM 479) [s.14]; permütasyon önemi [ek okuma] [H07-detay · s.5–6].
- **Kurallar:** vekil çoğunluk kuralını geçmeli, scikit-learn'de eksik açıkça ele alınır [s.10]; orman daha doğruysa açıklama budanmış ağaçtan, fark küçükse basit model [s.15–16]; O7; S6.
- **Uyarılan hatalar:** oylama tek model %50 altıysa ya da hatalar bağımlıysa işe yaramaz [s.12–13]; MDI eğitimde hesaplanır [ek okuma] [H07-detay · s.5]; O3, O5, O13.
- **Formüller ve eşikler:** SSE ve bölme SSE'si [s.4–5]; α(düğüm) [s.7–9]; balanced ağırlık [s.10]; (1 − 1/n)ⁿ ≈ 0,368 [s.13]; alt küme √p, p/3 [ek okuma] [H07-detay · s.4].

### H08 — Naive Bayes, kNN, kurallar · H08-sunum (ders notu yok)
- **Ana kavramlar:** hevesli ↔ tembel öğrenici [s.3]; önsel, olabilirlik, X'in olasılığı (evidence), sonsal [s.4]; koşullu bağımsızlık [s.7]; taban oranı yanılgısı [s.6]; kapsama, sıralı liste, ardışık kapsama [s.32–35]; bedava öğle yemeği yok [s.38].
- **Yöntemler:** CategoricalNB, GaussianNB [s.18, s.42]; kNN (sınıflandırma, regresyon, KNNImputer) [s.22, s.30–31, s.42]; KD-ağacı [s.30]; ardışık kapsama, RIPPER [s.35–36]; [ek okuma] yöntemleri → Ek.
- **Kurallar:** kNN/KNNImputer öncesi ölçekle (O1, S1); sayımlı NB'de Laplace, çok öznitelikte log toplamı [s.15, s.19]; tek k, doğrulamayla [s.27]; kural listesinde kapsama ve doğruluk, sıra korunur, sona varsayılan sınıf [s.33–34, s.43]; modeller aynı test verisinde aynı ölçütle [s.37].
- **Uyarılan hatalar:** düzeltmesiz NB'de tek 0 veto eder [s.13–14]; NB olasılığı risk puanı değildir [s.20]; ölçeksiz kNN, d = 0 [s.23–24, s.28]; tek kayıtla değerlendirme, tek kayıtlık %100 kural [s.32, s.37]; O13.
- **Formüller ve eşikler:** Bayes ve log puan [s.4, s.9, s.19]; Laplace, önsel düzeltilmez [s.15]; Gauss [s.18]; k ≈ √n, oy 1/uzaklık [s.27–28]; kapsama, doğruluk [s.32]; RIPPER, Cover–Hart [ek okuma] → Ek.

### H09 — Model değerlendirme · H09-sunum (ders notu yok)
- **Ana kavramlar:** karışıklık matrisi (satır gerçek, sütun tahmin) [s.7]; ROC, AUC (eşiği ve kalibrasyonu söylemez) [s.22, s.24, s.27]; ÇD ölçüm üretir, son model tüm eğitimle [s.36]; O14.
- **Yöntemler:** holdout (veri çok büyükse) [s.5, s.37]; k-kat, tabakalı, LOO, tekrarlı [s.36–37]; iç içe ÇD [s.44]; PR eğrisi, AP [s.29]; kazanç ve lift [s.31–32]; şablon StratifiedKFold(5, shuffle=True) [s.56] → Ç1.
- **Kurallar:** duyarlılık ve seçicilik testin, kesinlik yaygınlığın da özelliğidir [s.13, s.58]; modeller aynı katlarda, fark sapma içindeyse belirleyici değil [s.51]; O2–O4; S2, S5, S6.
- **Uyarılan hatalar:** yalnız "doğruluk %87" [s.57]; testte ayar (iyimser yanlılık) [s.43]; scikit-learn'de sol üst DN'dir [s.56].
- **Formüller ve eşikler:** duyarlılık, seçicilik, kesinlik, F1, Fβ [s.9–11]; dengeli doğruluk, κ, MCC [s.16]; makro/mikro/ağırlıklı → K5; eşik iş kararıdır, 1/(1+c) yalnız kalibre puanda [s.21, s.28]; MAE, RMSE, MAPE, R² [s.52].

### H10 — Kümeleme I · H10-sunum (ders notu, detay yok)
- **Ana kavramlar:** doğruluk tanımsız, savunulabilir cevap [s.1, s.3, s.29]; yakınlık (cohesion), ayrım (separation), ikisini siluet ölçer [s.5]; beş aile, kesin/bulanık üyelik [s.6]; profil kanıt değil, küme sınıf değil [s.4, s.25].
- **Yöntemler:** k-ortalamalar (yuvarlak, benzer büyüklükte küme varsayar; merkez hayalî nokta) [s.7, s.15–17]; k-means++, n_init (riski azaltır, sıfırlamaz) [s.13–14]; k-medoids, CLARA [s.18]; k-modes, k-prototypes, bulanık c-ortalamalar [süre kalırsa slaytı] [s.19–20].
- **Kurallar:** k'yı dirsek, siluet, ek ölçüt ve iş bağlamıyla birlikte seç; ölçütler ayrışabilir, son kararı kullanım verir [s.21–24, s.28]; kontrol listesi: hedef dışarıda, ölçekleme nedeni, k gerekçesi, n_init, küme büyüklüğü, ham birimde ortalama, tek cümlelik tarif [s.25, s.27–28]; O1, O6; S8.
- **Uyarılan hatalar:** tek başlatma [s.12–13]; farklı k'da SSE kıyası [s.5, s.13, s.21]; kategorik kodlama → O8; yorumsuz "siluet = 0,35, k = 3" [s.28].
- **Formüller ve eşikler:** SSE (inertia), yerel minimum [s.8–9, s.12]; k = n ⇒ SSE = 0 [s.5]; siluet [s.22]; Calinski–Harabasz ↑, Davies–Bouldin ↓ [s.24]; O(n·k·d·i) [s.15]. Yalnız adı geçen: hiyerarşik, DBSCAN, GMM, anomali (H11), ızgara, Gap [s.6, s.15, s.24, s.29].

## 1.4 Yönerge özü

**Y1 Rubrik [Yönerge · s.7]**

| Ölçüt | Puan |
|---|---|
| Problem tanımı ve veri anlayışının netliği | 10 |
| Ön işleme kararlarının gerekçelendirilmesi (sadece yapılması değil) | 20 |
| Model kurulumu ve çeşitliliği · 🛠 varyantın çözüm yollarının karşılaştırılması | 20 |
| 🔴 Değerlendirme doğruluğu — doğru ölçüt, sızıntısız kurulum | 25 |
| Yorum, sınırların dürüstçe bildirilmesi, etik bölümü | 15 |
| Rapor ve sunum kalitesi | 10 |

🔑 Yüksek doğruluk tek başına puan getirmez; yanlış kurulmuş yüksek doğruluk puan kaybettirir.

**Y2 Sık yapılan hatalar [Yönerge · s.8]**

| Hata | Neden puan kaybettirir |
|---|---|
| "Kısıt yok" yazmak | Kısıtı olmayan proje, sahaya inmemiş projedir |
| Veri sözlüğünü atlamak | Bağlamı kaybolmuş sütun veri değildir |
| "Eksikleri medyanla doldurdum" deyip bırakmak | Gerekçe istenir, işlem değil |
| Ölçekleyiciyi bölmeden önce uydurmak | Veri sızıntısı — en ağır puan kaybı |
| Hedeften türeyen sütunu modele koymak | Model cevabı okur; %99 doğruluk sahtedir |
| Zaman serisi veriyi rastgele bölmek | Model geleceği görerek geçmişi tahmin eder |
| Doğruluğu tek ölçüt olarak raporlamak | Dengesiz veride hiçbir şey ifade etmeyebilir |
| "Küme 2" diye segment tarif etmek | Segment cümleyle tarif edilir |
| "Neye güvenmiyorum" bölümünü boş bırakmak | Puanlanan bir bölümdür |
| Açıklayamadığınız bir model sunmak | Puanlanmaz |
| Varyantın sorununu gösterip çözüm denememek | Tanı işin yarısıdır; 🛠 Çözüm satırı zorunludur |
| Her şeyi son iki haftaya bırakmak | On adımın tamamı iki haftaya sığmaz |

**Y3 On adımın zorunlu çıktıları [Yönerge · s.3–6]**
1. Yarım sayfa: karar, başarı ölçütü (sayı ve eşik), kısıtlar ("kısıt yok" kabul edilmez).
2. Veri seçimi gerekçesi; veri sözlüğü; EDA (özet istatistik, en az 4 görsel, beş sayı özeti, aykırı taraması); altı kalite boyutu.
3. Eksik envanteri (sayı, oran, kılık); aykırı kararı (silindiyse kaç satır ve neden, saklandıysa neden) [Yönerge · s.4]; ölçekleme ve kodlama gerekçesi.
4. Birliktelik (destek/güven/lift) ya da OLAP küpü / pivot özeti.
5. En az iki sınıflandırma modeli ve gerekçesi; 🔑 biri açıklanabilir ("model şu durumda şunu diyor, çünkü…"); ⚠️ hedef türetilirse yolu ve özniteliklerden gelmediği gösterilir.
6. Karışıklık matrisi ve ölçütler; k-katlı ÇD ve ROC; model karşılaştırması.
7. Kümeleme, k gerekçesi, cümleyle segment profili; siluet düşükse kümelerin kaç nokta üzerinde kurulduğu ve farklı yöntemlerde aynı grupların tekrar edip etmediği yazılır [Yönerge · s.5]; 💡 "bu veride ayrık segment yok" daha çok puan alır.
8. Anomali (veri uygunsa: yöntemle tespit + hata mı keşif mi yorumu); uygun değilse gerekçeli "uygulamadım" puanlanır ve dört soru yanıtlanır: aranan aykırılık ne olurdu, veride onu doğrulayacak karşılık var mı, kaç satırla çalışılıyor, eşik neye göre seçilirdi; varyant anomali istiyorsa bu seçim hakkı geçerli değildir [Yönerge · s.5].
8b. Yalnız metin verisinde TF-IDF + sınıflandırma.
9. Etik: "kimi mağdur edebilir?"; katalogdaki Etik paragrafından başlanır.
10. 10 dakikalık sunum: bulgular, sınırlar.

**🔴 işaretliler:** varyant on adıma eklenir; 🛠 yolların hepsi aynı bölmede, tek tabloda, taban çizgisi dâhil sayıyla raporlanır; ek çıktı teslim paketine girer [s.3, s.11] · Adım 3: her eksik sütun için karar + gerekçe; sızıntı önlemi (hangi adım bölmeden önce, hangisi sonra) [s.4] · Adım 6: ölçüt seçimi ve gerekçesi [s.5] · Adım 10: "neye güvenmiyorum" boş bırakılamaz [s.6] · onay Hafta 4 sonu, teslim Hafta 13 [s.2].

**Y4 k1 satırı ve k bölümü (aynen) [Yönerge · s.28–29]**
- **Ne yapacaksınız:** "Talebi bölge × zaman aralığı kırılımında tahmin edin. Ham veride böyle bir sütun yoktur; bu büyüklüğü siz üreteceksiniz ve nasıl ürettiğinizi yazacaksınız. Zamana göre bölme zorunlu (H3). Zamandan öznitelik türetin: saat, gün, tatil."
- **🛠 Çözüm:** "Sorun: Model, basit bir taban çizgisini geçemeyebilir. Denenecek yollar: 1) gecikmeli (lag) öznitelikler 2) hareketli ortalama 3) en az iki model — üçünü de uygulayın. Karşılaştırma: “geçen saatin talebi” taban çizgisiyle hata karşılaştırması — geçemiyorsanız nedenini yazın"
- **📎 Ek çıktı:** "Taban çizgisi karşılaştırması — “geçen saatin talebi” ile modelinizin yan yana sonucu."
- **🔎 Sorular:** "⚠️ Çok büyük veri. Tamamını indirmeyin — bir ay veya bir bölge yeterlidir. İndirdiğiniz boyutu onay e-postanızda belirtin" · "🔎 Ham tabloda bir satır neyi temsil ediyor? Tahmin etmek istediğiniz büyüklük bu tabloda bir sütun olarak duruyor mu, yoksa onu siz mi üreteceksiniz?" · "🔎 Üretecekseniz üç şeye karar vermeniz gerekiyor — üçünü de raporda yazın: (1) neyi sayacaksınız? (veride birden fazla aday var; hangisini seçtiğiniz sonucu değiştirir) (2) hangi alan ve zaman biriminde? (bölge mi şehir mi · saatlik mi günlük mü) (3) hiç kaydı olmayan birimler ne olacak? (“talep sıfır” mı, “veri yok” mu — ikisi aynı şey değil)" · "🔎 Veri zaman sıralı mı? Öyleyse eğitim/test bölmesi nasıl yapılmalı? (H3)" · "🔎 Zaman sütunundan hangi öznitelikler türetilebilir? (H3)" · "🔎 5. adım sınıflandırma istiyor, ama hedefiniz sürekli bir sayı. Ne yapacaksınız ve kararınızı neye göre vereceksiniz? (H3)"
- **Etik:** "Hizmet dağılımında bölgesel eşitsizlik üretebilir — talebi düşük görünen bölgelere araç gönderilmezse ne olur?"
- **Ortak terim [s.12]:** aynı bölme = aynı eğitim/test ayrımı ve aynı ÇD katmanları; farklı bölmedeki sonuçlar karşılaştırılamaz.

**Y5 Teslim ve yapay zekâ [Yönerge · s.2, s.6]**
- Teslim: tek teslim, Hafta 13 (ara teslim yok) [Yönerge · s.2]; PDF rapor (on adım, sırayla), çalıştırılabilir .ipynb (bağlantısıyla), .pbix, 10 dk sunum; ekran görüntüsü defterin yerini tutmaz; raporun sonunda iş bölümü notu (kim hangi adımları yürüttü); sunumda her üye kendi bölümünü anlatır, açıklayamadığı işten puan alamaz [Yönerge · s.2]. SVM ve yapay sinir ağı ders kapsamı dışıdır (BSM 427 / BSM 479); projede kullanmakta serbestsiniz ama derste anlatılmaz ve anlatılamayan model puanlanmaz [Yönerge · s.6].
- Yapay zekâ: kodu ajan yazabilir, kararı grup verir · 🔴 açıklanamayan çıktı puanlanmaz (sunumda rastgele hücre sorulur) · kullanım raporun sonunda kısa bir notla beyan edilir (hangi aşamada, ne için) [Yönerge · s.6] · ⚠️ ajanlar ölçekleme ve doldurmayı sık sık bölmeden önce yapar; kod bu gözle okunur.

## 1.5 Proje eşlemesi (k1)

- **Adım 1 · H01:** veri seçilmeden üç soru, yarım sayfa [H01-ders-notu · s.13]; O2, O4; k1 adet tahmini regresyondur [H01-ders-notu · s.8, s.24]; taban "geçen saatin talebi" [Yönerge · s.29]; hedef tanımı D-01'de, onay e-postasındaki tanımdan (bölge × saat başına biniş) ayrılırsa ders asistanına haber [proje talimatı].
- **Adım 2 · H02, H04:** veri sözlüğü ve altı kalite boyutu [H02-ders-notu · s.4, s.13, s.30]; bölge/kod sütunları nominal (O8); dağılımlar görsellerle [H02-ders-notu · s.16]; tane cümlesi D-01'e, pivot/roll-up EDA'ya [H04-ders-notu · s.12, s.22, s.25–26]; TLC sütun türleri [doğrulanamadı: Veri Profil Kartı].
- **Adım 3 · H03:** eksik envanteri ve gerekçeli karar [H03-ders-notu · s.45; H03-sunum · s.61]; S1–S7; O9, O10; olay sonrası alanlar dışlanır [H03-detay · s.6]; iniş zamanı ve ücretin buna girdiği [doğrulanamadı: Veri Profil Kartı]; "talep sıfır ↔ veri yok" → K3.
- **Adım 4 · H04, H05:** seçim K8 ile; birliktelikte H05 kuralları [H05-tum-materyal · s.26]; küpte tane cümlesi ve roll-up/drill-down [H04-ders-notu · s.12, s.19].
- **Adım 5 · H06–H08:** iki sınıflandırma modeli, biri açıklanabilir [H08-sunum · s.43] → K6; sayıyı sınıfa çevirmek grup kararı [H06-sunum · s.30] → S10, Ç6; bölge kimliği tekil değil, atılmaz [çıkarım] → Ç8. k1 Çözüm'ün iki modeli: regresyon ağacı, RandomForestRegressor [H07-ders-notu · s.15] → K6b; kNN boyutu, aralık dışı tahmin, ilişkili öznitelik → Ek [çıkarım].
- **Adım 6 · H09:** H09 kontrol listesi → Ek [H09-sunum · s.57]; regresyon ölçütü ve tabanı → K5, O2; "tabakalı 5/10 kat" k1'de zaman sıralı katlarla, ayar ve eşik test penceresinden önce [çıkarım: H09-sunum · s.37, s.44, s.56–57] → Ç1.
- **Adım 7 · H10:** H10 kontrol listesi ve kararlılık testi [H10-sunum · s.17, s.24, s.28]; Pima "doğru k yok" [H10-sunum · s.4, s.24] ↔ "bu veride ayrık segment yok" [Yönerge · s.5]; S8; D-17 [doğrulanamadı: Karar Günlüğü]. Hiyerarşik ve DBSCAN (H11): ders notu yok — yalnızca yönerge.
- **Adım 8 · Anomali (H11):** ders notu yok — yalnızca yönerge (H01'de yalnız tanım [H01-ders-notu · s.8, s.24]).
- **Adım 8b · Metin (H12):** ders notu yok — yalnızca yönerge; k1'de uygulanmaz.
- **Adım 9 · Etik (H13):** ders notu yok — yalnızca yönerge; ders dayanağı Strava [H10-sunum · s.26], NYC'ye uygulanması [çıkarım]; başlangıç k Etik paragrafı (Y4); kartlardaki öteki etik kuralları → O13, Ç10.
- **Adım 10 · Sunum (H13):** ders notu yok — yalnızca yönerge; 🔴 "neye güvenmiyorum".
- **k1 Çözüm:** gecikme, hareketli ortalama, en az iki model; "geçen saatin talebi" taban çizgisiyle hata karşılaştırması [Yönerge · s.29]; hepsi aynı bölmede, tek tabloda, taban çizgisi dâhil [Yönerge · s.3, s.12]; S2, S7, S9.

## 1.6 Kalibrasyon özeti

- **K1 [H03] Sıra:** öğrenmeyen satır bazlı temizlik önce; öğrenen her şey bölmeden sonra eğitimde fit [H03-ders-notu · s.25, s.27, s.34–36; H03-sunum · s.50–51].
- **K2 [H03, H09] Zaman sıralı bölme ve ÇD:** zamana göre böl; katlar zaman sırasıyla, geçmişte eğit, gelecekte test et [H03-ders-notu · s.35; H03-sunum · s.49; H09-sunum · s.37]. Yöntem adı, pencere tipi, kat sayısı, kod notlarda yok. H03'teki ÇD örnekleri ve H09 şablonu/listesi karıştırmalıdır [H03-ders-notu · s.31, s.33, s.36; H09-sunum · s.40, s.56–57] → Ç1, Ç2.
- **K3 [H03] Eksik kılıkları:** boş, sıfır, nöbetçi, metin [H03-ders-notu · s.5]; gerçek sıfır ↔ ölçülememe [H03-ders-notu · s.37; H03-detay · s.7]; agregasyonda "kayıt yok ↔ sıfır" notlarda yok.
- **K4 [H03] Ayrıklaştırma:** eşit genişlik, eşit frekans, küme tabanlı, entropi/MDLP; sınırlar yalnız eğitimden [H03-ders-notu · s.26–27, s.34–35; H03-detay · s.4–5].
- **K5 [H09] Ölçüt:** "hangi hata pahalı?"; F2/F0,5; "hepsi çoğunluk", κ, MCC, PR/AP; eşik gerekçesi [H09-sunum · s.8, s.10–11, s.15–16, s.29, s.57]; makro sınıflara, mikro kayıtlara eşit ağırlık [s.20]; ROC eşik indirilerek çizilir [s.22–24]; MAE/RMSE birimli, R² birimsiz [s.52].
- **K6 [H06–H08] Açıklanabilir:** budanmış ağaç, kural listesi, metinde NB; orman değil [H06-sunum · s.30; H07-ders-notu · s.14–15; H08-sunum · s.36, s.43]; yol = EĞER … İSE; sıralı listede kural öncekilere bağlı [H06-sunum · s.13, s.23; H08-sunum · s.32–36].
- **K6b [H07–H08] Sayısal hedef:** regresyon ağacı, M5, bagging/RandomForestRegressor, boosting, kNN regresyonu [H07-ders-notu · s.3–7, s.13–15; H08-sunum · s.31]; kaynak "hedef bir sayı" der [H07-ders-notu · s.4].
- **K7 [H10] k gerekçesi:** dirsek, siluet, iş bağlamı; Calinski–Harabasz ↑, Davies–Bouldin ↓; Pima'da k = 3 yorumlanabilirlik için [H10-sunum · s.21–24, s.28].
- **K8 [H04–H05] Küp ↔ birliktelik:** sepet yapısı ya da anlamlı öğe kümesi varsa birliktelik, yoksa küp (doğru karar); küp "ne kadar", birliktelik "ne ile birlikte"; sayısal ölçüt yok [H05-tum-materyal · s.22–23, s.26, s.31, s.51; H04-ders-notu · s.25, s.30; H04-sunum · s.47–48].
- **K10 [H02] Kalite:** doğruluk, bütünlük, tutarlılık, güncellik, inanılırlık, yorumlanabilirlik; son ikisi kurumsal [H02-ders-notu · s.13].

---

# 2. Çelişki Listesi

Kapsam: kartlar arası ve kart içi gerilimler (a, b ve c dahil), kartlar ile yönerge arasındaki gerilimler, kart ile prompt talimatı arasındaki bir gerilim (Ç10). Ç1 ve Ç4, H09'un iki açık noktasıdır; grup karar verir.

| Konu | Kaynak A ne diyor [atıf] | Kaynak B ne diyor [atıf] | Yönerge hangisini destekliyor |
|---|---|---|---|
| **Ç1 · Zaman sıralı veride ÇD (H09 içi; a)** | "Zaman sırası olan veride … katlar zaman sırasıyla kurulur: geçmişte eğit, gelecekte test et" [H09-sunum · s.37] | Kod şablonu StratifiedKFold(5, shuffle=True, random_state=0) ve train_test_split(…, stratify=y) [H09-sunum · s.56]; proje listesi "tabakalı 5 ya da 10 kat" [H09-sunum · s.57]; k-kat örnekleri karıştırmaya dayanır [H09-sunum · s.40]. Üçü de s.37 istisnasını anmaz; öncelik ilişkisi notta yazılı değil | **A.** "Zamana göre bölme zorunlu (H3)" [Yönerge · s.29]; rastgele bölme sık hatadır [Yönerge · s.8]. Adım 6'nın "k-katlı çapraz doğrulama" şartı [Yönerge · s.5] zaman sıralı katlarla karşılanır. Kat düzeni notlarda yok → **grup kararı** (aşağıda) |
| **Ç2 · H03 bölme kuralı ↔ Pipeline örneği (b)** | "Zaman serisini rastgele değil zamana göre böl" [H03-ders-notu · s.35] | Pipeline örneği cross_val_score(…, cv=5) zaman sırasını gözetmez [H03-ders-notu · s.36] | **A** [Yönerge · s.8, s.29]. Pipeline'ın kendisi (fit yalnız eğitimde) korunur; yalnız cv=5 katlaması zaman sıralı katlarla değiştirilir [çıkarım] |
| **Ç3 · Sayma hedefinin türü (c)** | "Regresyon · sürekli hedef ("kaç adet?")" [H01-ders-notu · s.8, s.24] | "Sayma verisi oran ölçeğidir ama sürekli değildir" [H02-detay · s.2]; H07 "sürekli" demez, "hedef bir sayı" der [H07-ders-notu · s.4] | **A'ya yakın:** k bölümündeki 🔎 sorusu hedefi "sürekli bir sayı" diye anar [Yönerge · s.28]. Pratik etkisi yok: regresyon ağacı ve orman "sayı" hedefle çalışır (K6b); raporda bir cümleyle not edilir |
| **Ç4 · Karşılaştırma tabanı (H09 açık noktası)** | Taban = "hiç model kurmasaydık elde edeceğimiz sonuç" [H01-ders-notu · s.14, s.28]; regresyonda "ortalamayı tahmin et" modeliyle kıyas [H09-sunum · s.57] | k1 Çözüm: "geçen saatin talebi" taban çizgisiyle hata karşılaştırması [Yönerge · s.29]; hepsi aynı bölmede, tek tabloda, taban çizgisi dâhil [Yönerge · s.3, s.12] | **B zorunlu**, A'yı yasaklamaz. İkisi çelişmez ama aynı model değildir → **grup kararı** (aşağıda) |
| **Ç5 · Ayar seçiminde ÇD ve OOB** | Ayar doğrulamada; eğitim içinde 10 katlı ÇD [H06-sunum · s.22; H06-defter · s.8]; α ÇD ile seçilir [H07-ders-notu · s.8–9]; OOB hazır araçtır [H07-ders-notu · s.13, s.16] | Zaman serisi zamana göre bölünür [H03-ders-notu · s.35]; katlar zaman sırasıyla kurulur [H09-sunum · s.37] | **B** [Yönerge · s.29]. "Ayar doğrulamada" kuralı korunur, doğrulama katları zaman sıralı kurulur; OOB k1'de tek başına ayar ölçütü olmaz [çıkarım] |
| **Ç6 · Adım 5 sınıflandırma ↔ sayı hedef** | 5. adım en az iki sınıflandırma modeli, biri açıklanabilir [H08-sunum · s.43; H06-sunum · s.30] | Talep bir sayıdır; sayı hedefte regresyon ağacı ve RandomForestRegressor [H06-sunum · s.2; H07-ders-notu · s.15] | **İkisini de ister:** Adım 5 sınıflandırma [Yönerge · s.4]; k1 Çözüm en az iki model ve taban karşılaştırması [Yönerge · s.29]. Dönüşümü 🔎 sorusuyla gruba bırakır [Yönerge · s.28] → **grup kararı** |
| **Ç7 · One-hot ve karar ağacı** | Algoritma kategorik ve sayısal özniteliği birlikte kullanır, one-hot gerekmez [H06-sunum · s.5, s.9] | scikit-learn sayısal girdi ister, kategorikler one-hot kodlanır, ağaç değişmez [H06-sunum · s.29; H06-defter · s.3–4] | **Yönerge sessiz.** Bağlam farkıdır (algoritma ↔ scikit-learn uygulaması); scikit-learn kullanılıyorsa B uygulanır. Çözüldü |
| **Ç8 · Kimlik sütunu ↔ bölge kimliği** | "Kimlik sütununu modelden önce at" [H06-sunum · s.16] | Kural satır başına tekil kimlik (Gün) içindir; bölge kimliği tekil değildir, bu kuralla atılmaz [çıkarım: H06 kartı]; kod sütunları nominaldir [H02-ders-notu · s.22–23] | **Yönerge sessiz;** Adım 3 kodlama gerekçesi ister [Yönerge · s.4]. B; nasıl kodlanacağı → Ç9 |
| **Ç9 · Çok kategorili nominal sütunun kodlanması** | Nominal sayı kodları one-hot kodlanır [H02-ders-notu · s.22–23; H02-detay · s.5]; az kategorilide one-hot [H03-ders-notu · s.25] | Çok kategoride boyut patlaması: "Diğer", kavram hiyerarşisi, hedef kodlama (dikkatle), ağaç [H03-ders-notu · s.25–26]; one-hot için satır ≥ 10 × sütun [H03-sunum · s.34]; kNN'de çok öznitelikte önce seçim [H08-sunum · s.29]; kategoriyi 0/1/2 kodlayıp k-ortalamalara verme [süre kalırsa slaytı] [H10-sunum · s.19] | **Yönerge sessiz;** Adım 3'te kodlama gerekçesi ister [Yönerge · s.4]. Bölge sayısı Veri Profil Kartı'ndan okunmadan seçilemez → **grup kararı** |
| **Ç10 · Adım 9'un ders dayanağı** | Prompt talimatı: 9. adım için H10'daki Strava vakası tek ders dayanağıdır [P3 prompt · adım 4] | Kartlarda başka etik kuralları da var: adalet kısıtı, ayrımcılığı tahmin değil eylem yapar [H01-ders-notu · s.11–12]; COMPAS [H06-sunum · s.28]; vekil öznitelik, Amazon [H07-ders-notu · s.15]; AOL [H08-sunum · s.39–41] | **B yönünde:** Adım 9 "kimi mağdur edebilir?" [Yönerge · s.5] ve k Etik paragrafı "talebi düşük görünen bölgelere araç gönderilmezse ne olur?" [Yönerge · s.29] doğrudan H01'deki eylem kuralına dayanır. Defterde talimat korundu (1.5), ötekiler O13'te → **grup kararı** |
| **Ç11 · k seçiminde siluet** | "En yüksek ortalamayı veren k seçilir" [H10-sunum · s.22] | Pima'da siluet k = 2'yi gösterdi, k = 3 seçildi; son kararı kullanım verir [H10-sunum · s.24, s.28] | **B:** Adım 7 "küme sayısının gerekçesi (dirsek yöntemi, siluet vb.)" ister; siluet düşükse tekrar eden gruplar yazılır; zorlama segment yerine "bu veride ayrık segment yok" daha çok puan alır [Yönerge · s.5]. Kart içinde çözülmüş: s.22 aday üretir, karar s.24 ve s.28'de |
| **Ç12 · Büyük veride doğrulama düzeni** | Holdout "veri çok büyükse" [H09-sunum · s.5, s.37] | k-kat varsayılandır [H09-sunum · s.36–37] | **B:** Adım 6 "k-katlı çapraz doğrulama ve ROC eğrisi" ister [Yönerge · s.5], k verisi "çok büyük" olsa da [Yönerge · s.28]; katlar zaman sıralı (Ç1). ROC, Adım 5'in sınıflandırma modellerine uygulanır, k1 Çözüm'ün regresyon tablosuna değil [çıkarım: K5] |

## Grup kararı gereken çelişkiler: seçenekler

**Ç1 · k1'de çapraz doğrulama nasıl kurulacak?**

| Seçenek | Dayanak | Risk |
|---|---|---|
| (a) Tek zaman bölmesi (test = dönemin sonu); ayar ve Adım 6'daki k-katlı ÇD yalnız eğitim penceresinde, zaman sırasıyla kurulan katlarla (her katta geçmişte eğit, sonraki dilimde doğrula) | [H09-sunum · s.37, s.44; H03-ders-notu · s.35; Yönerge · s.5, s.29] | Kat sayısı ve pencere tipi notlarda yok; grup gerekçesini yazar. Tek ayda katlar kısa kalabilir; boyut Veri Profil Kartı'ndan okunur |
| (b) (a)'nın scikit-learn karşılığı TimeSeriesSplit; genişleyen pencere (expanding window) ya da kayan pencere (sliding window) [ders dışı] | genel bilgi | Ders dışı: grup sunumda pencere mantığını açıklamalı |
| (c) Şablonu aynen kullanmak: StratifiedKFold(shuffle=True), train_test_split(stratify=y) | [H09-sunum · s.56–57] | Sızıntı: gelecek geçmişe karışır [H09-sunum · s.37]; yönergede puan kaybettiren hata [Yönerge · s.8]. Kabul edilemez |

Önerim: (a). Kod gerekirse (b) ile uygulanır ve [ders dışı] notuyla açıklanır. Sızıntı alarmı: katların her birinde ölçekleyici, doldurucu ve sınıf eşikleri yalnız o katın eğitim dilimine fit edilir (S1, S10); gecikme ve hareketli ortalama yalnız t'den önceki saatleri görür (S7).

**Ç4 · Karşılaştırma tablosunda hangi tabanlar olacak?**

| Seçenek | Dayanak | Risk |
|---|---|---|
| (a) Yalnız "geçen saatin talebi" | [Yönerge · s.29] | H09 kontrol listesindeki "ortalamayı tahmin et" maddesi karşılanmaz [H09-sunum · s.57] |
| (b) "Geçen saatin talebi" + "ortalamayı tahmin et" | [Yönerge · s.29; H09-sunum · s.57; H01-ders-notu · s.14] | Tabloya bir satır eklenir. Sızıntı alarmı: ortalama yalnız eğitim penceresinden hesaplanır; test ortalaması kullanılırsa taban sızıntılı olur [S1] |

Önerim: (b). Maliyeti bir satır; iki tabanın da aynı test penceresinde ve aynı ölçütle (MAE/RMSE, hedef biriminde) raporlanması gerekir [Yönerge · s.12, s.29; H09-sunum · s.52].

**Ç6 · Sürekli hedef 5. adım için sınıfa nasıl çevrilecek?**

| Seçenek | Dayanak | Risk |
|---|---|---|
| (a) İkili sınıf: eğitim penceresinden belirlenen bir eşiğin üstü "yüksek talep" | eşik iş kararıdır, "hangi hata pahalı?" [H09-sunum · s.8, s.21]; sınırlar yalnız eğitimden [H03-ders-notu · s.27] | Eşik tüm veriden hesaplanırsa sızıntı (S10); sınıflar dengesiz çıkabilir, doğruluk tek başına yanıltır (O3) |
| (b) Üç ya da daha çok sınıf (eşit genişlik, eşit frekans ya da küme tabanlı ayrıklaştırma) | K4 [H03-ders-notu · s.26–27]; çok sınıflıda makro/mikro (K5) [H09-sunum · s.20] | Sınıf sayısı ve sınırlar ayrıca gerekçe ister; makro/mikro seçimi raporlanır |

Önerim yok; seçim iş gerekçesine (Adım 1'deki başarı ölçütü) bağlı. Hangisi seçilirse seçilsin: k1 Çözüm tablosu regresyonla kalır (Adım 5'in yerine regresyon sunmak yönergenin sınıflandırma şartını karşılamaz [Yönerge · s.4]); dönüşüm D-01'deki hedef tanımından sonra yapılır; hedef onay e-postasındaki tanımdan (bölge × saat başına biniş) ayrılırsa ders asistanına haber verilir [proje talimatı].

**Ç9 · Bölge kimliği nasıl kodlanacak?** Seçenekler kartlarda: one-hot (satır ≥ 10 × sütun koşuluyla) [H03-sunum · s.34]; "Diğer" kategorisi; kavram hiyerarşisiyle üst düzey sütun eklemek [H03-ders-notu · s.26, s.28]; hedef kodlama (yalnız eğitimde ya da her katta, S5) [H03-ders-notu · s.25]. Bölge sayısı ve satır sayısı Veri Profil Kartı'ndan gelmeden öneri yapılamaz.

**Ç10 · Adım 9'un dayanağı genişletilsin mi?** (a) Talimattaki gibi yalnız Strava ve k Etik paragrafı; (b) Strava + H01 adalet kısıtı (eylem) + uygun düşen COMPAS, Amazon, AOL dersleri. Önerim: (b), çünkü yönergenin k sorusu bir eylemi (araç göndermemek) soruyor ve buna en doğrudan cevap H01'deki kuraldır. Bu, prompt talimatını değiştirdiği için grup onayı gerekir.

---

# 3. Açık kalanlar

## A. Kalibrasyonda "Notlarda yok" denen kısımlar

| Soru | Notlarda olmayan | Kaynak |
|---|---|---|
| K2 · zaman sıralı bölme ve ÇD | Zaman sıralı ÇD için yöntem adı, pencere tipi, kat sayısı ve kod. H01–H03'te zaman sıralı ÇD hiç yok; H09 yalnız ilkeyi verir. Şablon (s.56–57) ile s.37 kuralının öncelik ilişkisi notta yazılı değil | H03 ve H09 kalibrasyon 2 cevapları |
| K3 · eksik kılıkları | Bölge × zaman agregasyonunda "hiç kayıt yok" ile "değer sıfır" ayrımı. En yakın dayanak genel ilke: fark veride değil alan bilgisinde yazar [H03-ders-notu · s.37] | H03 kalibrasyon 3 |
| K5 · ölçüt | Kesinlik ve F1 için makro/mikro hesabı (notlar yalnız duyarlılık üzerinden gösterir); çok sınıflı ROC çizimi; MAPE'ye özgü uyarı (notta yalnız formül ve %11,1 örneği) | H09 kalibrasyon 5 |
| K6b · sayısal hedef | KNeighborsRegressor adı, ağırlıklı kNN regresyon formülü, kNN'in aralık dışı davranışı; doğrusal regresyon derste ayrıntılı işlenmez [H07-sunum · s.11]; "ekstrapolasyon" terimi kaynakta yok | H07–H08 kalibrasyon 6b |
| K8 · küp ↔ birliktelik | Seçim için sayısal ölçüt | H04–H05 kalibrasyon 8 |
| 9 ve 11 numaralı sorular | H11 ve H13 notu olmadığı için cevap yok | Prompt, adım 5 |

## B. [doğrulanamadı] (proje bağlamı hariç)

- H06: α = 0,004 için "test %93,0" değeri sunumda var, defterde yok [H06-sunum · s.22; H06-defter · s.8] (Ek-H06).
- Sızıntı başlığı "kümeleme etiketlerinin kullanımı" (prompt, kurallar): kartlarda dayanağı yok. H10 doğrulamasında ilgili satır BULUNAMADI diye karttan çıkarılmış; S8'in ikinci cümlesi S1'e dayanan [çıkarım]dır.
- Proje bağlamındaki [doğrulanamadı] etiketleri kural gereği burada değil, Ek-P tablosunda. Kısaca: yönerge ekiyle beşi doğrulandı; TLC sütun türleri ve iniş zamanı/ücret (Veri Profil Kartı) ile D-17 (Karar Günlüğü) açık.

## C. [ders dışı]

- Kartlarda [ders dışı] etiketli içerik yok.
- Bu defterde yalnız Bölüm 2'deki Ç1 seçeneklerinde: TimeSeriesSplit, genişleyen pencere ve kayan pencere. Grup kullanırsa sunumda açıklaması gerekir.

## D. Çözülemeyen çelişkiler

- Grup kararı bekleyenler: Ç1 (kat düzeni), Ç4 (taban sayısı), Ç6 (sınıfa dönüşüm), Ç9 (bölge kodlaması), Ç10 (Adım 9 dayanağı). Seçenekler Bölüm 2'de.
- Kartta olmayan, H06–H08 doğrulama dosyasında [ÇELİŞKİ] diye işaretli: H07 ders notu "200 derin ağacın oylaması %100 / %90,7" der [H07-ders-notu · s.12], sunum aynı deneyi "rastgele orman · 200 derin ağaç" diye adlandırır [H07-sunum · s.23]. H07-defter yüklenmediği için çözülemiyor. Deftere kural olarak girmedi.

## E. Kart sürüm denetimi: prompt kartları ↔ proje dosyaları

| Hafta | Proje dosyası | Sonuç |
|---|---|---|
| H01–H02 | dogrulama/H01-H02_kart-dogrulama_v1 (Bölüm 5) | Aynı; yalnız başlık biçimi farklı |
| H03 | dogrulama/H03_kart-dogrulama_v1 (Bölüm 6) | Aynı içerik; dosyada kalibrasyon atıfları kısaltılmış ([s.35] ↔ [H03-ders-notu · s.35]) |
| H04–H05 | kartlar/H04-H05_hafta-kartlari_v1 | Prompt sürümü genişletilmiş: ROLAP'ta 240 küboid ve veri yeri, Power BI Import/DirectQuery, Tarih boyutu, Tane C ve filtre hatası, veri gölü, çok boyutlu kural, güven ↔ lift sıralama karşılaştırması, öznel ilginçlik, K8 atıflarına H04-sunum s.48 ve H05 s.31. Çelişki yok; prompt sürümü esas alındı |
| H06–H08 | dogrulama/H06-H08_kart-dogrulama_v1 (Bölüm 12) | Aynı içerik; dosyada atıflar kısaltılmış |
| H09 | kartlar/H09_hafta-karti_v1 | Prompt sürümü genişletilmiş: AUC < 0,5 ve kesişen eğriler, yanlılık–varyans çareleri, dengesiz veride dört yol ve SMOTE, kesinliğin yaygınlığa bağlılığı, ölçütün vekilliği, dengeli doğruluk 0,50, eşik tarama, kalibrasyon 2'de s.40 örnekleri. Çelişki yok. Dosyanın öz denetimindeki üç gerilim (proje listesi, taban, 5. adım) Ç1, Ç4 ve Ç6'ya karşılık gelir |
| H10 | dogrulama/H10_kart-dogrulama_v1 (Bölüm 5) | Birebir aynı |

Eksik hafta yok: H01–H10'un hepsi promptta. H11–H13 için kart yok (beklenen). Kaynak eksikleri kartların kendi notlarında: H06-ders-notu ve H06-detay, H07-defter, H08-ders-notu ve defteri, H09 ders notu, H10-detay yüklenmemiş.

**Doğrulama dosyalarında olup kartlarda olmayan, deftere eklenmeyen içerik** (talimat gereği eklenmedi; grup isterse v2'ye girer):

- **H01–H02:** dairesel veride 350° ile 10° arası 20°'dir [H02-detay · s.2]; saatte 23 → 0 geçişine uygulanması [çıkarım].
- **H03:** ilişkili sütunlarda Elastic Net Lasso'dan iyi yönetir [H03-ders-notu · s.32]; kayma teşhisi: skoru zaman içinde izle, önce iyi sonra düştüyse kaymadır [H03-ders-notu · s.40; H03-sunum · s.59]; zaman sıralı ÇD için iki seçenek (B1) Ç1'deki (a) ve (b) ile aynı.
- **H06–H08:** 30 bootstrap ağacı test noktalarının %16,7'sinde anlaşamadı [H07-ders-notu · s.12; H07-sunum · s.24]; eğitim–doğrulama farkıyla teşhis [H07-sunum · s.24] (eşdeğeri H09'da var, O14); orman kazancı ilk birkaç düzine ağaçtan sonra durur [H07-ders-notu · s.14]; ormanda ağaçlar genellikle budanmadan büyütülür [H07-detay · s.4]; class_weight ve ccp_alpha ağaçta ve ormanda aynı adla [H07-sunum · s.34]; k = 1'de eğitim doğruluğu %100, küçük k varyans, büyük k yanlılık [H08-sunum · s.27]; ayrıklaştırmada kutu sınırı sonucu değiştirir (130 ile 190 aynı kutuya düşer) [H08-sunum · s.18], Ç6 kararı için önemli; "bölme için en az 4 kayıt" [H07-ders-notu · s.6] ve sınıf ağırlığının hesaplandığı küme [doğrulanamadı]; α = 0,060 için test %91,2 [doğrulanamadı]; elle hesaplanan α dizisi ile scikit-learn dizisinin ölçek farkı [H07-ders-notu · s.9].
- **H04–H05:** dosyanın "400 kelime sınırı yüzünden karta girmeyen" listesi: hazırlama alanı, T adımı = H03, göl-evi, Walmart vakası ve seçim yanlılığı, CUBE/ROLLUP, buzdağı küpü, SCD Tip 0–7 [H04-ders-notu · s.9, s.21–25; H04-detay · s.4–5, s.7]; leverage, conviction ve kosinüs formülleri, güven budaması, FP-ağacı, Target vakası, kampanya dönemlerini ayırma [H05-tum-materyal · s.11, s.17, s.19–20, s.25, s.67].
- **H09:** dosyanın 5b listesi: .632 bootstrap, Landis–Koch ölçeği, ROC ↔ PR farkı ve AP'nin rastgele değeri, model farkının istatistiksel testi (BSM 479), Netflix vakasının üç dersi, ısınma ve elle örnekler [H09-sunum · s.2–55].
- **H10:** doğrulamanın atlanan kuralları (A1–A6) kartta mevcut; yalnız küme etiketi satırı çıkarılmış (B'de).

---

# Ek: kart dışı ayrıntılar (Bölüm 1'in eki)

Ana gövdeye sığmayan, kartlarda bulunan ayrıntılar (tanım, örnek, sayı, formül). Yeni kural yoktur; kurallar Bölüm 1'dedir. Atıf düzeni 1.0'daki gibidir: dosya adsız [s.N], alt başlıktaki ana dosyaya aittir.

## Ek-H01 · H01-ders-notu
- Veri: bağlamı olmayan ham işaret [s.3]. Enformasyon: "ne, ne zaman, kim, nerede" eklenmiş veri [s.4]. Bilgi: tek kayıtta görünmeyen, binlerce kaydın birlikte incelenmesiyle ortaya çıkan ilişki [s.4]. Karar: bilginin eyleme dönüşmesi; adımı algoritma değil insan atar, sorumluluğu insan taşır [s.4].
- Veri madenciliği: büyük veri yığınlarından önceden bilinmeyen, geçerli ve işe yarar örüntülerin keşfi [s.5].
- VTBK (KDD) beş adımı: seçim, ön işleme, dönüştürme, veri madenciliği, yorumlama/değerlendirme [s.5, s.9]. CRISP-DM altı aşaması: iş anlayışı, veri anlayışı, veri hazırlama, modelleme, değerlendirme, yayılım; aşamalar arası çift yönlü oklar [s.9–10, s.18]. SEMMA: SAS Enterprise Miner'ın 5 adımlı akışı; iş anlayışı ve yayılım içermez [s.16–17].
- Kestirimci (predictive): hedef sütun (target/label) var; tanımlayıcı (descriptive): yok [s.8]. İş sorusu yön verir; hipotez iddiadır [s.7].
- Karşılaştırma tabanı (baseline): hiç model kurmasaydık elde edeceğimiz sonuç [s.14, s.25, s.28]. Çoklu karşılaştırma problemi (multiple comparisons problem): çok hipotez denendiğinde tesadüfi "anlamlı" sonuç çıkması [s.19–20, s.28].
- Yöntem ayrıntıları: sınıflandırma kesikli hedef, regresyon sürekli hedef, ikisi de etiketli veri ister [s.8, s.24]; kümelemede doğruluk ölçütü yoktur [s.8]; birliktelik "X alanlar Y de alır", destek ve lift birlikte istenir [s.8, s.15–16]; anomali etiketsiz sapma bulmadır [s.8, s.24]; özetleme: özet istatistik, çapraz tablo, OLAP küpü, görselleştirme, keşifçi veri analizi, yönetim panosu [s.9]; A/B testi nedensel müdahale ölçümüdür, deney tasarımıdır [s.19, s.28].
- Kısıt örneği: kapasite "olasılık değil sıralama" ister [s.10]. Örnekleme kararında yazılacaklar: neden örneklendi, hangi sınıf korundu, sonuç tüm veride doğrulandı mı [s.17; H01-detay · s.7]. Başka dönemde sınama sorusu: "aynı desen gelecek ayın verisinde de var mı?" [s.21, s.25]. Adalet kısıtında eylem cezalandırıcı değil yardımcı olur [s.11–12].
- Dengesiz sınıf örnekleri: "kimse ayrılmaz" %88, "hiçbiri hasta değil" %98 [s.14, s.22].
- P(en az bir sahte bulgu) = 1 − 0,95ⁿ (eşik %5; n = 20 ⇒ %64,2, n = 100 ⇒ %99,4) [s.20]. C(k,2) = k(k−1)/2 (C(500,2) = 124.750); Bonferroni eşiği %5 ÷ n [s.21].
- lift: 1 bağımsız/rastgele, < 1 itici; destek(X,Y) = birlikte fiş ÷ toplam fiş [s.14–15].
- %70–80: zamanın KDD'nin ilk üç adımında (seçim, ön işleme, dönüştürme) geçen payı; kesin ölçüm değil, deneyim aktarımı [s.9].

## Ek-H02 · H02-ders-notu
- Kayıt (record/instance) = satır, öznitelik (attribute/feature) = sütun, boyut = öznitelik sayısı [s.4]. Veri sözlüğünün dört sorusu: ne ölçüyor, birimi, ölçek türü, eksik işareti [s.4].
- Ölçek işlemleri: nominal (=, ≠), sıralı (<, >; eşit aralık yok), aralık (+, −; sıfır keyfî), oran (×, ÷; sıfır gerçek yokluk) [s.4–7]. Tür, ölçülen şeyin değil ölçeğin özelliğidir [s.5–6].
- Üç dik eksen: biçim (yapılandırılmış/yarı/yapılandırılmamış), veri kümesi türü (kayıt/işlem/sıralı/graf/metin), veri yapısı (bellekte tutuluş; ders konusu değil) [s.9–10].
- İkili öznitelik: simetrikte iki cevap eşit bilgili, asimetrikte "ikisi de hayır" bilgi taşımaz [s.11].
- Dayanıklı ölçü (robust statistic): ör. medyan [s.14, s.27]; ÇAA (IQR) uçlara bakmadığı için tek aykırıdan etkilenmez [s.15]. Metrik: negatif olmama, kendine sıfır, simetri, üçgen eşitsizliği [s.17]. Gizli değişken (confounding variable): iki değişkene birlikte sebep olan üçüncü değişken [s.21].
- Uzaklıklar: Öklid (L2), Manhattan (L1, aykırıya daha dayanıklı), Minkowski (Lp; p < 1 metrik değil), Chebyshev (L∞); normalize ederek kullan [s.17, s.20; H02-detay · s.3]. Kosinüs: metin/seyrek/yüksek boyut, uzunluktan bağımsız, uzaklık 1 − kosinüs [s.19–20]. SMC simetrik ikili, Jaccard asimetrik ikili, Hamming eşit uzunluklu diziler; Gower karışık tipli veri [s.20].
- Min-maks (0–1, aykırıya duyarlı) ve z-skoru (aykırıya daha dayanıklı) [s.19; H02-detay · s.4].
- Korelasyon: Pearson doğrusal, Spearman monoton/sıralı/aykırılı, Kendall tau küçük örneklem ve çok eşit değer [H02-detay · s.5; s.21].
- Görsel seçimi: histogram/kutu (1 sayısal), saçılım (2 sayısal), çubuk (kategorik; pastaya tercih et), çizgi (zaman + sayısal) [s.21–22]; ısı haritası "hangi kombinasyon yoğun?" [s.21].
- Nominal sayı kodları (posta kodu, il kodu, numara/kod sütunları) dtype=str ile okunur, one-hot kodlanır [s.22–23; H02-detay · s.5] (→ Ç9).
- Sıralıda eşit aralık varsayımı yazılamıyorsa medyan/frekans ver; karar ağacı mesafe kullanmaz, etkilenmez [s.7–8].
- Her sütuna bak: Anscombe dörtlüsü, Datasaurus Dozen [s.16; H02-detay · s.4–5]. Mekanizma kuralının vakası Google Grip Eğilimleri; proje değerlendirmesinde aranır [s.25].
- Eksik işaret örnekleri: –, .., boş, 0, −1 [s.4; H02-detay · s.5]. describe() ve Power BI etiket sütununu sayı gibi özetler [H02-detay · s.3; s.23]. Sağa çarpıklık işareti: ortalama > medyan [s.14–15].
- Uyarı ayrıntısı: büyük veri kibri ile birlikte algoritma dinamiklerini görmemek [s.24–25].
- ÇAA = Q3 − Q1; aday sınırları Q1 − 1,5·ÇAA ve Q3 + 1,5·ÇAA (1,5 uzlaşıdır, 3 kullanan da var) [s.15]. s² = Σ(x − x̄)² / (n − 1) [s.15]. Min-maks (x − min)/(maks − min); z-skoru (x − x̄)/s [s.19]. SMC = (a + d)/(a + b + c + d); Jaccard = a/(a + b + c); Hamming = b + c [s.20]. NPS = destekleyici % − kötüleyen % (−100…+100 puan, yüzde değil) [s.27].

## Ek-H03 · H03-ders-notu
- GIGO: modelin tavanını veri belirler, algoritma değil [s.3]. Dört iş: temizleme, entegrasyon (şema eşleme, varlık çözümleme, mükerrer kayıt, artıklık), dönüştürme, indirgeme [s.4, s.18].
- MCAR hiçbir şeye bağlı değil; MAR gördüğünüz başka bir sütuna bağlı (koşullu rastgele); MNAR eksik değerin kendisine bağlı [s.6].
- Gürültü: ölçümdeki rastgele hata; aykırı değer: diğerlerinden çok uzakta duran gerçek gözlem [s.14]. Öznitelik seçimi (feature selection) mevcut sütunlardan altküme, çıkarımı (feature extraction) yeni bileşen [s.29]. Kavram kayması vakası Zillow Offers; sızıntı vakası değildir [s.39–40].
- Doldurma ayrıntısı: ortalama simetrikte, medyan çarpık ya da aykırılıda, mod kategorikte; eksiklik göstergesi ya da "Bilinmiyor" kategorisi eksiklik bilgiyse [s.6, s.8–13].
- Gürültüde binleme (ortalama/medyan/sınırlar); |z| > 3 kuralında aykırı değer kendi z'sini düşürür [s.14–17; H03-sunum · s.20].
- Ölçekleme ayrıntısı: z-skoru yaygın varsayılandır; ondalık ölçekleme de var; gradyan artırmada da ölçekleme gerekmez [s.19–22, s.32].
- Log: sağa çarpıklık, mertebe farkı ya da çarpımsal ilişkide; sıfır ve negatifte tanımsız, pratik çözüm log(x+1); bedeli yorumlanabilirlik [s.22–24].
- İndirgeme: filtre → gömülü (Lasso L1, ağaç önemi; Ridge seçim yapmaz) → sarmalayıcı (GA, iç içe çapraz doğrulamayla); PCA önce standartlaştırılır, hedefe bakmaz, yorumlanamaz [s.28–34; H03-detay · s.7]. Kavram hiyerarşisi örnekleri: ilçe → il → bölge; gün → ay → çeyrek [s.28].
- Eksikte beş adım: fiziksel mümkünlük → mekanizma → bilgi/gösterge → oran + mekanizma + satır sayısına göre karar → yaz [s.13–14].
- n − 1 için ddof=1; ölçeklemede fark etmez [s.16–17]. Kirlilik ölçümünde rapora girenler: eksik oranı, aykırı sayısı, mükerrer satır sayısı [H03-sunum · s.4]. Yüksek korelasyonda önce saçılım grafiğine bakılır [s.19].
- Uyarı ayrıntıları: rastgele veride tüm veride öznitelik seçimi %81 sahte doğruluk üretir [s.34–36]; mükerrer kayıt o kaydı modele iki kez öğretir [s.18].
- Eksik eşikleri (uzlaşı, kanun değil): < %5 sil (MCAR), %5–30 doldur, > %50–60 sütunu sil; 0,95¹⁰ ≈ 0,60 [s.8, s.13]. s(n−1)/s(n) = √(n/(n−1)) [s.15–16].
- Robust (x − medyan)/ÇAA; ondalık x/10ʲ (|maks/10ʲ| < 1 olacak en küçük j) [s.20].
- Lasso min Σ(y − ŷ)² + λΣ|βᵢ| (scikit-learn α = λ/(2n)); Ridge + λΣβᵢ² [s.30–31]. GA uygunluk = başarı − ceza × (seçilen sütun sayısı) [s.33]. Entropi = −p·log₂p − (1−p)·log₂(1−p) [H03-detay · s.5].

## Ek-H04 · H04-ders-notu
- OLTP: günlük işi yürüten normalize (3NF) sistem; OLAP: karara yardım eden, geçmişi silmeyen denormalize sistem [s.5–6]. Veri ambarı: konu odaklı, bütünleşik, zamana bağlı, değişmez; zamana bağlı ≠ gerçek zamanlı [s.7].
- Olgu tablosu (fact): olay ve toplanabilir ölçüler; boyut tablosu (dimension): olayın bağlamı [s.11–12]. Küp (data cube): yıldız şeması üstünde bir bakış; boyut eksen, ölçü hücre; küboid (cuboid) küpün bir özet tablosu [s.18, s.20].
- ELT ham veriyi saklar, kural değişince geçmişi yeniden üretir; ham veriyi saklama hakkı yoksa (KVKK) ETL zorunlu olabilir [s.9–10].
- SCD: Tip 2 varsayılan (yeni satır + geçerlilik tarihleri), Tip 1 düzeltmede, Tip 3 tek adımlık hafıza; Tip 2 tabloyu büyütür [s.10–11]; ambarda güncelleme yok, yeni satır var [s.8, s.11].
- Yıldız normalde; kar tanesi boyut çok büyükse ya da hiyerarşi sık değişiyorsa; takımyıldız birden çok olgu uyumlu boyut (conformed dimension) paylaşırsa [s.15–16]. "Ambarda hep yıldız" diye ezberlenmez [s.17].
- Slice tek boyutta, dice birden çok boyutta seçimdir; roll-up, drill-down, slice, dice, pivot yeni veri üretmez; drill-across aynı boyutları paylaşan başka olguya geçer [s.18–20].
- ROLAP/MOLAP/HOLAP: 2ⁿ problemine yanıt olarak küboidlerin (hiyerarşili örnekte 240) hiçbirini/hepsini/bir kısmını önceden hesaplar; veri ilişkisel tablolarda/özel küp dosyasında/karma yapıda durur [s.20–21]. Power BI Import modu MOLAP'a (VertiPaq, sütun tabanlı), DirectQuery ROLAP'a yakındır; tek ölçü (measure) her boyutta otomatik hesaplanır [s.21–23; H04-detay · s.5].
- Tarih boyutu gerekçesi: tatil/sezon hesapla çıkmaz; olgudan Tarih'e iki yol varsa (giriş/çıkış) Power BI yalnızca birini etkin tutar [s.23; H04-sunum · s.44].
- Uyarı ayrıntıları: gerçek değişiklikte Tip 1 geçmiş raporu sessizce değiştirir [s.11]; karışık tanede SUM iki kat çıkar, hata vermez [s.13]; Tane C hızlıdır ama alt düzeyi kaybeder; iptal filtresini unutmak ya da > yerine >= yazmak sayımı sessizce bozar [s.12; H04-sunum · s.20]; uyumlu boyutsuz iki farklı "Q1" yan yana konmaz [s.16]; kataloglama ve sahiplik yoksa veri gölü (schema-on-read) veri bataklığına döner, tek doğru kaynak (single source of truth) gerekir [s.9, s.21–22].
- n boyut → 2ⁿ küboid; hiyerarşide boyut başına düzey + 1 seçenek (5 × 4 × 4 × 3 = 240) [s.20].
- Kar tanesi ölçümü (2 milyon satırlık olgu, 500 satırlık otel boyutu): 69 KB (olgunun %0,22'si) kazanç, 2,1 kat yavaş sorgu; hesap ölçeğe göre değişir [s.16–17].

## Ek-H05 · H05-tum-materyal
- Haftanın ilkesi: destek ve güven yetmez, lift'e bakılır [s.4]. İşlem (transaction) = sepet, öğe (item) = ürün, öğe kümesi (itemset); adet değil var/yok [s.6–7].
- X → Y: ortak öğesiz öncül (antecedent) ve sonuç (consequent); müdahale sınandıktan sonra gerekçelendirilir [s.5, s.7]. Anti-monotonluk: seyreğin her üst kümesi seyrektir [s.12–13].
- Kapalı küme (closed frequent itemset): hiçbir üst kümesi aynı sayıda değil; maksimal küme (maximal frequent itemset): hiçbir üst kümesi sık değil [s.21]. Null işlem: Kulczynski ve kosinüs etkilenmez (null-invariant), lift ve leverage etkilenir [s.12].
- Apriori anlaşılır, elle izlenebilir, çok aday üretir; en uzun sık küme k öğeliyse k tarama [s.16, s.19, s.21]. FP-Growth büyük, yoğun veride; aday yok, iki tarama, ağaç belleğe sığmalı. ECLAT dikey liste kesişimi, listeler belleğe sığmalı. Üçü aynı sık kümeleri bulur [s.19–21].
- Çok düzeyli kural: alt düzeyde düşük destek eşiği (reduced support); alt düzey kural ancak üst düzeyden beklenenden farklıysa ilginç [s.22]. Çok boyutlu kural (ör. yaş ∧ meslek → ürün): ayrıklaştırma kararı kuralları değiştirir [s.22–23]. Sayısal öznitelikte sınır birlikteliği bölebilir, dinamik aralıkta aşırı uyma riski [s.22–23]. Sıralı örüntüde destek müşteri dizisinden [s.23].
- Baskın öğeler güvene göre sıralanan listeyi doldurur [s.18, s.24, s.58–59, s.67]. Nesnel olarak güçlü kural bile işe yaramayabilir; öznel ilginçlik beklenmedik ve uygulanabilir olmayı gerektirir [s.23, s.26, s.51]. Eşik değişince kural sayısına bakılır [s.26].
- Örnekler: Peynir → Ekmek %80 güven, lift 0,91 [s.9–10, s.24]; null işlemlerle lift 0,91 → 11,43 [s.11–12].
- destek(X → Y) = destek(X ∪ Y); güven = destek(X ∪ Y) / destek(X); lift = güven / destek(Y) [s.8–9]. Lift > 1 gerçek birliktelik, = 1 bağımsız, < 1 zarar; güven yön bilir [s.10]. Kulczynski = ½(P(Y|X) + P(X|Y)) [s.11].
- d öğe → 2ᵈ − 1 boş olmayan öğe kümesi, 3ᵈ − 2ᵈ⁺¹ + 1 olası kural; k öğeli kümeden 2ᵏ − 2 kural [s.12, s.16]. İki eşiği geçen kural güçlü kuraldır (strong rule) [s.8–9].

## Ek-H06 · H06-sunum
- Denetimli öğrenme (supervised): hedef sütunu (etiket, label) bilinen kayıtlardan öğrenme; fark algoritmada değil hedefin türündedir [s.2].
- Gini: geri koyarak çekilen iki kaydın farklı sınıftan çıkma olasılığı; saf düğümde 0, en büyük 1 − 1/k [s.7]. Entropi bit cinsindendir; kazanç oranı çok dallı özniteliği cezalandırır [s.14, s.16]. Ufuk etkisinin örneği XOR [s.20–22]. Occam ayrıca [H06-defter · s.1].
- CART: Gini, her düğümde ikili bölme [s.6, s.22]. One-hot sonrası ağaç değişmez [s.29; H06-defter · s.3–4]. ID3 bilgi kazancı ve çoklu bölme; C4.5 kazanç oranı, sayısal eşik, eksik değerde kesirli kayıt, sadeleşen kuralları sıralar ve varsayılan sınıf ekler [s.6, s.16, s.23, s.26].
- Ön budama: max_depth, min_samples_split, min_samples_leaf, min_impurity_decrease. Son budama: hata azaltma, maliyet-karmaşıklık [s.20, s.22].
- Kazanç oranı kimlik sütunu yanlılığını azaltır, yok etmez [s.16]. En iyi eşik sınıfın değiştiği yerdedir [s.11]. Çapraz sınır örneği: Kilo − Boy [s.24].
- Teste göre α = 0,004 (test %93,0) seçilirdi, doğrulama 0,009 (defterde 0.0087) seçti [s.22; H06-defter · s.8]; %93,0 defterde yok [doğrulanamadı].
- Sınırsız ağaç eğitim %100, doğrulama %81,0; en iyi derinlik 2 (%84,6) [s.19, s.30; H06-defter · s.6–7]. Kararsızlık örneği: 13. müşteri kökü değiştirir [s.25; H06-defter · s.7].
- Gini = 1 − Σpᵢ²; Gini(bölme) = (n_sol/n)·Gini(sol) + (n_sağ/n)·Gini(sağ); azalma = Gini(ebeveyn) − Gini(bölme) [s.7–8]. Entropi = −Σ pᵢ·log₂pᵢ; Bilgi kazancı(A) = Entropi(ebeveyn) − Σ(nᵥ/n)·Entropi(v) [s.14]. Bölme bilgisi(A) = −Σ(nᵥ/n)·log₂(nᵥ/n); Kazanç oranı = Bilgi kazancı ÷ Bölme bilgisi [s.16]. α büyüdükçe küçük ağaç kazanır [s.22].

## Ek-H07 · H07-ders-notu
- CART kategori ya da sayı tahmin eder [s.3–4]. En zayıf halka: yaprak başına en az hata önleyen dal, önce kesilir [s.7–8]. MDI: kayıt payıyla tartılı Gini/SSE azalması, 1'e ölçekli [s.11; H07-detay · s.5]. Yanlılık sistematik kayma, varyans veriye göre değişkenliktir [s.12, s.17]. OOB payı %36,8 [s.13].
- DecisionTreeRegressor basamaklıdır, eğitim aralığının dışına çıkamaz [s.4, s.7]. M5: yaprakta doğrusal model [s.7; H07-sunum · s.11]; az kayıtlı yaprakta aşırı öğrenme [H07-detay · s.3].
- Maliyet-karmaşıklık: α ve ağaç dizisi, seçim çapraz doğrulamayla [s.8–9]. class_weight='balanced' azınlık sınıfını Gini'de görünür kılar [s.10].
- Orman derin ağaçlarla varyansı, düğüm alt kümesiyle ρ'yu düşürür; yorumlanamaz [s.13–14; H07-detay · s.3–4]. Boosting: sığ ağaçlar sırayla, yanlılık düşer, aşırı öğrenmeye ormandan açık [s.14; H07-detay · s.5]. Permütasyon önemi [ek okuma]: doğrulama/OOB'de karıştırma; ilişkili öznitelikte önemi düşük gösterebilir [H07-detay · s.5–6].
- Örnekler: ikiz öznitelik önemi bölüşür (0,673 → 0,366; ikiz 0,379) [s.11]; balanced ile doğruluk %95,8 → %88,3, maliyet 722 → 257 [s.10].
- Bölme SSE'si = SSE(sol) + SSE(sağ), ağırlıksız [s.4–5]. α(düğüm) = (yaprak yapınca hata − alt ağaç hatası) ÷ (alt ağaçtaki yaprak − 1); elle hata = yanlış sınıflanan kayıt; scikit-learn Gini kullanır [s.7–9]. balanced ağırlık = n ÷ (2 × sınıftaki kayıt) (iki sınıflı örnek) [s.10].
- (1 − 1/n)ⁿ ≈ 0,368 → ağaç başına %63,2 [s.13]. [ek okuma] Alt küme sınıflandırmada √p, regresyonda p/3; scikit-learn varsayılanı bütün öznitelikler [H07-detay · s.4]. [ek okuma] E[(y − f̂)²] = Yanlılık² + Varyans + σ²; Var(ortalama) = ρσ² + (1 − ρ)σ²/B [H07-detay · s.3].

## Ek-H08 · H08-sunum
- Laplace düzeltmesi: her sayıma 1 (genel α); α = 1 ya da doğrulamayla [s.15]. Boyut laneti: en uzak/en yakın oranı 1'e yaklaşır [s.29].
- GaussianNB normal dağılım varsayar [s.18]. Bayes ağları kavram düzeyinde [s.21]. kNN'de tahmin başına n uzaklık [s.30]; KD-ağacı ≈20 boyut altında hızlı [s.30].
- [ek okuma] Bernoulli/Multinomial NB, TAN [H08-detay · s.3]; karışık türde one-hot ya da Gower [H08-detay · s.5]; top ağacı, LSH, HNSW [H08-detay · s.6]; AQ, CN2 [H08-detay · s.6].
- Ardışık kapsama: bul, çıkar, tekrarla, varsayılan sınıf [s.35]. RIPPER: 2/3 büyütme, 1/3 budama, azınlık sınıfından başla [s.36]; scikit-learn'de yok [H08-detay · s.7].
- Örnekler ve ayrıntılar: düzeltmesiz NB %100 emin "Diyabetli" der, gerçek etiket diyabetsiz [s.13–14, s.37]; NB olasılıkları abartılıdır [s.20; H08-detay · s.4]; ağırlıklı oy ölçeksizliği çözmez [s.23–24, s.28; H08-detay · s.4]; "adları sildik" vakalarına Massachusetts ve Netflix [H08-detay · s.8].
- P(c|X) = P(X|c)·P(c)/P(X); puan(c) = P(c)·ΠP(aᵢ|c); log puan(c) = log P(c) + Σ log P(aᵢ|c) [s.4, s.9, s.19]. Laplace: (sayım + 1)/(sayım(sınıf) + k), k = özniteliğin değer sayısı [s.15]. Gauss: f(x|c) = 1/(σ√(2π))·exp(−(x − μ)²/(2σ²)) [s.18].
- Öklid [s.22]; x′ = (x − min)/(maks − min) [s.24]. Kapsama = koşulu sağlayan/toplam; doğruluk = sağlayıp doğru/sağlayan [s.32].
- [ek okuma] Kare uzaklıkta std/ortalama ∝ 1/√d [H08-detay · s.5]; Bayes hatası ≤ 1-NN ≤ 2 × Bayes (n → ∞, iki sınıf; Cover–Hart) [H08-detay · s.4]; RIPPER (p − n)/(p + n), p/n kapsanan pozitif/negatif [H08-detay · s.6].

## Ek-H09 · H09-sunum
- Karışıklık matrisi hücreleri DP·YN·YP·DN (TP·FN·FP·TN) [s.7, s.58]. ROC dikeyde duyarlılık, yatayda YP oranı; iki eğri kesişiyorsa önemli bölgeye bakılır; AUC < 0,5 genellikle etiket hatasının işaretidir [s.22, s.24, s.27, s.58].
- Yanlılık çareleri: daha esnek model, daha çok öznitelik, daha derin ağaç, daha küçük k, boosting. Varyans çareleri: budama, daha büyük k, daha çok veri, orman [s.46, s.48].
- Holdout "tek zar"dır [s.5, s.37]. k-kat (5/10) varsayılandır, ortalama ± standart sapma verir; tabakalı sınıflandırmada her zaman (dengesizde şart); LOO çok küçük veride; tekrarlı küçük farklarda [s.36–37]. İç içe ÇD veri azsa: iç döngü seçer, dış döngü ölçer [s.44].
- PR eğrisi: yatay duyarlılık, dikey kesinlik; özeti AP [s.29]. Kazanç ve lift: sınırlı kaynakla listenin en üst %x'i seçilecekse; Lift = P(pozitif | listenin başı) / P(pozitif) [s.31–32].
- Şablonun tamamı: train_test_split(…, test_size=0.3, stratify=y, random_state=42); StratifiedKFold(5, shuffle=True, random_state=0) [s.56].
- Yeniden örnekleme türleri alt/üst örnekleme ve SMOTE; SMOTE %1–5 dengesizlikte işe yarar [s.49–50]. Yaygınlık değişince kesinlik değişir [s.13, s.58]. Fark katlar arası standart sapma içindeyse istatistiksel test gerekir [s.51].
- Doğruluk (DP+DN)/hepsi; duyarlılık (recall) DP/(DP+YN); seçicilik DN/(DN+YP); kesinlik (precision) DP/(DP+YP); F1 = 2DP/(2DP+YP+YN) [s.9–10]. Fβ: β = 2 kaçırmak, β = 0,5 yanlış alarm pahalıysa [s.11].
- Dengeli doğruluk (duyarlılık+seçicilik)/2; κ = (pₒ−pₑ)/(1−pₑ); hiçbir şey bilmeyen modelde κ = MCC = 0 (dengeli doğruluk 0,50) [s.16].
- Eşik: 0,5 gelenektir; YN maliyeti YP'nin c katıysa eşik ≈ 1/(1+c); puanlar kalibre değilse eşik doğrulama verisinde taranır [s.21, s.28].
- MAE = Σ|hata|/n; RMSE = √MSE, büyük hatayı daha çok cezalandırır; MAPE = Σ(|hata|/gerçek)/n × %100; R² = 1 − Σhata²/Σ(gerçek−ortalama)² [s.52].

## Ek-H10 · H10-sunum
- Yakınlığın ölçüsü SSE'dir; yakınlık ile ayrım çekişir: k arttıkça kümeler hep sıkılaşır, her nokta kendi kümesiyse SSE = 0 olur ama hiçbir şey öğrenilmez [s.5]. Beş aile: bölümlemeli, hiyerarşik, yoğunluk, ızgara, model [s.6].
- k-ortalamalar (k-means): büyük veride ilk tercih (maliyet n ile doğrusal) [s.15]; başlat → ata (en yakın merkez, Öklid d²) → güncelle (ortalama) → kimse küme değiştirmeyince dur [s.7]. Uzun kümelerde, farklı büyüklükte gruplarda, aykırı değerde, kategorik ve ölçeklenmemiş veride bozulur [s.16–17].
- k-means++: sonraki merkez d² ile orantılı olasılıkla; n_init'te en küçük SSE tutulur [s.13–14]. k-medoids (PAM): merkez gerçek kayıt, aykırıya dayanıklı, her uzaklıkla çalışır, yavaş [s.18].
- [süre kalırsa slaytı] k-modes (uyuşmazlık, mod); k-prototypes (kareli Öklid + γ ağırlıklı uyuşmazlık; γ bir karardır); bulanık c-ortalamalar (ağırlıklı ortalama, m): kategorik/karışık/sınırda veri için [s.19–20].
- Ölçekleme seçenekleri min-maks ya da z-skoru [s.17]. Dirsek "kaba ayrım nerede?", siluet "en iyi ayrılmış gruplar hangileri?" diye sorar [s.23]. Tek yığında "doğru k" yoktur [s.24]. Kararlılık testinde tekrar eden profile güvenilir [s.25, s.28].
- Strava (2018): "yalnızca toplam" güvenlik değildir [s.26].
- SSE = Σ_küme Σ_nokta d² (inertia/WCSS): ata ve güncelle adımlarında artmaz, sonlu atamada durur; durduğu yer yerel minimum olabilir (aynı veri ve k: SSE 36 ↔ 102) [s.8–9, s.12].
- Siluet s(i) = (b(i) − a(i)) / max(a(i), b(i)); a: kendi kümesine, b: en yakın öteki kümeye ortalama uzaklık; 1 iyi, 0 sınır, negatif yanlış küme; Pima'da en yüksek 0,357, "zayıf ayrılmış" [s.22, s.24].
- Adı geçenlerin ayrıntısı: hiyerarşik (dendrogram) büyük veride kullanılamaz; ızgara tabanlının ayrıntısı H10-detay'da (dosya yüklenmedi); Gap istatistiği için "adını bilin, yeter" [s.6, s.15, s.24, s.29].

## Ek-K · Kalibrasyon ayrıntıları
- **K1 alıntıları:** "Ayrım tek kelimede: öğrenmek (uydurmak / fit) yalnızca eğitim verisinde yapılır; uygulamak (transform) her ikisinde." [H03-ders-notu · s.35] "Bölmeden önce sadece temizle; öğrenen her şeyi bölmeden sonra yap." [H03-ders-notu · s.36]
- **K2 · H03:** ÇD H03'te dört bağlamda geçer: Pipeline içinde her katlamada yeniden uydurma [H03-ders-notu · s.36], LassoCV ile λ seçimi [H03-ders-notu · s.31], GA değerlendirmesi [H03-ders-notu · s.33], iç içe ÇD [H03-detay · s.7]. Notun örneği: ❌ rastgele böl (eğitim: Ocak, Mart, Haziran / test: Şubat, Nisan) · ✓ zamana göre böl (eğitim: Ocak–Nisan / test: Mayıs–Haziran) [H03-ders-notu · s.35].
- **K2 · H09:** "Tek bir 5 katlı ÇD de bir karıştırmaya bağlıdır"; tekrarlı k-katta "Her tekrarda 752 hasta yeniden karıştırılır" [H09-sunum · s.40]. Alıntı: "Zaman sırası olan veride (satış, borsa) karıştırmak geleceği geçmişe sızdırır. Orada katlar zaman sırasıyla kurulur: geçmişte eğit, gelecekte test et." [H09-sunum · s.37]
- **K3:** dört kılık: boş hücre (NaN, NULL, ""), sıfır (en sinsisi), nöbetçi değer (−1, 999, 9999), metin ("bilinmiyor", "N/A", "-", "?") [H03-ders-notu · s.5; H03-sunum · s.5]. Pima: gebelikte 0 gerçek ölçüm, insülinde 0 ölçülememe [H03-ders-notu · s.37]. TÜİK'te "-" ile ".." farklı anlam taşıyabilir (sıfır ↔ veri yok) [H03-detay · s.7].
- **K4:** "Hedefe bakan her işlem sızıntı adayıdır. Denetimli ayrıklaştırmayı yalnızca eğitim verisinde yapın, sınırları teste olduğu gibi uygulayın." [H03-ders-notu · s.27]; ek atıflar [H03-sunum · s.35–36].
- **K5:** ölçüt seçenekleri duyarlılık, kesinlik ya da F1 [H09-sunum · s.57]; 1. adımdaki başarı ölçütü "hangi hata pahalı?" cevabıdır [H09-sunum · s.8]. Raporda en az matris, ölçüt ve gerekçesi, çoğunluk modeli, ortalama ± sapma [H09-sunum · s.57]. Çok sınıflıda bire karşı hepsi; tiroit örneği makro 0,65, mikro 0,86, ağırlıklı 0,86 [H09-sunum · s.20]. ROC çizimi: hastalar puana göre büyükten küçüğe dizilir, eşik 1'in üstünden başlar (0; 0), her hastanın puanına indirilir; gerçek D ise 1/(D sayısı) yukarı, S ise 1/(S sayısı) sağa; eşit puanda çapraz; alan yamuk kuralıyla; AUC örneği 21/25 = 0,84 [H09-sunum · s.22–24]. hata = tahmin − gerçek; MSE = Σhata²/n; R² = 0,85 "çok iyi" görünürken ortalama hata 600 bin TL olabilir (2,5 milyonluk evde %24); MAE ya da RMSE hedefin biriminde söylenir; Netflix ödülü RMSE'nin dördüncü basamağında belirlendi ama fark ürüne girmedi [H09-sunum · s.52, s.54–55, s.57]. Alıntılar: "Hangisinin daha pahalı olduğunu veri değil, iş söyler." [H09-sunum · s.8] "R²'nin birimi yoktur; karar verecek kişiye MAE ya da RMSE'yi TL cinsinden söyleyin." [H09-sunum · s.52]
- **K6:** export_text çıktısında one-hot sütunda "<= 0.50" "değil", "> 0.50" "evet" demektir [H06-sunum · s.29; H06-defter · s.4]. Sırasız kural kümesinde uyan kurallar oylanır (ör. doğrulukla ağırlıklı); hiçbiri uymazsa "DİĞER HÂLLERDE" varsayılan sınıf [H08-sunum · s.32–34]. Ağacın parçaları: kök ilk soru; iç düğüm tek özniteliği test eder ("ve" ile birleşik soru sorulmaz); dal sorunun cevabı (ID3'te çoklu değer); yaprak sınıflandırmada çoğunluk sınıfı, regresyonda ortalama [H06-sunum · s.4, s.6, s.12; H07-ders-notu · s.4]. COMPAS'ta "hata denetlenebilir", Amazon'da "yorumlanabilir modelin değeri burada" [H06-sunum · s.28; H07-ders-notu · s.15]. Sınırlamalar: derin ağaç ezberler; tek kayıt kökü değiştirir; çapraz sınırlar merdivenle taklit edilir; ağaçtan çıkan kurallarda ortak koşullar tekrarlanır; sadeleşen ya da doğrudan kurallarda çakışma ve kapsanmama olur, sıralı listede sırayı değiştirmek modeli bozar; tek kayıtlık %100 kural ezberdir; önem nedensellik değildir ve ikizler arasında bölünür [H06-sunum · s.5, s.23–25; H07-ders-notu · s.11, s.14; H08-sunum · s.32–36]. Alıntılar: "Kökten her yaprağa giden yol bir EĞER … İSE kuralıdır." [H06-sunum · s.23] "Projede "en az biri açıklanabilir" şartı bu yüzden var: orman ikinci model olabilir, açıklanabilir model değil." [H07-ders-notu · s.14]
- **K6b:** ID3, C4.5 ve CART arasında sayısal hedefi yalnız CART tahmin eder; M5 de sayı tahmin eder [H07-ders-notu · s.4, s.7]. XGBoost kaynakta örnek olarak geçer; LightGBM ve CatBoost [ek okuma] [H07-detay · s.5]. Regresyon ağacında SSE(sol) + SSE(sağ)'yı en küçük yapan ikili eşik seçilir; yaprak ortalamayı döndürür çünkü bir grubun SSE'sini en küçük yapan tek sayı ortalamadır [H07-ders-notu · s.3–5; H07-sunum · s.5]. Basamaklı tahmin: 96 m² ile 125 m² aynı tahmini (4,0) alır; 300 m²'lik villa en uç yaprağın ortalamasını (6,2) alır, doğrusal model "büyüdükçe pahalı" diye devam ederdi [H07-ders-notu · s.7, s.17; H07-sunum · s.10]. Bagging/RF: yerine koyarak n kayıt çekilir; derin ağaçların tahmini birleştirilir; regresyonda Breiman p/3 [ek okuma] [H07-ders-notu · s.13–14; H07-detay · s.3–4]. Boosting: her yeni ağaç önceki toplamın artıklarını SSE ile öğrenir; katkılar öğrenme hızıyla küçültülür [H07-ders-notu · s.14; H07-sunum · s.29–31; H07-detay · s.5]. kNN regresyonu tembel öğrenicidir, "yaprak yerine komşuluk" [H08-sunum · s.3, s.22, s.24, s.31]. Artı ve sınırlar: regresyon ağacı yorumlanabilir, ölçeklemeye duyarsız, basamaklı, aralık dışına çıkamaz, tek ağaç kararsız [H07-ders-notu · s.7, s.12; H06-sunum · s.5]; M5 basamağı yumuşatır, her yaprakta ayrı regresyon ister [H07-ders-notu · s.7; H07-detay · s.3]; bagging/RF varyansı düşürür, OOB hazır doğrulamadır, daha çok ağaç aşırı öğrenme yapmaz, tablo verisinde güçlüdür [ek okuma] [H07-detay · s.6], yorumlanabilirlik kaybolur, ağaçlar çeşitli değilse oylama işe yaramaz [H07-ders-notu · s.12–14]; boosting derin ağaçla kurulursa ezberler, ağaç sayısı ve öğrenme hızı doğrulamayla seçilir [H07-sunum · s.31; H07-detay · s.5]; kNN az sayıda sayısal, ölçekli öznitelikte iyidir, ölçekleme zorunludur, yüksek boyutta çöker, ilgisiz öznitelik gürültü ekler [H08-sunum · s.24, s.29–31, s.38]. [çıkarım] OOB zaman sırasını gözetmez (→ S9). Alıntılar: "Ağaç yalnızca yaprak sayısı kadar farklı değer söyleyebilir." [H07-ders-notu · s.7] "Komşuların sayısal değerinin ortalaması alınırsa kNN sayı tahmin eder." [H08-sunum · s.31]
- **K7:** dirsek: k = 1, 2, 3 … için SSE çizilir, düşüşün birden yavaşladığı yer aranır; veri tek yığınsa dirsek görünmez [H10-sunum · s.21]. Kümelemenin notu tüm noktaların s(i) ortalamasıdır; en yüksek ortalamayı veren k seçilir [H10-sunum · s.22] (→ Ç11). 8 noktada dirsek k = 2, siluet k = 4 [H10-sunum · s.23]. Pima'da siluet ve Calinski–Harabasz k = 2, Davies–Bouldin k = 5; k = 3 seçildi, çünkü siluet k = 2'ye çok yakın (0,345 ↔ 0,357) ve üç grup yorumlanabilir [H10-sunum · s.24]. Alıntılar: "Kümelemenin notu = bütün noktaların s(i) ortalaması." [H10-sunum · s.22] "Ölçütler aday k'ları daraltır, son kararı kullanım verir." [H10-sunum · s.24]
- **K8:** sayısal sütunlar önce ayrıklaştırılarak öğe kümesine çevrilebilir [H05-tum-materyal · s.22–23]. Alıntı: "Bir işlemin içinde birden çok öğe var mı, yoksa her satır tek bir şeyi mi anlatıyor?" […] "Uymuyorsa küpü seçmek bir eksiklik değil, doğru karar." [H05-tum-materyal · s.26]
- **K10:** "Son iki boyut teknik değil, kurumsaldır — ve tam da bu yüzden en çok gözden kaçar. Mükemmel temizlenmiş bir veri, kimse ona inanmıyorsa işe yaramaz. Bunları SQL ile çözemezsiniz; gidip birine sormanız gerekir." [H02-ders-notu · s.13] (aynı soru Kontrol Sorusu 12, [H02-ders-notu · s.29])

## Ek-P · Proje eşlemesi ayrıntıları
- **H09 kontrol listesi (Adım 6):** matris, ölçüt ve gerekçesi, k-kat ÇD, ROC, model karşılaştırması; en az matris, ölçüt-gerekçe, çoğunluk modeli, ortalama ± sapma. Sorular: tabakalı 5/10 kat (k1'de zaman sıralı katlarla, → Ç1) · parametreler hangi kümede seçildi, teste kaç kez bakıldı · ölçekleme, doldurma, SMOTE Pipeline içinde mi · eşik neden 0,5 ya da neden değil; regresyonda MAE/RMSE hedefin biriminde, "ortalamayı tahmin et" modeliyle kıyaslanır [H09-sunum · s.57].
- **Adım 5 çıkarımları:** kNN'de ölçekleyici eğitim penceresine fit edilir, bölge one-hot'u boyutu artırır [çıkarım: H08 kartı]; ağaçlar ve orman eğitim aralığının dışına çıkamaz, eğitim maksimumunu aşan talep tahmin edilemez; bunun test penceresinde olup olmadığı veriyle ölçülür [çıkarım: H07-ders-notu · s.7]; gecikme ile hareketli ortalama ilişkili olabilir, önce korelasyon ölçülür [çıkarım: H07-ders-notu · s.11]; NB sınıf tahmin eder, sayı hedefte dönüşüm şarttır (grup kararı) [H08-sunum · s.43].
- **Kartlardaki proje [doğrulanamadı] etiketlerinin durumu** (kural gereği Açık kalanlar'a konmadı):

| Kart | Etiketli iddia | Durum |
|---|---|---|
| H01 | tabanın "geçen saatin talebi" olması | Yönergeyle doğrulandı [Yönerge · s.29] |
| H02 | veri sözlüğü ve kalitenin "Adım 2" olması | Yönergeyle doğrulandı [Yönerge · s.4] |
| H02 | TLC sütunlarının tek tek ölçek türleri | Açık: Veri Profil Kartı gerekir |
| H03 | iniş zamanı ve ücretin olay sonrası alan sayılması | Açık: Veri Profil Kartı gerekir |
| H10 | bölge kümelemesinin "Adım 7" olması | Yönergeyle doğrulandı [Yönerge · s.5] |
| H10 | D-17 eşlemesi | Açık: Karar Günlüğü verilmedi |
| H10 | "ayrık segment yok" kuralıyla örtüşme | Yönergeyle doğrulandı [Yönerge · s.5] |
| H10 | Strava'nın "Adım 9" (etik) eşlemesi | Yönergeyle doğrulandı [Yönerge · s.5]; NYC'ye uygulanması [çıkarım] olarak kalır |
