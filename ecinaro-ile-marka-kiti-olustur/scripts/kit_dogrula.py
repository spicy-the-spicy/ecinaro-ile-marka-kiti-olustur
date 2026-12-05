#!/usr/bin/env python3
"""Marka kiti klasörünü doğrular.

Kullanım:
    python kit_dogrula.py <kit-klasoru>                    # standart kit
    python kit_dogrula.py <kit-klasoru> --seviye hizli     # hızlı kit (--hizli da olur)
    python kit_dogrula.py <kit-klasoru> --seviye kapsamli  # standart + en az 1 modül
    python kit_dogrula.py <skill-klasoru> --sadece-frontmatter

Sadece Python standart kütüphanesi kullanır.
Çıkış kodu: 0 = hata yok, 1 = en az bir hata var.
"""
import argparse
import itertools
import re
import sys
from pathlib import Path

HIZLI_DOSYALAR = ["dil-kurallari.md", "gorsel-kurallar.md", "degisiklik-gunlugu.md"]
STANDART_DOSYALAR = HIZLI_DOSYALAR + [
    "marka-ozu.md", "hedef-kitle.md", "mesaj-cercevesi.md", "yazim-kilavuzu.md",
    "logo-kullanimi.md", "gorsel-dil.md", "kanal-kurallari.md", "yonetim.md",
]
MODULLER = [
    "hareket-ve-video.md", "sablonlar.md", "baski-ve-ambalaj.md",
    "dijital-arayuz.md", "musteri-iletisimi.md", "yasal-kullanim.md",
]
ZORUNLU_BASLIKLAR = {
    "marka-ozu.md": ["Amaç", "Değerler", "Konumlandırma", "Kişilik"],
    "hedef-kitle.md": ["Ana kitle", "İtirazlar ve cevaplar"],
    "mesaj-cercevesi.md": ["Değer önerisi", "Ana mesajlar", "İçerik sütunları", "Tanıtım metinleri"],
    "dil-kurallari.md": ["Ses", "Kanala göre ton", "Yasak kelimeler", "CTA"],
    "yazim-kilavuzu.md": ["Büyük ve küçük harf", "Sayı ve tarih", "Noktalama"],
    "gorsel-kurallar.md": ["Renkler", "Yazı tipleri", "Boşluk ve hizalama"],
    "logo-kullanimi.md": ["Sürümler", "Boşluk alanı", "En küçük boyut", "Yanlış kullanım"],
    "gorsel-dil.md": ["Kullanılır", "Kullanılmaz"],
    "kanal-kurallari.md": ["Ölçüler"],
    "yonetim.md": ["Sahiplik ve onay", "Dosyaların yeri"],
    "hareket-ve-video.md": ["Açılış ve kapanış", "Altyazı"],
    "sablonlar.md": ["Şablon listesi"],
    "baski-ve-ambalaj.md": ["Baskı renkleri"],
    "dijital-arayuz.md": ["Etkileşim renkleri"],
    "musteri-iletisimi.md": ["Cevap ilkeleri", "Şikayet", "Kriz"],
    "yasal-kullanim.md": ["Marka adı yazımı"],
}
SKILL_ADLARI = ["SKILL.md", "SKILL.ornek.md"]
AD_DESENI = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
HEX_DESENI = re.compile(r"#[0-9A-Fa-f]{3,8}\b")
YER_TUTUCU = re.compile(r"\{\{[^}]*\}\}")
TARIH = re.compile(r"\d{4}-\d{2}-\d{2}")
SATIR_SINIRI = 150


class Rapor:
    def __init__(self):
        self.hatalar, self.uyarilar, self.bilgiler = [], [], []

    def hata(self, m):
        self.hatalar.append(m)

    def uyari(self, m):
        self.uyarilar.append(m)

    def bilgi(self, m):
        self.bilgiler.append(m)

    def yazdir(self):
        for etiket, liste in (("BILGI", self.bilgiler), ("UYARI", self.uyarilar), ("HATA ", self.hatalar)):
            for m in liste:
                print(f"[{etiket}] {m}")
        print(f"\nSonuc: {len(self.hatalar)} hata, {len(self.uyarilar)} uyari")
        print("GECTI" if not self.hatalar else "KALDI")


def oku(yol):
    return yol.read_text(encoding="utf-8-sig")


def skill_dosyasi(klasor):
    for ad in SKILL_ADLARI:
        if (klasor / ad).exists():
            return klasor / ad
    return None


def frontmatter_ayikla(metin):
    if not metin.startswith("---"):
        return None, metin
    satirlar = metin.split("\n")
    bitis = next((i for i in range(1, len(satirlar)) if satirlar[i].strip() == "---"), None)
    if bitis is None:
        return None, metin
    alanlar, anahtar = {}, None
    for satir in satirlar[1:bitis]:
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", satir)
        if m:
            anahtar = m.group(1)
            alanlar[anahtar] = m.group(2).strip()
        elif anahtar and satir.startswith((" ", "\t")):
            alanlar[anahtar] += " " + satir.strip()
    for k, v in alanlar.items():
        if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
            alanlar[k] = v[1:-1]
    return alanlar, "\n".join(satirlar[bitis + 1:])


def bolum(metin, baslik):
    """'## baslik' altındaki metni bir sonraki '## ' başlığına kadar döndürür."""
    m = re.search(rf"^##\s+{re.escape(baslik)}\s*$(.*?)(?=^##\s|\Z)", metin, re.M | re.S)
    return m.group(1) if m else None


def renkleri_oku(metin):
    """gorsel-kurallar.md Renkler tablosundan [{rol, ad, hex, rgb}] döndürür."""
    renkler = []
    govde = bolum(metin, "Renkler") or ""
    for satir in govde.splitlines():
        if not satir.strip().startswith("|"):
            continue
        hucreler = [h.strip() for h in satir.strip().strip("|").split("|")]
        hexler = [h for h in hucreler if re.fullmatch(r"#[0-9A-Fa-f]{6}", h)]
        if not hexler:
            continue
        hex_kod = hexler[0].upper()
        rgb = None
        for h in hucreler:
            m = re.fullmatch(r"(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})", h)
            if m:
                rgb = tuple(int(x) for x in m.groups())
        renkler.append({
            "rol": hucreler[0],
            "ad": hucreler[1] if len(hucreler) > 2 and hucreler[1] != hexler[0] else "",
            "hex": hex_kod,
            "rgb": rgb,
        })
    return renkler


def hex_rgb(hex_kod):
    h = hex_kod.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def goreli_parlaklik(hex_kod):
    dogrusal = []
    for c in hex_rgb(hex_kod):
        c /= 255
        dogrusal.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * dogrusal[0] + 0.7152 * dogrusal[1] + 0.0722 * dogrusal[2]


def kontrast(a, b):
    la, lb = goreli_parlaklik(a), goreli_parlaklik(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def kontrast_durumu(oran):
    if oran >= 4.5:
        return "her boyutta metin"
    if oran >= 3:
        return "sadece buyuk yazi"
    return "metin icin zayif"


def rol_bul(renkler, anahtar):
    return next((r for r in renkler if anahtar in r["rol"].lower()), None)


def frontmatter_kontrol(klasor, r):
    skill = skill_dosyasi(klasor)
    if skill is None:
        r.hata("SKILL.md yok")
        return None
    if skill.name != "SKILL.md":
        r.bilgi(f"{skill.name} ornek harita olarak okundu (gercek kitte adi SKILL.md olur)")
    alanlar, govde = frontmatter_ayikla(oku(skill))
    if alanlar is None:
        r.hata(f"{skill.name} frontmatter ile baslamiyor (ilk satir '---' olmali)")
        return None
    ad, aciklama = alanlar.get("name", ""), alanlar.get("description", "")
    if not ad:
        r.hata("frontmatter: 'name' yok")
    else:
        if not AD_DESENI.match(ad):
            r.hata(f"name '{ad}' sadece kucuk harf, rakam ve tire icermeli")
        if len(ad) > 64:
            r.hata(f"name 64 karakteri asiyor ({len(ad)})")
        if "claude" in ad or "anthropic" in ad:
            r.hata("name icinde 'claude' ya da 'anthropic' kullanilamaz")
        if ad != klasor.name:
            r.uyari(f"name '{ad}' klasor adiyla ('{klasor.name}') ayni degil")
    if not aciklama:
        r.hata("frontmatter: 'description' yok")
    else:
        if len(aciklama) > 1024:
            r.hata(f"description 1024 karakteri asiyor ({len(aciklama)})")
        if "<" in aciklama or ">" in aciklama:
            r.hata("description icinde '<' ya da '>' kullanilamaz")
        if len(aciklama) < 80:
            r.uyari("description cok kisa, tetik ifadeleri ekle")
        r.bilgi(f"name: {ad} | description: {len(aciklama)} karakter")
    return govde


def kit_kontrol(klasor, govde, seviye, r):
    beklenen = HIZLI_DOSYALAR if seviye == "hizli" else STANDART_DOSYALAR
    r.bilgi(f"Kit seviyesi: {seviye}")
    for ad in beklenen:
        if not (klasor / ad).exists():
            r.hata(f"{ad} yok ({seviye} kitte zorunlu)")
    moduller = [m for m in MODULLER if (klasor / m).exists()]
    r.bilgi("Moduller: " + (", ".join(moduller) if moduller else "yok"))
    if seviye == "kapsamli" and not moduller:
        r.hata("kapsamli kitte en az 1 modul olmali: " + ", ".join(MODULLER))
    bilinen = set(STANDART_DOSYALAR) | set(MODULLER)
    for p in sorted(klasor.glob("*.md")):
        if p.name not in bilinen and p.name not in SKILL_ADLARI:
            r.bilgi(f"{p.name} standart bir kit dosyasi degil, ek dosya sayildi")
    varliklar = klasor / "varliklar"
    if not varliklar.is_dir():
        r.hata("varliklar/ klasoru yok")

    kok_md = sorted(p.name for p in klasor.glob("*.md") if p.name not in SKILL_ADLARI)
    if govde is not None:
        for ad in kok_md:
            if ad not in govde:
                r.uyari(f"harita (SKILL.md) {ad} dosyasindan bahsetmiyor")
        for ad in sorted(set(re.findall(r"`([a-z0-9-]+\.md)`", govde))):
            if not (klasor / ad).exists():
                r.uyari(f"harita (SKILL.md) {ad} dosyasini aniyor ama dosya yok")

    for ad, basliklar in ZORUNLU_BASLIKLAR.items():
        yol = klasor / ad
        if not yol.exists():
            continue
        metin = oku(yol)
        for b in basliklar:
            if bolum(metin, b) is None:
                r.hata(f"{ad}: '## {b}' basligi yok")

    for yol in sorted(klasor.rglob("*.md")):
        metin = oku(yol)
        goreli = yol.relative_to(klasor).as_posix()
        for m in YER_TUTUCU.finditer(metin):
            r.hata(f"{goreli}: doldurulmamis alan {m.group(0)}")
        for i, satir in enumerate(metin.splitlines(), 1):
            if "BELİRSİZ" in satir or "BELIRSIZ" in satir:
                r.uyari(f"{goreli}:{i} belirsiz alan: {satir.strip()[:80]}")
        if len(metin.splitlines()) > SATIR_SINIRI:
            r.uyari(f"{goreli} {len(metin.splitlines())} satir, bolmeyi dusun")

    gunluk = klasor / "degisiklik-gunlugu.md"
    if gunluk.exists() and not TARIH.search(oku(gunluk)):
        r.uyari("degisiklik-gunlugu.md icinde tarihli kayit yok (YYYY-AA-GG)")

    renk_kontrol(klasor, r)
    varlik_kontrol(varliklar, r)


def renk_kontrol(klasor, r):
    yol = klasor / "gorsel-kurallar.md"
    if not yol.exists():
        return
    metin = oku(yol)
    for m in HEX_DESENI.finditer(metin):
        if len(m.group(0)) != 7:
            r.hata(f"gorsel-kurallar.md: HEX '{m.group(0)}' 6 haneli olmali (#RRGGBB)")
    renkler = renkleri_oku(metin)
    if not renkler:
        r.hata("gorsel-kurallar.md: Renkler tablosunda HEX bulunamadi")
        return
    tablo_hexleri = {x["hex"] for x in renkler}
    for m in HEX_DESENI.finditer(metin):
        kod = m.group(0).upper()
        if len(kod) == 7 and kod not in tablo_hexleri:
            r.uyari(f"gorsel-kurallar.md: {kod} renk tablosunda yok")
    for x in renkler:
        etiket = f"{x['rol']} {x['hex']}"
        if x["rgb"] is None:
            r.uyari(f"{etiket}: RGB yazilmamis")
        elif x["rgb"] != hex_rgb(x["hex"]):
            r.hata(f"{etiket}: RGB {x['rgb']} HEX ile uyusmuyor, dogrusu {hex_rgb(x['hex'])}")
    r.bilgi("Renkler: " + ", ".join(f"{x['rol']} {x['hex']}" for x in renkler))
    for a, b in itertools.combinations(renkler, 2):
        oran = kontrast(a["hex"], b["hex"])
        r.bilgi(f"Kontrast {a['hex']} / {b['hex']}: {oran:.2f}:1 ({kontrast_durumu(oran)})")

    zemin, yazi, vurgu = rol_bul(renkler, "zemin"), rol_bul(renkler, "metin"), rol_bul(renkler, "vurgu")
    if zemin and yazi and kontrast(zemin["hex"], yazi["hex"]) < 4.5:
        r.hata(f"Metin rengi zeminde okunmuyor: {kontrast(zemin['hex'], yazi['hex']):.2f}:1 (en az 4.5:1)")
    if zemin and vurgu:
        oran = kontrast(zemin["hex"], vurgu["hex"])
        if oran < 4.5 and "büyük" not in metin.lower() and "buyuk" not in metin.lower():
            r.uyari(f"Vurgu zeminde {oran:.2f}:1. Kite 'sadece buyuk yazida kullanilir' notu ekle")


def varlik_kontrol(varliklar, r):
    if not varliklar.is_dir():
        return
    vreadme = varliklar / "README.md"
    if not vreadme.exists():
        r.uyari("varliklar/README.md yok (her varligin nerede kullanildigini yaz)")
        return
    anilan = set(re.findall(r"([A-Za-z0-9_.-]+\.(?:png|jpg|jpeg|svg|pdf|webp))", oku(vreadme)))
    for ad in sorted(anilan):
        if not (varliklar / ad).exists():
            r.uyari(f"varliklar/README.md '{ad}' dosyasindan bahsediyor ama dosya yok")
    mevcut = [p.name for p in varliklar.iterdir() if p.is_file() and p.name != "README.md"]
    for ad in mevcut:
        if ad not in anilan:
            r.uyari(f"varliklar/{ad} README.md icinde anlatilmamis")
    r.bilgi(f"varliklar/: {len(mevcut)} dosya")


def main():
    ap = argparse.ArgumentParser(description="Marka kiti klasorunu dogrular.")
    ap.add_argument("klasor")
    ap.add_argument("--seviye", choices=["hizli", "standart", "kapsamli"], default="standart",
                    help="Kit seviyesi (varsayilan: standart)")
    ap.add_argument("--hizli", action="store_true", help="--seviye hizli ile ayni")
    ap.add_argument("--sadece-frontmatter", action="store_true",
                    help="Sadece SKILL.md frontmatter kurallarini kontrol et")
    args = ap.parse_args()
    if args.hizli:
        args.seviye = "hizli"
    klasor = Path(args.klasor).resolve()
    if not klasor.is_dir():
        print(f"[HATA ] klasor bulunamadi: {klasor}")
        return 1
    r = Rapor()
    print(f"Kontrol: {klasor}\n")
    govde = frontmatter_kontrol(klasor, r)
    if not args.sadece_frontmatter:
        kit_kontrol(klasor, govde, args.seviye, r)
    r.yazdir()
    return 1 if r.hatalar else 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    sys.exit(main())
