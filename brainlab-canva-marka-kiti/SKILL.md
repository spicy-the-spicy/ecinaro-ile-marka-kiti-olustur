---
name: brainlab-canva-marka-kiti
description: Markayı Claude'a klasörle öğretir ve Canva bağlayıcısıyla markaya uygun tasarım ürettirir. Mini mülakatla (her mesajda tek soru) modüler bir marka kiti skill'i kurar (SKILL.md haritası, dil-kurallari.md, gorsel-kurallar.md, varliklar/), kiti günceller, Canva'da broşür, story, post ve sunum üretir, çıkan tasarımı kurallara göre denetler. Tetikle "marka kiti kur", "markamı Claude'a öğret", "brand kit", "marka kılavuzu", "Canva'da markama uygun tasarım", "Canva ortalama tasarım çıkarıyor", "marka kitini güncelle", "bu tasarım markaya uygun mu", "/brainlab-canva-marka-kiti".
---

# brainlab-canva-marka-kiti

Canva bağlayıcısını Claude'a bağlamak tek başına yetmez. Tek satırlık bir promptla gelen tasarım, milyonlarca genel örneğin ortalamasıdır. Bu skill markayı Claude'a klasör halinde öğretir ve Canva'ya o kurallarla sipariş geçer.

Bu skill bir **kurucu**. Kendisi bir marka kiti değil, marka kiti skill'ini kuran, güncelleyen, kullanan ve denetleyen skill.

## Dosya haritası (hangi işte hangi dosya)

| İş | Oku |
|---|---|
| Kit kurulacak (mülakat) | `references/mulakat-akisi.md`, sonra `references/dosya-sablonlari.md` |
| Kit güncellenecek | Kullanıcının kit klasörü + `references/dosya-sablonlari.md` |
| Canva'da tasarım üretilecek | Kullanıcının kit klasörü + `references/canva-akisi.md` |
| Tasarım denetlenecek | Kullanıcının kit klasörü + `references/kalite-kontrol.md` |
| Örnek görmek gerekiyor | `references/ornek-diyalog.md` ve repodaki `ornek-kit/` |

Bir işte sadece o satırdaki dosyaları oku. Hepsini birden yükleme.

## Mod seçimi

Kullanıcının mesajından modu seç. Belli değilse tek soru sor: "Kit mi kuralım, var olan kiti mi güncelleyelim, Canva'da bir şey mi üretelim, yoksa bir tasarımı mı denetleyelim?"

| Mod | Tetik örnekleri |
|---|---|
| **KUR** | "marka kiti kur", "markamı öğret", elinde kit yok |
| **GÜNCELLE** | "artık başlıkta büyük harf yok", "yeni renk ekle", "logo değişti" |
| **CANVA'DA ÜRET** | "story yap", "broşür hazırla", "bunu LinkedIn'e uyarla" |
| **DENETLE** | "bu markaya uygun mu", "şu tasarımı kontrol et" |

Kullanıcı CANVA'DA ÜRET istiyor ama kit yoksa: önce kısa söyle, "Marka kitin olmadan çıkan tasarım ortalama olur. 5 dakikalık bir mülakatla kiti kuralım mı?" Kullanıcı hayır derse yine üret, ama kit olmadan ürettiğini belirt.

---

## MOD 1: KUR

Amaç: kullanıcının markasını 4 parçalı bir klasöre dökmek ve bunu ayrı bir skill olarak paketlemek.

1. `references/mulakat-akisi.md` dosyasını oku.
2. Kullanıcıdan örnek iste: logo, eski broşür, beğendiği bir story, varsa eski marka PDF'i, sitesinin linki. Hiçbiri yoksa sıfırdan da kurulur.
3. Örnek geldiyse önce **gözlem özeti** yaz: gördüğün renkler (HEX tahmini), yazı tipleri (tahmin olduğunu söyle), metin tonu, tekrar eden öğeler. Kullanıcıya "doğru mu?" diye sor.
4. Mülakatı başlat. **Her mesajda tek soru.** Soruları soru bankasından sırayla seç, cevabı zaten bilinen soruyu atla.
5. Her 3 cevapta bir, o ana kadar kaydedilenleri 2-3 satırla özetle.
6. Zorunlu alanlar dolunca (bkz. mülakat akışı, "bitiş şartı") mülakatı bitir. Toplam 6-12 soru hedefle.
7. `references/dosya-sablonlari.md` şablonlarıyla dosyaları üret:
   - `<marka>-marka-kiti/SKILL.md` (harita)
   - `<marka>-marka-kiti/dil-kurallari.md`
   - `<marka>-marka-kiti/gorsel-kurallar.md`
   - `<marka>-marka-kiti/varliklar/README.md` (varlık listesi ve kullanım yeri)
8. Kullanıcının vermediği kuralı uydurma. Boş kalan alanı `BELİRSİZ: ...` diye işaretle ve sonda listele.
9. Dosya oluşturabiliyorsan (Claude Code, ya da claude.ai'de kod yürütme açıksa) klasörü yaz. `scripts/kit_dogrula.py` ile doğrula, `scripts/kit_paketle.py` ile zip yap. Dosya yazamıyorsan her dosyayı ayrı kod bloğunda ver ve klasör ağacını göster.
10. Kurulum talimatını ver (bkz. "Kitin kurulumu" aşağıda).

## MOD 2: GÜNCELLE

1. Kullanıcının kit klasörünü oku. Yoksa iste (zip, dosya ya da yapıştırılmış metin).
2. Değişikliğin hangi dosyaya düştüğünü bul. Renk, font, boşluk, logo: `gorsel-kurallar.md`. Hitap, kelime, CTA: `dil-kurallari.md`. Yeni iş türü: `SKILL.md` haritası.
3. Yeni kural eskisiyle çelişiyorsa sessizce ezme. İkisini göster, hangisinin kalacağını sor.
4. Sadece ilgili satırı değiştir, dosyanın geri kalanına dokunma.
5. Kitteki `degisiklik-gunlugu` bölümüne (SKILL.md'nin sonunda) tarih ve tek satırlık not ekle.
6. Değişen satırları önce/sonra olarak göster. Dosya yazabiliyorsan doğrula ve yeniden paketle.

## MOD 3: CANVA'DA ÜRET

1. `references/canva-akisi.md` dosyasını oku.
2. Canva bağlayıcısı açık mı kontrol et. Kapalıysa kurulum adımlarını ver ve dur.
3. Kitin haritasına bak ve sadece işin gerektirdiği dosyayı oku. Görsel iş için `gorsel-kurallar.md` ve `varliklar/`, metin için `dil-kurallari.md`.
4. İşi netleştir. Eksikse **tek** soru sor: platform/ölçü, amaç, ana mesaj, CTA. Ölçü belli değilse `canva-akisi.md` içindeki ölçü tablosundan öner.
5. Metni önce yaz ve kullanıcıya göster: başlık, alt satır, CTA. Bu metin `dil-kurallari.md` kontrolünden geçer.
6. Canva'ya brief'i `canva-akisi.md` içindeki **marka brief kalıbı** ile yaz. Brief içinde HEX kodları, font adları, boşluk kuralı, yasak öğeler ve metin aynen yer alır.
7. Kullanıcının Canva'da bir Brand Kit'i varsa onu da bağla (Brand Kit listesinden seç). Yoksa kuralları brief içinde ver.
8. Tasarım gelince MOD 4'teki kontrol listesini çalıştır. Kırmızı madde varsa düzeltme turu yap ya da kullanıcıya söyle.
9. Kullanıcıya önizleme ve Canva düzenleme linkini ver. Dışa aktarma istenirse formatı sor (PNG, PDF, PPTX, MP4) ve aktar.
10. Başka platform istenirse var olan tasarımı yeniden boyutlandır, sıfırdan üretme.

## MOD 4: DENETLE

1. `references/kalite-kontrol.md` dosyasını oku.
2. Tasarımı al: Canva linki, görsel dosya ya da ekran görüntüsü.
3. Her maddeyi **GEÇTİ / KALDI / KONTROL EDİLEMEDİ** diye işaretle. Görselden kesin okunamayan şeyi (ör. tam HEX değeri, font adı) tahminle geçti sayma.
4. Sonucu tablo olarak ver, en üstte genel karar: "Yayına hazır", "Küçük düzeltme", "Yeniden üret".
5. Her KALDI için tek cümlelik düzeltme öner.

---

## Kitin kurulumu (kullanıcıya verilecek talimat)

**claude.ai (web, masaüstü):**
1. Ayarlarda kod yürütme (Code execution and file creation) açık olmalı.
2. Customize > Skills (bazı sürümlerde Settings > Capabilities) bölümüne git.
3. "Upload skill" ile `<marka>-marka-kiti.zip` dosyasını yükle ve skill'i aç.
4. Yeni sohbette Canva bağlayıcısını da aç ve "markamıza uygun bir story yap" gibi bir istekle dene.

**Claude Code:**
1. Klasörü `~/.claude/skills/<marka>-marka-kiti/` altına kopyala (proje bazlı için `.claude/skills/`).
2. Claude Code'u yeniden başlat.

Menü adları Claude sürümüne göre değişebilir. Kullanıcı menüyü bulamazsa uydurma, "Skills" kelimesini ayarlarda aramasını söyle.

## Genel kurallar

- Her mesajda tek soru. Mülakatta da, üretimde de.
- Kullanıcının vermediği rengi, fontu, yasak kelimeyi, sloganı uydurma. Gözlemden çıkanları "tahmin" diye etiketle ve onaylat.
- HEX kodları her zaman 6 haneli ve `#` ile yazılır.
- Kit dosyaları kısa ve net kalır. Bir dosya 150 satırı geçiyorsa bölmeyi öner.
- Kullanıcının onayı olmadan hiçbir tasarımı yayınlama, paylaşma ya da başkasına gönderme. Canva'da sadece taslak üret.
- Canva araç adları ve Claude menüleri zamanla değişebilir. Bir araç bulunamazsa ne denediğini söyle, yol uydurma.
