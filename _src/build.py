#!/usr/bin/env python3
"""Builds the Y & V Window Cleaning static site into the output folder given as argv[1].
Markup and class names follow Jake's KAT Window Cleaning template."""
import html, json, math, os, sys, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import *

OUT = sys.argv[1]
TODAY = "29 December 2026"

def esc(s): return html.escape(s, quote=True)

def ver(path):
    with open(os.path.join(OUT, path), "rb") as f: return hashlib.md5(f.read()).hexdigest()[:8]

STAR = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L10 14.8l-5.2 2.8 1-5.8L1.5 7.7l5.9-.8z"/></svg>'
STARS = '<span class="stars" role="img" aria-label="5 out of 5 stars">' + STAR * 5 + '</span>'
PHONE_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 3.5h2.6l1.4 4-2 1.3a11 11 0 0 0 6.6 6.6l1.3-2 4 1.4v2.6a2 2 0 0 1-2.2 2A16.5 16.5 0 0 1 4.6 5.7a2 2 0 0 1 2-2.2Z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>'
MAIL_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.5 6.5h17v11h-17Z M3.5 7l8.5 6.5L20.5 7" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>'
SMS_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5.5h16v10H9l-5 4Z M8 10.5h.01 M12 10.5h.01 M16 10.5h.01" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/></svg>'
WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20l1.2-3.6A8 8 0 1 1 8.3 19Z M9 8.5c0 3.5 3 6.5 6.5 6.5l1-1.6-2-1-1 .9a4.5 4.5 0 0 1-2.3-2.3l.9-1-1-2Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>'

ICONS = {
 "windows": '<path d="M12 54V30l20-16 20 16v24Z M26 54V40h12v14 M18 32h6v6h-6Z M40 32h6v6h-6Z"/>',
 "commercial": '<path d="M10 54V22h44v32Z M10 22l6-10h32l6 10 M18 30h10v10H18Z M36 30h10v10H36Z M27 54V44h10v10"/>',
 "gutters": '<path d="M10 20h44v6a8 8 0 0 1-8 8H18a8 8 0 0 1-8-8Z M44 34v16 M44 54v2"/>',
 "conservatory": '<path d="M8 54V32l24-18 24 18v22Z M8 32h48 M20 54V32 M32 54V14 M44 54V32 M8 43h48"/>',
 "render": '<path d="M8 54V24l24-14 24 14v30Z M8 34h48 M8 44h48 M20 24v10 M44 24v10 M32 34v10 M20 44v10 M44 44v10"/>',
 "solar": '<path d="M8 46 18 22h38L46 46Z M13 34h38 M24 22l-5 24 M37 22l-5 24 M30 46v8 M22 54h16"/>',
}
def icon(key, cls="key-symbol"):
    return f'<svg class="{cls}" viewBox="0 0 64 64" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round">{ICONS[key]}</g></svg>'

def picture(name, widths, w, h, alt, sizes, cls="", lazy=True, maxw=None):
    if alt in PHOTO_SWAP: name, alt = PHOTO_SWAP[alt]
    if name in PHOTOS: w, h, widths = PHOTOS[name]
    ws = [x for x in widths]
    webp = ", ".join(f"images/{name}-{x}.webp {x}w" for x in ws)
    jpg = ", ".join(f"images/{name}-{x}.jpg {x}w" for x in ws)
    mid = 800 if 800 in ws else ws[-1]
    extra = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    c = f' class="{cls}"' if cls else ""
    return (f'<picture><source type="image/webp" srcset="{webp}" sizes="{sizes}">'
            f'<img{c} src="images/{name}-{mid}.jpg" srcset="{jpg}" sizes="{sizes}" alt="{esc(alt)}" width="{w}" height="{h}"{extra}></picture>')

VAN_W = [320, 480, 640, 800, 1024, 1280, 1600]
ARCH = "M24 200A176 176 0 0 1 376 200V596H24Z"
def arch_window(interactive=False, alt="Carlos cleaning windows with a water-fed pole"):
    """The arched sash window from the TM site, with Carlos's photo as the view through the glass."""
    uid = "h" if interactive else "p"
    view = f'''<svg class="window-view" viewBox="-20 0 440 640" preserveAspectRatio="xMidYMid meet" role="img" aria-label="{esc(alt)}">
              <defs><clipPath id="glass-clip-{uid}"><path d="{ARCH}"/></clipPath></defs>
              <g clip-path="url(#glass-clip-{uid})">
                <rect x="0" y="0" width="400" height="640" fill="#9FC3DF"/>
                <image href="images/hero-arch-765.jpg" x="24" y="20" width="352" height="580" preserveAspectRatio="xMidYMid slice"/>
              </g>
            </svg>'''
    canv = '''
            <canvas class="window-grime" data-grime aria-hidden="true"></canvas>
            <canvas class="window-water" data-water aria-hidden="true"></canvas>''' if interactive else ""
    squeegee = '''
              <g class="squeegee" data-squeegee opacity="0">
                <g data-squeegee-flip>
                  <rect x="-62" y="-7" width="54" height="14" rx="7" fill="#0A78BD"/>
                  <rect x="-66" y="-5" width="8" height="10" rx="3" fill="#0E2A47"/>
                  <rect x="-10" y="-46" width="10" height="92" rx="2" fill="#C7D2DD"/>
                  <rect x="0" y="-46" width="4" height="92" rx="1.5" fill="#0E2A47"/>
                </g>
              </g>''' if interactive else ""
    gleam = ' class="gleam" data-gleam' if interactive else ' class="gleam"'
    frame = f'''<svg class="window-frame" viewBox="-20 0 440 640" preserveAspectRatio="xMidYMid meet" aria-hidden="true">
              <defs>
                <linearGradient id="gleam-{uid}" x1="0" y1="0" x2="1" y2="1">
                  <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/>
                  <stop offset=".5" stop-color="#fff" stop-opacity=".6"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/>
                  <stop offset="1" stop-color="#fff" stop-opacity="0"/>
                </linearGradient>
                <linearGradient id="reflection-{uid}" x1="0" y1="0" x2="1" y2="1">
                  <stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".35" stop-color="#fff" stop-opacity="0"/>
                  <stop offset=".62" stop-color="#fff" stop-opacity="0"/><stop offset=".7" stop-color="#fff" stop-opacity=".12"/>
                  <stop offset=".78" stop-color="#fff" stop-opacity="0"/>
                </linearGradient>
                <clipPath id="glass-clip2-{uid}"><path d="{ARCH}"/></clipPath>
              </defs>
              <g clip-path="url(#glass-clip2-{uid})">
                <rect x="0" y="0" width="400" height="640" fill="url(#reflection-{uid})"/>
                <rect{gleam} x="-400" y="-200" width="1200" height="1040" fill="url(#gleam-{uid})"/>
              </g>
              <path d="M0 200A200 200 0 0 1 400 200V620H0ZM24 200V596H376V200A176 176 0 0 0 24 200Z" fill="#FFFFFF" fill-rule="evenodd"/>
              <path d="{ARCH}" fill="none" stroke="#C9D6E3" stroke-width="2.5"/>
              <g stroke="#FFFFFF" stroke-width="6" fill="none">
                <path d="M144 200a56 56 0 0 1 112 0"/>
                <path d="M151.5 172 47.6 112M172 151.5 112 47.6M200 144V24M228 151.5 288 47.6M248.5 172 352.4 112"/>
              </g>
              <g fill="#FFFFFF">
                <rect x="24" y="196" width="352" height="9"/>
                <rect x="138" y="200" width="7" height="200"/>
                <rect x="255" y="200" width="7" height="200"/>
                <rect x="24" y="297" width="352" height="7"/>
                <rect x="20" y="394" width="360" height="22"/>
                <rect x="138" y="414" width="7" height="182"/>
                <rect x="255" y="414" width="7" height="182"/>
                <rect x="24" y="502" width="352" height="7"/>
              </g>
              <rect x="20" y="413" width="360" height="3" fill="#DADAD4"/>
              <g><rect x="186" y="398" width="28" height="9" rx="3" fill="#B9C6D3"/><circle cx="200" cy="402.5" r="2.2" fill="#6E7F91"/></g>
              <rect x="-16" y="616" width="432" height="20" rx="2" fill="#E3EAF1"/>
              <rect x="-16" y="616" width="432" height="4" fill="#F7FAFC"/>{squeegee}
            </svg>'''
    return f'''<div class="window-stage">
            {view}{canv}
            {frame}
          </div>'''

# ---------------------------------------------------------------- schema
def business_schema():
    return {
     "@context": "https://schema.org", "@type": "LocalBusiness", "@id": BASE + "#business",
     "name": NAME, "url": BASE, "telephone": TEL, "email": EMAIL,
     "image": BASE + "images/og-image.jpg", "logo": BASE + "images/icon-512.png",
     "address": {"@type": "PostalAddress", "streetAddress": "The Chase, Martlesham Heath", "addressLocality": "Ipswich", "postalCode": "IP5 3QT", "addressRegion": "Suffolk", "addressCountry": "GB"},
     "geo": {"@type": "GeoCoordinates", "latitude": 52.0620513, "longitude": 1.2738904},
     "areaServed": [{"@type": "City", "name": t[1]} for t in TOWNS] + [{"@type": "City", "name": "Ipswich"}, {"@type": "AdministrativeArea", "name": "Suffolk"}, {"@type": "AdministrativeArea", "name": "Essex"}],
     "aggregateRating": {"@type": "AggregateRating", "ratingValue": "5.0", "reviewCount": str(REVIEW_COUNT)},
     "sameAs": [GMAPS, INSTAGRAM],
     "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "09:00", "closes": "17:00"}],
     "founder": {"@type": "Person", "name": "Carlos"},
     "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Cleaning services", "itemListElement": [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": html.unescape(s[3]), "url": BASE + s[1]}} for s in SERVICES]},
    }

def ld(obj): return f'  <script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>\n'

def crumbs_schema(label, page):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE},
        {"@type": "ListItem", "position": 2, "name": label, "item": BASE + page}]}

def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": html.unescape(a)}} for q, a in faqs]}

# ---------------------------------------------------------------- chrome
def head(page, title, desc, body_class, schemas=(), robots=None):
    canon = BASE + ("" if page == "index.html" else page)
    s = f'''<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{esc(desc)}">
  <link rel="canonical" href="{canon}">
'''
    if robots: s += f'  <meta name="robots" content="{robots}">\n'
    s += f'''  <meta name="theme-color" content="#0B2340">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{esc(NAME)}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{canon}">
  <meta property="og:image" content="{BASE}images/og-image.jpg">
  <meta property="og:locale" content="en_GB">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="images/favicon-32.png">
  <link rel="apple-touch-icon" href="images/apple-touch-icon.png">
  <link rel="preload" href="assets/fonts/manrope-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="assets/fonts/manrope-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="css/styles.css?v={ver("css/styles.css")}">
'''
    for sc in schemas: s += ld(sc)
    s += f'''</head>
<body class="{body_class}">
  <a class="skip-link" href="#main">Skip to content</a>
'''
    return s

def brand(white=False):
    src = "images/yv-logo-white.png" if white else "images/yv-logo.png"
    lazy = ' loading="lazy"' if white else ""
    return (f'<a class="brand" href="index.html" aria-label="{esc(NAME)}, home">\n'
            f'        <img class="brand-logo" src="{src}" alt="" width="323" height="400"{lazy}>\n'
            f'        <span class="brand-text"><span class="brand-name">Y &amp; V</span><span class="brand-sub">Window Cleaning</span></span>\n      </a>')

def header(current=None):
    items = [(s[1], s[2]) for s in SERVICES] + [("reviews.html", "Reviews"), ("contact.html", "Contact")]
    nav = "".join(f'<li><a href="{p}"{" aria-current=\"page\"" if p == current else ""}>{l}</a></li>' for p, l in items)
    return f'''
  <header class="site-header" data-header>
    <div class="wrap header-inner">
      {brand()}
      <nav class="site-nav" id="site-nav" aria-label="Main">
        <ul>{nav}</ul>
      </nav>
      <div class="header-actions">
        <a class="header-phone" href="tel:{TEL}" aria-label="Call {PHONE}">{PHONE_SVG}<span>{PHONE}</span></a>
        <a class="btn btn-ink btn-sm header-cta" href="#quote">Get a free quote</a>
        <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" data-nav-toggle>
          <span class="nav-toggle-bars" aria-hidden="true"></span>
          <span class="visually-hidden">Menu</span>
        </button>
      </div>
    </div>
  </header>
'''

# Badge code supplied by TopRatedWindowCleaners.co.uk, kept exactly as given.
TOP_RATED_BADGE = '''<div style="display:inline-block;text-align:center"><a href="https://topratedwindowcleaners.co.uk/england/suffolk/martlesham-heath/yandv-window-cleaning-martlesham-heath/" target="_blank" rel="noopener"><img src="https://topratedwindowcleaners.co.uk/badge/yandv-window-cleaning-martlesham-heath/standard.svg" alt="Y&amp;V Window Cleaning on TopRatedWindowCleaners.co.uk" width="340" height="90" style="display:block;max-width:100%;height:auto;margin:0 auto;border:0"></a><a href="https://topratedwindowcleaners.co.uk/" target="_blank" rel="nofollow noopener" style="display:block;font:11px/1.8 Arial,Helvetica,sans-serif;color:inherit;text-decoration:none">TopRatedWindowCleaners.co.uk</a></div>'''

def footer():
    svc = "".join(f'<li><a href="{s[1]}">{s[3]}</a></li>' for s in SERVICES)
    towns = "".join(f'<li><a href="window-cleaning-{t[0]}.html">{t[1]}</a></li>' for t in TOWNS) + '<li><a href="gutter-cleaning-ipswich.html">Ipswich (gutters &amp; render)</a></li>' 
    return f'''
  <footer class="site-footer">
    <div class="wrap footer-grid footer-grid-4">
      <div class="footer-brand">
        {brand(white=True)}
        <p>Window, gutter, fascia, conservatory, render and solar panel cleaning from Felixstowe, across Woodbridge, Martlesham, Kesgrave and Colchester. Gutters in Ipswich too, and render cleaning across Suffolk and north Essex.</p>
        <div class="footer-badge">{TOP_RATED_BADGE}</div>
      </div>
      <div>
        <h2 class="footer-heading">Services</h2>
        <ul class="footer-links" role="list">{svc}</ul>
      </div>
      <div>
        <h2 class="footer-heading">Where we work</h2>
        <ul class="footer-links" role="list">{towns}</ul>
      </div>
      <div>
        <h2 class="footer-heading">Get in touch</h2>
        <ul class="footer-links" role="list">
          <li><a href="tel:{TEL}">Call {PHONE}</a></li>
          <li><a href="sms:{TEL}">Text {PHONE}</a></li>
          <li><a href="{WA}" target="_blank" rel="noopener">WhatsApp Carlos</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a></li>
          <li>{HOURS}</li>
          <li><a href="contact.html">Free quote form</a></li>
          <li><a href="reviews.html">Customer reviews</a></li>
          <li><a href="faq.html">Questions and answers</a></li>
          <li><a href="privacy.html">Privacy &amp; cookies</a></li>
        </ul>
      </div>
    </div>
    <div class="wrap footer-base">
      <p>&copy; <span data-year>2026</span> {esc(NAME)}. Felixstowe, Suffolk.</p>
    </div>
  </footer>

  <div class="action-bar" data-action-bar>
    <a href="tel:{TEL}">{PHONE_SVG}Call</a>
    <a href="sms:{TEL}">{SMS_SVG}Text</a>
    <a href="{WA}" target="_blank" rel="noopener">{WA_SVG}WhatsApp</a>
    <a class="action-bar-primary" href="#quote">Free quote</a>
  </div>

  <script src="js/analytics.js?v={ver("js/analytics.js")}" defer></script>

  <script src="js/main.js?v={ver("js/main.js")}" defer></script>
</body>
</html>
'''

def cover_note():
    return f'<p class="cover-note">{STARS} <a href="{GMAPS}" target="_blank" rel="noopener">5.0 from {REVIEW_COUNT} Google reviews</a>. Free quotes with no obligation, and a text the night before every visit.</p>'

def cover_actions(primary="Get a free quote"):
    return f'''<div class="cover-actions" data-hero-actions>
            <a class="btn btn-ink btn-lg" href="#quote">{primary}</a>
            <a class="btn btn-line btn-lg" href="tel:{TEL}">Call or text {PHONE}</a>
          </div>'''

def proof():
    return f'''    <section class="proof" aria-label="Why customers trust Y &amp; V">
      <ul class="wrap proof-list" role="list">
        <li><strong>5.0 on Google</strong><span>from {REVIEW_COUNT} reviews</span></li>
        <li><strong>A text the night before</strong><span>so you know when Carlos is coming</span></li>
        <li><strong>Pay by bank transfer</strong><span>no need to find cash</span></li>
        <li><strong>10+ years</strong><span>in the trade</span></li>
      </ul>
    </section>
'''

# ---------------------------------------------------------------- reviews
def review_li(r, card=False):
    name, year, tags, text = r
    body = esc(text).replace("\n", "<br>")
    if card:
        return (f'          <li class="review review-card" data-tags="{tags}">\n            {STARS}\n'
                f'            <blockquote><p>{body}</p></blockquote>\n'
                f'            <p class="review-by">{esc(name)} <span class="review-when">· Google review, {year}</span></p>\n          </li>\n')
    return f'<li class="review">{STARS}<blockquote><p>{body}</p></blockquote><p class="review-by">{esc(name)}, Google review</p></li>'

def pick(tag=None, n=4, exclude=()):
    out = [r for r in REVIEWS if (tag is None or tag in r[2].split()) and r[0] not in exclude]
    return out[:n]

def reviews_section(title, sub, lead, rest):
    return f'''    <section class="section reviews" id="reviews" aria-labelledby="reviews-title">
      <div class="wrap">
        <div class="reviews-head">
        <div class="section-head">
          <h2 id="reviews-title">{title}</h2>
          <p>{sub}</p>
          <p class="award">{picture("bark-2021", [], 0, 0, "Bark 2021 Certificate of Excellence", "64px", "award-badge")}<span>Bark Certificate of Excellence, 2021</span></p>
        </div>
          <div class="reviews-links">
            <a class="btn btn-ink" href="reviews.html">Read the reviews</a>
            <a class="btn btn-line" href="{GMAPS}" target="_blank" rel="noopener">See all {REVIEW_COUNT} on Google</a>
          </div>
        </div>
        <figure class="review review-lead">{STARS}<blockquote><p>{esc(lead[3]).replace(chr(10), "<br>")}</p></blockquote><figcaption class="review-by">{esc(lead[0])}, Google review</figcaption></figure>
        <ul class="review-list" role="list">{"".join(review_li(r) for r in rest)}</ul>
      </div>
    </section>
'''

JOYLIE = next(r for r in REVIEWS if r[0] == "Joylie B.")

# ---------------------------------------------------------------- shared sections
def steps():
    return f'''    <section class="section steps" id="how-it-works" aria-labelledby="steps-title">
      <div class="wrap">
        <div class="section-head">
          <h2 id="steps-title">How it works</h2>
          <p>From your first message to clean glass, in four stops.</p>
        </div>
        <ol class="route" role="list">
          <li class="stop">
            <span class="stop-mark" aria-hidden="true">1</span>
            <h3>Ask for a quote</h3>
            <p>Fill in the form, call or text, or send Carlos a WhatsApp with a photo of the house and what you need cleaned.</p>
          </li>
          <li class="stop">
            <span class="stop-mark" aria-hidden="true">2</span>
            <h3>Get your price</h3>
            <p>Carlos quotes from photos or pops round to have a look. No obligation either way, and the price you’re quoted is the price you pay.</p>
          </li>
          <li class="stop">
            <span class="stop-mark" aria-hidden="true">3</span>
            <h3>Book in</h3>
            <p>Choose a one-off clean or join the regular round, and Carlos will suggest how often suits your home.</p>
          </li>
          <li class="stop">
            <span class="stop-mark" aria-hidden="true">4</span>
            <h3>Stay informed</h3>
            <p>You get a text the night before each visit, so you can leave the gate open, and you pay by bank transfer afterwards.</p>
          </li>
        </ol>
        <div class="steps-cta">
          <a class="btn btn-ink btn-lg" href="#quote">Start with a free quote</a>
          <p>or call or text <a href="tel:{TEL}">{PHONE}</a></p>
        </div>
      </div>
    </section>
'''

def faq_section(faqs, title="Questions people ask"):
    items = "".join(f'''
          <details>
            <summary>{q}</summary>
            <p>{a}</p>
          </details>''' for q, a in faqs)
    return f'''    <section class="section faq" id="faq" aria-labelledby="faq-title">
      <div class="wrap faq-grid">
        <div class="section-head">
          <h2 id="faq-title">{title}</h2>
          <p>Anything else, just ask. A quick call or WhatsApp is usually the fastest way.</p>
          <a class="btn btn-line faq-more" href="faq.html">All questions and answers</a>
        </div>
        <div class="faq-list">{items}
        </div>
      </div>
    </section>
'''

PROPERTY = ["House or bungalow", "Flat or apartment", "Holiday let or rental", "Shop or business premises", "Office", "School or community building", "Other"]

def quote_section(page_label, checked=None, title="Get a free quote", copy=None):
    copy = copy or "Tell us a little about your home or building and what you’d like cleaned. Carlos will get back to you with a price, from photos or a quick visit. There’s no obligation."
    chips = "".join(f'<label class="chip"><input type="checkbox" name="services" value="{s[5]}"{" checked" if s[0] == checked else ""}><span>{s[3]}</span></label>' for s in SERVICES)
    opts = "".join(f"<option>{o}</option>" for o in PROPERTY)
    return f'''    <section class="section quote" id="quote" aria-labelledby="quote-title">
      <div class="wrap quote-grid">
        <div class="quote-copy">
          <h2 id="quote-title">{title}</h2>
          <p>{copy}</p>
          <div class="direct-contact">
            <p class="direct-label">Rather talk? Lines are open {HOURS}.</p>
            <a class="direct-link" href="tel:{TEL}">{PHONE_SVG}<span>Call or text {PHONE}</span></a>
            <a class="direct-link" href="{WA}" target="_blank" rel="noopener">{WA_SVG}<span>WhatsApp Carlos</span></a>
            <a class="direct-link" href="mailto:{EMAIL}">{MAIL_SVG}<span>{EMAIL}</span></a>
          </div>
        </div>

        <div class="quote-card" tabindex="-1">
          <form class="quote-form" data-quote-form data-page="{page_label}" novalidate>
            <p class="area-ok" data-area-ok role="status" hidden></p>
            <div class="hp" aria-hidden="true"><label>Leave this empty <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
            <fieldset class="field">
              <legend>What would you like cleaned?</legend>
              <div class="chips">{chips}</div>
              <p class="field-error" id="f-services-error" hidden></p>
            </fieldset>
            <div class="field-row">
              <div class="field">
                <label for="f-name">Your name</label>
                <input id="f-name" name="name" type="text" autocomplete="name" required>
                <p class="field-error" id="f-name-error" hidden></p>
              </div>
              <div class="field">
                <label for="f-business">Business or organisation <span class="optional">(if any)</span></label>
                <input id="f-business" name="business" type="text" autocomplete="organization">
              </div>
            </div>
            <div class="field-row">
              <div class="field">
                <label for="f-email">Email</label>
                <input id="f-email" name="email" type="email" autocomplete="email" required>
                <p class="field-error" id="f-email-error" hidden></p>
              </div>
              <div class="field">
                <label for="f-phone">Mobile number</label>
                <input id="f-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required>
                <p class="field-error" id="f-phone-error" hidden></p>
              </div>
            </div>
            <fieldset class="field">
              <legend>How often?</legend>
              <div class="chips"><label class="chip"><input type="radio" name="frequency" value="Regular"><span>Regular</span></label><label class="chip"><input type="radio" name="frequency" value="One-off"><span>One-off</span></label><label class="chip"><input type="radio" name="frequency" value="Not sure yet"><span>Not sure yet</span></label></div>
            </fieldset>
            <div class="field-row">
              <div class="field">
                <label for="f-house">House number or name</label>
                <input id="f-house" name="houseNumber" type="text" required>
                <p class="field-error" id="f-houseNumber-error" hidden></p>
              </div>
              <div class="field">
                <label for="f-street">Street name</label>
                <input id="f-street" name="street" type="text" autocomplete="address-line1" required>
                <p class="field-error" id="f-street-error" hidden></p>
              </div>
            </div>
            <div class="field-row">
              <div class="field">
                <label for="f-postcode">Postcode</label>
                <input id="f-postcode" name="postcode" type="text" autocomplete="postal-code" autocapitalize="characters" required>
                <p class="field-error" id="f-postcode-error" hidden></p>
                <p class="field-hint" id="f-postcode-hint" hidden></p>
              </div>
              <div class="field">
                <label for="f-property">Type of property</label>
                <div class="select-wrap">
                  <select id="f-property" name="property" required>
                    <option value="">Choose one</option>
                    {opts}
                  </select>
                </div>
                <p class="field-error" id="f-property-error" hidden></p>
              </div>
            </div>
            <div class="field">
              <label for="f-message">Tell us about the job</label>
              <textarea id="f-message" name="message" rows="4" required placeholder="Number of bedrooms, conservatory or extension, render colour, access, best time to call…"></textarea>
              <p class="field-error" id="f-message-error" hidden></p>
            </div>
            <button class="btn btn-ink btn-lg btn-block" type="submit" data-submit><span class="btn-label">Send my quote request</span></button>
            <p class="form-status" data-form-status role="alert" hidden></p>
            <p class="form-privacy">We’ll only use your details to reply about your quote. <a href="privacy.html">Privacy</a></p>
          </form>
          <div class="quote-success" data-success hidden tabindex="-1">
            <svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="30" fill="none" stroke="currentColor" stroke-width="2.5"/><path d="M20 33l8 8 16-17" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>
            <h3 data-success-title>Thanks. Your request is in.</h3>
            <p data-success-body>Carlos will be in touch soon with a price.</p>
            <p>If it’s urgent, call or text <a href="tel:{TEL}">{PHONE}</a>.</p>
            <button type="button" class="link-button" data-reset>Send another request</button>
          </div>
        </div>
      </div>
    </section>
'''

# ---------------------------------------------------------------- area map
def area_map(highlight=None):
    lat0, lon0 = HOME
    k = math.cos(math.radians(lat0))
    pts = [t for t in TOWNS if t[0] not in MAP_SKIP] + [IPSWICH]
    lats = [t[2] for t in pts]; lons = [t[3] for t in pts]
    W, H, pad = 720, 640, 70
    span_x = (max(lons) - min(lons)) * k; span_y = max(lats) - min(lats)
    scale = min((W - 2 * pad - 120) / span_x, (H - 2 * pad) / span_y)
    mx = (max(lons) + min(lons)) / 2; my = (max(lats) + min(lats)) / 2
    def xy(lat, lon): return W / 2 + (lon - mx) * k * scale, H / 2 - (lat - my) * scale
    cx, cy = (round(v) for v in xy(lat0, lon0))
    mile_px = scale / 69.0
    parts = []
    for miles in (3, 6, 10):
        r = miles * mile_px
        parts.append(f'<circle class="a-ring" cx="{cx}" cy="{cy}" r="{r:.0f}"/><text class="a-ring-label" x="{cx}" y="{cy - r - 8:.0f}" text-anchor="middle">{miles} miles</text>')
    labels = {"walton": "end", "trimley-st-mary": "end", "trimley-st-martin": "end", "ipswich": "middle",
              "woodbridge": "end", "melton": "start", "kesgrave": "middle", "martlesham-heath": "start"}
    for slug, name, lat, lon, *_ in pts:
        if slug == "felixstowe": continue
        x, y = xy(lat, lon)
        a = labels.get(slug, "middle")
        tx = x + (14 if a == "start" else -14 if a == "end" else 0)
        ty = y + (26 if a == "middle" else 5)
        if slug == "kesgrave": ty = y - 14
        if slug == "ipswich":
            parts.append(f'<a href="gutter-cleaning-ipswich.html"><g class="a-town a-town-alt"><circle cx="{x:.0f}" cy="{y:.0f}" r="6"/><text x="{tx:.0f}" y="{ty:.0f}" text-anchor="{a}">Ipswich</text><text class="a-ring-label" x="{tx:.0f}" y="{ty + 20:.0f}" text-anchor="{a}">gutters &amp; render</text></g></a>')
            continue
        big = " a-town-big" if slug == "woodbridge" or slug == highlight else ""
        parts.append(f'<a href="window-cleaning-{slug}.html"><g class="a-town{big}"><circle cx="{x:.0f}" cy="{y:.0f}" r="6"/><text x="{tx:.0f}" y="{ty:.0f}" text-anchor="{a}">{name}</text></g></a>')
    parts.append(f'<a href="window-cleaning-felixstowe.html"><g class="a-town a-home"><circle class="a-home-ring" cx="{cx}" cy="{cy}" r="18"/><circle cx="{cx}" cy="{cy}" r="9"/><text x="{cx + 26}" y="{cy + 7}" text-anchor="start">Felixstowe</text></g></a>')
    return f'''        <figure class="area-map">
<svg class="area-map-svg" viewBox="0 0 720 640" role="img" aria-labelledby="map-title map-desc">
<title id="map-title">Map of the area we cover</title>
<desc id="map-desc">Felixstowe, where Carlos is based, with Walton and the Trimleys beside it, Martlesham Heath and Kesgrave to the north west, and Woodbridge and Melton to the north, shown at their real positions with rings at three, six and ten miles. Ipswich is marked for gutters and render only.</desc>
<defs><radialGradient id="area-glow" cx="{cx}" cy="{cy}" r="360" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#12A6DC" stop-opacity=".16"/><stop offset="1" stop-color="#12A6DC" stop-opacity="0"/></radialGradient></defs>
<circle cx="{cx}" cy="{cy}" r="360" fill="url(#area-glow)"/>
{chr(10).join(parts)}
</svg>
        </figure>'''

def areas_section(intro=None, title="Where we work", current=None):
    intro = intro or "Carlos is based in Felixstowe and runs regular window cleaning rounds there, in Woodbridge, Martlesham, Kesgrave and Colchester. Gutters and fascias are covered in Ipswich as well, and render cleaning reaches up to an hour away, along the A14, up the A12 and into Essex. Not on the list? Ask anyway and we’ll let you know."
    lis = "".join(f'\n            <li><a href="window-cleaning-{t[0]}.html">{t[1]}</a></li>' for t in TOWNS if t[0] != current)
    if current != "ipswich": lis += '\n            <li><a href="gutter-cleaning-ipswich.html">Ipswich <span class="town-note">gutters &amp; render</span></a></li>' 
    return f'''    <section class="section areas" id="areas" aria-labelledby="areas-title">
      <div class="wrap areas-grid">
        <div class="areas-copy">
          <h2 id="areas-title">{title}</h2>
          <p>{intro}</p>
          <ul class="town-list" role="list">{lis}
          </ul>
          <a class="btn btn-ink" href="#quote">Check we cover you</a>
        </div>
{area_map(current)}
      </div>
    </section>
'''

def write(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f: f.write(content)

def hero_photo(name, alt, cls=""):
    """A service photo in the hero, in place of the arched window."""
    return f'''<figure class="hero-photo{(" " + cls) if cls else ""}">
          {picture(name, [], 0, 0, alt, "(max-width: 900px) 90vw, 520px", lazy=False)}
        </figure>'''

def window_figure():
    """The interactive arched window with the digital squeegee (window cleaning page)."""
    return f'''<figure class="hero-window" data-window>
          {arch_window(interactive=True)}

          <figcaption class="window-caption" data-window-caption aria-live="polite">
            <span data-caption-text>Run your cursor over the glass to clean it.</span>
            <button type="button" class="link-button" data-finish hidden>let Carlos do it</button>
            <span class="window-reset">
              <button type="button" class="btn btn-line btn-sm" data-dirty hidden>Make it dirty again</button>
            </span>
          </figcaption>
        </figure>'''

def page_hero(crumb, h1, lede, extra="", figure=None):
    return f'''    <section class="hero page-hero" id="top" aria-labelledby="page-title">
      <div class="wrap hero-grid">
        <div class="cover">
          <p class="crumbs"><a href="index.html">Home</a> <span aria-hidden="true">/</span> {crumb}</p>
          <h1 id="page-title">{h1}</h1>
          <p class="lede">{lede}</p>
          {extra}{cover_actions()}
          {cover_note()}
        </div>
        {figure or ('<figure class="hero-window">' + arch_window() + '</figure>')}
      </div>
    </section>
'''

def included(title, ticks, card_h, card_p, card_btn, winter=None):
    """winter: optional (heading, text) that js/main.js shows from November to January."""
    t = "".join(f"<li>{x}</li>" for x in ticks)
    season = f' data-season data-winter-h="{esc(winter[0])}" data-winter-p="{esc(winter[1])}"' if winter else ""
    hs, ps = (" data-season-h", " data-season-p") if winter else ("", "")
    return f'''    <section class="section included" aria-labelledby="inc-title">
      <div class="wrap split">
        <div>
          <h2 id="inc-title">{title}</h2>
          <ul class="ticks" role="list">{t}</ul>
          <a class="btn btn-ink" href="#quote">Get a free quote</a>
        </div>
        <aside class="season-card"{season}>
          <h3{hs}>{card_h}</h3>
          <p{ps}>{card_p}</p>
          <a class="btn btn-ink" href="#quote">{card_btn}</a>
        </aside>
      </div>
    </section>
'''

def pure(sec_id, title, lede, points, photo_name="van-side", alt="The Y & V Window Cleaning van", sub=None, sub_ticks=None, btn=None, photo_cls=""):
    pts = "".join(f'''
            <div>
              <dt><span class="callout callout-tick" aria-hidden="true"></span>{a}</dt>
              <dd>{b}</dd>
            </div>''' for a, b in points)
    extra = ""
    if sub: extra = f'\n          <h3 class="pure-sub">{sub}</h3>\n          <ul class="ticks" role="list">{"".join(f"<li>{x}</li>" for x in sub_ticks)}</ul>'
    b = f'\n          <a class="btn btn-ink btn-lg" href="{btn[0]}">{btn[1]}</a>' if btn else ""
    return f'''    <section class="section pure" id="{sec_id}" aria-labelledby="{sec_id}-title">
      <div class="wrap pure-grid">
        <div class="pure-copy">
          <h2 id="{sec_id}-title">{title}</h2>
          <p class="pure-lede">{lede}</p>
          <dl class="pure-points">{pts}
          </dl>{extra}{b}
        </div>
        <figure class="pure-diagram">
          <div class="pure-photo{(" " + photo_cls) if photo_cls else ""}">{picture(photo_name, VAN_W, 1600, 1200, alt, "(max-width: 900px) 100vw, 560px")}</div>
        </figure>
      </div>
    </section>
'''

GALLERY = GALLERY_PHOTOS
def gallery(title="Recent jobs", sub="A few photos from the round. More on Instagram.", photos=None):
    items = "".join(f'''
          <li{' class="gallery-wide"' if extra else ""}><figure>{picture(n, [], 0, 0, alt, "(max-width: 600px) 100vw, (max-width: 1000px) 66vw, 760px" if extra else "(max-width: 600px) 50vw, (max-width: 1000px) 33vw, 380px")}<figcaption>{esc(alt)}</figcaption></figure></li>''' for n, alt, *extra in (photos or GALLERY))
    return f'''    <section class="section gallery" id="recent-jobs" aria-labelledby="gallery-title">
      <div class="wrap">
        <div class="section-head">
          <h2 id="gallery-title">{title}</h2>
          <p>{sub} <a href="{INSTAGRAM}" target="_blank" rel="noopener">@yvwindowcleaning</a></p>
        </div>
        <ul class="gallery-grid" role="list">{items}
        </ul>
      </div>
    </section>
'''
