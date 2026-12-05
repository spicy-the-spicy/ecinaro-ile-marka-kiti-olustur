#!/usr/bin/env python3
"""Marka kitinden tek sayfalık HTML marka rehberi üretir.

Kullanım:
    python kit_rehber.py <kit-klasoru> [--cikti <dosya.html>]

Varsayılan çıktı: <kit-klasoru>/marka-rehberi.html
Renk örnekleri, kontrast tablosu, logolar ve tüm kurallar tek sayfada olur.
Görseller dosyanın içine gömülür, HTML tek başına paylaşılabilir.
Sadece Python standart kütüphanesi kullanır.
"""
import argparse
import base64
import html
import itertools
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_dogrula as kd  # noqa: E402

SIRA = [
    ("marka-ozu.md", "Marka özü"),
    ("hedef-kitle.md", "Hedef kitle"),
    ("mesaj-cercevesi.md", "Mesaj çerçevesi"),
    ("dil-kurallari.md", "Dil kuralları"),
    ("yazim-kilavuzu.md", "Yazım kılavuzu"),
    ("gorsel-kurallar.md", "Görsel kurallar"),
    ("logo-kullanimi.md", "Logo kullanımı"),
    ("gorsel-dil.md", "Görsel dil"),
    ("kanal-kurallari.md", "Kanal kuralları"),
    ("hareket-ve-video.md", "Hareket ve video"),
    ("sablonlar.md", "Şablonlar"),
    ("baski-ve-ambalaj.md", "Baskı ve ambalaj"),
    ("dijital-arayuz.md", "Dijital arayüz"),
    ("musteri-iletisimi.md", "Müşteri iletişimi"),
    ("yasal-kullanim.md", "Yasal kullanım"),
    ("yonetim.md", "Yönetim"),
    ("degisiklik-gunlugu.md", "Değişiklik günlüğü"),
]
MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml", ".webp": "image/webp"}


def satir_ici(metin):
    metin = html.escape(metin)
    metin = re.sub(r"`([^`]+)`", r"<code>\1</code>", metin)
    metin = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", metin)
    metin = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", metin)
    metin = re.sub(r"(#[0-9A-Fa-f]{6})\b",
                   r'<span class="chip" style="background:\1"></span>\1', metin)
    return metin


def md_html(metin):
    """Kit dosyalarında geçen basit markdown alt kümesini HTML'e çevirir."""
    cikti, satirlar, i = [], metin.splitlines(), 0
    while i < len(satirlar):
        s = satirlar[i]
        if s.startswith("```"):
            blok = []
            i += 1
            while i < len(satirlar) and not satirlar[i].startswith("```"):
                blok.append(satirlar[i])
                i += 1
            cikti.append("<pre>" + html.escape("\n".join(blok)) + "</pre>")
        elif s.strip().startswith("|"):
            tablo = []
            while i < len(satirlar) and satirlar[i].strip().startswith("|"):
                tablo.append([h.strip() for h in satirlar[i].strip().strip("|").split("|")])
                i += 1
            i -= 1
            govde = [t for t in tablo[1:] if not all(re.fullmatch(r":?-+:?", h) for h in t)]
            th = "".join(f"<th>{satir_ici(h)}</th>" for h in tablo[0])
            trs = "".join("<tr>" + "".join(f"<td>{satir_ici(h)}</td>" for h in t) + "</tr>" for t in govde)
            cikti.append(f"<table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>")
        elif re.match(r"^\s*[-*] ", s):
            ogeler = []
            while i < len(satirlar) and re.match(r"^\s*[-*] ", satirlar[i]):
                ogeler.append(re.sub(r"^\s*[-*] ", "", satirlar[i]))
                i += 1
            i -= 1
            cikti.append("<ul>" + "".join(f"<li>{satir_ici(o)}</li>" for o in ogeler) + "</ul>")
        elif re.match(r"^\d+\. ", s):
            ogeler = []
            while i < len(satirlar) and re.match(r"^\d+\. ", satirlar[i]):
                ogeler.append(re.sub(r"^\d+\. ", "", satirlar[i]))
                i += 1
            i -= 1
            cikti.append("<ol>" + "".join(f"<li>{satir_ici(o)}</li>" for o in ogeler) + "</ol>")
        elif s.startswith(">"):
            cikti.append(f"<blockquote>{satir_ici(s.lstrip('> '))}</blockquote>")
        elif m := re.match(r"^(#{1,4})\s+(.*)$", s):
            seviye = min(len(m.group(1)) + 1, 5)
            cikti.append(f"<h{seviye}>{satir_ici(m.group(2))}</h{seviye}>")
        elif s.strip():
            cikti.append(f"<p>{satir_ici(s)}</p>")
        i += 1
    return "\n".join(cikti)


def gom(yol):
    veri = base64.b64encode(yol.read_bytes()).decode("ascii")
    return f"data:{MIME.get(yol.suffix.lower(), 'application/octet-stream')};base64,{veri}"


def font_adlari(metin):
    sonuc = {}
    for satir in (kd.bolum(metin, "Yazı tipleri") or "").splitlines():
        h = [x.strip() for x in satir.strip().strip("|").split("|")]
        if len(h) >= 3 and h[0] in ("Başlık", "Gövde"):
            sonuc[h[0]] = [h[1], h[2]]
    return sonuc


def main():
    ap = argparse.ArgumentParser(description="Kitten HTML marka rehberi uretir.")
    ap.add_argument("klasor")
    ap.add_argument("--cikti")
    args = ap.parse_args()
    klasor = Path(args.klasor).resolve()
    skill = kd.skill_dosyasi(klasor)
    if skill is None:
        print(f"[HATA] {klasor} icinde SKILL.md yok")
        return 1

    alanlar, skill_govde = kd.frontmatter_ayikla(kd.oku(skill))
    baslik_m = re.search(r"^#\s+(.+)$", skill_govde, re.M)
    baslik = baslik_m.group(1) if baslik_m else klasor.name

    gorsel = klasor / "gorsel-kurallar.md"
    gorsel_metin = kd.oku(gorsel) if gorsel.exists() else ""
    renkler = kd.renkleri_oku(gorsel_metin)
    zemin = kd.rol_bul(renkler, "zemin") or {"hex": "#FFFFFF"}
    ana = kd.rol_bul(renkler, "ana") or {"hex": "#111111"}
    yazi = kd.rol_bul(renkler, "metin") or {"hex": "#333333"}
    fontlar = font_adlari(gorsel_metin)
    bf = ", ".join(f"'{f}'" for f in fontlar.get("Başlık", [])) or "sans-serif"
    gf = ", ".join(f"'{f}'" for f in fontlar.get("Gövde", [])) or "sans-serif"

    bolumler, icindekiler = [], []

    if renkler:
        kartlar = "".join(
            f'<div class="kart"><div class="ornek" style="background:{x["hex"]}"></div>'
            f'<b>{html.escape(x["rol"])}</b><span>{html.escape(x["ad"])}</span>'
            f'<code>{x["hex"]}</code><code>RGB {", ".join(map(str, kd.hex_rgb(x["hex"])))}</code></div>'
            for x in renkler)
        satirlar = "".join(
            f'<tr><td><span class="onizleme" style="background:{a["hex"]};color:{b["hex"]}">Aa</span>'
            f'<span class="onizleme" style="background:{b["hex"]};color:{a["hex"]}">Aa</span></td>'
            f'<td>{html.escape(a["rol"])} / {html.escape(b["rol"])}</td>'
            f'<td>{kd.kontrast(a["hex"], b["hex"]):.2f}:1</td><td>{kd.kontrast_durumu(kd.kontrast(a["hex"], b["hex"]))}</td></tr>'
            for a, b in itertools.combinations(renkler, 2))
        bolumler.append(
            '<section id="palet"><h2>Renk paleti</h2>'
            f'<div class="palet">{kartlar}</div><h3>Kontrast</h3>'
            '<table><thead><tr><th>Önizleme</th><th>Çift</th><th>Oran</th><th>Kullanım</th></tr></thead>'
            f'<tbody>{satirlar}</tbody></table></section>')
        icindekiler.append(("palet", "Renk paleti"))

    varliklar = klasor / "varliklar"
    if varliklar.is_dir():
        kutular = []
        for yol in sorted(varliklar.iterdir()):
            if yol.suffix.lower() not in MIME:
                continue
            arka = ana["hex"] if "koyu" in yol.stem else zemin["hex"]
            kutular.append(f'<figure style="background:{arka}"><img src="{gom(yol)}" alt="{html.escape(yol.name)}">'
                           f'<figcaption>{html.escape(yol.name)}</figcaption></figure>')
        if kutular:
            bolumler.append('<section id="varliklar"><h2>Varlıklar</h2>'
                            f'<div class="varliklar">{"".join(kutular)}</div></section>')
            icindekiler.append(("varliklar", "Varlıklar"))

    for ad, etiket in SIRA:
        yol = klasor / ad
        if not yol.exists():
            continue
        metin = re.sub(r"^#\s+.*$", "", kd.oku(yol), count=1, flags=re.M)
        kimlik = ad.replace(".md", "")
        bolumler.append(f'<section id="{kimlik}"><h2>{etiket}</h2>{md_html(metin)}</section>')
        icindekiler.append((kimlik, etiket))

    tanim = html.escape((alanlar or {}).get("description", ""))
    menu = "".join(f'<a href="#{k}">{html.escape(e)}</a>' for k, e in icindekiler)
    sayfa = f"""<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(baslik)} rehberi</title>
<style>
:root {{ --zemin:{zemin['hex']}; --ana:{ana['hex']}; --yazi:{yazi['hex']}; }}
* {{ box-sizing:border-box; }}
body {{ margin:0; background:var(--zemin); color:var(--yazi); font-family:{gf}, system-ui, sans-serif; line-height:1.55; }}
header {{ background:var(--ana); color:var(--zemin); padding:72px 8vw 56px; }}
header h1 {{ font-family:{bf}, system-ui, sans-serif; font-size:clamp(36px,6vw,72px); margin:0 0 12px; line-height:1.05; }}
header p {{ max-width:760px; opacity:.85; margin:0; }}
nav {{ position:sticky; top:0; background:var(--zemin); border-bottom:1px solid rgba(0,0,0,.08); padding:12px 8vw; display:flex; gap:18px; flex-wrap:wrap; font-size:14px; z-index:2; }}
nav a {{ color:var(--ana); text-decoration:none; }}
main {{ padding:24px 8vw 96px; max-width:1200px; }}
section {{ padding:40px 0; border-bottom:1px solid rgba(0,0,0,.08); }}
h2 {{ font-family:{bf}, system-ui, sans-serif; color:var(--ana); font-size:32px; margin:0 0 16px; }}
h3, h4 {{ font-family:{bf}, system-ui, sans-serif; color:var(--ana); margin:28px 0 8px; }}
table {{ border-collapse:collapse; width:100%; margin:12px 0; font-size:15px; background:rgba(255,255,255,.35); }}
th, td {{ text-align:left; padding:8px 10px; border-bottom:1px solid rgba(0,0,0,.08); vertical-align:top; }}
th {{ color:var(--ana); }}
code {{ background:rgba(0,0,0,.06); padding:1px 5px; border-radius:4px; font-size:.92em; }}
pre {{ background:rgba(0,0,0,.06); padding:14px; border-radius:6px; overflow:auto; }}
blockquote {{ margin:8px 0; padding:8px 14px; border-left:3px solid var(--ana); opacity:.85; }}
.chip {{ display:inline-block; width:.9em; height:.9em; border-radius:2px; margin-right:4px; vertical-align:-1px; border:1px solid rgba(0,0,0,.15); }}
.palet {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(180px,1fr)); gap:16px; }}
.kart {{ display:flex; flex-direction:column; gap:4px; font-size:14px; }}
.kart .ornek {{ height:120px; border-radius:6px; border:1px solid rgba(0,0,0,.1); margin-bottom:6px; }}
.onizleme {{ display:inline-block; padding:4px 10px; margin-right:6px; border-radius:4px; font-weight:700; }}
.varliklar {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(240px,1fr)); gap:16px; }}
figure {{ margin:0; border-radius:6px; padding:24px; display:flex; flex-direction:column; align-items:center; gap:10px; border:1px solid rgba(0,0,0,.1); }}
figure img {{ max-width:100%; max-height:220px; object-fit:contain; }}
figcaption {{ font-size:13px; background:rgba(255,255,255,.8); color:#222; padding:2px 8px; border-radius:4px; }}
</style></head><body>
<header><h1>{html.escape(baslik)}</h1><p>{tanim}</p></header>
<nav>{menu}</nav>
<main>{''.join(bolumler)}</main>
</body></html>"""
    cikti = Path(args.cikti).resolve() if args.cikti else klasor / "marka-rehberi.html"
    cikti.write_text(sayfa, encoding="utf-8")
    print(f"Rehber hazir: {cikti} ({len(icindekiler)} bolum, {cikti.stat().st_size / 1024:.1f} KB)")
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    sys.exit(main())
