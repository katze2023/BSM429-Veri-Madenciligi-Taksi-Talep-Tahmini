# ciktilar/ · Adım çıktıları

Colab defterinin gerçek veride ürettiği sonuçlar. Rapordaki her sayı bu dosyalardan birine dayanır.

## Adım çıktı dökümleri

Her dosya, defterdeki ilgili adımın hücre hücre çıktılarının (tablolar, sayılar, denetim sonuçları) dökümüdür.

| Dosya | Adım | İçerik |
|---|---|---|
| `Adim2_ciktilar.md` | 2 · Veri anlayışı | Veri sözlüğü, betimsel istatistikler, eksik değerler, veri kalitesi ölçümleri |
| `Adim3_ciktilar.md` | 3 · Ön işleme | Kayıt filtrelerinin akış tablosu, tam ızgara, hacim katmanları, zaman bölmesi, sızıntı denetimleri |
| `Adim4_ciktilar.md` | 4 · OLAP | Olgu ve boyut tablolarının özetleri, beş OLAP işleminin sayıları, Power BI CSV'lerinin doğrulaması |
| `Adim5_ciktilar.md` | 5 · Modeller | Çapraz doğrulama sonuçları, seçilen ayarlar, karar eşikleri, EĞER–İSE kuralları |
| `Adim6_ciktilar.md` | 6 · Değerlendirme | Taban karşılaştırması, test haftası sonuçları, başarı hükmü, alt grup ve eşitlik tabloları |
| `Adim7_8_ciktilar.md` | 7–8 · Kümeleme ve anomali | Küme sayısı seçimi, küme profilleri, anomali saatleri ve olaylar |

## `v12_ciktilari/` · Son çalıştırmanın dosyaları (11 Aralık 2026)

| Dosya | Açıklama |
|---|---|
| `adim6/a6_model_ozet.csv` | Bütün modellerin ve tabanların eğitim, çapraz doğrulama ve test ölçütleri (`gorev`, `yontem`, `kume`, `olcut`, `deger`, `ss`) |
| `adim6/a6_tahmin_test.csv` | Test haftasının her bölge × saat hücresi için gerçek değer, her modelin tahmini, hatası ve sınıf olasılığı (44.184 satır) |
| `adim6/test_acilis_kaydi.csv` | Test haftasının açıldığı an ve o anda dondurulmuş ayarların ve modellerin özet değeri (hash); test verisinin yalnız bir kez açıldığının kanıtı |
| `adim6/*.png` | Karışıklık matrisi, ROC/PR eğrileri, saatlik hata ve eşitlik grafikleri |
| `adim8/anm_saatlik.csv` | Saatlik şehir geneli seri: gerçek, beklenen, artık, alt ve üst eşik, z-skoru, anomali işareti ve yönü |
| `adim8/anm_gunluk.csv` | Aynı analizin günlük düzeyi |
| `adim8/dim_tarih.csv` | Günlerin takvim bilgisi (gün adı, hafta sonu, tatil) |
| `adim8/*.png` | Anomali serisi ve artık–eşik grafikleri |

Power BI'ın okuduğu CSV'ler `powerbi/veri/` klasöründedir.
