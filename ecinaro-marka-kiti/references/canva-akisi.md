# Canva akışı

CANVA'DA ÜRET modunda okunur.

## 1. Bağlayıcı kurulumu

Resmi Canva bağlayıcısının adresi: `https://mcp.canva.com/mcp`

**claude.ai (web, masaüstü, mobil):**
1. Sol alttaki profil adına tıkla, Settings (bazı sürümlerde Customize) > Connectors bölümüne gir.
2. Listede Canva'yı bul ve Connect'e bas.
3. Açılan pencerede Canva hesabınla giriş yap ve izin ver.
4. Sohbette mesaj kutusunun altındaki `+` ya da araç menüsünden Canva'yı aç.

Canva Teams ya da Enterprise kullanıyorsan önce şunu kontrol et: yönetici, Canva Admin panelinde üçüncü parti AI bağlayıcılarına izin vermiş olmalı. İzin yoksa bağlantı hata verir.

**Claude Code:**
```bash
claude mcp add --transport http canva https://mcp.canva.com/mcp
```
Sonra Claude Code içinde `/mcp` yaz ve Canva için giriş yap.

Menü adları Claude sürümüne göre değişebilir. Bulamazsan ayarlarda "Connectors" ara.

## 2. Bağlayıcının işe yarayan araçları

Araç adları Canva'nın güncellemesiyle değişebilir. Aşağıdakiler bu skill yazılırken bağlayıcıda görülen adlardır.

| Araç | Ne için |
|---|---|
| `list-brand-kits` | Canva'daki Brand Kit'leri listeler. Varsa ID'si tasarıma verilir. |
| `create-design` | Brief'ten yeni tasarım üretir. `brief`, `format`, `brand_kit_id`, `references` alır. |
| `search-designs` | Var olan tasarımları bulur. |
| `upload-asset-from-url` | Logoyu ya da görseli Canva'ya yükler. Dönen ID `references` içine verilir. |
| `resize-design` | Tasarımı başka ölçüye uyarlar, orijinal değişmez. |
| `edit-design` | Var olan tasarımda metin ve öğe düzenler. |
| `get-export-formats` | Tasarımın hangi formatlarda dışa aktarılabildiğini söyler. |
| `export-design` | PDF, PNG, JPG, GIF, PPTX, MP4 olarak dışa aktarır. |

## 3. Akış (adım adım)

1. Kitin `gorsel-kurallar.md` ve `dil-kurallari.md` dosyalarını oku.
2. `list-brand-kits` ile Canva Brand Kit var mı bak. Birden fazla varsa kullanıcıya hangisi olduğunu sor.
3. Logo Canva'da yoksa ve dosya erişilebilir bir URL'deyse `upload-asset-from-url` ile yükle.
4. Metni yaz ve kullanıcıya göster. Onay gelmeden tasarıma geçme. İstisna: kullanıcı "direkt yap" dediyse.
5. Aşağıdaki marka brief kalıbıyla `create-design` çağır. `format` alanına yönü de yaz (ör. "Flyer (Portrait A4)"). Yön yazılmazsa tasarım kare çıkabilir.
6. Gelen tasarımı `kalite-kontrol.md` ile kontrol et.
7. Kırmızı madde varsa ya `edit-design` ile düzelt ya da brief'i sıkılaştırıp yeniden üret. En fazla 2 tur. Sonra kullanıcıya sor.
8. Önizleme ve düzenleme linkini ver.
9. Başka ölçü istenirse `resize-design` kullan.
10. Dışa aktarma istenirse önce `get-export-formats`, sonra `export-design`.

## 4. Ölçü tablosu

| İş | Ölçü (px) | Oran | Canva format adı (örnek) |
|---|---|---|---|
| Instagram story / reels kapağı | 1080 x 1920 | 9:16 | Instagram Story |
| Instagram post (dikey) | 1080 x 1350 | 4:5 | Instagram Post (Portrait) |
| Instagram post (kare) | 1080 x 1080 | 1:1 | Instagram Post (Square) |
| LinkedIn görsel post | 1200 x 627 | ~1.91:1 | LinkedIn Post |
| X (Twitter) görsel | 1600 x 900 | 16:9 | Twitter Post |
| YouTube kapak (thumbnail) | 1280 x 720 | 16:9 | YouTube Thumbnail |
| Sunum | 1920 x 1080 | 16:9 | Presentation |
| Broşür / el ilanı A4 dikey | 210 x 297 mm | | Flyer (Portrait A4) |
| A5 el ilanı | 148 x 210 mm | | A5 Flyer |

Platformların önerdiği ölçüler zamanla değişebilir. Emin olmak gerekiyorsa platformun güncel yardım sayfasına bak.

**Güvenli alan:** Story'de üstte ve altta yaklaşık 250 px'e önemli metin ya da CTA koyma. Bu bölgeyi profil adı ve cevap kutusu kapatır.

## 5. Marka brief kalıbı

`create-design` için `brief` alanına bunu doldur. Kural yazılmayan yer Canva'nın ortalamasıyla dolar, o yüzden hepsini yaz.

```text
[İŞ] {{ne}} için {{format ve ölçü}}.
[AMAÇ] {{izleyici ne yapsın / ne hissetsin}}.
[METİN, AYNEN KULLAN]
Başlık: "{{başlık}}"
Alt satır: "{{alt satır}}"
CTA: "{{CTA}}"
[RENKLER] Arka plan {{#HEX}}. Başlık {{#HEX}}. Gövde {{#HEX}}. Vurgu sadece CTA'da {{#HEX}}. Başka renk kullanma.
[FONTLAR] Başlık {{font}}, {{ağırlık}}, {{harf durumu}}. Gövde {{font}}.
[DÜZEN] {{hizalama}}. En az %{{N}} boş alan. En fazla {{N}} metin bloğu. Logo {{yer}}.
[GÖRSEL] {{fotoğraf / illüstrasyon / sadece tipografi}}: {{tarif}}.
[YASAK] {{gradyan, stok ikon, 3D, emoji vb.}}.
```

## 6. Prompt kalıpları (kullanıcı için)

Kit kurulduktan sonra kullanıcı bunları yazabilir:

- **Yeni tasarım:** `{{marka}}-marka-kiti skill'ini kullan. Canva'da {{iş}} için {{ölçü}} bir tasarım üret. Ana mesaj: {{mesaj}}. Önce metni göster, onaylayınca tasarla.`
- **Çoklu platform:** `Bu Canva tasarımını {{marka}} kurallarını bozmadan Instagram story, kare post ve LinkedIn ölçüsüne uyarla. Her birinin linkini ver.`
- **Var olanı düzelt:** `Şu Canva tasarımını {{marka}} kitine göre denetle ve kalan maddeleri düzelt: {{link}}`
- **Seri:** `{{konu}} için 5 sayfalık Instagram carousel üret. Her sayfada tek fikir, son sayfada CTA. Kurallar kitten.`
- **Sunum:** `Şu taslaktan {{N}} slaytlık sunum yap. Her slaytın başlığı {{marka}} dil kurallarına uysun: {{taslak}}`

## 7. Dışa aktarma

| İhtiyaç | Format | Not |
|---|---|---|
| Sosyal medya | PNG | Metin keskin kalır. Fotoğraf ağırlıklıysa JPG daha küçük olur. |
| Baskı | PDF | Baskı için `pro` kalite seç. |
| Sunum | PPTX ya da PDF | PPTX düzenlenebilir, font farkı olabilir. |
| Hareketli | MP4 ya da GIF | Sadece animasyonlu tasarımda. |

Dışa aktarma linki geçicidir. Kullanıcıya dosyayı indirmesini söyle.

## 8. Sık hatalar

- **Tasarım kare çıktı:** `format` yönsüz yazıldı. "Portrait" ya da "Landscape" ekle.
- **Renkler tuttu ama font tutmadı:** Font Canva'da yok. `gorsel-kurallar.md` içindeki yedek fontu brief'e yaz.
- **Metin değişmiş:** Brief'e "AYNEN KULLAN" yazılmamış. Metni tırnak içinde ver.
- **Bağlantı hatası:** Bağlayıcıdan çıkış yapıp yeniden bağlan. Takım hesabıysa yönetici izni kontrol edilir.
