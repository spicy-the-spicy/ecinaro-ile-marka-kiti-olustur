# ecinaro ile marka kiti oluştur

Claude'a "bana bir story yap" dediğinizde gelen iş, internette gördüğümüz binlerce tasarımın ortalamasıdır. Canva'yı ya da başka bir aracı bağlamak bunu hızlandırır ama düzeltmez. Çünkü Claude sizin markanızı tanımıyor.

Bu skill markanız için **detaylı bir marka kiti** kurar. Bunu dev bir PDF olarak değil, Claude'un her sohbette tanıyacağı küçük bir klasör olarak yapar. Klasörü de elle yazdırmaz: Claude size her mesajda tek soru sorarak aşamalı bir mülakat yapar ve cevapları dosyalara ayırır. Sonunda bu klasörü kendi marka kiti skill'iniz olarak paketler ve tek sayfalık bir marka rehberi çıkarır.

30 Günde Claude serisinin 7. günü için hazırlandı.

## Kurulan kit

```text
markaniz-marka-kiti/
├── SKILL.md               # harita: hangi işte hangi dosya okunur
├── marka-ozu.md           # amaç, vizyon, değerler, konumlandırma, kişilik, hikaye
├── hedef-kitle.md         # ana ve ikincil kitle, itirazlar, persona
├── dil-kurallari.md       # ses, kanala göre ton, kelime listesi, yasaklar, CTA, örnekler
├── gorsel-kurallar.md     # renk rolleri (HEX, RGB), kontrast, tipografi, tip ölçeği, boşluk, grid
├── logo-kullanimi.md      # sürümler, boşluk alanı, en küçük boyut, yanlış kullanımlar
├── gorsel-dil.md          # fotoğraf, ikon, grafik öğeler, yasaklar, AI görsel tarifi
├── kanal-kurallari.md     # Instagram, LinkedIn, sunum, baskı, e-posta: ölçü ve kural
├── degisiklik-gunlugu.md  # tarihli değişiklik kaydı
├── marka-rehberi.html     # betikle üretilen tek sayfalık rehber
└── varliklar/             # logolar, örnek tasarımlar ve her birinin nerede kullanıldığı
```

Neden klasör? 40 sayfalık bir PDF'i sohbete attığınızda Claude story başlığı yazarken kartvizit ölçülerini de okur ve asıl kural kalabalıkta kaybolur. Klasörde Claude önce haritaya bakar ve sadece o işin dosyasını açar. Yarın bir kural değişirse de sadece tek bir satır değişir.

Zamanınız azsa **hızlı kit** kurulur: SKILL.md, dil-kurallari.md, gorsel-kurallar.md, degisiklik-gunlugu.md ve varliklar/. Hızlı kit sonradan detaylı kite büyütülebilir.

## Skill neler yapıyor?

| Mod | Ne yapar |
|---|---|
| **KUR** | 8 aşamalı mülakat (öz, kitle, dil, renk, tipografi, logo, görsel dil, kanallar). Her mesajda tek soru, her aşama sonunda özet ve onay. Karar veremediğiniz yerde 2-3 seçenek önerir. |
| **GÜNCELLE** | Sadece ilgili satırı değiştirir, çelişkiyi size sorar, günlüğe yazar. |
| **UYGULA** | Kitle tasarım ve metin üretir. Canva bağlıysa Canva'da, değilse brief olarak verir. |
| **DENETLE** | Kiti ya da bir tasarımı kontrol listesiyle denetler. |
| **REHBER** | Kitten renk örnekli, kontrast tablolu, logolu tek sayfalık HTML rehber çıkarır. |

## Bu repoda ne var?

| Yol | Ne yapar |
|---|---|
| `ecinaro-ile-marka-kiti-olustur/SKILL.md` | Kurucu skill ve 5 mod |
| `ecinaro-ile-marka-kiti-olustur/references/mulakat-akisi.md` | 8 aşamalı soru bankası (49 soru), hızlı ve detaylı kit için bitiş şartı |
| `ecinaro-ile-marka-kiti-olustur/references/tasarim-ilkeleri.md` | Renk rolleri, 60-30-10, kontrast, font eşleştirme, tip ölçeği, boşluk, logo ve ton ilkeleri |
| `ecinaro-ile-marka-kiti-olustur/references/dosya-sablonlari.md` | Kitin 10 dosyası için doldurulacak şablonlar |
| `ecinaro-ile-marka-kiti-olustur/references/uygulama-akisi.md` | Marka brief kalıbı, Canva bağlayıcısı, diğer araçlar, ölçü tablosu, prompt kalıpları |
| `ecinaro-ile-marka-kiti-olustur/references/kalite-kontrol.md` | Kit için 12, tasarım için 9 kırmızı ve 8 sarı maddelik liste |
| `ecinaro-ile-marka-kiti-olustur/references/ornek-diyalog.md` | Mülakat ve üretim için örnek konuşma |
| `ecinaro-ile-marka-kiti-olustur/references/ornek-kit/yaprak-kahve-marka-kiti/` | Bitmiş detaylı **örnek** kit. Yaprak Kahve kurgusal bir markadır. |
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

Skill önce örneklerden gördüğünü özetler, sonra 8 aşamada her mesajda tek soru sorar. Sonunda klasörü üretir, doğrular, rehberi çıkarır ve zip yapar. Bu zip'i ayrı bir skill olarak yüklediğinizde Claude her sohbette markanızı tanır.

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
# kiti doğrula (hızlı kit için --hizli)
python ecinaro-ile-marka-kiti-olustur/scripts/kit_dogrula.py markaniz-marka-kiti

# tek sayfalık HTML rehber üret
python ecinaro-ile-marka-kiti-olustur/scripts/kit_rehber.py markaniz-marka-kiti

# zip yap (önce doğrular, hata varsa paketlemez)
python ecinaro-ile-marka-kiti-olustur/scripts/kit_paketle.py markaniz-marka-kiti --cikti dist
```

Doğrulayıcı şunlara bakar: skill adı ve açıklama kuralları, kit türüne göre eksik dosya, her dosyadaki zorunlu başlıklar, haritanın her dosyayı anması, doldurulmamış `{{...}}` alanları, `BELİRSİZ` alanlar, 6 haneli HEX, HEX ile RGB uyumu, tabloda olmayan renk, metin rengi ile zeminin kontrastı, vurgu rengi için "sadece büyük yazı" notu, varlık listesinde adı geçen dosyalar ve tarihli günlük kaydı.

Örnek kiti denemek için:
```bash
python ecinaro-ile-marka-kiti-olustur/scripts/kit_dogrula.py ecinaro-ile-marka-kiti-olustur/references/ornek-kit/yaprak-kahve-marka-kiti
```
Örnek kitte harita `SKILL.ornek.md` adıyla durur. Kurucu skill'in içinde ikinci bir skill gibi görünmesin diye böyle. Paketlemek isterseniz kopyasında adını `SKILL.md` yapın.

## Sınırlar

- Skill marka kuralı uydurmaz. Söylemediğiniz alan `BELİRSİZ` olarak işaretlenir, önerileri dosyaya yazmadan ayrı söyler.
- Font adı görselden kesin okunamaz. Skill bunu tahmin olarak söyler ve sorar.
- Canva'nın araç adları ve Claude'un menüleri zamanla değişebilir.
- Skill hiçbir tasarımı sizin onayınız olmadan yayınlamaz, paylaşmaz ya da göndermez.

## Lisans

MIT
