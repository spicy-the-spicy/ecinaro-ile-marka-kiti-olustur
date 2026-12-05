# Marka kitinin anatomisi

Bu dosya skill'in planıdır: bir marka kitinin içinde ne olur, her parça neden var ve Claude onu hangi işte kullanır. KUR modunda kapsam seçilirken ve DENETLE modunda "eksik ne var" sorusunda okunur.

Bir marka kiti 5 katmandan oluşur. Her katman bir soruya cevap verir:

| Katman | Soru | Dosyalar |
|---|---|---|
| 1. Strateji | Biz kimiz, neden varız, kime konuşuyoruz? | `marka-ozu.md`, `hedef-kitle.md` |
| 2. Mesaj | Ne söylüyoruz? | `mesaj-cercevesi.md` |
| 3. Sözel kimlik | Nasıl söylüyoruz? | `dil-kurallari.md`, `yazim-kilavuzu.md` |
| 4. Görsel kimlik | Nasıl görünüyoruz? | `gorsel-kurallar.md`, `logo-kullanimi.md`, `gorsel-dil.md` |
| 5. Uygulama ve yönetim | Nerede, hangi ölçüde, kim onaylar? | `kanal-kurallari.md`, `yonetim.md`, `degisiklik-gunlugu.md`, `varliklar/`, modüller |

Strateji olmadan dil ve görsel keyfi seçilir. Mesaj olmadan her tasarım başka bir şey söyler. Uygulama katmanı olmadan kurallar kağıtta kalır.

## Parça parça içerik

### 1. Strateji

**marka-ozu.md**
- Amaç: marka neden var, hangi sorunu çözüyor
- Vizyon: birkaç yıl sonra nerede
- Değerler: her biri "bu ama şu değil" sınırıyla ve pratikte neye dönüştüğüyle
- Konumlandırma cümlesi: kime, hangi kategoride, ne farkla, hangi kanıtla
- Rakipler ve fark
- Kişilik: marka bir insan olsa
- Hikaye: nasıl başladı
- Marka mimarisi: alt markalar, ürün adları, adlandırma kuralı (varsa)

Claude bunu ne zaman kullanır: markayı ilk kez tanırken, uzun içerikte, kampanya fikri üretirken, iki seçenek arasında kalınca "hangisi markaya daha yakın" diye karar verirken.

**hedef-kitle.md**
- Ana ve ikincil kitle: kim, derdi, beklentisi, nerede
- İtirazlar ve cevaplar
- Persona: 1-2 tane, kısa
- Müşteri yolculuğu: tanıma, düşünme, satın alma, sadakat aşamalarında ne duymak istiyor

Claude bunu ne zaman kullanır: metnin kime yazıldığını seçerken, itiraza cevap veren içerikte, reklam metninde.

### 2. Mesaj

**mesaj-cercevesi.md**
- Değer önerisi: tek cümle
- Slogan (tagline)
- Asansör konuşması: 10 saniyelik ve 30 saniyelik
- Ana mesajlar: 3-4 tane, her birinin kanıtı (rakam, örnek, yorum)
- İçerik sütunları: markanın sürekli konuştuğu 3-5 konu ve konuşmadığı konular
- Hazır tanıtım metinleri (boilerplate): 25, 50 ve 100 kelimelik "hakkımızda"
- Sık sorulan sorular ve kısa cevapları

Claude bunu ne zaman kullanır: bio, hakkımızda, sunum açılışı, basın metni, içerik takvimi, "bu ay ne paylaşalım" sorusu.

### 3. Sözel kimlik

**dil-kurallari.md** (ses ve ton)
- Ses: 3 kelime, hitap, ton eksenleri
- Kanala ve duruma göre ton: Instagram, e-posta, LinkedIn, müşteri şikayeti, kriz
- Kelime listesi: kullanırız ve kullanmayız
- Yasak kelimeler
- CTA: ana, ikincil, kullanılmayacak kalıplar
- Önce/sonra örnekler

**yazim-kilavuzu.md** (mekanik kurallar)
- Büyük ve küçük harf: başlık, ürün adı, marka adı
- Sayılar, tarih, saat, para birimi, yüzde yazımı
- Noktalama: ünlem, üç nokta, tırnak, tire
- Kısaltmalar ve teknik terimler: hangisi İngilizce kalır
- Emoji ve hashtag kuralı
- Kapsayıcı dil

Neden ikiye ayrı? Ses markanın kişiliğidir ve az değişir. Yazım kılavuzu mekanik bir listedir ve en çok burada hata çıkar. Claude kısa bir caption yazarken ikisine birden ihtiyaç duyar, ama bir tarihin yazımını kontrol ederken sadece kılavuza bakar.

### 4. Görsel kimlik

**gorsel-kurallar.md**
- Renk paleti: rol, ad, HEX, RGB (baskı varsa CMYK, Pantone)
- Renk oranı (ör. 60-30-10), açık ve koyu tonlar (tint ve shade), koyu tema
- Kontrast notları ve yasak renk eşleşmeleri
- Yazı tipleri: rol, yedek font, ağırlık, lisans notu
- Tip ölçeği: dijital ve 1080 px sosyal görsel için
- Boşluk sistemi, kenar boşluğu, grid, hizalama

**logo-kullanimi.md**
- Sürümler: ana, dikey, simge, tek renk koyu ve açık
- Boşluk alanı, en küçük boyut (dijital px, baskı mm)
- Yerleşim kuralı
- Profil fotoğrafı ve favicon kullanımı
- Ortak marka (co-branding) yerleşimi
- Yanlış kullanımlar

**gorsel-dil.md**
- Fotoğraf: ışık, renk, insan, ortam, kadraj
- İllüstrasyon ve ikon stili
- Grafik öğeler: desen, şekil, çizgi
- Veri görselleştirme: grafik renkleri ve sırası
- Kullanılmayacak öğeler
- AI görsel üretimi için kısa stil tarifi

### 5. Uygulama ve yönetim

**kanal-kurallari.md**
- Her kanal için ölçü tablosu
- Kanala özel kurallar: carousel yapısı, story güvenli alanı, e-posta konu satırı
- Sosyal profil standardı: profil fotoğrafı, bio, link, öne çıkanlar

**yonetim.md**
- Kitin sahibi ve onay akışı: kim değiştirebilir, kim onaylar
- Dosyaların yeri: Drive, Canva, Figma klasörleri
- Dosya adlandırma kuralı
- Gözden geçirme sıklığı (ör. 6 ayda bir)
- Sürüm numarası

**degisiklik-gunlugu.md**: tarihli kayıt, en yeni en üstte.

**varliklar/**: logolar, ikonlar, desenler, örnek tasarımlar ve hepsinin listesi.

## Modüller (markaya göre seçilir)

Her markada olmayan parçalar modül olarak eklenir. Her modül ayrı bir dosyadır.

| Modül | Dosya | Ne zaman gerekir | İçinde ne var |
|---|---|---|---|
| Video ve ses | `hareket-ve-video.md` | reels, YouTube, reklam videosu, podcast | açılış ve kapanış, altyazı stili, alt bant (lower third), geçişler, müzik ve ses tarzı, hareket hızı |
| Şablonlar | `sablonlar.md` | ekip aynı tasarımları sık üretiyorsa | sosyal medya, sunum, belge, e-posta imzası, kartvizit şablonlarının listesi, linki ve kullanım kuralı |
| Baskı ve ambalaj | `baski-ve-ambalaj.md` | fiziksel ürün, mağaza, etkinlik | CMYK, kağıt, ambalaj, etiket, tabela, merch kuralları |
| Dijital arayüz | `dijital-arayuz.md` | site ya da uygulama | buton, form, bağlantı renkleri, durumlar, ikon boyutları, mikro metinler |
| Müşteri iletişimi | `musteri-iletisimi.md` | DM, yorum, destek, şikayet trafiği varsa | cevap şablonları, şikayet ve kriz tonu, cevap süresi, yönlendirme |
| Yasal kullanım | `yasal-kullanim.md` | tescilli marka, iş birlikleri, AI içerik | marka adı yazımı, tescil işareti, telif, reklam ve iş birliği etiketi, AI ile üretilmiş içerik notu |

## Kit seviyeleri

| Seviye | İçerik | Kime |
|---|---|---|
| **Hızlı** | SKILL.md, dil-kurallari.md, gorsel-kurallar.md, degisiklik-gunlugu.md, varliklar/ | hemen başlamak isteyen, tek kişilik iş |
| **Standart** | Hızlı + marka-ozu, hedef-kitle, mesaj-cercevesi, yazim-kilavuzu, logo-kullanimi, gorsel-dil, kanal-kurallari, yonetim | çoğu marka için önerilen seviye |
| **Kapsamlı** | Standart + en az 1 modül | ekip, ajans, fiziksel ürün, video ağırlıklı marka |

## Marka tipine göre önerilen modüller

Bu tablo öneridir, son karar kullanıcının.

| Marka tipi | Önerilen modüller |
|---|---|
| Kişisel marka, içerik üreticisi | hareket-ve-video, musteri-iletisimi, yasal-kullanim |
| Kafe, restoran, mağaza | baski-ve-ambalaj, musteri-iletisimi |
| E-ticaret | baski-ve-ambalaj, dijital-arayuz, musteri-iletisimi |
| SaaS, uygulama | dijital-arayuz, sablonlar, musteri-iletisimi |
| Ajans, danışmanlık | sablonlar, hareket-ve-video |
| Etkinlik, eğitim | sablonlar, baski-ve-ambalaj, hareket-ve-video |

## Claude için hangi iş hangi katmana dokunur

| İş | Katmanlar |
|---|---|
| Story, post, carousel | görsel kimlik + kanal + gerekiyorsa mesaj |
| Caption, e-posta, bio | sözel kimlik + mesaj |
| Sunum | mesaj + görsel kimlik + şablonlar |
| Reels ve video | hareket-ve-video + görsel kimlik + sözel kimlik |
| DM ve yorum cevabı | musteri-iletisimi + sözel kimlik |
| Kampanya fikri | strateji + mesaj |
| Ambalaj ve baskı | baski-ve-ambalaj + görsel kimlik |

Bu tablo kitin `SKILL.md` haritasına markaya göre uyarlanarak yazılır.
