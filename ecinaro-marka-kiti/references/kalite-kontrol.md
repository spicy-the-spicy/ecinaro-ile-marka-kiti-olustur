# Kalite kontrol

DENETLE modunda ve UYGULA modunun sonunda okunur. İki liste var: **kit listesi** kitin kendisini, **iş listesi** kitle üretilen tasarım ya da metni denetler.

Her madde GEÇTİ, KALDI ya da KONTROL EDİLEMEDİ olarak işaretlenir. Görselden kesin okunamayan şey "geçti" sayılmaz.

## A. Kit listesi

Önce dosya yazılabiliyorsa `scripts/kit_dogrula.py <kit>` çalıştırılır. Betiğin yakaladıkları (eksik dosya, eksik başlık, doldurulmamış alan, HEX, RGB uyuşmazlığı, kontrast) burada tekrar elle kontrol edilmez.

| # | Madde | Nasıl kontrol edilir |
|---|---|---|
| K1 | Harita her dosyayı anıyor | SKILL.md tablosunda kitteki her `.md` dosyası geçiyor mu? |
| K2 | Description tetikliyor | Marka adı ve en az 3 tetik ifadesi var mı? |
| K3 | Her rengin rolü var | Renk tablosunda rolsüz renk yok. |
| K4 | Metin rengi zeminde okunuyor | Metin/zemin çifti en az 4.5:1. |
| K5 | Vurgu notu var | Vurgu zeminle 4.5:1 altındaysa "sadece büyük yazıda" notu yazılmış mı? |
| K6 | Font yedekleri var | Her fontun araçta yoksa yedeği yazılmış mı? |
| K7 | CTA tek ve net | Ana CTA tek cümle, fiil ile başlıyor. |
| K8 | Yasaklar somut | "Kötü tasarım" gibi belirsiz yasak yok, her yasak tek bir öğe. |
| K9 | Logo kuralları tam | Sürümler, boşluk alanı, en küçük boyut, yanlış kullanım dolu. (Detaylı kit) |
| K10 | Kanal ölçüleri var | Sık işlerin her birinin ölçüsü yazılmış. (Detaylı kit) |
| K11 | Belirsizler listelenmiş | `BELİRSİZ` alanlar kapanışta kullanıcıya söylenmiş. |
| K12 | Uydurma yok | Kullanıcının vermediği değer, slogan ya da yasak kelime yok. Şüpheli satırı kullanıcıya sor. |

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
