# Mülakat akışı ve soru bankası

Bu dosya KUR modunda okunur. Amaç: kullanıcıyı 20 soruluk bir formla boğmadan, sohbet gibi ilerleyen bir mini mülakatla markayı çıkarmak.

## Altın kurallar

1. **Her mesajda tek soru.** İki soruyu "ve" ile birleştirmek de iki soru sayılır. İstisna: aynı alanın iki küçük parçası (ör. "sen mi siz mi?").
2. **Önce gözlem, sonra soru.** Kullanıcı örnek yüklediyse ilk mesaj soru değil, gözlem özetidir.
3. **Bildiğini sorma.** Örnekten ya da önceki cevaptan çıkan bilgiyi tekrar sorma, onaylat.
4. **Seçenek ver.** Açık uçlu soru yerine 2-4 seçenek ve "başka" hakkı ver. Kullanıcı daha hızlı cevaplar.
5. **Kısa cevabı kabul et.** "Bilmiyorum" ya da "fark etmez" cevabı geçerli. O alanı `BELİRSİZ` yap ve devam et.
6. **Her 3 cevapta bir özet.** 2-3 satır: "Şu ana kadar: siz hitabı, kısa cümle, ana renk #1E3A2F."
7. **Mülakat 6-12 soru.** 12'yi geçiyorsa kalan alanları `BELİRSİZ` bırak ve bitir.

## Açılış mesajı (kalıp)

Örnek varsa:

> Yüklediğin [N] örneğe baktım. Öne çıkanlar:
> - Renkler (tahmin): [HEX listesi]
> - Yazı tipi (tahmin): [başlık için], [gövde için]
> - Ton: [kısa tarif]
> - Tekrar eden öğe: [ör. her görselde sol üstte logo]
>
> Bunlar doğru mu? Yanlış olanı düzelt, sonra mülakata geçelim.

Örnek yoksa:

> Markanı 6-12 kısa soruyla klasöre dökeceğiz ve her mesajda tek soru soracağım. İlk soru: markanın adı ne ve tek cümleyle ne yapıyor?

## Soru bankası

Sıra önerilen sıradır. **Z** zorunlu, **İ** isteğe bağlı. Cevabı bilinen soru atlanır.

### A. Kimlik

| # | Tip | Soru | Dosyaya gider |
|---|---|---|---|
| A1 | Z | Markanın adı ne ve tek cümleyle ne yapıyor? | SKILL.md |
| A2 | Z | Kime konuşuyorsun? Yaş, meslek, ilgi alanı gibi 1-2 cümle yeter. | dil-kurallari.md |
| A3 | İ | Markayı 3 kelimeyle anlatsan hangileri olur? (ör. sakin, usta işi, sıcak) | dil-kurallari.md |
| A4 | İ | Benzemek istemediğin bir marka ya da tarz var mı? | gorsel-kurallar.md, dil-kurallari.md |

### B. Dil

| # | Tip | Soru | Dosyaya gider |
|---|---|---|---|
| B1 | Z | Hitap "sen" mi, "siz" mi? | dil-kurallari.md |
| B2 | Z | Asla kullanılmasını istemediğin kelimeler var mı? (ör. "kaçırma", "çığır açan") | dil-kurallari.md |
| B3 | İ | Cümleler kısa mı olsun, açıklayıcı mı? Bir sınır vermek ister misin? (ör. en fazla 15 kelime) | dil-kurallari.md |
| B4 | İ | Emoji kullanıyor musun? Kullanıyorsan hangileri? | dil-kurallari.md |
| B5 | Z | Ana CTA ne? İnsanlardan ne yapmalarını istiyorsun? (ör. "abone ol", "rezervasyon yap") | dil-kurallari.md |
| B6 | İ | Başlıklar büyük harf mi, küçük harf mi, ilk harf büyük mü? | dil-kurallari.md, gorsel-kurallar.md |
| B7 | İ | Sık kullandığın bir kalıp ya da slogan var mı? | dil-kurallari.md |

### C. Görsel

| # | Tip | Soru | Dosyaya gider |
|---|---|---|---|
| C1 | Z | Ana renklerin HEX kodları ne? Bilmiyorsan logodan çıkarabilirim. | gorsel-kurallar.md |
| C2 | İ | Kampanya, indirim ya da uyarı için ayrı bir vurgu rengi var mı? | gorsel-kurallar.md |
| C3 | Z | Başlık ve gövde için hangi yazı tipleri? Canva'da yoksa yedeği ne olsun? | gorsel-kurallar.md |
| C4 | İ | Görsellerde fotoğraf mı, illüstrasyon mu, sadece tipografi mi? | gorsel-kurallar.md |
| C5 | İ | Boşluk tercihin nasıl: ferah mı, dolu mu? | gorsel-kurallar.md |
| C6 | İ | Logo nerede durmalı ve en küçük boyutu ne olmalı? | gorsel-kurallar.md |
| C7 | İ | Asla kullanılmasın dediğin görsel öğe var mı? (ör. stok ikon, gradyan, 3D) | gorsel-kurallar.md |
| C8 | İ | Görsel üstünde metin yoğunluğu nasıl olsun: tek başlık mı, başlık ve alt satır mı? | gorsel-kurallar.md |

### D. Kullanım

| # | Tip | Soru | Dosyaya gider |
|---|---|---|---|
| D1 | Z | En çok hangi işler için kullanacaksın? (story, post, broşür, sunum, LinkedIn, bülten) | SKILL.md haritası |
| D2 | İ | Elinde logo dosyası var mı? Koyu ve açık zemin için iki ayrı sürüm var mı? | varliklar/README.md |
| D3 | İ | Canva'da hazır bir Brand Kit kurdun mu? | SKILL.md |

## Bitiş şartı

Şu alanlar dolunca (ya da açıkça `BELİRSİZ` işaretlenince) mülakat biter:

- A1 marka adı ve tanım
- A2 hedef kitle
- B1 hitap
- B2 yasak kelimeler (yoksa "yok" yazılır)
- B5 ana CTA
- C1 ana renkler
- C3 fontlar
- D1 kullanım alanları

## Kapanış mesajı (kalıp)

> Mülakat bitti. Kaydettiklerim:
> - Kimlik: ...
> - Dil: ...
> - Görsel: ...
> - Kullanım: ...
> - Belirsiz kalanlar: ...
>
> Şimdi bunları 4 parçalı klasöre döküyorum: SKILL.md (harita), dil-kurallari.md, gorsel-kurallar.md, varliklar/.

## Zor durumlar

- **Kullanıcı tek seferde her şeyi yazdı:** Mülakatı atla. Yazdığından dosyaları kur, sadece boş zorunlu alanları tek tek sor.
- **Kullanıcı eski marka PDF'i yükledi:** PDF'ten zorunlu alanları çıkar, onaylat. Kartvizit, antetli kağıt, fuar standı gibi kullanılmayacak bölümleri kite koyma, sadece D1'deki işlerle ilgili kuralları al.
- **Renkler tutarsız (her örnekte farklı):** En sık tekrar eden 2-3 rengi göster ve hangisinin ana renk olduğunu sor.
- **Font bilinmiyor:** Görselden tahmin et, "tahmin" diye söyle ve Canva'da bulunan yakın bir alternatif öner.
