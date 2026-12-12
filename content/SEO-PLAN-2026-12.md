# SEO-plan december 2026 (onderzoek en uitvoering van 12 december)

Aanleiding: het Breex-plan "SEO incl. GEO" toegepast op skylinedigital.nl. Onderzocht met Search Console (28 dagen t/m 10 december), DataForSEO (2.458 zoekwoorden, kosten ongeveer $0,58), Lighthouse op zes paginatypes en een controle van alle 127 pagina's.

## Wat de cijfers zeggen

- **Search Console:** ongeveer 1.350 vertoningen per dag, vlak sinds half november. 51 klikken in 28 dagen, waarvan 14 op de bedrijfsnaam. Zoekwoorden zonder bedrijfsnaam in de top 10: van 81 naar 148; in de top 20: van 256 naar 349. De pagina's waar het geld zit staan op positie 25 tot 45.
- **Verkeerde pagina scoort:** voor "seo den bosch" staat het artikel `/blog/lokale-seo-tips` in Google, niet `/seo-den-bosch`. Voor drone-zoekwoorden staat het artikel in Google, niet `/drone-video`. De home en `/website-laten-maken-den-bosch` zitten elkaar in de weg op Den Bosch-zoekwoorden.
- **Gezakt:** webdesign Sint-Michielsgestel (4 naar 25), website laten maken Vught (8 naar 17), seo den bosch (14 naar 27,5).
- **Concurrentie Den Bosch:** de eerste pagina bestaat voor een deel uit bedrijvengidsen, Facebook en YouTube. Dat is te winnen.
- **Snelheid (mobiel, vóór de aanpassingen):** home 68, plaatspagina 73, blog 71, prijzen 85. Grootste vertragers: Google Fonts (ongeveer 0,9 s wachten), hero-foto's van 130 tot 330 KB, en de Google-tag van 200 KB die tijdens het laden meedraaide.

## Zoekwoorden met kans (DataForSEO, per maand, Nederland)

| Zoekwoord | Volume | Moeilijkheid | Wat we ermee doen |
|---|---|---|---|
| website laten maken kosten | 590 | 12 | bestaand artikel; versterken met interne links |
| wat kost een website laten maken | 390 | 4 | bestaand artikel |
| website laten maken zzp | 260 | 0 | bestaand artikel; gelinkt vanaf de Utrecht-pagina |
| maatwerk website laten maken | 170 | 3 | nieuw artikel 12 dec |
| website hosting kosten (meerdere varianten) | 110 per variant | 7 tot 17 | nieuw artikel 12 dec |
| website vindbaar maken in/op google | 70 per variant | 0 (klikprijs €14 tot €27) | nieuw artikel 12 dec |
| beste seo bureau | 140 | 0 | onderwerp bovenaan in ONDERWERPEN.md |
| website onderhoud kosten | 50 + 40 | 0 | stond al bovenaan |
| website en logo laten maken | 50 | - | onderwerp toegevoegd |
| website/webdesign Utrecht | 630 samen | laag | nieuwe plaatspagina 12 dec |
| website/webdesign Ede | 200 samen | laag | nieuwe plaatspagina 12 dec |
| website/webdesign Oosterhout | 150 samen | laag | nieuwe plaatspagina 12 dec |

Plaatsen met volume waar nog geen pagina voor is: Rotterdam 910, Groningen 610, Amsterdam 570, Almere 400, Arnhem 390, Alkmaar 320, Venlo 250, Haarlem 250, Harderwijk 240, Weert 220, Leiden 220, Enschede 220, Deventer 200, Tiel 120, Roosendaal 110, Bergen op Zoom 110. Alleen bouwen waar we een klant in de buurt hebben of krijgen.

## Gedaan op 12 december

**Snelheid, op alle pagina's**
- Lettertypes staan op de eigen server (`assets/fonts/`, `@font-face` bovenaan `styles.css`); geen Google Fonts meer.
- Hero-foto's hebben WebP-varianten van 1100 en 1600 breed met laadvoorrang (`tools/hero_webp.py`, `srcset` via `tools/add_ga.py`). Voorbeeld: 181 KB wordt 51 KB op een telefoon.
- De Google-tag laadt pas nadat de pagina klaar is. Metingen en toestemming werken hetzelfde.

**Techniek en GEO**
- `llms.txt` (wordt bij elke bouw bijgewerkt door `tools/gen_pages.py`) en `robots.txt` met AI-crawlers uitdrukkelijk welkom.
- `/aanvraag` heeft een H1 (ook in EN, IT en ES).
- Voettekst leesbaarder (contrast boven 4,5).
- Goudkleurige tekstlinks op een lichte achtergrond gebruiken een donkerder tint (`--gold-text`, contrast 5,4 op wit; was 2,9). Knoppen, koppen en alles op donker houden de huiskleur.
- De kolomkoppen in de voettekst zijn geen kopniveau meer (`<p class="footer-h">`, was `<h4>`), zodat de koppenvolgorde klopt.
- `/begrippen` en `/website-voor-autobedrijven` hadden geen enkele interne link; ze staan nu op `/blog` en `/regio`.

**Bestaande inhoud**
- De vier artikelen van 6 oktober (drone, lokale SEO, cinematic scroll, checklist) hebben een kort antwoord en veelgestelde vragen met schema gekregen. Het lokale-SEO-artikel verwijst in de vragen naar `/seo-den-bosch`, het drone-artikel naar `/drone-video`.
- `/blog/wat-kost-een-website-per-maand`: prijzen van TransIP bijgewerkt (hosting €11,99 tot €34,99, .nl-domein €18,99 per jaar), rekenvoorbeeld opnieuw uitgerekend.

**Nieuw**
- Artikelen: `/blog/website-hosting-kosten`, `/blog/maatwerk-website-laten-maken`, `/blog/website-vindbaar-maken-in-google`.
- Plaatspagina's: `/website-laten-maken-utrecht`, `/website-laten-maken-ede`, `/website-laten-maken-oosterhout`, elk met feiten uit Wikipedia en klanten uit de buurt. Gekoppeld vanaf Amersfoort, Veenendaal, Barneveld en Breda.

**Aanvraagpagina (`/aanvraag`)**
- Eén vraag per scherm: na een antwoord schuift de volgende vraag in beeld, met een voortgangsbalk. Keuzevragen gaan vanzelf door, Enter werkt bij tekstvragen.
- Schakelaar bovenaan naar "Gewoon formulier": dezelfde vragen onder elkaar op één pagina.
- Gegevens komen pas aan het eind, logo en foto's zitten ingeklapt in de laatste stap. De veld-id's zijn gelijk gebleven, dus `lead.js` en het CRM krijgen hetzelfde als voorheen.
- Meet in Analytics: gebeurtenis `aanvraag_stap` (welke vraag bereikt wordt) en `aanvraag_modus`.

**Home: laadscherm en scripts**
- Het laadscherm wachtte op alle 303 filmbeelden (11 MB): in de meting 6 tot 10 seconden een logo met een percentage, op een telefoon tot het vangnet van 12 seconden. Het verdwijnt nu zodra het begin, het eind en elk 8e beeld binnen zijn (ongeveer 1,5 seconde); de rest laadt op de achtergrond.
- Lenis en `scroll-cinematic.js` laden met `defer`, zodat het eerste beeld niet op de scripts wacht.

- De scroll-film is ingekort van 920vh naar 480vh (telefoon: 760vh naar 400vh), op verzoek van Yannick. Alle zes momenten staan er nog in; het portfolio komt nu na ruim vier schermhoogtes in beeld.
- Voettekst: Instagram-knop linkt naar instagram.com/skylinedigital.nl (ook in `sameAs` van de bedrijfsgegevens); de knoppen voor LinkedIn, Facebook en TikTok hadden geen adres en zijn weggehaald tot Yannick de links geeft.

**Lighthouse, eindmeting (mobiel, live, 12 december)**

| Pagina | Prestaties | Toegankelijkheid | Best practices | SEO |
|---|---|---|---|---|
| Home | 97 tot 100 (was 68) | 100 | 100 | 100 |
| Home Engels | 99 | 100 | 100 | 100 |
| Plaatspagina Den Bosch | 100 (was 73) | 100 | 100 | 100 |
| Plaatspagina Utrecht (nieuw) | 100 | 100 | 100 | 100 |
| Artikel kosten | 100 (was 71) | 100 | 100 | 100 |
| Artikel hosting (nieuw) | 99 | 100 | 100 | 100 |
| Website & SEO | 99 (was 76) | 100 | 100 | 100 |
| Drone & video | 100 (was 73) | 100 | 100 | 100 |
| Prijzen | 100 (was 85) | 100 | 100 | 100 |
| Aanvraag | 100 | 100 | 100 | 100 |
| Begrippen | 99 | 100 | 100 | 100 |

Let op: de eerdere 96 voor de home was geflatteerd. Lighthouse stopte met meten terwijl het laadscherm nog stond en zag dat als "klaar".

## Bewust niet gedaan

- **Home en Den Bosch-pagina samenvoegen of doorverwijzen:** te veel risico op een pagina die nu vertoningen heeft. Eerst kijken wat de interne links doen.
- **Titels inkorten:** 61 titels zijn langer dan 60 tekens, alleen door " | Skyline Digital" erachter. Google knipt dat stuk af; een titel wijzigen op een pagina die al scoort kost meer dan het oplevert.

## Voor Yannick

1. `/website-seo` zegt "Vaak WordPress/Elementor of headless". Klopt dat nog, nu alle sites statisch zijn?
2. Links voor LinkedIn, Facebook en TikTok, als die knoppen terug moeten in de voettekst.
3. Google Bedrijfsprofiel: zelfde naam, adres en telefoonnummer als op de site, en reviews. Dat is de grootste hefboom voor "Den Bosch"-zoekwoorden en kan alleen vanuit het profiel zelf.
4. 19 klantsites (CSR) tonen de link "Website door Skyline Digital" niet in de HTML; directautolease.nl en sanga.nu hebben geen link.

## Meten

Over vier weken (rond 9 januari 2027) in Search Console: positie van `/seo-den-bosch` en `/drone-video` op hun eigen zoekwoorden, vertoningen van de drie nieuwe plaatspagina's en artikelen, en Lighthouse opnieuw op de zes paginatypes. GEO: de vragen "wat kost een website laten maken" en "webdesign bureau Den Bosch" stellen in ChatGPT en Perplexity en noteren of Skyline Digital genoemd wordt.
