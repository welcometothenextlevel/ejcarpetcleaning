#!/usr/bin/env python3
"""Build the suburb landing pages, sitemap.xml and robots.txt.

Run from anywhere:  python3 _build/build_suburbs.py

The header, footer, WhatsApp button and quote form are lifted straight out of
index.html so the suburb pages can never drift from the home page. Edit the
copy in _build/suburbs.py, then run this again.

GitHub Pages (Jekyll) skips folders starting with an underscore, so _build/
is never published.
"""
import html
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from suburbs import SUBURBS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://ej-carpetcleaning.com"
TEL = "+61414612749"
PHONE_LOCAL = "0414 612 749"

IMAGES = {
    "couch": ("upholstery-cleaning.jpg", "Fabric lounge being cleaned, couch and upholstery cleaning in {name}"),
    "tile": ("tile-grout-cleaning.jpg", "Floor tiles and grout being scrubbed clean, tile and grout cleaning in {name}"),
}
HERO_ALT = "Lounge room carpet being deep cleaned, carpet cleaning in {name}"
RESULTS = [
    ("before-after-carpet.jpg", "Stained carpet before and after a deep clean, carpet cleaning in {name}", "Carpet Cleaning Result"),
    ("before-after-upholstery.jpg", "Fabric couch cushion before and after cleaning, upholstery cleaning in {name}", "Upholstery Cleaning Result"),
    ("before-after-tile-grout.jpg", "Floor tiles and grout before and after cleaning, tile and grout cleaning in {name}", "Tile &amp; Grout Result"),
]
SERVICES = ["Carpet & Rug Cleaning", "Upholstery Cleaning", "Window Cleaning", "Tiles & Grout Cleaning"]


def esc(text):
    return html.escape(text, quote=False)


def attr(text):
    return html.escape(text, quote=False).replace('"', "&quot;")


def grab(pattern, source, label):
    found = re.search(pattern, source, re.S)
    if not found:
        sys.exit(f"Could not find the {label} in index.html")
    return found.group(0)


def home_chrome():
    """Header, footer, WhatsApp button and form from index.html, re-pointed one folder down."""
    home = (ROOT / "index.html").read_text(encoding="utf-8")
    header = grab(r'<header class="site-header">.*?</header>', home, "header")
    footer = grab(r'<footer class="site-footer">.*?</footer>', home, "footer")
    whatsapp = grab(r'<a class="whatsapp-float".*?</a>', home, "WhatsApp button")
    form = grab(r'<form class="quote-form".*?</form>', home, "quote form")
    wa_href = re.search(r'class="whatsapp-float" href="([^"]+)"', whatsapp).group(1)

    def repoint(block, keep=()):
        def swap(match):
            target = match.group(1)
            if target in keep:
                return match.group(0)
            return 'href="../"' if target == "home" else f'href="../#{target}"'
        block = re.sub(r'href="#([\w-]+)"', swap, block)
        return block.replace('href="carpet-cleaning-', 'href="../carpet-cleaning-')

    # "Contact" stays on the page: each suburb page carries its own quote form.
    return repoint(header, keep=("contact",)), repoint(footer), whatsapp, form, wa_href


def render_block(kind, data, name, flip):
    if kind == "prose":
        paras = "".join(f"<p>{esc(p)}</p>" for p in data["paras"])
        text = f'<div class="copy-text"><h2>{esc(data["h2"])}</h2>{paras}</div>'
        if not data.get("img"):
            return f'        <div class="copy-block is-text">{text}</div>'
        file, alt = IMAGES[data["img"]]
        media = (f'<div class="copy-media"><img src="../assets/{file}" alt="{attr(alt.format(name=name))}" '
                 f'width="900" height="675" loading="lazy"></div>')
        cls = "copy-block is-flipped" if flip else "copy-block"
        return f'        <div class="{cls}">{text}{media}</div>'
    if kind == "reasons":
        intro = f'<p>{esc(data["intro"])}</p>' if data.get("intro") else ""
        items = "".join(
            f'<div class="reason"><span></span><div><h3>{esc(h)}</h3><p>{esc(p)}</p></div></div>'
            for h, p in data["items"])
        return (f'        <div class="copy-split"><div class="section-heading align-left"><h2>{esc(data["h2"])}</h2>{intro}</div>'
                f'<div class="reasons">{items}</div></div>')
    sys.exit(f"Unknown block type: {kind}")


def words(text):
    return len(re.findall(r"[A-Za-z0-9+&'’-]+", text))


def copy_word_count(sub):
    body = [sub["lead"]]
    heads = []
    for kind, data in sub["blocks"]:
        heads.append(data["h2"])
        if kind == "prose":
            body += data["paras"]
        else:
            if data.get("intro"):
                body.append(data["intro"])
            for h, p in data["items"]:
                heads.append(h)
                body.append(p)
    return sum(words(t) for t in body), sum(words(t) for t in body + heads)


def build_page(sub, by_slug, chrome):
    header, footer, whatsapp, form, wa_href = chrome
    name, slug = sub["name"], sub["slug"]
    url = f"{SITE}/{slug}/"
    title = f"Carpet Cleaning {name} NSW {sub['postcode']} | E&J Carpet Cleaning"
    desc = sub["description"]

    schema = {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "name": "E&J Carpet Cleaning",
        "telephone": TEL,
        "url": url,
        "image": f"{SITE}/assets/ej-logo-web.jpg",
        "areaServed": [
            {"@type": "Place", "name": name},
            {"@type": "State", "name": "New South Wales"},
        ],
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": "Cleaning services",
            "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s}} for s in SERVICES
            ],
        },
    }
    schema_json = json.dumps(schema, indent=2, ensure_ascii=False).replace("</", "<\\/")
    schema_json = "\n".join("      " + line for line in schema_json.splitlines())

    blocks, flip = [], False
    for kind, data in sub["blocks"]:
        blocks.append(render_block(kind, data, name, flip))
        if kind == "prose" and data.get("img"):
            flip = not flip

    results = "".join(
        f'<article class="result-card"><img src="../assets/{file}" alt="{attr(alt.format(name=name))}" '
        f'width="900" height="675" loading="lazy"><h3>{label}</h3></article>'
        for file, alt, label in RESULTS)
    faq = "".join(f'<div class="faq-item"><h3>{esc(q)}</h3><p>{esc(a)}</p></div>' for q, a in sub["faq"])
    nearby = "".join(
        f'<li><a href="../{s}/">Carpet cleaning in {esc(by_slug[s]["name"])}</a></li>' for s in sub["nearby"])
    footer = footer.replace(f'<a href="../{slug}/">', f'<a href="../{slug}/" aria-current="page">')
    call = f'<a class="button button-primary" href="tel:{TEL}">Call {PHONE_LOCAL}</a>'
    wa = f'<a class="button button-ghost" href="{wa_href}" target="_blank" rel="noopener">WhatsApp Us</a>'

    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{esc(title)}</title>
    <meta name="description" content="{attr(desc)}">
    <meta name="robots" content="index, follow">
    <meta name="theme-color" content="#1E7FD8">
    <link rel="canonical" href="{url}">
    <meta property="og:title" content="{attr(title)}">
    <meta property="og:description" content="{attr(desc)}">
    <meta property="og:type" content="business.business">
    <meta property="og:url" content="{url}">
    <meta property="og:image" content="{SITE}/assets/ej-logo-web.jpg">
    <link rel="icon" href="../assets/ej-logo-web.jpg">
    <link rel="stylesheet" href="../styles.css">
    <script type="application/ld+json">
{schema_json}
    </script>
  </head>
  <body>
    {header}

    <main id="home">
      <section class="hero hero-local section">
        <div class="hero-copy">
          <p class="eyebrow">{esc(name)} NSW {sub['postcode']}</p>
          <h1>Carpet Cleaning in {esc(name)}</h1>
          <p>{esc(sub['lead'])}</p>
          <div class="hero-actions">
            {call}
            {wa}
          </div>
        </div>
        <div class="hero-panel">
          <img class="hero-photo" src="../assets/carpet-cleaning.jpg" alt="{attr(HERO_ALT.format(name=name))}" width="900" height="675">
          <div class="hero-stat">
            <strong>13+</strong>
            <span>Years of cleaning experience for homes and businesses</span>
          </div>
          <ul class="credential-list" aria-label="Business credentials">
            <li>ABN: 58 929 678 649</li>
            <li>Public liability insurance</li>
            <li>Police check</li>
          </ul>
        </div>
      </section>

      <section class="section local-copy">
{chr(10).join(blocks)}
      </section>

      <section class="section results-section" id="results">
        <div class="section-heading"><p class="eyebrow">Before &amp; After</p><h2>See the difference a professional clean can make.</h2></div>
        <div class="results-grid">{results}</div>
      </section>

      <section class="section" id="faq">
        <div class="section-heading"><p class="eyebrow">Questions</p><h2>Booking a carpet cleaner in {esc(name)}.</h2></div>
        <div class="faq-grid">{faq}</div>
      </section>

      <section class="section service-areas" id="nearby">
        <div class="section-heading"><p class="eyebrow">Service Areas</p><h2>Nearby suburbs we also cover.</h2></div>
        <div class="areas-list nearby">
          <ul>{nearby}</ul>
          <p class="area-note">Somewhere else? See the <a href="../#service-areas">full list of areas we cover</a>.</p>
        </div>
      </section>

      <section class="section contact-section" id="contact">
        <div class="section-heading"><p class="eyebrow">Contact</p><h2>Get your free cleaning quote in {esc(name)}.</h2><p>Call, WhatsApp, or send a quote request and we will get back to you.</p></div>
        <div class="contact-methods">
          <a class="contact-method" href="tel:{TEL}" aria-label="Call {PHONE_LOCAL}"><span>Call</span><strong>{PHONE_LOCAL}</strong></a>
          <a class="contact-method whatsapp-method" href="{wa_href}" target="_blank" rel="noopener"><span>Send a message</span><strong>WhatsApp Us</strong></a>
        </div>
        {form}
      </section>
    </main>

    {whatsapp}
    {footer}
    <script src="../script.js" defer></script>
  </body>
</html>
""", title, desc, url


def main():
    chrome = home_chrome()
    by_slug = {s["slug"]: s for s in SUBURBS}
    urls, problems = [], []
    for sub in SUBURBS:
        page, title, desc, url = build_page(sub, by_slug, chrome)
        body_words, all_words = copy_word_count(sub)
        if not 50 <= len(title) <= 60:
            problems.append(f"{sub['name']}: title is {len(title)} characters")
        if not 145 <= len(desc) <= 155:
            problems.append(f"{sub['name']}: description is {len(desc)} characters")
        if not (body_words >= 450 and all_words <= 600):
            problems.append(f"{sub['name']}: copy is {body_words} words ({all_words} with headings)")
        if page.count("<h1") != 1:
            problems.append(f"{sub['name']}: expected exactly one h1")
        if len(sub["faq"]) != 4 or not 3 <= len(sub["nearby"]) <= 4:
            problems.append(f"{sub['name']}: needs 4 FAQ items and 3 or 4 nearby suburbs")
        out = ROOT / sub["slug"] / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(page, encoding="utf-8")
        urls.append(url)
        print(f"{sub['name']:<13} title {len(title)}  description {len(desc)}  copy {body_words} words ({all_words} with headings)")

    today = date.today().isoformat()
    entries = [(f"{SITE}/", "1.0")] + [(u, "0.8") for u in urls]
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, priority in entries:
        sitemap += ["  <url>", f"    <loc>{loc}</loc>", f"    <lastmod>{today}</lastmod>",
                    f"    <priority>{priority}</priority>", "  </url>"]
    sitemap.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sitemap) + "\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")

    if problems:
        sys.exit("\nNot within the brief:\n  " + "\n  ".join(problems))
    print(f"\nBuilt {len(urls)} pages, sitemap.xml and robots.txt.")


if __name__ == "__main__":
    main()
