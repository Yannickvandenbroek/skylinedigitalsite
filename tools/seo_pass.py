import re, glob, html, json, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))  # werkt op de Mac én in de cloud
BASE = "https://www.skylinedigital.nl"

META = {
 "index": ("Website laten maken in Den Bosch | Skyline Digital",
           "Website laten maken? Skyline Digital in Den Bosch bouwt snelle maatwerk websites vanaf €299, video's en drone-opnames. Vraag gratis een testwebsite aan.",
           "/assets/og-home.jpg"),
 "over-ons": ("Over Skyline Digital — creatief bureau in 's-Hertogenbosch",
           "Skyline Digital is een creatief digitaal bureau uit 's-Hertogenbosch voor websites, SEO, video, drone en AI-content. Eén aanspreekpunt. Leer ons kennen.",
           "/assets/photo-studio-loft.jpg"),
 "website-seo": ("Website laten maken & SEO — vanaf €299 | Skyline Digital",
           "Maatwerk website laten maken vanaf €299, snel en SEO-vriendelijk gebouwd. SEO-abonnement vanaf €79 per maand. Bureau in Den Bosch, actief in heel Nederland.",
           "/assets/photo-laptop-desk.jpg"),
 "drone-video": ("Drone video laten maken: €300 met montage | Skyline Digital",
           "Drone video laten maken in Den Bosch en heel Nederland: video-shoot met drone €300, zonder drone €250, inclusief montage. Regels, aanpak en voorbeelden.",
           "/assets/photo-drone-villa.jpg"),
 "social-media": ("Social media beheer & content vanaf €79 p/m | Skyline Digital",
           "Social media beheer, contentcreatie en reels vanaf €79 per maand. Strategie, productie en publicatie in jouw huisstijl. Skyline Digital, bureau in Den Bosch.",
           "/assets/photo-flatlay-phone.jpg"),
 "ai-content": ("AI content laten maken: video's & foto's | Skyline Digital",
           "AI-video's vanaf €119 en AI-foto's vanaf €5 per stuk, altijd met menselijke eindcontrole. Meer content in minder tijd, in jouw stijl. Skyline Digital.",
           "/assets/photo-edit-suite.jpg"),
 "pricing": ("Prijzen: website vanaf €299, video, social & AI | Skyline Digital",
           "Transparante prijzen: Horizon website vanaf €299, 3D cinematic website €749, SEO €79 per maand, video-shoot €250 en AI-video €119. Geen verborgen kosten.",
           "/assets/photo-handshake.jpg"),
 "portfolio": ("Website voorbeelden: ons portfolio en villa-films | Skyline Digital",
           "Voorbeelden van websites die wij bouwden, voor o.a. Dekgro, CarsLease en Lassie, en cinematische villa-films in Moraira en Jávea. Skyline Digital, Den Bosch.",
           "/assets/work-dekgro.jpg"),
 "contact": ("Contact — gratis adviesgesprek | Skyline Digital Den Bosch",
           "Neem contact op met Skyline Digital in 's-Hertogenbosch voor een gratis adviesgesprek over je website, video of content. Bel 06 86 85 02 89 of mail ons.",
           "/assets/photo-handshake.jpg"),
 "aanvraag": ("Gratis testwebsite aanvragen | Skyline Digital",
           "Vraag gratis een testwebsite aan: je ziet eerst het resultaat, dan beslis je. Of start direct je project voor website, video, social media of AI-content.",
           "/assets/photo-laptop-desk.jpg"),
 "privacybeleid": ("Privacybeleid: zo gaan we om met je gegevens | Skyline Digital", "Lees hoe Skyline Digital omgaat met je persoonsgegevens: welke gegevens we verwerken, waarvoor, hoe lang we ze bewaren en welke rechten je hebt volgens de AVG.", "/assets/og-home.jpg"),
 "algemene-voorwaarden": ("Algemene voorwaarden voor al onze diensten | Skyline Digital", "De algemene voorwaarden van Skyline Digital: offertes, de gratis testwebsite, betaling, intellectueel eigendom, aansprakelijkheid en toepasselijk recht.", "/assets/og-home.jpg"),
 "cookiebeleid": ("Cookiebeleid: welke cookies we gebruiken | Skyline Digital", "Welke cookies Skyline Digital gebruikt, waarvoor ze dienen en hoe je ze weigert of verwijdert. Statistieken meten we alleen als jij daar toestemming voor geeft.", "/assets/og-home.jpg"),
 "werk-dekgro": ("Website voor Tegeltechniek Dekgro — case | Skyline Digital", None, "/assets/work-dekgro.jpg"),
 "werk-lillis": ("Website voor Lilli's Schilderwerken — case | Skyline Digital", None, "/assets/work-lillis.jpg"),
 "werk-bodyscan": ("Website voor BodyScan Waalre — case | Skyline Digital", None, "/assets/work-bodyscan.jpg"),
 "werk-echtgrieks": ("Website voor Echt Grieks — case | Skyline Digital", None, "/assets/work-echtgrieks.jpg"),
 "seo-den-bosch": ("SEO bureau Den Bosch: lokaal gevonden worden | Skyline Digital",
           "SEO-bureau in Den Bosch voor lokale ondernemers: technische SEO, Google Bedrijfsprofiel en elke maand nieuwe pagina's. Radar-abonnement €79 per maand.",
           "/assets/photo-studio-monitor.jpg"),
 "bedrijfsfilm-laten-maken": ("Bedrijfsfilm laten maken in Den Bosch | Skyline Digital",
           "Bedrijfsfilm laten maken in Den Bosch: shoot op locatie €250, met drone €300, inclusief montage. Of een AI-bedrijfsvideo van je eigen foto's voor €119.",
           "/assets/photo-filming-workshop.jpg"),
 "website-voor-aannemers": ("Aannemer website laten maken: vanaf €299 | Skyline Digital",
           "Aannemer website laten maken? Je projecten, werkgebied en offerteknop goed in beeld, voor bouw- en verbouwbedrijven. Vanaf €299, eerst gratis een testwebsite.",
           "/assets/photo-handshake.jpg"),
 "website-voor-coaches": ("Website laten maken voor coaches: vanaf €299 | Skyline Digital",
           "Website laten maken voor coaches en therapeuten? Rust, vertrouwen en een makkelijke eerste afspraak staan voorop. Vanaf €299, eerst gratis een testwebsite.",
           "/assets/photo-cafe-desk.jpg"),
 "website-voor-schilders": ("Schilder website laten maken: vanaf €299 | Skyline Digital",
           "Schilder website laten maken? Binnenwerk, buitenwerk en behang helder in beeld, met foto's van je eigen werk. Vanaf €299, eerst gratis een testwebsite.",
           "/assets/work-lillis.jpg"),
 "website-voor-autobedrijven": ("Website laten maken voor autobedrijf: vanaf €299 | Skyline Digital",
           "Website laten maken voor je autobedrijf of garage? Doorzoekbaar aanbod, heldere prijzen en snel contact. Vanaf €299, met eerst gratis een testwebsite.",
           "/assets/work-carslease.jpg"),
 "google-review-link-maken": ("Google review link maken: gratis met QR-code | Skyline Digital",
           "Google review link maken? Plak je Place ID en krijg gratis een directe reviewlink en QR-code, in je eigen browser en zonder account.",
           "/assets/photo-phone-city.jpg"),
 "gratis-testwebsite": ("Gratis website laten maken: eerst een testwebsite | Skyline Digital",
           "Gratis website laten maken? Wij bouwen eerst gratis een werkende testwebsite. Bevalt hij: vanaf €299 of €29 per maand. Zo niet, dan betaal je helemaal niets.",
           "/assets/photo-wireframes.jpg"),
 "begrippen": ("Wat is een CMS? Website- en SEO-begrippen uitgelegd | Skyline Digital",
           "Wat is een CMS, hosting, DNS of een sitemap? 24 website- en SEO-begrippen kort en helder uitgelegd voor ondernemers en zzp'ers, met bronnen van Google en SIDN.",
           "/assets/photo-studio-monitor.jpg"),
 "video": ("Cinematische villa-film — gratis voorbeeld | Skyline Digital", None, "/assets/og-home.jpg"),
}
SERVICE = {
 "website-seo": ("Website laten maken & SEO", "Maatwerk websites en zoekmachineoptimalisatie"),
 "drone-video": ("Drone & bedrijfsvideo", "Cinematische bedrijfsfilms, villa-films en drone-opnames"),
 "social-media": ("Social media beheer & content", "Strategie, contentcreatie en beheer van social media"),
 "ai-content": ("AI content", "AI-gegenereerde video's en foto's met menselijke eindcontrole"),
 "seo-den-bosch": ("SEO Den Bosch", "Lokale zoekmachineoptimalisatie voor ondernemers in 's-Hertogenbosch en omgeving"),
 "bedrijfsfilm-laten-maken": ("Bedrijfsfilm laten maken", "Bedrijfsfilms op locatie, met of zonder drone, inclusief montage en kleurcorrectie"),
}
BREAD = {
 "over-ons": "Over ons", "website-seo": "Website & SEO", "drone-video": "Drone & Video", "social-media": "Social Media",
 "ai-content": "AI Content", "seo-den-bosch": "SEO Den Bosch", "bedrijfsfilm-laten-maken": "Bedrijfsfilm", "google-review-link-maken": "Google review link maken", "gratis-testwebsite": "Gratis testwebsite", "begrippen": "Begrippen", "pricing": "Pricing", "portfolio": "Portfolio", "contact": "Contact", "aanvraag": "Aanvraag",
 "privacybeleid": "Privacybeleid", "algemene-voorwaarden": "Algemene voorwaarden", "cookiebeleid": "Cookiebeleid",
}
ORG = {
 "@type": ["ProfessionalService","LocalBusiness"], "@id": BASE + "/#organization", "name": "Skyline Digital",
 "alternateName": ["Skylinedigital", "Skyline Digital Den Bosch"], "url": BASE + "/", "logo": BASE + "/assets/logo.png", "image": BASE + "/assets/og-home.jpg",
 "description": "Creatief digitaal bureau in 's-Hertogenbosch voor maatwerk websites, SEO, cinematische video, drone-opnames, social media en AI-content.",
 "telephone": "+31686850289", "email": "yannick@skylinedigital.nl", "priceRange": "€€",
 "address": {"@type": "PostalAddress", "streetAddress": "Bruistensingel 500", "postalCode": "5232 AH", "addressLocality": "'s-Hertogenbosch", "addressRegion": "Noord-Brabant", "addressCountry": "NL"},
 "geo": {"@type": "GeoCoordinates", "latitude": 51.7166725, "longitude": 5.3342155},
 "hasMap": "https://maps.google.com/?cid=12160387447195939511", "sameAs": ["https://maps.google.com/?cid=12160387447195939511", "https://www.instagram.com/skylinedigital.nl/"],
 "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "09:00", "closes": "18:00"}],
 "areaServed": [{"@type": "Country", "name": "Nederland"}, {"@type": "City", "name": "'s-Hertogenbosch"}, {"@type": "City", "name": "Eindhoven"}, {"@type": "City", "name": "Tilburg"}, {"@type": "City", "name": "Breda"}, {"@type": "City", "name": "Oss"}, {"@type": "City", "name": "Nijmegen"}],
 "founder": {"@type": "Person", "name": "Yannick van den Broek"},
 "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Diensten", "itemListElement": [
   {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Horizon website", "url": BASE + "/website-seo"}, "price": "299", "priceCurrency": "EUR"},
   {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Skyline website met basis-SEO", "url": BASE + "/website-seo"}, "price": "575", "priceCurrency": "EUR"},
   {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Panorama 3D cinematic website", "url": BASE + "/website-seo"}, "price": "749", "priceCurrency": "EUR"},
   {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Radar SEO-abonnement", "url": BASE + "/website-seo"}, "price": "79", "priceCurrency": "EUR"},
   {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Aurora content-abonnement", "url": BASE + "/ai-content"}, "price": "149", "priceCurrency": "EUR"},
   {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Horizon website als abonnement", "url": BASE + "/website-seo"}, "price": "29", "priceCurrency": "EUR"},
   {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Skyline website als abonnement", "url": BASE + "/website-seo"}, "price": "49", "priceCurrency": "EUR"},
   {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Panorama website als abonnement", "url": BASE + "/website-seo"}, "price": "69", "priceCurrency": "EUR"},
   {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Video- en droneshoot", "url": BASE + "/drone-video"}, "price": "250", "priceCurrency": "EUR"},
   {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Skyline + Radar abonnement", "url": BASE + "/website-seo"}, "price": "119", "priceCurrency": "EUR"},
 ]},
}
WEBSITE = {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": "Skyline Digital", "inLanguage": "nl-NL", "publisher": {"@id": BASE + "/#organization"}}

def clean_links(s):
    # interne links naar clean URLs (Vercel cleanUrls) — voorkomt een redirect per klik
    s = re.sub(r'href="index\.html(#[^"]*)?"', lambda m: f'href="/{m.group(1) or ""}"', s)
    s = re.sub(r'href="([a-z0-9-]+)\.html(#[^"]*)?"', lambda m: f'href="/{m.group(1)}{m.group(2) or ""}"', s)
    s = re.sub(r'href="(video)\?', r'href="/\1?', s)
    return s

def faq_items(s):
    out = []
    for m in re.finditer(r'<details>\s*<summary>(.*?)</summary>\s*<p>(.*?)</p>\s*</details>', s, re.S):
        q = html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip()
        a = html.unescape(re.sub(r'<[^>]+>', '', m.group(2))).strip()
        out.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
    return out

def h1_text(s):
    m = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    return html.unescape(re.sub(r'<[^>]+>', ' ', m.group(1))).replace("  ", " ").strip() if m else ""

for path in sorted(glob.glob("*.html")):
    slug = path[:-5]
    if re.fullmatch(r"google[0-9a-f]+", slug): continue  # alleen het Search Console-verificatiebestand
    s = open(path).read()
    orig = s
    s = clean_links(s)
    url = BASE + "/" if slug == "index" else f"{BASE}/{slug}"
    title, desc, og = META.get(slug, (None, None, "/assets/og-home.jpg"))
    if desc is None:
        m = re.search(r'<meta name="description" content="([^"]*)"', s); desc = m.group(1) if m else ""
    if title is None:
        m = re.search(r'<title>(.*?)</title>', s); title = m.group(1)
    t_esc = html.escape(html.unescape(html.unescape(title)), quote=True); d_esc = html.escape(html.unescape(desc), quote=True)  # titel uit de pagina is al ge-escaped: eerst terugzetten, anders groeit &amp; bij elke run
    # strip bestaande head-SEO en zet een consistente blok terug
    s = re.sub(r'\s*<title>.*?</title>', '', s, count=1, flags=re.S)
    s = re.sub(r'\s*<meta name="description"[^>]*>', '', s)
    s = re.sub(r'\s*<link rel="canonical"[^>]*>', '', s)
    s = re.sub(r'\s*<meta (?:property|name)="(?:og:|twitter:)[^"]*"[^>]*>', '', s)
    s = re.sub(r'\s*<meta name="robots"[^>]*>', '', s)
    s = re.sub(r'\s*<script type="application/ld\+json">.*?</script>', '', s, flags=re.S)
    robots = "noindex,nofollow" if slug == "aanleveren" else "noindex,follow" if slug == "video" else "index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1"
    head = f'''
  <title>{t_esc}</title>
  <meta name="description" content="{d_esc}" />
  <meta name="robots" content="{robots}" />
  <link rel="canonical" href="{url}" />
  <meta property="og:type" content="website" />
  <meta property="og:locale" content="nl_NL" />
  <meta property="og:site_name" content="Skyline Digital" />
  <meta property="og:title" content="{t_esc}" />
  <meta property="og:description" content="{d_esc}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{BASE}{og}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{t_esc}" />
  <meta name="twitter:description" content="{d_esc}" />
  <meta name="twitter:image" content="{BASE}{og}" />'''
    # JSON-LD graph
    graph = [ORG, WEBSITE]
    page = {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": html.unescape(desc), "inLanguage": "nl-NL", "isPartOf": {"@id": BASE + "/#website"}, "about": {"@id": BASE + "/#organization"}, "primaryImageOfPage": BASE + og}
    if slug in BREAD or slug.startswith("werk-"):
        crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"}]
        if slug.startswith("werk-"):
            crumbs.append({"@type": "ListItem", "position": 2, "name": "Portfolio", "item": BASE + "/portfolio"})
            crumbs.append({"@type": "ListItem", "position": 3, "name": h1_text(s) or title, "item": url})
        elif slug in SERVICE:
            crumbs.append({"@type": "ListItem", "position": 2, "name": "Diensten", "item": BASE + "/#diensten"})
            crumbs.append({"@type": "ListItem", "position": 3, "name": BREAD[slug], "item": url})
        else:
            crumbs.append({"@type": "ListItem", "position": 2, "name": BREAD[slug], "item": url})
        graph.append({"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": crumbs})
        page["breadcrumb"] = {"@id": url + "#breadcrumb"}
    elif re.search(r'<p class="crumbs">', s):
        # Elke andere pagina met een zichtbaar kruimelpad (plaats- en branchepagina's): hetzelfde pad als gestructureerde gegevens.
        cm = re.search(r'<p class="crumbs">(.*?)</p>', s, re.S).group(1)
        crumbs = []
        for href, naam in re.findall(r'<a href="([^"]*)">(.*?)</a>', cm):
            crumbs.append({"@type": "ListItem", "position": len(crumbs) + 1, "name": html.unescape(re.sub(r'<[^>]+>', '', naam)).strip(), "item": BASE + (href if href.startswith("/") else "/" + href)})
        laatste = html.unescape(re.sub(r'<[^>]+>', '', cm.split("</a>")[-1])).strip(" ·")
        crumbs.append({"@type": "ListItem", "position": len(crumbs) + 1, "name": laatste or h1_text(s), "item": url})
        graph.append({"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": crumbs})
        page["breadcrumb"] = {"@id": url + "#breadcrumb"}
        if slug.startswith("website-laten-maken-"):
            graph.append({"@type": "Service", "@id": url + "#service", "name": h1_text(s).rstrip("."), "serviceType": "Webdesign en websiteontwikkeling", "url": url,
                          "provider": {"@id": BASE + "/#organization"}, "areaServed": {"@type": "City", "name": laatste},
                          "offers": [{"@type": "Offer", "name": "Horizon website", "price": "299", "priceCurrency": "EUR"}, {"@type": "Offer", "name": "3D Cinematic website", "price": "749", "priceCurrency": "EUR"}]})
    if slug in SERVICE:
        name, sd = SERVICE[slug]
        graph.append({"@type": "Service", "@id": url + "#service", "name": name, "description": sd, "url": url, "serviceType": name,
                      "provider": {"@id": BASE + "/#organization"}, "areaServed": {"@type": "Country", "name": "Nederland"}})
    if slug.startswith("werk-"):
        page["@type"] = ["WebPage", "ItemPage"]
    faqs = faq_items(s)
    if faqs:
        graph.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": faqs})
    graph.append(page)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    head += f'\n  <script type="application/ld+json">{ld}</script>'
    # invoegen direct na viewport
    s = re.sub(r'(<meta name="viewport"[^>]*>)', lambda m: m.group(1) + head, s, count=1)
    open(path, "w").write(s)
    print(f"{path}: title={len(title)} desc={len(html.unescape(desc))} faq={len(faqs)} {'(links changed)' if clean_links(orig)!=orig else ''}")
