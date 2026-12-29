#!/usr/bin/env python3
"""Builds the Bayside Blast static website into ./public."""
import html, json, os

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PHONE = "0407 338 557"
TEL = "tel:0407338557"
FORM_EMBED = "https://docs.google.com/forms/d/e/1FAIpQLSe1QTyh2uHFmTsjDz6iFBHNC2kBJJ3FKbquhZ3fxXCN0O8nNQ/viewform?embedded=true"
MAP_EMBED = "https://www.google.com/maps?q=Redland%20Bay%20QLD&output=embed"
SUBURBS = ["Alexandra Hills", "Birkdale", "Capalaba", "Cleveland", "Mount Cotton", "Ormiston", "Redland Bay", "Sheldon", "Thorneside", "Thornlands", "Victoria Point", "Wellington Point"]
SUBURB_TEXT = ", ".join(SUBURBS[:-1]) + " and " + SUBURBS[-1]

CLEAN = [
    ("Driveways and concrete", "Oil, tyre marks and built-up grime lifted from driveways, paths and slabs."),
    ("Pavers and outdoor areas", "Patios, pool surrounds, entertaining areas and steps."),
    ("Black stain and mould removal", "Treatment for the black spotting and mould that comes with Queensland humidity."),
    ("House soft washing", "Low-pressure wash for render, cladding, brick and eaves."),
    ("Gutters and pergolas", "Gutter faces, fascias, pergolas and patio roofs."),
    ("Exterior windows", "Outside glass, frames and tracks."),
    ("Pre-sale property package", "The outside of a home made ready for photos and open homes."),
    ("Commercial and body corporate", "Shopfronts, car parks, common areas and unit complexes."),
]
HANDY = [
    ("Doors and locks", "Fix, fit and adjust doors, handles and locks."),
    ("Walls and plaster", "Patching, holes and small repairs."),
    ("Floors, skirting and architraves", "Repairs and replacements."),
    ("Assembly and mounting", "Flat-packs, TVs, shelves and fixtures."),
    ("Cupboards, kitchens and bathrooms", "Hinges, doors, fittings and small repairs."),
    ("Decks and balustrades", "Repairs and upkeep."),
    ("Fences and gates", "Repairs, palings and latches."),
    ("Gutters and roofline", "Small repairs."),
    ("Windows, screens and blinds", "Fitting and repairs."),
    ("Lawns and hedging", "Mowing, hedging and tidy-ups."),
    ("Rental, sale and moving packages", "End-of-lease repairs and pre-sale touch-ups."),
]
INDS = [
    ("homeowners", "Homeowners", "One local for the cleaning and the fix-it list.",
     "One local for the cleaning and the fix-it list. Send through everything that needs doing and we will quote it as one fixed price.",
     ["Driveway, path and patio cleaning", "House soft washing and black stain removal", "Doors, locks, screens and small repairs", "Fences, gates and decks", "Flat-pack assembly and mounting", "Lawns and hedging"]),
    ("property-managers", "Property managers", "Routine upkeep and end-of-lease repairs.",
     "Reliable upkeep for the properties you manage. Fixed written quotes make approvals simple, and cleaning and repairs can be done in one visit.",
     ["End-of-lease repairs, patching and touch-ups", "Pressure cleaning between tenants", "Doors, locks, screens and blinds", "Fences, gates and decks", "Lawns and hedging", "Routine maintenance jobs"]),
    ("real-estate-agents", "Real estate agents", "Pre-sale clean-ups ready for photos.",
     "Get listings ready for photos and open homes. One booking covers the clean-up and the small fixes, at a fixed price agreed before we start.",
     ["Driveway, path and entry cleaning", "House soft washing and black stain removal", "Exterior windows", "Patching, touch-ups and small repairs", "Doors, handles, screens and blinds", "Lawns, hedges and garden tidy-ups"]),
    ("commercial", "Commercial and retail", "Shopfronts, entries and car parks.",
     "Keep your shopfront, entry and car park looking cared for. Jobs can be scheduled around your trading hours, with a fixed written price before we start.",
     ["Shopfronts, entries and footpaths", "Car parks and concrete areas", "Black stain and mould removal", "Exterior windows", "Doors, locks and small repairs", "Signage and fixture mounting"]),
    ("body-corporate", "Body corporate", "Common areas kept clean and in repair.",
     "Common areas kept clean and in repair. Clear fixed quotes make it easy for committees and managers to approve work.",
     ["Driveways, paths and common-area concrete", "Building soft washing and black stain removal", "Gutters, fascias and pergolas", "Fences, gates and letterbox areas", "Doors, locks and small repairs", "Grounds, lawns and hedging"]),
]
FAQS = [
    ("How do your quotes work?", "We look at the job, in person or from your photos, and give you one fixed price in writing before any work starts."),
    ("Do you charge by the hour?", "No. Every job is a single fixed price, agreed up front."),
    ("Is there a call-out fee?", "Yes, and it is already included in your quoted price. Quotes themselves are free."),
    ("Do I need to be home?", "Not for most outdoor jobs. We will confirm when we quote."),
    ("Can you clean and repair in one visit?", "Yes. Book both together and we handle them on the same day."),
    ("What areas do you cover?", "All of mainland Redlands: " + SUBURB_TEXT + "."),
    ("Is there anything you do not do?", "We do not offer roof cleaning, paver re-sanding, concrete or paver sealing, or interior window cleaning."),
]
STEPS = [("01", "Tell us the job", "Use the quote form, call, or text a few photos."),
         ("02", "Fixed price in writing", "Free quote, call-out already included."),
         ("03", "Done as quoted", "You pay the price we agreed. No surprises.")]

e = html.escape


def nav(active):
    def a(href, label, key):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    ind_links = "".join(f'<a href="{s}.html">{n}</a>' for s, n, *_ in INDS)
    return f'''<header class="site-header">
<div class="wrap bar">
<a class="brand" href="index.html" aria-label="Bayside Blast home"><span class="mark" aria-hidden="true">BB</span><span class="word">BAYSIDE <b>BLAST</b></span></a>
<input type="checkbox" id="menu-toggle" class="menu-toggle" aria-label="Open menu">
<label for="menu-toggle" class="menu-btn" aria-hidden="true"><span></span><span></span><span></span></label>
<nav class="main-nav" aria-label="Main">
{a("index.html", "Home", "home")}
<div class="has-sub"><a href="services.html"{' aria-current="page"' if active == "services" else ""}>Services <span class="caret" aria-hidden="true">&#9662;</span></a>
<div class="sub"><a href="pressure-cleaning.html">Pressure cleaning</a><a href="handyman.html">Handyman</a></div></div>
<div class="has-sub"><a href="industries.html"{' aria-current="page"' if active == "industries" else ""}>Industries <span class="caret" aria-hidden="true">&#9662;</span></a>
<div class="sub">{ind_links}</div></div>
{a("about.html", "About", "about")}
{a("faq.html", "FAQ", "faq")}
{a("blog.html", "Blog", "blog")}
<a class="btn btn-navy nav-cta" href="contact.html">Get a free quote</a>
</nav>
</div>
</header>'''


def footer():
    inds = "".join(f'<li><a href="{s}.html">{n}</a></li>' for s, n, *_ in INDS)
    return f'''<section class="cta-band">
<div class="wrap cta-inner">
<h2>Got a list of jobs? Send it through.</h2>
<div class="btns"><a class="btn btn-white" href="contact.html">Get a free quote</a><a class="btn btn-outline-white" href="{TEL}">Call {PHONE}</a></div>
</div>
</section>
<footer class="site-footer">
<div class="wrap cols">
<div><p class="foot-brand">BAYSIDE <b>BLAST</b></p><p>Handyman and Pressure Cleaning</p><p>Redland Bay, QLD</p><p><a href="{TEL}">{PHONE}</a></p></div>
<div><p class="foot-h">Services</p><ul><li><a href="pressure-cleaning.html">Pressure cleaning</a></li><li><a href="handyman.html">Handyman</a></li><li><a href="services.html">All services</a></li></ul></div>
<div><p class="foot-h">Industries</p><ul>{inds}</ul></div>
<div><p class="foot-h">Company</p><ul><li><a href="about.html">About</a></li><li><a href="faq.html">FAQ</a></li><li><a href="blog.html">Blog</a></li><li><a href="contact.html">Contact</a></li></ul></div>
</div>
<div class="wrap fine">&copy; Bayside Blast. Fixed written quotes, no hourly rates.</div>
</footer>'''


def page(slug, active, title, desc, body, extra_head=""):
    doc = f'''<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="Website for Bayside Blast, a pressure cleaning and handyman business. Navy and blue local trade site with service lists, industry pages, FAQs and a free quote form. Tradie business website.">
<meta name="description" content="{e(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&amp;family=Kanit:ital,wght@0,600;0,700;1,800&amp;display=swap">
<link rel="stylesheet" href="styles.css">
{extra_head}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{nav(active)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>
'''
    with open(os.path.join(OUT, slug + ".html"), "w", encoding="utf-8") as f:
        f.write(doc)


def hero_small(label, h1, lead):
    return f'''<section class="hero hero-small"><div class="wrap">
<p class="lbl lbl-sky">{label}</p><h1>{h1}</h1><p class="lead">{lead}</p>
<div class="btns"><a class="btn btn-sky" href="contact.html">Get a free quote</a><a class="btn btn-outline-light" href="{TEL}">Call {PHONE}</a></div>
</div></section>'''


def list_rows(items, linkify=False):
    return "".join(f'<li><span>{e(n)}</span><span class="arrow" aria-hidden="true">&rarr;</span></li>' for n, _ in items)


def cards(items, cls="card"):
    return "".join(f'<div class="{cls}"><h3>{e(n)}</h3><p>{e(d)}</p></div>' for n, d in items)


def build():
    os.makedirs(OUT, exist_ok=True)

    # ---------- Home ----------
    ld = {
        "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness",
        "name": "Bayside Blast", "description": "Pressure cleaning and handyman services across the Redlands, Queensland.",
        "telephone": "+61407338557",
        "address": {"@type": "PostalAddress", "addressLocality": "Redland Bay", "addressRegion": "QLD", "addressCountry": "AU"},
        "areaServed": SUBURBS,
    }
    ind_cards = "".join(f'<a class="ind-card" href="{s}.html"><h3>{n}</h3><p>{short}</p><span class="more">Learn more &rarr;</span></a>' for s, n, short, *_ in INDS)
    steps = "".join(f'<div class="step"><p class="num">{n}</p><h3>{t}</h3><p>{d}</p></div>' for n, t, d in STEPS)
    chips = "".join(f'<span class="chip">{s}</span>' for s in SUBURBS)
    faq4 = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQS[:4])
    home = f'''<section class="hero"><div class="wrap hero-grid">
<div class="hero-copy">
<p class="lbl lbl-sky">Handyman and Pressure Cleaning &middot; Redland Bay</p>
<h1>Clean it. Fix it.<br><span>Sorted in one visit.</span></h1>
<p class="lead">Pressure cleaning and handyman work for homes, rentals and businesses across the Redlands. One fixed price, in writing, before we start.</p>
<div class="btns"><a class="btn btn-sky" href="contact.html">Get a free quote</a><a class="btn btn-outline-light" href="{TEL}">Call {PHONE}</a></div>
</div>
<div class="hero-card">
<h2>Free, fixed-price quotes</h2>
<ul class="ticks"><li>One price in writing before any work starts</li><li>No hourly rates, call-out included</li><li>Cleaning and repairs in the one visit</li><li>Local owner-operator in Redland Bay</li></ul>
<a class="btn btn-navy btn-block" href="contact.html">Request my quote</a>
<p class="small">Or call or text <a href="{TEL}">{PHONE}</a>. Photos help.</p>
</div>
</div></section>

<section class="band band-alt" id="services"><div class="wrap">
<p class="lbl">Services</p><h2 class="h2">One call. Two trades. Done right.</h2>
<div class="two-col">
<div class="panel"><h3 class="panel-h navy-line">Pressure cleaning</h3><ul class="rows">{list_rows(CLEAN[:6])}</ul><a class="text-link" href="pressure-cleaning.html">All pressure cleaning &rarr;</a></div>
<div class="panel"><h3 class="panel-h sky-line">Handyman</h3><ul class="rows">{list_rows([HANDY[i] for i in (0, 1, 6, 3, 4, 9)])}</ul><a class="text-link" href="handyman.html">All handyman work &rarr;</a></div>
</div>
</div></section>

<section class="band band-navy"><div class="wrap">
<p class="lbl lbl-sky">Industries</p><h2 class="h2">Work that fits who you are</h2>
<div class="ind-grid">{ind_cards}</div>
</div></section>

<section class="band"><div class="wrap">
<h2 class="h2">How a job runs</h2>
<div class="steps">{steps}</div>
</div></section>

<section class="band band-alt"><div class="wrap two-col wide-gap">
<div><h2 class="h2">Where we work</h2><p class="muted">Based in Redland Bay, covering every mainland suburb in the Redlands.</p>
<div class="chips">{chips}</div>
<iframe class="map" title="Map of Redland Bay" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
<div><h2 class="h2">Quick answers</h2><div class="faq">{faq4}</div><a class="text-link" href="faq.html">All FAQs &rarr;</a></div>
</div></section>'''
    page("index", "home", "Bayside Blast | Pressure Cleaning and Handyman, Redland Bay",
         "Pressure cleaning and handyman work across the Redlands. Free quotes, one fixed price in writing before we start. Call 0407 338 557.",
         home, f'<script type="application/ld+json">{json.dumps(ld)}</script>\n')

    # ---------- Services ----------
    body = hero_small("Services", "One call. Two trades.", "Bayside Blast handles pressure cleaning and handyman work across the Redlands, and you can book both in the same visit.") + f'''
<section class="band"><div class="wrap two-col">
<a class="panel link-panel" href="pressure-cleaning.html"><h2 class="panel-h navy-line">Pressure cleaning</h2><p>Driveways, pavers, house soft washing, black stain and mould, gutters and pergolas, exterior windows, pre-sale packages and commercial work.</p><span class="text-link">See pressure cleaning &rarr;</span></a>
<a class="panel link-panel" href="handyman.html"><h2 class="panel-h sky-line">Handyman</h2><p>Doors and locks, walls and plaster, decks, fences and gates, assembly and mounting, kitchens and bathrooms, lawns and hedging, and rental or moving packages.</p><span class="text-link">See handyman work &rarr;</span></a>
</div></section>
<section class="band band-alt"><div class="wrap narrow"><h2 class="h2">How pricing works</h2><p class="lead-dark">No hourly rates. Every job gets one fixed price in writing before we start. Quotes are free and the call-out is included in the price.</p></div></section>'''
    page("services", "services", "Services | Bayside Blast", "Pressure cleaning and handyman services across the Redlands, booked together in one visit. Free fixed-price quotes.", body)

    # ---------- Pressure cleaning ----------
    body = hero_small("Pressure cleaning", "Bring your outdoor surfaces back to life", "Every job is quoted as one fixed price, in writing, before we start. Quotes are free and the call-out is already included.") + f'''
<section class="band"><div class="wrap"><h2 class="h2">What we clean</h2><div class="card-grid">{cards(CLEAN)}</div></div></section>
<section class="band band-alt"><div class="wrap two-col">
<div class="panel"><h2 class="panel-h navy-line">Not on our list</h2><p>We do not offer roof cleaning, paver re-sanding, concrete or paver sealing, or interior window cleaning.</p></div>
<div class="panel"><h2 class="panel-h sky-line">Need a handyman while we are there?</h2><p>Book cleaning and repairs together and we handle them in one visit.</p><a class="text-link" href="handyman.html">See handyman work &rarr;</a></div>
</div></section>'''
    page("pressure-cleaning", "services", "Pressure Cleaning Redland Bay | Bayside Blast",
         "Driveway, paver and house soft wash cleaning, black stain and mould removal across the Redlands. Free fixed-price quotes.", body)

    # ---------- Handyman ----------
    body = hero_small("Handyman", "The jobs on your list, sorted", "Tell us what needs doing and we will give you one fixed price in writing before we start. Quotes are free.") + f'''
<section class="band"><div class="wrap"><h2 class="h2">What we fix</h2><div class="card-grid">{cards(HANDY)}</div></div></section>
<section class="band band-alt"><div class="wrap narrow"><h2 class="h2">One visit, two trades</h2><p class="lead-dark">Need a clean as well? Book pressure cleaning and handyman work together and we handle both on the same day.</p><a class="text-link" href="pressure-cleaning.html">See pressure cleaning &rarr;</a></div></section>'''
    page("handyman", "services", "Handyman Redland Bay | Bayside Blast",
         "Handyman repairs across the Redlands: doors and locks, walls, decks, fences, assembly, lawns and rental packages. Fixed-price quotes.", body)

    # ---------- Industries ----------
    body = hero_small("Industries", "Work that fits who you are", "Whether it is your own home, a rental you manage or a building you look after, you get one fixed price in writing before we start.") + f'''
<section class="band"><div class="wrap"><div class="card-grid">{"".join(f'<a class="card link-card" href="{s}.html"><h3>{n}</h3><p>{short}</p><span class="text-link">Learn more &rarr;</span></a>' for s, n, short, *_ in INDS)}</div></div></section>'''
    page("industries", "industries", "Industries | Bayside Blast", "Pressure cleaning and handyman work for homeowners, property managers, real estate agents, businesses and body corporates in the Redlands.", body)

    for s, n, short, intro, jobs in INDS:
        lis = "".join(f'<li>{e(j)}</li>' for j in jobs)
        body = hero_small("Industries", n, intro) + f'''
<section class="band"><div class="wrap two-col">
<div class="panel"><h2 class="panel-h navy-line">Popular jobs</h2><ul class="ticks dark">{lis}</ul></div>
<div class="panel"><h2 class="panel-h sky-line">How pricing works</h2><p>No hourly rates. One fixed price in writing before we start, with the call-out already included. Quotes are free.</p><a class="btn btn-navy" href="contact.html">Get a free quote</a></div>
</div></section>'''
        page(s, "industries", f"{n} | Bayside Blast", f"{intro[:150]}", body)

    # ---------- About ----------
    body = hero_small("About", "Local, owner-operated, done right", "Bayside Blast is a locally owned pressure cleaning and handyman business based in Redland Bay.") + f'''
<section class="band"><div class="wrap two-col">
<div class="panel"><h2 class="panel-h navy-line">You deal with the owner</h2><p>The person who quotes your job is the person who does it. We show up, do it right, and leave it tidy.</p></div>
<div class="panel"><h2 class="panel-h sky-line">No price creep</h2><p>Every job gets one fixed price in writing before we start, so there are no surprises on the bill.</p></div>
<div class="panel"><h2 class="panel-h navy-line">Two trades, one visit</h2><p>Because we do both pressure cleaning and handyman work, you can get the outside cleaned and the fix-it list sorted in the same booking.</p></div>
<div class="panel"><h2 class="panel-h sky-line">Local to the Redlands</h2><p>Based in Redland Bay and working across all of mainland Redlands: {SUBURB_TEXT}.</p></div>
</div></section>'''
    page("about", "about", "About | Bayside Blast", "Bayside Blast is a locally owned pressure cleaning and handyman business in Redland Bay. You deal with the owner.", body)

    # ---------- FAQ ----------
    allfaq = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQS)
    body = hero_small("FAQ", "Common questions", "Straight answers about quotes, pricing and how we work.") + f'''
<section class="band"><div class="wrap narrow"><div class="faq">{allfaq}</div></div></section>'''
    page("faq", "faq", "FAQ | Bayside Blast", "Answers about Bayside Blast quotes, fixed pricing, call-out fees and the areas we cover.", body)

    # ---------- Blog ----------
    body = hero_small("Blog", "Tips for Redlands homes", "Practical advice on looking after your home and property, from cleaning to small repairs.") + '''
<section class="band"><div class="wrap narrow"><div class="panel center"><h2 class="panel-h">Articles coming soon</h2><p>We are writing our first guides now. In the meantime, ask us anything when you request a quote.</p><a class="btn btn-navy" href="contact.html">Get a free quote</a></div></div></section>'''
    page("blog", "blog", "Blog | Bayside Blast", "Tips on looking after your home and property in the Redlands, from Bayside Blast.", body)

    # ---------- Contact ----------
    body = hero_small("Contact", "Get a free quote", "Tell us the job and we will come back to you with a free, fixed written quote. Photos help.") + f'''
<section class="band"><div class="wrap contact-grid">
<div class="form-wrap"><iframe class="quote-form" title="Bayside Blast quote request form" src="{FORM_EMBED}" loading="lazy">Loading the quote form&hellip;</iframe></div>
<aside class="contact-side">
<div class="panel"><h2 class="panel-h navy-line">Call or text</h2><p class="big"><a href="{TEL}">{PHONE}</a></p><p>Text a few photos of the job and we can often quote straight away.</p></div>
<div class="panel"><h2 class="panel-h sky-line">Where we work</h2><p>All of mainland Redlands: {SUBURB_TEXT}.</p></div>
</aside>
</div></section>'''
    page("contact", "contact", "Contact | Get a Free Quote | Bayside Blast", "Request a free, fixed-price quote from Bayside Blast. Call or text 0407 338 557 or use the quote form.", body)


if __name__ == "__main__":
    build()
    print("built", sorted(os.listdir(OUT)))
