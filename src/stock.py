"""Temporary stock photos (Unsplash licence) for photo spots. Replace with real job photos over time.

Set USE_STOCK = False to go back to grey placeholders.
"""
import re, itertools

USE_STOCK = True

# placeholder label -> (file, alt text)
LABELS = {
    "Your landscaping photo": ("pergola-deck", "Backyard deck with a wood pergola"),
    "Your custom home photo": ("dusk-home", "Modern custom home at dusk"),
    "finished backyard": ("pergola-patio", "Stone patio under a pergola with an outdoor kitchen"),
    "excavator on site": ("excavator-truck", "Excavator loading a dump truck on a site"),
    "finished custom home": ("villa", "Modern custom home"),
    "interlock driveway or patio": ("paver-patio", "Round interlock patio with a stone wall"),
    "deck project": ("deck-dining", "Wood deck with a dining table and barbecue"),
    "finished deck": ("deck-fence", "Backyard deck with railing and planters"),
    "pergola or cabana": ("pergola-deck", "Wood pergola over a backyard deck"),
    "excavation": ("excavator-dig", "Excavator digging on a site"),
    "septic tank install": ("skid-steer", "Skid steer moving soil on a rural lot"),
    "septic tank or bed install": ("skid-steer", "Skid steer moving soil on a rural lot"),
    "water or sewer line trench": ("water-main", "Water main pipe and valves in a trench"),
    "custom home": ("modern-home", "Modern custom home"),
    "home addition": ("roof-framing", "Wood framing for a home addition"),
    "garden suite": ("cottage", "Small home lit up at night"),
    "owner or crew on site": ("plans", "Builder reviewing plans"),
}
# gallery order: interlock, deck+pergola, septic, water/sewer, custom home, garden suite
BEFORE = ["laying-pavers", "carpenter", "excavator-dig", "excavator-truck", "plans", "framing"]
AFTER = ["paver-patio", "pergola-deck", "lawn", "water-main", "modern-home", "cottage"]
POSTS = ["skid-steer", "paver-patio"]


def img(key, alt, cls="ph-img"):
    return '<img class="%s" src="/img/stock/%s.jpg" alt="%s" loading="lazy">' % (cls, key, alt)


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
        return (img(hit[0], hit[1], "hero-bg") + '<span class="stock-tag">Stock photo</span>') if hit else m.group(0)
    html = re.sub(r'<span class="ph-tag">\[ ([^\]]+) \]</span>', hero, html)
    # cards and owner photo
    def card(m):
        hit = label(m.group(2))
        if not hit:
            return m.group(0)
        return '<div class="%s stock">%s<span class="stock-tag">Stock photo</span></div>' % (m.group(1), img(hit[0], hit[1]))
    html = re.sub(r'<div class="(ph[^"]*)"(?: style="[^"]*")?>\[ (Photo: [^\]]+) \]</div>', card, html)
    # gallery before/after and blog cards
    # project pages name their own photo: [ Before photo: key ]
    html = re.sub(r'<div class="ph">\[ (Before|After) photo: ([a-z-]+) \]</div>', lambda m: '<div class="ph stock">%s<span class="stock-tag">%s</span></div>' % (img(m.group(2), "Job site before" if m.group(1) == "Before" else "Finished project"), m.group(1)), html)
    b, a, p = itertools.cycle(BEFORE), itertools.cycle(AFTER), itertools.cycle(POSTS)
    html = re.sub(r'<div class="ph">\[ Before \]</div>', lambda m: '<div class="ph stock">%s<span class="stock-tag">Before</span></div>' % img(next(b), "Job site before"), html)
    html = re.sub(r'<div class="ph">\[ After \]</div>', lambda m: '<div class="ph stock">%s<span class="stock-tag">After</span></div>' % img(next(a), "Finished project"), html)
    html = re.sub(r'<div class="ph">\[ Post photo \]</div>', lambda m: '<div class="ph stock">%s</div>' % img(next(p), "Blog post photo"), html)
    return html
