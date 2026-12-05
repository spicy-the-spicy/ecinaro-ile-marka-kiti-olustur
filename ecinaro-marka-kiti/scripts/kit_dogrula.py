#!/usr/bin/env python3
"""Marka kiti klasörünü doğrular.

Kullanım:
    python kit_dogrula.py <kit-klasoru>
    python kit_dogrula.py <skill-klasoru> --sadece-frontmatter

Sadece Python standart kütüphanesi kullanır.
Çıkış kodu: 0 = hata yok, 1 = en az bir hata var.
"""
import argparse
import itertools
import re
import sys
from pathlib import Path

ZORUNLU_DOSYALAR = ["SKILL.md", "dil-kurallari.md", "gorsel-kurallar.md"]
AD_DESENI = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
HEX_DESENI = re.compile(r"#[0-9A-Fa-f]{3,8}\b")
YER_TUTUCU = re.compile(r"\{\{[^}]*\}\}")
SATIR_SINIRI = 150


class Rapor:
    def __init__(self):
        self.hatalar = []
        self.uyarilar = []
        self.bilgiler = []

    def hata(self, m):
        self.hatalar.append(m)

    def uyari(self, m):
        self.uyarilar.append(m)

    def bilgi(self, m):
        self.bilgiler.append(m)

    def yazdir(self):
        for m in self.bilgiler:
            print(f"[BILGI] {m}")
        for m in self.uyarilar:
            print(f"[UYARI] {m}")
        for m in self.hatalar:
            print(f"[HATA]  {m}")
        print()
        print(f"Sonuc: {len(self.hatalar)} hata, {len(self.uyarilar)} uyari")
        print("GECTI" if not self.hatalar else "KALDI")


def oku(yol):
    return yol.read_text(encoding="utf-8-sig")


def frontmatter_ayikla(metin):
    if not metin.startswith("---"):
        return None, metin
    parcalar = metin.split("\n")
    bitis = None
    for i in range(1, len(parcalar)):
        if parcalar[i].strip() == "---":
            bitis = i
            break
    if bitis is None:
        return None, metin
    alanlar = {}
    anahtar = None
    for satir in parcalar[1:bitis]:
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", satir)
        if m:
            anahtar = m.group(1)
            alanlar[anahtar] = m.group(2).strip()
        elif anahtar and satir.startswith((" ", "\t")):
            alanlar[anahtar] += " " + satir.strip()
    for k, v in alanlar.items():
        if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
            alanlar[k] = v[1:-1]
    return alanlar, "\n".join(parcalar[bitis + 1:])


def frontmatter_kontrol(klasor, r):
    skill = klasor / "SKILL.md"
    if not skill.exists():
        r.hata("SKILL.md yok")
        return None
    alanlar, govde = frontmatter_ayikla(oku(skill))
    if alanlar is None:
        r.hata("SKILL.md frontmatter ile baslamiyor (ilk satir '---' olmali)")
        return None
    ad = alanlar.get("name", "")
    aciklama = alanlar.get("description", "")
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
        if len(aciklama) < 60:
            r.uyari("description cok kisa, tetik kelimeleri ekle")
        r.bilgi(f"name: {ad} | description: {len(aciklama)} karakter")
    return govde


def goreli_parlaklik(hex_kod):
    h = hex_kod.lstrip("#")
    kanallar = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    dogrusal = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in kanallar]
    return 0.2126 * dogrusal[0] + 0.7152 * dogrusal[1] + 0.0722 * dogrusal[2]


def kontrast(a, b):
    la, lb = goreli_parlaklik(a), goreli_parlaklik(b)
    acik, koyu = max(la, lb), min(la, lb)
    return (acik + 0.05) / (koyu + 0.05)


def kit_kontrol(klasor, govde, r):
    for ad in ZORUNLU_DOSYALAR[1:]:
        if not (klasor / ad).exists():
            r.hata(f"{ad} yok")
    varliklar = klasor / "varliklar"
    if not varliklar.is_dir():
        r.hata("varliklar/ klasoru yok")

    if govde is not None:
        for ad in ("dil-kurallari.md", "gorsel-kurallar.md"):
            if ad not in govde:
                r.uyari(f"SKILL.md haritasi {ad} dosyasindan bahsetmiyor")

    md_dosyalar = sorted(klasor.rglob("*.md"))
    for yol in md_dosyalar:
        metin = oku(yol)
        goreli = yol.relative_to(klasor).as_posix()
        for m in YER_TUTUCU.finditer(metin):
            r.hata(f"{goreli}: doldurulmamis alan {m.group(0)}")
        for i, satir in enumerate(metin.splitlines(), 1):
            if "BELİRSİZ" in satir or "BELIRSIZ" in satir:
                r.uyari(f"{goreli}:{i} belirsiz alan: {satir.strip()[:80]}")
        satir_sayisi = len(metin.splitlines())
        if satir_sayisi > SATIR_SINIRI:
            r.uyari(f"{goreli} {satir_sayisi} satir, bolmeyi dusun")

    gorsel = klasor / "gorsel-kurallar.md"
    if gorsel.exists():
        renkler = []
        for m in HEX_DESENI.finditer(oku(gorsel)):
            kod = m.group(0)
            if len(kod) != 7:
                r.hata(f"gorsel-kurallar.md: HEX '{kod}' 6 haneli olmali (#RRGGBB)")
            elif kod.upper() not in renkler:
                renkler.append(kod.upper())
        if not renkler:
            r.uyari("gorsel-kurallar.md icinde HEX renk bulunamadi")
        else:
            r.bilgi("Renkler: " + ", ".join(renkler))
            for a, b in itertools.combinations(renkler, 2):
                oran = kontrast(a, b)
                durum = "govde metni icin uygun" if oran >= 4.5 else (
                    "sadece buyuk baslik" if oran >= 3 else "metin icin zayif")
                r.bilgi(f"Kontrast {a} / {b}: {oran:.2f}:1 ({durum})")

    vreadme = varliklar / "README.md"
    if varliklar.is_dir():
        if not vreadme.exists():
            r.uyari("varliklar/README.md yok (her varligin nerede kullanildigini yaz)")
        else:
            anilan = set(re.findall(r"([A-Za-z0-9_.-]+\.(?:png|jpg|jpeg|svg|pdf|webp))", oku(vreadme)))
            for ad in sorted(anilan):
                if not (varliklar / ad).exists():
                    r.uyari(f"varliklar/README.md '{ad}' dosyasindan bahsediyor ama dosya yok")
            mevcut = [p.name for p in varliklar.iterdir() if p.is_file() and p.name != "README.md"]
            r.bilgi(f"varliklar/: {len(mevcut)} dosya")


def main():
    ap = argparse.ArgumentParser(description="Marka kiti klasorunu dogrular.")
    ap.add_argument("klasor")
    ap.add_argument("--sadece-frontmatter", action="store_true",
                    help="Sadece SKILL.md frontmatter kurallarini kontrol et")
    args = ap.parse_args()
    klasor = Path(args.klasor).resolve()
    if not klasor.is_dir():
        print(f"[HATA]  klasor bulunamadi: {klasor}")
        return 1
    r = Rapor()
    print(f"Kontrol: {klasor}\n")
    govde = frontmatter_kontrol(klasor, r)
    if not args.sadece_frontmatter:
        kit_kontrol(klasor, govde, r)
    r.yazdir()
    return 1 if r.hatalar else 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    sys.exit(main())
