#!/usr/bin/env python3
"""Writes every page of the Y & V site. Usage: python3 -I pages.py OUTPUT_DIR"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import *

AREA_LINE = "Felixstowe, Ipswich, Woodbridge, Kesgrave, the villages in between and Colchester"

# ================================================================= FAQs
FAQ_GENERAL = [
 ("Do you need to be home?", "No. As long as Yeray can get to the windows, and through a side gate if there is one, you don’t need to be in. You get a text the night before so you can leave the gate unlocked."),
 ("How do I pay?", "By bank transfer after the clean, so there’s no need to have cash ready."),
 ("How often should windows be cleaned?", "Most homes go for every four or eight weeks. Homes near the coast in Felixstowe and the Trimleys often prefer four, because salt spray builds up faster."),
 ("Do you give prices over the phone?", "Usually, yes. Send a photo or describe the house and Yeray can often give you a price straight away. Bigger or unusual jobs get a quick visit first, free of charge."),
]
FAQ_WINDOWS = [
 ("Do you clean the frames and sills too?", "Yes. Frames and sills are wiped on every visit, not just the glass."),
 ("What if I’m not happy with the clean?", "Tell Yeray and he’ll come back and put it right. Customers mention this in their reviews."),
] + FAQ_GENERAL[:3]
FAQ_GUTTERS = [
 ("How often should gutters be cleared?", "At least once a year for most homes, ideally after the autumn leaves are down. Homes near trees may need it twice."),
 ("Can you clear a blocked downpipe?", "Yes. Blocked downpipes and gutter outlets are cleared as part of the job."),
 ("Do you clean fascias and soffits too?", "Yes. Fascias, soffits and the outside of the gutters can be washed at the same visit, so the whole roofline looks clean."),
 ("Can I see the results?", "Yes. Ask for before and after photos and Yeray will send them over."),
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
 ("Do you clean shops and offices?", "Yes. Shop fronts, offices, schools, churches, holiday lets and rental properties, on a regular schedule or as a one-off."),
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
    title = "Window Cleaner Felixstowe &amp; Ipswich | Y &amp; V Window Cleaning"
    desc = f"Window, gutter, fascia, conservatory and render cleaning in Felixstowe, Ipswich, Woodbridge, Kesgrave and Colchester. 5.0 from {REVIEW_COUNT} Google reviews. Free quotes."
    s = head("index.html", title, desc, "page-index", [business_schema(), faq_schema(faqs)])
    s += header()
    s += f'''
  <main id="main">
    <!-- ============ HERO ============ -->
    <section class="hero" id="top" aria-labelledby="hero-title">
      <div class="wrap hero-grid">
        <div class="cover">
          <p class="eyebrow">Window cleaning in Felixstowe, Ipswich &amp; Woodbridge</p>
          <h1 id="hero-title">Sparkling windows, without the hassle.</h1>
          <p class="lede">Yeray cleans windows, gutters, fascias, conservatories and render for homes and businesses across {AREA_LINE}. You get a text the night before, and you pay by bank transfer.</p>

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

          <p class="cover-places">Felixstowe · Ipswich · Woodbridge · Kesgrave · Martlesham · the Trimleys and the surrounding villages</p>
        </div>

        <figure class="hero-window hero-photo" data-window>
          <div class="window-stage">
            {hero_photo()}
            <canvas class="window-grime" data-grime aria-hidden="true"></canvas>
            <canvas class="window-water" data-water aria-hidden="true"></canvas>
            <svg class="window-frame" viewBox="0 0 400 500" preserveAspectRatio="none" aria-hidden="true">
              <defs>
                <linearGradient id="gleam" x1="0" y1="0" x2="1" y2="1">
                  <stop offset="0" stop-color="#fff" stop-opacity="0"/>
                  <stop offset=".45" stop-color="#fff" stop-opacity="0"/>
                  <stop offset=".5" stop-color="#fff" stop-opacity=".55"/>
                  <stop offset=".55" stop-color="#fff" stop-opacity="0"/>
                  <stop offset="1" stop-color="#fff" stop-opacity="0"/>
                </linearGradient>
                <linearGradient id="reflection" x1="0" y1="0" x2="1" y2="1">
                  <stop offset="0" stop-color="#fff" stop-opacity=".16"/>
                  <stop offset=".35" stop-color="#fff" stop-opacity="0"/>
                  <stop offset=".62" stop-color="#fff" stop-opacity="0"/>
                  <stop offset=".7" stop-color="#fff" stop-opacity=".08"/>
                  <stop offset=".78" stop-color="#fff" stop-opacity="0"/>
                </linearGradient>
              </defs>
              <rect x="0" y="0" width="400" height="500" fill="url(#reflection)"/>
              <rect class="gleam" data-gleam x="-400" y="-250" width="1200" height="1000" fill="url(#gleam)"/>
              <g class="squeegee" data-squeegee opacity="0">
                <g data-squeegee-flip>
                  <rect x="-62" y="-7" width="54" height="14" rx="7" fill="#0A78BD"/>
                  <rect x="-66" y="-5" width="8" height="10" rx="3" fill="#0E2A47"/>
                  <rect x="-10" y="-46" width="10" height="92" rx="2" fill="#C7D2DD"/>
                  <rect x="0" y="-46" width="4" height="92" rx="1.5" fill="#0E2A47"/>
                </g>
              </g>
            </svg>
          </div>

          <figcaption class="window-caption" data-window-caption aria-live="polite">
            <span data-caption-text>Run your cursor over the glass to clean it.</span>
            <button type="button" class="link-button" data-finish hidden>let Yeray do it</button>
            <span class="window-reset">
              <button type="button" class="btn btn-line btn-sm" data-dirty hidden>Make it dirty again</button>
            </span>
          </figcaption>
        </figure>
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
      "Algae, black mould and lichen take hold on render all along the Suffolk coast. Yeray soft washes it off with low pressure and a biocide that kills the growth at the root, so the walls stay clean for years, not weeks.",
      [("No high pressure", "Soft washing won’t blow out silicone render, crack paint or force water behind the walls."),
       ("Kills it at the root", "The treatment keeps working after the visit, so the wall often looks better still a few weeks later."),
       ("Every type of render", "K-Rend, silicone, monocouche, acrylic, painted render and pebble dash.")],
      "job-render-before-after", "Render on a house gable before and after a soft wash, cleaned in two visits",
      btn=("render-cleaning.html", "Render cleaning"), photo_cls="pure-photo-natural")}
{reviews_section(f"Rated 5.0 by {REVIEW_COUNT} customers", "Homeowners, landlords and businesses across Ipswich, Felixstowe and Woodbridge. Every review is on Google.", next(r for r in REVIEWS if r[0] == "Lily S."), pick(n=3))}
{gallery()}
{steps()}
{areas_section()}
{faq_section(faqs)}
{quote_section("Home page", checked="windows")}  </main>
'''
    s += footer()
    write("index.html", s)

# ================================================================= SERVICE PAGES
def service_page(key, crumb, title, desc, h1, lede, inc, card, middle, faqs, rev_title, rev_tag, lead=None):
    sv = next(x for x in SERVICES if x[0] == key)
    page = sv[1]
    revs = pick(rev_tag, n=5) if rev_tag else pick(n=5)
    if len(revs) < 5: revs += [r for r in pick(n=10) if r not in revs][:5 - len(revs)]
    lead = lead or revs[0]
    rest = [r for r in revs if r != lead][:3]
    svc_schema = {"@context": "https://schema.org", "@type": "Service", "name": html.unescape(sv[3]), "serviceType": html.unescape(sv[3]), "url": BASE + page,
                  "description": desc, "provider": {"@id": BASE + "#business"}, "areaServed": [{"@type": "City", "name": t[1]} for t in TOWNS] + [{"@type": "City", "name": "Colchester"}]}
    s = head(page, title, desc, f"page-{key}", [crumbs_schema(html.unescape(crumb), page), svc_schema, faq_schema(faqs)])
    s += header(page)
    s += "\n  <main id=\"main\">\n"
    s += page_hero(crumb, h1, lede)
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
      "Window Cleaning Felixstowe, Ipswich &amp; Woodbridge | Y &amp; V",
      f"Regular and one-off window cleaning in Felixstowe, Ipswich, Woodbridge and Kesgrave. Frames and sills every visit, text the night before. 5.0 from {REVIEW_COUNT} reviews.",
      "Window cleaning in Felixstowe, Ipswich &amp; Woodbridge",
      "A regular round every four or eight weeks, or a one-off before a viewing, an inspection or a special occasion. Glass, frames and sills are cleaned every visit, and you get a text the night before.",
      ("What’s included", ["Glass cleaned streak free, inside the frame edges", "Frames and sills wiped every visit", "Doors and glass panels included", "Upstairs windows from the ground with a water-fed pole", "A text the night before, so you can leave the gate open", "Pay by bank transfer afterwards"]),
      ("Before a viewing or inspection?", "Short-notice cleans are often possible, especially around Martlesham, Kesgrave and Ipswich. Call or WhatsApp and ask.", "Ask about a one-off clean"),
      pure("pure-water", "Pure water, no smears", "Upstairs windows are cleaned from the ground with a water-fed pole and purified water. With nothing left in the water to dry on the glass, windows dry clear without streaks or spots.",
           [("Safer than ladders", "No ladders against your walls or in your flower beds for most homes."),
            ("Bay windows and balconies", "Bay windows and windows behind Juliet balconies are reached easily from the ground."),
            ("Put right if needed", "If a window isn’t right, Yeray comes back and cleans it again.")],
           "job-pole-house", "Cleaning upstairs windows from the ground with a water-fed pole", photo_cls="pure-photo-tall"),
      FAQ_WINDOWS, "What customers say about their windows", "windows", lead=SIMON)

    service_page("commercial", "Commercial",
      "Commercial Window Cleaning Ipswich &amp; Felixstowe | Y &amp; V",
      "Window cleaning for shops, offices, schools, holiday lets and rental properties in Ipswich, Felixstowe and Woodbridge. Regular schedules and invoices.",
      "Commercial window cleaning in Ipswich, Felixstowe &amp; Woodbridge",
      "Shop fronts, offices, schools, churches, holiday lets and rental portfolios kept clean on a schedule that suits you, with an invoice after every visit.",
      ("Who we work for", ["Shops and shop fronts", "Offices and business units", "Schools, churches and community buildings", "Holiday lets and Airbnbs between guests", "Landlords and letting agents, before inspections", "Museums and heritage buildings"]),
      ("Looking after several properties?", "Put every property on one round and get one point of contact, with cleans timed around tenancies and inspections.", "Ask about a schedule"),
      pure("schedule", "Set up for businesses", "Cleans are booked weekly, every four weeks, every eight weeks or one-off, at a time that suits your opening hours, and you get an invoice after each visit.",
           [("Heritage buildings too", "Yeray has cleaned the windows and cleared the gutters at the Woodbridge Tide Mill Museum."),
            ("Before inspections", "Landlords and agents can have homes cleaned just before an inspection or a new tenancy."),
            ("Gutters and fascias as well", "Add gutter clearing, fascias or render cleaning to the same visit.")],
           "job-flats", "Cleaning the windows on a four-storey block of flats with a water-fed pole", photo_cls="pure-photo-tall"),
      FAQ_COMM, "What business customers say", None)

    service_page("gutters", "Gutters &amp; fascias",
      "Gutter Cleaning Felixstowe &amp; Ipswich | Fascias &amp; Soffits | Y &amp; V",
      "Gutter clearing, downpipe unblocking and fascia and soffit cleaning in Felixstowe, Ipswich, Woodbridge and Kesgrave. Before and after photos on request.",
      "Gutter, fascia &amp; soffit cleaning in Felixstowe, Ipswich &amp; Woodbridge",
      "Blocked gutters overflow, cause damp and stain your walls. Yeray clears them out, unblocks the downpipes, then washes fascias, soffits and the outside of the gutters back to clean white.",
      ("What’s included", ["Gutters emptied of leaves, moss and silt", "Downpipes and outlets checked and unblocked", "Fascias and soffits washed", "Outside of the gutters cleaned back to white", "Before and after photos on request", "The mess cleared up afterwards"]),
      ("Autumn is the time to book", "Once the leaves are down, a clear keeps rainwater flowing through the winter instead of spilling down your walls.", "Book a gutter clear"),
      pure("signs", "Signs your gutters need clearing", "Most homes need a clear once a year. These are the signs it’s overdue.",
           [("Overflowing in the rain", "Water spilling over the edge instead of running to the downpipe."),
            ("Plants and moss", "Grass, weeds or moss growing out of the gutter."),
            ("Damp walls", "Stains, damp patches or green streaks on the walls below.")],
           "job-gutter-before-after", "A gutter full of leaves and moss before clearing, and the same gutter clean afterwards", photo_cls="pure-photo-natural"),
      FAQ_GUTTERS, "What customers say about their gutters", "gutters")

    service_page("conservatory", "Conservatories",
      "Conservatory Cleaning Ipswich &amp; Felixstowe | Roof &amp; Glass | Y &amp; V",
      "Conservatory roof, glass and frame cleaning in Ipswich, Felixstowe, Woodbridge and Kesgrave. Moss, algae and bird mess removed safely.",
      "Conservatory cleaning in Ipswich, Felixstowe &amp; Woodbridge",
      "A green or grubby conservatory roof lets in less light and spoils the view. Yeray cleans the roof, glass and frames, glass or polycarbonate, so it feels like a bright room again.",
      ("What’s included", ["Glass or polycarbonate roof cleaned", "Moss, algae and bird mess removed", "Roof gutters and finials cleaned", "All glass and uPVC frames washed", "Nobody walks on your roof", "Add your windows on the same visit"]),
      ("Under trees?", "Conservatories under trees go green fastest. A clean once or twice a year keeps on top of it.", "Get a conservatory price"),
      pure("light", "Let the light back in", "Algae and dirt on a conservatory roof filter the light and make the room feel dull. A proper clean lifts the whole space.",
           [("Gentle on roofs", "Soft brushes and pure water, so polycarbonate isn’t scratched or cracked."),
            ("Frames back to white", "uPVC frames and roof bars are cleaned, not just the glass."),
            ("One visit", "Combine it with your windows, gutters and fascias in a single visit.")],
           "job-back-garden", "Windows and patio doors cleaned at the back of a family home"),
      FAQ_CONS, "What customers say", None)

    service_page("render", "Render cleaning",
      "Render Cleaning Felixstowe, Ipswich &amp; Woodbridge | Soft Wash | Y &amp; V",
      "Render cleaning in Felixstowe, Ipswich, Woodbridge and Kesgrave. Soft washing removes algae, black mould and lichen from K-Rend, silicone, monocouche and painted render.",
      "Render cleaning in Felixstowe, Ipswich &amp; Woodbridge",
      "Green algae, black mould and lichen make render look tired fast, especially near the coast. Yeray soft washes it away with low pressure and a biocide that kills the growth at the root, so your walls look new again and stay that way.",
      ("What’s included", ["A look at your render to choose the right treatment", "Plants, windows and doors protected first", "Low-pressure soft wash, never a jet wash", "Biocide that kills algae, mould and lichen at the root", "A thorough rinse of windows, sills and paths", "Before and after photos"]),
      ("Selling or letting?", "Clean render is one of the quickest ways to lift kerb appeal before photos go online or a viewing.", "Get a render price"),
      pure("soft-wash", "Why render is soft washed, not jet washed",
           "A pressure washer can blow holes in silicone and acrylic render, crack paint and drive water in behind the surface, and it only rinses the growth off the top, so it grows back within months. Soft washing kills it instead.",
           [("K-Rend and silicone", "Thin-coat silicone and K-Rend are treated gently so the finish and colour stay intact."),
            ("Monocouche and painted render", "Coloured through-render and painted sand and cement render are cleaned without stripping."),
            ("Pebble dash", "Pebble dash and textured finishes are cleaned right into the surface.")],
           "job-render-before-after", "Render on a house gable before and after a soft wash, cleaned in two visits", photo_cls="pure-photo-natural", sub="Signs your render needs cleaning",
           sub_ticks=["Green patches, especially on north-facing walls", "Black spots or streaks under sills and gutters", "Orange or grey lichen spreading across the wall", "Render that looks darker than when it was new"]),
      FAQ_RENDER, "What customers say", None)

    service_page("solar", "Solar panels",
      "Solar Panel Cleaning Ipswich &amp; Felixstowe | Y &amp; V Window Cleaning",
      "Solar panel cleaning in Ipswich, Felixstowe, Woodbridge and Kesgrave. Pure water and soft brushes remove dirt, salt and bird mess safely.",
      "Solar panel cleaning in Ipswich, Felixstowe &amp; Woodbridge",
      "Dirt, salt film from the sea air and bird mess sit on your panels and cut the light reaching them. Yeray cleans them with pure water and a soft brush, with no detergents left behind.",
      ("What’s included", ["Panels cleaned with purified water", "Soft brush, no detergents or chemicals", "Bird mess and lichen removed", "Frames and edges cleaned", "Cleaned from the ground where possible", "Add your windows on the same visit"]),
      ("Near the coast?", "Panels in Felixstowe, Walton and the Trimleys pick up salt film faster, so they benefit from a clean more often.", "Get a solar panel price"),
      pure("pure-solar", "Clean panels, nothing left behind", "Purified water leaves nothing on the glass to dry into spots, so panels are left completely clear.",
           [("No chemicals", "Nothing that could harm the panel coating or void a warranty."),
            ("Gentle", "Soft brushes designed for solar glass."),
            ("Combined visits", "Clean the panels, windows and gutters in a single visit.")],
           "job-pole-sky", "A carbon water-fed pole extended up against a blue sky", photo_cls="pure-photo-natural"),
      FAQ_SOLAR, "What customers say", None)

# ================================================================= TOWN PAGES
def towns():
    for slug, name, lat, lon, district, intro, local in TOWNS:
        page = f"window-cleaning-{slug}.html"
        title = f"Window Cleaner {name} | Gutters, Render &amp; Conservatories | Y &amp; V"
        desc = f"Window cleaning in {name} ({district}): windows, gutters, fascias, conservatories, render and solar panels. 5.0 from {REVIEW_COUNT} Google reviews. Free quotes from Yeray."
        svc_schema = {"@context": "https://schema.org", "@type": "Service", "name": f"Window cleaning in {name}", "serviceType": "Window cleaning",
                      "url": BASE + page, "provider": {"@id": BASE + "#business"}, "areaServed": {"@type": "Place", "name": name}}
        faqs = [(f"Do you cover all of {name}?", f"Yes. Yeray covers all of {name} ({district}) and the surrounding area from his base at Martlesham Heath."),
                (f"How much is window cleaning in {name}?", "It depends on the size of the house and how many windows there are. Send a photo or fill in the form and you’ll get a price, usually the same day.")] + FAQ_GENERAL[:2]
        cards = "".join(f'''
          <li class="who-card">{icon(s[0], "who-icon")}<h3><a href="{s[1]}">{s[3]}</a></h3><p>{s[4]}</p></li>''' for s in SERVICES)
        s = head(page, title, desc, "page-town", [crumbs_schema(f"{name}", page), svc_schema, faq_schema(faqs)])
        s += header()
        s += "\n  <main id=\"main\">\n"
        s += page_hero(name, f"Window cleaner in {name}", intro)
        s += proof()
        s += f'''    <section class="section who" id="services" aria-labelledby="who-title">
      <div class="wrap">
        <div class="section-head">
          <h2 id="who-title">What Yeray cleans in {name}</h2>
          <p>{local}</p>
        </div>
        <ul class="who-grid" role="list">{cards}
        </ul>
      </div>
    </section>
'''
        lead = next(r for r in REVIEWS if r[0] == "Lily S.") if slug not in ("ipswich", "felixstowe") else next(r for r in REVIEWS if r[0] == ("Laura H." if slug == "ipswich" else "F.O.G."))
        s += reviews_section("What local customers say", f"Rated 5.0 from {REVIEW_COUNT} Google reviews across Ipswich, Felixstowe and Woodbridge.", lead, [r for r in pick(n=5) if r != lead][:3])
        s += steps()
        s += areas_section(f"{name} is one of the areas Yeray covers from Martlesham Heath. These are the others.", "Other areas we cover", current=slug)
        s += faq_section(faqs)
        s += quote_section(f"{name} page", checked="windows", copy=f"Tell us about your home in {name} and what you’d like cleaned. Yeray will get back to you with a price, from photos or a quick visit. There’s no obligation.")
        s += "  </main>\n" + footer()
        write(page, s)

# ================================================================= REVIEWS
def reviews():
    counts = {t: sum(1 for r in REVIEWS if t in r[2].split()) for t in ("windows", "gutters", "fascias")}
    chips = f'<button type="button" class="filter-chip" data-filter="all" aria-pressed="true">All <span>{len(REVIEWS)}</span></button>'
    for t, l in (("windows", "Windows"), ("gutters", "Gutters"), ("fascias", "Fascias")):
        chips += f'<button type="button" class="filter-chip" data-filter="{t}" aria-pressed="false">{l} <span>{counts[t]}</span></button>'
    wall = "".join(review_li(r, card=True) for r in REVIEWS)
    title = f"Reviews | 5.0 from {REVIEW_COUNT} Google Reviews | Y &amp; V Window Cleaning"
    desc = f"Read what customers in Ipswich, Felixstowe and Woodbridge say about Y & V Window Cleaning. Rated 5.0 from {REVIEW_COUNT} Google reviews."
    s = head("reviews.html", title, desc, "page-reviews", [crumbs_schema("Reviews", "reviews.html")])
    s += header("reviews.html")
    s += f'''
  <main id="main">
    <section class="hero page-hero page-hero-simple" id="top" aria-labelledby="page-title">
      <div class="wrap reviews-hero">
        <div>
          <p class="crumbs"><a href="index.html">Home</a> <span aria-hidden="true">/</span> Reviews</p>
          <h1 id="page-title">Customer reviews</h1>
          <p class="lede">A selection of what customers around Ipswich, Felixstowe and Woodbridge have said on Google, word for word. You can read all {REVIEW_COUNT} on Google.</p>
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
    s = head("faq.html", "Questions &amp; Answers | Y &amp; V Window Cleaning", "Answers about window, gutter, conservatory, render and solar panel cleaning around Ipswich, Felixstowe and Woodbridge, plus how booking and payment work.", "page-faq", [crumbs_schema("FAQs", "faq.html"), faq_schema(uniq)])
    s += header()
    s += f'''
  <main id="main">
    <section class="hero page-hero page-hero-simple" id="top" aria-labelledby="page-title">
      <div class="wrap">
        <p class="crumbs"><a href="index.html">Home</a> <span aria-hidden="true">/</span> FAQs</p>
        <h1 id="page-title">Questions and answers</h1>
        <p class="lede">Everything people usually ask about windows, gutters, conservatories, render, solar panels and booking. Can’t see yours? Call {PHONE}.</p>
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
    s = head("contact.html", "Contact &amp; Free Quote | Y &amp; V Window Cleaning", f"Get a free window, gutter, conservatory or render cleaning quote in Ipswich, Felixstowe or Woodbridge. Call or WhatsApp {PHONE}, or email Yeray.", "page-contact", [crumbs_schema("Contact", "contact.html")])
    s += header("contact.html")
    s += "\n  <main id=\"main\">\n" + simple_hero("Contact", "Get a free quote",
        f'Tell us a little about your home or building and Yeray will get back to you with a price. Prefer to talk? Call or WhatsApp <a href="tel:{TEL}">{PHONE}</a>, or email <a href="mailto:{EMAIL}">{EMAIL}</a>.',
        f'<a class="btn btn-ink btn-lg" href="tel:{TEL}">Call {PHONE}</a>\n          <a class="btn btn-line btn-lg" href="{WA}" target="_blank" rel="noopener">WhatsApp Yeray</a>')
    s += quote_section("Contact page", checked="windows", title="Send us the details", copy="Tick what you need and tell us about the property. Yeray can quote from photos or pop round to have a look, with no obligation.")
    s += "  </main>\n" + footer()
    write("contact.html", s)

def notfound():
    s = head("404.html", "Page not found | Y &amp; V Window Cleaning", "That page couldn’t be found.", "page-404", robots="noindex")
    s += header()
    s += "\n  <main id=\"main\">\n" + simple_hero(None, "We couldn’t find that page", f"It may have moved. Head back to the home page, ask for a quote, or call Yeray on {PHONE}.",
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
    <p>{esc(NAME)} cleans windows, gutters, fascias, conservatories, render and solar panels for homes and businesses around Felixstowe, Ipswich, Woodbridge and Colchester, from Martlesham Heath. We are responsible for the information described on this page.</p>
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
             "solar-panels.html", "reviews.html", "faq.html", "contact.html", "privacy.html"] + [f"window-cleaning-{t[0]}.html" for t in TOWNS]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for p in pages: sm += f"  <url><loc>{BASE}{p}</loc><lastmod>2026-12-14</lastmod></url>\n"
    write("sitemap.xml", sm + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
    write(".nojekyll", "")

home(); services(); towns(); reviews(); faq_page(); contact(); notfound(); privacy(); extras()
print("built", len([f for f in os.listdir(OUT) if f.endswith(".html")]), "pages")
