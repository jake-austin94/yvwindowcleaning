#!/usr/bin/env python3
"""Writes every page of the Y & V site. Usage: python3 -I pages.py OUTPUT_DIR"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import *

AREA_LINE = "Felixstowe, Woodbridge, Martlesham, Kesgrave and Colchester"
WIN_AREA = "Felixstowe, Woodbridge, Martlesham, Kesgrave and Colchester"
GUT_AREA = "Felixstowe, Woodbridge, Ipswich, Martlesham, Kesgrave and Colchester"

# ================================================================= FAQs
FAQ_GENERAL = [
 ("Do you need to be home?", "No. As long as Carlos can get to the windows, and through a side gate if there is one, you don’t need to be in. You get a text the night before so you can leave the gate unlocked."),
 ("How do I pay?", "By bank transfer after the clean, so there’s no need to have cash ready."),
 ("How often should windows be cleaned?", "Most customers are on a regular round, cleaned every few weeks. How often depends on the area and your home, so Carlos will suggest what suits you when he quotes. One-off cleans are fine too."),
 ("Do you give prices over the phone?", "Usually, yes. Text or WhatsApp a photo, or describe the house, and Carlos can often give you a price straight away. Bigger or unusual jobs get a quick visit first, free of charge."),
]
FAQ_WINDOWS = [
 ("Do you clean the frames and sills too?", "Yes. Frames and sills are wiped on every visit, not just the glass."),
 ("What if I’m not happy with the clean?", "Tell Carlos and he’ll come back and put it right."),
] + FAQ_GENERAL[:3]
FAQ_GUTTERS = [
 ("How often should gutters be cleared?", "At least once a year for most homes, ideally after the autumn leaves are down. Homes near trees may need it twice."),
 ("Can you clear a blocked downpipe?", "Yes. Blocked downpipes and gutter outlets are cleared as part of the job."),
 ("Do you clean fascias and soffits too?", "Yes. Fascias, soffits and the outside of the gutters can be washed at the same visit, so the whole roofline looks clean."),
 ("Can I see the results?", "Yes. Ask for before and after photos and Carlos will send them over."),
]
FAQ_CONS = [
 ("Can you clean a polycarbonate roof?", "Yes. Polycarbonate and glass conservatory roofs are cleaned gently, without walking on them, to clear moss, algae and dirt."),
 ("Do you clean inside the conservatory?", "The roof, glass and frames are cleaned from the outside. Ask if you’d like the inside of the roof done as well."),
 ("How often should a conservatory roof be cleaned?", "Once or twice a year keeps green growth from taking hold, especially under trees."),
]
FAQ_RENDER = [
 ("What causes the green and black marks on render?", "Algae, mould and lichen. They grow on the surface of the render, especially on north-facing walls, under trees and near the coast, and they come back if they are only washed off with water."),
 ("Will a pressure washer damage my render?", "It can. High pressure can blow out silicone and acrylic render, crack painted finishes and force water in behind. That’s why render is soft washed: low pressure and a biocide that kills the growth at the root."),
 ("How long does a render clean last?", "Because the biocide kills the spores rather than just rinsing them off, render usually stays clean for years. Many walls keep improving for a few weeks after the clean as the treatment finishes working."),
 ("What types of render can you clean?", "K-Rend, silicone, monocouche, acrylic, painted sand and cement render, and pebble dash."),
 ("Is it safe for plants and pets?", "Plants near the walls are watered and covered before treatment, and pets should be kept inside until the walls are dry."),
]
FAQ_SOLAR = [
 ("Why clean solar panels?", "Dirt, salt film and bird mess sit on the glass and cut how much light reaches the cells. A clean helps panels make the most of the sun."),
 ("What do you use?", "Pure water through a water-fed pole with a soft brush. No detergents, so there’s no residue left on the glass."),
 ("How often should solar panels be cleaned?", "Once or twice a year suits most homes. Panels near the coast or under trees may need it more often."),
]
FAQ_COMM = [
 ("What kind of businesses do you clean for?", "Holiday lets, gyms, letting agents and local businesses, on a regular schedule or as a one-off."),
 ("Can you look after several properties?", "Yes. Landlords and letting agents can have every property on one round, cleaned before inspections or between tenants."),
 ("How do invoices work?", "Businesses get an invoice after each clean and pay by bank transfer."),
]

# ================================================================= HOME
def home():
    keys = ""
    for i, s in enumerate(SERVICES):
        keys += f'''
          <li class="key-row{" key-lead" if i == 0 else ""}">
            {icon(s[0])}
            <div class="key-text">
              <h3>{s[3]}</h3>
              <p>{s[4]}</p>
              <a class="key-more" href="{s[1]}">Find out more<span aria-hidden="true"> →</span></a>
            </div>
            <button type="button" class="key-add" data-service="{s[5]}" aria-pressed="{"true" if i == 0 else "false"}"><span class="key-box" aria-hidden="true"></span><span class="key-add-label">{"On my quote" if i == 0 else "Add to my quote"}</span></button>
          </li>'''
    faqs = FAQ_GENERAL + [FAQ_RENDER[1]]
    title = "Window, Gutter &amp; Render Cleaning Felixstowe &amp; Woodbridge | Y &amp; V Window Cleaning"
    desc = f"Y & V Window Cleaning: windows, gutters, fascias, conservatories and render cleaned in Felixstowe, Woodbridge, Martlesham, Kesgrave and Colchester. 5.0 from {REVIEW_COUNT} Google reviews. Free quotes."
    tiles = [("windows", "window-cleaning.html", "Window cleaning", "job-pole-house", "Carlos cleaning windows with a water-fed pole"),
             ("gutters", "gutter-cleaning.html", "Gutter cleaning", "job-gutter-before-after", "A gutter full of moss before clearing, and clean afterwards"),
             ("fascias", "gutter-cleaning.html#signs", "Fascias &amp; soffits", "job-gutter-vac", "Cleaning the gutters and fascias of a brick house from the ground"),
             ("conservatory", "conservatory-cleaning.html", "Conservatories", "job-back-garden", "Glass doors and windows at the back of a family home"),
             ("render", "render-cleaning.html", "Render cleaning", "job-render-before-after", "Render on a house gable before and after a soft wash")]
    collage = "".join(f'''
            <li class="collage-tile collage-{k}"><a href="{href}">{picture(img, [], 0, 0, alt, "(max-width: 900px) 50vw, 300px", lazy=False)}<span class="collage-label">{label}<span aria-hidden="true"> →</span></span></a></li>''' for k, href, label, img, alt in tiles)
    s = head("index.html", title, desc, "page-index", [business_schema(), faq_schema(faqs)])
    s += header()
    s += f'''
  <main id="main">
    <!-- ============ HERO ============ -->
    <section class="hero hero-home" id="top" aria-labelledby="hero-title">
      <div class="wrap hero-grid">
        <div class="cover">
          <p class="hero-brand"><img src="images/yv-logo-white.png" alt="" width="323" height="400"><span>Y &amp; V <span>Window Cleaning</span></span></p>
          <h1 id="hero-title">Your home, cleaned from the roof line down.</h1>
          <p class="lede">Windows, gutters, fascias, conservatories and render, cleaned for homes and businesses in {AREA_LINE}. Choose a service to see what’s included, or check we cover your postcode.</p>

          <form class="check" data-check novalidate>
            <label class="check-label" for="c-postcode">Is your home in our area?</label>
            <div class="check-row">
              <input id="c-postcode" name="postcode" type="text" autocomplete="postal-code" autocapitalize="characters" placeholder="e.g. IP11 7AB" aria-describedby="c-result">
              <button class="btn btn-ink" type="submit">Check</button>
            </div>
            <p class="check-result" id="c-result" data-check-result aria-live="polite"></p>
          </form>

          {cover_actions()}
          {cover_note()}
        </div>

        <nav class="collage" aria-label="Our services">
          <ul role="list">{collage}
          </ul>
        </nav>
      </div>
    </section>

{proof()}
    <section class="section services" id="services" aria-labelledby="services-title">
      <div class="wrap">
        <div class="section-head">
          <h2 id="services-title">What we clean</h2>
          <p>Most customers start with their windows and add the rest when it needs doing. Tick anything you’d like priced and it goes straight onto your quote.</p>
        </div>
        <div class="key-panel">
          <ul class="key key-links" role="list">{keys}
          </ul>
        </div>
      </div>
    </section>
{pure("render", "Green or black render? It can look new again.",
      "Algae, black mould and lichen take hold on render all along the Suffolk and Essex coast. Carlos soft washes it off with low pressure and a biocide that kills the growth at the root, so the walls stay clean for years, not weeks.",
      [("No high pressure", "Soft washing won’t blow out silicone render, crack paint or force water behind the walls."),
       ("Kills it at the root", "The treatment keeps working after the visit, so the wall often looks better still a few weeks later."),
       ("Every type of render", "K-Rend, silicone, monocouche, acrylic, painted render and pebble dash.")],
      "job-render-before-after", "Render on a house gable before and after a soft wash, cleaned in two visits",
      btn=("render-cleaning.html", "Render cleaning"), photo_cls="pure-photo-natural")}
{reviews_section(f"Rated 5.0 by {REVIEW_COUNT} customers", "Homeowners, landlords and businesses in Felixstowe, Woodbridge and beyond. Every review is on Google.", next(r for r in REVIEWS if r[0] == "Joylie B."), [r for r in REVIEWS if r[0] != "Joylie B."][:9])}
{gallery()}
{steps()}
{areas_section()}
{faq_section(faqs)}
{quote_section("Home page", checked="windows")}  </main>
'''
    s += footer()
    write("index.html", s)

def home_mockup():
    keys = ""
    for i, s in enumerate(SERVICES):
        keys += f'''
          <li class="key-row{" key-lead" if i == 0 else ""}">
            {icon(s[0])}
            <div class="key-text">
              <h3>{s[3]}</h3>
              <p>{s[4]}</p>
              <a class="key-more" href="{s[1]}">Find out more<span aria-hidden="true"> →</span></a>
            </div>
            <button type="button" class="key-add" data-service="{s[5]}" aria-pressed="{"true" if i == 0 else "false"}"><span class="key-box" aria-hidden="true"></span><span class="key-add-label">{"On my quote" if i == 0 else "Add to my quote"}</span></button>
          </li>'''
    faqs = FAQ_GENERAL + [FAQ_RENDER[1]]
    title = "Window, Gutter &amp; Render Cleaning Felixstowe &amp; Woodbridge | Y &amp; V Window Cleaning"
    desc = f"Y & V Window Cleaning: windows, gutters, fascias, conservatories and render cleaned in Felixstowe, Woodbridge, Martlesham, Kesgrave and Colchester. 5.0 from {REVIEW_COUNT} Google reviews. Free quotes."
    tiles = [("windows", "window-cleaning.html", "Window cleaning", "job-pole-house", "Carlos cleaning windows with a water-fed pole"),
             ("gutters", "gutter-cleaning.html", "Gutter cleaning", "job-gutter-before-after", "A gutter full of moss before clearing, and clean afterwards"),
             ("fascias", "gutter-cleaning.html#signs", "Fascias &amp; soffits", "job-gutter-vac", "Cleaning the gutters and fascias of a brick house from the ground"),
             ("conservatory", "conservatory-cleaning.html", "Conservatories", "job-back-garden", "Glass doors and windows at the back of a family home"),
             ("render", "render-cleaning.html", "Render cleaning", "job-render-before-after", "Render on a house gable before and after a soft wash")]
    collage = "".join(f'''
            <li class="collage-tile collage-{k}"><a href="{href}">{picture(img, [], 0, 0, alt, "(max-width: 900px) 50vw, 300px", lazy=False)}<span class="collage-label">{label}<span aria-hidden="true"> →</span></span></a></li>''' for k, href, label, img, alt in tiles)
    TILES = [("window-cleaning.html", "Window cleaning", "job-pole-house", "Carlos cleaning windows with a water-fed pole", "Regular rounds or one-off cleans, frames and sills included"),
             ("gutter-cleaning.html", "Gutter cleaning", "job-gutter-before-after", "A gutter full of moss before and after clearing", "Gutters emptied and downpipes unblocked"),
             ("gutter-cleaning.html#signs", "Fascias &amp; soffits", "job-gutter-reach", "Reaching awkward gutters above a porch roof", "Washed back to clean white"),
             ("conservatory-cleaning.html", "Conservatories", "job-conservatory-ba", "A conservatory roof before and after cleaning", "Roofs, glass and frames, without walking on them"),
             ("render-cleaning.html", "Render cleaning", "job-render-clean", "Render before and after a soft wash", "Algae and black mould soft washed away"),
             ("commercial-window-cleaning.html", "Commercial", "job-woodyard", "Carlos cleaning the windows of a café and flats", "Holiday lets, gyms, shops and letting agents")]
    s = head("index.html", title, desc, "page-index", [business_schema(), faq_schema(faqs)])
    s += header()
    s += f'''
  <main id="main">
    <!-- ============ HERO: full-width photo ============ -->
    <section class="hero hero-photo-bg" id="top" aria-labelledby="hero-title">
      {picture("job-carlos-red-door", [], 0, 0, "", "100vw", "hero-bg", lazy=False)}
      <div class="wrap">
        <div class="cover">
          <p class="hero-brand"><img src="images/yv-logo-white.png" alt="" width="323" height="400"><span>Y &amp; V <span>Window Cleaning</span></span></p>
          <h1 id="hero-title">Window, gutter &amp; render cleaning you can rely on</h1>
          <p class="hero-towns">Felixstowe | Woodbridge | Martlesham | Kesgrave | Colchester</p>
          <p class="lede">Windows, gutters, fascias, conservatories and render, cleaned for homes and businesses by Carlos and the Y &amp; V van. A text the night before every visit, and you pay by bank transfer.</p>
          <p class="hero-trust">{STARS} 5.0 from {REVIEW_COUNT} Google reviews | 10+ years in the trade | Bark Certificate of Excellence</p>
          <div class="cover-actions" data-hero-actions>
            <a class="btn btn-ink btn-lg" href="#quote">Request your free quote</a>
            <a class="btn btn-line btn-lg" href="tel:{TEL}">Call or text {PHONE}</a>
          </div>
        </div>
      </div>
    </section>

    <!-- ============ BADGE STRIP ============ -->
    <section class="badge-strip" aria-label="Why customers trust Y &amp; V">
      <ul class="wrap" role="list">
        <li><span class="badge-big">5.0</span>{STARS}<span>Google, {REVIEW_COUNT} reviews</span></li>
        <li>{picture("bark-2021", [], 0, 0, "Bark 2021 Certificate of Excellence", "56px", "badge-img")}<span>Bark Certificate of Excellence</span></li>
        <li><span class="badge-big">10+</span><span>years in the trade</span></li>
        <li><span class="badge-icon" aria-hidden="true">✉</span><span>A text the night before</span></li>
        <li><span class="badge-icon" aria-hidden="true">£</span><span>Pay by bank transfer</span></li>
      </ul>
    </section>

    <!-- ============ BLUE BAND ============ -->
    <section class="blue-band" aria-labelledby="band-title">
      <div class="wrap band-grid">
        <h2 id="band-title">Felixstowe’s window cleaner for over 10 years</h2>
        <ul role="list">
          <li>Regular rounds in Felixstowe, Woodbridge, Martlesham, Kesgrave and Colchester</li>
          <li>Every window cleaned with a water-fed pole and pure water</li>
          <li>Gutters in Ipswich too, and render cleaning up to an hour away</li>
        </ul>
      </div>
    </section>

    <!-- ============ SERVICE TILES ============ -->
    <nav class="tiles" aria-label="Our services">
      <ul role="list">{"".join(f'''
        <li><a href="{href}">{picture(img, [], 0, 0, alt, "(max-width: 700px) 100vw, 20vw")}<span class="tile-box"><span class="tile-title">{label}</span><span class="tile-text">{blurb}</span><span class="tile-more">Read more</span></span></a></li>''' for href, label, img, alt, blurb in TILES)}
      </ul>
    </nav>

    <section class="section section-tight postcode-band" aria-label="Check your postcode">
      <div class="wrap">
          <form class="check" data-check novalidate>
            <label class="check-label" for="c-postcode">Is your home in our area?</label>
            <div class="check-row">
              <input id="c-postcode" name="postcode" type="text" autocomplete="postal-code" autocapitalize="characters" placeholder="e.g. IP11 7AB" aria-describedby="c-result">
              <button class="btn btn-ink" type="submit">Check</button>
            </div>
            <p class="check-result" id="c-result" data-check-result aria-live="polite"></p>
          </form>
      </div>
    </section>
    <section class="section services" id="services" aria-labelledby="services-title">
      <div class="wrap">
        <div class="section-head">
          <h2 id="services-title">What we clean</h2>
          <p>Most customers start with their windows and add the rest when it needs doing. Tick anything you’d like priced and it goes straight onto your quote.</p>
        </div>
        <div class="key-panel">
          <ul class="key key-links" role="list">{keys}
          </ul>
        </div>
      </div>
    </section>
{pure("render", "Green or black render? It can look new again.",
      "Algae, black mould and lichen take hold on render all along the Suffolk and Essex coast. Carlos soft washes it off with low pressure and a biocide that kills the growth at the root, so the walls stay clean for years, not weeks.",
      [("No high pressure", "Soft washing won’t blow out silicone render, crack paint or force water behind the walls."),
       ("Kills it at the root", "The treatment keeps working after the visit, so the wall often looks better still a few weeks later."),
       ("Every type of render", "K-Rend, silicone, monocouche, acrylic, painted render and pebble dash.")],
      "job-render-before-after", "Render on a house gable before and after a soft wash, cleaned in two visits",
      btn=("render-cleaning.html", "Render cleaning"), photo_cls="pure-photo-natural")}
{reviews_section(f"Rated 5.0 by {REVIEW_COUNT} customers", "Homeowners, landlords and businesses in Felixstowe, Woodbridge and beyond. Every review is on Google.", next(r for r in REVIEWS if r[0] == "Joylie B."), [r for r in REVIEWS if r[0] != "Joylie B."][:9])}
{gallery()}
{steps()}
{areas_section()}
{faq_section(faqs)}
{quote_section("Home page", checked="windows")}  </main>
'''
    s += footer()
    write("index.html", s)

# ================================================================= SERVICE PAGES
def service_page(key, crumb, title, desc, h1, lede, inc, card, middle, faqs, rev_title, rev_tag, lead=None, figure=None, areas=None):
    sv = next(x for x in SERVICES if x[0] == key)
    page = sv[1]
    revs = pick(rev_tag, n=5) if rev_tag else pick(n=5)
    if len(revs) < 5: revs += [r for r in pick(n=10) if r not in revs][:5 - len(revs)]
    lead = lead or revs[0]
    rest = [r for r in revs if r != lead][:3]
    svc_schema = {"@context": "https://schema.org", "@type": "Service", "name": html.unescape(sv[3]), "serviceType": html.unescape(sv[3]), "url": BASE + page,
                  "description": desc, "provider": {"@id": BASE + "#business"}, "areaServed": areas or [{"@type": "City", "name": t[1]} for t in TOWNS]}
    s = head(page, title, desc, f"page-{key}", [crumbs_schema(html.unescape(crumb), page), svc_schema, faq_schema(faqs)])
    s += header(page)
    s += "\n  <main id=\"main\">\n"
    s += page_hero(crumb, h1, lede, figure=figure)
    s += proof()
    s += included(*inc, *card)
    s += middle
    s += reviews_section(rev_title, f"Every one of Y &amp; V’s {REVIEW_COUNT} Google reviews averages out at five stars.", lead, rest)
    s += gallery()
    s += steps()
    s += faq_section(faqs)
    s += quote_section(html.unescape(crumb) + " page", checked=key)
    s += "  </main>\n" + footer()
    write(page, s)

def services():
    service_page("windows", "Window cleaning",
      "Window Cleaning Felixstowe &amp; Woodbridge | Y &amp; V Window Cleaning",
      f"Regular and one-off window cleaning in Felixstowe, Woodbridge, Martlesham, Kesgrave and Colchester. Frames and sills every visit, a text the night before. 5.0 from {REVIEW_COUNT} reviews.",
      "Window cleaning in Felixstowe &amp; Woodbridge",
      f"A regular window cleaning service in {WIN_AREA}, or a one-off before a viewing, an inspection or a special occasion. Glass, frames and sills are cleaned every visit, and you get a text the night before.",
      ("What’s included", ["Glass cleaned streak free, inside the frame edges", "Frames and sills wiped every visit", "Doors and glass panels included", "All windows cleaned with a water-fed pole", "A text the night before, so you can leave the gate open", "Pay by bank transfer afterwards"]),
      ("Before a viewing or inspection?", "Short-notice cleans are often possible, especially in Felixstowe, Martlesham and Kesgrave. Call, text or WhatsApp and ask.", "Ask about a one-off clean"),
      pure("pure-water", "Pure water, no smears", "Every window, upstairs and down, is cleaned with a water-fed pole and purified water. With nothing left in the water to dry on the glass, windows dry clear without streaks or spots.",
           [("Safer than ladders", "Every window is done with the pole, so there are no ladders against your walls or in your flower beds."),
            ("Bay windows and balconies", "Bay windows and windows behind Juliet balconies are easy to reach with the pole."),
            ("Put right if needed", "If a window isn’t right, Carlos comes back and cleans it again.")],
           "job-pole-house", "Cleaning windows with a water-fed pole", photo_cls="pure-photo-tall"),
      FAQ_WINDOWS, "What customers say about their windows", "windows", lead=JOYLIE, figure=window_figure())

    service_page("commercial", "Commercial",
      "Commercial Window Cleaning Felixstowe &amp; Woodbridge | Y &amp; V",
      "Window cleaning for holiday lets, gyms, letting agents and local businesses in Felixstowe, Woodbridge, Martlesham, Kesgrave and Colchester. Regular schedules and invoices.",
      "Commercial window cleaning in Felixstowe &amp; Woodbridge",
      "Holiday lets, gyms, rental properties and business premises kept clean on a schedule that suits you, with an invoice after every visit.",
      ("Who we work for", ["Holiday lets, including a large luxury let", "Gyms and leisure premises", "Letting agents and landlords, before inspections", "Shops, offices and business units", "Heritage buildings, like the Woodbridge Tide Mill Museum", "Gutters, fascias and render on the same visit"]),
      ("Looking after several properties?", "Put every property on one round and get one point of contact, with cleans timed around tenancies and inspections.", "Ask about a schedule"),
      pure("schedule", "Set up for businesses", "Cleans are booked on a regular schedule or as a one-off, at a time that suits your opening hours or changeover days, and you get an invoice after each visit.",
           [("Heritage buildings too", "Carlos has cleaned the windows and cleared the gutters at the Woodbridge Tide Mill Museum."),
            ("Holiday lets", "Glass cleaned between guests, so every stay starts with a clear view."),
            ("Gutters and fascias as well", "Add gutter clearing, fascias or render cleaning to the same visit.")],
           "job-pole-townhouse", "Windows on a three-storey house cleaned with a water-fed pole", photo_cls="pure-photo-tall"),
      FAQ_COMM, "What business customers say", None,
      figure=hero_photo("job-flats", "Cleaning windows on a four-storey block of flats with a water-fed pole"))

    service_page("gutters", "Gutters &amp; fascias",
      "Gutter Cleaning Felixstowe, Woodbridge &amp; Ipswich | Fascias &amp; Soffits | Y &amp; V",
      "Gutter clearing, downpipe unblocking and fascia and soffit cleaning in Felixstowe, Woodbridge, Ipswich, Martlesham, Kesgrave and Colchester. Before and after photos on request.",
      "Gutter, fascia &amp; soffit cleaning in Felixstowe, Woodbridge &amp; Ipswich",
      "Blocked gutters overflow, cause damp and stain your walls. Carlos clears them out, unblocks the downpipes, then washes fascias, soffits and the outside of the gutters back to clean white.",
      ("What’s included", ["Gutters emptied of leaves, moss and silt", "Downpipes and outlets checked and unblocked", "Fascias and soffits washed", "Outside of the gutters cleaned back to white", "Before and after photos on request", "The mess cleared up afterwards"]),
      ("Autumn is the time to book", "Once the leaves are down, a clear keeps rainwater flowing through the winter instead of spilling down your walls.", "Book a gutter clear"),
      pure("signs", "Signs your gutters need clearing", "Most homes need a clear once a year. These are the signs it’s overdue.",
           [("Overflowing in the rain", "Water spilling over the edge instead of running to the downpipe."),
            ("Plants and moss", "Grass, weeds or moss growing out of the gutter."),
            ("Damp walls", "Stains, damp patches or green streaks on the walls below.")],
           "job-gutter-vac", "Clearing gutters from the ground with a gutter vac", photo_cls="pure-photo-tall"),
      FAQ_GUTTERS, "What customers say about their gutters", "gutters",
      figure=hero_photo("job-gutter-before-after", "A gutter full of leaves and moss before clearing, and the same gutter clean afterwards"),
      areas=[{"@type": "City", "name": t[1]} for t in TOWNS] + [{"@type": "City", "name": "Ipswich"}])

    service_page("conservatory", "Conservatories",
      "Conservatory Cleaning Felixstowe &amp; Woodbridge | Roof &amp; Glass | Y &amp; V",
      "Conservatory roof, glass and frame cleaning in Felixstowe, Woodbridge, Martlesham, Kesgrave and Colchester. Moss, algae and bird mess removed safely.",
      "Conservatory cleaning in Felixstowe &amp; Woodbridge",
      "A green or grubby conservatory roof lets in less light and spoils the view. Carlos cleans the roof, glass and frames, glass or polycarbonate, so it feels like a bright room again.",
      ("What’s included", ["Glass or polycarbonate roof cleaned", "Moss, algae and bird mess removed", "Roof gutters and finials cleaned", "All glass and uPVC frames washed", "Nobody walks on your roof", "Add your windows on the same visit"]),
      ("Under trees?", "Conservatories under trees go green fastest. A clean once or twice a year keeps on top of it.", "Get a conservatory price"),
      pure("light", "Let the light back in", "Algae and dirt on a conservatory roof filter the light and make the room feel dull. A proper clean lifts the whole space.",
           [("Gentle on roofs", "Soft brushes and pure water, so polycarbonate isn’t scratched or cracked."),
            ("Frames back to white", "uPVC frames and roof bars are cleaned, not just the glass."),
            ("One visit", "Combine it with your windows, gutters and fascias in a single visit.")],
           "job-van", "The Y &amp; V Window Cleaning van out on a job"),
      FAQ_CONS, "What customers say", None,
      figure=hero_photo("job-back-garden", "Glass doors and windows cleaned at the back of a family home"))

    service_page("render", "Render cleaning",
      "Render Cleaning Suffolk &amp; Essex | Felixstowe, Ipswich, Woodbridge | Soft Wash | Y &amp; V",
      "Render cleaning across Suffolk and north Essex, up to an hour from Felixstowe: Ipswich, Woodbridge, Stowmarket, Colchester and more. Soft washing removes algae, black mould and lichen.",
      "Render cleaning across Suffolk &amp; north Essex",
      "Green algae, black mould and lichen make render look tired fast, especially near the coast. Carlos soft washes it away with low pressure and a biocide that kills the growth at the root. Render cleaning covers up to an hour from Felixstowe: along the A14, up the A12 past Woodbridge and down the A12 into Essex.",
      ("What’s included", ["A look at your render to choose the right treatment", "Plants, windows and doors protected first", "Low-pressure soft wash, never a jet wash", "Biocide that kills algae, mould and lichen at the root", "A thorough rinse of windows, sills and paths", "Before and after photos"]),
      ("Selling or letting?", "Clean render is one of the quickest ways to lift kerb appeal before photos go online or a viewing.", "Get a render price"),
      pure("soft-wash", "Why render is soft washed, not jet washed",
           "A pressure washer can blow holes in silicone and acrylic render, crack paint and drive water in behind the surface, and it only rinses the growth off the top, so it grows back within months. Soft washing kills it instead.",
           [("K-Rend and silicone", "Thin-coat silicone and K-Rend are treated gently so the finish and colour stay intact."),
            ("Monocouche and painted render", "Coloured through-render and painted sand and cement render are cleaned without stripping."),
            ("Pebble dash", "Pebble dash and textured finishes are cleaned right into the surface.")],
           "job-van", "The Y &amp; V Window Cleaning van out on a job", sub="Signs your render needs cleaning",
           sub_ticks=["Green patches, especially on north-facing walls", "Black spots or streaks under sills and gutters", "Orange or grey lichen spreading across the wall", "Render that looks darker than when it was new"]),
      FAQ_RENDER, "What customers say", None,
      figure=hero_photo("job-render-before-after", "Render on a house gable before and after a soft wash, cleaned in two visits"),
      areas=[{"@type": "City", "name": t[1]} for t in TOWNS] + [{"@type": "City", "name": "Ipswich"}, {"@type": "AdministrativeArea", "name": "Suffolk"}, {"@type": "AdministrativeArea", "name": "Essex"}])

    service_page("solar", "Solar panels",
      "Solar Panel Cleaning Felixstowe &amp; Woodbridge | Y &amp; V Window Cleaning",
      "Solar panel cleaning in Felixstowe, Woodbridge, Martlesham, Kesgrave and Colchester. Pure water and soft brushes remove dirt, salt and bird mess safely.",
      "Solar panel cleaning in Felixstowe &amp; Woodbridge",
      "Dirt, salt film from the sea air and bird mess sit on your panels and cut the light reaching them. Carlos cleans them with pure water and a soft brush, with no detergents left behind.",
      ("What’s included", ["Panels cleaned with purified water", "Soft brush, no detergents or chemicals", "Bird mess and lichen removed", "Frames and edges cleaned", "Cleaned from the ground where possible", "Add your windows on the same visit"]),
      ("Near the coast?", "Panels in Felixstowe, Walton and the Trimleys pick up salt film faster, so they benefit from a clean more often.", "Get a solar panel price"),
      pure("pure-solar", "Clean panels, nothing left behind", "Purified water leaves nothing on the glass to dry into spots, so panels are left completely clear.",
           [("No chemicals", "Nothing that could harm the panel coating or void a warranty."),
            ("Gentle", "Soft brushes designed for solar glass."),
            ("Combined visits", "Clean the panels, windows and gutters in a single visit.")],
           "job-pole-townhouse", "A water-fed pole reaching the top of a three-storey house", photo_cls="pure-photo-tall"),
      FAQ_SOLAR, "What customers say", None,
      figure=hero_photo("job-pole-sky", "A carbon water-fed pole reaching up against a blue sky"))

# ================================================================= TOWN PAGES
def town_page(slug, name, district, intro, local, kind="windows"):
    if kind == "windows":
        page = f"window-cleaning-{slug}.html"
        title = f"Window Cleaner {name} | Gutters, Render &amp; Conservatories | Y &amp; V"
        desc = f"Window cleaning in {name} ({district}): windows, gutters, fascias, conservatories, render and solar panels. 5.0 from {REVIEW_COUNT} Google reviews. Free quotes from Carlos."
        h1 = f"Window cleaner in {name}"
        svc = SERVICES
        faqs = [(f"Do you cover all of {name}?", f"Yes. {name} ({district}) is on Carlos’s regular round."),
                (f"How much is window cleaning in {name}?", "It depends on the size of the house and how many windows there are. Text a photo or fill in the form and you’ll get a price, usually the same day.")] + FAQ_GENERAL[:2]
        stype = "Window cleaning"
    else:
        page = f"gutter-cleaning-{slug}.html"
        title = f"Gutter &amp; Render Cleaning {name} | Fascias &amp; Soffits | Y &amp; V"
        desc = f"Gutter clearing, fascia and soffit cleaning and render soft washing in {name} ({district}). 5.0 from {REVIEW_COUNT} Google reviews. Free quotes from Carlos."
        h1 = f"Gutter &amp; render cleaning in {name}"
        svc = [x for x in SERVICES if x[0] in ("gutters", "render")]
        faqs = [(f"Do you clean windows in {name}?", f"Not at the moment. Window cleaning rounds are in {WIN_AREA}. Gutters, fascias, soffits and render are covered in {name}."),
                (f"How much is gutter cleaning in {name}?", "It depends on the length of guttering and the height of the house. Text a photo or fill in the form and you’ll get a price, usually the same day.")] + [FAQ_RENDER[1], FAQ_GUTTERS[1]]
        stype = "Gutter cleaning"
    svc_schema = {"@context": "https://schema.org", "@type": "Service", "name": f"{stype} in {name}", "serviceType": stype,
                  "url": BASE + page, "provider": {"@id": BASE + "#business"}, "areaServed": {"@type": "Place", "name": name}}
    cards = "".join(f'''
          <li class="who-card">{icon(x[0], "who-icon")}<h3><a href="{x[1]}">{x[3]}</a></h3><p>{x[4]}</p></li>''' for x in svc)
    s = head(page, title, desc, "page-town", [crumbs_schema(f"{name}", page), svc_schema, faq_schema(faqs)])
    s += header()
    s += "\n  <main id=\"main\">\n"
    fig = None if kind == "windows" else hero_photo("job-gutter-vac", "Clearing gutters from the ground with a gutter vac")
    s += page_hero(name, h1, intro, figure=fig)
    s += proof()
    s += f'''    <section class="section who" id="services" aria-labelledby="who-title">
      <div class="wrap">
        <div class="section-head">
          <h2 id="who-title">What Carlos cleans in {name}</h2>
          <p>{local}</p>
        </div>
        <ul class="who-grid" role="list">{cards}
        </ul>
      </div>
    </section>
'''
    lead_name = {"ipswich": "Paul G.", "felixstowe": "F.O.G."}.get(slug, "Lily S.")
    lead = next(r for r in REVIEWS if r[0] == lead_name)
    s += reviews_section("What local customers say", f"Rated 5.0 from {REVIEW_COUNT} Google reviews.", lead, [r for r in pick(n=5) if r != lead][:3])
    s += steps()
    s += areas_section(f"{name} is one of the areas Carlos covers. These are the others.", "Other areas we cover", current=slug)
    s += faq_section(faqs)
    s += quote_section(f"{name} page", checked="windows" if kind == "windows" else "gutters", copy=f"Tell us about your home in {name} and what you’d like cleaned. Carlos will get back to you with a price, from photos or a quick visit. There’s no obligation.")
    s += "  </main>\n" + footer()
    write(page, s)

def towns():
    for slug, name, lat, lon, district, intro, local in TOWNS:
        town_page(slug, name, district, intro, local)
    town_page("ipswich", "Ipswich", IPSWICH[4],
        "Window cleaning rounds don’t run in Ipswich, but gutters, fascias, soffits and render are covered across the town, from Victorian terraces around Christchurch Park to the newer estates at Ravenswood.",
        "Blocked gutters cleared and downpipes unblocked, fascias and soffits washed back to white, and green or black render soft washed clean.", kind="gutters")

# ================================================================= REVIEWS
def reviews():
    counts = {t: sum(1 for r in REVIEWS if t in r[2].split()) for t in ("windows", "gutters", "fascias")}
    chips = f'<button type="button" class="filter-chip" data-filter="all" aria-pressed="true">All <span>{len(REVIEWS)}</span></button>'
    for t, l in (("windows", "Windows"), ("gutters", "Gutters"), ("fascias", "Fascias")):
        chips += f'<button type="button" class="filter-chip" data-filter="{t}" aria-pressed="false">{l} <span>{counts[t]}</span></button>'
    wall = "".join(review_li(r, card=True) for r in REVIEWS)
    title = f"Reviews | 5.0 from {REVIEW_COUNT} Google Reviews | Y &amp; V Window Cleaning"
    desc = f"Read what customers in Felixstowe, Woodbridge and beyond say about Y & V Window Cleaning. Rated 5.0 from {REVIEW_COUNT} Google reviews."
    s = head("reviews.html", title, desc, "page-reviews", [crumbs_schema("Reviews", "reviews.html")])
    s += header("reviews.html")
    s += f'''
  <main id="main">
    <section class="hero page-hero page-hero-simple" id="top" aria-labelledby="page-title">
      <div class="wrap reviews-hero">
        <div>
          <p class="crumbs"><a href="index.html">Home</a> <span aria-hidden="true">/</span> Reviews</p>
          <h1 id="page-title">Customer reviews</h1>
          <p class="lede">A selection of what customers around Felixstowe, Woodbridge and beyond have said on Google, word for word. You can read all {REVIEW_COUNT} on Google.</p>
          <div class="cover-actions" data-hero-actions>
            <a class="btn btn-ink btn-lg" href="#quote">Get a free quote</a>
            <a class="btn btn-line btn-lg" href="{GMAPS}" target="_blank" rel="noopener">See them on Google</a>
          </div>
        </div>
        <div class="rating-card" aria-label="Rated 5.0 out of 5 from {REVIEW_COUNT} Google reviews">
          <p class="rating-big">5.0</p>
          <p class="rating-stars">{STARS}</p>
          <p class="rating-count">from {REVIEW_COUNT} Google reviews</p>
          <p class="rating-note">Average rating on Google</p>
        </div>
      </div>
    </section>
    <section class="section reviews reviews-page" aria-labelledby="all-reviews-title">
      <div class="wrap">
        <div class="reviews-toolbar">
          <h2 id="all-reviews-title">What customers say</h2>
          <div class="filter-chips" role="group" aria-label="Show reviews about">{chips}</div>
        </div>
        <ul class="review-wall" role="list" data-review-wall>
{wall}        </ul>
      </div>
    </section>
{gallery()}
{quote_section("Reviews page", checked="windows")}  </main>
'''
    s += footer()
    write("reviews.html", s)

# ================================================================= FAQ
def faq_page():
    groups = [("windows", "Windows", FAQ_WINDOWS), ("gutters", "Gutters &amp; fascias", FAQ_GUTTERS), ("conservatories", "Conservatories", FAQ_CONS),
              ("render", "Render cleaning", FAQ_RENDER), ("solar", "Solar panels", FAQ_SOLAR), ("commercial", "Commercial", FAQ_COMM), ("booking", "Quotes and booking", FAQ_GENERAL)]
    seen, allq, body = set(), [], ""
    for gid, gname, fl in groups:
        items = ""
        for q, a in fl:
            if q in seen and gid != "booking": continue
            seen.add(q); allq.append((q, a))
            items += f'''
          <details>
            <summary>{q}</summary>
            <p>{a}</p>
          </details>'''
        body += f'''
        <div class="faq-group" id="{gid}">
          <h2>{gname}</h2>
          <div class="faq-list">{items}
          </div>
        </div>'''
    uniq = list(dict(allq).items())
    jump = "".join(f'<li><a href="#{g}">{n}</a></li>' for g, n, _ in groups)
    s = head("faq.html", "Questions &amp; Answers | Y &amp; V Window Cleaning", "Answers about window, gutter, conservatory, render and solar panel cleaning around Felixstowe and Woodbridge, plus how booking and payment work.", "page-faq", [crumbs_schema("FAQs", "faq.html"), faq_schema(uniq)])
    s += header()
    s += f'''
  <main id="main">
    <section class="hero page-hero page-hero-simple" id="top" aria-labelledby="page-title">
      <div class="wrap">
        <p class="crumbs"><a href="index.html">Home</a> <span aria-hidden="true">/</span> FAQs</p>
        <h1 id="page-title">Questions and answers</h1>
        <p class="lede">Everything people usually ask about windows, gutters, conservatories, render, solar panels and booking. Can’t see yours? Call or text {PHONE}.</p>
        <ul class="faq-jump" role="list" data-hero-actions>{jump}</ul>
      </div>
    </section>
    <section class="section faq faq-page" aria-label="Questions and answers">
      <div class="wrap faq-groups">{body}
      </div>
    </section>
{quote_section("FAQ page", checked="windows")}  </main>
'''
    s += footer()
    write("faq.html", s)

# ================================================================= CONTACT, 404, PRIVACY
def simple_hero(crumb, h1, lede, actions):
    c = f'<p class="crumbs"><a href="index.html">Home</a> <span aria-hidden="true">/</span> {crumb}</p>\n        ' if crumb else ""
    return f'''    <section class="hero page-hero page-hero-simple" id="top" aria-labelledby="page-title">
      <div class="wrap">
        {c}<h1 id="page-title">{h1}</h1>
        <p class="lede">{lede}</p>
        <div class="cover-actions" data-hero-actions>
          {actions}
        </div>
      </div>
    </section>
'''

def contact():
    s = head("contact.html", "Contact &amp; Free Quote | Y &amp; V Window Cleaning", f"Get a free window, gutter, conservatory or render cleaning quote in Felixstowe, Woodbridge, Martlesham, Kesgrave or Colchester. Call or text {PHONE}.", "page-contact", [crumbs_schema("Contact", "contact.html")])
    s += header("contact.html")
    s += "\n  <main id=\"main\">\n" + simple_hero("Contact", "Get a free quote",
        f'Tell us a little about your home or building and Carlos will get back to you with a price. Prefer to talk? Call or text <a href="tel:{TEL}">{PHONE}</a>, which is how Carlos keeps in touch with customers. WhatsApp is fine for a first message too.',
        f'<a class="btn btn-ink btn-lg" href="tel:{TEL}">Call or text {PHONE}</a>\n          <a class="btn btn-line btn-lg" href="{WA}" target="_blank" rel="noopener">WhatsApp Carlos</a>')
    s += quote_section("Contact page", checked="windows", title="Send us the details", copy="Tick what you need and tell us about the property. Carlos can quote from photos or pop round to have a look, with no obligation.")
    s += "  </main>\n" + footer()
    write("contact.html", s)

def notfound():
    s = head("404.html", "Page not found | Y &amp; V Window Cleaning", "That page couldn’t be found.", "page-404", robots="noindex")
    s += header()
    s += "\n  <main id=\"main\">\n" + simple_hero(None, "We couldn’t find that page", f"It may have moved. Head back to the home page, ask for a quote, or call or text Carlos on {PHONE}.",
        '<a class="btn btn-ink btn-lg" href="index.html">Go to the home page</a>\n          <a class="btn btn-line btn-lg" href="contact.html">Get a free quote</a>')
    s += quote_section("404 page") + "  </main>\n" + footer()
    s = s.replace('href="index.html"', 'href="/yvwindowcleaning/index.html"')  # 404 can be served from any path
    for d in ('css/', 'js/', 'images/', 'assets/', 'favicon.ico', 'contact.html', 'privacy.html', 'reviews.html', 'faq.html'):
        s = s.replace(f'="{d}', f'="/yvwindowcleaning/{d}')
    write("404.html", s)

def privacy():
    s = head("privacy.html", "Privacy &amp; Cookies | Y &amp; V Window Cleaning", "How Y & V Window Cleaning uses the details you send through the website.", "page-privacy")
    s += header()
    s += f'''
<main class="legal" id="main">
  <div class="wrap legal-inner">

    <h1>Privacy &amp; cookies</h1>
    <p class="updated">Last updated {TODAY}</p>

    <div class="legal-summary">
      <p><strong>The short version.</strong> We do not use tracking cookies and we do not sell or share your details with anyone for marketing. If you ask for a quote we use what you tell us to give you that quote and to do the work. That is it.</p>
    </div>

    <h2>Who we are</h2>
    <p>{esc(NAME)} cleans windows, gutters, fascias, conservatories, render and solar panels for homes and businesses around Felixstowe, Woodbridge, Martlesham, Kesgrave and Colchester, with gutters in Ipswich and render cleaning further afield. We are based in Felixstowe. We are responsible for the information described on this page.</p>
    <p>You can reach us at <a href="mailto:{EMAIL}">{EMAIL}</a> or on <a href="tel:{TEL}">{PHONE}</a>.</p>

    <h2>When you ask for a quote</h2>
    <p>The quote form asks for your name, email address and a message. It may also ask for your phone number, your address and postcode, your business name, the type of property and how often you would like the work done.</p>
    <p>We use those details to work out a price, to contact you about it, and to carry out the work if you go ahead. Without them we cannot quote or turn up at the right address.</p>
    <p>We keep enquiries for two years, so that we can look back at what we quoted if you come back to us later. If you would rather we deleted yours sooner, just ask.</p>

    <h2>When you simply visit</h2>
    <p>We count visits so we know whether the website is doing its job: how many people came, which pages they read, and whether they found us through Google, a link or an advert.</p>
    <p>We do this without cookies and without following you around the internet. Each day our server turns your network address and browser into a scrambled code that cannot be turned back into you, and that code changes every night. We never store your network address itself.</p>
    <p>Alongside that we record which page was viewed, roughly how long for, whether you tapped the call, WhatsApp or email buttons, your rough device type and browser, and the country your connection appears to be in. Visit records are kept for 26 months.</p>

    <h2>Cookies</h2>
    <p>This website sets no tracking cookies and no advertising cookies, so there is nothing here you need to agree to. If we ever add something optional, such as measuring an advert, a banner will appear first and nothing optional will load unless you say yes.</p>

    <h2>Who else is involved</h2>
    <p>A few trusted companies handle this information for us, and only on our instructions:</p>
    <ul>
      <li>GitHub Pages serves the website itself.</li>
      <li>n8n passes your enquiry from the form to us and keeps a copy so none are lost.</li>
      <li>Google delivers the email we receive.</li>
      <li>Supabase stores the visit counts, on servers in Ireland.</li>
      <li>WhatsApp, if you choose to message us there.</li>
    </ul>
    <p>We do not sell your details, and we do not pass them to anyone else for their own marketing.</p>

    <h2>What you can ask for</h2>
    <p>Under UK data protection law you can ask us for a copy of what we hold about you, ask us to correct it, or ask us to delete it. You can also object to how we are using it. Email <a href="mailto:{EMAIL}">{EMAIL}</a> and we will sort it out, normally within a month and at no cost.</p>
    <p>If you are not happy with how we have handled things you can complain to the Information Commissioner's Office at <a href="https://ico.org.uk" target="_blank" rel="noopener">ico.org.uk</a> or on 0303 123 1113.</p>

    <h2>Changes</h2>
    <p>If we change how any of this works we will update this page and change the date at the top.</p>

    <p><a href="index.html">&larr; Back to the website</a></p>
  </div>
</main>
'''
    s += footer()
    write("privacy.html", s)

def extras():
    pages = ["", "window-cleaning.html", "commercial-window-cleaning.html", "gutter-cleaning.html", "conservatory-cleaning.html", "render-cleaning.html",
             "solar-panels.html", "reviews.html", "faq.html", "contact.html", "privacy.html", "gutter-cleaning-ipswich.html"] + [f"window-cleaning-{t[0]}.html" for t in TOWNS]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for p in pages: sm += f"  <url><loc>{BASE}{p}</loc><lastmod>2026-12-18</lastmod></url>\n"
    write("sitemap.xml", sm + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /mockup/\n\nSitemap: {BASE}sitemap.xml\n")
    write(".nojekyll", "")

home(); services(); towns(); reviews(); faq_page(); contact(); notfound(); privacy(); extras()

# ================================================================= /mockup/ preview
# The proposed homepage (and cleaned-up render photo) under /mockup/, hidden from search
# and unlinked, so Jake and Carlos can look at it on the real address before it goes live.
import build as _b
os.makedirs(os.path.join(OUT, "mockup"), exist_ok=True)
_real_write = _b.write
AUTUMN_CARD = """<aside class="season-card">
          <h3>Autumn is the time to book</h3>
          <p>Once the leaves are down, a clear keeps rainwater flowing through the winter instead of spilling down your walls.</p>"""
SEASON_CARD = """<aside class="season-card" data-season data-winter-h="Winter is the time to book" data-winter-p="With the leaves down, a clear now keeps rainwater flowing through the wet months instead of spilling down your walls.">
          <h3 data-season-h>Book a clear once a year</h3>
          <p data-season-p>Most homes need their gutters cleared once a year, and twice if they sit under trees. Book any time and Carlos will fit you in on his next visit to your area.</p>"""
def _mock_write(name, content):
    if name.endswith(".xml") or name.endswith(".txt") or name.startswith(".") or name == "404.html": return
    c = content.replace('<script src="js/analytics.js', '<script data-off src="js/analytics.js')
    c = re.sub(r'<script data-off src="js/analytics.js[^>]*></script>\n?', '', c)
    c = c.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n  <meta name="robots" content="noindex, nofollow">', 1)
    c = re.sub(r'(?<=[\s",(])(css|js|images|assets)/', r'../\1/', c)
    c = c.replace('="favicon.ico"', '="../favicon.ico"')
    # Seasonal gutter card: an all-year line by default, swapped to winter wording by js/main.js (Nov to Jan).
    c = c.replace(AUTUMN_CARD, SEASON_CARD)
    c = c.replace("ideally after the autumn leaves are down", "ideally once the leaves have dropped")
    _real_write(os.path.join("mockup", name), c)
_b.write = _mock_write
MOCK["on"] = True
globals()["write"] = _mock_write
home_mockup(); services(); towns(); reviews(); faq_page(); contact(); privacy()
_b.write = _real_write

print("built", len([f for f in os.listdir(OUT) if f.endswith(".html")]), "pages")
