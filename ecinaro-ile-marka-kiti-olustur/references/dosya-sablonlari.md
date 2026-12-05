# Dosya şablonları

KUR ve GÜNCELLE modlarında okunur. Her kit dosyasının şablonu `sablonlar/` klasöründe ayrı bir dosyadır. Sadece kurulan seviyenin ve seçilen modüllerin şablonlarını aç.

## Şablon haritası

| Kit dosyası | Şablon | Hızlı | Standart | Kapsamlı |
|---|---|---|---|---|
| `SKILL.md` | `sablonlar/harita-SKILL.md` | ✓ | ✓ | ✓ |
| `dil-kurallari.md` | `sablonlar/dil-kurallari.md` | ✓ | ✓ | ✓ |
| `gorsel-kurallar.md` | `sablonlar/gorsel-kurallar.md` | ✓ | ✓ | ✓ |
| `degisiklik-gunlugu.md` | `sablonlar/degisiklik-gunlugu.md` | ✓ | ✓ | ✓ |
| `varliklar/README.md` | `sablonlar/varliklar-README.md` | ✓ | ✓ | ✓ |
| `marka-ozu.md` | `sablonlar/marka-ozu.md` | | ✓ | ✓ |
| `hedef-kitle.md` | `sablonlar/hedef-kitle.md` | | ✓ | ✓ |
| `mesaj-cercevesi.md` | `sablonlar/mesaj-cercevesi.md` | | ✓ | ✓ |
| `yazim-kilavuzu.md` | `sablonlar/yazim-kilavuzu.md` | | ✓ | ✓ |
| `logo-kullanimi.md` | `sablonlar/logo-kullanimi.md` | | ✓ | ✓ |
| `gorsel-dil.md` | `sablonlar/gorsel-dil.md` | | ✓ | ✓ |
| `kanal-kurallari.md` | `sablonlar/kanal-kurallari.md` | | ✓ | ✓ |
| `yonetim.md` | `sablonlar/yonetim.md` | | ✓ | ✓ |
| Modül: `hareket-ve-video.md` | `sablonlar/hareket-ve-video.md` | | | seçilirse |
| Modül: `sablonlar.md` | `sablonlar/sablonlar.md` | | | seçilirse |
| Modül: `baski-ve-ambalaj.md` | `sablonlar/baski-ve-ambalaj.md` | | | seçilirse |
| Modül: `dijital-arayuz.md` | `sablonlar/dijital-arayuz.md` | | | seçilirse |
| Modül: `musteri-iletisimi.md` | `sablonlar/musteri-iletisimi.md` | | | seçilirse |
| Modül: `yasal-kullanim.md` | `sablonlar/yasal-kullanim.md` | | | seçilirse |

Kapsamlı kitte en az 1 modül olur. Her modül kitin haritasına bir satır olarak eklenir.

## Klasör adı

- Küçük harf, rakam ve tire. Türkçe karakter yok (`ş` yerine `s`).
- `<marka-slug>-marka-kiti` biçimi önerilir.
- Skill adı klasör adıyla aynı olur. Skill adında "claude" ve "anthropic" kelimeleri kullanılmaz.

## Doldurma kuralları

1. `{{...}}` ile yazılan her yer mülakat cevabıyla doldurulur. Doğrulama betiği dolmamış `{{...}}` bulursa hata verir.
2. **`##` başlıklarını şablondaki gibi bırak.** Doğrulama betiği zorunlu başlıkları adıyla arar. Başlığın altına satır, tablo ya da yeni başlık eklemek serbest.
3. Cevabı olmayan alan silinmez. `BELİRSİZ: <ne eksik>` yazılır.
4. Bir liste ya da alan kullanıcıda yoksa "Yok." ya da "Kullanılmaz." yazılır. Bu, belirsizden farklıdır: kullanıcı açıkça "yok" demiştir.
5. Kullanıcının vermediği kural eklenmez. Önerin varsa kapanış mesajında "öneri" diye söylenir.
6. HEX `#` ve 6 hane: `#1E3A2F`. RGB aynı rengin karşılığıdır, betik uyuşmazlığı yakalar.
7. Bir renk `gorsel-kurallar.md` tablosunda yoksa hiçbir dosyada kullanılmaz.
8. CMYK ve Pantone tahmin edilmez. Kullanıcı vermediyse `BELİRSİZ` yazılır.
9. Font adı araçtaki adıyla yazılır. Emin değilsen yanına "(tahmin)" ekle ve sor.
10. Hızlı kitte `yazim-kilavuzu.md` yoksa başlık yazımı, emoji ve ünlem kuralı `dil-kurallari.md` içinde `## Cümle` başlığının altına yazılır.
11. Haritadaki tablo sadece kitte gerçekten olan dosyaları anar.
12. Her dosya 150 satırın altında kalır. Uzarsa ikiye bölünür ve haritaya eklenir.
13. Bilgi tek yerde durur. Aynı kural iki dosyaya yazılmaz, diğer dosya ona işaret eder (ör. "baskı kodları `baski-ve-ambalaj.md` içinde").
