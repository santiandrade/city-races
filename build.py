"""Builds the static pages from texts.md: python build.py"""
import hashlib
import html
import re
from pathlib import Path

ROOT = Path(__file__).parent
BASE_URL = "https://santiandrade.github.io/city-races/"
STUDIO_URL = "https://histeriagamedev.com/"
STORE_URL = "https://play.google.com/store/apps/details?id=com.histeriagamedev.cityraces"
PRIVACY_URL = "https://longing-flannel-6b4.notion.site/City-Races-Privacy-Policy-4155b9a16ae9818fb7c1e1224dac6d00"
PRIVACY_URL_ES = "https://longing-flannel-6b4.notion.site/p/City-Races-Pol-tica-de-privacidad-4155b9a16ae98126bd1ccd7a4a52f6f3"
DISCORD_URL = "https://discord.gg/4UFcGnGVuq"
TRAILER_ID = "qB6pIHgauw8"

CITIES = ("newyork", "tokyo", "paris", "london", "barcelona", "buenosaires")
UI = {
    "en": dict(section="en-US", name="English", get="Get it free on Google Play", trailer="Watch the trailer",
               privacy="Privacy policy", discord="Join the Discord", languages="Languages",
               cities=("New York", "Tokyo", "Paris", "London", "Barcelona", "Buenos Aires"),
               marks="Google Play is a trademark of Google LLC.",
               alts=("A green Mexico City taxi reaching a client", "The camera circling the Blue Mosque in Istanbul",
                     "The taxi driving through New York at night", "The Flip Flop driving along Copacabana",
                     "The taxi in a storm in Buenos Aires", "The fleet of taxis and wacky vehicles")),
    "es": dict(section="es-ES", name="Español", get="Descárgalo gratis en Google Play", trailer="Ver el tráiler",
               privacy="Política de privacidad", discord="Únete al Discord", languages="Idiomas",
               cities=("Nueva York", "Tokio", "París", "Londres", "Barcelona", "Buenos Aires"),
               marks="Google Play es una marca de Google LLC.",
               alts=("Un taxi verde de Ciudad de México llega a por un cliente", "La cámara rodea la Mezquita Azul de Estambul",
                     "El taxi por Nueva York de noche", "La Chancla por Copacabana",
                     "El taxi bajo una tormenta en Buenos Aires", "La flota de taxis y vehículos disparatados")),
    "fr": dict(section="fr-FR", name="Français", get="Téléchargez-le gratuitement sur Google Play", trailer="Voir la bande-annonce",
               privacy="Politique de confidentialité (en anglais)", discord="Rejoindre le Discord", languages="Langues",
               cities=("New York", "Tokyo", "Paris", "Londres", "Barcelone", "Buenos Aires"),
               marks="Google Play est une marque de Google LLC.",
               alts=("Un taxi vert de Mexico rejoint un client", "La caméra tourne autour de la Mosquée bleue à Istanbul",
                     "Le taxi dans New York la nuit", "La Tong le long de Copacabana",
                     "Le taxi sous l'orage à Buenos Aires", "La flotte de taxis et de véhicules loufoques")),
    "de": dict(section="de-DE", name="Deutsch", get="Kostenlos bei Google Play", trailer="Trailer ansehen",
               privacy="Datenschutzerklärung (auf Englisch)", discord="Zum Discord", languages="Sprachen",
               cities=("New York", "Tokio", "Paris", "London", "Barcelona", "Buenos Aires"),
               marks="Google Play ist eine Marke von Google LLC.",
               alts=("Ein grünes Taxi aus Mexiko-Stadt erreicht einen Fahrgast", "Die Kamera kreist um die Blaue Moschee in Istanbul",
                     "Das Taxi nachts in New York", "Der Flip-Flop an der Copacabana",
                     "Das Taxi im Gewitter in Buenos Aires", "Die Flotte aus Taxis und verrückten Gefährten")),
    "it": dict(section="it-IT", name="Italiano", get="Scaricalo gratis su Google Play", trailer="Guarda il trailer",
               privacy="Informativa sulla privacy (in inglese)", discord="Entra nel Discord", languages="Lingue",
               cities=("New York", "Tokyo", "Parigi", "Londra", "Barcellona", "Buenos Aires"),
               marks="Google Play è un marchio di Google LLC.",
               alts=("Un taxi verde di Città del Messico raggiunge un cliente", "La telecamera gira intorno alla Moschea Blu di Istanbul",
                     "Il taxi a New York di notte", "L'Infradito lungo Copacabana",
                     "Il taxi sotto un temporale a Buenos Aires", "La flotta di taxi e veicoli stravaganti")),
}


def read_texts(section):
    """Store texts of a language: tagline, intro, five titled blocks and the closing paragraphs."""
    source = (ROOT / "texts.md").read_text(encoding="utf-8")
    body = re.search(rf"^## {section}\n(.*?)(?=^## |\Z)", source, re.S | re.M).group(1)
    tagline, full = re.search(r"### Breve\s+(.*?)\s+### Completa\s+(.*)", body, re.S).groups()
    paragraphs = [p.strip() for p in full.strip().split("\n\n")]
    blocks = [p.split("\n", 1) for p in paragraphs if "\n" in p]
    assert len(blocks) == 5 and len(paragraphs) == 9, section
    return tagline, paragraphs[0], blocks, paragraphs[6:]


def shot(name, alt, root, sizes, height=900):
    return (f'<img class="shot" src="{root}assets/{name}-1600.webp" srcset="{root}assets/{name}-800.webp 800w, '
            f'{root}assets/{name}-1600.webp 1600w" sizes="{sizes}" width="1600" height="{height}" loading="lazy" alt="{alt}">')


def versioned(name):
    """A style or script with a mark of its content, so that browsers never mix a new page with an old cached copy."""
    content = (ROOT / name).read_bytes().replace(b"\r\n", b"\n")
    return f"{name}?v={hashlib.sha256(content).hexdigest()[:8]}"


def page_url(lang):
    return BASE_URL + ("" if lang == "en" else f"{lang}/")


def build(lang):
    ui = UI[lang]
    escape = html.escape
    root = "" if lang == "en" else "../"
    tagline, intro, blocks, closing = read_texts(ui["section"])
    (taxi, taxi_text), (cruise, cruise_text), (cities, cities_text), (vehicles, vehicles_text), (features, items) = [
        (escape(title), escape(text)) for title, text in blocks]
    tagline, intro = escape(tagline), escape(intro)
    alts = [escape(alt) for alt in ui["alts"]]
    half = "(max-width: 50rem) 90vw, 45vw"
    get = f'<a class="button" href="{STORE_URL}&amp;hl={lang}"><span>{escape(ui["get"])}</span></a>'
    languages = "".join(
        f'<a href="{root}{"" if code == "en" else code + "/"}{"" if root or code != "en" else "./"}" lang="{code}" hreflang="{code}" '
        f'aria-label="{other["name"]}"{" aria-current=" + chr(34) + "page" + chr(34) if code == lang else ""}>{code.upper()}</a>'
        for code, other in UI.items())
    alternates = "\n".join(f'<link rel="alternate" hreflang="{code}" href="{page_url(code)}">' for code in UI)
    strips = "".join(
        f'<li style="--i:{i}"><img src="{root}assets/city-{city}.webp" width="640" height="1440" alt=""><span>{escape(name)}</span></li>'
        for i, (city, name) in enumerate(zip(CITIES, ui["cities"])))
    bullets = "".join(f"<li>{item.lstrip('• ')}</li>" for item in items.split("\n"))
    notes = "".join(f"<p>{escape(p)}</p>" for p in closing)

    page = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>City Races</title>
<meta name="description" content="{tagline}">
<meta name="theme-color" content="#12151f">
<link rel="canonical" href="{page_url(lang)}">
{alternates}
<link rel="alternate" hreflang="x-default" href="{BASE_URL}">
<meta property="og:type" content="website">
<meta property="og:title" content="City Races">
<meta property="og:description" content="{tagline}">
<meta property="og:url" content="{page_url(lang)}">
<meta property="og:image" content="{BASE_URL}assets/share.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{root}assets/icon.png">
<link rel="stylesheet" href="{root}{versioned("style.css")}">
</head>
<body>
<div class="bar">
<a class="home" href="{STUDIO_URL}{"" if lang == "en" else lang + "/"}"><img src="{root}assets/studio-logo.png" width="1200" height="440" alt="Histeria Gamedev"></a>
<nav aria-label="{ui["languages"]}">{languages}</nav>
</div>
<header class="hero">
<ul class="strips" aria-hidden="true">{strips}</ul>
<img class="hero-car" src="{root}assets/taxi-car.webp" width="1100" height="708" alt="">
<div class="hero-text">
<h1><img src="{root}assets/logo.webp" width="1000" height="403" alt="City Races"></h1>
<p>{tagline}</p>
{get}
</div>
</header>
<div class="checker"></div>
<main>
<section><div class="wrap intro">
<p>{intro}</p>
<a class="trailer" href="https://youtu.be/{TRAILER_ID}" data-video="{TRAILER_ID}" data-title="{escape(ui["trailer"])}">
<img src="{root}assets/trailer-1600.webp" srcset="{root}assets/trailer-800.webp 800w, {root}assets/trailer-1600.webp 1600w" sizes="(max-width: 50rem) 90vw, 55vw" width="1600" height="900" alt=""><span class="button"><span>{escape(ui["trailer"])}</span></span></a>
</div></section>
<section class="game taxi"><div class="wrap">
<div><h2>{taxi}</h2><p>{taxi_text}</p></div>
{shot("taxi", alts[0], root, half)}
</div></section>
<section class="game cruise"><div class="wrap">
<div><h2>{cruise}</h2><p>{cruise_text}</p></div>
{shot("cruise", alts[3], root, half)}
</div></section>
<section><div class="wrap pair">
<div>{shot("landmark", alts[1], root, half)}<h2>{cities}</h2><p>{cities_text}</p></div>
<div>{shot("fleet", alts[5], root, half, 720)}<h2>{vehicles}</h2><p>{vehicles_text}</p></div>
</div></section>
<section class="features"><div class="wrap">
<div><h2>{features}</h2><ul>{bullets}</ul></div>
<div class="weather">{shot("night", alts[2], root, half)}{shot("storm", alts[4], root, half)}</div>
</div></section>
<section class="notes"><div class="wrap">{notes}{get}</div></section>
</main>
<div class="checker"></div>
<footer><div class="wrap">
<span>© 2026 Histeria GameDev</span>
<a href="{PRIVACY_URL_ES if lang == "es" else PRIVACY_URL}">{escape(ui["privacy"])}</a>
<a href="{DISCORD_URL}">{escape(ui["discord"])}</a>
<small>{escape(ui["marks"])}</small>
</div></footer>
<script src="{root}{versioned("trailer.js")}" defer></script>
</body>
</html>
"""
    target = ROOT / ("" if lang == "en" else lang) / "index.html"
    target.parent.mkdir(exist_ok=True)
    target.write_text(page, encoding="utf-8", newline="\n")


for language in UI:
    build(language)
