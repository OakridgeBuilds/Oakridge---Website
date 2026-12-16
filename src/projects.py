"""Project gallery and one write-up page per job.

To add a real job: copy an entry, fill in the fields, swap the photos, and set draft=False.
Draft projects are hidden from Google (noindex, left out of the sitemap) until they're real.
"""

P = lambda t: '<span class="fill">[ %s ]</span>' % t

PROJECTS = [
    dict(slug="interlock-driveway", cat="land", cat_name="Landscaping", title="Interlock driveway", town="[ Town ]",
         service=("/landscaping/interlocking/", "Interlocking"), before="w:bolton-paver-install", after="w:caledon-east-patio-slabs", draft=True),
    dict(slug="composite-deck-and-pergola", cat="land", cat_name="Landscaping", title="Composite deck and pergola", town="[ Town ]",
         service=("/landscaping/decks/", "Decks"), before="w:kleinburg-pergola-build-drone", after="w:kleinburg-covered-patio-pool-night-2", draft=True),
    dict(slug="septic-system-replacement", cat="site", cat_name="Site Services", title="Septic system replacement", town="Caledon",
         service=("/site-services/septic-systems/", "Septic systems"), before="w:septic-leaching-bed-aerial", after="w:septic-leaching-bed-pipes", draft=True),
    dict(slug="water-and-sewer-connection", cat="site", cat_name="Site Services", title="Water and sewer connection", town="[ Town ]",
         service=("/site-services/water-and-sewer-lines/", "Water and sewer lines"), before="w:brampton-excavation", after="w:brampton-excavation-night", draft=True),
    dict(slug="custom-home", cat="lux", cat_name="Luxury Builds", title="Custom home", town="[ Town ]",
         service=("/luxury-builds/", "Luxury Builds"), before="plans", after="modern-home", draft=True),
    dict(slug="garden-suite", cat="lux", cat_name="Luxury Builds", title="Garden suite", town="[ Town ]",
         service=("/luxury-builds/", "Luxury Builds"), before="w:caledon-east-addition-framing", after="w:caledon-east-base-prep", draft=True),
]


def ph(kind, key):
    # stock.apply() swaps these for the stock photo until real photos go in
    return '<div class="ph">[ %s photo: %s ]</div>' % (kind, key)


def card(p):
    return ('<article class="proj" data-cat="%s"><a class="proj-link" href="/projects/%s/"><div class="ba">%s%s</div>'
            '<div class="meta"><small>%s</small><strong>%s</strong><span>%s</span></div></a></article>'
            % (p["cat"], p["slug"], ph("Before", p["before"]), ph("After", p["after"]), p["cat_name"], p["title"], p["town"]))


def index_page():
    body = f'''
  <section>
    <div class="wrap">
      <p class="eyebrow">Our work</p>
      <h1 class="h1" style="margin-top:8px">Recent projects</h1>
      <p class="lead" style="margin-top:12px">Real jobs from Caledon and the surrounding towns, with before and after photos.</p>
      <div class="filters" role="group" aria-label="Filter projects">
        <button type="button" aria-pressed="true" data-filter="all">All</button>
        <button type="button" aria-pressed="false" data-filter="land">Landscaping</button>
        <button type="button" aria-pressed="false" data-filter="site">Site Services</button>
        <button type="button" aria-pressed="false" data-filter="lux">Luxury Builds</button>
      </div>
      <div class="gallery" id="gallery">{"".join(card(p) for p in PROJECTS)}</div>
      <p class="note" style="margin-top:16px">Tap a project to see the full story. Each one gets your before and after photos, the town and a short write-up.</p>
    </div>
  </section>
'''
    return dict(path="/projects/", title="Projects in Caledon and the GTA | Oakridge Builds",
                desc="Before and after photos of interlock, decks, septic, excavation and custom build projects by Oakridge Builds in Caledon and nearby towns.",
                body=body, crumbs=[("/", "Home"), ("/projects/", "Projects")],
                noindex=not __import__("content").SHOW_PROJECTS)


def project_page(p):
    body = f'''
  <section><div class="wrap">
    <p class="eyebrow">{p["cat_name"]} · {p["town"]}</p>
    <h1 class="h1" style="margin:8px 0 18px">{p["title"]} in {p["town"]}</h1>
    <div class="ba ba-lg">{ph("Before", p["before"])}{ph("After", p["after"])}</div>
    <div class="split" style="margin-top:32px">
      <div class="prose">
        <h2>What the customer wanted</h2>
        <p>{P("Two or three sentences: the problem or goal. Example: the old asphalt driveway was cracked and too narrow for two cars.")}</p>
        <h2>What we did</h2>
        <ul><li>{P("Step one, e.g. removed the old driveway and dug out 14 inches")}</li><li>{P("Step two, e.g. laid and compacted the gravel base in layers")}</li><li>{P("Step three, e.g. installed the pavers, borders and edge restraint")}</li></ul>
        <h2>The result</h2>
        <p>{P("One or two sentences, plus a short quote from the customer if they're happy to share one.")}</p>
      </div>
      <div>
        <h2 class="h2">Project details</h2>
        <dl class="facts">
          <dt>Town</dt><dd>{p["town"]}</dd>
          <dt>Service</dt><dd><a href="{p["service"][0]}">{p["service"][1]}</a></dd>
          <dt>Size</dt><dd>{P("e.g. 750 sq ft")}</dd>
          <dt>Materials</dt><dd>{P("e.g. Unilock Series pavers, granite border")}</dd>
          <dt>Time on site</dt><dd>{P("e.g. 6 days")}</dd>
        </dl>
        <p style="margin-top:24px"><a class="btn btn-primary" href="/contact/">Get a quote for a project like this</a></p>
        <p style="margin-top:16px"><a href="/projects/">← All projects</a></p>
      </div>
    </div>
  </div></section>
'''
    return dict(path="/projects/%s/" % p["slug"], title="%s in %s | Oakridge Builds" % (p["title"], p["town"]),
                desc="%s by Oakridge Builds in %s, with before and after photos." % (p["title"], p["town"]),
                body=body, noindex=p["draft"],
                crumbs=[("/", "Home"), ("/projects/", "Projects"), ("/projects/%s/" % p["slug"], p["title"])])


def pages():
    return [index_page()] + [project_page(p) for p in PROJECTS]
