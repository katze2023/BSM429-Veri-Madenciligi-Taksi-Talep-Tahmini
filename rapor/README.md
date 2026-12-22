# rapor/ · Proje raporu

| Dosya | Açıklama |
|---|---|
| `BSM429_k1_rapor.pdf` | Teslim edilen rapor (40 sayfa). Dersin istediği on adımın tamamını sırayla anlatır; sonda iş bölümü ve yapay zekâ kullanım beyanı vardır. |
| `BSM429_k1_rapor.md` | Raporun Markdown kaynağı. PDF ile aynı metindir; GitHub'da doğrudan okunabilir. Formüller LaTeX (`$...$`) ile yazılmıştır. |
| `sekil/` | Raporda geçen 17 şekil. Markdown dosyası bu klasördeki görsellere bağlantı verir. |

## Raporun bölümleri

1. **İş problemi, başarı ölçütü ve kısıtlar:** Filo operasyon merkezinin saat başı kararı ve proje başında dondurulan üç başarı koşulu.
2. **Veri anlayışı:** Veri sözlüğü, keşifçi veri analizi (G1–G7 şekilleri) ve veri kalitesinin altı boyutu.
3. **Ön işleme:** Hedefin türetilmesi, kayıt filtreleri, eksik ve aykırı değer kararları, zaman bölmesi ve sızıntı önlemleri.
4. **OLAP küpü ve Power BI:** Yıldız şeması, beş OLAP işlemi ve Colab ile Power BI sayılarının 44/44 karşılaştırması.
5. **Modeller:** Öznitelikler, zaman sıralı çapraz doğrulama, karar ağacı ve rastgele orman (regresyon ve sınıflandırma), açıklanabilir EĞER–İSE kuralları.
6. **Değerlendirme:** Taban çizgileriyle karşılaştırma, karışıklık matrisi, ROC/PR eğrileri, başarı hükmü ve alt gruplarda eşitlik.
7. **Kümeleme:** Bölgelerin saatlik talep profillerine göre dört kümeye ayrılması.
8. **Anomali tespiti:** Şehir geneli saatlik seride olağan dışı saatler ve olaylar.
9. **Etik ve mahremiyet:** Düşük talepli bölgelerin hizmetten mahrum kalma riski, seyrek hücrelerin gizlenmesi.
10. **Sunum planı ve "neye güvenmiyoruz" listesi:** Projenin bütün sınırları tek listede.

## Şekiller (`sekil/`)

| Dosya | Adım | Ne gösterir |
|---|---|---|
| `G1_saatlik_binis.png` | 2 | Ocak 2024 boyunca şehir geneli saatlik biniş sayısı |
| `G2_gun_saat_isi_haritasi.png` | 2 | Haftanın günü × günün saati ortalama biniş ısı haritası |
| `G3_bolge_yogunlasmasi.png` | 2 | Binişlerin bölgelere ve ilçelere göre yoğunlaşması |
| `G4_kutu_grafikleri.png` | 2 | Oran sütunları ve yolculuk süresinin kutu grafikleri |
| `G5_spearman.png` | 2 | Sayısal sütunlar arasında Spearman korelasyon ısı haritası |
| `G6_hucre_dagilimi.png` | 2 | Bölge × saat hücrelerinde biniş sayısının dağılımı |
| `G7_mesafe_ucret_sacilimi.png` | 2 | Mesafe ile ücret arasındaki saçılım |
| `adim5_mdi_onemi.png` | 5 | Öznitelik gruplarının modellerdeki önemi (MDI) |
| `adim5_tau_egrisi.png` | 5 | Sınıflandırmada karar eşiği τ'ya göre F2, duyarlılık ve kesinlik |
| `adim6_karisiklik_matrisi.png` | 6 | Test haftasında karışıklık matrisleri |
| `adim6_roc_pr.png` | 6 | ROC ve kesinlik–duyarlılık eğrileri |
| `adim6_saatlik_hata.png` | 6 | Test haftasında şehir geneli saatlik talep: gerçek değer, taban (B1), ağaç ve orman tahminleri |
| `adim6_esitlik_hata.png` | 6 | Hacim katmanı ve ilçeye göre test hatası (eşitlik analizi) |
| `adim7_k_secimi.png` | 7 | Küme sayısı seçimi için dirsek (SSE) ve siluet eğrileri, k = 2…10 |
| `adim7_kume_isi_haritasi.png` | 7 | Kümelerin öznitelik profilleri |
| `adim8_seri.png` | 8 | Şehir geneli saatlik biniş ve bir hafta önceki aynı saat (beklenen değer) |
| `adim8_artik_esik.png` | 8 | Saatlik artıklar ve 1,5 × ÇAA anomali eşikleri |

Adım 2 ve Adım 7 şekilleri teslim edilen Colab defterinin (`defter/k1_ana_defter_v12.ipynb`) çıktılarından alınmıştır; Adım 5, 6 ve 8 şekilleri son çalıştırmanın çıktı paketinden gelir.
