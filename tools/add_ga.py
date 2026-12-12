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
             if not os.path.basename(f).startswith("google")]
    n = 0
    for f in files:
        s = open(f).read(); t = bust(speed(inject(s, external=f.startswith("es-site/"))))
        if GA_ID not in t: print("GEEN charset-meta in", f); continue
        if t != s: open(f, "w").write(t); n += 1
    print(f"Google-tag in {n} van {len(files)} pagina's gezet")
