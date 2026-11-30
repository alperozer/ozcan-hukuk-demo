#!/usr/bin/env python3
"""Özcan Hukuk kartvizitleri — siteyle aynı logo, renk ve yazı tipleri.

Ölçü: 85 × 55 mm kesim + her kenarda 3 mm taşma payı = 91 × 61 mm sayfa.
Metinler kesim çizgisinden en az 5 mm içeride (güvenli alan).
Her kişi için 2 sayfalık PDF: 1. sayfa ön yüz (logo), 2. sayfa arka yüz (bilgiler).

Kullanım:  python3 _kartvizit/build.py   → _kartvizit/pdf/*.pdf ve _kartvizit/onizleme/*.png
"""
import re, subprocess
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

b = (ROOT / "_build.py").read_text(encoding="utf-8")
MARK_O = re.search(r'MARK_O = "([^"]+)"', b).group(1)
MARK_SCALE = re.search(r'MARK_SCALE = """(.*?)"""', b, re.S).group(1)

NAVY, GOLD, GOLD_SOFT, GOLD_INK = "#14213D", "#A7804A", "#D4B483", "#86612F"  # GOLD_INK: beyazda küçük yazı için koyu bronz

PEOPLE = [
    ("aydin-ozcan", "Av. Aydın Özcan", "Kurucu Avukat · Marka Vekili"),
    ("gizem-ozcan-haliloglu", "Av. Gizem Özcan Haliloğlu", "Avukat"),
    ("ayberk-ozcan", "Av. Ayberk Özcan", "Avukat"),
]
PHONE = "0232 464 30 00"
MAIL = "av.aydinozcan@hotmail.com"
WEB = "www.ozcanhukuk.gen.tr"
ADDR = ["Mansuroğlu Mah. 288/4 Sk. No:14", "Eminoğlu Plaza K:7 D:72", "Bayraklı / İzmir"]

def mark(body, scale):
    return (f'<svg viewBox="0 0 64 84"><path fill="{body}" fill-rule="evenodd" d="{MARK_O}"/>'
            f'<g fill="{scale}">{MARK_SCALE}</g></svg>')

CSS = f"""
@page {{ size: 91mm 61mm; margin: 0; }}
* {{ box-sizing: border-box; }}
html, body {{ margin: 0; }}
body {{ font-family: "Inter Tight", sans-serif; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
.card {{ width: 91mm; height: 61mm; position: relative; overflow: hidden; page-break-after: always; break-after: page; }}
.card:last-child {{ page-break-after: auto; break-after: auto; }}
/* trim = 3mm içeride; güvenli alan = trim + 5mm */
.safe {{ position: absolute; inset: 8mm; }}

/* Ön yüz */
.front {{ background: {NAVY}; color: #fff; display: grid; place-items: center; }}
.lockup {{ display: flex; align-items: center; gap: 4.2mm; }}
.lockup svg {{ width: 11.2mm; height: 14.7mm; }}
.lockup .rule {{ width: .25mm; height: 12mm; background: rgba(255,255,255,.28); }}
.lockup .txt {{ display: grid; gap: 2.2mm; }}
.lockup .name {{ font: 500 18pt/.8 "Newsreader", serif; font-variation-settings: "opsz" 72; letter-spacing: .22em; margin-right: -.22em; }}
.lockup .sub {{ font: 600 6.2pt/1 "Inter Tight", sans-serif; letter-spacing: .34em; margin-right: -.34em; color: rgba(255,255,255,.72); white-space: nowrap; }}
.front .web {{ position: absolute; left: 0; right: 0; bottom: 8mm; text-align: center; font: 600 5.6pt/1 "Inter Tight"; letter-spacing: .28em; color: {GOLD_SOFT}; }}

/* Arka yüz */
.back {{ background: #fff; color: {NAVY}; }}
.back .safe {{ display: grid; grid-template-rows: auto 1fr auto; }}
.back .top {{ display: flex; justify-content: space-between; align-items: flex-start; gap: 4mm; }}
.back h1 {{ margin: 0; font: 500 12.5pt/1.1 "Newsreader", serif; font-variation-settings: "opsz" 72; letter-spacing: -.005em; }}
.back .title {{ margin: 2.2mm 0 0; font: 600 5.6pt/1 "Inter Tight"; letter-spacing: .22em; text-transform: uppercase; color: {GOLD_INK}; }}
.back .top svg {{ width: 6.4mm; height: 8.4mm; flex: none; }}
.back .bar {{ align-self: center; width: 10mm; height: .35mm; background: {GOLD}; }}
.back .info {{ display: grid; grid-template-columns: 1fr 1fr; gap: 3mm; font: 400 6.6pt/1.5 "Inter Tight"; color: {NAVY}; }}
.back .info p {{ margin: 0; }}
.back .info b {{ display: block; font-weight: 600; font-size: 5pt; letter-spacing: .22em; text-transform: uppercase; color: {GOLD_INK}; margin-bottom: .6mm; }}
.back .tel {{ font: 500 9pt/1.2 "Newsreader", serif; letter-spacing: .01em; }}
/* sol kenarda ince lacivert şerit, ön yüzle bağ kurar */
.back::before {{ content: ""; position: absolute; left: 0; top: 0; bottom: 0; width: 6mm; background: {NAVY}; }}
.back .safe {{ left: 11mm; }}
"""

FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600'
         '&family=Newsreader:opsz,wght@6..72,500&display=swap">')

def front():
    return f"""<section class="card front">
  <div class="lockup">{mark('#fff', GOLD_SOFT)}<span class="rule"></span><span class="txt"><span class="name">ÖZCAN</span><span class="sub">HUKUK BÜROSU</span></span></div>
  <p class="web">{WEB.upper()}</p>
</section>"""

def back(name, title):
    return f"""<section class="card back"><div class="safe">
  <div class="top"><div><h1>{name}</h1><p class="title">{title}</p></div>{mark(NAVY, GOLD)}</div>
  <span class="bar"></span>
  <div class="info">
    <p><b>Telefon</b><span class="tel">{PHONE}</span><br><b style="margin-top:1.6mm">E-posta</b>{MAIL}</p>
    <p><b>Adres</b>{'<br>'.join(ADDR)}</p>
  </div>
</div></section>"""

def doc(body):
    return f'<!doctype html><html lang="tr"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{body}</body></html>'

def chrome(*args):
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--virtual-time-budget=6000", *args], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

(HERE / "pdf").mkdir(exist_ok=True)
(HERE / "onizleme").mkdir(exist_ok=True)
src = HERE / "html"; src.mkdir(exist_ok=True)

for slug, name, title in PEOPLE:
    f = src / f"{slug}.html"
    f.write_text(doc(front() + back(name, title)), encoding="utf-8")
    chrome("--no-pdf-header-footer", "--print-to-pdf-no-header", f"--print-to-pdf={HERE / 'pdf' / f'kartvizit-{slug}.pdf'}", f.as_uri())
    # önizleme: iki yüz yan yana, kesim çizgisinden kırpılmış görünüm
    pv = src / f"_onizleme-{slug}.html"
    pv.write_text(doc(f'<div class="pv">{front()}{back(name, title)}</div>').replace(
        "</style>", """
html,body{background:#E9E7E1}
.pv{display:flex;gap:10mm;padding:8mm}
.pv .card{width:85mm;height:55mm;box-shadow:0 2mm 6mm rgba(0,0,0,.18)}
.pv .card>*{transform:translate(-3mm,-3mm)}
.pv .front .lockup{transform:none}.pv .front .web{bottom:5mm;transform:none}
.pv .back .safe{inset:5mm 5mm 5mm 8mm;transform:none}.pv .back::before{width:3mm}
</style>"""), encoding="utf-8")
    chrome("--window-size=760,280", "--force-device-scale-factor=2",
           f"--screenshot={HERE / 'onizleme' / f'{slug}.png'}", pv.as_uri())
    print("✓", slug)
