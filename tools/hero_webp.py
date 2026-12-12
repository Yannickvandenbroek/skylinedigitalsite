"""Maakt WebP-varianten (1100 en 1600 breed) van elke hero-afbeelding (.page-hero-bg) in assets/.
add_ga.py zet ze daarna als srcset in de pagina's. Idempotent: bestaande varianten blijven staan.
Gebruik: python3 tools/hero_webp.py"""
import glob, os, re
from PIL import Image
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
WIDTHS = [1100, 1600]
names = set()
for f in glob.glob("*.html") + glob.glob("blog/*.html"):
    names |= set(re.findall(r'page-hero-bg">\s*<img[^>]*?src="(?:https://www\.skylinedigital\.nl)?/?assets/([^"]+\.(?:jpg|jpeg|png))"', open(f).read()))
n = 0
for name in sorted(names):
    src = os.path.join("assets", name)
    if not os.path.exists(src): continue
    im = Image.open(src).convert("RGB"); base = os.path.splitext(name)[0]
    for w in sorted({min(im.width, x) for x in WIDTHS}):
        out = f"assets/{base}-{w}.webp"
        if os.path.exists(out): continue
        im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(out, "WEBP", quality=74, method=6); n += 1
print(f"{n} hero-varianten gemaakt ({len(names)} afbeeldingen)")
