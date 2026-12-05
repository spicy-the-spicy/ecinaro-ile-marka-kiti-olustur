# BR(AI)N Lab Canva Marka Kiti

Claude'a Canva'yı bağlamak tek başına yetmez. "Bana bir indirim story'si yap" yazdığınızda gelen tasarım, internette gördüğümüz binlerce tasarımın ortalamasıdır. Sorun Canva'da değil, Claude'un sizin markanızı tanımamasında.

Bu skill markanızı Claude'a **dev bir PDF yerine küçük bir klasörle** öğretir. Klasörü de elle yazdırmaz: Claude size her mesajda tek soru sorarak mini bir mülakat yapar, cevapları dosyalara ayırır ve sonunda bunu kendi marka kiti skill'iniz olarak paketler. Sonra Canva'dan ne isterseniz o kurallarla üretilir.

30 Günde Claude serisinin 7. günü için hazırlandı.

## Neden klasör?

40 sayfalık marka PDF'ini sohbete attığınızda iki sorun çıkar. Story başlığı yazarken Claude kartvizit baskı ölçülerini de okur ve asıl kural kalabalıkta kaybolur. Yarın "artık başlıkta büyük harf yok" dediğinizde de koca PDF'i baştan düzenlemeniz gerekir.

Klasörde ise Claude önce haritaya bakar ve sadece o işin dosyasını okur:

```text
markaniz-marka-kiti/
├── SKILL.md               # harita: hangi işte hangi dosya okunur
├── dil-kurallari.md       # hitap, cümle boyu, yasak kelimeler, CTA
├── gorsel-kurallar.md     # HEX renkler, fontlar, boşluk, hizalama, logo
└── varliklar/
    ├── README.md
    ├── logo-koyu.png
    ├── logo-acik.png
    ├── ornek-brosur.png
    └── ornek-story.png
```

## Bu repoda ne var?

| Yol | Ne yapar |
|---|---|
| `brainlab-canva-marka-kiti/` | Kurucu skill. 4 mod: KUR, GÜNCELLE, CANVA'DA ÜRET, DENETLE |
| `brainlab-canva-marka-kiti/references/mulakat-akisi.md` | Soru bankası (22 soru), mülakat kuralları, bitiş şartı |
| `brainlab-canva-marka-kiti/references/dosya-sablonlari.md` | 4 dosyanın doldurulacak şablonları |
| `brainlab-canva-marka-kiti/references/canva-akisi.md` | Bağlayıcı kurulumu, ölçü tablosu, marka brief kalıbı, prompt kalıpları, dışa aktarma |
| `brainlab-canva-marka-kiti/references/kalite-kontrol.md` | 8 kırmızı, 8 sarı maddelik denetim listesi |
| `brainlab-canva-marka-kiti/references/ornek-diyalog.md` | Mülakat ve üretim için örnek konuşma |
| `brainlab-canva-marka-kiti/scripts/kit_dogrula.py` | Kiti doğrular: frontmatter, eksik dosya, doldurulmamış alan, HEX, renk kontrastı |
| `brainlab-canva-marka-kiti/scripts/kit_paketle.py` | Kiti claude.ai'ye yüklenecek zip'e çevirir |
| `ornek-kit/yaprak-kahve-marka-kiti/` | **Örnek** bitmiş kit. Yaprak Kahve kurgusal bir markadır |

## Kurulum

### 1. Canva bağlayıcısını açın

**claude.ai (web, masaüstü, mobil):** Settings (ya da Customize) > Connectors > Canva > Connect. Canva hesabınızla giriş yapın. Sohbette `+` menüsünden Canva'yı açın.

**Claude Code:**

```bash
claude mcp add --transport http canva https://mcp.canva.com/mcp
```

Sonra Claude Code içinde `/mcp` yazıp Canva için giriş yapın.

Canva Teams ya da Enterprise kullanıyorsanız yöneticinin Canva Admin panelinde üçüncü parti AI bağlayıcılarına izin vermiş olması gerekir.

### 2. Skill'i yükleyin

**claude.ai:**
1. Ayarlarda kod yürütmenin (Code execution and file creation) açık olduğundan emin olun.
2. Bu repoyu indirin (Code > Download ZIP) ve açın.
3. `brainlab-canva-marka-kiti` klasörünü zip'leyin. Ya da hazır betiği kullanın:
   ```bash
   python brainlab-canva-marka-kiti/scripts/kit_paketle.py brainlab-canva-marka-kiti --sadece-frontmatter
   ```
4. Customize > Skills > Upload skill ile `brainlab-canva-marka-kiti.zip` dosyasını yükleyin ve açın.

**Claude Code:**

```bash
git clone https://github.com/spicy-the-spicy/ecinaro-canva-marka-kiti.git
cp -r ecinaro-canva-marka-kiti/brainlab-canva-marka-kiti ~/.claude/skills/
```

Windows'ta hedef klasör `%USERPROFILE%\.claude\skills\` olur. Claude Code'u yeniden başlatın.

Claude'daki menü adları sürüme göre değişebilir. Bulamazsanız ayarlarda "Skills" ya da "Connectors" arayın.

## Kullanım

### Kit kurmak (KUR)

Elinizde ne varsa yükleyin: logo, eski broşür, beğendiğiniz bir story, eski marka PDF'i. Sonra:

```text
Markam için marka kiti kuralım.
```

Skill önce örneklerden gördüğünü özetler, sonra her mesajda tek soru sorar. 6-12 sorunun sonunda klasörü üretir, doğrular ve zip yapar. Bu zip'i de ayrı bir skill olarak yükleyin. Artık her sohbette markanızı tanır.

Skill'i yüklemeden denemek isterseniz bu promptu yapıştırabilirsiniz:

```text
Seninle markam için modüler bir marka kiti skill'i kuracağız. Tek seferde 20 soru sorma; beni tek tek soru sorarak mini bir mülakata sok. Önce yüklediğim örnek görselleri ve dokümanları incele, gördüğün renkleri, tipografiyi ve dili özetle. Sonra benden eksik bilgileri (hedef kitle, konuşma tonu, yasak kelimeler, kullanılacak ve kullanılmayacak görsel öğeler, ana CTA) her mesajda sadece 1 soru sorarak topla. Mülakat bitince bunları tek bir dev metin yerine şu klasör yapısında üret: SKILL.md (harita), dil-kurallari.md, gorsel-kurallar.md ve varliklar/ listesi. Son adımda bu klasörü Claude skill formatında paketle.
```

### Canva'da üretmek (CANVA'DA ÜRET)

```text
markaniz-marka-kiti skill'ini kullan ve Canva bağlayıcısı üzerinden yeni sezon atölyemiz için 2 sayfalık bir broşür ile 1 Instagram story oluştur. Metin ve görsel kurallarını klasörden oku. Taslaklar hazır olunca önizleme ve Canva düzenleme linkini ver.
```

Skill önce metni gösterir, onay alır, sonra Canva'ya HEX kodları, fontlar, boşluk ve yasaklarla birlikte tam bir brief yazar. Tasarım gelince kalite kontrol listesini çalıştırır.

### Kiti güncellemek (GÜNCELLE)

```text
Marka kitimizi güncelle: artık başlıklarda büyük harf kullanmıyoruz.
```

Sadece ilgili satır değişir. Yeni kural eskisiyle çelişirse skill size sorar.

### Denetlemek (DENETLE)

```text
Bu tasarım markamıza uygun mu? [Canva linki ya da görsel]
```

Her madde GEÇTİ, KALDI ya da KONTROL EDİLEMEDİ olarak işaretlenir.

## Betikler

Python 3.8+ yeterli, ek paket gerekmez.

```bash
# kiti doğrula
python brainlab-canva-marka-kiti/scripts/kit_dogrula.py ornek-kit/yaprak-kahve-marka-kiti

# kiti zip yap (önce doğrular, hata varsa paketlemez)
python brainlab-canva-marka-kiti/scripts/kit_paketle.py ornek-kit/yaprak-kahve-marka-kiti --cikti dist
```

Doğrulayıcı şunlara bakar: `name` küçük harf ve tire mi, `description` 1024 karakteri aşıyor mu, zorunlu dosyalar var mı, doldurulmamış `{{...}}` alanı kaldı mı, HEX kodları 6 haneli mi, `varliklar/README.md` içinde adı geçen dosyalar gerçekten var mı. Ayrıca kitteki renk çiftlerinin kontrast oranını yazar.

## Sınırlar

- Skill marka kuralı uydurmaz. Söylemediğiniz alan `BELİRSİZ` olarak işaretlenir.
- Canva'nın bağlayıcı araç adları ve Claude'un menüleri zamanla değişebilir.
- Font adı görselden kesin okunamaz. Skill bunu tahmin olarak söyler ve sorar.
- Skill hiçbir tasarımı sizin onayınız olmadan yayınlamaz ya da paylaşmaz.

## Lisans

MIT
