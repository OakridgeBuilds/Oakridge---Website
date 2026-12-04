# Oakridge Builds website

Static site hosted on Netlify (publish directory: repo root). No build step on Netlify; the built pages are committed.

## Editing
- Page text for the main pages: `src/pages/*.html`
- Service sub-pages, town pages, blog posts, towns served: `src/content.py`
- Styles and scripts: `src/assets/site.css`, `src/assets/site.js`

Then rebuild:

```
python3 src/build.py            # rebuilds the live pages in the repo root
python3 src/build.py --preview  # self-contained copy in preview-build/ (not committed)
```

## SEO pieces
- One real URL per service, sub-service, town and blog post
- Title, description, canonical and Open Graph tags on every page
- Business, service, breadcrumb, FAQ and article markup (JSON-LD)
- `sitemap.xml`, `robots.txt`, and `_redirects` from old Wix URLs
- Quote form uses Netlify Forms (`name="quote"`), redirecting to `/thanks/`

Before launch: set `SHOW_DRAFT_BANNER = False` in `src/content.py`, fill in items marked CONFIRM.
