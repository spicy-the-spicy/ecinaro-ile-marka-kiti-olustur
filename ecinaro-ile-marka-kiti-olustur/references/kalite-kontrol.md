# Kalite kontrol

DENETLE modunda ve UYGULA modunun sonunda okunur. İki liste var: **kit listesi** kitin kendisini, **iş listesi** kitle üretilen tasarım ya da metni denetler.

Her madde GEÇTİ, KALDI ya da KONTROL EDİLEMEDİ olarak işaretlenir. Görselden kesin okunamayan şey "geçti" sayılmaz.

## A. Kit listesi

Önce dosya yazılabiliyorsa `scripts/kit_dogrula.py <kit> --seviye <...>` çalıştırılır. Betiğin yakaladıkları (eksik dosya, eksik başlık, harita uyumu, doldurulmamış alan, HEX, RGB uyuşmazlığı, tabloda olmayan renk, kontrast, varlık listesi, günlük tarihi) burada tekrar elle kontrol edilmez.

### Kapsam
| # | Madde | Nasıl kontrol edilir |
|---|---|---|
| K1 | Seviye doğru | Kitteki dosyalar seviyesinin listesiyle aynı mı? (`marka-kiti-anatomisi.md`) |
| K2 | Modüller markaya uygun | Marka tipine göre önerilen modüller eklenmiş ya da bilerek dışarıda bırakılmış mı? |
| K3 | Description tetikliyor | Marka adı ve en az 3 tetik ifadesi var mı? |

### Strateji ve mesaj
| # | Madde | Nasıl kontrol edilir |
|---|---|---|
| K4 | Konumlandırma kanıtlı | Konumlandırma cümlesinde "çünkü" kısmı somut mu? |
| K5 | Değerlerin sınırı var | Her değerin "bu ama şu değil" karşılığı yazılmış. |
| K6 | Ana mesajların kanıtı var | Her ana mesajın yanında rakam, örnek ya da yorum var. |
| K7 | Tanıtım metinleri tutarlı | 25, 50, 100 kelimelik metinler aynı şeyi söylüyor, sayıları doğru. |

### Sözel kimlik
| # | Madde | Nasıl kontrol edilir |
|---|---|---|
| K8 | CTA tek ve net | Ana CTA tek cümle, fiil ile başlıyor. |
| K9 | Yasaklar somut | Her yasak tek bir kelime ya da öğe. "Kötü tasarım" gibi belirsiz yasak yok. |
| K10 | Kriz tonu var | Şikayet ya da kriz için ton yazılmış. (Standart ve üstü) |
| K11 | Yazım tutarlı | Kitin kendi metinleri `yazim-kilavuzu.md` kurallarına uyuyor. |

### Görsel kimlik
| # | Madde | Nasıl kontrol edilir |
|---|---|---|
| K12 | Her rengin rolü var | Renk tablosunda rolsüz renk yok. |
| K13 | Vurgu notu var | Vurgu zeminle 4.5:1 altındaysa "sadece büyük yazıda" notu var. |
| K14 | Font yedekleri var | Her fontun yedeği yazılmış. |
| K15 | Logo kuralları tam | Sürümler, boşluk alanı, en küçük boyut, yanlış kullanım dolu. |
| K16 | AI görsel tarifi var | `gorsel-dil.md` içinde tek paragraflık stil tarifi var. |

### Uygulama ve yönetim
| # | Madde | Nasıl kontrol edilir |
|---|---|---|
| K17 | Kanal ölçüleri var | Sık işlerin her birinin ölçüsü yazılmış. |
| K18 | Onay akışı belli | Kim değiştirir, kim onaylar yazılmış. |
| K19 | Bilgi tek yerde | Aynı kural iki dosyada tekrar etmiyor. |

### Genel
| # | Madde | Nasıl kontrol edilir |
|---|---|---|
| K20 | Belirsizler listelenmiş | `BELİRSİZ` alanlar kapanışta kullanıcıya söylenmiş. |
| K21 | Uydurma yok | Kullanıcının vermediği değer, slogan, rakam ya da yasak kelime yok. Şüpheli satırı kullanıcıya sor. |

## B. İş listesi

### Kırmızı maddeler (biri kalırsa düzelt ya da yeniden üret)

| # | Madde | Nasıl kontrol edilir |
|---|---|---|
| R1 | Sadece kitteki renkler | Baskın renkleri renk tablosuyla karşılaştır. Fotoğraflar hariç. |
| R2 | Doğru fontlar | Font adı araçtan okunabiliyorsa karşılaştır. Okunamıyorsa KONTROL EDİLEMEDİ. |
| R3 | Yasak kelime yok | Tüm metni yasak listesiyle tara. |
| R4 | Metin onaylananla aynı | Başlık, alt satır ve CTA harf harf aynı. |
| R5 | Tek CTA | İki ayrı eylem istenmiyor. |
| R6 | Doğru ölçü | Kanal kurallarındaki ölçüyle aynı. |
| R7 | Doğru logo sürümü | Koyu zeminde açık logo, açık zeminde koyu logo. Boşluk alanı korunmuş. |
| R8 | Türkçe karakterler sağlam | ş, ğ, ı, İ, ö, ü, ç bozulmamış. |
| R9 | Kullanılmaz listesi | `gorsel-dil.md` içindeki yasak öğelerden biri yok. |
| R10 | Yazım kılavuzu | Marka adı, sayı, tarih, para ve emoji yazımı kılavuza uyuyor. |
| R11 | Modül kuralı | İş bir modüle dokunuyorsa (video altyazısı, DM cevabı, ambalaj) o modülün kuralı uygulanmış. |

### Sarı maddeler (kalırsa kullanıcıya söyle, karar onun)

| # | Madde | Nasıl kontrol edilir |
|---|---|---|
| S1 | Boş alan | Kitteki oran tutuyor mu? Göz kararı. |
| S2 | Metin blok sayısı | Kitteki sınırı aşıyor mu? |
| S3 | Hizalama | Kitteki hizalamayla aynı mı? |
| S4 | Renk oranı | Vurgu fazla mı kullanılmış? (~%10) |
| S5 | Güvenli alan | Story'de üst ve alt ~250 px boş mu? |
| S6 | Okunabilirlik | Telefonda başlık okunuyor mu? En küçük metin ~28 px (1080 genişlikte) üstü mü? |
| S7 | Ton | Metin 3 kelimeye ve kanalın tonuna uyuyor mu? |
| S8 | Hitap | "sen" ya da "siz" tutarlı mı? |

## Rapor kalıbı

```text
KARAR: Yayına hazır / Küçük düzeltme / Yeniden üret

| # | Madde | Sonuç | Not |
|---|---|---|---|
| R1 | Renkler | GEÇTİ | |
| R3 | Yasak kelime | KALDI | "kaçırma" geçiyor |
| R2 | Fontlar | KONTROL EDİLEMEDİ | görselden font adı okunamıyor |

Düzeltmeler:
1. "kaçırma" yerine "son gün 12 Aralık" yaz.
```
