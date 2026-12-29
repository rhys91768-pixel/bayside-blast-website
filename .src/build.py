#!/usr/bin/env python3
"""Builds the Bayside Blast static website into ./public."""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PHONE = "0407 338 557"
TEL = "tel:0407338557"
SMS = "sms:0407338557"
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
    ("Painting", "Touch-ups, feature walls, doors, trims and small painting jobs."),
    ("Pet doors", "Pet doors fitted to doors, screens and security doors."),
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
    ("Do you do renovations?", "Yes, smaller renovation jobs for bathrooms, kitchens, laundries and outdoor areas. Tell us what you have in mind and we will quote it as one fixed price."),
    ("Is there anything you do not do?", "We do not offer roof cleaning, paver re-sanding, concrete or paver sealing, or interior window cleaning."),
]
STEPS = [("01", "Tell us the job", "Use the quote form, call, or text a few photos."),
         ("02", "Fixed price in writing", "Free quote, call-out already included."),
         ("03", "Done as quoted", "You pay the price we agreed. No surprises.")]

e = html.escape

# Photos: free Unsplash images, hotlinked from Unsplash's own servers (allowed by the Unsplash licence).
# To use your own job photos later, put them in an /img folder and change the value to e.g. "img/driveway.jpg".
PHOTOS = {
    "hero": "1783125127341-81112b795c23",
    "clean": "1610891170442-79392fc76493",
    "handy": "1562259929-b4e1fd3aef09",
    "bathrooms": "1584622650111-993a426fbf0a",
    "kitchens": "1556911220-bff31c812dba",
    "laundries": "1783125127006-ec73864353fb",
    "decks": "1779794072406-e35ff95e9081",
    "homeowners": "1706808849777-96e0d7be3bb7",
    "property-managers": "1784853879843-f3c5aacf2569",
    "real-estate-agents": "1580587771525-78b9dba3b914",
    "commercial": "1775637659246-a508a5baa4eb",
    "body-corporate": "1781621194426-36841312de4a",
    "pavers": "1776186243408-3c0489503faa",
    "walls": "1768839725085-829e6ac7ac26",
    "floors": "1615974679600-665fb9468c4f",
    "assembly": "1765518440022-10242cc86895",
    "fences": "1773430272653-375174373c4f",
    "painting": "1562259949-e8e7689d7828",
    "petdoor": "1760517474191-0ee774fb4a08",
}


def photo(key, w=900, h=None):
    v = PHOTOS[key]
    if "/" in v or v.endswith((".jpg", ".png", ".webp")):
        return v
    crop = f"&h={h}" if h else ""
    return f"https://images.unsplash.com/photo-{v}?auto=format&fit=crop&q=70&w={w}{crop}"


def img(key, alt, w=900, h=600, cls=""):
    return (f'<img class="{cls}" src="{photo(key, w, h)}" srcset="{photo(key, w//2, h//2)} {w//2}w, {photo(key, w, h)} {w}w" '
            f'sizes="(max-width:640px) 100vw, 33vw" alt="{e(alt)}" loading="lazy" width="{w}" height="{h}">')


RENOS = [
    ("bathrooms", "Bathrooms", "Freshen up a tired bathroom without a full rebuild.",
     ["New vanities, mirrors and cabinets", "Towel rails, hooks, shelves and accessories", "Doors, handles and hinges", "Patching and touch-ups"]),
    ("kitchens", "Kitchens", "Give the kitchen a lift with new doors, handles and fittings.",
     ["Cupboard doors, hinges and drawer runners", "New handles and hardware", "Shelving and pantry fit-outs", "Patching and touch-ups"]),
    ("laundries", "Laundries", "Make the laundry work harder with smart storage and fittings.",
     ["Cabinets and overhead storage", "Shelving and hanging space", "Doors, handles and hinges", "Patching and touch-ups"]),
    ("decks", "Decks and outdoor", "Bring the outdoor area back into use.",
     ["Deck board and step replacement", "Balustrades and handrails", "Pergola and screen repairs", "Pressure clean to finish"]),
]

# Simple line icons (24x24, 2px stroke). Drawn for this site.
ICONS = {
    "drive": '<path d="M7 21 10 3M17 21 14 3M12 6v2M12 11v2M12 16v2"/>',
    "pavers": '<rect x="3" y="3" width="18" height="18" rx="1"/><path d="M3 9h18M3 15h18M9 3v6M15 9v6M9 15v6"/>',
    "drop": '<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/><path d="M9 14a3 3 0 0 0 3 3"/>',
    "house": '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/>',
    "gutter": '<path d="M2 10 12 3l10 7"/><path d="M4 12h16v3H4z"/><path d="M18 15v6"/>',
    "window": '<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M12 3v18M4 12h16"/>',
    "tag": '<path d="M3 12V4h8l10 10-8 8L3 12z"/><circle cx="7.5" cy="8" r="1.5"/>',
    "building": '<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M8 7h2M14 7h2M8 11h2M14 11h2M8 15h2M14 15h2M10 21v-3h4v3"/>',
    "key": '<circle cx="8" cy="12" r="4"/><path d="M12 12h9M18 12v3M21 12v3"/>',
    "roller": '<rect x="3" y="3" width="15" height="6" rx="1"/><path d="M18 6h3v5h-9v3"/><rect x="10" y="14" width="4" height="7" rx="1"/>',
    "ruler": '<path d="M3 17 17 3l4 4L7 21z"/><path d="M7 13l2 2M10 10l2 2M13 7l2 2"/>',
    "wrench": '<path d="M14.5 5.5a4 4 0 0 0 5 5L11 19a2.1 2.1 0 0 1-3-3z"/><path d="M14.5 5.5 17 3l1.5 3.5L22 8l-2.5 2.5"/>',
    "cabinet": '<rect x="3" y="4" width="18" height="16" rx="1"/><path d="M12 4v16M9 11v2M15 11v2"/>',
    "deck": '<path d="M3 8h18M3 12h18M3 16h18M3 20h18M6 8V4M18 8V4"/>',
    "fence": '<path d="M5 21V6l2-3 2 3v15M15 21V6l2-3 2 3v15M3 10h18M3 16h18"/>',
    "leaf": '<path d="M5 19c0-9 6-14 15-14 0 9-5 15-14 15"/><path d="M5 19 13 11"/>',
    "box": '<path d="M3 7 12 3l9 4v10l-9 4-9-4z"/><path d="M3 7l9 4 9-4M12 11v10"/>',
    "check": '<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
    "doc": '<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 13h7M9 17h5"/>',
    "pin": '<path d="M12 21s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/>',
    "two": '<circle cx="8" cy="8" r="4"/><circle cx="16" cy="16" r="4"/>',
    "bath": '<path d="M3 12h18v3a5 5 0 0 1-5 5H8a5 5 0 0 1-5-5z"/><path d="M6 12V5a2 2 0 0 1 4 0M7 20l-1 2M17 20l1 2"/>',
    "kitchen": '<rect x="3" y="10" width="18" height="11" rx="1"/><path d="M3 15h18M12 10v11M7 3h10v4H7z"/>',
    "washer": '<rect x="4" y="3" width="16" height="18" rx="2"/><circle cx="12" cy="13" r="4"/><path d="M8 6h1M11 6h1"/>',
    "brush": '<path d="M14 4l6 6-8 8-6-6z"/><path d="M6 12l-2.5 2.5a2.1 2.1 0 0 0 3 3L9 15"/><path d="M17 7l2-2"/>',
    "petdoor": '<rect x="5" y="3" width="14" height="18" rx="1"/><rect x="8" y="12" width="8" height="7" rx="2"/><circle cx="15" cy="8" r="1"/>',
    "phone": '<path d="M5 4h4l2 5-3 2a11 11 0 0 0 5 5l2-3 5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 6a2 2 0 0 1 2-2"/>',
}


def icon(name, cls="ico"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'


def slugify(t):
    return "".join(c if c.isalnum() else "-" for c in t.lower()).strip("-").replace("--", "-")


CLEAN_ICONS = ["drive", "pavers", "drop", "house", "gutter", "window", "tag", "building"]
HANDY_ICONS = ["key", "roller", "ruler", "wrench", "cabinet", "deck", "fence", "gutter", "window", "leaf", "box", "brush", "petdoor"]
RENO_ICONS = {"bathrooms": "bath", "kitchens": "kitchen", "laundries": "washer", "decks": "deck"}


def nav(active):
    def a(href, label, key):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a href="{href}"{cur}>{label}</a>'

    def cur(key):
        return ' aria-current="page"' if key == active else ""

    def tile(href, ic, label):
        return f'<a class="mtile" href="{href}">{icon(ic)}<span>{e(label)}</span></a>'

    clean_tiles = "".join(tile(f"{slugify(n)}.html", CLEAN_ICONS[i], n) for i, (n, _) in enumerate(CLEAN))
    handy_tiles = "".join(tile(f"{slugify(n)}.html", HANDY_ICONS[i], n) for i, (n, _) in enumerate(HANDY))
    reno_links = "".join(f'<a class="mphoto" href="renovations.html#{s}"><img src="{photo(s, 320, 200)}" alt="" loading="lazy" width="160" height="100"><span>{n}</span></a>' for s, n, *_ in RENOS)
    ind_links = "".join(f'<a class="mphoto" href="{s}.html"><img src="{photo(s, 320, 200)}" alt="" loading="lazy" width="160" height="100"><span>{n}</span></a>' for s, n, *_ in INDS)
    return f'''<header class="site-header">
<div class="wrap bar">
<a class="brand" href="index.html" aria-label="Bayside Blast home"><span class="mark" aria-hidden="true">BB</span><span class="word">BAYSIDE <b>BLAST</b></span></a>
<input type="checkbox" id="menu-toggle" class="menu-toggle" aria-label="Open menu">
<label for="menu-toggle" class="menu-btn" aria-hidden="true"><span></span><span></span><span></span></label>
<nav class="main-nav" aria-label="Main">
{a("index.html", "Home", "home")}
<div class="has-sub mega-wrap"><a href="services.html"{cur("services")}>Services <span class="caret" aria-hidden="true">&#9662;</span></a>
<div class="sub mega"><div class="mega-in">
<div class="mcol"><p class="mhead"><a href="pressure-cleaning.html">Pressure Cleaning &rarr;</a></p><div class="mgrid">{clean_tiles}</div></div>
<div class="mcol"><p class="mhead"><a href="handyman.html">Handyman &rarr;</a></p><div class="mgrid">{handy_tiles}</div></div>
</div></div></div>
<div class="has-sub"><a href="renovations.html"{cur("renovations")}>Renovations <span class="caret" aria-hidden="true">&#9662;</span></a>
<div class="sub photo-sub"><div class="pgrid">{reno_links}</div></div></div>
<div class="has-sub"><a href="industries.html"{cur("industries")}>Industries <span class="caret" aria-hidden="true">&#9662;</span></a>
<div class="sub photo-sub right"><div class="pgrid five">{ind_links}</div></div></div>
{a("about.html", "About", "about")}
{a("faq.html", "FAQ", "faq")}
<a class="btn btn-navy nav-cta" href="contact.html">Get a free quote</a>
</nav>
</div>
</header>'''


def footer():
    inds = "".join(f'<li><a href="{s}.html">{n}</a></li>' for s, n, *_ in INDS)
    renos = "".join(f'<li><a href="renovations.html#{s}">{n}</a></li>' for s, n, *_ in RENOS)
    cleans = "".join(f'<li><a href="{slugify(n)}.html">{e(n)}</a></li>' for n, _ in CLEAN)
    handys = "".join(f'<li><a href="{slugify(n)}.html">{e(n)}</a></li>' for n, _ in HANDY)
    return f'''<section class="cta-band">
<div class="wrap cta-inner">
<h2>Got a list of jobs? Send it through.</h2>
<div class="btns"><a class="btn btn-white" href="contact.html">Get a free quote</a><a class="btn btn-outline-white" href="{TEL}">{icon("phone", "ico-sm")} Call now</a></div>
</div>
</section>
<footer class="site-footer">
<div class="wrap fcols">
<div class="fabout"><p class="foot-brand">BAYSIDE <b>BLAST</b></p><p>Bayside Blast is a local pressure cleaning, handyman and small renovation business based in Redland Bay. We look after homes, rentals, businesses and body corporates across mainland Redlands, with one fixed price in writing on every job.</p><p class="fphone"><a href="{TEL}">Call now</a> &middot; <a href="{SMS}">Text us</a></p></div>
<div><p class="foot-h">Quick Links</p><ul><li><a href="index.html">Home</a></li><li><a href="about.html">About Us</a></li><li><a href="services.html">All Services</a></li><li><a href="faq.html">FAQ</a></li><li><a href="blog.html">Blog</a></li><li><a href="contact.html">Contact Us</a></li><li><a href="contact.html">Get a Free Quote</a></li></ul></div>
<div><p class="foot-h">Industries</p><ul><li><a href="industries.html">All Industries</a></li>{inds}</ul>
<p class="foot-h fgap">Renovation Services</p><ul>{renos}</ul></div>
<div><p class="foot-h">Pressure Cleaning</p><ul><li><a href="pressure-cleaning.html">All Pressure Cleaning</a></li>{cleans}</ul></div>
<div><p class="foot-h">Handyman Services</p><ul><li><a href="handyman.html">All Handyman</a></li>{handys}</ul></div>
</div>
<div class="wrap fine">&copy; Bayside Blast, Redland Bay QLD. Fixed written quotes, no hourly rates.</div>
</footer>'''


import hashlib
CSS_V = hashlib.md5(open(os.path.join(OUT, "styles.css"), "rb").read()).hexdigest()[:8]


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
<link rel="stylesheet" href="styles.css?v={CSS_V}">
{extra_head}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{nav(active)}
<main id="main">
{body}
</main>
{footer()}
<div class="callbar"><a class="btn btn-sky" href="{TEL}">Call now</a><a class="btn btn-white" href="contact.html">Free quote</a></div>
<script>
(function(){{var d=document.documentElement;if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;d.classList.add('js-reveal');
var io=new IntersectionObserver(function(es){{es.forEach(function(x){{if(x.isIntersecting){{x.target.classList.add('in');io.unobserve(x.target);}}}});}},{{rootMargin:'0px 0px -8% 0px'}});
document.querySelectorAll('.reveal').forEach(function(el,i){{el.style.transitionDelay=(i%6)*60+'ms';io.observe(el);}});}})();
</script>
</body>
</html>
'''
    with open(os.path.join(OUT, slug + ".html"), "w", encoding="utf-8") as f:
        f.write(doc)


def hero_small(label, h1, lead):
    return f'''<section class="hero hero-small"><div class="wrap">
<p class="lbl lbl-sky">{label}</p><h1>{h1}</h1><p class="lead">{lead}</p>
<div class="btns"><a class="btn btn-sky" href="contact.html">Get a free quote</a><a class="btn btn-outline-light" href="{TEL}">{icon("phone", "ico-sm")} Call now</a></div>
</div></section>'''


def list_rows(items, linkify=False):
    return "".join(f'<li><span>{e(n)}</span><span class="arrow" aria-hidden="true">&rarr;</span></li>' for n, _ in items)


def cards(items, cls="card", icons=None):
    if icons:
        return "".join(f'<a class="{cls} link-card" id="{slugify(n)}" href="{slugify(n)}.html">{icon(icons[i])}<h3>{e(n)}</h3><p>{e(d)}</p><span class="text-link">More detail &rarr;</span></a>' for i, (n, d) in enumerate(items))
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
    steps = "".join(f'<div class="step"><p class="num">{n}</p><h3>{t}</h3><p>{d}</p></div>' for n, t, d in STEPS)
    chips = "".join(f'<span class="chip">{s}</span>' for s in SUBURBS)
    faq4 = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQS[:4])
    quick = [("Driveways", "drive", "driveways-and-concrete.html"),
             ("House washing", "house", "house-soft-washing.html"),
             ("Mould and stains", "drop", "black-stain-and-mould-removal.html"),
             ("Repairs", "wrench", "handyman.html"),
             ("Decks and fences", "fence", "fences-and-gates.html"),
             ("Small renovations", "kitchen", "renovations.html")]
    quick_html = "".join(f'<a class="qpill" href="{h}">{icon(i)}<span>{t}</span></a>' for t, i, h in quick)
    need_tiles = "".join(f'<a class="ntile reveal" href="{slugify(n)}.html">{icon(CLEAN_ICONS[i])}<h3>{e(n)}</h3><p>{e(d)}</p><span class="tag">Pressure Cleaning</span></a>' for i, (n, d) in enumerate(CLEAN[:6]))
    need_tiles += "".join(f'<a class="ntile reveal" href="{slugify(HANDY[i][0])}.html">{icon(HANDY_ICONS[i])}<h3>{e(HANDY[i][0])}</h3><p>{e(HANDY[i][1])}</p><span class="tag sky">Handyman</span></a>' for i in (0, 1, 3, 4, 5, 6))
    reno_cards = "".join(f'<a class="pcard reveal" href="renovations.html#{s}">{img(s, n + " renovation idea", 800, 1000)}<div class="pcard-body"><span class="pcard-ico">{icon(RENO_ICONS[s])}</span><h3>{n}</h3><p>{short}</p><span class="more">Explore &rarr;</span></div></a>' for s, n, short, _ in RENOS)
    ind_photo = "".join(f'<a class="pcard short reveal" href="{s}.html">{img(s, n, 800, 600)}<div class="pcard-body"><h3>{n}</h3><p>{short}</p><span class="more">Learn more &rarr;</span></div></a>' for s, n, short, *_ in INDS)
    promise = [("doc", "Fixed price in writing", "You get one price before any work starts. No hourly rates."),
               ("check", "Free quotes", "Quoting costs you nothing, and the call-out is already in the price."),
               ("two", "Two trades, one visit", "Get the outside cleaned and the fix-it list sorted together."),
               ("pin", "Local to the Redlands", "Based in Redland Bay, working across every mainland suburb.")]
    promise_html = "".join(f'<div class="prom reveal">{icon(i)}<h3>{t}</h3><p>{d}</p></div>' for i, t, d in promise)
    home = f'''<section class="mega-hero">
<div class="mh-bg" style="background-image:url('{photo("hero", 2000)}')" role="img" aria-label="A clean concrete driveway in front of a modern house"></div>
<div class="mh-shade"></div>
<div class="wrap mh-grid">
<div class="mh-copy">
<p class="lbl lbl-sky rise">Pressure Cleaning &middot; Handyman &middot; Small Renovations</p>
<h1 class="rise d1">Clean it. Fix it.<br><span>Love it again.</span></h1>
<p class="lead rise d2">One local team for the driveway, the fix-it list and the small renovation you keep putting off. Every job gets one fixed price, in writing, before we start.</p>
<div class="btns rise d3"><a class="btn btn-sky btn-lg" href="contact.html">Get a free quote</a><a class="btn btn-outline-white btn-lg" href="{TEL}">{icon("phone", "ico-sm")} Call now</a></div>
</div>
<div class="hero-card rise d2">
<h2>Free, fixed-price quotes</h2>
<ul class="ticks"><li>One price in writing before any work starts</li><li>No hourly rates, call-out included</li><li>Cleaning and repairs in the one visit</li><li>Local owner-operator in Redland Bay</li></ul>
<a class="btn btn-navy btn-block" href="contact.html">Request my quote</a>
<p class="small">Or <a href="{TEL}">call us</a> or <a href="{SMS}">text us photos</a> of the job.</p>
</div>
</div>
<div class="wrap"><p class="qlabel rise d3">What do you need done?</p><div class="qrow rise d4">{quick_html}</div></div>
</section>

<section class="band" id="services"><div class="wrap">
<div class="sec-head"><div><p class="lbl">Services</p><h2 class="h2">One call. Two trades. Done right.</h2></div><a class="text-link" href="services.html">See every service &rarr;</a></div>
<div class="split">
<a class="split-card reveal" href="pressure-cleaning.html">{img("clean", "Pressure cleaning wand spraying water", 1000, 700)}<div class="split-body"><p class="lbl lbl-sky">Pressure Cleaning</p><h3>Bring your outdoor surfaces back to life</h3><p>Driveways, pavers, house soft washing, black stain and mould, gutters, pergolas and windows.</p><span class="more">See Pressure Cleaning &rarr;</span></div></a>
<a class="split-card reveal" href="handyman.html">{img("handy", "Cordless drill in hand", 1000, 700)}<div class="split-body"><p class="lbl lbl-sky">Handyman</p><h3>The jobs on your list, sorted</h3><p>Doors and locks, walls, painting, decks, fences, pet doors, assembly, lawns and rental packages.</p><span class="more">See Handyman &rarr;</span></div></a>
</div>
<div class="ngrid">{need_tiles}</div>
</div></section>

<section class="band band-alt"><div class="wrap">
<div class="sec-head"><div><p class="lbl">Small renovations</p><h2 class="h2">Fresh rooms without the big-build price</h2><p class="muted">Practical upgrades that make a real difference, quoted as one fixed price.</p></div><a class="text-link" href="renovations.html">All renovations &rarr;</a></div>
<div class="pgrid-4">{reno_cards}</div>
</div></section>

<section class="band band-navy"><div class="wrap">
<div class="sec-head"><div><p class="lbl lbl-sky">Industries</p><h2 class="h2">Work that fits who you are</h2></div><a class="text-link light" href="industries.html">All industries &rarr;</a></div>
<div class="pgrid-5">{ind_photo}</div>
</div></section>

<section class="band"><div class="wrap">
<div class="sec-head"><div><p class="lbl">The Bayside Blast way</p><h2 class="h2">No surprises on the bill</h2></div></div>
<div class="proms">{promise_html}</div>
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
<a class="panel link-panel" href="handyman.html"><h2 class="panel-h sky-line">Handyman</h2><p>Doors and locks, walls and plaster, decks, fences and gates, assembly and mounting, kitchens and bathrooms, painting, pet doors, lawns and hedging, and rental or moving packages.</p><span class="text-link">See handyman work &rarr;</span></a>
</div></section>
<section class="band band-alt"><div class="wrap narrow"><h2 class="h2">How pricing works</h2><p class="lead-dark">No hourly rates. Every job gets one fixed price in writing before we start. Quotes are free and the call-out is included in the price.</p></div></section>'''
    page("services", "services", "Services | Bayside Blast", "Pressure cleaning and handyman services across the Redlands, booked together in one visit. Free fixed-price quotes.", body)

    # ---------- Pressure cleaning ----------
    body = hero_small("Pressure cleaning", "Bring your outdoor surfaces back to life", "Every job is quoted as one fixed price, in writing, before we start. Quotes are free and the call-out is already included.") + f'''
<section class="band"><div class="wrap"><h2 class="h2">What we clean</h2><div class="card-grid">{cards(CLEAN, icons=CLEAN_ICONS)}</div></div></section>
<section class="band band-alt"><div class="wrap two-col">
<div class="panel"><h2 class="panel-h navy-line">Not on our list</h2><p>We do not offer roof cleaning, paver re-sanding, concrete or paver sealing, or interior window cleaning.</p></div>
<div class="panel"><h2 class="panel-h sky-line">Need a handyman while we are there?</h2><p>Book cleaning and repairs together and we handle them in one visit.</p><a class="text-link" href="handyman.html">See handyman work &rarr;</a></div>
</div></section>'''
    page("pressure-cleaning", "services", "Pressure Cleaning Redland Bay | Bayside Blast",
         "Driveway, paver and house soft wash cleaning, black stain and mould removal across the Redlands. Free fixed-price quotes.", body)

    # ---------- Handyman ----------
    body = hero_small("Handyman", "The jobs on your list, sorted", "Tell us what needs doing and we will give you one fixed price in writing before we start. Quotes are free.") + f'''
<section class="band"><div class="wrap"><h2 class="h2">What we fix</h2><div class="card-grid">{cards(HANDY, icons=HANDY_ICONS)}</div></div></section>
<section class="band band-alt"><div class="wrap narrow"><h2 class="h2">One visit, two trades</h2><p class="lead-dark">Need a clean as well? Book pressure cleaning and handyman work together and we handle both on the same day.</p><a class="text-link" href="pressure-cleaning.html">See pressure cleaning &rarr;</a></div></section>'''
    page("handyman", "services", "Handyman Redland Bay | Bayside Blast",
         "Handyman repairs across the Redlands: doors and locks, walls, decks, fences, assembly, lawns and rental packages. Fixed-price quotes.", body)

    # ---------- Industries ----------
    body = hero_small("Industries", "Work that fits who you are", "Whether it is your own home, a rental you manage or a building you look after, you get one fixed price in writing before we start.") + f'''
<section class="band"><div class="wrap"><div class="pgrid-5 light">{"".join(f'<a class="pcard short" href="{s}.html">{img(s, n, 800, 600)}<div class="pcard-body"><h3>{n}</h3><p>{short}</p><span class="more">Learn more &rarr;</span></div></a>' for s, n, short, *_ in INDS)}</div></div></section>'''
    page("industries", "industries", "Industries | Bayside Blast", "Pressure cleaning and handyman work for homeowners, property managers, real estate agents, businesses and body corporates in the Redlands.", body)

    for s, n, short, intro, jobs in INDS:
        lis = "".join(f'<li>{e(j)}</li>' for j in jobs)
        body = hero_small("Industries", n, intro) + f'''
<section class="band band-tight"><div class="wrap"><div class="banner-img">{img(s, n, 1600, 560)}</div></div></section>
<section class="band"><div class="wrap two-col">
<div class="panel"><h2 class="panel-h navy-line">Popular jobs</h2><ul class="ticks dark">{lis}</ul></div>
<div class="panel"><h2 class="panel-h sky-line">How pricing works</h2><p>No hourly rates. One fixed price in writing before we start, with the call-out already included. Quotes are free.</p><a class="btn btn-navy" href="contact.html">Get a free quote</a></div>
</div></section>'''
        page(s, "industries", f"{n} | Bayside Blast", f"{intro[:150]}", body)

    # ---------- Individual service pages ----------
    from service_pages import DETAIL, FAQ_COMMON, SVC_FAQS
    for cat, items, icons, cat_page, cat_name, tagcls in (
            ("clean", CLEAN, CLEAN_ICONS, "pressure-cleaning.html", "Pressure Cleaning", "navy-line"),
            ("handy", HANDY, HANDY_ICONS, "handyman.html", "Handyman", "sky-line")):
        for i, (n, short) in enumerate(items):
            d = DETAIL[n]
            sl = slugify(n)
            incl = "".join(f"<li>{e(x)}</li>" for x in d["incl"])
            others = [j for j in range(len(items)) if j != i]
            rel_idx = (others[i % len(others):] + others[:i % len(others)])[:4]
            related = "".join(f'<a class="ntile" href="{slugify(items[j][0])}.html">{icon(icons[j])}<h3>{e(items[j][0])}</h3><p>{e(items[j][1])}</p></a>' for j in rel_idx)
            qa = SVC_FAQS[n] + [FAQ_COMMON[0]]
            faqs = "".join(f"<details{' open' if k == 0 else ''}><summary>{e(q)}</summary><p>{e(a)}</p></details>" for k, (q, a) in enumerate(qa))
            faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}
            ld = {"@context": "https://schema.org", "@type": "Service", "name": n, "serviceType": cat_name,
                  "description": d["lead"], "areaServed": SUBURBS,
                  "provider": {"@type": "HomeAndConstructionBusiness", "name": "Bayside Blast", "telephone": "+61407338557"}}
            body = f'''<section class="hero hero-small svc-hero"><div class="wrap">
<p class="crumbs"><a href="index.html">Home</a> / <a href="{cat_page}">{cat_name}</a> / <span>{e(n)}</span></p>
<div class="svc-title"><span class="pcard-ico">{icon(icons[i])}</span><h1>{e(n)}</h1></div>
<p class="lead">{e(d["lead"])}</p>
<div class="btns"><a class="btn btn-sky" href="contact.html">Get a free quote</a><a class="btn btn-outline-light" href="{TEL}">{icon("phone", "ico-sm")} Call now</a></div>
</div></section>
<section class="band band-tight"><div class="wrap"><div class="banner-img">{img(d["photo"], n, 1600, 560)}</div></div></section>
<section class="band"><div class="wrap svc-grid">
<div class="svc-main">
<h2 class="h2">About this service</h2><p class="lead-dark">{e(d["about"])}</p>
<h2 class="h2 mt">What&rsquo;s included</h2><ul class="ticks dark two">{incl}</ul>
<div class="note"><strong>Good to know:</strong> {e(d["note"])}</div>
<h2 class="h2 mt">{e(n)}: common questions</h2><div class="faq">{faqs}</div>
</div>
<aside class="svc-side">
<div class="panel sticky"><h2 class="panel-h {tagcls}">Free fixed-price quote</h2><ul class="ticks dark"><li>One price in writing before we start</li><li>No hourly rates</li><li>Call-out included in the price</li></ul><a class="btn btn-navy btn-block" href="contact.html">Request my quote</a><p class="small-c">Or <a href="{TEL}">call us</a> or <a href="{SMS}">text us photos</a> of the job.</p></div>
</aside>
</div></section>
<section class="band band-alt"><div class="wrap">
<div class="sec-head"><div><p class="lbl">{cat_name}</p><h2 class="h2">Related services</h2></div><a class="text-link" href="{cat_page}">All {cat_name} &rarr;</a></div>
<div class="ngrid">{related}</div>
</div></section>'''
            page(sl, "services", f"{n} Redland Bay | {cat_name} | Bayside Blast",
                 f"{d['lead']} Free fixed-price quotes across mainland Redlands. Call {PHONE}.", body,
                 f'<script type="application/ld+json">{json.dumps(ld)}</script>\n<script type="application/ld+json">{json.dumps(faq_ld)}</script>\n')

    # ---------- Renovations ----------
    blocks = ""
    for i, (s_, n, short, jobs) in enumerate(RENOS):
        lis = "".join(f'<li>{e(j)}</li>' for j in jobs)
        flip = " flip" if i % 2 else ""
        blocks += f'''<div class="reno-row{flip}" id="{s_}"><div class="reno-img">{img(s_, n + " renovation idea", 1000, 750)}</div>
<div class="reno-copy"><span class="pcard-ico dark">{icon(RENO_ICONS[s_])}</span><h2 class="h2">{n}</h2><p class="lead-dark">{short}</p><ul class="ticks dark">{lis}</ul><a class="btn btn-navy" href="contact.html">Quote my {n.lower().split(" and ")[0]}</a></div></div>'''
    body = hero_small("Small renovations", "Fresh rooms without the big-build price", "Practical upgrades for bathrooms, kitchens, laundries and outdoor areas. Tell us what you have in mind and we will give you one fixed price in writing before we start.") + f'''
<section class="band"><div class="wrap reno-list">{blocks}</div></section>'''
    page("renovations", "renovations", "Small Renovations Redland Bay | Bayside Blast",
         "Small bathroom, kitchen, laundry and deck renovations across the Redlands. Free fixed-price quotes from Bayside Blast.", body)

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
<div class="panel"><h2 class="panel-h navy-line">Call or text</h2><div class="btns tight"><a class="btn btn-navy" href="{TEL}">{icon("phone", "ico-sm")} Call now</a><a class="btn btn-sky" href="{SMS}">Text us photos</a></div><p>Text a few photos of the job and we can often quote straight away.</p></div>
<div class="panel"><h2 class="panel-h sky-line">Where we work</h2><p>All of mainland Redlands: {SUBURB_TEXT}.</p></div>
</aside>
</div></section>'''
    page("contact", "contact", "Contact | Get a Free Quote | Bayside Blast", "Request a free, fixed-price quote from Bayside Blast. Call or text 0407 338 557 or use the quote form.", body)


if __name__ == "__main__":
    build()
    print("built", sorted(os.listdir(OUT)))
