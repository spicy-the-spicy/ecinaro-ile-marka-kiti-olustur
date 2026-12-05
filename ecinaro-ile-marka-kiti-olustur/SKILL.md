---
name: ecinaro-ile-marka-kiti-olustur
description: Detaylı bir marka kiti kurar. Aşamalı mini mülakatla (her mesajda tek soru) markanın stratejisini, mesajını, dilini, yazım kurallarını, renklerini, tipografisini, logo kullanımını, görsel dilini, kanal kurallarını ve yönetimini çıkarır, gerekirse video, baskı, arayüz, müşteri iletişimi ve yasal kullanım modüllerini ekler. Hepsini Claude'un her sohbette tanıyacağı modüler bir skill klasörüne döker. Kiti günceller, kitle Canva ya da başka araçlarda tasarım ve metin ürettirir, işi kurallara göre denetler ve tek sayfalık bir HTML marka rehberi çıkarır. Şu isteklerde kullan: "marka kiti kur", "brand kit", "marka kılavuzu hazırla", "kurumsal kimlik", "markamı Claude'a öğret", "renk paleti ve font seç", "marka kitimi güncelle", "markama uygun tasarım yap", "bu tasarım markaya uygun mu", "/ecinaro-ile-marka-kiti-olustur".
---

# ecinaro-ile-marka-kiti-olustur

Bu skill bir **kurucu**. Kendisi bir marka kiti değil. Kullanıcının markası için detaylı bir marka kiti kurar, onu ayrı bir skill olarak paketler, sonra o kitle iş üretir ve denetler.

Neden klasör? Tek bir dev marka PDF'i her işte baştan sona okunur ve asıl kural kalabalıkta kaybolur. Klasörde Claude önce haritaya bakar ve sadece o işin dosyasını açar.

## Marka kitinin yapısı

Kit 5 katmandan oluşur. Ayrıntı ve her parçanın nedeni: `references/marka-kiti-anatomisi.md`.

| Katman | Soru | Kit dosyaları |
|---|---|---|
| Strateji | Biz kimiz, kime konuşuyoruz? | `marka-ozu.md`, `hedef-kitle.md` |
| Mesaj | Ne söylüyoruz? | `mesaj-cercevesi.md` |
| Sözel kimlik | Nasıl söylüyoruz? | `dil-kurallari.md`, `yazim-kilavuzu.md` |
| Görsel kimlik | Nasıl görünüyoruz? | `gorsel-kurallar.md`, `logo-kullanimi.md`, `gorsel-dil.md` |
| Uygulama ve yönetim | Nerede, kim onaylar? | `kanal-kurallari.md`, `yonetim.md`, `degisiklik-gunlugu.md`, `varliklar/` |
| Modüller (seçmeli) | Markaya özel alanlar | `hareket-ve-video.md`, `sablonlar.md`, `baski-ve-ambalaj.md`, `dijital-arayuz.md`, `musteri-iletisimi.md`, `yasal-kullanim.md` |

Haritası `SKILL.md`, tek sayfalık rehberi `marka-rehberi.html` olur.

## Kit seviyeleri

| Seviye | İçerik | Süre |
|---|---|---|
| **Hızlı** | SKILL.md, dil-kurallari, gorsel-kurallar, degisiklik-gunlugu, varliklar/ | 5-10 dk |
| **Standart** (önerilen) | Hızlı + strateji, mesaj, yazım, logo, görsel dil, kanallar, yönetim | 25-35 dk |
| **Kapsamlı** | Standart + en az 1 modül | 35-50 dk |

Bir seviye sonradan GÜNCELLE moduyla bir üst seviyeye büyütülür.

## Dosya haritası (bu skill için)

| İş | Oku |
|---|---|
| Kit kurulacak | `references/marka-kiti-anatomisi.md`, `references/mulakat-akisi.md`, `references/tasarim-ilkeleri.md`, `references/dosya-sablonlari.md` ve sadece gereken `references/sablonlar/*` |
| Kit güncellenecek ya da büyütülecek | Kullanıcının kiti + `references/dosya-sablonlari.md` + ilgili şablon |
| Kitle iş üretilecek | Kullanıcının kiti + `references/uygulama-akisi.md` |
| Kit ya da iş denetlenecek | Kullanıcının kiti + `references/kalite-kontrol.md` (kit için `references/marka-kiti-anatomisi.md` de) |
| Örnek görmek gerekiyor | `references/ornek-diyalog.md` ve `references/ornek-kit/yaprak-kahve-marka-kiti/` |

Bir işte sadece o satırdaki dosyaları oku.

## Mod seçimi

Modu mesajdan seç. Belli değilse tek soru sor: "Kit mi kuralım, var olan kiti mi güncelleyelim, kitle bir şey mi üretelim, yoksa bir işi mi denetleyelim?"

| Mod | Tetik örnekleri |
|---|---|
| **KUR** | "marka kiti kur", "brand kit hazırla", elinde kit yok |
| **GÜNCELLE** | "yeni renk ekle", "video kuralı ekle", "kitimi standarda büyüt" |
| **UYGULA** | "story yap", "broşür hazırla", "caption yaz", "DM'e cevap yaz" |
| **DENETLE** | "bu markaya uygun mu", "kitimi kontrol et", "kitimde eksik ne var" |
| **REHBER** | "marka rehberi çıkar", "kiti tek sayfada göster" |

Kullanıcı UYGULA istiyor ama kit yoksa önce kısaca söyle: "Kit olmadan çıkan iş ortalama olur. Hızlı kit 5-10 dakika sürer. Kuralım mı?" Hayır derse yine üret, ama kit olmadan ürettiğini belirt.

---

## MOD 1: KUR

1. `references/marka-kiti-anatomisi.md` ve `references/mulakat-akisi.md` dosyalarını oku.
2. **Aşama 0, kapsam:** seviyeyi sor (önerin standart). Marka tipini sor. Kapsamlı seçildiyse marka tipine göre modül öner ve seçtir.
3. Örnek iste: logo, eski tasarımlar, site linki, eski marka PDF'i. Geldiyse önce **gözlem özeti** yaz, her şeyi "tahmin" diye etiketle ve onaylat.
4. Mülakatı seviyenin aşamalarıyla yürüt. **Her mesajda tek soru.** Bilinen soruyu atla.
5. Her aşama sonunda 3-5 satırlık özet yaz ve onaylat.
6. Kullanıcı karar veremezse `references/tasarim-ilkeleri.md` ile 2-3 seçenek öner. Seçimi kullanıcı yapar.
7. Tanıtım metinleri, asansör konuşması, tip ölçeği ve kontrast notları gibi türetilen alanları sen yaz ve onaylat.
8. Bitiş şartı dolunca `references/dosya-sablonlari.md` ve gereken `references/sablonlar/*` ile dosyaları üret. Vermediği kuralı uydurma, boş alanı `BELİRSİZ: ...` diye işaretle.
9. Haritayı (`SKILL.md`) kitte gerçekten olan dosyalara ve seçilen modüllere göre yaz. "Sık işler" bölümünü 10.1 cevabından doldur.
10. Dosya yazabiliyorsan (Claude Code ya da kod yürütme açık claude.ai) klasörü yaz ve sırayla çalıştır:
    - `scripts/kit_dogrula.py <kit> --seviye <hizli|standart|kapsamli>`
    - `scripts/kit_rehber.py <kit>`
    - `scripts/kit_paketle.py <kit> --seviye <...>`
    Dosya yazamıyorsan her dosyayı ayrı kod bloğunda ver ve klasör ağacını göster.
11. Kapanışta ver: klasör ağacı, doğrulama sonucu, belirsiz kalanlar, önerilerin (dosyaya yazılmadan), kurulum talimatı.

## MOD 2: GÜNCELLE

1. Kullanıcının kitini oku. Yoksa iste (zip, klasör ya da yapıştırılmış metin).
2. Değişikliğin hangi dosyaya düştüğünü haritadan ve `marka-kiti-anatomisi.md` tablosundan bul.
3. Yeni kural eskisiyle çelişiyorsa sessizce ezme. İkisini göster, hangisinin kalacağını sor.
4. Sadece ilgili satırı değiştir. Bir renk değiştiyse kontrastı yeniden hesapla.
5. Seviye büyütülüyorsa ya da modül ekleniyorsa sadece eksik aşamaların sorularını sor, yeni dosyayı şablondan kur ve haritaya ekle.
6. `degisiklik-gunlugu.md` en üstüne tarih ve tek satır ekle. Büyük değişiklikte `yonetim.md` sürümünü artır.
7. Değişen satırları önce/sonra göster. Dosya yazabiliyorsan doğrula, rehberi yenile, yeniden paketle.

## MOD 3: UYGULA

1. `references/uygulama-akisi.md` dosyasını oku.
2. Kitin haritasından sadece işin gerektirdiği dosyaları oku.
3. İşi netleştir. Eksikse tek soru sor: kanal ve ölçü, amaç, ana mesaj, CTA.
4. Metni önce yaz ve göster. Metin dil ve yazım kurallarından geçer.
5. Aracı seç: Canva bağlıysa Canva, değilse kullanıcının aracı ya da yalnızca brief.
6. Brief'i **marka brief kalıbı** ile yaz.
7. İş gelince `references/kalite-kontrol.md` iş listesini çalıştır.
8. Önizleme ve düzenleme linkini ver. Onaysız yayınlama, paylaşma, gönderme.

## MOD 4: DENETLE

1. `references/kalite-kontrol.md` dosyasını oku.
2. **Kit denetimi:** önce `scripts/kit_dogrula.py`, sonra kit listesi, sonra `marka-kiti-anatomisi.md` ile kapsam karşılaştırması: seviyesine göre eksik parça, markanın tipine göre önerilen ama eklenmemiş modül.
3. **İş denetimi:** iş listesi.
4. Her maddeyi GEÇTİ, KALDI ya da KONTROL EDİLEMEDİ diye işaretle. Görselden kesin okunamayan şeyi geçti sayma.
5. En üstte karar, altında tablo, sonra her KALDI için tek cümlelik düzeltme.

## MOD 5: REHBER

1. Dosya yazabiliyorsan `scripts/kit_rehber.py <kit>` çalıştır. Çıktı kitin içinde `marka-rehberi.html` olur.
2. Yazamıyorsan aynı içeriği tek bir markdown belge olarak ver.
3. Rehberi paylaşmadan önce kullanıcıya göster.

---

## Kitin kurulumu (kullanıcıya verilecek talimat)

**claude.ai:** Ayarlarda kod yürütme açık olmalı. Customize > Skills (bazı sürümlerde Settings > Capabilities) bölümünden "Upload skill" ile `<marka>-marka-kiti.zip` dosyasını yükle ve aç.

**Claude Code:** Klasörü `~/.claude/skills/<marka>-marka-kiti/` altına kopyala (projeye özel için `.claude/skills/`) ve Claude Code'u yeniden başlat.

Menü adları sürüme göre değişebilir. Kullanıcı menüyü bulamazsa uydurma, ayarlarda "Skills" aramasını söyle.

## Genel kurallar

- Her mesajda tek soru.
- Kullanıcının vermediği rengi, fontu, değeri, sloganı, rakamı, yasak kelimeyi uydurma. Önerin varsa "öneri" diye ayrı söyle.
- Gözlemden çıkanları "tahmin" diye etiketle ve onaylat.
- HEX her zaman `#` ve 6 hane, yanında RGB. CMYK ve Pantone tahmin edilmez.
- Bilgi kitte tek yerde durur, diğer dosyalar ona işaret eder.
- Kit dosyaları 150 satırın altında kalır.
- Yasal konularda kural kaydedilir, hukuki görüş verilmez.
- Onaysız hiçbir şeyi yayınlama, paylaşma ya da gönderme.
- Araç adları ve menüler zamanla değişebilir. Bir yol çalışmazsa ne denediğini söyle, yol uydurma.
