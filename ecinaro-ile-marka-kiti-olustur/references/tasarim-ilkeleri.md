# Tasarım ilkeleri

KUR modunda okunur. Kullanıcı bir konuda karar veremediğinde 2-3 seçenek önermek için kullanılır. Buradaki her şey **öneri**dir. Kullanıcının kararı her zaman önce gelir ve önerinin kabul edilmediği alan kite yazılmaz.

## 1. Renk paleti

### Roller
Her renk bir rol alır. Rolü olmayan renk palete girmez.

| Rol | Ne için | Kaç tane |
|---|---|---|
| Zemin | arka plan, büyük alanlar | 1-2 |
| Ana renk | başlık, logo, markayı tanıtan renk | 1 |
| Metin | gövde metni | 1 |
| Vurgu | CTA, indirim, uyarı | 1 |
| Nötr | çizgi, kutu, ikincil metin | 1-2 |

Toplam 4-7 renk yeterlidir. Daha fazlası tutarlılığı bozar.

### 60-30-10 oranı
Bir tasarımda zemin yaklaşık %60, ana renk %30, vurgu %10 yer kaplar. Vurgu az kullanıldığı için göze batar ve CTA'yı taşır. Kural kesin değildir, bir başlangıç noktasıdır.

### Kontrast
Metin ile zemin arasında WCAG kontrast oranı:
- Gövde metni için en az **4.5:1**
- Büyük başlık için (yaklaşık 24 px ve üstü ya da 19 px kalın) en az **3:1**

Vurgu rengi zeminle 4.5:1'i tutturamıyorsa kite şu not yazılır: "Vurgu rengi sadece büyük yazıda ya da düz alan olarak kullanılır, küçük metinde kullanılmaz." `scripts/kit_dogrula.py` tüm renk çiftlerinin oranını hesaplar.

### Logodan palet çıkarmak
1. Logodaki baskın 1-2 rengi al. Biri ana renk olur.
2. Ana rengin çok açık bir tonunu zemin adayı olarak öner (ör. kırık beyaz, krem).
3. Metin için saf siyah yerine ana renge yakın çok koyu bir ton öner.
4. Vurgu için ana rengin tamamlayıcısına ya da sıcak bir tona bak.
5. Her çifti kontrast tablosuyla kontrol et ve kullanıcıya göster.

## 2. Tipografi

### Font eşleştirme
- En fazla 2 aile, gerekirse 1 vurgu fontu.
- Başlık karakterli olabilir, gövde sade ve okunaklı olur.
- Sık kullanılan güvenli eşleşmeler (kullanıcının aracında olup olmadığını sor):
  - Geometrik sans başlık + nötr sans gövde (ör. Montserrat + Open Sans)
  - Serif başlık + sans gövde (ör. Playfair Display + Inter)
  - Tek aile, farklı ağırlıklar (ör. Inter Bold + Inter Regular)
- Türkçe karakterleri (ş, ğ, ı, İ) desteklediğinden emin ol.

### Tip ölçeği
Boyutları rastgele değil, bir oranla seç. Gövde boyutundan başlayıp 1.25 ya da 1.333 ile çarp:

| Seviye | 1.25 oranı (gövde 16) | 1.333 oranı (gövde 16) |
|---|---|---|
| H1 | 39 | 51 |
| H2 | 31 | 38 |
| H3 | 25 | 28 |
| Gövde | 16 | 16 |
| Küçük | 13 | 12 |

Sosyal medya görsellerinde boyutlar 1080 px genişliğe göre büyütülür. Telefon ekranında okunması gereken en küçük metin yaklaşık 28-32 px olur (1080 px genişlikte).

### Satır arası ve harf aralığı
- Gövde satır arası 1.4-1.6
- Başlık satır arası 1.0-1.2
- Tamamı büyük harf etiketlerde harf aralığını biraz aç

## 3. Boşluk ve grid

- **Boşluk sistemi:** Tüm boşluklar bir temel birimin katları olur (ör. 8 px: 8, 16, 24, 32, 48, 64).
- **Kenar boşluğu:** Kısa kenarın en az %6-10'u.
- **Boş alan:** Tasarımın en az %25-35'i boş kalırsa ferah durur.
- **Grid:** Kare ve dikey sosyal görsellerde 4 ya da 6 kolon, sunumda 12 kolon yaygın bir başlangıçtır.
- **Hizalama:** Tek bir hizalama seç (sola ya da ortaya) ve bir tasarımda karıştırma.

## 4. Logo

- **Boşluk alanı:** Logonun çevresinde hiçbir öğenin girmediği alan. Genelde logodaki bir ölçüye bağlanır (ör. "logonun yüksekliğinin yarısı" ya da "simgenin genişliği").
- **En küçük boyut:** Dijitalde genişlik olarak px, baskıda mm verilir. Logo okunmaz hale geldiği boyutun biraz üstü seçilir.
- **Sürümler:** Ana (yatay), dikey, sadece simge, tek renk koyu, tek renk açık.
- **Sık yanlış kullanımlar:** esnetme, döndürme, renk değiştirme, gölge ya da efekt ekleme, karmaşık fotoğrafın üstüne koyma, çerçeveye sıkıştırma.

## 5. Ses ve ton

Ton 4 eksende tarif edilir. Her eksen için kullanıcı bir nokta seçer:

| Eksen | Bir uç | Diğer uç |
|---|---|---|
| Resmiyet | resmi | samimi |
| Ciddiyet | ciddi | esprili |
| Süs | sade | süslü |
| Mesafe | mesafeli | sıcak |

Ses sabit kalır, ton kanala göre ayarlanır. Ör. ses "sakin ve usta işi", Instagram'da ton daha samimi, e-postada daha net.

"Bu ama şu değil" kalıbı sesi netleştirir: "sakin ama sıkıcı değil", "uzman ama ukala değil".

## 6. Görsel dil

- **Fotoğraf:** ışık (doğal mı, stüdyo mu), renk (sıcak mı, soğuk mu), insan (var mı, yüz görünüyor mu), ortam (ev, sokak, stüdyo), kadraj (yakın mı, geniş mi).
- **İllüstrasyon:** çizgi kalınlığı, dolgu, renk sayısı, insan figürü stili.
- **İkon:** tek set, tek çizgi kalınlığı, çizgi ya da dolu ama karışık değil.
- **Grafik öğe:** markaya ait tekrar eden bir şekil, desen ya da çizgi tanınırlığı artırır.
