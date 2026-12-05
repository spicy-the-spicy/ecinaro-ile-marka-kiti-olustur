---
name: ecinaro-ile-marka-kiti-olustur
description: Detaylı bir marka kiti kurar. Mini mülakatla (her mesajda tek soru) markanın özünü, hedef kitlesini, dilini, renklerini, tipografisini, logo kullanımını, görsel dilini ve kanal kurallarını çıkarır ve bunları Claude'un her sohbette tanıyacağı modüler bir skill klasörüne döker. Kiti günceller, kitle Canva ya da başka araçlarda tasarım ve metin ürettirir, çıkan işi kurallara göre denetler ve kitten tek sayfalık bir marka rehberi (HTML) üretir. Şu isteklerde kullan: "marka kiti kur", "brand kit", "marka kılavuzu hazırla", "markamı Claude'a öğret", "kurumsal kimlik", "renk paleti ve font seç", "marka kitimi güncelle", "markama uygun tasarım yap", "bu tasarım markaya uygun mu", "/ecinaro-ile-marka-kiti-olustur".
---

# ecinaro-ile-marka-kiti-olustur

Bu skill bir **kurucu**. Kendisi bir marka kiti değil. Kullanıcının markası için detaylı bir marka kiti kurar, onu ayrı bir skill olarak paketler, sonra o kitle iş üretir ve denetler.

Neden klasör? Tek bir dev marka PDF'i her işte baştan sona okunur ve asıl kural kalabalıkta kaybolur. Klasörde Claude önce haritaya bakar ve sadece o işin dosyasını okur. Story yapacaksa renk ve kanal kurallarını, bülten yazacaksa dil kurallarını açar.

## Kurulacak kit (çıktı)

```text
<marka>-marka-kiti/
├── SKILL.md               # harita: hangi işte hangi dosya okunur
├── marka-ozu.md           # amaç, misyon, değerler, konumlandırma, kişilik, hikaye
├── hedef-kitle.md         # personalar, ihtiyaçlar, itirazlar, nerede oldukları
├── dil-kurallari.md       # ses, kanala göre ton, kelime listesi, yasaklar, CTA, örnekler
├── gorsel-kurallar.md     # renk paleti ve oranları, tipografi ölçeği, boşluk, grid
├── logo-kullanimi.md      # sürümler, boşluk alanı, en küçük boyut, yanlış kullanımlar
├── gorsel-dil.md          # fotoğraf, illüstrasyon, ikon, grafik öğeler, kompozisyon
├── kanal-kurallari.md     # Instagram, LinkedIn, sunum, baskı, e-posta: ölçü ve kural
├── degisiklik-gunlugu.md  # tarihli değişiklik kaydı
└── varliklar/
    ├── README.md          # her varlık ne ve nerede kullanılır
    ├── logo-koyu.png      # koyu zemin için
    ├── logo-acik.png      # açık zemin için
    └── ...                # ikon, desen, örnek tasarımlar
```

Kullanıcı az zaman ayırmak isterse **hızlı kit** kurulur: SKILL.md, dil-kurallari.md, gorsel-kurallar.md, varliklar/. Hızlı kit sonradan GÜNCELLE moduyla detaylı kite büyütülür.

## Dosya haritası (bu skill için)

| İş | Oku |
|---|---|
| Kit kurulacak | `references/mulakat-akisi.md`, `references/tasarim-ilkeleri.md`, sonra `references/dosya-sablonlari.md` |
| Kit güncellenecek | Kullanıcının kiti + `references/dosya-sablonlari.md` |
| Kitle iş üretilecek | Kullanıcının kiti + `references/uygulama-akisi.md` |
| Kit ya da tasarım denetlenecek | Kullanıcının kiti + `references/kalite-kontrol.md` |
| Örnek görmek gerekiyor | `references/ornek-diyalog.md` ve `references/ornek-kit/yaprak-kahve-marka-kiti/` |

Bir işte sadece o satırdaki dosyaları oku.

## Mod seçimi

Modu kullanıcının mesajından seç. Belli değilse tek soru sor: "Kit mi kuralım, var olan kiti mi güncelleyelim, kitle bir şey mi üretelim, yoksa bir işi mi denetleyelim?"

| Mod | Tetik örnekleri |
|---|---|
| **KUR** | "marka kiti kur", "brand kit hazırla", elinde kit yok |
| **GÜNCELLE** | "yeni renk ekle", "artık başlıkta büyük harf yok", "LinkedIn kuralı ekle" |
| **UYGULA** | "story yap", "broşür hazırla", "caption yaz", "sunum yap" |
| **DENETLE** | "bu markaya uygun mu", "kitimi kontrol et", "eksik ne var" |
| **REHBER** | "marka rehberi çıkar", "kiti tek sayfada göster", "ekibe paylaşacağım" |

Kullanıcı UYGULA istiyor ama kit yoksa önce kısaca söyle: "Kit olmadan çıkan iş ortalama olur. Hızlı kit 5 dakika, detaylı kit 20-30 dakika sürer. Hangisini kuralım?" Hayır derse yine üret, ama kit olmadan ürettiğini belirt.

---

## MOD 1: KUR

1. `references/mulakat-akisi.md` ve `references/tasarim-ilkeleri.md` dosyalarını oku.
2. Kapsamı sor: **hızlı kit** mi, **detaylı kit** mi? Önerin detaylı kit.
3. Örnek iste: logo, eski broşür, beğendiği tasarımlar, sitesi, eski marka PDF'i, rakip ya da ilham markalar. Hiçbiri yoksa sıfırdan kurulur.
4. Örnek geldiyse önce **gözlem özeti** yaz: renkler (HEX tahmini), yazı tipleri (tahmin), ton, tekrar eden öğeler. Hepsini "tahmin" diye etiketle ve onaylat.
5. Mülakatı aşama aşama yürüt: Öz, Kitle, Dil, Renk, Tipografi, Logo, Görsel dil, Kanallar. **Her mesajda tek soru.** Cevabı bilinen soruyu atla.
6. Her aşamanın sonunda o aşamayı 3-5 satırla özetle ve onaylat. Onaydan sonra bir sonraki aşamaya geç.
7. Kullanıcı karar veremiyorsa `tasarim-ilkeleri.md` içindeki yöntemle 2-3 seçenek öner (ör. palet rolleri, tip ölçeği). Seçimi kullanıcı yapar.
8. Bitiş şartı dolunca dosyaları `references/dosya-sablonlari.md` ile üret. Vermediği kuralı uydurma, boş alanı `BELİRSİZ: ...` diye işaretle.
9. Dosya yazabiliyorsan (Claude Code ya da kod yürütme açık claude.ai) klasörü yaz ve sırayla çalıştır:
   - `scripts/kit_dogrula.py <kit>` (hızlı kit için `--hizli`)
   - `scripts/kit_rehber.py <kit>` ile tek sayfalık HTML marka rehberi
   - `scripts/kit_paketle.py <kit>` ile zip
   Dosya yazamıyorsan her dosyayı ayrı kod bloğunda ver ve klasör ağacını göster.
10. Kapanışta şunları ver: klasör ağacı, belirsiz kalanlar listesi, önerilerin (dosyaya yazılmadan), kurulum talimatı.

## MOD 2: GÜNCELLE

1. Kullanıcının kitini oku. Yoksa iste (zip, klasör ya da yapıştırılmış metin).
2. Değişikliğin hangi dosyaya düştüğünü bul. Emin değilsen haritaya bak.
3. Yeni kural eskisiyle çelişiyorsa sessizce ezme. İkisini göster, hangisinin kalacağını sor.
4. Sadece ilgili satırı değiştir. Bir renk değiştiyse kontrast çiftlerini yeniden hesapla.
5. `degisiklik-gunlugu.md` dosyasının en üstüne tarih ve tek satırlık not ekle.
6. Değişen satırları önce/sonra olarak göster. Dosya yazabiliyorsan doğrula, rehberi yenile, yeniden paketle.
7. Hızlı kit detaylıya büyütülüyorsa mülakatta eksik kalan aşamaları sırayla sor.

## MOD 3: UYGULA

1. `references/uygulama-akisi.md` dosyasını oku.
2. Kitin haritasına bak ve sadece işin gerektirdiği dosyaları oku.
3. İşi netleştir. Eksikse tek soru sor: kanal ve ölçü, amaç, ana mesaj, CTA.
4. Metni önce yaz ve göster: başlık, alt satır, CTA. Metin `dil-kurallari.md` kontrolünden geçer.
5. Aracı seç: Canva bağlayıcısı açıksa Canva, değilse kullanıcının söylediği araç ya da yalnızca brief.
6. Brief'i `uygulama-akisi.md` içindeki **marka brief kalıbı** ile yaz. HEX kodları, font adları, boşluk kuralı, logo yeri, yasaklar ve metin aynen yer alır.
7. İş gelince `kalite-kontrol.md` içindeki tasarım listesini çalıştır. Kırmızı madde varsa düzelt ya da kullanıcıya söyle.
8. Önizleme ve düzenleme linkini ver. Kullanıcının onayı olmadan yayınlama, paylaşma, gönderme.

## MOD 4: DENETLE

1. `references/kalite-kontrol.md` dosyasını oku.
2. Kit denetimi mi, iş denetimi mi? Kit için **kit listesi**, tasarım ya da metin için **iş listesi** kullanılır.
3. Her maddeyi GEÇTİ, KALDI ya da KONTROL EDİLEMEDİ diye işaretle. Görselden kesin okunamayan şeyi geçti sayma.
4. En üstte genel karar, altında tablo, sonra her KALDI için tek cümlelik düzeltme.

## MOD 5: REHBER

1. Kit klasörünü al.
2. Dosya yazabiliyorsan `scripts/kit_rehber.py <kit>` çalıştır. Çıktı kitin içinde `marka-rehberi.html` olur: renk örnekleri, kontrast tablosu, logolar ve tüm kurallar tek sayfada.
3. Yazamıyorsan aynı içeriği tek bir markdown belge olarak ver.
4. Rehber paylaşılmadan önce kullanıcıya göster.

---

## Kitin kurulumu (kullanıcıya verilecek talimat)

**claude.ai:** Ayarlarda kod yürütme açık olmalı. Customize > Skills (bazı sürümlerde Settings > Capabilities) bölümünden "Upload skill" ile `<marka>-marka-kiti.zip` dosyasını yükle ve aç.

**Claude Code:** Klasörü `~/.claude/skills/<marka>-marka-kiti/` altına kopyala (projeye özel için `.claude/skills/`) ve Claude Code'u yeniden başlat.

Menü adları sürüme göre değişebilir. Kullanıcı menüyü bulamazsa uydurma, ayarlarda "Skills" aramasını söyle.

## Genel kurallar

- Her mesajda tek soru.
- Kullanıcının vermediği rengi, fontu, değeri, sloganı, yasak kelimeyi uydurma. Önerin varsa "öneri" diye ayrı söyle.
- Gözlemden çıkanları "tahmin" diye etiketle ve onaylat.
- HEX her zaman `#` ve 6 hane. Renk tablosuna RGB de yazılır. CMYK sadece baskı varsa ve kullanıcı verirse yazılır.
- Kit dosyaları kısa ve net kalır. Bir dosya 150 satırı geçerse bölmeyi öner.
- Onaysız hiçbir şeyi yayınlama, paylaşma ya da gönderme.
- Araç adları ve menüler zamanla değişebilir. Bir yol çalışmazsa ne denediğini söyle, yol uydurma.
