"""Cost guide pages: "How much does X cost in Caledon?"

People search prices a lot, and a starting price filters out tire-kickers.
Every number here is a typical Ontario range. CONFIRM each one with Balraj before launch.
"""
from content import faqs_html, related_html, CHECK

FLAG = ' <span class="flag">CONFIRM</span>'

GUIDES = [
    dict(
        slug="interlock-cost-caledon", service="/landscaping/interlocking/", service_name="Interlocking",
        form="Landscaping", tag="Landscaping",
        title="How Much Does Interlock Cost in Caledon? (2027 Prices) | Oakridge Builds",
        desc="Typical 2027 prices for interlock driveways, patios and walkways in Caledon and the GTA, what drives the cost, and how to get an accurate quote.",
        h1="How much does interlock cost in Caledon?",
        answer="Most interlock driveways and patios in Caledon land between <strong>$25 and $50 per square foot</strong> installed. A typical two-car driveway runs about <strong>$18,000 to $35,000</strong>.",
        table=[("Patio or walkway (300 sq ft)", "$8,000 to $15,000"),
               ("Two-car driveway (700 sq ft)", "$18,000 to $35,000"),
               ("Large driveway with borders and apron (1,200 sq ft)", "$30,000 to $60,000"),
               ("Retaining wall, per linear foot", "$80 to $200")],
        drivers=["How much digging and base the site needs. Driveways need a deeper base than patios.",
                 "Paver style. Premium and natural stone cost more than standard concrete pavers.",
                 "Removing an old asphalt or concrete driveway.",
                 "Curves, borders, inlays, steps and walls.",
                 "Drainage work, like regrading or adding a catch basin.",
                 "Access for equipment and how far material has to travel."],
        faqs=[("Is interlock more expensive than asphalt?", "Yes, usually two to three times the upfront cost. Interlock lasts longer, can be repaired one section at a time, and adds more to a home's value."),
              ("Why do quotes vary so much?", "Mostly because of the base. A cheap quote often means a thinner base or less compaction, which is why some driveways sink within a few years."),
              ("When should I book?", "Book over the winter for a spring start. The season fills up fast.")],
    ),
    dict(
        slug="deck-cost-caledon", service="/landscaping/decks/", service_name="Decks",
        form="Landscaping", tag="Landscaping",
        title="How Much Does a Deck Cost in Caledon? Composite vs Wood | Oakridge Builds",
        desc="2027 deck prices in Caledon and the GTA for pressure-treated, cedar and composite decks, plus railings, stairs and permits.",
        h1="How much does a deck cost in Caledon?",
        answer="A new deck in Caledon usually costs <strong>$45 to $70 per square foot</strong> in pressure-treated wood and <strong>$75 to $120 per square foot</strong> in composite or PVC, including railings.",
        table=[("Pressure-treated deck (300 sq ft)", "$13,500 to $21,000"),
               ("Cedar deck (300 sq ft)", "$17,000 to $27,000"),
               ("Composite deck (300 sq ft)", "$22,500 to $36,000"),
               ("Glass or aluminum railing, per linear foot", "$150 to $350")],
        drivers=["Decking material: pressure-treated, cedar, composite or PVC.",
                 "Height. Raised decks need bigger footings, more framing and usually a permit.",
                 "Railing style: wood, aluminum or glass.",
                 "Stairs, landings and built-in benches or planters.",
                 "Lighting and skirting.",
                 "Removing an old deck."],
        faqs=[("Is composite worth the extra cost?", "For most families, yes. It costs more upfront but needs no staining or sealing, and it doesn't splinter or rot."),
              ("Do I need a permit for a deck in Caledon?", "Usually yes if the deck is more than 60 cm (about 2 feet) off the ground or attached to the house. We prepare the drawings and handle the application."),
              ("How long does a deck take?", "Most decks take one to two weeks on site once permits are in place.")],
    ),
    dict(
        slug="pergola-cost-caledon", service="/landscaping/pergolas/", service_name="Pergolas",
        form="Landscaping", tag="Landscaping",
        title="How Much Does a Pergola Cost in Caledon? | Oakridge Builds",
        desc="Typical prices for wood and aluminum pergolas and cabanas in Caledon and the GTA, and what changes the cost.",
        h1="How much does a pergola cost in Caledon?",
        answer="A custom wood pergola in Caledon typically costs <strong>$8,000 to $25,000</strong>. Aluminum louvered pergolas and full cabanas with a roof, lighting and power usually run <strong>$20,000 to $60,000</strong> or more.",
        table=[("Wood pergola, about 12 by 14 ft", "$8,000 to $15,000"),
               ("Large wood pergola with ceiling and lighting", "$15,000 to $25,000"),
               ("Aluminum louvered pergola", "$20,000 to $45,000"),
               ("Cabana with roof, power and TV wall", "$35,000 to $60,000+")],
        drivers=["Size and post material: pressure-treated, cedar or aluminum-wrapped.",
                 "Open slats or a solid or louvered roof.",
                 "Footings and whether it sits on a deck or a patio.",
                 "Electrical: lighting, heaters, fans and outlets.",
                 "Add-ons like privacy walls, a TV wall or an outdoor kitchen."],
        faqs=[("Do you build pergolas on their own?", "Yes, though most of our pergolas are part of a bigger backyard project with a deck or interlock patio. Our landscaping projects start at $10,000."),
              ("Do I need a permit for a pergola?", "Smaller open pergolas often don't. Larger structures and ones with a solid roof may need a permit. We'll check with the Town for your project.")],
    ),
    dict(
        slug="septic-system-cost-ontario", service="/site-services/septic-systems/", service_name="Septic systems",
        form="Site services", tag="Site Services",
        title="How Much Does a Septic System Cost in Ontario? (Caledon 2027) | Oakridge Builds",
        desc="2027 costs for new and replacement septic systems in Caledon and Ontario: conventional beds, raised beds and tertiary systems, plus permits and design.",
        h1="How much does a septic system cost in Ontario?",
        answer="A conventional septic system in the Caledon area usually costs <strong>$25,000 to $45,000</strong> installed. Raised beds and tertiary treatment systems for tough soil or small lots often run <strong>$40,000 to $70,000</strong>.",
        table=[("Conventional system (tank and in-ground bed)", "$25,000 to $45,000"),
               ("Raised or partially raised bed", "$35,000 to $55,000"),
               ("Tertiary treatment system", "$45,000 to $70,000+")],
        drivers=["Soil and percolation test results. Clay and high water tables often mean a raised bed.",
                 "Size of the home: number of bedrooms and fixture units.",
                 "Lot size, slope and distance from wells and water.",
                 "Removing or decommissioning the old system.",
                 "Restoring the lawn and landscaping afterward.",
                 "Design, permit and inspection fees."],
        faqs=[("How long does a septic system last?", "A well maintained system often lasts 20 to 30 years. Pump the tank every three to five years to get the most out of it."),
              ("Do I need a permit to replace a septic system?", "Yes. In Ontario septic systems need a permit under the Building Code. We handle the design, permit and inspections."),
              ("What's the smallest site services job you take?", "Our site services projects generally start at $25,000.")],
    ),
    dict(
        slug="excavation-cost-caledon", service="/site-services/excavation/", service_name="Excavation",
        form="Site services", tag="Site Services",
        title="How Much Does Excavation Cost in Caledon? | Oakridge Builds",
        desc="Typical excavation and grading costs in Caledon and the GTA for new homes, additions, pools and drainage, and how to keep the price down.",
        h1="How much does excavation cost in Caledon?",
        answer="Most residential excavation jobs we do in Caledon run <strong>$25,000 to $80,000</strong>. Digging a full basement for a new custom home is often <strong>$40,000 to $100,000+</strong> once hauling and backfill are included.",
        table=[("Lot grading and drainage", "$25,000 to $45,000"),
               ("Addition or garden suite foundation", "$25,000 to $50,000"),
               ("Full basement for a new home", "$40,000 to $100,000+"),
               ("Trucking soil off site, per load", "$300 to $700")],
        drivers=["How much soil comes out, and whether it can stay on site or has to be trucked away.",
                 "Rock, clay or a high water table.",
                 "Access for machines and how close you are to the house, trees and property lines.",
                 "Shoring, dewatering or drainage that the dig needs.",
                 "Backfill and final grading."],
        faqs=[("Why do you do your own excavation?", "Owning our equipment means no waiting on a subcontractor and one crew responsible for the whole job, from the first dig to the final grade."),
              ("Can you reuse the soil on my property?", "Often, yes. Keeping clean fill on site for grading can save a lot on trucking costs.")],
    ),
    dict(
        slug="water-sewer-line-cost-ontario", service="/site-services/water-and-sewer-lines/", service_name="Water and sewer lines",
        form="Site services", tag="Site Services",
        title="How Much Does Water and Sewer Line Replacement Cost in Ontario? | Oakridge Builds",
        desc="Typical costs to install or replace a water service or sewer line in Caledon and the GTA, including connections to the town main.",
        h1="How much does water or sewer line replacement cost?",
        answer="Replacing or installing a water or sewer line to a house usually costs <strong>$25,000 to $50,000</strong>. Long rural runs and new connections to a town main can run higher.",
        table=[("Water service replacement (house to property line)", "$25,000 to $40,000"),
               ("Sewer lateral replacement", "$25,000 to $45,000"),
               ("Water and sewer together, same trench", "$35,000 to $60,000"),
               ("New connection to the town main", "Quoted per site")],
        drivers=["Length and depth of the trench. Lines must sit below the frost line.",
                 "Digging through a driveway, interlock or landscaping and restoring it after.",
                 "Pipe size and material.",
                 "Town permits, road cut fees and inspections.",
                 "Rock or a high water table."],
        faqs=[("What are signs my water or sewer line needs replacing?", "Low water pressure, rusty water, repeated backups, sewage smells or soggy spots in the lawn are common signs. Older homes with lead or galvanized pipe often need a new water service."),
              ("Can you do the water and sewer at the same time?", "Yes, and it usually saves money because we dig one trench instead of two.")],
    ),
]


def guide_page(g):
    rows = "".join("<tr><td>%s</td><td><strong>%s</strong></td></tr>" % r for r in g["table"])
    drivers = "".join("<li>%s</li>" % d for d in g["drivers"])
    others = [("/cost-guides/%s/" % o["slug"], o["h1"].replace("How much does ", "").replace(" cost in Caledon?", "").replace(" cost in Ontario?", "").replace(" cost?", "").capitalize() + " cost", o["tag"])
              for o in GUIDES if o["slug"] != g["slug"] and o["tag"] == g["tag"]]
    body = f'''
  <section><div class="wrap split">
    <div class="prose">
      <p class="eyebrow">Cost guide · {g["tag"]}</p>
      <h1 class="h1" style="margin:8px 0 18px">{g["h1"]}</h1>
      <p class="lead">{g["answer"]}{FLAG}</p>
      <h2>Typical prices in Caledon and the GTA</h2>
      <table class="cost-table"><thead><tr><th>Project</th><th>Typical range</th></tr></thead><tbody>{rows}</tbody></table>
      <p class="note">Prices include materials and labour, before HST. Every property is different, so these are ranges, not quotes.{FLAG}</p>
      <h2>What changes the price</h2>
      <ul>{drivers}</ul>
      <h2>Getting an accurate price</h2>
      <p>The only way to get a real number is a site visit. We look at access, soil, drainage and what you want built, then give you a written quote with no surprises. See our <a href="{g["service"]}">{g["service_name"].lower()} services</a>.</p>
      <p style="margin-top:20px"><a class="btn btn-primary" href="/contact/?service={g["form"]}">Book a site visit</a></p>
    </div>
    <div>
      <h2 class="h2">Common questions</h2>
      {faqs_html(g["faqs"])}
      <h2 class="h2" style="margin-top:32px">More cost guides</h2>
      {related_html(others + [("/cost-guides/", "All cost guides", "Landscaping and site services")])}
    </div>
  </div></section>
'''
    return dict(path="/cost-guides/%s/" % g["slug"], title=g["title"], desc=g["desc"], body=body,
                faqs=g["faqs"], crumbs=[("/", "Home"), ("/cost-guides/", "Cost guides"), ("/cost-guides/%s/" % g["slug"], g["service_name"])])


def guides_hub():
    items = [("/cost-guides/%s/" % g["slug"], g["service_name"], g["h1"]) for g in GUIDES]
    body = f'''
  <section><div class="wrap">
    <p class="eyebrow">Cost guides</p>
    <h1 class="h1" style="margin-top:8px">What does it cost?</h1>
    <p class="lead" style="margin-top:12px">Honest price ranges for the work we do most in Caledon and the GTA, so you can plan before you call.</p>
    {related_html(items)}
  </div></section>
'''
    return dict(path="/cost-guides/", title="Cost Guides: Interlock, Decks, Septic and Excavation Prices | Oakridge Builds",
                desc="Typical 2027 prices for interlock, decks, pergolas, septic systems, excavation and water and sewer lines in Caledon and the GTA.",
                body=body, crumbs=[("/", "Home"), ("/cost-guides/", "Cost guides")])


def pages():
    return [guides_hub()] + [guide_page(g) for g in GUIDES]
