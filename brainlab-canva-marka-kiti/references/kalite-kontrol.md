# Kalite kontrol listesi

DENETLE modunda ve CANVA'DA ÜRET modunun sonunda okunur. Her madde GEÇTİ, KALDI ya da KONTROL EDİLEMEDİ olarak işaretlenir. Görselden kesin okunamayan şey "geçti" sayılmaz.

## Kırmızı maddeler (biri kalırsa yeniden üret ya da düzelt)

| # | Madde | Nasıl kontrol edilir |
|---|---|---|
| K1 | Sadece kitteki renkler var | Görseldeki baskın renkleri `gorsel-kurallar.md` tablosuyla karşılaştır. Fotoğraflar hariç. |
| K2 | Başlık fontu doğru | Font adı Canva'dan okunabiliyorsa karşılaştır. Okunamıyorsa KONTROL EDİLEMEDİ. |
| K3 | Yasak kelime yok | Tasarımdaki tüm metni `dil-kurallari.md` yasak listesiyle tara. |
| K4 | Metin onaylanan metinle aynı | Başlık, alt satır ve CTA harf harf aynı mı? |
| K5 | Tek CTA var | İki ayrı eylem istenmiyor. |
| K6 | Doğru ölçü | Tasarım ölçüsü istenen platformla aynı mı? |
| K7 | Doğru logo sürümü | Koyu zeminde açık logo, açık zeminde koyu logo. |
| K8 | Yazım hatası yok | Türkçe karakterler bozulmamış (ş, ğ, ı, ö, ü, ç). |

## Sarı maddeler (kalırsa kullanıcıya söyle, karar onun)

| # | Madde | Nasıl kontrol edilir |
|---|---|---|
| S1 | Boş alan oranı | Kitteki en az boş alan oranı tutuyor mu? Göz kararı. |
| S2 | Metin blok sayısı | Kitteki sınırı aşıyor mu? |
| S3 | Hizalama | Kitteki hizalamayla aynı mı? |
| S4 | Kullanılmayan görsel öğe | Gradyan, stok ikon, 3D gibi yasak öğe var mı? |
| S5 | Güvenli alan | Story'de üst ve alt yaklaşık 250 px boş mu? |
| S6 | Okunabilirlik | Telefon ekranında başlık okunuyor mu? Kontrast yeterli mi? |
| S7 | Ton | Metin `dil-kurallari.md` içindeki 3 kelimeye uyuyor mu? |
| S8 | Hitap | "sen" ya da "siz" tutarlı mı? |

## Rapor kalıbı

```text
KARAR: Yayına hazır / Küçük düzeltme / Yeniden üret

| # | Madde | Sonuç | Not |
|---|---|---|---|
| K1 | Renkler | GEÇTİ | |
| K3 | Yasak kelime | KALDI | "kaçırma" geçiyor, "son gün 12 Aralık" öner |
| K2 | Başlık fontu | KONTROL EDİLEMEDİ | görselden font adı okunamıyor |
...

Düzeltmeler:
1. ...
```

## Kontrast için pratik eşik

Metin ile arka plan arasında WCAG kontrast oranı gövde metni için en az 4.5:1, büyük başlık için en az 3:1 olmalı. HEX kodları biliniyorsa doğrulama betiği (`scripts/kit_dogrula.py`) kitteki renk çiftlerinin oranını yazdırır.
