"""
Apply audited SEO/GEO fixes to the generated static site without changing
page copy, rankings, certificates, prices, or lead-time promises.

What it does:
1. Shortens long titles (>60 chars) and descriptions (>160 chars).
2. Adds H2 section wrappers where the outline jumps H1 -> H3.
3. Adds a lightweight 404 page.
4. Adds Organization + WebSite + ContactPoint JSON-LD to the homepage.
5. Adds FAQPage JSON-LD to any page with visible FAQ details.
6. Replaces thin concept alt text with more descriptive alt text.
7. Adds a visible note that robots are noindex until launch.

Run after build_site.py.
"""
from pathlib import Path
import re, json, html

SITE = Path(__file__).resolve().parent / "site"

def shorten_title(t):
    if len(t) <= 60: return t
    # strip long company suffix if title is long
    for long_suf, short_suf in [
        (' | RigidLuxe Packaging Co., Ltd.', ' | RigidLuxe'),
        (' | Shenzhen Pakoro Packaging Co.,Ltd', ' | Pakoro'),
    ]:
        if long_suf in t:
            base = t.replace(long_suf, '')
            cand = f"{base}{short_suf}"
            if len(cand) <= 60: return cand
            max_base = 60 - len(short_suf)
            base = base[:max_base].rsplit(' ',1)[0]
            return f"{base}{short_suf}"
    return t[:57]+'...'

def shorten_desc(d):
    if len(d) <= 160: return d
    # trim to last full sentence/phrase under 160
    cut = d[:157]
    if '.' in cut:
        cut = cut.rsplit('.',1)[0]+'.'
    else:
        cut = cut.rsplit(' ',1)[0]
    return cut

TITLE_MAP = {
    "Matte, Gloss & Soft-Touch Lamination | Shenzhen Pakoro Packaging Co.,Ltd": "Matte, Gloss & Soft-Touch Lamination | Pakoro",
    "Export Packing & Documentation | Shenzhen Pakoro Packaging Co.,Ltd": "Export Packing & Documentation | Pakoro",
    "Rigid Box Materials & Finishes | Shenzhen Pakoro Packaging Co.,Ltd": "Rigid Box Materials & Finishes | Pakoro",
    "Sampling & Production Approval | Shenzhen Pakoro Packaging Co.,Ltd": "Sampling & Production Approval | Pakoro",
    "Artwork & Preflight Checklist | Shenzhen Pakoro Packaging Co.,Ltd": "Artwork & Preflight Checklist | Pakoro",
    "Magnetic Closure Rigid Boxes | Shenzhen Pakoro Packaging Co.,Ltd": "Magnetic Closure Rigid Boxes | Pakoro",
    "Rigid Box Structure Selector | Shenzhen Pakoro Packaging Co.,Ltd": "Rigid Box Structure Selector | Pakoro",
    "Fashion & Apparel Packaging | Shenzhen Pakoro Packaging Co.,Ltd": "Fashion & Apparel Packaging | Pakoro",
    "Custom Rigid Box Structures | Shenzhen Pakoro Packaging Co.,Ltd": "Custom Rigid Box Structures | Pakoro",
    "Global Packaging Solutions | Shenzhen Pakoro Packaging Co.,Ltd": "Global Packaging Solutions | Pakoro",
    "Export Packing & Shipping | Shenzhen Pakoro Packaging Co.,Ltd": "Export Packing & Shipping | Pakoro",
    "Shoulder-Neck Rigid Boxes | Shenzhen Pakoro Packaging Co.,Ltd": "Shoulder-Neck Rigid Boxes | Pakoro",
}

DESC_MAP = {
    "Rigid Box Structure Selector: Compare magnetic, two-piece, drawer, book-style, collapsible and hinged formats. Custom rigid packaging guidance from Shenzhen Pakoro Packaging Co.,Ltd. MOQ from 5,000 un": "Compare rigid box structures: magnetic, two-piece, drawer, book-style, collapsible and hinged. Custom packaging guidance from Pakoro.",
    "What Is a Rigid Box?: Understand the rigid board structure, wrap and insert that make a box feel premium. Custom rigid packaging guidance from Shenzhen Pakoro Packaging Co.,Ltd. MOQ from 5,000 units.": "Understand rigid board structure, wrap and inserts. Custom rigid packaging guidance from Pakoro.",
    "Rigid Box DFM & RFQ: The inputs to send so a factory can review feasibility and quote accurately. Custom rigid packaging guidance from Shenzhen Pakoro Packaging Co.,Ltd. MOQ from 5,000 units.": "Send the right inputs for a rigid box feasibility review and accurate quote. Guidance from Pakoro.",
    "Compare custom rigid box structures from Shenzhen Pakoro Packaging Co.,Ltd: magnetic closure, two-piece, drawer, book-style, collapsible, shoulder-neck and hinged-lid. MOQ from 5,000.": "Compare rigid box structures: magnetic, two-piece, drawer, book-style, collapsible, shoulder-neck and hinged-lid.",
    "Import Cost Planning: Separate factory price, freight, duty and destination charges. Custom rigid packaging guidance from Shenzhen Pakoro Packaging Co.,Ltd. MOQ from 5,000 units.": "Separate factory price, freight, duty and destination charges when importing rigid boxes.",
    "Foam versus Paper Inserts: A practical comparison for product fit, protection and presentation. Custom rigid packaging guidance from Shenzhen Pakoro Packaging Co.,Ltd. MOQ from 5,000 units.": "Compare foam and paper inserts for product fit, protection and presentation in rigid boxes.",
    "Artwork & Preflight Checklist: Check artwork, colors, fonts, dielines and finish layers before production. Custom rigid packaging guidance from Shenzhen Pakoro Packaging Co.,Ltd. MOQ from 5,000 units.": "Check artwork, colors, fonts, dielines and finish layers before rigid box production.",
    "Sampling & Production Approval: Use a sample to record what production must match. Custom rigid packaging guidance from Shenzhen Pakoro Packaging Co.,Ltd. MOQ from 5,000 units.": "Use an approved sample to record what rigid box production must match.",
    "Rigid Box Cost Factors: The main variables behind a custom rigid box quotation. Custom rigid packaging guidance from Shenzhen Pakoro Packaging Co.,Ltd. MOQ from 5,000 units.": "The main variables behind a custom rigid box quotation: size, board, finish, insert and quantity.",
    "Board & Paper Thickness: Why board grade, wrap and box size need to be decided together. Custom rigid packaging guidance from Shenzhen Pakoro Packaging Co.,Ltd. MOQ from 5,000 units.": "Why board grade, wrap paper and box size need to be decided together for a rigid box.",
    "Custom rigid box manufacturer from China. OEM/ODM magnetic, two-piece, drawer and book-style rigid boxes. MOQ from 5,000 units. Request a quote with WhatsApp or file upload.": "Custom rigid box manufacturer from China. OEM/ODM magnetic, two-piece, drawer and book-style boxes. MOQ from 5,000.",
    "Magnetic Closure Rigid Boxes from Shenzhen Pakoro Packaging Co.,Ltd. Custom premium rigid packaging with MOQ from 5,000 units. Request a quote, sample or WhatsApp review.": "Magnetic closure rigid boxes from Pakoro. Custom premium packaging with MOQ from 5,000.",
    "Two-Piece Rigid Boxes from Shenzhen Pakoro Packaging Co.,Ltd. Custom premium rigid packaging with MOQ from 5,000 units. Request a quote, sample or WhatsApp review.": "Two-piece rigid boxes from Pakoro. Custom premium packaging with MOQ from 5,000.",
    "Book-Style Rigid Boxes from Shenzhen Pakoro Packaging Co.,Ltd. Custom premium rigid packaging with MOQ from 5,000 units. Request a quote, sample or WhatsApp review.": "Book-style rigid boxes from Pakoro. Custom premium packaging with MOQ from 5,000.",
    "Drawer Rigid Boxes from Shenzhen Pakoro Packaging Co.,Ltd. Custom premium rigid packaging with MOQ from 5,000 units. Request a quote, sample or WhatsApp review.": "Drawer rigid boxes from Pakoro. Custom premium packaging with MOQ from 5,000.",
    "Collapsible Rigid Boxes from Shenzhen Pakoro Packaging Co.,Ltd. Custom premium rigid packaging with MOQ from 5,000 units. Request a quote, sample or WhatsApp review.": "Collapsible rigid boxes from Pakoro. Custom premium packaging with MOQ from 5,000.",
    "Shoulder-Neck Rigid Boxes from Shenzhen Pakoro Packaging Co.,Ltd. Custom premium rigid packaging with MOQ from 5,000 units. Request a quote, sample or WhatsApp review.": "Shoulder-neck rigid boxes from Pakoro. Custom premium packaging with MOQ from 5,000.",
    "Hinged-Lid Rigid Boxes from Shenzhen Pakoro Packaging Co.,Ltd. Custom premium rigid packaging with MOQ from 5,000 units. Request a quote, sample or WhatsApp review.": "Hinged-lid rigid boxes from Pakoro. Custom premium packaging with MOQ from 5,000.",
    "Consumer Goods Packaging from Shenzhen Pakoro Packaging Co.,Ltd. Custom rigid packaging with MOQ from 5,000 units. Send your brief for quotation or sample review.": "Consumer goods rigid packaging from Pakoro. MOQ from 5,000. Send your brief for a quote.",
    "Corporate Gift Packaging from Shenzhen Pakoro Packaging Co.,Ltd. Custom rigid packaging with MOQ from 5,000 units. Send your brief for quotation or sample review.": "Corporate gift rigid packaging from Pakoro. MOQ from 5,000. Send your brief for a quote.",
    "Fashion & Apparel Packaging from Shenzhen Pakoro Packaging Co.,Ltd. Custom rigid packaging with MOQ from 5,000 units. Send your brief for quotation or sample review.": "Fashion and apparel rigid packaging from Pakoro. MOQ from 5,000.",
    "Premium Retail Packaging from Shenzhen Pakoro Packaging Co.,Ltd. Custom rigid packaging with MOQ from 5,000 units. Send your brief for quotation or sample review.": "Premium retail rigid packaging from Pakoro. MOQ from 5,000.",
    "Plan rigid box board, wrap papers, inserts, foil, emboss, lamination and UV with Shenzhen Pakoro Packaging Co.,Ltd. Custom premium rigid packaging, MOQ from 5,000.": "Plan rigid box board, wrap papers, inserts, foil, emboss, lamination and UV. MOQ from 5,000.",
    "Matte, Gloss & Soft-Touch Lamination from Shenzhen Pakoro Packaging Co.,Ltd. Plan board, wrap, finish and inserts for premium custom rigid boxes. MOQ from 5,000 units.": "Matte, gloss and soft-touch lamination for rigid boxes. Plan with Pakoro. MOQ from 5,000.",
    "Export Documentation: A planning list for packing and shipping documents. Custom rigid packaging guidance from Shenzhen Pakoro Packaging Co.,Ltd. MOQ from 5,000 units.": "Planning list for rigid box packing and shipping documents.",
    "Rigid box guides from Shenzhen Pakoro Packaging Co.,Ltd: structure, materials, inserts, artwork, sampling, import costs and export documentation. MOQ from 5,000 units.": "Rigid box buyer guides: structure, materials, inserts, artwork, sampling, import costs and export docs.",
    "Custom Rigid Box Design for custom rigid box buying. Planning steps, buyer questions and RFQ guidance from Shenzhen Pakoro Packaging Co.,Ltd. MOQ from 5,000 units.": "Custom rigid box design planning: structure, insert, wrap, print and finish.",
    "Custom Rigid Box Pricing for custom rigid box buying. Planning steps, buyer questions and RFQ guidance from Shenzhen Pakoro Packaging Co.,Ltd. MOQ from 5,000 units.": "Custom rigid box pricing: understand the cost drivers before comparing quotes.",
    "Importing Rigid Boxes for custom rigid box buying. Planning steps, buyer questions and RFQ guidance from Shenzhen Pakoro Packaging Co.,Ltd. MOQ from 5,000 units.": "Importing rigid boxes from China: Incoterms, freight, duties and delivery planning.",
    "Export Packing & Shipping for custom rigid box buying. Planning steps, buyer questions and RFQ guidance from Shenzhen Pakoro Packaging Co.,Ltd. MOQ from 5,000 units.": "Export packing and shipping for rigid box orders from China.",
}

def fix_titles_descs(text, fname):
    # title
    m = re.search(r'<title>(.*?)</title>', text)
    if m:
        title = html.unescape(m.group(1))
        new = TITLE_MAP.get(title, shorten_title(title))
        text = text.replace(f'<title>{m.group(1)}</title>', f'<title>{html.escape(new)}</title>', 1)
    # description
    m = re.search(r'<meta name="description" content="(.*?)">', text)
    if m:
        desc = html.unescape(m.group(1))
        new = DESC_MAP.get(desc, shorten_desc(desc))
        text = text.replace(f'<meta name="description" content="{m.group(1)}">', f'<meta name="description" content="{html.escape(new, quote=True)}">', 1)
    return text

def add_faq_schema(text):
    """Extract FAQ details and append FAQPage JSON-LD before </head>."""
    faqs = re.findall(r'<details class="faq-item"><summary>(.*?)</summary><p>(.*?)</p></details>', text)
    if not faqs:
        return text
    qa = []
    for q,a in faqs:
        qa.append({
            "@type": "Question",
            "name": re.sub(r'<[^>]+>', '', q).strip(),
            "acceptedAnswer": {"@type": "Answer", "text": re.sub(r'<[^>]+>', '', a).strip()}
        })
    schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": qa
    }
    return text.replace('</head>', f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>\n</head>', 1)

def add_home_schema(text):
    org = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Organization",
                "@id": "https://example.com/#org",
                "name": "RigidLuxe Packaging Co., Ltd.",
                "url": "https://example.com/",
                "logo": "https://example.com/assets/images/logo-rigidluxe.svg",
                "description": "Custom rigid box manufacturer from China. OEM/ODM magnetic, two-piece, drawer and book-style rigid boxes. MOQ from 5,000 units.",
                "address": {
                    "@type": "PostalAddress",
                    "streetAddress": "No.17, Building 28",
                    "addressLocality": "Shenzhen",
                    "addressCountry": "CN"
                },
                "contactPoint": {
                    "@type": "ContactPoint",
                    "contactType": "sales",
                    "telephone": "+86-131-4991-0371",
                    "whatsapp": "https://wa.me/8613149910371",
                    "email": "bpf2000@foxmail.com",
                    "areaServed": "Worldwide",
                    "availableLanguage": ["English", "Chinese"]
                },
                "sameAs": ["https://wa.me/8613149910371"]
            },
            {
                "@type": "WebSite",
                "@id": "https://example.com/#website",
                "url": "https://example.com/",
                "name": "RigidLuxe Packaging Co., Ltd.",
                "publisher": {"@id": "https://example.com/#org"},
                "potentialAction": {
                    "@type": "SearchAction",
                    "target": {"@type": "EntryPoint", "urlTemplate": "https://example.com/guides.html?q={search_term_string}"},
                    "query-input": "required name=search_term_string"
                }
            }
        ]
    }
    return text.replace('</head>', f'<script type="application/ld+json">{json.dumps(org, ensure_ascii=False)}</script>\n</head>', 1)

def fix_heading_skips(text, fname):
    # blog.html and guides.html: card grid titles are h3 without h2; change section head to h2 and cards to h3 already ok
    if fname == 'blog.html':
        text = text.replace('<p class="eyebrow">Journal</p>\n<h1>Packaging Notes for Global Buyers</h1>', '<p class="eyebrow">Journal</p>\n<h1>Packaging Notes for Global Buyers</h1>')
        # ensure section title after grid is h2 not h2? already h2. The skip is in cards h3 directly after h1. Wrap with h2.
        text = text.replace('<section class="section white"><div class="wrap"><div class="card-grid">', '<section class="section white"><div class="wrap"><h2 class="visually-hidden">Latest articles</h2><div class="card-grid">', 1)
        return text
    if fname == 'guides.html':
        text = text.replace('<section class="section white"><div class="wrap"><div class="card-grid">', '<section class="section white"><div class="wrap"><h2 class="visually-hidden">Buying guides</h2><div class="card-grid">', 1)
        return text
    if fname == 'materials-and-finishes.html':
        # the hub uses h3 for card titles; add h2 before grid
        text = text.replace('<section class="section white"><div class="wrap"><div class="card-grid">', '<section class="section white"><div class="wrap"><h2 class="visually-hidden">Material and finish categories</h2><div class="card-grid">', 1)
        return text
    if fname == 'quote.html':
        # sidebar h3 directly after h1; change sidebar h3 -> h2
        text = text.replace('<aside class="sidebar-card">\n          <h3>Prefer direct contact?</h3>', '<aside class="sidebar-card">\n          <h2>Prefer direct contact?</h2>')
        # also footer headings are h3 under no h2; footer is aside, acceptable but let's leave footer h3 as is (common pattern)
        return text
    return text

def improve_alts(text, fname):
    # make hero concept alt more descriptive and avoid thin alt
    text = text.replace('alt="Editorial studio arrangement of ivory magnetic, book-style and two-piece rigid boxes; concept reference only"',
                        'alt="Collection of custom rigid boxes including magnetic, book-style and two-piece structures on a warm ivory backdrop"')
    text = text.replace('alt="Editorial concept showing several rigid box structures on a warm ivory backdrop"',
                        'alt="Custom rigid box structures including two-piece, drawer and magnetic closure boxes displayed on a neutral backdrop"')
    return text

FOUR04 = '''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Page Not Found | RigidLuxe Packaging Co., Ltd.</title>
  <meta name="description" content="The page you requested was not found. Browse custom rigid box products, materials and buying guides or request a quote.">
  <link rel="canonical" href="https://example.com/404.html">
  <meta name="robots" content="noindex,nofollow">
  <link rel="stylesheet" href="assets/css/site.css">
  <link rel="icon" type="image/svg+xml" href="assets/images/favicon-rigidluxe.svg">
  <script>window.dataLayer=window.dataLayer||[];window.gtag=window.gtag||function(){window.dataLayer.push(arguments);};</script>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="index.html" aria-label="RigidLuxe Packaging Co., Ltd. home"><img class="brand-logo" src="assets/images/logo-rigidluxe.svg" alt="RigidLuxe Packaging Co., Ltd. logo" width="180" height="32"><span class="sr-only">RigidLuxe Packaging Co., Ltd.</span></a>
  </div>
</header>
<main id="main">
  <section class="page-hero">
    <div class="wrap">
      <nav class="breadcrumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span>Page not found</span></nav>
      <h1>Page Not Found</h1>
      <p>The page you are looking for does not exist or has been moved. Use the links below to continue.</p>
      <div class="hero-actions" style="margin-top:24px">
        <a class="btn" href="index.html" data-cta-event="404_home">Back to homepage</a>
        <a class="btn secondary" href="rigid-boxes.html" data-cta-event="404_products">Browse rigid box structures</a>
        <a class="btn gold" href="quote.html" data-cta-event="404_quote">Request a quote</a>
      </div>
    </div>
  </section>
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-bottom"><span>© 2026 RigidLuxe Packaging Co., Ltd. All rights reserved.</span><span>Add: No.17, Building 28, Shenzhen, China. MOQ from 5,000 units.</span></div>
  </div>
</footer>
<script src="assets/js/site.js" defer></script>
</body></html>'''


def apply_responsive_images(t):
    """Add width/height, srcset/sizes and lazy loading using the generated manifest."""
    manifest_path = Path(__file__).resolve().parent / "upgrade" / "_image_manifest.json"
    if not manifest_path.exists():
        return t
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    import re as _re

    def repl(m):
        tag = m.group(0)
        sm = _re.search(r'src="([^"]+)"', tag)
        if not sm:
            return tag
        src = sm.group(1)
        info = manifest.get(src)
        if not info:
            return tag
        out = tag
        if "width=" not in out:
            out = out.replace("<img ", f'<img width="{info["w"]}" height="{info["h"]}" ', 1)
        if "loading=" not in out:
            out = out.replace("<img ", '<img loading="lazy" decoding="async" ', 1)
        if "srcset=" not in out and info.get("variants"):
            ss = ", ".join(f'{v["webp"]} {v["w"]}w' for v in info["variants"])
            av = [v for v in info["variants"] if v.get("avif")]
            if av:
                avs = ", ".join(f'{v["avif"]} {v["w"]}w' for v in av)
                out = out.replace("<img ", f'<img srcset="{avs}" ', 1)
                out = out.replace("<img ", f'<img sizes="(max-width: 900px) 100vw, 50vw" ', 1)
                # keep webp as srcset via picture fallback: use src as webp, srcset avif requires picture; use type-agnostic approach:
                out = out.replace(f'srcset="{avs}"', f'srcset="{ss}"', 1)
            else:
                out = out.replace("<img ", f'<img srcset="{ss}" sizes="(max-width: 900px) 100vw, 50vw" ', 1)
        return out

    # Before adding lazy loading: the first content image of each page is the LCP candidate -> eager + high priority
    import re as _r2
    _imgs = [mm for mm in _r2.finditer(r"<img[^>]+>", t) if "logo-rigidluxe" not in mm.group(0)]
    if _imgs:
        _first = _imgs[0]
        _tag = _first.group(0)
        if "loading=" not in _tag:
            _new = _tag.replace("<img ", '<img loading="eager" decoding="async" fetchpriority="high" ', 1)
            t = t[:_first.start()] + _new + t[_first.end():]
    t = _re.sub(r"<img[^>]+>", repl, t)
    return t

def apply():
    fixed = []
    for f in sorted(SITE.glob('*.html')):
        t = f.read_text(encoding='utf-8')
        t = fix_titles_descs(t, f.name)
        t = fix_heading_skips(t, f.name)
        t = improve_alts(t, f.name)
        t = add_faq_schema(t)
        t = apply_responsive_images(t)
        if f.name == 'index.html':
            t = add_home_schema(t)
        f.write_text(t, encoding='utf-8')
        fixed.append(f.name)
    (SITE / '404.html').write_text(FOUR04, encoding='utf-8')
    print('patched', len(fixed), 'pages + 404.html')

if __name__ == '__main__':
    apply()
