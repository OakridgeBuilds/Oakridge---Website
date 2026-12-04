"""Temporary stock photos (Unsplash licence) for photo spots. Replace with real job photos over time.

Set USE_STOCK = False to go back to grey placeholders.
"""
import re, itertools

USE_STOCK = True

# placeholder label -> (file, alt text)
LABELS = {
    "Your landscaping photo": ("backyard", "Backyard with lawn and deck"),
    "Your custom home photo": ("dusk-home", "Modern custom home at dusk"),
    "finished backyard": ("backyard", "Finished backyard with lawn and deck"),
    "excavator on site": ("excavator", "Excavator working on a site"),
    "finished custom home": ("villa", "Modern custom home"),
    "interlock driveway or patio": ("driveway", "Home with a paved driveway"),
    "deck project": ("carpenter", "Carpenter cutting deck boards"),
    "finished deck": ("backyard", "Backyard deck and lawn"),
    "pergola or cabana": ("garden", "Garden walkway and outdoor structure"),
    "excavation": ("dozer", "Heavy equipment on a job site"),
    "septic tank install": ("sitework", "Crew on an excavated site"),
    "septic tank or bed install": ("sitework", "Crew on an excavated site"),
    "water or sewer line trench": ("pipes", "Pipes and services being installed"),
    "custom home": ("modern-home", "Modern custom home"),
    "home addition": ("brick-home", "Brick home with a large lawn"),
    "garden suite": ("cottage", "Small home lit up at night"),
    "owner or crew on site": ("plans", "Builder reviewing plans"),
}
BEFORE = ["dozer", "carpenter", "sitework", "pipes", "excavator", "plans"]
AFTER = ["driveway", "backyard", "lawn", "garden", "modern-home", "cottage"]
POSTS = ["sitework", "driveway"]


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
    b, a, p = itertools.cycle(BEFORE), itertools.cycle(AFTER), itertools.cycle(POSTS)
    html = re.sub(r'<div class="ph">\[ Before \]</div>', lambda m: '<div class="ph stock">%s<span class="stock-tag">Before</span></div>' % img(next(b), "Job site before"), html)
    html = re.sub(r'<div class="ph">\[ After \]</div>', lambda m: '<div class="ph stock">%s<span class="stock-tag">After</span></div>' % img(next(a), "Finished project"), html)
    html = re.sub(r'<div class="ph">\[ Post photo \]</div>', lambda m: '<div class="ph stock">%s</div>' % img(next(p), "Blog post photo"), html)
    return html
