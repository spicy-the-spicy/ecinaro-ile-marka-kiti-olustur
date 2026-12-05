# Örnek diyalog

Bu diyalog **örnek**tir. Marka (Yaprak Kahve) kurgusaldır. Amaç ritmi göstermek: önce gözlem, her mesajda tek soru, aşama sonunda özet, kullanıcı karar veremeyince öneri. Diyalog kısaltıldı: aşama 2, 3, 5, 8, 9 ve 11 atlandı. Kit önce standart kuruldu, sonra kapsamlıya büyütüldü.

Bu mülakatın sonunda çıkan kit: `ornek-kit/yaprak-kahve-marka-kiti/`

## KUR modu

**Kullanıcı:** Markam için marka kiti kuralım. Logo, eski broşür ve bir story yükledim.

**Claude:** Aşama 0/11: Kapsam. Hızlı mı, standart mı, kapsamlı mı kuralım? Hızlı kit 5-10 dakika sürer ve dil ile görselin temelini kurar. Standart kit 25-35 dakika sürer ve buna strateji, mesaj, yazım, logo, görsel dil, kanallar ve yönetimi ekler. Kapsamlı kit bunlara markana özel modüller ekler. Önerim standart.

**Kullanıcı:** Standart.

**Claude:** Markan hangisine en yakın? Kişisel marka, kafe ya da mağaza, e-ticaret, SaaS, ajans, etkinlik ya da eğitim.

**Kullanıcı:** E-ticaret, kahve aboneliği.

**Claude:** 3 örneğe baktım. Öne çıkanlar:
- Renkler (tahmin): krem #F5EFE6, koyu yeşil #1E3A2F, kiremit #C84B31
- Yazı tipi (tahmin): başlıkta geometrik kalın bir sans-serif, gövdede sade bir sans-serif
- Ton: kısa cümle, sakin, satış baskısı yok
- Tekrar eden öğe: logo hep sağ altta

Bunlar doğru mu?

**Kullanıcı:** Doğru. Başlık Space Grotesk, gövde Inter.

**Claude:** Aşama 1/11: Öz. Markanın adı ne ve tek cümleyle ne yapıyor?

**Kullanıcı:** Yaprak Kahve. Her ay farklı bir çiftlikten taze kavrulmuş çekirdek gönderiyoruz.

**Claude:** Markayı 3 kelimeyle anlatsan hangileri olur?

**Kullanıcı:** Sakin, usta işi, sıcak.

**Claude:** Bu 3 kelimenin her biri için "bu ama şu değil" der misin? Mesela "sakin ama sıkıcı değil".

**Kullanıcı:** Sakin ama sıkıcı değil. Usta işi ama snob değil. Sıcak ama laubali değil.

**Claude:** Aşama 1 özeti:
- Yaprak Kahve, aylık çekirdek kahve aboneliği
- Değerler: sakin, usta işi, sıcak (sınırlarıyla)

Doğru mu? Onaylarsan kitleye ve mesaja geçiyorum.

**Kullanıcı:** Doğru.

**Claude:** Aşama 4/11: Dil. Müşteriye "sen" diye mi, "siz" diye mi konuşuyorsun?

**Kullanıcı:** Siz.

**Claude:** Asla kullanılmasın dediğin kelimeler var mı?

**Kullanıcı:** "Devrim niteliğinde", "kaçırma", "hemen keşfet".

**Claude:** Ana CTA ne?

**Kullanıcı:** "Aboneliği başlat".

**Claude:** Aşama 6/11: Renk. Kiremit kırmızısı nerede kullanılsın?
- a) Her yerde vurgu olarak
- b) Sadece indirim ve kampanya etiketlerinde
- c) Sadece CTA butonunda

**Kullanıcı:** b.

**Claude:** Bir not: kiremit (#C84B31) krem zeminde 4.08:1 kontrast veriyor. Bu büyük yazı için yeterli ama küçük metin için düşük. Kite "kiremit sadece büyük yazıda ya da düz etiket alanı olarak kullanılır" diye yazayım mı?

**Kullanıcı:** Yaz.

**Claude:** Aşama 7/11: Tipografi. Space Grotesk Canva'da yoksa yedeği ne olsun? Önerim Montserrat, aynı geometrik aileden.

**Kullanıcı:** Montserrat olsun.

**Claude:** Aşama 10/11: Kanallar ve yönetim. Kiti en çok hangi işlerde kullanacaksın?

**Kullanıcı:** Story, carousel ve A5 broşür.

**Claude:** Mülakat bitti. Kaydettiklerim:
- Öz: Yaprak Kahve, aylık çekirdek aboneliği, sakin, usta işi, sıcak
- Dil: siz, kısa cümle, 5 yasak kalıp, CTA "Aboneliği başlat"
- Renk ve tipografi: #F5EFE6 / #1E3A2F / #3D3D3D / #C84B31 (sadece büyük yazıda), Space Grotesk (yedek Montserrat) ve Inter
- Kanallar: story, carousel, A5 broşür
- Belirsiz kalanlar: emoji kullanımı
- Önerim (dosyaya yazılmadı): Instagram için ikinci bir CTA ("Bu ayın çekirdeği")

Şimdi bunları klasöre döküyorum, doğruluyorum ve marka rehberini çıkarıyorum.

## GÜNCELLE modu (standarttan kapsamlıya)

**Kullanıcı:** Kitimizi büyütelim. Paket etiketleri ve müşteri mesajları için de kural olsun.

**Claude:** E-ticaret markası için önerdiğim modüller: baskı ve ambalaj, dijital arayüz, müşteri iletişimi. Sen ikisini söyledin: baskı ve ambalaj, müşteri iletişimi. Dijital arayüzü de ekleyelim mi, yoksa şimdilik bu ikisi mi?

**Kullanıcı:** Bu ikisi.

**Claude:** Baskı ve ambalaj için ilk soru: paketin etiketinde mutlaka olması gereken bilgiler neler?

**Kullanıcı:** Çiftlik, ülke, işleme, tat notu, kavrum tarihi, gramaj.

**Claude:** Matbaadan aldığın CMYK ya da Pantone kodların var mı?

**Kullanıcı:** Yok, henüz sormadım.

**Claude:** Tahmin etmiyorum, `BELİRSİZ: matbaadan alınacak` diye yazıyorum. Müşteri iletişimi için: DM ve yorumlara kaç saat içinde cevap veriyorsunuz?

*(...modül soruları tek tek devam eder...)*

**Claude:** 2 modül eklendi, harita güncellendi, sürüm 1.1 oldu. Doğrulama sonucu ve belirsiz kalan alanlar: ...

## UYGULA modu

**Kullanıcı:** Yaprak Kahve kitini kullan, aralık kampanyası için story yap.

**Claude:** Önce metin:
- Başlık: "aralık çekirdeği geldi"
- Alt satır: "Etiyopya, yıkanmış. İlk ay %20 indirimli."
- CTA: "Aboneliği başlat"

İndirim etiketi kiremit renginde ve büyük yazıyla olacak. Metin uygun mu?

**Kullanıcı:** Uygun.

**Claude:** (Canva'da 1080x1920 düzenlenebilir story tasarımı üretir, iş listesini çalıştırır.)

Tasarım hazır: [önizleme] [Canva'da düzenle]
Kontrol: 9 kırmızı maddeden 8'i geçti. Başlık fontu Canva'dan okunamadığı için kontrol edilemedi. Canva'da açıp başlığın Space Grotesk olduğuna bakmanı öneririm.
