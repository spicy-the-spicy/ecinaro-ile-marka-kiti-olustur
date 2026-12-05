# ecinaro ile marka kiti oluştur

Claude'a "bana bir story yap" dediğinizde gelen iş, internette gördüğümüz binlerce tasarımın ortalamasıdır. Canva'yı ya da başka bir aracı bağlamak bunu hızlandırır ama düzeltmez. Çünkü Claude sizin markanızı tanımıyor.

Bu skill markanız için **detaylı bir marka kiti** kurar. Bunu dev bir PDF olarak değil, Claude'un her sohbette tanıyacağı küçük bir klasör olarak yapar. Klasörü de elle yazdırmaz: Claude size her mesajda tek soru sorarak aşamalı bir mülakat yapar ve cevapları dosyalara ayırır. Sonunda bu klasörü kendi marka kiti skill'iniz olarak paketler ve tek sayfalık bir marka rehberi çıkarır.

30 Günde Claude serisinin 7. günü için hazırlandı.

## Bir marka kitinin içinde ne olur?

Skill marka kitini 5 katmanda kurar. Her katman bir soruya cevap verir:

| Katman | Cevap verdiği soru | Dosyalar |
|---|---|---|
| 1. Strateji | Biz kimiz, kime konuşuyoruz? | `marka-ozu.md` (amaç, vizyon, değerler, konumlandırma, kişilik, hikaye, marka mimarisi), `hedef-kitle.md` (ana ve ikincil kitle, itirazlar ve cevaplar, müşteri yolculuğu) |
| 2. Mesaj | Ne söylüyoruz? | `mesaj-cercevesi.md` (değer önerisi, slogan, asansör konuşması, ana mesajlar, içerik sütunları, 25/50/100 kelimelik tanıtım metinleri, SSS) |
| 3. Sözel kimlik | Nasıl söylüyoruz? | `dil-kurallari.md` (ses, kanala göre ton, kelime listesi, yasaklar, CTA, örnekler), `yazim-kilavuzu.md` (büyük-küçük harf, sayı, tarih, para, noktalama, emoji, hashtag) |
| 4. Görsel kimlik | Nasıl görünüyoruz? | `gorsel-kurallar.md` (renk rolleri HEX ve RGB, kontrast, tipografi, tip ölçeği, boşluk, grid), `logo-kullanimi.md` (sürümler, boşluk alanı, en küçük boyut, profil fotoğrafı, ortak marka, yanlış kullanım), `gorsel-dil.md` (fotoğraf, ikon, grafik öğe, veri görselleştirme, AI görsel tarifi) |
| 5. Uygulama ve yönetim | Nerede, kim, nasıl değiştirir? | `kanal-kurallari.md` (ölçüler, sosyal profil standardı, kanal kuralları), `yonetim.md` (sahiplik, onay, dosya yerleri, sürüm), `degisiklik-gunlugu.md`, `varliklar/` |

Markanız gerektiriyorsa üstüne **modüller** eklenir:

| Modül | İçinde ne var |
|---|---|
| `hareket-ve-video.md` | Açılış ve kapanış, altyazı, müzik, geçişler, logo animasyonu |
| `sablonlar.md` | Şablon listesi, değişebilen ve kilitli alanlar |
| `baski-ve-ambalaj.md` | CMYK ve Pantone, kağıt, taşma payı, ambalajda zorunlu bilgiler |
| `dijital-arayuz.md` | Buton ve bağlantı renkleri, form ve hata mesajları, e-posta imzası |
| `musteri-iletisimi.md` | Cevap ilkeleri, hazır cevaplar, şikayet ve kriz dili |
| `yasal-kullanim.md` | Marka adı yazımı, tescil işareti, iş birliği ve AI etiketi (hukuki tavsiye değildir) |

### Üç seviye

| Seviye | Süre | İçerik |
|---|---|---|
| Hızlı | 5-10 dk | `SKILL.md`, `dil-kurallari.md`, `gorsel-kurallar.md`, `degisiklik-gunlugu.md`, `varliklar/` |
| Standart (önerilen) | 25-35 dk | 5 katmanın tamamı |
| Kapsamlı | 35-50 dk | Standart + en az 1 modül |

Skill marka türüne göre modül önerir (kişisel marka, kafe, e-ticaret, SaaS, ajans, etkinlik). Hızlı kit sonradan standarda, standart kit kapsamlıya büyütülebilir.

```text
markaniz-marka-kiti/
├── SKILL.md               # harita: hangi işte hangi dosya okunur
├── marka-ozu.md
├── hedef-kitle.md
├── mesaj-cercevesi.md
├── dil-kurallari.md
├── yazim-kilavuzu.md
├── gorsel-kurallar.md
├── logo-kullanimi.md
├── gorsel-dil.md
├── kanal-kurallari.md
├── yonetim.md
├── degisiklik-gunlugu.md
├── [modüller]             # sadece seçilenler
├── marka-rehberi.html     # betikle üretilen tek sayfalık rehber
└── varliklar/             # logolar, örnek tasarımlar ve her birinin nerede kullanıldığı
```

Neden klasör? 40 sayfalık bir PDF'i sohbete attığınızda Claude story başlığı yazarken kartvizit ölçülerini de okur ve asıl kural kalabalıkta kaybolur. Klasörde Claude önce haritaya bakar ve sadece o işin dosyasını açar. Her bilgi tek bir yerde durur. Yarın bir kural değişirse sadece tek bir satır değişir.

## Skill neler yapıyor?

| Mod | Ne yapar |
|---|---|
| **KUR** | Önce seviyeyi seçtirir, sonra 11 aşamalı mülakat yapar (öz, kitle, mesaj, dil, yazım, renk, tipografi, logo, görsel dil, kanallar ve yönetim, modüller). Her mesajda tek soru, her aşama sonunda özet ve onay. Karar veremediğiniz yerde 2-3 seçenek önerir. |
| **GÜNCELLE** | Sadece ilgili satırı değiştirir, çelişkiyi size sorar, günlüğe yazar. |
| **UYGULA** | Kitle tasarım ve metin üretir. Canva bağlıysa Canva'da, değilse brief olarak verir. |
| **DENETLE** | Kiti ya da bir tasarımı kontrol listesiyle denetler. |
| **REHBER** | Kitten renk örnekli, kontrast tablolu, logolu tek sayfalık HTML rehber çıkarır. |

## Bu repoda ne var?

| Yol | Ne yapar |
|---|---|
| `ecinaro-ile-marka-kiti-olustur/SKILL.md` | Kurucu skill, 5 katman, 3 seviye ve 5 mod |
| `ecinaro-ile-marka-kiti-olustur/references/marka-kiti-anatomisi.md` | Bir marka kitinin içinde ne olur: katmanlar, modüller, marka türüne göre öneriler |
| `ecinaro-ile-marka-kiti-olustur/references/mulakat-akisi.md` | 11 aşamalı soru bankası (67 numaralı soru ve 18 modül sorusu), seviyeye göre bitiş şartı |
| `ecinaro-ile-marka-kiti-olustur/references/tasarim-ilkeleri.md` | Renk rolleri, 60-30-10, kontrast, font eşleştirme, tip ölçeği, boşluk, logo ve ton ilkeleri |
| `ecinaro-ile-marka-kiti-olustur/references/dosya-sablonlari.md` | Hangi dosya hangi seviyede, şablon dizini ve doldurma kuralları |
| `ecinaro-ile-marka-kiti-olustur/references/sablonlar/` | 19 dosya şablonu: 13 çekirdek dosya ve 6 modül |
| `ecinaro-ile-marka-kiti-olustur/references/uygulama-akisi.md` | Marka brief kalıbı, Canva bağlayıcısı, diğer araçlar, ölçü tablosu, prompt kalıpları |
| `ecinaro-ile-marka-kiti-olustur/references/kalite-kontrol.md` | Kit için 21 madde, tasarım için 11 kırmızı ve 8 sarı madde |
| `ecinaro-ile-marka-kiti-olustur/references/ornek-diyalog.md` | Kurma, kapsamlıya büyütme ve üretim için örnek konuşma |
| `ecinaro-ile-marka-kiti-olustur/references/ornek-kit/yaprak-kahve-marka-kiti/` | Bitmiş kapsamlı **örnek** kit (2 modüllü). Yaprak Kahve kurgusal bir markadır. |
| `ecinaro-ile-marka-kiti-olustur/scripts/kit_dogrula.py` | Kiti doğrular |
| `ecinaro-ile-marka-kiti-olustur/scripts/kit_rehber.py` | Kitten HTML marka rehberi üretir |
| `ecinaro-ile-marka-kiti-olustur/scripts/kit_paketle.py` | Kiti claude.ai'ye yüklenecek zip'e çevirir |
| `ornek-rehber/yaprak-kahve-marka-rehberi.html` | Örnek kitten üretilmiş rehber. İndirip tarayıcıda açın. |

## Kurulum

### claude.ai
1. Ayarlarda kod yürütmenin (Code execution and file creation) açık olduğundan emin olun.
2. Bu repoyu indirin (Code > Download ZIP) ve açın.
3. `ecinaro-ile-marka-kiti-olustur` klasörünü zip'leyin. Ya da hazır betiği kullanın:
   ```bash
   python ecinaro-ile-marka-kiti-olustur/scripts/kit_paketle.py ecinaro-ile-marka-kiti-olustur --sadece-frontmatter
   ```
4. Customize > Skills > Upload skill ile `ecinaro-ile-marka-kiti-olustur.zip` dosyasını yükleyin ve açın.

### Claude Code
```bash
git clone https://github.com/spicy-the-spicy/ecinaro-ile-marka-kiti-olustur.git
cp -r ecinaro-ile-marka-kiti-olustur/ecinaro-ile-marka-kiti-olustur ~/.claude/skills/
```
Windows'ta hedef klasör `%USERPROFILE%\.claude\skills\` olur. Claude Code'u yeniden başlatın.

### Canva (isteğe bağlı)
Kitle Canva'da tasarım üretmek isterseniz:
- **claude.ai:** Settings (ya da Customize) > Connectors > Canva > Connect.
- **Claude Code:** `claude mcp add --transport http canva https://mcp.canva.com/mcp`, sonra `/mcp` ile giriş.

Claude'daki menü adları sürüme göre değişebilir. Bulamazsanız ayarlarda "Skills" ya da "Connectors" arayın.

## Kullanım

### Kit kurmak
Elinizde ne varsa yükleyin: logo, eski broşür, beğendiğiniz tasarımlar, sitenizin linki, eski marka PDF'i. Sonra:

```text
Markam için detaylı bir marka kiti kuralım.
```

Skill önce seviyeyi ve marka türünü sorar, örneklerden gördüğünü özetler, sonra aşama aşama her mesajda tek soru sorar. Sonunda klasörü üretir, doğrular, rehberi çıkarır ve zip yapar. Bu zip'i ayrı bir skill olarak yüklediğinizde Claude her sohbette markanızı tanır.

### Kitle üretmek
```text
markaniz-marka-kiti skill'ini kullan ve Canva'da aralık kampanyası için bir Instagram story hazırla. Önce metni göster.
```

### Güncellemek
```text
Marka kitimizi güncelle: artık başlıklarda büyük harf kullanmıyoruz.
```

### Denetlemek
```text
Bu tasarım markamıza uygun mu? [link ya da görsel]
```

## Betikler

Python 3.8+ yeterli, ek paket gerekmez.

```bash
# kiti doğrula (--seviye hizli | standart | kapsamli, varsayılan standart)
python ecinaro-ile-marka-kiti-olustur/scripts/kit_dogrula.py markaniz-marka-kiti --seviye standart

# tek sayfalık HTML rehber üret
python ecinaro-ile-marka-kiti-olustur/scripts/kit_rehber.py markaniz-marka-kiti

# zip yap (önce aynı seviyede doğrular, hata varsa paketlemez)
python ecinaro-ile-marka-kiti-olustur/scripts/kit_paketle.py markaniz-marka-kiti --seviye standart --cikti dist
```

Doğrulayıcı şunlara bakar: skill adı ve açıklama kuralları, seviyeye göre eksik dosya, kapsamlı kitte en az 1 modül, her dosyadaki zorunlu başlıklar, haritanın her dosyayı anması, doldurulmamış `{{...}}` alanları, `BELİRSİZ` alanlar, 6 haneli HEX, HEX ile RGB uyumu, tabloda olmayan renk, metin rengi ile zeminin kontrastı, vurgu rengi için "sadece büyük yazı" notu, varlık listesinde adı geçen dosyalar ve tarihli günlük kaydı.

Örnek kiti denemek için:
```bash
python ecinaro-ile-marka-kiti-olustur/scripts/kit_dogrula.py ecinaro-ile-marka-kiti-olustur/references/ornek-kit/yaprak-kahve-marka-kiti --seviye kapsamli
```
Beklenen sonuç: 0 hata, 5 uyarı. Uyarılar örnekte bilerek bırakılan `BELİRSİZ` alanlardır (matbaadan alınacak CMYK kodları, 100 kelimelik tanıtım metni, emoji kararı).
Örnek kitte harita `SKILL.ornek.md` adıyla durur. Kurucu skill'in içinde ikinci bir skill gibi görünmesin diye böyle. Paketlemek isterseniz kopyasında adını `SKILL.md` yapın.

## Sınırlar

- Skill marka kuralı uydurmaz. Söylemediğiniz alan `BELİRSİZ` olarak işaretlenir, önerileri dosyaya yazmadan ayrı söyler.
- Font adı görselden kesin okunamaz. Skill bunu tahmin olarak söyler ve sorar.
- Canva'nın araç adları ve Claude'un menüleri zamanla değişebilir.
- Skill hiçbir tasarımı sizin onayınız olmadan yayınlamaz, paylaşmaz ya da göndermez.

## Lisans

MIT
