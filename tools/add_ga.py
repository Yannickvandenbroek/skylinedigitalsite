"""Zet de Google-tag (GA4) met toestemmingsmodus v2 in de <head> van elke pagina en geeft gedeelde css/js een versie (?v=hash) tegen verouderde browsercache.
Idempotent: een bestaand blok wordt vervangen. Wordt ook gebruikt door gen_pages.py en gen_cases.py,
en de vertaalde pagina's erven het blok via i18n_build.py.
Gebruik: python3 tools/add_ga.py"""
import re, glob, os, hashlib

GA_ID = "G-39LM88JLSL"
START, END = "<!-- Google tag (gtag.js) -->", "<!-- /Google tag -->"
SNIPPET = f'''{START}
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    var skyConsentChoice = null; try {{ skyConsentChoice = localStorage.getItem('sky_consent'); }} catch (e) {{}}
    gtag('consent', 'default', {{ ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: skyConsentChoice === 'granted' ? 'granted' : 'denied' }});
    gtag('js', new Date());
    gtag('config', '{GA_ID}', {{ cookie_expires: 34128000 }});
  </script>
  <script>
    // De Google-tag laadt pas als de pagina klaar is: de eerste weergave hoeft er niet op te wachten.
    window.addEventListener('load', function () {{ setTimeout(function () {{ var s = document.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id={GA_ID}'; document.head.appendChild(s); }}, 1200); }});
  </script>
  <link rel="preload" href="/assets/fonts/inter-tight-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="preload" href="/assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin />
  <script src="/consent.js" defer></script>
  <script src="/lead.js" defer></script>
  {END}'''

# WhatsApp-knop: vast rechtsonder op elke pagina, altijd in beeld (12-12-2026). Idempotent: een bestaande knop wordt vervangen.
# Staat hier en niet in de paginabron, zodat ook nieuwe en vertaalde pagina's hem vanzelf krijgen.
# Op een telefoon schuift hij boven de cookiebalk (consent.js zet --sky-cookie-h).
WA_NR = "31686850289"
WA_TEKST = {
    "nl": ("Stuur een WhatsApp", "Hoi Yannick, ik wil graag meer weten over een website of video voor mijn bedrijf."),
    "en": ("Message us on WhatsApp", "Hi Yannick, I'd like to know more about a website or video for my business."),
    "it": ("Scrivici su WhatsApp", "Ciao Yannick, vorrei saperne di più su un sito web o un video per la mia attività."),
    "es": ("Escríbenos por WhatsApp", "Hola Yannick, me gustaría saber más sobre una web o un vídeo para mi negocio."),
}
WA_ZONDER = {"aanleveren.html"}   # uploadpagina voor bestaande klanten
WA_CSS = ('<style id="sky-wa-css">'
    '.sky-wa{position:fixed;right:22px;bottom:calc(22px + env(safe-area-inset-bottom));z-index:9000;width:56px;height:56px;border-radius:50%;'
    'background:#25d366;color:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 28px rgba(0,0,0,.32);transition:transform .25s,box-shadow .2s}'
    '.sky-wa:hover,.sky-wa:focus-visible{transform:translateY(-2px) scale(1.05);box-shadow:0 14px 34px rgba(0,0,0,.42)}'
    '.sky-wa:focus-visible{outline:2px solid #fff;outline-offset:3px}'
    '.sky-wa svg{width:30px;height:30px;fill:currentColor}'
    '@media (max-width:760px){.sky-wa{right:16px;bottom:calc(16px + env(safe-area-inset-bottom));width:52px;height:52px}.sky-wa svg{width:27px;height:27px}}'
    '@media (max-width:600px){.sky-wa,.sky-wa:hover,.sky-wa:focus-visible{transform:translateY(calc(-1 * var(--sky-cookie-h,0px)))}}'   # via transform: telt niet als layoutverschuiving
    '@media print{.sky-wa{display:none}}'
    '</style>')
WA_ICOON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg>'
def whatsapp(html, pad=""):
    from urllib.parse import quote
    html = re.sub(r'\s*<style id="sky-wa-css">.*?</style>', "", html, flags=re.S)
    html = re.sub(r'\s*<a\b[^>]*\bsky-wa\b[^>]*>.*?</a>', "", html, flags=re.S)
    if os.path.basename(pad) in WA_ZONDER or "</head>" not in html or "</body>" not in html: return html
    taal = "en" if pad.startswith("en/") else "it" if pad.startswith("it/") else "es" if pad.startswith("es-site/") else "nl"
    label, tekst = WA_TEKST[taal]
    knop = ('<a class="sky-wa" href="https://wa.me/' + WA_NR + '?text=' + quote(tekst) + '" target="_blank" rel="noopener" aria-label="' + label + '" '
            + 'onclick="window.gtag&&gtag(\'event\',\'whatsapp_klik\')">' + WA_ICOON + '</a>')
    html = html.replace("</head>", "  " + WA_CSS + "\n</head>", 1)
    i = html.rindex("</body>")
    return html[:i] + "  " + knop + "\n" + html[i:]

# lead.js zit in hetzelfde blok (stuurt elk Formspree-formulier ook naar het CRM); los toevoegen
# verdween bij het opnieuw zetten van dit blok, zo blijft hij staan.
ASSETS = ["styles.css", "pages.css", "awards.css", "scroll-cinematic.js", "consent.js", "lead.js", "voorbeelden.js", "stijlkeuze.js", "films.js", "instagram.js"]
def bust(html):
    # Zet ?v=<hash van de inhoud> achter gedeelde css/js, zodat browsers na een wijziging direct de nieuwe versie laden.
    for a in ASSETS:
        if not os.path.exists(a): continue
        v = hashlib.md5(open(a, "rb").read()).hexdigest()[:8]
        html = re.sub(r'((?:src|href)="(?:https://www\.skylinedigital\.nl)?/?)' + re.escape(a) + r'(?:\?v=[0-9a-f]+)?"', lambda m: f'{m.group(1)}{a}?v={v}"', html)
    return html

FONTS_RE = re.compile(r'[ \t]*<link[^>]*href="https://fonts\.(?:googleapis|gstatic)\.com[^>]*>\n?')
HERO_RE = re.compile(r'(<div class="page-hero-bg">\s*)(<img\b[^>]*>)')
def speed(html):
    # Lettertypes staan in styles.css (assets/fonts); de hero-afbeelding krijgt WebP-varianten (tools/hero_webp.py) en laadvoorrang.
    html = FONTS_RE.sub("", html)
    # Kolomkoppen in de voettekst zijn geen kopniveau (anders springt de volgorde van h2 naar h4).
    html = re.sub(r'(<div class="footer-col">\s*)<h4>(.*?)</h4>', r'\1<p class="footer-h">\2</p>', html, flags=re.S)
    def hero(m):
        img = re.sub(r'\s(?:srcset|sizes|fetchpriority)="[^"]*"', "", m.group(2))
        src = re.search(r'src="((?:https://www\.skylinedigital\.nl)?/?assets/)([^"]+)\.(?:jpg|jpeg|png)"', img)
        if not src: return m.group(0)
        pre, base = src.groups()
        ws = [w for w in (1000, 1100, 1600) if os.path.exists(f"assets/{base}-{w}.webp")]
        if not ws: return m.group(0)
        srcset = ", ".join(f"{pre}{base}-{w}.webp {w}w" for w in ws)
        extra = f' srcset="{srcset}" sizes="(max-width: 760px) 150vw, 100vw" fetchpriority="high"'
        return m.group(1) + re.sub(r'\s*/?>$', lambda e: extra + (" />" if "/" in e.group(0) else ">"), img)
    return HERO_RE.sub(hero, html)

# Toegankelijkheid en structuur: <main> rond de inhoud en een link om de navigatie over te slaan (29-12-2026). Idempotent.
SKIP_TEKST = {"nl": "Naar de inhoud", "en": "Skip to content", "it": "Vai al contenuto", "es": "Ir al contenido"}
def semantic(html, pad=""):
    html = re.sub(r'[ \t]*<a class="skip-link"[^>]*>.*?</a>\n?', "", html)
    if '<main id="inhoud"' in html:
        html = re.sub(r'[ \t]*<main id="inhoud"[^>]*>\n?', "", html, count=1)
        i = html.rfind("</main>")
        if i >= 0: html = html[:i].rstrip(" \t") + html[i + 7:].lstrip("\n")
    kop = re.search(r'</header>\n?', html); voet = re.search(r'[ \t]*<footer class="footer">', html); body = re.search(r'<body[^>]*>\n?', html)
    if not (kop and voet and body) or kop.end() > voet.start() or "<main" in html: return html
    taal = "en" if pad.startswith("en/") else "it" if pad.startswith("it/") else "es" if pad.startswith("es-site/") else "nl"
    html = html[:voet.start()] + "  </main>\n" + html[voet.start():]
    html = html[:kop.end()] + '  <main id="inhoud" tabindex="-1">\n' + html[kop.end():]
    return html[:body.end()] + f'  <a class="skip-link" href="#inhoud">{SKIP_TEKST[taal]}</a>\n' + html[body.end():]

# Breedte en hoogte op elk beeld uit /assets, zodat de browser de ruimte vooraf reserveert (heeft Pillow nodig; zonder Pillow gebeurt er niets).
_MAAT = {}
def _maat(rel):
    if rel not in _MAAT:
        try:
            from PIL import Image
            with Image.open(rel) as im: _MAAT[rel] = im.size
        except Exception: _MAAT[rel] = None
    return _MAAT[rel]
def dims(html):
    def f(m):
        tag = m.group(0)
        if re.search(r'\s(?:width|height)="', tag): return tag
        s = re.search(r'\ssrc="(?:https://www\.skylinedigital\.nl)?(?:\.\./)*/?(assets/[^"?#]+\.(?:jpe?g|png|webp))"', tag)
        wh = _maat(s.group(1)) if s else None
        if not wh: return tag
        return re.sub(r'\s*/?>$', lambda e: f' width="{wh[0]}" height="{wh[1]}"' + (" />" if "/" in e.group(0) else ">"), tag)
    return re.sub(r'<img\b[^>]*>', f, html)

def inject(html, external=False):
    html = re.sub(r"\s*" + re.escape(START) + r".*?" + re.escape(END), "", html, flags=re.S)
    snip = SNIPPET.replace('src="/consent.js"', 'src="https://www.skylinedigital.nl/consent.js"').replace('src="/lead.js"', 'src="https://www.skylinedigital.nl/lead.js"').replace('href="/assets/fonts/', 'href="https://www.skylinedigital.nl/assets/fonts/') if external else SNIPPET
    return re.sub(r'(<meta charset="utf-8"\s*/?>)', lambda m: m.group(1) + "\n  " + snip, html, count=1, flags=re.I)

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    try:  # lichte WebP-varianten voor nieuwe hero-afbeeldingen (heeft Pillow nodig; zonder Pillow blijven de bestaande staan)
        import subprocess, sys
        subprocess.run([sys.executable, os.path.join("tools", "hero_webp.py")], check=False, capture_output=True)
    except Exception: pass
    files = [f for f in glob.glob("*.html") + glob.glob("blog/*.html") + glob.glob("en/*.html") + glob.glob("it/*.html") + glob.glob("es-site/*.html")
             if not re.match(r"google[0-9a-f]+\.html$", os.path.basename(f))]   # alleen het Google-verificatiebestand overslaan, niet de blogs die met "google" beginnen
    n = 0
    for f in files:
        s = open(f).read(); t = bust(whatsapp(dims(semantic(speed(inject(s, external=f.startswith("es-site/"))), f)), f))
        if GA_ID not in t: print("GEEN charset-meta in", f); continue
        if t != s: open(f, "w").write(t); n += 1
    print(f"Google-tag in {n} van {len(files)} pagina's gezet")
