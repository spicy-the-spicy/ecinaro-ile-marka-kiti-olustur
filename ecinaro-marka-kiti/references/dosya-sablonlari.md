# Dosya şablonları

KUR ve GÜNCELLE modlarında okunur. `{{...}}` ile yazılan her yer mülakat cevabıyla doldurulur. Cevabı olmayan alan silinmez, `BELİRSİZ: <ne eksik>` yazılır. Doğrulama betiği dolmamış `{{...}}` bulursa hata verir.

## Klasör yapısı

```text
{{marka-slug}}-marka-kiti/
├── SKILL.md               # harita: hangi işte hangi dosya okunur
├── dil-kurallari.md       # hitap, cümle boyu, yasak kelimeler, CTA
├── gorsel-kurallar.md     # HEX renkler, fontlar, boşluk, hizalama, logo
└── varliklar/
    ├── README.md          # her varlık ne, nerede kullanılır
    ├── logo-koyu.png      # koyu zemin için (açık renkli logo)
    ├── logo-acik.png      # açık zemin için (koyu renkli logo)
    ├── ornek-brosur.png   # beğenilen örnek
    └── ornek-story.png    # beğenilen örnek
```

Adlandırma: klasör adı küçük harf, rakam ve tire. Türkçe karakter kullanma (`ş` yerine `s`). Skill adı klasör adıyla aynı olur. Skill adında "claude" ve "anthropic" kelimeleri kullanılmaz.

Logo adları için not: `logo-koyu` koyu zemine konan logodur. Karışıklık olmasın diye `varliklar/README.md` içinde her dosyanın hangi zemine gittiği yazılır.

---

## Şablon 1: SKILL.md (harita)

```markdown
---
name: {{marka-slug}}-marka-kiti
description: {{Marka Adı}} için her tasarım, Canva çıktısı ve metin işinde kullanılır. {{Marka Adı}} adına story, post, broşür, sunum, başlık, açıklama ya da e-posta yazılırken ya da Canva'da tasarım üretilirken tetikle. Tetik kelimeler "{{Marka Adı}}", "markamız", "bizim story", "broşür", "Canva'da yap".
---

# {{Marka Adı}} marka kiti

{{Marka Adı}}: {{tek cümlelik tanım}}
Kime konuşuyoruz: {{hedef kitle, 1-2 cümle}}

## Harita

| İş | Oku |
|---|---|
| Görsel, Canva tasarımı, ölçü | `gorsel-kurallar.md` ve `varliklar/README.md` |
| Başlık, açıklama, caption, e-posta | `dil-kurallari.md` |
| Görselin üstünde metin varsa | ikisi birlikte |

Sadece o işin gerektirdiği dosyayı oku. Kuralların dışına çıkma. Kuralda olmayan bir şey gerekirse kullanıcıya sor.

## Sık işler

{{D1 cevabındaki işler, her biri tek satır: iş adı, ölçü, not}}

## Canva

- Canva Brand Kit: {{var / yok / adı}}
- Canva'ya brief yazarken HEX kodlarını, font adlarını ve metni aynen ver.

## Değişiklik günlüğü

- {{YYYY-AA-GG}}: kit kuruldu.
```

## Şablon 2: dil-kurallari.md

```markdown
# Dil kuralları

## Ses
- 3 kelimeyle: {{kelime 1}}, {{kelime 2}}, {{kelime 3}}
- Hitap: {{sen / siz}}
- Örnek cümle (bizim gibi): "{{örnek}}"
- Örnek cümle (bizim gibi değil): "{{karşı örnek}}"

## Cümle
- Cümle başına en fazla {{N}} kelime, tek fikir.
- Başlık yazımı: {{büyük harf / küçük harf / ilk harf büyük}}
- Emoji: {{yok / sadece şunlar: ...}}

## Yasak kelimeler
- {{kelime}}
- {{kelime}}

## CTA
- Ana CTA: "{{CTA}}"
- CTA her tasarımda tek olur. İki ayrı eylem istenmez.
- Kullanılmayacak CTA kalıpları: {{ör. "hemen tıkla", "kaçırma"}}

## Kalıplar ve slogan
- {{slogan ya da yok}}
```

## Şablon 3: gorsel-kurallar.md

```markdown
# Görsel kurallar

## Renkler
| Rol | HEX | Not |
|---|---|---|
| Ana arka plan | {{#RRGGBB}} | |
| Ana renk (başlık, vurgu) | {{#RRGGBB}} | |
| Gövde metni | {{#RRGGBB}} | |
| Vurgu / CTA / indirim | {{#RRGGBB}} | sadece {{nerede}} |

Bu tablonun dışında renk kullanılmaz. Fotoğraflar hariç.

## Yazı tipleri
| Rol | Font | Canva'da yoksa yedek | Kullanım |
|---|---|---|---|
| Başlık | {{font}} | {{yedek}} | {{ağırlık, harf durumu}} |
| Gövde | {{font}} | {{yedek}} | {{ağırlık, satır arası}} |

## Boşluk ve hizalama
- Her karede en az %{{N}} boş alan.
- Kenar boşluğu: kısa kenarın en az %{{N}}'i.
- Hizalama: {{sola / ortaya}}
- Bir karede en fazla {{N}} metin bloğu.

## Logo
- Koyu zeminde: `varliklar/logo-koyu.png`
- Açık zeminde: `varliklar/logo-acik.png`
- Yeri: {{ör. sağ alt köşe}}
- En küçük genişlik: {{ör. kısa kenarın %12'si}}

## Görsel dil
- Kullanılır: {{fotoğraf / illüstrasyon / tipografi}}
- Kullanılmaz: {{ör. stok ikon yığını, mavi-mor gradyan, 3D render}}
- Görsel üstünde metin: {{tek başlık / başlık ve alt satır}}
```

## Şablon 4: varliklar/README.md

```markdown
# Varlıklar

| Dosya | Ne | Nerede kullanılır |
|---|---|---|
| logo-koyu.png | açık renkli logo | koyu zeminli tasarımlar |
| logo-acik.png | koyu renkli logo | açık zeminli tasarımlar |
| ornek-brosur.png | beğenilen broşür | broşür üretirken referans |
| ornek-story.png | beğenilen story | story üretirken referans |

Örnekler kopyalanmaz, sadece ton ve düzen için referanstır.
```

---

## Doldurma kuralları

- HEX her zaman `#` ve 6 hane: `#1E3A2F`. Üç haneli kısa yazım kullanılmaz.
- Font adı Canva'daki adıyla yazılır. Emin değilsen yanına "(tahmin)" ekle ve kullanıcıya sor.
- Yasak kelime listesi boşsa "Yasak kelime yok." yazılır, başlık silinmez.
- Kullanıcının vermediği kuralı ekleme. Önerin varsa dosyaya değil, kapanış mesajına yaz.
- Dosyalar kısa kalır: her biri 150 satırın altında.
