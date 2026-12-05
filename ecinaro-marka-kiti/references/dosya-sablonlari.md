# Dosya şablonları

KUR ve GÜNCELLE modlarında okunur. `{{...}}` ile yazılan her yer mülakat cevabıyla doldurulur. Cevabı olmayan alan silinmez, `BELİRSİZ: <ne eksik>` yazılır. Doğrulama betiği dolmamış `{{...}}` bulursa hata verir.

**Başlıkları değiştirme.** `##` ile başlayan başlıkları şablondaki gibi bırak. Doğrulama betiği zorunlu başlıkları arar. Başlığın altına satır eklemek serbest.

## Hangi kitte hangi dosya

| Dosya | Hızlı kit | Detaylı kit |
|---|---|---|
| SKILL.md | ✓ | ✓ |
| marka-ozu.md | yok | ✓ |
| hedef-kitle.md | yok | ✓ |
| dil-kurallari.md | ✓ | ✓ |
| gorsel-kurallar.md | ✓ | ✓ |
| logo-kullanimi.md | yok | ✓ |
| gorsel-dil.md | yok | ✓ |
| kanal-kurallari.md | yok | ✓ |
| degisiklik-gunlugu.md | ✓ | ✓ |
| varliklar/README.md | ✓ | ✓ |

Adlandırma: klasör adı küçük harf, rakam ve tire, Türkçe karakter yok (`ş` yerine `s`). Skill adı klasör adıyla aynı olur. Skill adında "claude" ve "anthropic" kelimeleri kullanılmaz.

---

## SKILL.md (harita)

```markdown
---
name: {{marka-slug}}-marka-kiti
description: {{Marka Adı}} için her tasarım, metin ve içerik işinde kullanılır. {{Marka Adı}} adına story, post, carousel, sunum, broşür, caption, e-posta ya da site metni hazırlanırken ya da Canva gibi bir araçta tasarım üretilirken kullan. Şu isteklerde devreye gir: "{{Marka Adı}}", "markamız", "bizim için tasarla", "caption yaz", "broşür yap".
---

# {{Marka Adı}} marka kiti

{{Marka Adı}}: {{tek cümlelik tanım}}
Kime konuşuyoruz: {{ana kitle, 1 cümle}}

## Harita

| İş | Oku |
|---|---|
| Markayı ilk kez tanımak, strateji, hikaye | `marka-ozu.md`, `hedef-kitle.md` |
| Başlık, caption, e-posta, site metni | `dil-kurallari.md` (kitle gerekiyorsa `hedef-kitle.md`) |
| Herhangi bir görsel tasarım | `gorsel-kurallar.md`, `logo-kullanimi.md`, `varliklar/README.md` |
| Fotoğraf, illüstrasyon, ikon seçimi ya da görsel üretimi | `gorsel-dil.md` |
| Belli bir kanal için iş (ölçü, kanal kuralı) | `kanal-kurallari.md` |
| Görselin üstünde metin varsa | dil ve görsel dosyaları birlikte |

Sadece o işin gerektirdiği dosyayı oku. Kuralların dışına çıkma. Kuralda olmayan bir şey gerekirse kullanıcıya sor. Kit değişirse `degisiklik-gunlugu.md` dosyasına yaz.

## Sık işler

{{8.1 cevabındaki işler, her biri tek satır: iş, ölçü, kısa not}}

## Araçlar

- Tasarım aracı: {{Canva / Figma / ...}}
- Canva Brand Kit: {{var (adı) / yok}}
```

Hızlı kitte haritada sadece var olan dosyalar yazılır.

## marka-ozu.md

```markdown
# Marka özü

## Amaç
{{marka neden var, hangi sorunu çözüyor}}

## Vizyon
{{3 yıl sonra nerede}}

## Değerler
| Değer | Bu ama şu değil | Pratikte |
|---|---|---|
| {{değer}} | {{ör. sakin ama sıkıcı değil}} | {{davranışa nasıl yansıyor}} |

## Konumlandırma
{{Hedef kitle}} için {{kategori}} içinde {{fark}} sunan marka. Çünkü {{kanıt}}.

## Rakipler ve fark
| Rakip | Onlar | Biz |
|---|---|---|
| {{rakip}} | {{kısa}} | {{kısa}} |

## Kişilik
{{marka bir insan olsa: yaşı, tarzı, nasıl konuşur}}

## Hikaye
{{3-5 cümle}}
```

## hedef-kitle.md

```markdown
# Hedef kitle

## Ana kitle
- Kim: {{yaş, meslek, yaşam tarzı}}
- Derdi: {{en büyük sorun}}
- Bizden beklediği: {{}}
- İtirazları: {{fiyat, güven, zaman...}} ve cevabımız: {{}}
- Nerede: {{kanallar}}

## İkincil kitle
{{varsa aynı yapı, yoksa "Yok."}}

## Persona
**{{İsim}}, {{yaş}}, {{meslek}}.** {{2-3 cümlelik gün tarifi ve markayla ilişkisi}}
```

## dil-kurallari.md

```markdown
# Dil kuralları

## Ses
- 3 kelimeyle: {{kelime 1}}, {{kelime 2}}, {{kelime 3}}
- Hitap: {{sen / siz}}
- Ton eksenleri: resmi-samimi {{}}, ciddi-esprili {{}}, sade-süslü {{}}, mesafeli-sıcak {{}}

## Kanala göre ton
| Kanal | Ton | Not |
|---|---|---|
| {{kanal}} | {{}} | {{}} |

## Cümle ve yazım
- Cümle başına en fazla {{N}} kelime, tek fikir.
- Başlık yazımı: {{büyük harf / küçük harf / ilk harf büyük}}
- Emoji: {{yok / sadece şunlar}}
- Ünlem: {{kullanılır / kullanılmaz}}

## Kelime listesi
| Kullanırız | Kullanmayız |
|---|---|
| {{}} | {{}} |

## Yasak kelimeler
- {{kelime}}

## CTA
- Ana CTA: "{{CTA}}"
- İkincil CTA: "{{varsa}}"
- Her tasarımda tek CTA. İki ayrı eylem istenmez.
- Kullanılmayacak CTA kalıpları: {{}}

## Slogan
{{slogan ya da "Yok."}}

## Örnekler
| Bizim gibi değil | Bizim gibi |
|---|---|
| "{{}}" | "{{}}" |
```

## gorsel-kurallar.md

```markdown
# Görsel kurallar

## Renkler
| Rol | Ad | HEX | RGB | Kullanım |
|---|---|---|---|---|
| Zemin | {{ad}} | {{#RRGGBB}} | {{r, g, b}} | {{}} |
| Ana renk | {{ad}} | {{#RRGGBB}} | {{r, g, b}} | {{}} |
| Metin | {{ad}} | {{#RRGGBB}} | {{r, g, b}} | {{}} |
| Vurgu | {{ad}} | {{#RRGGBB}} | {{r, g, b}} | {{sadece nerede}} |

Oran: zemin ~%60, ana renk ~%30, vurgu ~%10. Bu tablonun dışında renk kullanılmaz, fotoğraflar hariç.

## Kontrast notları
{{doğrulama betiğinin çıktısından: hangi çift gövde metni için uygun, hangisi sadece büyük yazı}}

## Yasak renk kullanımları
- {{ör. vurgu rengi zemin olarak kullanılmaz}}

## Yazı tipleri
| Rol | Font | Yedek | Ağırlık | Not |
|---|---|---|---|---|
| Başlık | {{}} | {{}} | {{}} | {{harf durumu}} |
| Gövde | {{}} | {{}} | {{}} | {{satır arası}} |

## Tip ölçeği
| Seviye | Dijital (px) | 1080 px sosyal görsel (px) |
|---|---|---|
| H1 | {{}} | {{}} |
| H2 | {{}} | {{}} |
| Gövde | {{}} | {{}} |
| Küçük | {{}} | {{}} |

## Boşluk ve hizalama
- Temel birim: {{8}} px
- Kenar boşluğu: kısa kenarın en az %{{N}}'i
- Boş alan: en az %{{N}}
- Hizalama: {{sola / ortaya}}
- Bir karede en fazla {{N}} metin bloğu
- Grid: {{kolon sayısı}}
```

## logo-kullanimi.md

```markdown
# Logo kullanımı

## Sürümler
| Sürüm | Dosya | Ne zaman |
|---|---|---|
| Ana, açık zemin için | `varliklar/logo-acik.png` | açık zeminli tasarımlar |
| Ana, koyu zemin için | `varliklar/logo-koyu.png` | koyu zeminli tasarımlar |
| {{simge / dikey}} | {{}} | {{}} |

## Boşluk alanı
{{ör. logonun çevresinde en az logo yüksekliğinin yarısı kadar boş alan}}

## En küçük boyut
- Dijital: {{N}} px genişlik
- Baskı: {{N}} mm genişlik

## Yerleşim
{{ör. sağ alt köşe, kenar boşluğunun içinde}}

## Yanlış kullanım
- {{ör. esnetmek}}
- {{ör. renk değiştirmek}}
- {{ör. gölge ya da efekt eklemek}}
```

## gorsel-dil.md

```markdown
# Görsel dil

## Kullanılır
- {{fotoğraf / illüstrasyon / tipografi}}

## Fotoğraf
- Işık: {{}}
- Renk: {{}}
- İnsan: {{}}
- Ortam: {{}}
- Kadraj: {{}}

## İllüstrasyon ve ikon
- {{stil, çizgi kalınlığı, dolgu ya da "Kullanılmaz."}}

## Grafik öğeler
- {{tekrar eden şekil, desen, çizgi ya da "Yok."}}

## Kullanılmaz
- {{ör. stok ikon yığını, mavi-mor gradyan, 3D render}}

## Görsel üretim promptu için kısa tarif
{{AI görsel üretiminde kullanılacak 1-2 cümlelik stil tarifi}}
```

## kanal-kurallari.md

```markdown
# Kanal kuralları

## Ölçüler
| Kanal | İş | Ölçü | Not |
|---|---|---|---|
| {{}} | {{}} | {{}} | {{}} |

## {{Kanal adı}}
- {{kanala özel kural}}
```

Her kanal için ayrı `##` başlık açılır.

## degisiklik-gunlugu.md

```markdown
# Değişiklik günlüğü

En yeni kayıt en üstte.

- {{YYYY-AA-GG}}: kit kuruldu ({{hızlı / detaylı}}).
```

## varliklar/README.md

```markdown
# Varlıklar

| Dosya | Ne | Nerede kullanılır |
|---|---|---|
| logo-koyu.png | açık renkli logo | koyu zeminli tasarımlar |
| logo-acik.png | koyu renkli logo | açık zeminli tasarımlar |

Örnek tasarımlar kopyalanmaz, sadece ton ve düzen için referanstır.
```

Logo adları için not: `logo-koyu` koyu zemine konan logodur, yani kendisi açık renktir.

---

## Doldurma kuralları

- HEX `#` ve 6 hane: `#1E3A2F`. RGB aynı rengin karşılığıdır, `kit_dogrula.py` uyuşmazlığı yakalar.
- Font adı araçtaki adıyla yazılır. Emin değilsen yanına "(tahmin)" ekle ve sor.
- Liste boşsa başlık silinmez, "Yok." yazılır.
- Kullanıcının vermediği kural eklenmez. Önerin varsa kapanış mesajında söylenir.
- Her dosya 150 satırın altında kalır.
