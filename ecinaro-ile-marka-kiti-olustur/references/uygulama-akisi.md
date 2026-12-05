# Uygulama akışı

UYGULA modunda okunur. Kit kurulduktan sonra onunla tasarım ve metin üretmenin yolu. Kitin kendi `kanal-kurallari.md` dosyası bu dosyadaki genel bilgilerden önce gelir.

## 1. Genel akış

1. Haritadan işin dosyalarını seç ve oku.
2. İşi netleştir: kanal ve ölçü, amaç, ana mesaj, CTA. Eksikse tek soru sor.
3. Metni yaz ve göster. Onay gelmeden tasarıma geçme. Kullanıcı "direkt yap" dediyse geç.
4. Aracı seç (aşağıda).
5. Marka brief kalıbıyla brief yaz.
6. Çıkan işi `kalite-kontrol.md` iş listesiyle kontrol et. Kırmızı madde varsa en fazla 2 düzeltme turu yap, sonra kullanıcıya sor.
7. Önizleme ve düzenleme linkini ver. Onaysız yayınlama, paylaşma, gönderme.

## 2. Marka brief kalıbı

Her araçta aynı kalıp kullanılır. Kural yazılmayan yer aracın ortalamasıyla dolar, o yüzden hepsini yaz.

```text
[İŞ] {{ne}} için {{kanal, ölçü, yön}}.
[AMAÇ] {{izleyici ne yapsın ya da ne hissetsin}}.
[METİN, AYNEN KULLAN]
Başlık: "{{başlık}}"
Alt satır: "{{alt satır}}"
CTA: "{{CTA}}"
[RENKLER] Zemin {{#HEX}}. Başlık {{#HEX}}. Gövde {{#HEX}}. Vurgu sadece {{nerede}} {{#HEX}}. Başka renk kullanma.
[FONTLAR] Başlık {{font}}, {{ağırlık}}, {{harf durumu}}, yaklaşık {{px}}. Gövde {{font}}, yaklaşık {{px}}.
[DÜZEN] {{hizalama}}. Kenar boşluğu {{}}. En az %{{N}} boş alan. En fazla {{N}} metin bloğu. Logo {{yer}}, {{koyu/açık sürüm}}.
[GÖRSEL] {{gorsel-dil.md'den kısa tarif}}.
[YASAK] {{gorsel-dil.md "Kullanılmaz" listesi}}.
```

## 3. Canva

### Bağlayıcı kurulumu
Resmi Canva bağlayıcısının adresi: `https://mcp.canva.com/mcp`

- **claude.ai:** Settings (bazı sürümlerde Customize) > Connectors > Canva > Connect. Canva hesabıyla giriş yap. Sohbette `+` menüsünden Canva'yı aç.
- **Claude Code:** `claude mcp add --transport http canva https://mcp.canva.com/mcp` komutundan sonra `/mcp` yazıp Canva için giriş yap.
- Canva Teams ya da Enterprise'da yöneticinin üçüncü parti AI bağlayıcılarına izin vermiş olması gerekir.

### İşe yarayan araçlar
Araç adları Canva'nın güncellemesiyle değişebilir. Aşağıdakiler bu skill yazılırken bağlayıcıda görülen adlardır.

| Araç | Ne için |
|---|---|
| `list-brand-kits` | Canva Brand Kit'leri listeler. Varsa ID'si tasarıma verilir. |
| `create-design` | Brief'ten yeni, düzenlenebilir tasarım üretir. `brief`, `format`, `brand_kit_id`, `references` alır. Sunumda `outline` da alır. |
| `generate-image` | Tek bir resim, illüstrasyon ya da ikon üretir. Düzenlenebilir sayfa değil. |
| `upload-asset-from-url` | Logoyu ya da görseli Canva'ya yükler. Dönen ID `references` içine verilir. |
| `search-designs` | Var olan tasarımları bulur. |
| `resize-design` | Tasarımı başka ölçüye uyarlar, orijinal değişmez. |
| `edit-design` | Var olan tasarımda metin ve öğe düzenler. |
| `get-export-formats`, `export-design` | Dışa aktarma: PDF, PNG, JPG, GIF, PPTX, MP4. |

### Canva'ya özel notlar
- **Tasarım mı, resim mi?** Kullanıcı "görsel", "resim", "illüstrasyon" derse Canva tasarım yerine tek resim aracına gidebilir. Düzenlenebilir bir sayfa isteniyorsa "Canva'da düzenlenebilir bir {{post / story / broşür}} tasarımı" diye açıkça yaz.
- **Format yönü:** `format` alanına yönü de yaz (ör. "Flyer (Portrait A4)"). Yön yazılmazsa tasarım kare çıkabilir.
- **Sunum:** `outline` alanını kullan. Her slayt için başlık ve 1 cümlelik açıklama ver. Slayt başlıkları `dil-kurallari.md` kurallarına uyar. Outline'ı önce kullanıcıya onaylat.
- **Brand Kit:** Kullanıcının Canva Brand Kit'i varsa `brand_kit_id` ver. Yine de brief içinde renk ve fontları yaz, çünkü Brand Kit kullanımı tüm kuralları taşımaz.
- **Çoklu ölçü:** Başka ölçü istenirse sıfırdan üretme, `resize-design` kullan ve sonucu yeniden kontrol et.

## 4. Diğer araçlar

- **Figma, Adobe ya da başka bir araç:** Bağlayıcı yoksa brief'i ve metni kopyalanabilir blok olarak ver. Kullanıcı tasarımı kendisi yapar, sonra DENETLE modu çalışır.
- **AI görsel üretimi:** `gorsel-dil.md` içindeki "Görsel üretim promptu için kısa tarif" satırını prompta ekle. Renkleri HEX ile değil, isim ve tonla tarif et (ör. "derin orman yeşili, krem"), çünkü görsel modelleri HEX'i tam tutturmayabilir.
- **Metin işi (caption, e-posta, site):** Sadece `dil-kurallari.md` ve gerekiyorsa `hedef-kitle.md` okunur.

## 5. Genel ölçü tablosu

Kitin `kanal-kurallari.md` dosyası yoksa ya da eksikse bu tablodan öner.

| İş | Ölçü | Oran |
|---|---|---|
| Instagram story, reels kapağı | 1080 x 1920 px | 9:16 |
| Instagram post, carousel (dikey) | 1080 x 1350 px | 4:5 |
| Instagram post (kare) | 1080 x 1080 px | 1:1 |
| LinkedIn görsel post | 1200 x 627 px | ~1.91:1 |
| X görsel | 1600 x 900 px | 16:9 |
| YouTube kapak | 1280 x 720 px | 16:9 |
| Sunum | 1920 x 1080 px | 16:9 |
| A4 broşür | 210 x 297 mm | |
| A5 el ilanı | 148 x 210 mm | |

Platformların önerdiği ölçüler zamanla değişebilir. Emin olmak gerekiyorsa platformun güncel yardım sayfasına bak.

**Story güvenli alanı:** Üstte ve altta yaklaşık 250 px'e önemli metin ya da CTA koyma. Bu bölgeyi profil adı ve cevap kutusu kapatır.

## 6. Kullanıcı için prompt kalıpları

- **Yeni tasarım:** `{{marka}}-marka-kiti skill'ini kullan. {{kanal}} için {{iş}} hazırla. Ana mesaj: {{mesaj}}. Önce metni göster, onaylayınca tasarla.`
- **Çoklu kanal:** `Bu tasarımı {{marka}} kurallarını bozmadan Instagram story, kare post ve LinkedIn ölçüsüne uyarla. Her birinin linkini ver.`
- **Carousel:** `{{konu}} için 5 sayfalık carousel üret. Her sayfada tek fikir, son sayfada CTA. Kurallar kitten.`
- **Sunum:** `Şu taslaktan {{N}} slaytlık sunum yap. Önce slayt başlıklarını göster: {{taslak}}`
- **Metin:** `{{marka}} diliyle şu ürün için 3 caption seçeneği yaz: {{ürün}}`
- **Denetim:** `Şu işi {{marka}} kitine göre denetle ve kalan maddeleri düzelt: {{link ya da görsel}}`

## 7. Dışa aktarma

| İhtiyaç | Format | Not |
|---|---|---|
| Sosyal medya | PNG | Metin keskin kalır. Fotoğraf ağırlıklıysa JPG daha küçük olur. |
| Baskı | PDF | Yüksek kalite seç. |
| Sunum | PPTX ya da PDF | PPTX düzenlenebilir, font farkı olabilir. |
| Hareketli | MP4 ya da GIF | Sadece animasyonlu tasarımda. |

Dışa aktarma linkleri geçici olabilir. Kullanıcıya dosyayı indirmesini söyle.
