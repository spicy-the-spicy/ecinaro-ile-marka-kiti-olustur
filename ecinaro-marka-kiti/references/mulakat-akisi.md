# Mülakat akışı ve soru bankası

KUR modunda okunur. Amaç: kullanıcıyı uzun bir formla boğmadan, sohbet gibi ilerleyen aşamalı bir mülakatla markanın tamamını çıkarmak.

## Altın kurallar

1. **Her mesajda tek soru.** İki soruyu "ve" ile birleştirmek de iki soru sayılır. İstisna: aynı alanın iki küçük parçası ("sen mi siz mi?").
2. **Önce gözlem, sonra soru.** Örnek yüklendiyse ilk mesaj gözlem özetidir.
3. **Bildiğini sorma.** Örnekten ya da önceki cevaptan çıkan bilgiyi tekrar sorma, onaylat.
4. **Seçenek ver.** Açık uçlu soru yerine 2-4 seçenek ve "başka" hakkı ver.
5. **"Bilmiyorum" geçerli cevap.** Önce `tasarim-ilkeleri.md` ile 2-3 öneri sun. Yine karar çıkmazsa alanı `BELİRSİZ` yap ve devam et.
6. **Aşama sonunda özet.** Her aşama 3-5 satırla özetlenir ve onaylanır. Onaysız bir sonraki aşamaya geçilmez.
7. **İlerlemeyi göster.** Aşama başında "Aşama 3/8: Dil" gibi tek satır yaz.
8. **Molaya izin ver.** Kullanıcı ara verirse o ana kadarki cevapları tek blokta özetle. Yeni sohbette bu blokla devam edilir.

## Kapsam

| Kapsam | Aşamalar | Soru sayısı | Süre |
|---|---|---|---|
| Hızlı kit | 1, 3, 4, 5, 8 (sadece zorunlular) | 8-12 | ~5-10 dk |
| Detaylı kit | 1-8 hepsi | 25-40 | ~20-30 dk |

## Açılış mesajı (kalıp)

Örnek varsa:

> Yüklediğin [N] örneğe baktım. Öne çıkanlar:
> - Renkler (tahmin): [HEX listesi]
> - Yazı tipi (tahmin): [başlık], [gövde]
> - Ton: [kısa tarif]
> - Tekrar eden öğe: [ör. logo hep sağ altta]
>
> Bunlar doğru mu? Yanlışı düzelt, sonra 1. aşamaya geçelim.

Örnek yoksa:

> Markanı 8 aşamada, her mesajda tek soru sorarak klasöre dökeceğiz. Aşama 1/8: Öz. İlk soru: markanın adı ne ve tek cümleyle ne yapıyor?

---

## Soru bankası

**Z** zorunlu, **İ** isteğe bağlı. Hızlı kitte sadece **Z** sorulur. Sıra önerilen sıradır.

### Aşama 1: Öz → `marka-ozu.md`

| # | Tip | Soru |
|---|---|---|
| 1.1 | Z | Markanın adı ne ve tek cümleyle ne yapıyor? |
| 1.2 | İ | Bu marka neden var? Para kazanmanın ötesinde hangi sorunu çözüyor? |
| 1.3 | İ | 3 yıl sonra marka nerede olsun? |
| 1.4 | Z | Markayı 3 kelimeyle anlatsan? (ör. sakin, usta işi, sıcak) |
| 1.5 | İ | Bu 3 kelimenin her biri için "bu ama şu değil" der misin? (ör. sakin ama sıkıcı değil) |
| 1.6 | İ | En yakın 2-3 rakibin kim ve onlardan ne farkın var? |
| 1.7 | İ | Benzemek istemediğin bir marka ya da tarz var mı? |
| 1.8 | İ | Markanın kısa bir hikayesi var mı? Nasıl başladı? |
| 1.9 | İ | Marka bir insan olsa nasıl biri olurdu? Yaşı, tarzı, nasıl konuşur? |

### Aşama 2: Kitle → `hedef-kitle.md`

| # | Tip | Soru |
|---|---|---|
| 2.1 | Z | Kime konuşuyorsun? Yaş, meslek, ilgi alanı gibi 1-2 cümle yeter. |
| 2.2 | İ | Bu kişinin en büyük derdi ne? Seni neden arıyor? |
| 2.3 | İ | Satın almadan önce en çok neye itiraz ediyor? (fiyat, güven, zaman) |
| 2.4 | İ | İkinci bir kitle var mı? (ör. kurumsal müşteri, bayi) |
| 2.5 | İ | Bu insanlar en çok nerede? (Instagram, LinkedIn, e-posta, mağaza) |

### Aşama 3: Dil → `dil-kurallari.md`

| # | Tip | Soru |
|---|---|---|
| 3.1 | Z | Hitap "sen" mi, "siz" mi? |
| 3.2 | İ | Ton 4 eksende nerede? Resmi/samimi, ciddi/esprili, sade/süslü, mesafeli/sıcak. |
| 3.3 | İ | Ton kanala göre değişiyor mu? (ör. Instagram daha samimi, e-posta daha net) |
| 3.4 | Z | Asla kullanılmasın dediğin kelimeler var mı? |
| 3.5 | İ | Sık kullandığın, markaya ait kelimeler ya da kalıplar var mı? |
| 3.6 | İ | Cümle uzunluğu için sınır ister misin? (ör. en fazla 15 kelime) |
| 3.7 | İ | Başlıklar büyük harf mi, küçük harf mi, ilk harf büyük mü? |
| 3.8 | İ | Emoji ve ünlem kullanıyor musun? |
| 3.9 | Z | Ana CTA ne? İnsanlardan en çok ne yapmalarını istiyorsun? |
| 3.10 | İ | Slogan var mı? |
| 3.11 | İ | "Bizim gibi" ve "bizim gibi değil" diye birer örnek cümle verir misin? |

### Aşama 4: Renk → `gorsel-kurallar.md`

| # | Tip | Soru |
|---|---|---|
| 4.1 | Z | Ana renklerin HEX kodları ne? Bilmiyorsan logodan çıkarabilirim. |
| 4.2 | İ | Hangi renk zemin, hangisi başlık, hangisi vurgu? (önerin `tasarim-ilkeleri.md` 60-30-10) |
| 4.3 | İ | Kampanya, indirim ya da uyarı için ayrı bir vurgu rengi var mı? |
| 4.4 | İ | Koyu tema ya da koyu zemin kullanılıyor mu? |
| 4.5 | İ | Asla yan yana gelmesin dediğin renkler var mı? |
| 4.6 | İ | Baskı yapılıyor mu? Varsa CMYK ya da Pantone kodların var mı? |

### Aşama 5: Tipografi → `gorsel-kurallar.md`

| # | Tip | Soru |
|---|---|---|
| 5.1 | Z | Başlık ve gövde için hangi yazı tipleri? Bilmiyorsan 2-3 eşleşme önereyim. |
| 5.2 | İ | Bu fontlar kullanacağın araçta (Canva, Word, site) var mı? Yoksa yedeği ne olsun? |
| 5.3 | İ | Başlıklar kalın mı, ince mi? |
| 5.4 | İ | Üçüncü bir vurgu fontu var mı? (ör. el yazısı, italik serif) |

### Aşama 6: Logo → `logo-kullanimi.md`

| # | Tip | Soru |
|---|---|---|
| 6.1 | İ | Logonun kaç sürümü var? (yatay, dikey, sadece simge) |
| 6.2 | İ | Koyu ve açık zemin için ayrı dosyaların var mı? |
| 6.3 | İ | Logo tasarımlarda genelde nerede duruyor? |
| 6.4 | İ | Logoya yapılmasın dediğin şeyler var mı? (döndürme, gölge, renk değiştirme) |

### Aşama 7: Görsel dil → `gorsel-dil.md`

| # | Tip | Soru |
|---|---|---|
| 7.1 | İ | Görsellerde fotoğraf mı, illüstrasyon mu, sadece tipografi mi? |
| 7.2 | İ | Fotoğraflar nasıl olsun? Işık, renk, insan var mı, ortam. |
| 7.3 | İ | İkon kullanıyor musun? Çizgi mi, dolu mu? |
| 7.4 | İ | Tekrar eden bir grafik öğe var mı? (desen, şekil, çizgi) |
| 7.5 | Z | Asla kullanılmasın dediğin görsel öğe var mı? (stok ikon, gradyan, 3D) |
| 7.6 | İ | Tasarımlar ferah mı olsun, dolu mu? |

### Aşama 8: Kanallar → `kanal-kurallari.md` ve haritada "sık işler"

| # | Tip | Soru |
|---|---|---|
| 8.1 | Z | Kiti en çok hangi işlerde kullanacaksın? (story, post, carousel, LinkedIn, sunum, broşür, e-posta, site) |
| 8.2 | İ | Bu kanallardan birinde özel bir kuralın var mı? (ör. carousel son sayfası hep CTA) |
| 8.3 | İ | Tasarımı en çok hangi araçta yapıyorsun? (Canva, Figma, başka) |
| 8.4 | İ | Canva'da hazır bir Brand Kit kurdun mu? |

---

## Bitiş şartı

**Hızlı kit:** 1.1, 1.4, 2.1, 3.1, 3.4, 3.9, 4.1, 5.1, 7.5, 8.1 dolu ya da açıkça `BELİRSİZ`.

**Detaylı kit:** Hızlı kit şartı + her aşamada en az 2 cevap + renk rolleri (4.2) ve tipografi hiyerarşisi belirlenmiş.

## Kapanış mesajı (kalıp)

> Mülakat bitti. Kaydettiklerim:
> - Öz: ...
> - Kitle: ...
> - Dil: ...
> - Renk ve tipografi: ...
> - Logo ve görsel dil: ...
> - Kanallar: ...
> - Belirsiz kalanlar: ...
> - Önerilerim (dosyaya yazılmadı): ...
>
> Şimdi bunları klasöre döküyorum.

## Zor durumlar

- **Kullanıcı her şeyi tek seferde yazdı:** Mülakatı atla. Yazdığından dosyaları kur, sadece boş zorunlu alanları tek tek sor.
- **Eski marka PDF'i geldi:** Zorunlu alanları PDF'ten çıkar ve onaylat. Kullanılmayacak bölümleri (kartvizit, fuar standı) 8.1'e göre kite alma.
- **Renkler tutarsız:** En sık tekrar eden 2-3 rengi göster, hangisinin ana renk olduğunu sor.
- **Font bilinmiyor:** Görselden tahmin et, "tahmin" de ve araçta bulunan yakın bir alternatif öner.
- **Kullanıcı sıkıldı:** Kalan isteğe bağlı soruları atla, hızlı kit şartı doluysa bitir ve kalanları GÜNCELLE için listele.
