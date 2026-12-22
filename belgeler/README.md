# belgeler/ · Proje belgeleri

Projede verilen her kararın gerekçesi, verinin tanımı ve yapay zekâ kullanımının beyanı bu klasördedir.
Rapor ve kod boyunca geçen `D-xx` numaraları Karar Günlüğü'ndeki kararlara karşılık gelir.

| Dosya | Açıklama |
|---|---|
| `KararGunlugu_v2.10.md` | **Karar Günlüğü.** Projede alınan 83 kararın tablosu ve tam metinleri: her kararın seçenekleri, seçilen yol, gerekçesi ve tarihi. Ayrıca açık soruların listesi ve adımlardan gelen notlar. Raporun ekidir. |
| `VeriSozlesmesi_v1.2.md` | **Veri Sözleşmesi (data contract).** Projenin değişmeyen tanımları: analiz birimi, hedef, tarih aralıkları, bölme, eşikler. Bu tanımlar koda `kod/config_denetim.py` içindeki `CONFIG` olarak aktarılır ve her adımda denetlenir. |
| `KuralDefteri_v1.1.md` | **Kural Defteri.** Dersin haftalık notlarından çıkarılan ortak kurallar (ölçekleme, sızıntı, değerlendirme), yönergenin özü ve bunların bu projeye nasıl uygulandığı. Grubun çalışma notudur. |
| `VeriProfilKarti.txt` | **Veri profil kartı.** Ham Ocak 2024 dosyasının ilk incelemesi: boyut (2.964.624 satır × 19 sütun), sütun türleri, eksik ve mükerrer kayıt sayıları. |
| `BSM429_k1_YZ_Kullanim_Beyani.pdf` | **Yapay zekâ kullanım beyanı.** Hangi adımda, hangi araçla ve ne için yapay zekâ kullanıldığı; grubun neyi kendisinin karar verdiği. Raporun sonundaki beyanla aynıdır. |

Belgelerdeki "P3", "P9", "P10" gibi kısaltmalar grubun yapay zekâ araçlarına verdiği iş paketlerini,
"H01–H11" kısaltmaları ise dersin haftalık notlarını gösterir.
