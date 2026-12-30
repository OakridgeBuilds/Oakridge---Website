#!/usr/bin/env python3
"""Build the Oakridge Builds static site.

Usage:
  python3 src/build.py            # writes the live site into the repo root
  python3 src/build.py --preview  # writes a self-contained preview into ./preview-build

Page bodies live in src/pages/*.html. Service, town and blog pages that share a
layout are generated from the data in src/content.py. Links in page bodies are
written as site paths ("/landscaping/"); the build rewrites them for each mode.
"""
import json, os, re, shutil, sys
from datetime import date

sys.path.insert(0, os.path.dirname(__file__))
import content as C
import stock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
PREVIEW = "--preview" in sys.argv
OUT = os.path.join(ROOT, "preview-build") if PREVIEW else ROOT
SITE = C.SITE_URL
SHOW_BANNER = C.SHOW_DRAFT_BANNER

CSS = open(os.path.join(SRC, "assets", "site.css")).read()
JS = open(os.path.join(SRC, "assets", "site.js")).read()

LOGO = ('<svg class="{cls}" viewBox="36 22 188 88" role="img" aria-label="Oakridge Builds">'
        '<text x="130" y="64" text-anchor="middle" font-family="Oswald, \'Arial Narrow\', sans-serif" font-weight="600" font-size="40" letter-spacing="2" fill="{ink}">OAKRIDGE</text>'
        '<rect x="40" y="76" width="180" height="5" fill="var(--gold)"></rect>'
        '<text x="130" y="102" text-anchor="middle" font-family="Oswald, \'Arial Narrow\', sans-serif" font-weight="600" font-size="14" letter-spacing="9" fill="{ink}">BUILDS</text></svg>')

NAV = [("/landscaping/", "Landscaping"), ("/site-services/", "Site Services"),
       ("/luxury-builds/", "Luxury Builds"), ("/projects/", "Projects"),
       ("/service-areas/", "Service Areas"), ("/about/", "About")]
if not C.SHOW_PROJECTS:
    NAV = [n for n in NAV if n[0] != "/projects/"]


def business_schema():
    return {
        "@context": "https://schema.org",
        "@type": "HomeAndConstructionBusiness",
        "@id": SITE + "/#business",
        "name": "Oakridge Builds",
        "url": SITE + "/",
        "telephone": ["+1-647-892-2722", "+1-647-878-7774"],
        "email": "info@oakridgebuilds.ca",
        "description": C.BUSINESS_DESCRIPTION,
        "areaServed": [{"@type": "City", "name": t} for t in C.AREAS_SERVED],
        "address": {"@type": "PostalAddress", "addressRegion": "ON", "addressCountry": "CA"},
        "foundingDate": "2019",
        "openingHours": "Mo-Sa 07:00-18:00",
        "sameAs": ["https://instagram.com/oakridgebuilds/", "https://www.tiktok.com/@oakridgebuilds"],
        "knowsAbout": ["Landscaping", "Interlocking", "Deck building", "Pergolas", "Excavation",
                       "Septic system installation", "Water service lines", "Sewer lines", "Custom homes"],
    }


def schema_tags(page):
    blocks = [business_schema()]
    if page.get("service"):
        blocks.append({
            "@context": "https://schema.org", "@type": "Service",
            "name": page["service"], "serviceType": page["service"],
            "provider": {"@id": SITE + "/#business"},
            "areaServed": [{"@type": "City", "name": t} for t in page.get("areas", C.AREAS_SERVED)],
            "url": SITE + page["path"],
        })
    crumbs = page.get("crumbs")
    if crumbs:
        blocks.append({
            "@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p}
                                for i, (p, n) in enumerate(crumbs)],
        })
    if page.get("faqs"):
        blocks.append({
            "@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}}
                           for q, a in page["faqs"]],
        })
    if page.get("article"):
        blocks.append({
            "@context": "https://schema.org", "@type": "BlogPosting",
            "headline": page["h1"], "datePublished": page["article"],
            "author": {"@type": "Organization", "name": "Oakridge Builds"},
            "publisher": {"@id": SITE + "/#business"}, "mainEntityOfPage": SITE + page["path"],
        })
    return "\n".join('<script type="application/ld+json">%s</script>' % json.dumps(b, ensure_ascii=False)
                     for b in blocks)


def rel_link(target, from_path):
    """Turn a site path into a link that works in the chosen build mode."""
    if not PREVIEW:
        return target
    path, _, frag = target.partition("#")
    if not path.startswith("/"):
        return target
    depth = from_path.strip("/").count("/") + (1 if from_path.strip("/") else 0)
    prefix = "../" * depth
    if path.endswith("/"):
        path = path + "index.html"
    out = prefix + path.lstrip("/")
    return out + ("#" + frag if frag else "")


def rewrite_links(html, from_path):
    def sub(m):
        attr, val = m.group(1), m.group(2)
        if val.startswith("/") and not val.startswith("//"):
            return '%s="%s"' % (attr, rel_link(val, from_path))
        return m.group(0)
    return re.sub(r'(href|src|action)="([^"]*)"', sub, html)


def crumbs_html(page):
    crumbs = page.get("crumbs")
    if not crumbs or len(crumbs) < 2:
        return ""
    items = []
    for i, (p, n) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            items.append('<li aria-current="page">%s</li>' % n)
        else:
            items.append('<li><a href="%s">%s</a></li>' % (p, n))
    return '<nav class="crumbs" aria-label="Breadcrumb"><div class="wrap"><ol>%s</ol></div></nav>' % "".join(items)


def layout(page, body):
    path = page["path"]
    nav = "".join('<a class="navlink" href="%s"%s>%s</a>' % (
        p, ' aria-current="page"' if path.startswith(p) else "", n) for p, n in NAV)
    head_assets = ('<style>\n%s\n</style>' % CSS) if PREVIEW else '<link rel="stylesheet" href="/assets/site.css">'
    script = ('<script>\n%s\n</script>' % JS) if PREVIEW else '<script src="/assets/site.js" defer></script>'
    # Google Analytics. Live pages only, and only once C.GA_ID is filled in.
    # The hostname check keeps Netlify previews and local copies out of the numbers.
    analytics = "" if PREVIEW or not C.GA_ID else (
        "<script>if(/(^|\\.)oakridgebuilds\\.ca$/.test(location.hostname)){"
        "window.dataLayer=window.dataLayer||[];window.gtag=window.gtag||function(){dataLayer.push(arguments);};"
        "gtag('js',new Date());gtag('config','%s');"
        "var s=document.createElement('script');s.async=true;"
        "s.src='https://www.googletagmanager.com/gtag/js?id=%s';document.head.appendChild(s);}</script>\n" % (C.GA_ID, C.GA_ID))
    banner = ""
    if SHOW_BANNER:
        banner = ('<div class="preview" role="note"><div class="wrap"><strong>Website preview, draft.</strong>'
                  '<span>Photos marked Stock are placeholders to swap for your own. Anything marked <span class="flag">CONFIRM</span> is a guess that needs your OK.</span></div></div>')
    band = "" if page.get("no_band") else (
        '<div class="band"><div class="wrap"><div><h2>Ready to start your project?</h2>'
        '<p style="margin-top:6px">Free consultations in Caledon and across the GTA. Call 647.892.2722 or 647.878.7774.</p></div>'
        '<div class="band-actions"><a class="btn btn-primary" href="/contact/">Get a free quote</a>'
        '<a class="btn btn-ghost" href="tel:+16478922722">Call 647.892.2722</a></div></div></div>')
    svc_links = "".join('<li><a href="%s">%s</a></li>' % (p, n) for p, n in C.FOOTER_SERVICES)
    area_links = "".join('<li><a href="%s">%s</a></li>' % (p, n) for p, n in C.FOOTER_AREAS)
    canonical = SITE + path
    robots = '<meta name="robots" content="noindex">\n' if page.get("noindex") else ""
    og_img = SITE + "/img/work/kleinburg-covered-patio-pool-night.jpg"
    html = f'''<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{page["title"]}</title>
<meta name="description" content="{page["desc"]}">
{robots}<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Oakridge Builds">
<meta property="og:title" content="{page["title"]}">
<meta property="og:description" content="{page["desc"]}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_img}">
<meta name="geo.region" content="CA-ON">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Inter:wght@400;500;600&family=Oswald:wght@600&display=swap">
{head_assets}
{analytics}{schema_tags(page)}
</head>
<body>
{banner}
<header class="site">
  <div class="wrap">
    <a class="brand" href="/">{LOGO.format(cls="logo", ink="currentColor")}</a>
    <nav class="main" id="nav" aria-label="Main">
      {nav}
      <a class="hdr-call" href="tel:+16478922722">647.892.2722</a>
      <a class="btn btn-primary" href="/contact/">Get a free quote</a>
      <button class="menu-btn" id="menuBtn" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
    </nav>
  </div>
</header>
{crumbs_html(page)}
<main>
{body}
</main>
{band}
<footer class="site">
  <div class="wrap">
    <div>{LOGO.format(cls="flogo", ink="#F3EFE6")}<p>HCRA licensed builder. Landscaping, site services and custom builds in Caledon and across the GTA.</p></div>
    <div><h3>Services</h3><ul>{svc_links}</ul></div>
    <div><h3>Service areas</h3><ul>{area_links}</ul></div>
    <div><h3>Company</h3><ul>{'<li><a href="/projects/">Projects</a></li>' if C.SHOW_PROJECTS else ''}<li><a href="/about/">About us</a></li><li><a href="/blog/">Blog</a></li><li><a href="/contact/">Free quote</a></li></ul></div>
    <div><h3>Contact</h3><ul><li><a href="tel:+16478922722">647.892.2722</a></li><li><a href="tel:+16478787774">647.878.7774</a></li><li><a href="mailto:info@oakridgebuilds.ca">info@oakridgebuilds.ca</a></li><li><a href="https://instagram.com/oakridgebuilds/">Instagram</a> · <a href="https://www.tiktok.com/@oakridgebuilds">TikTok</a></li></ul></div>
    <p class="legal">© {date.today().year} Oakridge Builds. HCRA licence #B64570. All rights reserved. · <a href="/privacy/">Privacy policy</a></p>
  </div>
</footer>
<div class="bookbar" aria-label="Now booking">
  <p><span class="dot" aria-hidden="true"></span><strong>Now booking spring and summer 2027</strong><span class="sub"> · Design, permits and engineering done this winter</span></p>
  <div class="bb-actions"><a class="btn bb-call" href="tel:+16478922722">Call now</a><a class="btn btn-primary" href="/contact/">Reserve your spot</a></div>
</div>
{script}
</body>
</html>
'''
    return rewrite_links(html, path)


def write(page, body):
    rel = page["path"].strip("/")
    target_dir = os.path.join(OUT, rel) if rel else OUT
    os.makedirs(target_dir, exist_ok=True)
    fn = page.get("file", "index.html")
    with open(os.path.join(target_dir, fn), "w") as f:
        f.write(layout(page, body))


def main():
    if PREVIEW:
        shutil.rmtree(OUT, ignore_errors=True)
        os.makedirs(OUT)
    pages = C.all_pages()
    for page in pages:
        body = page["body"] if "body" in page else open(os.path.join(SRC, "pages", page["src"])).read()
        write(page, stock.apply(body))
    # static extras
    if PREVIEW:
        shutil.copytree(os.path.join(ROOT, "img"), os.path.join(OUT, "img"), dirs_exist_ok=True)
    shutil.copy(os.path.join(SRC, "assets", "favicon.svg"), os.path.join(OUT, "favicon.svg"))
    if not PREVIEW:
        os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
        shutil.copy(os.path.join(SRC, "assets", "site.css"), os.path.join(OUT, "assets", "site.css"))
        shutil.copy(os.path.join(SRC, "assets", "site.js"), os.path.join(OUT, "assets", "site.js"))
        shutil.copy(os.path.join(SRC, "assets", "favicon.svg"), os.path.join(OUT, "favicon.svg"))
        today = date.today().isoformat()
        urls = "".join("  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n" % (SITE, p["path"], today)
                       for p in pages if not p.get("noindex"))
        open(os.path.join(OUT, "sitemap.xml"), "w").write(
            '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % urls)
        open(os.path.join(OUT, "robots.txt"), "w").write("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE)
    print("Built %d pages into %s" % (len(pages), OUT))


if __name__ == "__main__":
    main()
