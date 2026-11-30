#!/usr/bin/env python3
"""Özcan Hukuk sitesini derler.

_src/ içindeki sayfa gövdelerini ortak başlık, menü ve alt bilgiyle birleştirip
kök dizine (ve her dil için kendi klasörüne: en/, el/ …) yazar. Ayrıca sitemap.xml ve robots.txt üretir.

Kullanım:  python3 _build.py            (demo: noindex açık)
           python3 _build.py --live     (canlı: noindex kapalı)
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "_src"
SITE = "https://www.ozcanhukuk.gen.tr/"
LIVE = "--live" in sys.argv
UPDATED = "2026-11-30"

PHONE_TEL = "+902324643000"
PHONE_TR = "0232 464 30 00"
PHONE_INTL = "+90 232 464 30 00"
MAIL = "av.aydinozcan@hotmail.com"

THEMES = {
    # tema: (çıktı klasörü, ek stil dosyası, yazı tipleri, tema rengi, demo etiketi)
    # Müşteri 30.11.2026'da B · Kurumsal'ı seçti; A · Editoryal kaldırıldı (git geçmişinde duruyor).
    "kurumsal": ("", "styles-kurumsal.css",
                 "https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400&display=swap",
                 "#FFFFFF", "B · Kurumsal"),
}

FONTS = ("https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;"
         "0,9..144,400;1,9..144,300;1,9..144,400&family=IBM+Plex+Mono&family=IBM+Plex+Sans:wght@400;500&display=swap")

# Logo işareti: Ö harfinin noktaları adalet terazisinin kefeleri.
MARK_O = "M32,26 C47,26 57,39 57,55 C57,71 47,84 32,84 C17,84 7,71 7,55 C7,39 17,26 32,26 Z M32,30 C24,30 18.5,41 18.5,55 C18.5,69 24,80 32,80 C40,80 45.5,69 45.5,55 C45.5,41 40,30 32,30 Z"
MARK_SCALE = """<circle cx="32" cy="2.6" r="2.6"/><rect x="31.1" y="4" width="1.8" height="6"/><rect x="9" y="9.2" width="46" height="1.8" rx=".9"/>
        <path d="M17,11 L11.2,19.4 H12.6 L17,13 L21.4,19.4 H22.8 Z"/><path d="M10,19.4 H24 C22.6,23.2 20,24.6 17,24.6 C14,24.6 11.4,23.2 10,19.4 Z"/>
        <path d="M47,11 L41.2,19.4 H42.6 L47,13 L51.4,19.4 H52.8 Z"/><path d="M40,19.4 H54 C52.6,23.2 50,24.6 47,24.6 C44,24.6 41.4,23.2 40,19.4 Z"/>"""
MARK = f"""<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="mark" viewBox="0 0 64 84">
    <path fill="currentColor" fill-rule="evenodd" d="{MARK_O}"/>
    <g style="fill: var(--scale, currentColor)">
        {MARK_SCALE}
    </g>
  </symbol>
</svg>"""

ICON_MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="1"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/></svg>'
ICON_PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'

# Diller: (kod, klasör, menüdeki kısaltma, og:locale, ana sayfa kaynağı)
# Yeni dil eklemek için: buraya bir satır, T sözlüğüne çeviriler, _src/<kod>.html sayfası.
LANGS = [
    ("tr", "",    "TR", "tr_TR", "index.html"),
    ("en", "en/", "EN", "en_GB", "en.html"),
    ("el", "el/", "EL", "el_GR", "el.html"),
]
LANG_DIR = {c: d for c, d, *_ in LANGS}
# Kurumsal temanın serif yazısı (Newsreader) Yunan harfi içermez; Yunanca sayfaya Literata eklenir.
LANG_FONTS = {"el": "&family=Literata:ital,opsz,wght@0,7..72,400;1,7..72,400"}

ADDRESS = {
    "@type": "PostalAddress",
    "streetAddress": "Mansuroğlu Mah. 288/4 Sk. No:14 Eminoğlu Plaza K:7 D:72",
    "addressLocality": "Bayraklı",
    "addressRegion": "İzmir",
    "addressCountry": "TR",
}

def org_schema():
    people = [
        ("Aydın Özcan", "Kurucu Avukat, Marka Vekili", "İstanbul Üniversitesi"),
        ("Gizem Özcan Haliloğlu", "Avukat", "İzmir Ekonomi Üniversitesi"),
        ("Ayberk Özcan", "Avukat", "Yaşar Üniversitesi"),
    ]
    return {
        "@context": "https://schema.org",
        "@type": "LegalService",
        "@id": SITE + "#buro",
        "name": "Özcan Hukuk Bürosu",
        "alternateName": "Özcan Law Office",
        "url": SITE,
        "logo": SITE + "assets/logo-mark.svg",
        "image": SITE + "assets/og.png",
        "telephone": PHONE_INTL,
        "email": MAIL,
        "foundingDate": "1993",
        "founder": {"@type": "Person", "name": "Aydın Özcan"},
        "address": ADDRESS,
        "areaServed": ["İzmir", "Türkiye"],
        "knowsLanguage": ["tr", "en", "el"],
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
            "opens": "09:00", "closes": "18:00"}],
        "employee": [{"@type": "Person", "name": n, "jobTitle": j,
                      "alumniOf": {"@type": "CollegeOrUniversity", "name": u},
                      "worksFor": {"@id": SITE + "#buro"}} for n, j, u in people],
        "knowsAbout": ["Ticaret Hukuku", "Şirketler Hukuku", "Aile Hukuku", "Miras Hukuku",
                       "Gayrimenkul Hukuku", "İnşaat Hukuku", "Ceza Hukuku", "İş Hukuku",
                       "Fikri Mülkiyet Hukuku", "Bilişim Hukuku", "Kişisel Verilerin Korunması",
                       "Avrupa Birliği Hukuku", "Vergi Hukuku", "Vatandaşlık Hukuku"],
    }

def crumbs_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u}
                                for i, (n, u) in enumerate(items)]}

T = {
    "tr": dict(
        skip="İçeriğe geç", brand_sub="HUKUK BÜROSU", home="Özcan Hukuk Bürosu, ana sayfa", menu_open="Menüyü aç", menu_close="Menüyü kapat",
        strip_l="İzmir · Bayraklı", strip_c="Kuruluş 1993 · İzmir Barosu", lang_label="Dil seçimi",
        nav_l=[("Büro", "./#buro", "buro"), ("Çalışma Alanları", "calisma-alanlari.html", "alanlar"), ("Uluslararası", "./#uluslararasi", "intl")],
        nav_r=[("Ekip", "./#ekip", "ekip"), ("İletişim", "./#iletisim", "iletisim")],
        nav_label_l="Ana menü", nav_label_r="İkincil menü",
        call=f"Büroyu ara: {PHONE_TR}", mail=f"E-posta gönder: {MAIL}", phone=PHONE_TR,
        foot_text="1993'ten bu yana İzmir'de avukatlık ve hukuki danışmanlık.",
        foot_pages="Sayfalar", foot_contact="İletişim",
        pages=[("Ana sayfa", "./"), ("Çalışma Alanları", "calisma-alanlari.html"), ("Ekibimiz", "./#ekip"), ("English", "en/"), ("Ελληνικά", "el/")],
        legal=[("KVKK Aydınlatma Metni", "kvkk.html"), ("Çerez Politikası", "cerez-politikasi.html")],
        disclaimer="Bu sitedeki bilgiler genel bilgilendirme amaçlıdır ve hukuki görüş niteliği taşımaz.",
        address="Eminoğlu Plaza K:7 D:72<br>Bayraklı / İzmir",
    ),
    "en": dict(
        skip="Skip to content", brand_sub="LAW OFFICE", home="Özcan Law Office, home", menu_open="Open menu", menu_close="Close menu",
        strip_l="İzmir · Turkey", strip_c="Est. 1993 · İzmir Bar", lang_label="Language",
        nav_l=[("The Office", "./#about", "about"), ("Practice Areas", "./#areas", "areas"), ("International", "./#international", "intl")],
        nav_r=[("Team", "./#team", "team"), ("Contact", "./#contact", "contact")],
        nav_label_l="Main menu", nav_label_r="Secondary menu",
        call=f"Call the office: {PHONE_INTL}", mail=f"Send an email: {MAIL}", phone=PHONE_INTL,
        foot_text="Legal counsel and representation in İzmir since 1993.",
        foot_pages="Pages", foot_contact="Contact",
        pages=[("Home", "./"), ("Practice Areas", "./#areas"), ("Team", "./#team"), ("Türkçe", "../"), ("Ελληνικά", "../el/")],
        legal=[("Privacy notice (Turkish)", "../kvkk.html"), ("Cookie policy (Turkish)", "../cerez-politikasi.html")],
        disclaimer="The information on this website is for general information only and does not constitute legal advice.",
        address="Eminoğlu Plaza, Floor 7, No 72<br>Bayraklı, İzmir, Turkey",
    ),
    "el": dict(
        skip="Μετάβαση στο περιεχόμενο", brand_sub="ΔΙΚΗΓΟΡΙΚΟ ΓΡΑΦΕΙΟ", home="Δικηγορικό Γραφείο Özcan, αρχική σελίδα", menu_open="Άνοιγμα μενού", menu_close="Κλείσιμο μενού",
        strip_l="Σμύρνη · Τουρκία", strip_c="Από το 1993 · Δικηγορικός Σύλλογος Σμύρνης", lang_label="Γλώσσα",
        nav_l=[("Το Γραφείο", "./#grafeio", "grafeio"), ("Τομείς", "./#tomeis", "tomeis"), ("Διεθνή", "./#diethni", "intl")],
        nav_r=[("Ομάδα", "./#omada", "omada"), ("Επικοινωνία", "./#epikoinonia", "epikoinonia")],
        nav_label_l="Κύριο μενού", nav_label_r="Δευτερεύον μενού",
        call=f"Καλέστε το γραφείο: {PHONE_INTL}", mail=f"Στείλτε email: {MAIL}", phone=PHONE_INTL,
        foot_text="Νομικές υπηρεσίες και εκπροσώπηση στη Σμύρνη από το 1993.",
        foot_pages="Σελίδες", foot_contact="Επικοινωνία",
        pages=[("Αρχική", "./"), ("Τομείς", "./#tomeis"), ("Ομάδα", "./#omada"), ("Türkçe", "../"), ("English", "../en/")],
        legal=[("Ενημέρωση απορρήτου (στα τουρκικά)", "../kvkk.html"), ("Πολιτική cookies (στα τουρκικά)", "../cerez-politikasi.html")],
        disclaimer="Οι πληροφορίες του ιστότοπου είναι γενικού χαρακτήρα και δεν αποτελούν νομική συμβουλή.",
        address="Eminoğlu Plaza, 7ος όροφος, αρ. 72<br>Bayraklı, Σμύρνη, Τουρκία",
    ),
}

def page(*, out, src, lang, title, desc, path, active=None, schema=(), alternates=None, og_type="website", theme="kurumsal"):
    t = T[lang]
    base, extra_css, fonts, theme_color, _ = THEMES[theme]
    local = out  # tema klasörüne göre göreli yol
    out = base + out
    pre = "../" * out.count("/")
    lang_pre = "../" if LANG_DIR[lang] else ""
    body = (SRC / src).read_text(encoding="utf-8")
    canonical = SITE + path
    alt = ""
    if alternates:
        alt = "".join(f'\n  <link rel="alternate" hreflang="{h}" href="{SITE + u}">' for h, u in alternates)
    ld = "".join(f'\n  <script type="application/ld+json">\n{json.dumps(s, ensure_ascii=False, indent=2)}\n  </script>' for s in schema)
    robots = '' if LIVE else '\n  <meta name="robots" content="noindex, nofollow"><!-- DEMO: canlıda "python3 _build.py --live" ile kaldırılır -->'

    def nav(items):
        return "".join(f'<a href="{h}"{" aria-current=\"page\"" if k == active else ""}>{n}</a>' for n, h, k in items)

    lang_html = '<span aria-hidden="true">/</span>'.join(
        f'<a href="{(lang_pre + d) or "./"}" lang="{c}" hreflang="{c}"{" aria-current=\"true\"" if c == lang else ""}>{ab}</a>'
        for c, d, ab, *_ in LANGS)

    html = f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">{robots}
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{canonical}">{alt}
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="Özcan Hukuk Bürosu">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{SITE}assets/og.png">
  <meta property="og:locale" content="{dict((c, l) for c, _d, _a, l, _s in LANGS)[lang]}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="{theme_color}">
  <link rel="icon" href="{pre}assets/logo-mark.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="{(fonts or FONTS).replace('&display=', LANG_FONTS.get(lang, '') + '&display=')}">
  <link rel="stylesheet" href="{pre}styles.css">{f'{chr(10)}  <link rel="stylesheet" href="{pre}{extra_css}">' if extra_css else ''}{ld}
</head>
<body class="theme-{theme}">
<a class="skip-link" href="#icerik">{t['skip']}</a>
{MARK}

<header>
  <div class="strip"><div class="wrap">
    <span class="label">{t['strip_l']}</span>
    <span class="label hide-sm">{t['strip_c']}</span>
    <div class="lang label" role="group" aria-label="{t['lang_label']}">{lang_html}</div>
  </div></div>
  <div class="mast" id="mast"><div class="wrap">
    <nav class="nav nav-l" id="nav-l" aria-label="{t['nav_label_l']}">{nav(t['nav_l'])}</nav>
    <a class="brand" href="./" aria-label="{t['home']}"><svg><use href="#mark"/></svg><span class="brand-rule" aria-hidden="true"></span><span class="brand-txt"><span class="brand-name">ÖZCAN</span><span class="brand-sub">{t['brand_sub']}</span></span></a>
    <nav class="nav nav-r" id="nav-r" aria-label="{t['nav_label_r']}">{nav(t['nav_r'])}<a class="phone" href="tel:{PHONE_TEL}">{t['phone']}</a></nav>
    <div class="mobile-actions">
      <a class="icon-btn" href="mailto:{MAIL}" aria-label="{t['mail']}">{ICON_MAIL}</a>
      <a class="icon-btn" href="tel:{PHONE_TEL}" aria-label="{t['call']}">{ICON_PHONE}</a>
      <button class="icon-btn menu-btn" aria-controls="nav-l nav-r" aria-expanded="false" aria-label="{t['menu_open']}" data-open="{t['menu_open']}" data-close="{t['menu_close']}"><span></span><span></span></button>
    </div>
  </div></div>
</header>

<main id="icerik">
{body}
</main>

<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-brand">
        <a class="brand" href="./" aria-label="{t['home']}"><svg><use href="#mark"/></svg><span class="brand-rule" aria-hidden="true"></span><span class="brand-txt"><span class="brand-name">ÖZCAN</span><span class="brand-sub">{t['brand_sub']}</span></span></a>
        <p>{t['foot_text']}</p>
      </div>
      <nav aria-label="{t['foot_pages']}">
        <p class="label">{t['foot_pages']}</p>
        <ul>{''.join(f'<li><a href="{h}">{n}</a></li>' for n, h in t['pages'])}</ul>
      </nav>
      <div>
        <p class="label">{t['foot_contact']}</p>
        <ul>
          <li><a href="tel:{PHONE_TEL}">{t['phone']}</a></li>
          <li><a href="mailto:{MAIL}">{MAIL}</a></li>
          <li>{t['address']}</li>
        </ul>
      </div>
    </div>
    <div class="foot-note">
      <p>{t['disclaimer']} © {UPDATED[:4]} Özcan Hukuk Bürosu</p>
      <p>{' · '.join(f'<a href="{h}">{n}</a>' for n, h in t['legal'])}</p>
    </div>
  </div>
</footer>

<script>
  const mast = document.getElementById('mast');
  const btn = mast.querySelector('.menu-btn');
  const setOpen = (open) => {{
    mast.classList.toggle('open', open);
    btn.setAttribute('aria-expanded', open);
    btn.setAttribute('aria-label', open ? btn.dataset.close : btn.dataset.open);
  }};
  btn.addEventListener('click', () => setOpen(!mast.classList.contains('open')));
  mast.querySelectorAll('.nav a').forEach(a => a.addEventListener('click', () => setOpen(false)));
  document.addEventListener('keydown', e => {{
    if (e.key === 'Escape' && mast.classList.contains('open')) {{ setOpen(false); btn.focus(); }}
  }});
</script>{demo_switch(theme, local, pre, lang)}
</body>
</html>
"""
    target = ROOT / out
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8")
    return path

def demo_switch(theme, local, pre, lang):
    """Müşteri demosu için A/B tema geçiş düğmesi (canlıda çıkmaz)."""
    if LIVE or len(THEMES) < 2:
        return ""
    target = local.replace("index.html", "")
    links = []
    for key, (base, *_r, name) in THEMES.items():
        href = (pre + base + target) or "./"
        cur = ' aria-current="true"' if key == theme else ""
        links.append(f'<a href="{href}"{cur}>{name}</a>')
    label = "Tasarım seçeneği" if lang == "tr" else "Design option"
    return f"""
<nav class="demo-switch" aria-label="{label}">
  <span>{label}</span>{''.join(links)}
</nav>
<style>
  .demo-switch {{ position: fixed; left: 50%; bottom: 16px; transform: translateX(-50%); z-index: 100; display: flex; align-items: center; gap: 4px;
    background: #111; color: #fff; border-radius: 999px; padding: 5px; font: 500 13px/1 system-ui, sans-serif; box-shadow: 0 10px 30px -10px rgba(0,0,0,.5); max-width: calc(100vw - 24px); }}
  .demo-switch span {{ padding: 0 10px 0 12px; opacity: .65; white-space: nowrap; }}
  .demo-switch a {{ color: #fff; text-decoration: none; padding: 10px 14px; border-radius: 999px; white-space: nowrap; }}
  .demo-switch a[aria-current] {{ background: #fff; color: #111; }}
  @media (max-width: 480px) {{ .demo-switch {{ left: 12px; right: 12px; transform: none; justify-content: center; }} .demo-switch span {{ display: none; }} .demo-switch a {{ flex: 1; text-align: center; padding: 11px 8px; }} }}
  body {{ padding-bottom: 72px; }}
</style>"""
    
ALT_HOME = [(c, d) for c, d, *_ in LANGS] + [("x-default", "")]

HOME_META = {
    "en": ("Özcan Law Office | Lawyers in İzmir, Turkey · Since 1993",
           "Law office in İzmir, Turkey since 1993: commercial, family, inheritance, real estate and criminal law. Cross-border matters; Turkish, English and Greek."),
    "el": ("Δικηγορικό Γραφείο Özcan | Δικηγόροι στη Σμύρνη · Από το 1993",
           "Δικηγορικό γραφείο στη Σμύρνη από το 1993: εμπορικό, οικογενειακό, κληρονομικό, ακίνητα, ποινικό δίκαιο. Διασυνοριακές υποθέσεις στα ελληνικά."),
}

def build(theme):
  return [
    page(theme=theme, out="index.html", src="index.html", lang="tr", path="", alternates=ALT_HOME,
         title="Özcan Hukuk Bürosu | İzmir Avukat · Bayraklı · 1993'ten beri",
         desc="İzmir Bayraklı'da 1993'ten beri avukatlık ve hukuki danışmanlık: ticaret, aile ve miras, gayrimenkul, ceza ve iş hukuku; yurt dışı bağlantılı dosyalar.",
         schema=[org_schema()]),
    page(theme=theme, out="calisma-alanlari.html", src="calisma-alanlari.html", lang="tr", path="calisma-alanlari.html", active="alanlar",
         title="Çalışma Alanları | Özcan Hukuk Bürosu, İzmir",
         desc="İzmir'de ticaret ve şirketler, aile ve miras, gayrimenkul, ceza, iş, fikri mülkiyet, bilişim, AB, vergi ve vatandaşlık hukukunda dava ve danışmanlık.",
         schema=[crumbs_schema([("Ana sayfa", ""), ("Çalışma Alanları", "calisma-alanlari.html")])]),
    page(theme=theme, out="kvkk.html", src="kvkk.html", lang="tr", path="kvkk.html",
         title="KVKK Aydınlatma Metni | Özcan Hukuk Bürosu",
         desc="Özcan Hukuk Bürosu kişisel verilerin korunması aydınlatma metni.",
         schema=[crumbs_schema([("Ana sayfa", ""), ("KVKK Aydınlatma Metni", "kvkk.html")])]),
    page(theme=theme, out="cerez-politikasi.html", src="cerez-politikasi.html", lang="tr", path="cerez-politikasi.html",
         title="Çerez Politikası | Özcan Hukuk Bürosu",
         desc="Özcan Hukuk Bürosu internet sitesi çerez politikası.",
         schema=[crumbs_schema([("Ana sayfa", ""), ("Çerez Politikası", "cerez-politikasi.html")])]),
]  + [
    page(theme=theme, out=d + "index.html", src=src, lang=c, path=d, alternates=ALT_HOME,
         title=HOME_META[c][0], desc=HOME_META[c][1], schema=[org_schema()])
    for c, d, _a, _l, src in LANGS if d]

pages = []
for th in THEMES:
    built = build(th)
    if not THEMES[th][0]:  # kök dizindeki tema sitemap'e girer
        pages = built

sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for p in pages:
    sitemap.append(f"  <url><loc>{SITE + p}</loc><lastmod>{UPDATED}</lastmod>")
    if p in LANG_DIR.values():
        for h, u in ALT_HOME:
            sitemap.append(f'    <xhtml:link rel="alternate" hreflang="{h}" href="{SITE + u}"/>')
    sitemap.append("  </url>")
sitemap.append("</urlset>")
(ROOT / "sitemap.xml").write_text("\n".join(sitemap) + "\n", encoding="utf-8")
def mark_svg(body, scale, extra=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 84"{extra}>'
            f'<path fill="{body}" fill-rule="evenodd" d="{MARK_O}"/><g fill="{scale}">{MARK_SCALE}</g></svg>\n')
(ROOT / "assets/logo-mark.svg").write_text(mark_svg("#14213D", "#A7804A"), encoding="utf-8")
(ROOT / "assets/logo-mark-ghost.svg").write_text(mark_svg("#F3F1EC", "#EEE6D8"), encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")

print(("CANLI" if LIVE else "DEMO (noindex)") + f" · {len(pages)} sayfa yazıldı")
