"""Site data: page list, service and town pages, blog posts.

Edit text here, then run `python3 src/build.py`.
"""

SITE_URL = "https://www.oakridgebuilds.ca"
SHOW_DRAFT_BANNER = True  # set to False before launch

BUSINESS_DESCRIPTION = ("HCRA licensed builder in Caledon, Ontario offering landscaping (interlocking, decks, pergolas), "
                        "site services (excavation, septic systems, water and sewer lines) and custom luxury builds.")

# Towns listed in Google's business markup. Confirmed by Balraj 2026-12-03.
AREAS_SERVED = ["Caledon", "Bolton", "Palgrave", "Brampton", "King", "Orangeville", "Mono", "Vaughan", "Georgetown", "Mississauga", "Richmond Hill"]

FOOTER_SERVICES = [
    ("/landscaping/", "Landscaping"), ("/landscaping/interlocking/", "Interlocking"),
    ("/landscaping/decks/", "Decks"), ("/landscaping/pergolas/", "Pergolas"),
    ("/site-services/", "Site Services"), ("/site-services/excavation/", "Excavation"),
    ("/site-services/septic-systems/", "Septic systems"),
    ("/site-services/water-and-sewer-lines/", "Water and sewer lines"),
    ("/luxury-builds/", "Luxury Builds"),
]
FOOTER_AREAS = [("/service-areas/caledon/", "Caledon"), ("/service-areas/bolton/", "Bolton"), ("/service-areas/brampton/", "Brampton"), ("/service-areas/king/", "King"), ("/service-areas/georgetown/", "Georgetown"), ("/service-areas/", "All service areas"), ("/cost-guides/", "Cost guides")]

CHECK = ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" '
         'aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg>')


def faqs_html(faqs):
    return "".join("<details><summary>%s</summary><p>%s</p></details>" % (q, a) for q, a in faqs)


def related_html(items):
    return '<div class="related">%s</div>' % "".join(
        '<a href="%s"><strong>%s</strong><span>%s</span></a>' % (p, t, d) for p, t, d in items)


def service_body(s):
    checks = "".join("<li>%s%s</li>" % (CHECK, c) for c in s["checks"])
    sections = "".join('<h2>%s</h2>%s' % (h, b) for h, b in s["sections"])
    return f'''
  <div class="svc-hero" style="background:var({s["color"]})">
    <div class="wrap">
      <span class="ph-tag">[ Photo: {s["photo"]} ]</span>
      <p class="eyebrow">{s["eyebrow"]}</p>
      <h1 class="h1">{s["h1"]}</h1>
      <p>{s["intro"]}</p>
      <div class="hero-actions" style="justify-content:flex-start"><a class="btn btn-primary" href="/contact/?service={s["form_service"]}">Get a free quote</a><a class="btn btn-ghost" href="tel:+16478922722">Call 647.892.2722</a></div>
    </div>
  </div>
  <section>
    <div class="wrap split">
      <div class="prose">{sections}</div>
      <div>
        <h2 class="h2">Why Oakridge</h2>
        <ul class="checks">{checks}</ul>
        <h2 class="h2" style="margin-top:32px">Common questions</h2>
        {faqs_html(s["faqs"])}
      </div>
    </div>
  </section>
  <section style="padding-top:0">
    <div class="wrap">
      <h2 class="h2">Related services</h2>
      {related_html(s["related"])}
    </div>
  </section>
'''


SERVICES = [
    dict(
        path="/landscaping/interlocking/", parent=("/landscaping/", "Landscaping"), name="Interlocking",
        title="Interlocking Driveways and Patios in Caledon | Oakridge Builds",
        desc="Interlock driveways, patios, walkways and retaining walls in Caledon, Bolton and the GTA, built on a properly excavated and compacted base. Free quotes.",
        color="--land", photo="interlock driveway or patio", eyebrow="Landscaping · Interlocking",
        h1="Interlock driveways and patios in Caledon",
        intro="Driveways, patios, walkways and steps built on a base that's dug, graded and compacted by our own crew, so they stay flat through Ontario winters.",
        form_service="Landscaping",
        sections=[
            ("What we install", "<ul><li>Interlock and paver driveways</li><li>Backyard patios and fire pit areas</li><li>Front walkways, landings and steps</li><li>Retaining walls and garden borders</li><li>Natural stone and armour stone</li><li>Heated driveway options</li></ul>"),
            ("Why interlock fails, and how we prevent it", "<p>Most sunken or heaving interlock fails underneath, not on top. Freeze and thaw moves anything sitting on soft soil or a thin base. We excavate to the right depth for the load, lay and compact the gravel base in layers, and slope the surface so water runs away from your house.</p><p>Because we run our own excavation equipment, the digging is done by the same crew that lays the stone.</p>"),
            ("Driveway or patio?", "<p>Driveways carry vehicle weight and need a deeper base than a patio or walkway. We spec each job for what it will carry and talk you through paver options, colours and borders at the free consultation.</p>"),
        ],
        checks=["Excavation and base work done in-house", "Proper grading and drainage", "Free on-site consultation", "Workmanship warranty <span class=\"flag\">CONFIRM: length</span>"],
        faqs=[
            ("How long does an interlock driveway take?", "Most driveways take several working days, depending on size, base depth, weather and design. We give you a schedule with your quote."),
            ("Can you remove my old asphalt or concrete?", "Yes. We remove and haul away the old surface, then excavate for the new base."),
            ("When should I book for spring?", "Winter is the best time to book. Spring and summer fill up fast, and early bookings get the earliest start dates."),
        ],
        related=[("/cost-guides/interlock-cost-caledon/", "Interlock cost guide", "Typical prices per square foot"), ("/landscaping/decks/", "Decks", "Composite, PVC, cedar and pressure-treated"), ("/landscaping/pergolas/", "Pergolas", "Shade and outdoor living"), ("/site-services/excavation/", "Excavation", "Grading and site prep")],
    ),
    dict(
        path="/landscaping/decks/", parent=("/landscaping/", "Landscaping"), name="Decks",
        title="Deck Builders in Caledon: Composite, PVC and Cedar | Oakridge Builds",
        desc="Custom decks in Caledon and the GTA: composite, PVC, cedar and pressure-treated, with wood, aluminum or glass railings. Permit drawings handled. Free quotes.",
        color="--land", photo="finished deck", eyebrow="Landscaping · Decks",
        h1="Custom decks in Caledon and the GTA",
        intro="Ground-level, raised and multi-level decks with solid footings, clean framing and the railing style you want.",
        form_service="Landscaping",
        sections=[
            ("Decking options", "<ul><li>Composite and PVC (low maintenance)</li><li>Cedar</li><li>Pressure-treated</li><li>Wood, aluminum or glass railings</li><li>Stairs, skirting and built-in lighting</li></ul>"),
            ("Built from the footings up", "<p>A deck is only as good as what holds it up. We set footings below the frost line, frame to code and lay boards with proper spacing for drainage and movement.</p>"),
            ("Permits", "<p>In most GTA municipalities, including Caledon, a deck more than 60 cm (about 24 in) above the ground needs a building permit. We prepare the drawings and handle the application.</p>"),
        ],
        checks=["Footings below the frost line", "Permit drawings and applications handled", "Free on-site consultation", "Workmanship warranty <span class=\"flag\">CONFIRM: length</span>"],
        faqs=[
            ("Composite or wood?", "Composite and PVC cost more up front but need almost no upkeep. Cedar and pressure-treated cost less but need sealing or staining every few years. We'll walk you through both."),
            ("Can you add a pergola or privacy wall?", "Yes. We often build a pergola, privacy screen or lighting into the same project."),
        ],
        related=[("/cost-guides/deck-cost-caledon/", "Deck cost guide", "Wood vs composite prices"), ("/landscaping/pergolas/", "Pergolas", "Shade over your new deck"), ("/landscaping/interlocking/", "Interlocking", "Patios and walkways"), ("/landscaping/", "All landscaping", "Everything we build outdoors")],
    ),
    dict(
        path="/landscaping/pergolas/", parent=("/landscaping/", "Landscaping"), name="Pergolas",
        title="Pergolas and Cabanas in Caledon | Oakridge Builds",
        desc="Custom pergolas, cabanas and outdoor living spaces in Caledon and the GTA, with wood or aluminum-wrapped posts, lighting, TV walls and outdoor kitchens.",
        color="--land", photo="pergola or cabana", eyebrow="Landscaping · Pergolas",
        h1="Pergolas and cabanas built for real use",
        intro="Shade and shelter for your patio or deck, designed around how you use your backyard.",
        form_service="Landscaping",
        sections=[
            ("What we build", "<ul><li>Free-standing and attached pergolas</li><li>Cabanas and covered outdoor rooms</li><li>Wood or aluminum-wrapped posts</li><li>Pine, cedar, aluminum or slat ceilings</li><li>TV walls, lighting and outdoor kitchens</li></ul>"),
            ("Anchored properly", "<p>Pergolas catch wind and snow load. We set proper footings and size the posts and beams for the span, so the structure stays square and solid.</p>"),
        ],
        checks=["Designed with your patio or deck", "Proper footings and framing", "Free on-site consultation"],
        faqs=[
            ("Do I need a permit for a pergola?", "It depends on size, height and whether it has a solid roof. We check with your municipality and handle any permit needed."),
        ],
        related=[("/cost-guides/pergola-cost-caledon/", "Pergola cost guide", "Wood, aluminum and cabanas"), ("/landscaping/decks/", "Decks", "Composite, PVC and cedar"), ("/landscaping/interlocking/", "Interlocking", "Patios under your pergola"), ("/landscaping/", "All landscaping", "Everything we build outdoors")],
    ),
    dict(
        path="/site-services/excavation/", parent=("/site-services/", "Site Services"), name="Excavation",
        title="Excavation Contractor in Caledon | Oakridge Builds",
        desc="Excavation, grading, trenching and site prep in Caledon, Bolton and the GTA. Foundations, lot clearing, drainage and backfill with our own equipment.",
        color="--site", photo="excavator on site", eyebrow="Site Services · Excavation",
        h1="Excavation contractor in Caledon",
        intro="Foundations, grading, trenching and site prep with our own machines and operators, for homeowners, builders and rural properties.",
        form_service="Site Services",
        sections=[
            ("What we dig", "<ul><li>Foundations and basements</li><li>Additions and garden suites</li><li>Lot clearing and grading</li><li>Trenching for services and drainage</li><li>Backfill and soil removal</li><li>Pool and landscape excavation</li></ul>"),
            ("Locates first, every time", "<p>Every dig starts with utility locates so buried lines are marked before a bucket goes in the ground.</p>"),
            ("Our own equipment", "<p>We run our own excavators, so you're not waiting on a rental or a subcontractor's schedule.</p>"),
        ],
        checks=["Own excavators and operators", "Utility locates arranged", "Grading for proper drainage", "Free site visit and quote"],
        faqs=[
            ("Do you work on rural and estate lots?", "Yes. Much of our site work is on larger rural properties around Caledon."),
            ("Can you haul away the soil?", "Yes. We can remove excess soil or keep it on site for grading, depending on your plans."),
        ],
        related=[("/cost-guides/excavation-cost-caledon/", "Excavation cost guide", "Typical job prices"), ("/site-services/septic-systems/", "Septic systems", "Installs and replacements"), ("/site-services/water-and-sewer-lines/", "Water and sewer lines", "Service connections"), ("/landscaping/interlocking/", "Interlocking", "Driveways and patios")],
    ),
    dict(
        path="/site-services/septic-systems/", parent=("/site-services/", "Site Services"), name="Septic systems",
        title="Septic System Installation and Replacement in Caledon | Oakridge Builds",
        desc="New septic systems, tank and leaching bed replacement and repairs in Caledon and nearby rural areas. Design and permit coordination included. Free quotes.",
        color="--site", photo="septic tank or bed install", eyebrow="Site Services · Septic",
        h1="Septic system installation in Caledon",
        intro="New septic systems, replacements and repairs for rural homes, from design and permits to installation and final inspection.",
        form_service="Site Services",
        sections=[
            ("What we do", "<ul><li>New septic tank installation</li><li>Leaching bed (tile field) installation and replacement</li><li>Full system replacement and upgrades</li><li>Repairs and line work</li><li>Design and permit coordination</li></ul>"),
            ("How a septic job works", "<p>Every system starts with a design based on your lot, soil and home size. We coordinate the design and permit with the municipality, install the tank and bed, and have the system inspected before backfilling and restoring the area.</p>"),
            ("Signs your system needs attention", "<ul><li>Slow drains or gurgling pipes</li><li>Soggy ground or strong grass growth over the bed</li><li>Sewage smells outside</li><li>Backups into the house</li></ul><p>If you're seeing these, call before it gets worse. A failing bed is usually cheaper to deal with early.</p>"),
        ],
        checks=["Design and permits coordinated", "Own excavation equipment", "Inspection before backfill", "Site restored after install"],
        faqs=[
            ("How much does a new septic system cost?", "It depends on your lot, soil, the type of system and the size of your home. We give you a written quote after a site visit. <span class=\"flag\">CONFIRM: starting price, if you want one shown</span>"),
            ("How long does a septic install take?", "The install itself usually takes days, not weeks. Design and permit approval take longer, so it pays to start early."),
            ("Do you install systems for new builds?", "Yes. We handle septic for new custom homes, additions and garden suites."),
        ],
        related=[("/cost-guides/septic-system-cost-ontario/", "Septic cost guide", "Conventional, raised and tertiary"), ("/site-services/excavation/", "Excavation", "Site prep and grading"), ("/site-services/water-and-sewer-lines/", "Water and sewer lines", "Service connections"), ("/blog/signs-your-septic-system-needs-attention/", "Blog: 5 septic warning signs", "What to watch for")],
    ),
    dict(
        path="/site-services/water-and-sewer-lines/", parent=("/site-services/", "Site Services"), name="Water and sewer lines",
        title="Water Main and Sewer Line Installation in Caledon | Oakridge Builds",
        desc="Water service and sewer lateral installation, replacement and repair in Caledon and the GTA. We dig, lay, connect and restore. Free quotes.",
        color="--site", photo="water or sewer line trench", eyebrow="Site Services · Water and sewer",
        h1="Water main and sewer line connections",
        intro="New water service and sewer connections, replacements and repairs, from the street or well to your home.",
        form_service="Site Services",
        sections=[
            ("What we do", "<ul><li>New water service connections</li><li>Sewer lateral installation and replacement</li><li>Line repairs and upgrades</li><li>Connections for new builds, additions and garden suites</li></ul>"),
            ("From locates to restoration", "<p>We arrange locates, dig and lay the lines, make the connections, and restore the area once inspections pass.</p>"),
        ],
        checks=["Own excavation equipment", "Locates and inspections arranged", "Site restored after the work"],
        faqs=[
            ("Can you connect my home to city water and sewer?", "Yes. We dig, lay and connect the service lines, then restore the area once inspections pass."),
            ("Do you replace old or collapsed sewer lines?", "Yes. We replace damaged laterals and can upgrade old pipe while the trench is open."),
        ],
        related=[("/cost-guides/water-sewer-line-cost-ontario/", "Water and sewer cost guide", "Typical replacement prices"), ("/site-services/excavation/", "Excavation", "Trenching and site prep"), ("/site-services/septic-systems/", "Septic systems", "For rural properties"), ("/luxury-builds/", "Luxury Builds", "Custom homes and garden suites")],
    ),
]

TOWNS = [
    dict(
        path="/service-areas/caledon/", name="Caledon",
        title="Landscaping, Excavation and Septic in Caledon, ON | Oakridge Builds",
        desc="Oakridge Builds serves Caledon, Bolton, Caledon East, Palgrave, Inglewood and Alton with interlocking, decks, excavation, septic systems and custom builds.",
        h1="Landscaping and site services in Caledon",
        intro="From interlock driveways in Bolton to septic beds on country lots near Alton, we build across the Town of Caledon.",
        communities=["Bolton", "Caledon East", "Caledon Village", "Palgrave", "Inglewood", "Alton", "Cheltenham", "Belfountain", "Mono Mills", "Terra Cotta"],
        body_sections=[
            ("Site services for rural Caledon", "<p>Many Caledon homes sit on larger lots with private septic systems and wells. We handle the groundwork these properties need: <a href=\"/site-services/excavation/\">excavation and grading</a>, <a href=\"/site-services/septic-systems/\">septic system installs and replacements</a>, and <a href=\"/site-services/water-and-sewer-lines/\">water and sewer line connections</a>.</p>"),
            ("Landscaping that stands up to Caledon winters", "<p>Hills, clay soil and hard freezes are tough on outdoor work. Our <a href=\"/landscaping/interlocking/\">interlocking</a>, <a href=\"/landscaping/decks/\">decks</a> and <a href=\"/landscaping/pergolas/\">pergolas</a> start with proper excavation and drainage, so they stay level and solid.</p>"),
            ("Permits in Caledon", "<p>Decks, additions, garden suites and septic systems often need permits from the Town of Caledon. We prepare drawings and coordinate applications so you don't have to.</p>"),
        ],
    ),
]

BLOG = [
    dict(
        slug="signs-your-septic-system-needs-attention", date="2026-12-03",
        title="5 Signs Your Septic System Needs Attention | Oakridge Builds",
        desc="Slow drains, soggy ground, smells and backups: the warning signs of a failing septic system and what to do about them, from a Caledon septic installer.",
        h1="5 signs your septic system needs attention", tag="Site Services",
        body="""<p>If your home is on a septic system, catching problems early can save you a lot of money and mess. Here are the five signs we see most often on rural properties around Caledon.</p>
<h2>1. Slow drains everywhere</h2><p>One slow sink is usually a clog. Slow drains across the whole house often mean the tank is full or the leaching bed isn't taking water.</p>
<h2>2. Gurgling pipes</h2><p>Gurgling in drains or toilets can mean air is trapped because wastewater can't flow out properly.</p>
<h2>3. Soggy ground or extra-green grass over the bed</h2><p>Wet spots or unusually lush grass over the leaching bed, especially in dry weather, can mean wastewater is surfacing instead of soaking in.</p>
<h2>4. Sewage smells outside</h2><p>A properly working system shouldn't smell. Odours near the tank or bed are a warning.</p>
<h2>5. Backups into the house</h2><p>This is the most urgent sign. Stop using water where you can and call for help.</p>
<h2>What to do next</h2><p>Start by having the tank pumped and inspected. If the bed is failing, it may need repair or replacement. We handle <a href="/site-services/septic-systems/">septic installations and replacements</a> across Caledon, from design and permits to final inspection.</p>""",
    ),
    dict(
        slug="interlock-driveway-that-lasts", date="2026-12-03",
        title="How to Get an Interlock Driveway That Lasts in Ontario | Oakridge Builds",
        desc="Why interlock driveways sink and heave, and what a proper base, compaction and drainage look like. Advice from a Caledon landscaping crew.",
        h1="How to get an interlock driveway that lasts in Ontario", tag="Landscaping",
        body="""<p>Interlock looks great when it's new. Whether it still looks great in ten years depends mostly on what you can't see: the base underneath.</p>
<h2>Why driveways sink and heave</h2><p>Ontario's freeze and thaw cycles move water in the ground. If the base is too thin, poorly compacted or holding water, the pavers shift, sink or lift.</p>
<h2>What a proper base looks like</h2><ul><li>Excavation deep enough for vehicle weight, not just foot traffic</li><li>Gravel laid and compacted in layers, not all at once</li><li>A slope that moves water away from the house and garage</li><li>Solid edge restraints so the pavers can't spread</li></ul>
<h2>Questions to ask your contractor</h2><ul><li>How deep will you excavate?</li><li>How will you compact the base, and in how many layers?</li><li>Where will the water go?</li></ul>
<h2>Book early</h2><p>Spring fills up fast. Booking a consultation over the winter gets you an early start date. See our <a href="/landscaping/interlocking/">interlocking services in Caledon</a>.</p>""",
    ),
]


def service_page(s):
    crumbs = [("/", "Home"), s["parent"], (s["path"], s["name"])]
    return dict(path=s["path"], title=s["title"], desc=s["desc"], body=service_body(s),
                service=s["name"], faqs=s["faqs"], crumbs=crumbs)


def town_page(t):
    secs = "".join("<h2>%s</h2>%s" % (h, b) for h, b in t["body_sections"])
    comm = "".join("<li>%s</li>" % c for c in t["communities"])
    body = f'''
  <div class="hero"><div class="wrap">
    <p class="eyebrow">Service area</p>
    <h1 class="h1">{t["h1"]}</h1>
    <p class="lead">{t["intro"]}</p>
    <div class="hero-actions"><a class="btn btn-primary" href="/contact/">Get a free quote</a><a class="btn btn-ghost" href="tel:+16478922722">Call 647.892.2722</a></div>
  </div></div>
  <section style="padding-top:24px">
    <div class="wrap split">
      <div class="prose">{secs}</div>
      <div>
        <h2 class="h2">Communities we serve in {t["name"]}</h2>
        <ul class="areas">{comm}</ul>
        <h2 class="h2" style="margin-top:32px">Services in {t["name"]}</h2>
        {related_html(t.get("related") or [("/landscaping/interlocking/", "Interlocking", "Driveways, patios, walkways"), ("/landscaping/decks/", "Decks", "Composite, PVC and cedar"), ("/site-services/excavation/", "Excavation", "Grading and site prep"), ("/site-services/septic-systems/", "Septic systems", "Installs and replacements")])}
      </div>
    </div>
  </section>
  <section style="padding-top:0"><div class="wrap">
    <h2 class="h2">Recent {t["name"]} projects</h2>
    <p class="note" style="margin-top:8px">[ Add 3 to 6 project photos from {t["name"]} jobs, each with a one-line caption naming the community. ] <span class="flag">CONFIRM</span></p>
  </div></section>
'''
    return dict(path=t["path"], title=t["title"], desc=t["desc"], body=body,
                crumbs=[("/", "Home"), ("/service-areas/", "Service Areas"), (t["path"], t["name"])])


def areas_hub():
    import towns as T
    slugs = {"Caledon": "caledon"}
    slugs.update({t["name"]: t["slug"] for t in T.TOWNS})
    towns = "".join('<li><a href="/service-areas/%s/">%s</a></li>' % (slugs[a], a) if a in slugs else "<li>%s</li>" % a for a in AREAS_SERVED)
    body = f'''
  <div class="hero"><div class="wrap">
    <p class="eyebrow">Service areas</p>
    <h1 class="h1">Where we work</h1>
    <p class="lead">We're based in Caledon and work across the surrounding towns and the GTA. Not sure if we cover you? Call and ask.</p>
  </div></div>
  <section style="padding-top:16px"><div class="wrap">
    <ul class="areas" style="justify-content:center">{towns}</ul>
    <p class="note" style="margin-top:14px;text-align:center">Not on the list? We often travel further for larger site services and custom build projects.</p>
  </div></section>
'''
    return dict(path="/service-areas/", title="Service Areas: Caledon, Bolton, Brampton and the GTA | Oakridge Builds",
                desc="Oakridge Builds provides landscaping, excavation, septic and custom builds in Caledon, Bolton, Brampton, King, Orangeville, Georgetown, Mississauga, Vaughan and Richmond Hill.",
                body=body, crumbs=[("/", "Home"), ("/service-areas/", "Service Areas")])


def blog_index():
    cards = "".join(f'''<article class="offer-card"><div class="ph">[ Post photo ]</div><div class="body"><small class="eyebrow" style="font-size:12px">{b["tag"]}</small><h3><a href="/blog/{b["slug"]}/">{b["h1"]}</a></h3><a class="more" href="/blog/{b["slug"]}/">Read more →</a></div></article>''' for b in BLOG)
    body = f'''
  <section><div class="wrap">
    <p class="eyebrow">Blog</p>
    <h1 class="h1" style="margin-top:8px">Tips and project stories</h1>
    <p class="lead" style="margin-top:12px">Practical advice on landscaping, site work and building in Caledon and the GTA.</p>
    <div class="offer">{cards}</div>
  </div></section>
'''
    return dict(path="/blog/", title="Blog: Landscaping and Site Work Tips | Oakridge Builds",
                desc="Advice on interlock, decks, septic systems and excavation from Oakridge Builds in Caledon, Ontario.",
                body=body, crumbs=[("/", "Home"), ("/blog/", "Blog")])


def blog_post(b):
    body = f'''
  <section><div class="wrap prose">
    <p class="eyebrow">{b["tag"]}</p>
    <h1 class="h1" style="margin:8px 0 18px">{b["h1"]}</h1>
    {b["body"]}
    <p style="margin-top:24px"><a class="btn btn-primary" href="/contact/">Get a free quote</a></p>
  </div></section>
'''
    return dict(path="/blog/%s/" % b["slug"], title=b["title"], desc=b["desc"], body=body, h1=b["h1"],
                article=b["date"], crumbs=[("/", "Home"), ("/blog/", "Blog"), ("/blog/%s/" % b["slug"], b["h1"])])


def all_pages():
    pages = [
        dict(path="/", src="index.html",
             title="Oakridge Builds | Landscaping and Site Services in Caledon and the GTA",
             desc="HCRA licensed builder in Caledon: interlocking, decks and pergolas, excavation, septic systems, water and sewer lines, and custom homes. Free quotes."),
        dict(path="/landscaping/", src="landscaping.html",
             title="Landscaping in Caledon: Interlock, Decks and Pergolas | Oakridge Builds",
             desc="Interlock driveways and patios, decks and pergolas in Caledon and the GTA, built on a proper base by our own crew. Free on-site consultation.",
             service="Landscaping", crumbs=[("/", "Home"), ("/landscaping/", "Landscaping")]),
        dict(path="/site-services/", src="site-services.html",
             title="Excavation, Septic and Water/Sewer Lines in Caledon | Oakridge Builds",
             desc="Excavation, septic system installation and water and sewer line connections in Caledon and the GTA, with our own equipment. Free site visits.",
             service="Site services", crumbs=[("/", "Home"), ("/site-services/", "Site Services")]),
        dict(path="/luxury-builds/", src="luxury-builds.html",
             title="Custom Homes, Additions and Garden Suites | Oakridge Builds",
             desc="Custom homes, additions and garden suites in Caledon and the GTA from an HCRA licensed builder that does its own site work.",
             service="Custom home building", crumbs=[("/", "Home"), ("/luxury-builds/", "Luxury Builds")]),
        dict(path="/about/", src="about.html", title="About Oakridge Builds | Caledon Builder",
             desc="Oakridge Builds is an HCRA licensed builder in Caledon. One crew for excavation, servicing, landscaping and building.",
             crumbs=[("/", "Home"), ("/about/", "About")]),
        dict(path="/contact/", src="contact.html", title="Get a Free Quote | Oakridge Builds",
             desc="Request a free quote for landscaping, excavation, septic or custom builds in Caledon and the GTA. Call 647.892.2722.",
             no_band=True, crumbs=[("/", "Home"), ("/contact/", "Free quote")]),
        dict(path="/privacy/", src="privacy.html", title="Privacy Policy | Oakridge Builds",
             desc="How Oakridge Builds collects, uses and protects personal information from quote requests and ad forms.",
             no_band=True, crumbs=[("/", "Home"), ("/privacy/", "Privacy policy")]),
        dict(path="/thanks/", src="thanks.html", title="Thanks | Oakridge Builds", desc="Thanks for your request.",
             no_band=True, noindex=True),
        dict(path="/", file="404.html", src="404.html", title="Page not found | Oakridge Builds",
             desc="Page not found.", noindex=True),
    ]
    pages += [service_page(s) for s in SERVICES]
    pages.append(areas_hub())
    import towns as T
    pages += [town_page(t) for t in TOWNS + T.as_content()]
    pages.append(blog_index())
    pages += [blog_post(b) for b in BLOG]
    import costs, projects
    pages += costs.pages()
    pages += projects.pages()
    return pages
