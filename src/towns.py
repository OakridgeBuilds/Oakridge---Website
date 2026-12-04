"""Town pages beyond Caledon. Each one is written for that town so Google doesn't see copies.

Town list confirmed by Balraj 2026-12-03.
"""

L = {
    "interlock": ("/landscaping/interlocking/", "Interlocking", "Driveways, patios, walkways"),
    "decks": ("/landscaping/decks/", "Decks", "Composite, PVC and cedar"),
    "pergolas": ("/landscaping/pergolas/", "Pergolas", "Shade and outdoor living"),
    "excavation": ("/site-services/excavation/", "Excavation", "Grading and site prep"),
    "septic": ("/site-services/septic-systems/", "Septic systems", "Installs and replacements"),
    "water": ("/site-services/water-and-sewer-lines/", "Water and sewer lines", "Service connections"),
    "luxury": ("/luxury-builds/", "Garden suites and additions", "Custom builds"),
}
RURAL = [L["septic"], L["excavation"], L["interlock"], L["decks"]]
URBAN = [L["interlock"], L["decks"], L["water"], L["luxury"]]


def a(key, text):
    return '<a href="%s">%s</a>' % (L[key][0], text)


TOWNS = [
    dict(slug="bolton", name="Bolton", related=[L["interlock"], L["decks"], L["pergolas"], L["water"]],
         title="Interlock, Decks and Landscaping in Bolton, ON | Oakridge Builds",
         desc="Interlock driveways, decks, pergolas and water and sewer work in Bolton, Ontario from a Caledon-based crew with its own equipment.",
         h1="Landscaping and site work in Bolton",
         intro="Bolton is just down the road from us. We build interlock driveways, decks and backyards across town, from the older streets near the core to the newer subdivisions in the north and south hills.",
         communities=["Bolton North Hill", "Bolton South Hill", "Bolton East", "Bolton West", "Downtown Bolton", "Humber Station", "Palgrave"],
         sections=[
             ("Driveways and backyards for Bolton homes", "<p>Many Bolton subdivisions are now 20 to 30 years old, and the original asphalt and builder-grade patios are wearing out. We replace them with %s and %s built on a proper base for Bolton's clay soil.</p>" % (a("interlock", "interlock driveways and patios"), a("decks", "low-maintenance composite decks"))),
             ("Outdoor living", "<p>Bolton backyards are big enough for more than a patio. We add %s, outdoor kitchens and lighting so the yard gets used from spring to fall.</p>" % a("pergolas", "pergolas and cabanas")),
             ("Water and sewer lines", "<p>Older Bolton homes often need a new water service or sewer lateral. We dig, replace and restore the driveway or lawn ourselves. See %s.</p>" % a("water", "water and sewer line replacement")),
         ]),
    dict(slug="palgrave", name="Palgrave", related=RURAL,
         title="Septic, Excavation and Landscaping in Palgrave, ON | Oakridge Builds",
         desc="Septic systems, excavation, grading, interlock and decks for country properties in Palgrave and the Caledon hills.",
         h1="Septic, excavation and landscaping in Palgrave",
         intro="Palgrave is part of the Town of Caledon, in the hills northwest of Bolton. Most homes here sit on larger country lots with private septic systems and wells, which is exactly the kind of work our crew does every week.",
         communities=["Palgrave village", "Palgrave Estates", "Mono Mills", "Albion Hills", "Caledon East"],
         sections=[
             ("Septic systems on country lots", "<p>Rolling hills, sandy pockets and clay all show up around Palgrave. We design and install %s to suit the soil, including raised beds where needed, and handle the permits.</p>" % a("septic", "new and replacement septic systems")),
             ("Excavation and grading", "<p>Long driveways, drainage problems and new outbuildings all start with %s. We use our own machines, so there's no waiting on a subcontractor.</p>" % a("excavation", "excavation and grading")),
             ("Landscaping for estate homes", "<p>We build %s and %s sized for larger properties.</p>" % (a("interlock", "interlock driveways"), a("decks", "decks"))),
         ]),
    dict(slug="brampton", name="Brampton", related=URBAN,
         title="Interlock, Decks and Garden Suites in Brampton, ON | Oakridge Builds",
         desc="Interlock driveways, decks, water and sewer line replacement and garden suites in Brampton from an HCRA licensed builder.",
         h1="Interlock, decks and garden suites in Brampton",
         intro="We work across Brampton, from Mount Pleasant and Castlemore to Springdale and Heart Lake. Most of our Brampton jobs are driveways, backyards and the groundwork for garden suites.",
         communities=["Castlemore", "Springdale", "Mount Pleasant", "Heart Lake", "Bram East", "Credit Valley", "Downtown Brampton", "Sandringham-Wellington"],
         sections=[
             ("Interlock driveways", "<p>A wider %s is one of the most common upgrades we do in Brampton. We check the city's driveway width rules for your lot before we start.</p>" % a("interlock", "interlock driveway")),
             ("Garden suites and additions", "<p>Brampton allows garden suites on many residential lots. The city's 2026 design guidelines list a maximum of <strong>100 m² (about 1,076 sq ft)</strong> on a lot with a detached house, and 50 m² (538 sq ft) on other lots, with height capped at 6 m or the height of your house. <span class=\"flag\">CONFIRM</span> We check the current zoning for your lot before design starts, then handle the full job, including %s, servicing and the build itself. See %s.</p>" % (a("excavation", "excavation"), a("luxury", "garden suites and additions"))),
             ("Water and sewer upgrades", "<p>Adding a suite or a bathroom can mean a bigger %s. We dig, connect and restore the yard.</p>" % a("water", "water or sewer line")),
         ]),
    dict(slug="king", name="King", related=RURAL,
         title="Septic, Excavation and Landscaping in King Township | Oakridge Builds",
         desc="Septic installs, excavation and estate landscaping in King City, Nobleton, Schomberg and King Township.",
         h1="Septic, excavation and landscaping in King Township",
         intro="King Township is full of estate properties and country lots. We handle the groundwork and the landscaping, from septic and excavation to interlock and decks.",
         communities=["King City", "Nobleton", "Schomberg", "Kettleby", "Laskay", "Pottageville", "Snowball"],
         sections=[
             ("Septic systems", "<p>Much of King is on private septic, and parts of the township sit on the Oak Ridges Moraine, where rules are stricter. We design and install %s that meet them.</p>" % a("septic", "septic systems")),
             ("Excavation for estate lots", "<p>Long driveways, grading, pools and new builds all need %s done right. We bring our own equipment.</p>" % a("excavation", "proper excavation")),
             ("Landscaping", "<p>We build %s and %s sized for larger King properties.</p>" % (a("interlock", "interlock driveways and patios"), a("decks", "decks"))),
             ("Garden suites", "<p>On King's rural lots, a detached additional unit can be up to <strong>85 m² (about 915 sq ft)</strong> or half the size of the main house, whichever is smaller. Height is generally capped at 4.5 m, or 7 m in Rural Residential zones. We'll check what your lot allows. See %s.</p>" % a("luxury", "garden suites")),
         ]),
    dict(slug="orangeville", name="Orangeville", related=RURAL,
         title="Landscaping, Excavation and Septic in Orangeville, ON | Oakridge Builds",
         desc="Interlock, decks, excavation and septic systems in Orangeville and the surrounding Dufferin County area.",
         h1="Landscaping and site services in Orangeville",
         intro="We work in Orangeville and the country properties around it. In town it's mostly driveways and backyards. Outside town it's septic and excavation.",
         communities=["Orangeville", "Grand Valley", "Amaranth", "East Garafraxa", "Hockley"],
         sections=[
             ("In town", "<p>%s and %s built to handle Orangeville winters, which run colder and snowier than the GTA.</p>" % (a("interlock", "Interlock driveways"), a("decks", "decks"))),
             ("Country properties", "<p>Outside town, most homes are on septic. We install and replace %s and do the %s for new buildings and drainage.</p>" % (a("septic", "septic systems"), a("excavation", "excavation"))),
         ]),
    dict(slug="mono", name="Mono", related=RURAL,
         title="Septic, Excavation and Landscaping in Mono, ON | Oakridge Builds",
         desc="Septic systems, excavation, grading and landscaping for country homes in the Town of Mono and Hockley Valley.",
         h1="Septic, excavation and landscaping in Mono",
         intro="Mono is almost all country lots, which means septic systems, long driveways and plenty of grading. That's the work our crew knows best.",
         communities=["Mono Centre", "Hockley Valley", "Camilla", "Cardwell", "Mono Mills"],
         sections=[
             ("Septic systems", "<p>Hilly ground and the Niagara Escarpment make septic design tricky in parts of Mono. We handle %s from soil testing to final inspection.</p>" % a("septic", "septic installs and replacements")),
             ("Excavation and grading", "<p>%s for new homes, additions, outbuildings and drainage fixes.</p>" % a("excavation", "Excavation")),
             ("Landscaping", "<p>%s and %s for country homes.</p>" % (a("interlock", "Interlock"), a("decks", "decks"))),
         ]),
    dict(slug="vaughan", name="Vaughan", related=URBAN,
         title="Interlock, Decks and Landscaping in Vaughan, ON | Oakridge Builds",
         desc="Interlock driveways, decks, pergolas and water and sewer work in Vaughan, Woodbridge, Kleinburg and Maple.",
         h1="Interlock, decks and landscaping in Vaughan",
         intro="From Kleinburg estates to Woodbridge and Maple, we build driveways, backyards and outdoor living spaces across Vaughan.",
         communities=["Woodbridge", "Kleinburg", "Maple", "Thornhill", "Concord", "Vellore Village"],
         sections=[
             ("Driveways and backyards", "<p>We build %s, %s and %s with a base that holds up for years.</p>" % (a("interlock", "interlock driveways"), a("decks", "decks"), a("pergolas", "pergolas"))),
             ("Water and sewer lines", "<p>We replace %s and restore the yard or driveway after.</p>" % a("water", "aging water services and sewer laterals")),
             ("Garden suites and additions", "<p>Vaughan allows a garden suite in a detached building on many residential lots. Under the 2025 zoning update, the suite can't be bigger than the main house, total lot coverage can go up to 45%%, and the building must sit at least 4 m from the house. We do the %s, servicing and build. See %s.</p>" % (a("excavation", "excavation"), a("luxury", "luxury builds"))),
         ]),
    dict(slug="georgetown", name="Georgetown", related=[L["interlock"], L["decks"], L["septic"], L["excavation"]],
         title="Interlock, Decks and Site Services in Georgetown, ON | Oakridge Builds",
         desc="Interlock driveways, decks, excavation and septic systems in Georgetown and Halton Hills.",
         h1="Landscaping and site services in Georgetown",
         intro="We work across Georgetown and the rest of Halton Hills, just over the line from Caledon. In town it's driveways and backyards. On the rural properties it's septic and excavation.",
         communities=["Georgetown", "Glen Williams", "Terra Cotta", "Limehouse", "Ballinafad", "Norval"],
         sections=[
             ("Driveways and backyards", "<p>%s and %s for Georgetown homes, built on a proper base.</p>" % (a("interlock", "Interlock driveways and patios"), a("decks", "decks"))),
             ("Rural Halton Hills", "<p>Many properties outside town are on septic. We handle %s and %s.</p>" % (a("septic", "septic installs and replacements"), a("excavation", "excavation and grading"))),
         ]),
    dict(slug="mississauga", name="Mississauga", related=URBAN,
         title="Interlock, Decks and Water/Sewer Lines in Mississauga | Oakridge Builds",
         desc="Interlock driveways, decks, water service and sewer lateral replacement and garden suites in Mississauga.",
         h1="Interlock, decks and water and sewer lines in Mississauga",
         intro="We take on driveway, backyard and servicing jobs across Mississauga, from Meadowvale and Churchill Meadows to Lorne Park and Port Credit.",
         communities=["Meadowvale", "Churchill Meadows", "Streetsville", "Erin Mills", "Lorne Park", "Port Credit", "Mineola", "Malton"],
         sections=[
             ("Interlock driveways and patios", "<p>We replace tired asphalt and concrete with %s. We also check the city's driveway width rules for your lot.</p>" % a("interlock", "interlock")),
             ("Water and sewer lines", "<p>Many older Mississauga homes still have aging water services or clay sewer laterals. We %s and restore what we dig up.</p>" % a("water", "replace them")),
             ("Garden suites", "<p>Mississauga allows one garden suite per lot, one or two storeys depending on your lot size. The city's free pre-approved plans include a 430 sq ft studio and a 600 sq ft one-bedroom, which can speed up your permit. We handle the %s, servicing and build. See %s.</p>" % (a("excavation", "site work"), a("luxury", "garden suites"))),
         ]),
    dict(slug="richmond-hill", name="Richmond Hill", related=URBAN,
         title="Interlock, Decks and Landscaping in Richmond Hill | Oakridge Builds",
         desc="Interlock driveways, decks, pergolas and water and sewer work in Richmond Hill and Oak Ridges.",
         h1="Interlock, decks and landscaping in Richmond Hill",
         intro="We work across Richmond Hill, including Oak Ridges, Jefferson and Mill Pond. Most jobs here are driveways, backyards and servicing upgrades.",
         communities=["Oak Ridges", "Jefferson", "Mill Pond", "Bayview Hill", "Westbrook", "Lake Wilcox"],
         sections=[
             ("Driveways and backyards", "<p>%s, %s and %s built on a base made for Ontario freeze and thaw.</p>" % (a("interlock", "Interlock driveways"), a("decks", "decks"), a("pergolas", "pergolas"))),
             ("Oak Ridges Moraine properties", "<p>Homes near Oak Ridges and Lake Wilcox sit on the moraine, where grading and drainage rules are stricter. We plan %s with that in mind.</p>" % a("excavation", "excavation")),
             ("Water and sewer lines", "<p>We replace %s and restore the yard after.</p>" % a("water", "water services and sewer laterals")),
         ]),
]


def as_content():
    """Convert to the dict shape content.town_page() expects."""
    out = []
    for t in TOWNS:
        out.append(dict(path="/service-areas/%s/" % t["slug"], name=t["name"], title=t["title"], desc=t["desc"],
                        h1=t["h1"], intro=t["intro"], communities=t["communities"], body_sections=t["sections"],
                        related=t["related"]))
    return out
