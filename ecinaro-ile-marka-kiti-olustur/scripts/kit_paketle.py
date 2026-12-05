#!/usr/bin/env python3
"""Skill klasörünü claude.ai'ye yüklenecek zip dosyasına çevirir.

Kullanım:
    python kit_paketle.py <skill-klasoru> [--cikti <klasor>] [--dogrulamadan]

Zip'in içinde en üstte skill klasörü durur (ornek: yaprak-kahve-marka-kiti/SKILL.md).
Önce kit_dogrula.py ile kontrol eder. Hata varsa paketlemez.
Sadece Python standart kütüphanesi kullanır.
"""
import argparse
import subprocess
import sys
import zipfile
from pathlib import Path

ATLA = {".DS_Store", "Thumbs.db", "desktop.ini"}
ATLA_KLASOR = {"__pycache__", ".git"}


def main():
    ap = argparse.ArgumentParser(description="Skill klasorunu zip yapar.")
    ap.add_argument("klasor")
    ap.add_argument("--cikti", default=".", help="Zip'in yazilacagi klasor")
    ap.add_argument("--dogrulamadan", action="store_true", help="Dogrulamayi atla")
    ap.add_argument("--sadece-frontmatter", action="store_true",
                    help="Kit degil, normal skill paketleniyorsa")
    ap.add_argument("--seviye", choices=["hizli", "standart", "kapsamli"], default="standart",
                    help="Dogrulamada kullanilacak kit seviyesi")
    ap.add_argument("--hizli", action="store_true", help="--seviye hizli ile ayni")
    args = ap.parse_args()
    if args.hizli:
        args.seviye = "hizli"

    klasor = Path(args.klasor).resolve()
    if not (klasor / "SKILL.md").exists():
        print(f"[HATA]  {klasor} icinde SKILL.md yok. Ornek kitte harita SKILL.ornek.md adiyla durur,")
        print("        paketlemeden once kopyasinda adini SKILL.md yap.")
        return 1

    if not args.dogrulamadan:
        dogrulayici = Path(__file__).with_name("kit_dogrula.py")
        komut = [sys.executable, str(dogrulayici), str(klasor)]
        if args.sadece_frontmatter:
            komut.append("--sadece-frontmatter")
        else:
            komut += ["--seviye", args.seviye]
        sonuc = subprocess.run(komut)
        if sonuc.returncode != 0:
            print("\nDogrulama kaldi, paketlenmedi. Hatalari duzelt ya da --dogrulamadan kullan.")
            return 1
        print()

    cikti = Path(args.cikti).resolve()
    cikti.mkdir(parents=True, exist_ok=True)
    zip_yolu = cikti / f"{klasor.name}.zip"

    sayi = 0
    with zipfile.ZipFile(zip_yolu, "w", zipfile.ZIP_DEFLATED) as z:
        for yol in sorted(klasor.rglob("*")):
            if not yol.is_file():
                continue
            if yol.name in ATLA or any(p in ATLA_KLASOR for p in yol.parts):
                continue
            arsiv_adi = (Path(klasor.name) / yol.relative_to(klasor)).as_posix()
            z.write(yol, arsiv_adi)
            sayi += 1

    boyut = zip_yolu.stat().st_size / 1024
    print(f"Paket hazir: {zip_yolu} ({sayi} dosya, {boyut:.1f} KB)")
    print("claude.ai: Customize > Skills > Upload skill ile bu zip'i yukle.")
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    sys.exit(main())
