"""Temporary stock photos (Unsplash licence) for photo spots. Replace with real job photos over time.

Set USE_STOCK = False to go back to grey placeholders.
"""
import re, itertools

USE_STOCK = True

# placeholder label -> (file, alt text)
LABELS = {
    "Your landscaping photo": ("w:kleinburg-covered-patio-pool-night", "Covered patio with cedar ceiling and LED lights over a pool at night, Kleinburg"),
    "Your custom home photo": ("stone-estate-home", "Stone and brick custom home on a large country lot"),
    "finished backyard": ("w:richmond-hill-pool-landscape-night", "Pool and landscaping lit up at night, Richmond Hill"),
    "excavator on site": ("w:brampton-excavation", "Oakridge excavator digging on a Brampton job"),
    "finished custom home": ("country-estate-home", "Custom estate home with stone accents on an acre lot"),
    "interlock driveway or patio": ("w:bolton-paver-install", "Oakridge crew laying interlock pavers in Bolton"),
    "deck project": ("w:richmond-hill-composite-deck", "Composite deck built by Oakridge in Richmond Hill"),
    "finished deck": ("w:richmond-hill-composite-deck", "Composite deck built by Oakridge in Richmond Hill"),
    "pergola or cabana": ("w:kleinburg-cedar-ceiling-led", "Cedar ceiling with built-in LED lights under a covered patio, Kleinburg"),
    "excavation": ("w:brampton-excavation", "Oakridge excavator digging on a Brampton job"),
    "septic tank install": ("w:septic-leaching-bed-aerial", "Drone view of Oakridge digging a septic leaching bed"),
    "septic tank or bed install": ("w:septic-leaching-bed-aerial", "Drone view of Oakridge digging a septic leaching bed"),
    "water or sewer line trench": ("w:water-line-trench", "Excavator digging a trench for a new water line"),
    "custom home": ("stone-estate-home", "Stone and brick custom home on a large country lot"),
    "home addition": ("w:caledon-east-steel-beam-crew", "Oakridge crew setting a steel beam on a Caledon East addition"),
    "garden suite": ("w:caledon-east-base-prep", "Garden suite with patio base being prepared, Caledon East"),
    "owner or crew on site": ("w:bolton-paver-install-2", "Oakridge crew installing pavers in Bolton"),
}
# gallery order: interlock, deck+pergola, septic, water/sewer, custom home, garden suite
BEFORE = ["laying-pavers", "carpenter", "excavator-dig", "excavator-truck", "plans", "framing"]
AFTER = ["paver-patio", "pergola-deck", "lawn", "water-main", "modern-home", "cottage"]
POSTS = ["skid-steer", "paver-patio"]


def img(key, alt, cls="ph-img"):
    # "w:name" = Oakridge's own job photo in img/work/; anything else is a stock placeholder
    src = "/img/work/%s.jpg" % key[2:] if key.startswith("w:") else "/img/stock/%s.jpg" % key
    return '<img class="%s" src="%s" alt="%s" loading="lazy">' % (cls, src, alt)


def tag(key):
    return ""  # live site: no "Stock photo" label (was shown during the draft)



def apply(html):
    if not USE_STOCK:
        return html
    def label(text):
        return LABELS.get(text.replace("Photo: ", "").replace("Wide photo: ", "").strip())
    # service boxes on the homepage
    def box(m):
        hit = label(m.group(1))
        return img(hit[0], hit[1], "svc-img") if hit else m.group(0)
    html = re.sub(r'<div class="ph-label">\[ ([^\]]+) \]</div>', box, html)
    # hero banners on service pages
    def hero(m):
        hit = label(m.group(1))
        return (img(hit[0], hit[1], "hero-bg") + tag(hit[0])) if hit else m.group(0)
    html = re.sub(r'<span class="ph-tag">\[ ([^\]]+) \]</span>', hero, html)
    # cards and owner photo
    def card(m):
        hit = label(m.group(2))
        if not hit:
            return m.group(0)
        return '<div class="%s stock">%s%s</div>' % (m.group(1), img(hit[0], hit[1]), tag(hit[0]))
    html = re.sub(r'<div class="(ph[^"]*)"(?: style="[^"]*")?>\[ (Photo: [^\]]+) \]</div>', card, html)
    # gallery before/after and blog cards
    # project pages name their own photo: [ Before photo: key ]
    html = re.sub(r'<div class="ph">\[ (Before|After) photo: ([a-z0-9:-]+) \]</div>', lambda m: '<div class="ph stock">%s<span class="stock-tag">%s</span></div>' % (img(m.group(2), "Job site before" if m.group(1) == "Before" else "Finished project"), m.group(1)), html)
    b, a, p = itertools.cycle(BEFORE), itertools.cycle(AFTER), itertools.cycle(POSTS)
    html = re.sub(r'<div class="ph">\[ Before \]</div>', lambda m: '<div class="ph stock">%s<span class="stock-tag">Before</span></div>' % img(next(b), "Job site before"), html)
    html = re.sub(r'<div class="ph">\[ After \]</div>', lambda m: '<div class="ph stock">%s<span class="stock-tag">After</span></div>' % img(next(a), "Finished project"), html)
    html = re.sub(r'<div class="ph">\[ Post photo: (w:[a-z0-9-]+) \]</div>', lambda m: '<div class="ph stock">%s</div>' % img(m.group(1), "Oakridge Builds job photo"), html)
    html = re.sub(r'<div class="ph">\[ Post photo: \]</div>', lambda m: '<div class="ph stock">%s</div>' % img(next(p), "Blog post photo"), html)
    return html
