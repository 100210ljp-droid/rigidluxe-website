#!/usr/bin/env python3
"""Build the static preview/production-ready site pages. Run from project root."""
from pathlib import Path
import json
import html
import os
from content_data import PRODUCTS, INDUSTRIES, MATERIALS, FACTORY, BUYING, GUIDES, BLOG_POSTS

SITE = Path(__file__).resolve().parent / "site"
ASSETS = SITE / "assets"
IMG = ASSETS / "images"
IMG.mkdir(parents=True, exist_ok=True)

# Global site settings
COMPANY = "RigidLuxe Packaging Co., Ltd."
EMAIL = "bpf2000@foxmail.com"
PHONE = "+86 131 4991 0371"
WHATSAPP_NUMBER = "8613149910371"
WHATSAPP_LINK = f"https://wa.me/{WHATSAPP_NUMBER}"
ADDRESS = "No.17, Building 28, Shenzhen, China"  # user asked: 17号28栋
MOQ = "5,000"
DOMAIN = os.environ.get("RIGIDLUXE_DOMAIN", "https://rigidluxe.com").rstrip("/")
ROBOTS = os.environ.get("RIGIDLUXE_ROBOTS", "index,follow")

# Ensure QR code images exist (downloaded separately)
for qr in ["wechat-qr-code.webp", "whatsapp-qr-code.webp"]:
    if not (IMG / qr).exists():
        print(f"WARNING: {qr} not found. Place a real QR image at {IMG / qr}")

# Inline SVG icons used across pages
ICONS = {
    "whatsapp": '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5.1-1.4A10 10 0 1 0 12 2Zm4.7 14.6c-.2.6-1.2 1.1-1.7 1.2-.4.1-.9.1-1.3-.1-.3-.1-.7-.3-1.1-.5-1.6-.9-2.6-2.4-2.7-2.5-.1-.1-.6-.8-.6-1.6s.4-1.1.5-1.3c.1-.2.3-.2.4-.2h.3c.1 0 .3 0 .4.2.2.2.6.8.7 1 .2.2.2.3 0 .5-.1.1-.2.3-.3.4-.1.1-.2.2-.1.4.1.2.5.8 1.1 1.3.8.7 1.4.9 1.6 1 .2 0 .3 0 .4-.1.1-.2.5-.6.6-.8.2-.2.3-.2.5-.1.2.1 1.2.6 1.4.7.2.1.3.2.4.2.1-.1.2-.4.2-.9Z"/></svg>',
    "phone": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.127.96.361 1.903.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0 1 22 16.92z"/></svg>',
    "email": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>',
    "upload": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>',
    "search": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><line x1="16.5" y1="16.5" x2="21" y2="21"/></svg>'
}

# Navigation config: 8 primary menus (execution brief Table 1)
# Each group: (group title, [(label, href, note_or_None), ...])
NAV_CONFIG = [
    ("Products", "rigid-boxes.html", [
        ("By structure", [
            ("Magnetic Closure Rigid Boxes", "magnetic-closure-rigid-boxes.html", "Book-style opening with hidden magnets"),
            ("Two-Piece Rigid Boxes", "two-piece-rigid-boxes.html", "Separate lid and base, stackable"),
            ("Drawer Rigid Boxes", "drawer-rigid-boxes.html", "Sliding tray with ribbon pull"),
            ("Book-Style Rigid Boxes", "book-style-rigid-boxes.html", "Hinged cover with spine detail"),
            ("Collapsible Rigid Boxes", "collapsible-rigid-boxes.html", "Flat-pack to cut freight volume"),
        ]),
        ("More structures", [
            ("Shoulder Neck Rigid Boxes", "shoulder-neck-rigid-boxes.html", "Stepped lid reveal"),
            ("Hinged Lid Rigid Boxes", "hinged-lid-rigid-boxes.html", "Connected cover and base"),
            ("Round Rigid Boxes", "round-rigid-boxes.html", "Cylindrical drums and hat-box style"),
            ("Rigid Gift Boxes", "rigid-gift-boxes.html", "Presentation gift formats"),
            ("Custom Shaped Boxes", "custom-shaped-boxes.html", "Die-cut outlines beyond rectangles"),
        ]),
    ]),
    ("Industries", "industries.html", [
        ("Beauty & personal care", [
            ("Perfume Packaging", "perfume-packaging.html", None),
            ("Cosmetic Packaging", "cosmetic-packaging.html", None),
            ("Skincare Packaging", "skincare-packaging.html", None),
            ("Candles Packaging", "candles-packaging.html", None),
            ("Hair Extensions Packaging", "hair-extensions-packaging.html", None),
        ]),
        ("Fashion & lifestyle", [
            ("Jewelry Packaging", "jewelry-packaging.html", None),
            ("Watches Packaging", "watches-packaging.html", None),
            ("Apparel Packaging", "fashion-apparel-packaging.html", None),
            ("Hats Packaging", "hats-packaging.html", None),
            ("Shoes Packaging", "shoes-packaging.html", None),
        ]),
        ("Food, drink & gifting", [
            ("Chocolate Packaging", "chocolate-packaging.html", None),
            ("Wine Packaging", "wine-packaging.html", None),
            ("Luxury Gift Packaging", "luxury-gift-packaging.html", None),
            ("Electronics Packaging", "electronics-packaging.html", None),
        ]),
    ]),
    ("Customize", "materials-and-finishes.html", [
        ("Materials & surface", [
            ("Materials & Finishes Library", "materials-and-finishes.html", "Board, wrap, foil, lamination, UV"),
            ("Printing", "custom-printing.html", "Offset, digital and special inks"),
            ("Foil Stamping", "hot-foil-stamping.html", "Gold, silver and specialty foils"),
            ("Embossing & Debossing", "embossing-debossing.html", "Raised and recessed relief"),
            ("Sustainable Packaging", "sustainable-packaging.html", "Paper-based and recyclable options"),
        ]),
        ("Structure add-ons", [
            ("Inserts", "inserts.html", "EVA, paperboard, XPE and trays"),
            ("Magnets", "magnets.html", "Hidden closures and strength planning"),
            ("Ribbon & Accessories", "ribbon-accessories.html", "Pulls, bows and trims"),
        ]),
    ]),
    ("Factory", "factory.html", [
        ("Visit & verify", [
            ("Factory Overview", "factory.html", "Company, location and capability"),
            ("Factory Tour", "factory-tour.html", "Step-by-step production walkthrough"),
            ("Equipment", "equipment.html", "Printing, die-cutting, forming"),
            ("Factory Videos", "factory-videos.html", "10 planned clips (footage pending)"),
        ]),
        ("Process & proof", [
            ("Manufacturing Process", "manufacturing-process.html", None),
            ("Quality Control", "quality-control.html", None),
            ("Certificates", "certificates.html", "Subject to document verification"),
            ("Warehouse & Shipping", "warehouse-shipping.html", None),
        ]),
    ]),
    ("Work", "gallery.html", [
        ("Showcase", [
            ("Product Gallery", "gallery.html", "Structures, finishes and details"),
            ("Packaging Case Studies", "packaging-case-studies.html", "Approved public projects only"),
            ("Customer Reviews", "customer-reviews.html", "Only approved, verifiable quotes"),
        ]),
    ]),
    ("Services", "services.html", [
        ("Develop the box", [
            ("OEM & ODM Manufacturing", "oem-odm-manufacturing.html", None),
            ("Structural Design", "custom-rigid-box-design.html", None),
            ("Samples", "custom-box-samples.html", None),
            ("Custom Process", "custom-process.html", None),
        ]),
        ("Buy & receive", [
            ("Wholesale & Bulk Orders", "bulk-orders.html", "Distributors, importers, multi-SKU"),
            ("Shipping & Delivery", "shipping-delivery.html", "Incoterms, 40HQ loading, CBM"),
            ("FAQs", "faqs.html", None),
        ]),
    ]),
    ("Resources", "guides.html", [
        ("Learn", [
            ("Blog", "blog.html", None),
            ("Buying Guides", "guides.html", None),
            ("Packaging Knowledge", "packaging-knowledge.html", None),
            ("Material Guides", "materials-and-finishes.html", None),
        ]),
        ("Decide & calculate", [
            ("Cost & Pricing", "rigid-box-cost-pricing.html", "6 cost topics and examples"),
            ("Shipping Tools", "packaging-shipping-tools.html", "CBM calculator and load planning"),
            ("Downloads", "downloads.html", "Checklists and templates"),
        ]),
    ]),
    ("About", "about.html", [
        ("Company", [
            ("About RigidLuxe", "about.html", None),
            ("Why Choose Us", "why-choose-us.html", None),
            ("Team", "team.html", "Profiles pending verification"),
            ("Exhibitions", "exhibitions.html", "Records pending verification"),
        ]),
        ("Talk to us", [
            ("Contact Us", "contact.html", None),
            ("Request a Quote", "quote.html", None),
            ("WhatsApp", "#whatsapp", None),
        ]),
    ]),
]

# Pages that exist but must not be linked from primary nav until documents arrive.
NAV_PENDING_PAGES = {"certificates.html", "factory-videos.html", "team.html", "exhibitions.html", "customer-reviews.html"}


def _nav_group_html(title, links):
    items = []
    for label, href, note in links:
        if href == "#whatsapp":
            items.append(f'<li><a href="{WHATSAPP_LINK}" target="_blank" rel="noopener" data-cta-event="nav_whatsapp">{html.escape(label)}</a></li>')
            continue
        if href in NAV_PENDING_PAGES:
            # Show as a non-clickable "verifying" item so no unverified claim is linked as live content.
            continue
        note_html = f'<span class="nav-note">{html.escape(note)}</span>' if note else ""
        items.append(f'<li><a href="{href}">{html.escape(label)}{note_html}</a></li>')
    if not items:
        return ""
    return f'<div class="nav-group"><p class="nav-group-title">{html.escape(title)}</p><ul>{"".join(items)}</ul></div>'


def build_mega_nav():
    menus = []
    for label, hub, groups in NAV_CONFIG:
        group_html = "".join(_nav_group_html(gt, links) for gt, links in groups)
        menus.append(
            f'<li class="nav-item has-mega">'
            f'<a class="nav-link" href="#" data-hub="{hub}" aria-haspopup="true" aria-expanded="false">{html.escape(label)}</a>'
            f'<div class="mega" role="group" aria-label="{html.escape(label)}">{group_html}'
            f'<div class="mega-foot"><a class="mega-all" href="{hub}">View all {html.escape(label.lower())} →</a></div></div>'
            f'</li>'
        )
    return "".join(menus)


header = f'''
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="index.html" aria-label="{COMPANY} home"><img class="brand-logo" src="assets/images/logo-rigidluxe.svg" alt="{COMPANY} logo" width="180" height="32"><span class="sr-only">{COMPANY}</span></a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="primary-nav">Menu</button>
    <nav class="primary-nav" id="primary-nav" aria-label="Primary navigation">
      <ul class="nav-list">{build_mega_nav()}</ul>
    </nav>
    <div class="header-actions">
      <button class="search-toggle" type="button" aria-expanded="false" aria-controls="site-search" aria-label="Search this site">{ICONS["search"]}</button>
      <a class="btn secondary" href="quote.html" data-cta-event="header_quote">Get a Quote</a>
    </div>
  </div>
  <div class="site-search" id="site-search" hidden>
    <div class="wrap">
      <form class="search-form" role="search" action="search.html" method="get">
        <label class="sr-only" for="q">Search RigidLuxe</label>
        <input id="q" name="q" type="search" placeholder="Search box structures, materials, guides…" autocomplete="off" required>
        <button class="btn" type="submit">Search</button>
      </form>
      <p class="search-hint">Try: magnetic box, EVA insert, 40HQ loading, MOQ, foil stamping</p>
    </div>
  </div>
</header>
'''.strip()

floating_bar = f'''
<div class="floating-contact" aria-label="Quick contact">
  <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener" class="floating-btn whatsapp" aria-label="WhatsApp" title="WhatsApp">{ICONS["whatsapp"]}</a>
  <a href="tel:{PHONE.replace(' ', '')}" class="floating-btn phone" aria-label="Phone" title="Phone">{ICONS["phone"]}</a>
  <a href="mailto:{EMAIL}" class="floating-btn email" aria-label="Email" title="Email">{ICONS["email"]}</a>
</div>
'''.strip()

footer = f'''
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid footer-grid-8">
      <div class="footer-brand">
        <a class="brand" href="index.html"><img class="brand-logo" src="assets/images/logo-rigidluxe-reversed.svg" alt="{COMPANY} logo" width="160" height="28"></a>
        <p>Custom rigid box manufacturer in Shenzhen, China. Factory-direct supply, OEM/ODM service and specification-based quotation for global brands and importers.</p>
      </div>
      <div class="footer-col"><h3>Rigid Boxes</h3><a href="magnetic-closure-rigid-boxes.html">Magnetic closure</a><a href="two-piece-rigid-boxes.html">Two-piece</a><a href="drawer-rigid-boxes.html">Drawer</a><a href="book-style-rigid-boxes.html">Book-style</a><a href="collapsible-rigid-boxes.html">Collapsible</a><a href="rigid-boxes.html">All structures →</a></div>
      <div class="footer-col"><h3>By Industry</h3><a href="perfume-packaging.html">Perfume</a><a href="cosmetic-packaging.html">Cosmetics</a><a href="jewelry-packaging.html">Jewelry</a><a href="wine-packaging.html">Wine</a><a href="chocolate-packaging.html">Chocolate</a><a href="industries.html">All industries →</a></div>
      <div class="footer-col"><h3>Customization</h3><a href="materials-and-finishes.html">Materials &amp; finishes</a><a href="custom-printing.html">Printing</a><a href="hot-foil-stamping.html">Foil stamping</a><a href="embossing-debossing.html">Embossing</a><a href="inserts.html">Inserts</a><a href="sustainable-packaging.html">Sustainable packaging</a></div>
      <div class="footer-col"><h3>Our Factory</h3><a href="factory.html">Factory overview</a><a href="factory-tour.html">Factory tour</a><a href="equipment.html">Equipment</a><a href="manufacturing-process.html">Manufacturing process</a><a href="quality-control.html">Quality control</a><a href="warehouse-shipping.html">Warehouse &amp; shipping</a></div>
      <div class="footer-col"><h3>Services</h3><a href="oem-odm-manufacturing.html">OEM &amp; ODM</a><a href="custom-rigid-box-design.html">Structural design</a><a href="custom-box-samples.html">Samples</a><a href="bulk-orders.html">Wholesale &amp; bulk</a><a href="shipping-delivery.html">Shipping &amp; delivery</a><a href="faqs.html">FAQs</a></div>
      <div class="footer-col"><h3>Resources</h3><a href="blog.html">Blog</a><a href="guides.html">Buying guides</a><a href="packaging-knowledge.html">Packaging knowledge</a><a href="rigid-box-cost-pricing.html">Cost &amp; pricing</a><a href="packaging-shipping-tools.html">Shipping tools</a><a href="downloads.html">Downloads</a></div>
      <div class="footer-col footer-contact">
        <h3>Contact</h3>
        <p>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <p>Tel/WhatsApp: <a href="tel:{PHONE.replace(' ', '')}">{PHONE}</a></p>
        <div class="qr-grid">
          <div><img src="assets/images/wechat-qr-code.webp" alt="WeChat QR Code" loading="lazy"><span>WeChat</span></div>
          <div><img src="assets/images/whatsapp-qr-code.webp" alt="WhatsApp QR Code" loading="lazy"><span>WhatsApp</span></div>
        </div>
        <p><a href="{WHATSAPP_LINK}" target="_blank" rel="noopener">Open WhatsApp chat →</a></p>
      </div>
    </div>
    <div class="footer-bottom"><span>© 2026 {COMPANY}. All rights reserved.</span><span>Add: {ADDRESS}. MOQ from {MOQ} units.</span><span><a href="quote.html">Get a Free Quote</a> · <a href="about.html">About</a> · <a href="contact.html">Contact</a></span></div>
  </div>
</footer>
<div class="mobile-cta-bar" aria-label="Quick inquiry"><a href="quote.html" data-cta-event="mobile_quote">Get a Quote</a><a href="{WHATSAPP_LINK}" data-cta-event="mobile_whatsapp">WhatsApp</a></div>
'''.strip()


end_scripts = '<script src="assets/js/site.js" defer></script>'

# Real product photography / rendered structure thumbnails (WebP)
PRODUCT_IMAGES = {
    "magnetic": ("assets/images/product-magnetic-closure.webp", "Premium ivory rigid box with hidden magnetic closure and champagne gold trim"),
    "two-piece": ("assets/images/product-two-piece.webp", "Premium navy two-piece rigid box with separate lid and base"),
    "drawer": ("assets/images/product-drawer.webp", "Premium black drawer rigid box with ribbon pull and velvet insert"),
    "book-style": ("assets/images/product-book-style.webp", "Premium ivory book-style rigid box opened like a book with visible spine"),
    "collapsible": ("assets/images/product-collapsible.webp", "Premium black collapsible rigid box shown assembled and flat-packed"),
    "shoulder-neck": ("assets/images/product-shoulder-neck.webp", "Premium ivory shoulder-neck rigid box with stepped lid reveal"),
    "hinged-lid": ("assets/images/product-hinged-lid.webp", "Premium navy hinged-lid rigid box with connected cover and gold lining"),
    "inserts": ("assets/images/product-insert-fit.webp", "Premium rigid box with custom black velvet insert fit"),
}

FACTORY_GALLERY = [
    ("assets/images/factory-production.webp", "Multi-unit offset printing line in a rigid box factory"),
    ("assets/images/factory-floor.webp", "Rigid box assembly line with workers and finished green boxes"),
    ("assets/images/factory-printing-press.webp", "Operator running a large sheet-fed printing press"),
    ("assets/images/factory-die-cutting.webp", "Operator feeding board into an automatic die-cutting machine"),
    ("assets/images/factory-foil-stamping.webp", "Hot foil stamping machines for metallic logo and accents"),
    ("assets/images/factory-box-wrapping.webp", "Workers wrapping rigid boxes with printed paper and foil"),
    ("assets/images/factory-quality-control.webp", "Worker checking box labeling and surface finish before packing"),
    ("assets/images/factory-export-packing.webp", "Cartons marked fragile stacked on warehouse shelving"),
    ("assets/images/factory-design-studio.webp", "Hands applying a label to a prototype rigid box"),
]

BLOG_IMAGES = {
    "top-10-shoe-box-manufacturers.html": "assets/images/article-shoe-box-two-piece.webp",
    "top-10-dry-fruit-box-manufacturers.html": "assets/images/article-dry-fruit-window-box.webp",
    "top-10-wine-box-manufacturers.html": "assets/images/article-wine-hinged-velvet-box.webp",
    "what-are-rigid-boxes.html": "assets/images/product-two-piece.webp",
    "rigid-box-dfm-rfq.html": "assets/images/factory-design-studio.webp",
    "sampling-and-production-approval.html": "assets/images/factory-quality-control.webp",
}

def factory_gallery_html():
    tiles = ''.join(f'<figure class="gallery-tile"><img src="{src}" alt="{html.escape(alt, quote=True)}" loading="lazy"><figcaption>{html.escape(alt)}</figcaption></figure>' for src, alt in FACTORY_GALLERY)
    return f'<div class="gallery-grid">{tiles}</div>'

def product_img(key, lazy=True):
    src, alt = PRODUCT_IMAGES[key]
    loading = ' loading="lazy"' if lazy else ''
    return f'<img src="{src}" alt="{html.escape(alt, quote=True)}"{loading}>'


_home_factory = [
    ("assets/images/factory-production.webp", "Multi-unit offset printing line"),
    ("assets/images/factory-floor.webp", "Rigid box assembly line"),
    ("assets/images/factory-printing-press.webp", "Sheet-fed offset printing press"),
    ("assets/images/factory-die-cutting.webp", "Automatic die-cutting"),
    ("assets/images/factory-foil-stamping.webp", "Hot foil stamping"),
    ("assets/images/factory-box-wrapping.webp", "Hand wrapping and assembly"),
    ("assets/images/factory-quality-control.webp", "Quality inspection and labeling"),
    ("assets/images/factory-export-packing.webp", "Export packing area"),
]
home_factory = ''.join(f'<figure class="gallery-tile"><img src="{s}" alt="{html.escape(a, quote=True)}" loading="lazy"><figcaption>{html.escape(a)}</figcaption></figure>' for s, a in _home_factory)

index_html = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Custom Rigid Box Manufacturer in China | {COMPANY}</title>
  <meta name="description" content="Custom rigid box manufacturer in China for magnetic, two-piece and drawer boxes. Send your product dimensions, order quantity and delivery postcode for a tailored quote.">
  <link rel="canonical" href="{DOMAIN}/">
  <meta name="robots" content="{ROBOTS}">
  <meta property="og:title" content="Custom Rigid Box Manufacturer in China | {COMPANY}">
  <meta property="og:description" content="Factory-direct rigid boxes from China. MOQ from {MOQ}. Request a quote via WhatsApp, email or file upload.">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{DOMAIN}/">
  <meta property="og:image" content="{DOMAIN}/assets/images/og-rigidluxe.jpg">
  <link rel="icon" type="image/svg+xml" href="assets/images/favicon-rigidluxe.svg">
  <link rel="apple-touch-icon" href="assets/images/apple-touch-icon-rigidluxe.png">
  <link rel="preload" href="assets/css/site.css" as="style">
  <link rel="stylesheet" href="assets/css/site.css">
  <script>window.dataLayer=window.dataLayer||[];window.gtag=window.gtag||function(){{window.dataLayer.push(arguments);}};</script>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
{header}
{floating_bar}
<main id="main">
  <section class="hero" id="hero">
    <div class="wrap hero-grid">
      <div class="hero-copy">
        <p class="eyebrow">China factory-direct rigid boxes</p>
        <h1>Custom Rigid Box Manufacturer in China</h1>
        <p class="hero-lead">Explore magnetic, two-piece and drawer boxes for your next collection. Send your product dimensions, order quantity and delivery postcode for a tailored quote.</p>
        <div class="hero-actions"><a class="btn" href="quote.html#rfq-form" data-cta-event="hero_quote">Get a Free Quote</a><a class="btn secondary" href="rigid-boxes.html" data-cta-event="hero_explore">Explore Our Boxes</a><a class="btn gold" href="quote.html#rfq-form" data-cta-event="hero_sample">Request a Sample</a></div>
        <ul class="hero-points"><li>MOQ from {MOQ} units</li><li>Structure-led design</li><li>Custom inserts &amp; finishes</li></ul>
      </div>
      <div class="hero-media"><img src="assets/images/hero-rigid-box-collection-concept.webp" alt="Collection of premium custom rigid boxes in ivory, charcoal and champagne gold"><div class="hero-caption">Premium rigid box collection: magnetic, two-piece, drawer, book-style and more.</div></div>
    </div>
  </section>
  <div class="trust-strip"><div class="wrap trust-grid"><div class="trust-item"><strong>Factory direct</strong><span>From Shenzhen, China</span></div><div class="trust-item"><strong>MOQ from {MOQ}</strong><span>Per structure &amp; size</span></div><div class="trust-item"><strong>OEM / ODM</strong><span>Custom structure &amp; print</span></div><div class="trust-item"><strong>WhatsApp / Email</strong><span>{PHONE}</span></div></div></div>

  <section class="section white" id="products">
    <div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Main product categories</p><h2>Rigid box structures for premium packaging.</h2></div><p>All structures are confirmed per project. Send your product size, artwork and quantity for a feasibility check.</p></div>
      <div class="card-grid">
        <article class="card"><div class="svg-thumb">{product_img("magnetic")}</div><div class="card-body"><span class="card-index">Structure 01</span><h3>Magnetic closure rigid boxes</h3><p>Book-style opening with a magnetic flap for gifts, tech and cosmetics.</p><a class="link" href="magnetic-closure-rigid-boxes.html">View magnetic boxes</a></div></article>
        <article class="card"><div class="svg-thumb">{product_img("two-piece")}</div><div class="card-body"><span class="card-index">Structure 02</span><h3>Two-piece rigid boxes</h3><p>Separate lid and base; clean, stackable presentation for retail.</p><a class="link" href="two-piece-rigid-boxes.html">View two-piece boxes</a></div></article>
        <article class="card"><div class="svg-thumb">{product_img("drawer")}</div><div class="card-body"><span class="card-index">Structure 03</span><h3>Drawer rigid boxes</h3><p>Sliding tray with optional ribbon pull for kits and accessories.</p><a class="link" href="drawer-rigid-boxes.html">View drawer boxes</a></div></article>
        <article class="card"><div class="svg-thumb">{product_img("book-style")}</div><div class="card-body"><span class="card-index">Structure 04</span><h3>Book-style rigid boxes</h3><p>Hinged presentation format with cover panels and spine detail.</p><a class="link" href="book-style-rigid-boxes.html">View book-style boxes</a></div></article>
        <article class="card"><div class="svg-thumb">{product_img("collapsible")}</div><div class="card-body"><span class="card-index">Structure 05</span><h3>Collapsible rigid boxes</h3><p>Flat-pack design to reduce freight volume for large orders.</p><a class="link" href="collapsible-rigid-boxes.html">View collapsible boxes</a></div></article>
        <article class="card"><div class="svg-thumb">{product_img("inserts")}</div><div class="card-body"><span class="card-index">Structure 06</span><h3>Inserts &amp; fit planning</h3><p>Paperboard, foam, EVA and tray inserts shaped to your product.</p><a class="link" href="inserts.html">View inserts</a></div></article>
      </div>
    </div>
  </section>

  <section class="section" id="factory-floor">
    <div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Inside the factory</p><h2>Production, printing, finishing and quality checks.</h2></div><p>These images show the typical rigid box workflow in Shenzhen. Equipment and timing are confirmed per project.</p></div>
      <div class="gallery-grid">{home_factory}</div>
      <p style="margin:22px 0 0"><a class="btn secondary" href="factory.html">Tour the factory</a> <a class="btn secondary" href="gallery.html" style="margin-left:10px">Open full gallery</a></p>
    </div>
  </section>

  <section class="section" id="solutions">
    <div class="wrap solutions-grid">
      <div><p class="eyebrow">Custom rigid box solutions</p><h2>One structure does not fit every product.</h2><p>Start with the product’s dimensions, weight, surface sensitivity, opening experience and shipping route. The structure, board, wrap, print, insert and packing plan follow from those inputs.</p><ul class="check-list"><li>Magnetic, two-piece, drawer, book-style and more</li><li>Paperboard and foam insert planning with sample checks</li><li>Print, foil, emboss/deboss, lamination and spot UV to confirm</li><li>RFQ inputs for size, quantity, artwork and destination</li></ul><a class="btn" href="rigid-boxes.html" data-cta-event="solutions_browse">Browse all rigid box structures</a></div>
      <div class="solutions-visual"><img src="assets/images/product-insert-fit.webp" alt="Premium rigid box with custom paperboard and foam insert fit" loading="lazy"></div>
    </div>
  </section>

  <section class="section white" id="materials">
    <div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Materials &amp; finishes</p><h2>Choose the surface and structure together.</h2></div><p>Board, wrap paper, print, foil, emboss, lamination and touch need a compatible production sequence. Confirm with the factory before finalizing.</p></div>
      <div class="material-strip">
        <div class="material-swatch"><div class="sample" style="background-image:url('assets/images/materials-finishes-overview.webp')"><span>Board &amp; wrap</span></div><div class="detail"><h3>Board &amp; wrap</h3><p>Grade, thickness, fold performance and wrap compatibility need confirmation.</p></div></div>
        <div class="material-swatch"><div class="sample" style="background-image:url('assets/images/factory-foil-stamping.webp')"><span>Foil, emboss &amp; UV</span></div><div class="detail"><h3>Surface effects</h3><p>Compare effect, tooling, handling and proofing requirements before choosing.</p></div></div>
        <div class="material-swatch"><div class="sample" style="background-image:url('assets/images/product-insert-fit.webp')"><span>Paper &amp; foam inserts</span></div><div class="detail"><h3>Product fit</h3><p>Protection is a design and test question; density, fit and removal need a sample.</p></div></div>
      </div>
      <p style="margin:22px 0 0"><a class="btn secondary" href="materials-and-finishes.html">Explore materials and finishes</a></p>
    </div>
  </section>

  <section class="section" id="capabilities">
    <div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Manufacturing capabilities</p><h2>Plan the workflow, then verify it with the factory.</h2></div><p>Capabilities are confirmed per project. The values below are planning subjects, not fixed guarantees.</p></div>
      <table class="capability-table"><thead><tr><th>Planning area</th><th>What to confirm</th><th>Notes</th></tr></thead><tbody><tr><td>MOQ</td><td>Minimum order quantity</td><td>From {MOQ} units; varies by structure, size and finish.</td></tr><tr><td>Structure</td><td>Which rigid-box openings and sizes the factory can repeat</td><td>Approved sample or technical sheet required.</td></tr><tr><td>Materials</td><td>Board, wrap, print and insert combinations that work together</td><td>Datasheet, swatch or supplier statement required.</td></tr><tr><td>Finishing</td><td>Foil, emboss/deboss, lamination, spot UV</td><td>Proofing feedback and compatibility check required.</td></tr><tr><td>Sampling</td><td>Sample type, revision scope, fee</td><td>Written sample plan and approval record required.</td></tr><tr><td>Export packing</td><td>Carton, pallet, moisture and destination documents</td><td>Packing specification and handoff checklist required.</td></tr></tbody></table>
    </div>
  </section>

  <section class="section dark" id="process">
    <div class="wrap"><div class="section-head"><div><p class="eyebrow">Customization process</p><h2>From specification to shipment, with a decision at every step.</h2></div><p>The steps are a proposed buying workflow. Actual sequence, timing and handoffs must be confirmed by the factory.</p></div><div class="process-grid"><div class="process-step"><span class="num">01</span><h3>Brief</h3><p>Send product dimensions, box style, quantity, print/finish direction, insert needs and destination.</p></div><div class="process-step"><span class="num">02</span><h3>Scope</h3><p>Review feasibility, material basis, tooling assumptions, quotation inputs and missing information.</p></div><div class="process-step"><span class="num">03</span><h3>Sample</h3><p>Confirm sample type, finish reference, structure check and approval method.</p></div><div class="process-step"><span class="num">04</span><h3>Production</h3><p>Release approved artwork and sample assumptions; agree checks and change control.</p></div><div class="process-step"><span class="num">05</span><h3>Export handoff</h3><p>Confirm carton, pallet, documents, Incoterm and destination responsibility.</p></div></div><p style="margin:24px 0 0"><a class="btn gold" href="how-to-order.html">See the ordering process</a></p></div>
  </section>

  <section class="section" id="quality">
    <div class="wrap"><div class="section-head"><div><p class="eyebrow">Quality control</p><h2>Use the approved reference to decide what “good” means.</h2></div><p>Inspection criteria must be agreed for each project. The site does not invent laboratory standards, AQL values or certification claims.</p></div><div class="qc-grid"><div class="qc-item"><h3>Reference</h3><p>Compare print, size, finish, closure and insert fit with the approved sample or control swatch.</p></div><div class="qc-item"><h3>Fit &amp; protection</h3><p>Check product clearance, removal, surface contact and anticipated transport handling.</p></div><div class="qc-item"><h3>Records</h3><p>Agree who records exceptions, approves revisions and releases the batch.</p></div></div><p style="margin:24px 0 0"><a class="btn secondary" href="quality-control.html">Review quality-control questions</a></p></div>
  </section>

  <section class="section dark" id="industries">
    <div class="wrap"><div class="section-head"><div><p class="eyebrow">Industries we serve</p><h2>Plan by product use, not by an industry label alone.</h2></div><p>Use these entry points to identify fit, protection, finish and destination questions for your product type.</p></div><div class="industry-grid"><a href="jewelry-packaging.html">Jewelry <small>Rigid box &amp; insert fit</small></a><a href="cosmetic-packaging.html">Cosmetics <small>Presentation &amp; protection</small></a><a href="skincare-packaging.html">Skincare <small>Set &amp; carton planning</small></a><a href="perfume-packaging.html">Perfume <small>Gift &amp; display formats</small></a><a href="fashion-apparel-packaging.html">Fashion &amp; apparel <small>Retail boxes</small></a><a href="luxury-gift-packaging.html">Luxury gifts <small>Premium presentation</small></a><a href="electronics-packaging.html">Electronics <small>Fit &amp; accessory kits</small></a><a href="consumer-goods-packaging.html">Consumer goods <small>Retail &amp; sets</small></a><a href="corporate-gift-packaging.html">Corporate gifts <small>Branded kits</small></a><a href="premium-retail-packaging.html">Premium retail <small>Counter &amp; shelf</small></a></div></div>
  </section>

  <section class="section white" id="why">
    <div class="wrap"><div class="section-head"><div><p class="eyebrow">Why choose our factory</p><h2>Choose the evidence, not a slogan.</h2></div><p>This site avoids unverified ranking, certificate, customer or capacity claims. The factory profile should be completed with documents and real production references before launch.</p></div><div class="why-grid"><div class="why-item"><h3>Specification clarity</h3><p>Every inquiry starts with dimensions, structure, material, finish, insert, quantity and destination.</p></div><div class="why-item"><h3>Evidence before claims</h3><p>Certificates, testing, lead time, MOQ and customer examples are shown only when the factory provides current evidence.</p></div><div class="why-item"><h3>Sample discipline</h3><p>The buyer and factory should agree what the sample proves before accepting it as a production reference.</p></div><div class="why-item"><h3>Export context</h3><p>Packing, documentation and Incoterm questions are handled as project variables, not automatic promises.</p></div></div></div>
  </section>

  <section class="section" id="faq">
    <div class="wrap"><div class="section-head"><div><p class="eyebrow">FAQ</p><h2>Questions buyers ask first.</h2></div><p>These are planning answers. Final MOQ, price, sample fee and lead time must be confirmed for your exact brief.</p></div><div class="faq-list"><details class="faq-item"><summary>What is a rigid box?</summary><p>A rigid box is a packaging format built around a stiff board structure and wrapped or finished surface, generally intended to protect and present a product. The exact construction depends on the opening style, board, wrap, print and insert.</p></details><details class="faq-item"><summary>What information do I need for a quote?</summary><p>Send the product dimensions and units, estimated quantity, box style, material or finish direction, insert requirements, destination country and reference artwork or images.</p></details><details class="faq-item"><summary>What is the MOQ?</summary><p>Our minimum order quantity starts from {MOQ} units. The actual MOQ depends on structure, size, materials, tooling, quantity and destination.</p></details><details class="faq-item"><summary>Can I request a sample before production?</summary><p>Use the sample request path and explain what you need to check: structure, print, surface finish, insert fit or packing. Sample scope, fee and timing need confirmation.</p></details><details class="faq-item"><summary>How do I contact you by WhatsApp?</summary><p>Message us on WhatsApp at <a href="{WHATSAPP_LINK}">{PHONE}</a> or scan the QR code in the footer. Include your product, quantity and destination for a faster reply.</p></details></div></div>
  </section>

  <section class="cta-band" id="quote-cta"><div class="wrap cta-inner"><div><h2>Ready to turn your packaging idea into a clear RFQ?</h2><p>Share the product, quantity, destination and any reference image. The first reply should identify missing inputs and the next practical step, not promise an unverified price or timeline.</p></div><div class="cta-actions"><a class="btn gold" href="quote.html" data-cta-event="footer_quote">Request a Quote</a><a class="btn ghost" href="quote.html" data-cta-event="footer_sample">Request a Sample</a><a class="btn ghost" href="{WHATSAPP_LINK}" target="_blank" rel="noopener" data-cta-event="footer_whatsapp">WhatsApp Contact</a></div></div></section>

@@HOME_EXTRA@@
</main>
{footer}
{end_scripts}
</body></html>'''

quote_html = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Request a Quote | {COMPANY}</title>
  <meta name="description" content="Request a custom rigid box quote. Tell us your product, box style, quantity, destination and upload reference artwork. MOQ from {MOQ} units.">
  <link rel="canonical" href="{DOMAIN}/quote.html">
  <meta name="robots" content="{ROBOTS}">
  <link rel="preload" href="assets/css/site.css" as="style">
  <link rel="stylesheet" href="assets/css/site.css">
  <script>window.dataLayer=window.dataLayer||[];window.gtag=window.gtag||function(){{window.dataLayer.push(arguments);}};</script>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
{header}
{floating_bar}
<main id="main">
  <section class="page-hero">
    <div class="wrap">
      <nav class="breadcrumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span>Request a Quote</span></nav>
      <h1>Request a Custom Rigid Box Quote</h1>
      <p>MOQ from {MOQ} units. Share your product details and reference files. We will reply with the next feasibility or quotation step.</p>
    </div>
  </section>

  <section class="section white" id="rfq-form">
    <div class="wrap">
      <div class="content-grid">
        <div>
          <form class="rfq-form" id="rfq-form" data-rfq-form novalidate enctype="multipart/form-data">
            <div class="form-row">
              <label for="name">Your name *</label>
              <input type="text" id="name" name="name" required placeholder="John Smith">
            </div>
            <div class="form-row">
              <label for="company">Company</label>
              <input type="text" id="company" name="company" placeholder="Brand or company name">
            </div>
            <div class="form-row">
              <label for="email">Business email *</label>
              <input type="email" id="email" name="email" required placeholder="you@company.com">
            </div>
            <div class="form-row">
              <label for="whatsapp">WhatsApp / Phone *</label>
              <input type="tel" id="whatsapp" name="whatsapp" required placeholder="+1 234 567 890">
            </div>
            <div class="form-row">
              <label for="country">Country / Region *</label>
              <input type="text" id="country" name="country" required placeholder="United States">
            </div>
            <div class="form-row">
              <label for="box-style">Box style</label>
              <select id="box-style" name="box_style">
                <option value="">Select a structure</option>
                <option value="magnetic">Magnetic closure</option>
                <option value="two-piece">Two-piece</option>
                <option value="drawer">Drawer / sliding</option>
                <option value="book-style">Book-style / hinged</option>
                <option value="collapsible">Collapsible</option>
                <option value="shoulder-neck">Shoulder / neck</option>
                <option value="hinged-lid">Hinged lid</option>
                <option value="not-sure">Not sure / need advice</option>
              </select>
            </div>
            <div class="form-row">
              <label for="box-size">Box size (L × W × H) &amp; unit</label>
              <input type="text" id="box-size" name="box_size" placeholder="e.g. 120 × 80 × 45 mm">
            </div>
            <div class="form-row">
              <label for="quantity">Estimated quantity *</label>
              <input type="text" id="quantity" name="quantity" required placeholder="MOQ from {MOQ} units">
            </div>
            <div class="form-row">
              <label for="destination">Delivery postcode / port</label>
              <input type="text" id="destination" name="destination" placeholder="e.g. 90001, Los Angeles or Jebel Ali">
            </div>
            <div class="form-row">
              <label for="material">Material / swatch code</label>
              <input type="text" id="material" name="material" placeholder="e.g. RL-GB-1200, RL-FN-FOILG">
            </div>
            <div class="form-row">
              <label for="swatch">Swatch code (from the materials library)</label>
              <input type="text" id="swatch" name="swatch" readonly placeholder="Opened from a swatch link">
            </div>
            <div class="form-row">
              <label for="requirements">Customization requirements</label>
              <textarea id="requirements" name="requirements" rows="4" placeholder="Material, print, finish, insert, destination port, Incoterm, target price, etc."></textarea>
            </div>
            <div class="form-row">
              <label for="file">Reference image / artwork</label>
              <div class="file-drop" id="file-drop">
                {ICONS["upload"]}
                <span>Drag &amp; drop a file here or click to browse</span>
                <input type="file" id="file" name="file" accept=".pdf,.ai,.psd,.jpg,.jpeg,.png,.webp,.zip">
              </div>
              <p class="file-name" id="file-name">No file selected</p>
              <p class="file-hint">Accepted: PDF, AI, PSD, JPG, PNG, WebP or ZIP. Maximum 15 MB per file.</p>
            </div>
            <div class="form-row">
              <label class="consent"><input type="checkbox" id="consent" name="consent" required> I agree that RigidLuxe may use these details to reply to my inquiry. See the <a href="privacy-policy.html">privacy policy</a>.</label>
              <input type="text" name="website" id="website" class="hp-field" tabindex="-1" autocomplete="off" aria-hidden="true">
            </div>
            <div class="form-row form-actions">
              <button type="submit" class="btn">Send Inquiry</button>
              <a class="btn secondary" href="{WHATSAPP_LINK}" target="_blank" rel="noopener">Message on WhatsApp</a>
            </div>
            <div class="form-status" id="form-status" role="status" aria-live="polite"></div>
          </form>
        </div>
        <aside class="sidebar-card">
          <h3>Prefer direct contact?</h3>
          <p>WhatsApp is usually the fastest way to confirm a brief.</p>
          <p><strong>WhatsApp:</strong> <a href="{WHATSAPP_LINK}">{PHONE}</a></p>
          <p><strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></p>
          <p><strong>Address:</strong> {ADDRESS}</p>
          <a class="btn gold" href="{WHATSAPP_LINK}" target="_blank" rel="noopener">Open WhatsApp</a>
        </aside>
      </div>
    </div>
  </section>
</main>
{footer}
{end_scripts}
<script>
(function(){{
  var drop=document.getElementById('file-drop'),input=document.getElementById('file'),name=document.getElementById('file-name');
  if(drop&&input){{drop.addEventListener('click',function(){{input.click();}});
  input.addEventListener('change',function(){{name.textContent=input.files[0]?input.files[0].name:'No file selected';}});
  drop.addEventListener('dragover',function(e){{e.preventDefault();drop.classList.add('active');}});
  drop.addEventListener('dragleave',function(){{drop.classList.remove('active');}});
  drop.addEventListener('drop',function(e){{e.preventDefault();drop.classList.remove('active');if(e.dataTransfer.files.length){{input.files=e.dataTransfer.files;name.textContent=input.files[0].name;}}}});
  }}
  (function(){{
    var qp=new URLSearchParams(location.search);
    function set(id,v){{var el=document.getElementById(id);if(el&&v){{el.value=v;}}}}
    set('swatch',qp.get('swatch'));
    if(qp.get('product')){{var r=document.getElementById('requirements');if(r&&!r.value){{r.value='Product: '+qp.get('product');}}}}
    if(qp.get('box_style')) set('box-style',qp.get('box_style'));
    if(qp.get('cbm')){{var r2=document.getElementById('requirements');if(r2){{r2.value=(r2.value?r2.value+String.fromCharCode(10):'')+'CBM estimate: '+qp.get('cbm')+' m3'+(qp.get('pack')?' | Packing: '+qp.get('pack'):'');}}}}
    if(qp.get('qty')){{var q=document.getElementById('quantity');if(q&&!q.value){{q.value=qp.get('qty');}}}}
  }})();
}})();
</script>
</body></html>'''

def page_shell(title, description, canonical_path, body, extra_script="", og_type="website", og_image=None, robots=None, extra_head=""):
    """Return one complete HTML page with shared header, footer and tracking shell."""
    canonical = f"{DOMAIN}/{canonical_path.lstrip('/')}" if canonical_path else f"{DOMAIN}/"
    og_image_url = f"{DOMAIN}/{og_image.lstrip('/')}" if og_image else f"{DOMAIN}/assets/images/og-rigidluxe.jpg"
    robots_val = robots or ROBOTS
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(description, quote=True)}">
  <link rel="canonical" href="{canonical}">
  <meta name="robots" content="{robots_val}">
  <meta property="og:title" content="{html.escape(title, quote=True)}">
  <meta property="og:description" content="{html.escape(description, quote=True)}">
  <meta property="og:type" content="{og_type}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{og_image_url}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" type="image/svg+xml" href="assets/images/favicon-rigidluxe.svg">
  <link rel="apple-touch-icon" href="assets/images/apple-touch-icon-rigidluxe.png">
  <link rel="preload" href="assets/css/site.css" as="style">
  <link rel="stylesheet" href="assets/css/site.css">
  <script>window.dataLayer=window.dataLayer||[];window.gtag=window.gtag||function(){{window.dataLayer.push(arguments);}};</script>
{extra_head}</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
{header}
{floating_bar}
<main id="main">
{body}
</main>
{footer}
{end_scripts}
{extra_script}
</body></html>'''


def btn(label, href, cls="btn", event=None):
    event_attr = f' data-cta-event="{event}"' if event else ""
    return f'<a class="{cls}" href="{href}"{event_attr}>{label}</a>'


def faq_html(items):
    if not items:
        return ""
    rows = []
    for q, a in items:
        rows.append(f'<details class="faq-item"><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>')
    return '<div class="faq-list">' + "".join(rows) + '</div>'


def page_hero(eyebrow, title, lead, crumb, compact=False, primary_href="quote.html#rfq-form", sample=True, whatsapp=True):
    crumb_html = f'<nav class="breadcrumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span>{html.escape(crumb)}</span></nav>' if crumb else ''
    cls = "page-hero compact" if compact else "page-hero"
    actions = btn("Request a Quote", primary_href, "btn", "hero_quote")
    if sample:
        actions += btn("Request a Sample", "quote.html#rfq-form", "btn gold", "hero_sample")
    if whatsapp:
        actions += f'<a class="btn secondary" href="{WHATSAPP_LINK}" target="_blank" rel="noopener" data-cta-event="hero_whatsapp">WhatsApp Contact</a>'
    return f'<section class="{cls}"><div class="wrap">{crumb_html}<p class="eyebrow">{html.escape(eyebrow)}</p><h1>{html.escape(title)}</h1><p>{html.escape(lead)}</p><div class="hero-actions">{actions}</div></div></section>'


def page_grid_hero(eyebrow, title, lead, crumb, image, image_alt, chips=None, image_caption="Premium rigid box structure reference. Production is confirmed against an approved physical sample."):
    crumbs = f'<nav class="breadcrumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span>{html.escape(crumb)}</span></nav>' if crumb else ''
    chip_html = ''.join(f'<span>{html.escape(c)}</span>' for c in (chips or []))
    return f'''<section class="page-hero split"><div class="wrap page-hero-grid">
      <div>{crumbs}<p class="eyebrow">{html.escape(eyebrow)}</p><h1>{html.escape(title)}</h1><p>{html.escape(lead)}</p>{f'<div class="hero-chips">{chip_html}</div>' if chip_html else ''}<div class="hero-actions">{btn("Request a Quote", "quote.html#rfq-form", "btn", "hero_quote")}{btn("Request a Sample", "quote.html#rfq-form", "btn gold", "hero_sample")}<a class="btn secondary" href="{WHATSAPP_LINK}" target="_blank" rel="noopener" data-cta-event="hero_whatsapp">WhatsApp Contact</a></div></div>
      <figure class="page-visual"><img src="{image}" alt="{html.escape(image_alt, quote=True)}" loading="lazy"><figcaption>{html.escape(image_caption)}</figcaption></figure>
    </div></section>'''


def all_known_items():
    return PRODUCTS + INDUSTRIES + MATERIALS + FACTORY + BUYING + [{"slug": s, "title": t, "tagline": ""} for s, t, _ in GUIDES]


def related_cards(slugs, all_items=None):
    if all_items is None:
        all_items = PRODUCTS + INDUSTRIES + MATERIALS + FACTORY + BUYING
    by_slug = {p["slug"]: p for p in all_items}
    cards = []
    for slug in slugs:
        item = by_slug.get(slug)
        if not item:
            continue
        cards.append(f'<article class="card"><div class="card-body"><span class="card-index">RELATED</span><h3>{html.escape(item["title"])}</h3><p>{html.escape(item.get("tagline", ""))}</p><a class="link" href="{item["slug"]}">Read more</a></div></article>')
    return '<div class="card-grid">' + ''.join(cards) + '</div>' if cards else ''


def cta_band(title, copy, primary="Request a Quote", primary_href="quote.html", secondary="WhatsApp Contact", third=None):
    third_html = f'<a class="btn ghost" href="{third[0]}" data-cta-event="cta_third">{html.escape(third[1])}</a>' if third else ''
    return f'''<section class="cta-band"><div class="wrap cta-inner"><div><h2>{html.escape(title)}</h2><p>{html.escape(copy)}</p></div><div class="cta-actions">{btn(primary, primary_href, "btn gold", "cta_quote")}<a class="btn ghost" href="{WHATSAPP_LINK}" target="_blank" rel="noopener" data-cta-event="cta_whatsapp">{html.escape(secondary)}</a>{third_html}</div></div></section>'''


PRODUCT_EXTRA = {
    "magnetic-closure-rigid-boxes.html": {
        "gallery": [
            ("assets/images/product-magnetic-closure.webp", "Premium ivory rigid box with hidden magnetic closure and champagne gold trim"),
            ("assets/images/product-insert-fit.webp", "Magnetic closure box opened to show fitted insert and product cavity"),
            ("assets/images/factory-box-wrapping.webp", "Wrapping a rigid box with printed paper during assembly"),
            ("assets/images/materials-finishes.webp", "Paper, board and gold foil samples used for magnetic box finishes"),
        ],
        "line": [("assets/images/factory-die-cutting.webp", "Die-cutting greyboard panels for the magnetic box body"),
                 ("assets/images/factory-foil-stamping.webp", "Hot foil stamping the lid logo area"),
                 ("assets/images/factory-quality-control.webp", "Final quality check and labeling before packing")],
    },
    "two-piece-rigid-boxes.html": {
        "gallery": [
            ("assets/images/product-two-piece.webp", "Premium two-piece rigid box with warm ivory wrap, separate lid and base"),
            ("assets/images/product-shoulder-neck.webp", "Shoulder-neck comparison showing the lid-over-base fit"),
            ("assets/images/factory-box-wrapping.webp", "Hand-wrapping the lid and base with printed paper"),
            ("assets/images/factory-export-packing.webp", "Finished two-piece boxes packed in export cartons"),
        ],
        "line": [("assets/images/factory-die-cutting.webp", "Cutting lid and base boards to size"),
                 ("assets/images/factory-printing-press.webp", "Printing wrap sheets for the lid"),
                 ("assets/images/factory-quality-control.webp", "Checking lid fit and surface finish before packing")],
    },
    "drawer-rigid-boxes.html": {
        "gallery": [
            ("assets/images/product-drawer.webp", "Premium drawer rigid box with sliding tray and ribbon pull detail"),
            ("assets/images/product-insert-fit.webp", "Drawer tray with fitted insert for small accessories"),
            ("assets/images/factory-box-wrapping.webp", "Wrapping the sleeve and tray during assembly"),
            ("assets/images/materials-finishes.webp", "Wrap paper and ribbon options for drawer boxes"),
        ],
        "line": [("assets/images/factory-die-cutting.webp", "Cutting sleeve and tray panels"),
                 ("assets/images/factory-foil-stamping.webp", "Foil stamping the sleeve face"),
                 ("assets/images/factory-quality-control.webp", "Checking tray travel, fit and surface finish")],
    },
    "book-style-rigid-boxes.html": {
        "gallery": [
            ("assets/images/product-book-style.webp", "Premium book-style rigid box with hinged cover and visible spine detail"),
            ("assets/images/product-magnetic-closure.webp", "Magnetic closure variation of the book-style format"),
            ("assets/images/factory-box-wrapping.webp", "Wrapping the cover and spine with book wrap paper"),
            ("assets/images/materials-finishes.webp", "Book wrap paper and cover finish samples"),
        ],
        "line": [("assets/images/factory-die-cutting.webp", "Cutting cover and spine boards"),
                 ("assets/images/factory-foil-stamping.webp", "Foil stamping the cover area"),
                 ("assets/images/factory-quality-control.webp", "Checking hinge action, cover alignment and finish")],
    },
    "collapsible-rigid-boxes.html": {
        "gallery": [
            ("assets/images/product-collapsible.webp", "Premium collapsible rigid box shown in flat-pack and assembled form"),
            ("assets/images/product-two-piece.webp", "Assembled two-piece format for comparison"),
            ("assets/images/factory-box-wrapping.webp", "Pre-creasing and wrapping collapsible panels"),
            ("assets/images/factory-export-packing.webp", "Flat-packed collapsible boxes ready for export cartons"),
        ],
        "line": [("assets/images/factory-die-cutting.webp", "Die-cutting fold lines and corner details"),
                 ("assets/images/factory-printing-press.webp", "Printing wrap sheets for collapsible panels"),
                 ("assets/images/factory-quality-control.webp", "Checking corner strength and assembly finish")],
    },
    "shoulder-neck-rigid-boxes.html": {
        "gallery": [
            ("assets/images/product-shoulder-neck.webp", "Premium shoulder-neck rigid box with stepped lid reveal and clean fit"),
            ("assets/images/product-two-piece.webp", "Two-piece comparison with separate lid and base"),
            ("assets/images/factory-box-wrapping.webp", "Wrapping the neck step with printed paper"),
            ("assets/images/materials-finishes.webp", "Wrap paper and foil samples for neck details"),
        ],
        "line": [("assets/images/factory-die-cutting.webp", "Cutting neck and lid boards"),
                 ("assets/images/factory-foil-stamping.webp", "Foil stamping the lid face"),
                 ("assets/images/factory-quality-control.webp", "Checking lid drop, clearance and finish")],
    },
    "hinged-lid-rigid-boxes.html": {
        "gallery": [
            ("assets/images/product-hinged-lid.webp", "Premium hinged-lid rigid box with connected cover and secure closure"),
            ("assets/images/product-book-style.webp", "Book-style comparison with hinged cover"),
            ("assets/images/factory-box-wrapping.webp", "Wrapping the hinge and cover joint"),
            ("assets/images/materials-finishes.webp", "Cover wrap and finish samples"),
        ],
        "line": [("assets/images/factory-die-cutting.webp", "Cutting cover and base boards"),
                 ("assets/images/factory-foil-stamping.webp", "Foil stamping the cover area"),
                 ("assets/images/factory-quality-control.webp", "Checking hinge action and closure finish")],
    },
}


def product_gallery_html(item):
    extra = PRODUCT_EXTRA.get(item["slug"])
    if not extra:
        return ""
    tiles = ''.join(
        f'<figure class="gallery-tile"><img src="{s}" alt="{html.escape(a, quote=True)}" loading="lazy"><figcaption>{html.escape(a)}</figcaption></figure>'
        for s, a in extra["gallery"]
    )
    return (
        '<section class="section white"><div class="wrap">'
        '<div class="section-head"><div><p class="eyebrow">Product gallery</p><h2>Structure, insert, finish and production views.</h2></div>'
        '<p>Images show the typical construction. Your final box is confirmed against an approved sample.</p></div>'
        f'<div class="gallery-grid">{tiles}</div></div></section>'
    )


def product_line_html(item):
    extra = PRODUCT_EXTRA.get(item["slug"])
    if not extra:
        return ""
    tiles = ''.join(
        f'<figure class="gallery-tile small"><img src="{s}" alt="{html.escape(a, quote=True)}" loading="lazy"><figcaption>{html.escape(a)}</figcaption></figure>'
        for s, a in extra["line"]
    )
    return (
        '<section class="section"><div class="wrap">'
        '<div class="section-head"><div><p class="eyebrow">How it is made</p><h2>From board to finished box.</h2></div>'
        '<p>This is the typical production sequence. Equipment, timing and checks are confirmed for each project.</p></div>'
        f'<div class="gallery-grid compact">{tiles}</div></div></section>'
    )


def product_page_html(item):
    """AIDA product page (Attention -> Interest -> Desire -> Action) with SEO/GEO schema.

    Copy lives in upgrade/_data_aida.py; the renderer is upgrade/_aida_page.py.
    Falls back to the previous layout if a slug has no AIDA entry yet.
    """
    aida = getattr(_NP, "AIDA_COPY", {}).get(item["slug"])
    if aida:
        body, schema = _NP.aida_page(_ctx, item, aida)
        return page_shell(aida["meta_title"], aida["meta_desc"], item["slug"], body, extra_head=schema, og_type="product")
    # legacy fallback for structures without an AIDA entry
    specs = ''.join(f'<tr><th>{html.escape(k)}</th><td>{html.escape(v)}</td></tr>' for k, v in item["specs"])
    list_items = ''.join(f'<li>{html.escape(x)}</li>' for x in item["best_for"])
    benefit_list = ''.join(f'<li>{html.escape(x)}</li>' for x in item["benefits"])
    image = item["image"] if (SITE / item["image"]).exists() else "assets/images/hero-rigid-box-collection-concept.webp"
    body = f'''{page_grid_hero(item["eyebrow"], item["title"], item["tagline"], "Products", image, item["image_alt"], [
        f"MOQ from {MOQ} units", "Custom structure & finish", "OEM / ODM support"
    ])}
    <section class="section white"><div class="wrap split-copy"><div><p class="eyebrow">Overview</p><h2>Design the structure around your product.</h2><p>{html.escape(item["intro"])}</p><p>{html.escape(item["buyer_note"])}</p><div class="hero-actions">{btn("Request a Quote", "quote.html#rfq-form", "btn", "product_quote")}{btn("Request a Sample", "quote.html#rfq-form", "btn gold", "product_sample")}{btn("Message on WhatsApp", WHATSAPP_LINK, "btn secondary", "product_whatsapp")}</div></div><div class="detail-card"><h3>Best suited for</h3><ul class="plain-list">{list_items}</ul></div></div></section>
    <section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Why this structure</p><h2>Practical reasons buyers choose it.</h2></div><p>Final structure, board and finish must be confirmed on a physical sample for your exact product.</p></div><ul class="feature-list">{benefit_list}</ul></div></section>
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Specification planning</p><h2>What to confirm before sampling.</h2></div><p>These are planning fields, not fixed production guarantees. Send the product details for a feasibility review.</p></div><table class="capability-table"><tbody>{specs}</tbody></table></div></section>
    {product_line_html(item)}
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">FAQ</p><h2>Questions for this box style.</h2></div><p>Answers below are general planning guidance. Exact MOQ, sample fee, price and lead time require a project-specific confirmation.</p></div>{faq_html(item["faq"])}</div></section>
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Buyer guides</p><h2>Read next before you approve the sample.</h2></div><p>These buyer guides explain the points that most often need a clear decision.</p></div><div class="card-grid">{''.join(f'<article class="card"><div class="card-body"><span class="card-index">BUYER GUIDE</span><h3>{html.escape(t)}</h3><p>{html.escape(s)}</p><a class="link" href="{sl}">Open guide</a></div></article>' for sl, t, s in GUIDES[:3])}</div></div></section>
    {cta_band("Ready to review this rigid box style?", "Send your size, quantity, artwork and destination. The first reply will identify missing inputs and the next practical step.")}'''
    return page_shell(f'{item["title"]} | {COMPANY}',
                      f'{item["title"]} from {COMPANY}. Custom premium rigid packaging with MOQ from {MOQ} units. Request a quote, sample or WhatsApp review.',
                      item["slug"], body)


def industry_page_html(item):
    focus = ''.join(f'<li>{html.escape(x)}</li>' for x in item["focus"])
    planning = ''.join(f'<li>{html.escape(x)}</li>' for x in item["planning"])
    body = f'''{page_grid_hero(item["eyebrow"], item["title"], item["tagline"], "Industries", "assets/images/factory-design-studio.webp", f"Packaging design and structure planning for {item["title"]}", [f"MOQ from {MOQ}", "Custom inserts", "Export packing planning"])}
    <section class="section white"><div class="wrap two-col"><div><p class="eyebrow">What matters</p><h2>Build the pack for the product and the way it is sold.</h2><p>{html.escape(item["intro"])}</p><h3>Key design checkpoints</h3><ul class="check-list">{focus}</ul></div><div class="detail-card"><h3>Planning checklist</h3><ul class="plain-list">{planning}</ul></div></div></section>
    <section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">How to brief this project</p><h2>Give the factory enough context to make a useful proposal.</h2></div><p>Dimensions, quantity, artwork and destination are the minimum inputs. Add the insert and packing needs for a stronger first response.</p></div><div class="process-grid light">{''.join(f'<div class="process-step"><span class="num">{num}</span><h3>{title}</h3><p>{copy}</p></div>' for num, title, copy in [("01", "Product", "Share dimensions, weight and any fragile points."), ("02", "Presentation", "Choose opening style and the intended unboxing moment."), ("03", "Finish", "Tell us print, color, foil, emboss or lamination direction."), ("04", "Insert", "Explain how many pieces and how they should be held."), ("05", "Delivery", "Set quantity, destination and required documents.")])}</div></div></section>
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">FAQ</p><h2>Common questions for this market.</h2></div><p>These are general planning answers; the factory should confirm the final specification.</p></div>{faq_html(item["faq"])}</div></section>
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Related pages</p><h2>Connect industry needs to a structure.</h2></div><p>Choose a structure and insert direction, then send the brief for feasibility review.</p></div>{related_cards(item["related"], PRODUCTS)}</div></section>
    {cta_band("Have a packaging brief for this market?", "Share the product, quantity, destination and any reference image so we can recommend a practical next step.")}'''
    return page_shell(f'{item["title"]} | {COMPANY}', f'{item["title"]} from {COMPANY}. Custom rigid packaging with MOQ from {MOQ} units. Send your brief for quotation or sample review.', item["slug"], body)


def materials_page_html(item):
    sections = []
    for s in item["sections"]:
        if len(s) == 3:
            title, copy, href = s
            sections.append(f'<article class="material-card"><h3>{html.escape(title)}</h3><p>{html.escape(copy)}</p><a class="link" href="{href}">Learn more</a></article>')
        else:
            title, copy = s
            sections.append(f'<article class="material-card"><h3>{html.escape(title)}</h3><p>{html.escape(copy)}</p></article>')
    hero_img = MATERIAL_IMAGES.get(item["slug"], "assets/images/materials-finishes-overview.webp")
    body = f'''{page_grid_hero(item["eyebrow"], item["title"], item["tagline"], "Materials", hero_img, f"Premium material reference for {item['title']}")}
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Material planning</p><h2>Start with the product. Then match the materials.</h2></div><p>{html.escape(item["intro"])}</p></div><div class="material-card-grid">{''.join(sections)}</div></div></section>
    <section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Compatibility check</p><h2>What to ask before approving a finish.</h2></div><p>These are factory review questions. They protect the sample and production approval process.</p></div><div class="qc-grid"><div class="qc-item"><h3>Board and size</h3><p> Confirm board grade and wall build for the box size, product weight and stacking requirement.</p></div><div class="qc-item"><h3>Wrap and fold</h3><p>Check how the wrap paper creases and wraps at corners. Paper direction and surface texture matter.</p></div><div class="qc-item"><h3>Finish sequence</h3><p>Foil, emboss, UV, varnish and lamination need a compatible order and a proof before production.</p></div></div></div></section>
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">FAQ</p><h2>Material and finish questions.</h2></div><p>Ask the factory to confirm the selected materials and finish combination for your exact box.</p></div>{faq_html(item["faq"])}</div></section>
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Related pages</p><h2>Related detail pages.</h2></div><p>Check the next material or product planning page.</p></div>{related_cards(item["related"], PRODUCTS + MATERIALS)}</div></section>
    {cta_band("Need help choosing materials?", "Send your reference image, box size and product details. We can discuss board, wrap, finish and insert options.")}'''
    return page_shell(f'{item["title"]} | {COMPANY}', f'{item["title"]} from {COMPANY}. Plan board, wrap, finish and inserts for premium custom rigid boxes. MOQ from {MOQ} units.', item["slug"], body)


def factory_page_html(item):
    steps = ''.join(f'<div class="process-step"><span class="num">{num}</span><h3>{html.escape(title)}</h3><p>{html.escape(copy)}</p></div>' for num, title, copy in item["steps"])
    body = f'''{page_grid_hero(item["eyebrow"], item["title"], item["tagline"], "Factory", "assets/images/factory-production.webp", f"Rigid box production line and workflow for {item["title"]}", ["Shenzhen, China", f"MOQ from {MOQ}", "Direct RFQ contact"])}
    <section class="section white"><div class="wrap two-col"><div><p class="eyebrow">Overview</p><h2>Planning before production.</h2><p>{html.escape(item["intro"])}</p><div class="hero-actions">{btn("Request a Quote", "quote.html#rfq-form", "btn", "factory_quote")}{btn("WhatsApp Us", WHATSAPP_LINK, "btn gold", "factory_whatsapp")}</div></div><div class="detail-card"><h3>Factory snapshot</h3><ul class="plain-list"><li>{html.escape(COMPANY)}</li><li>{html.escape(ADDRESS)}</li><li>Email: {EMAIL}</li><li>Tel/WhatsApp: {PHONE}</li></ul></div></div></section>
    <section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Workflow</p><h2>A clear sequence from brief to handoff.</h2></div><p>The actual sequence and timing are confirmed for each project before sampling or production.</p></div><div class="process-grid light">{steps}</div><p class="section-note">All factory capability, certifications, timing and capacity claims require current evidence and project confirmation.</p></div></section>
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Inside the factory</p><h2>Production floor, printing, finishing and quality checks.</h2></div><p>These images show the typical rigid box workflow. Equipment, capacity and timing are confirmed for each project.</p></div>{factory_gallery_html()}</div></section>
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Buyer checklist</p><h2>Bring these questions to the quotation.</h2></div><p>A useful brief helps the factory respond with a feasible specification, sample scope and quotation basis.</p></div><div class="qc-grid"><div class="qc-item"><h3>Product</h3><p>Dimensions, weight, material, fragile areas and accessories.</p></div><div class="qc-item"><h3>Packaging</h3><p>Structure, box size, insert, print, finish and artwork status.</p></div><div class="qc-item"><h3>Shipment</h3><p>Quantity, destination, Incoterm, packing and documents.</p></div></div></div></section>
    <section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">FAQ</p><h2>Questions about working with us.</h2></div><p>If your question depends on the product or destination, include those details in your message.</p></div>{faq_html(item["faq"])}</div></section>
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Related pages</p><h2>Continue the project.</h2></div><p>Use these pages to prepare a stronger brief or compare the next step.</p></div>{related_cards(item["related"], FACTORY + BUYING + PRODUCTS + MATERIALS)}</div></section>
    {cta_band("Let’s review your packaging requirement.", "Share the product, size, quantity, artwork and destination. We will confirm the next feasibility or quotation step.")}'''
    return page_shell(f'{item["title"]} | {COMPANY}', f'{item["title"]} at {COMPANY}. Custom rigid box manufacturing planning from Shenzhen, China. MOQ from {MOQ} units.', item["slug"], body)


def buying_page_html(item):
    steps = ''.join(f'<div class="process-step"><span class="num">{num}</span><h3>{html.escape(title)}</h3><p>{html.escape(copy)}</p></div>' for num, title, copy in item["steps"])
    body = f'''{page_hero(item["eyebrow"], item["title"], item["tagline"], "Buying guides")}
    <section class="section white"><div class="wrap two-col"><div><p class="eyebrow">Overview</p><h2>Start with a clear brief, then confirm each step.</h2><p>{html.escape(item["intro"])}</p><div class="hero-actions">{btn("Request a Quote", "quote.html#rfq-form", "btn", "buying_quote")}{btn("Request a Sample", "quote.html#rfq-form", "btn gold", "buying_sample")}{btn("WhatsApp", WHATSAPP_LINK, "btn secondary", "buying_whatsapp")}</div></div><div class="detail-card"><h3>Quick facts</h3><ul class="plain-list"><li>MOQ from {MOQ} units</li><li>Custom structure and finishes</li><li>{html.escape(ADDRESS)}</li><li>{EMAIL}</li></ul></div></div></section>
    <section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Step by step</p><h2>What to confirm in this part of the project.</h2></div><p>Use this as a planning checklist. The exact scope and timing are confirmed in the quotation and sample plan.</p></div><div class="process-grid light">{steps}</div></div></section>
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">FAQ</p><h2>Common buyer questions.</h2></div><p>For a project-specific answer, send the box size, quantity and destination.</p></div>{faq_html(item["faq"])}</div></section>
    <section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Related pages</p><h2>Keep planning.</h2></div><p>Read the next page before you release artwork or approve a sample.</p></div>{related_cards(item["related"], BUYING + PRODUCTS + FACTORY + MATERIALS)}</div></section>
    {cta_band("Need a next-step review?", "Tell us what stage the project is at and what decision you need to make.")}'''
    return page_shell(f'{item["title"]} | {COMPANY}', f'{item["title"]} for custom rigid box buying. Planning steps, buyer questions and RFQ guidance from {COMPANY}. MOQ from {MOQ} units.', item["slug"], body)


INDUSTRY_IMAGES = {
    "jewelry-packaging.html": "assets/images/product-magnetic-closure.webp",
    "cosmetic-packaging.html": "assets/images/product-shoulder-neck.webp",
    "skincare-packaging.html": "assets/images/product-drawer.webp",
    "perfume-packaging.html": "assets/images/product-shoulder-neck.webp",
    "fashion-apparel-packaging.html": "assets/images/product-two-piece.webp",
    "luxury-gift-packaging.html": "assets/images/product-book-style.webp",
    "electronics-packaging.html": "assets/images/product-magnetic-closure.webp",
    "consumer-goods-packaging.html": "assets/images/product-collapsible.webp",
    "corporate-gift-packaging.html": "assets/images/product-book-style.webp",
    "premium-retail-packaging.html": "assets/images/product-magnetic-closure.webp",
}


def product_hub_html():
    cards = []
    img_key_map = {
        "magnetic-closure": "magnetic", "two-piece": "two-piece", "drawer": "drawer",
        "book-style": "book-style", "collapsible": "collapsible",
        "shoulder-neck": "shoulder-neck", "hinged-lid": "hinged-lid",
    }
    for i, item in enumerate(PRODUCTS, 1):
        img_key = img_key_map[item["slug"].replace("-rigid-boxes.html", "")]
        cards.append(f'<article class="card"><div class="svg-thumb">{product_img(img_key)}</div><div class="card-body"><span class="card-index">Structure {i:02d}</span><h3>{html.escape(item["title"])}</h3><p>{html.escape(item["tagline"])}</p><a class="link" href="{item["slug"]}">Explore this structure</a></div></article>')
    body = f'''{page_hero("Product catalog", "Custom Rigid Box Structures", "Compare the main rigid box formats by opening, structure, insert and presentation. Every configuration is confirmed for your product, quantity and destination.", "Products")}
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Choose by structure</p><h2>Find the format that fits the product.</h2></div><p>Use these pages to identify your structure, then send dimensions, quantity, artwork and destination for a feasibility-based quotation.</p></div><div class="card-grid">{''.join(cards)}</div></div></section>
    <section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Selection guide</p><h2>Structure is one part of the decision.</h2></div><p>Opening style, product fit, materials and finish work together. A physical sample is the best way to check the result.</p></div><div class="qc-grid"><div class="qc-item"><h3>Choose the opening</h3><p>Magnetic, hinged, sliding or separate lid changes the customer experience and the board planning.</p></div><div class="qc-item"><h3>Plan the insert</h3><p>A fitted tray, divider or foam insert protects the product and controls the reveal.</p></div><div class="qc-item"><h3>Agree the surface</h3><p>Paper, print, foil, emboss, lamination and UV should be confirmed with a proof.</p></div></div></div></section>
    {cta_band("Not sure which rigid box structure fits?", "Send a product photo, dimensions and quantity. We can compare two practical structures in the first reply.")}'''
    return page_shell(f"Custom Rigid Box Structures | {COMPANY}", f"Compare custom rigid box structures from {COMPANY}: magnetic closure, two-piece, drawer, book-style, collapsible, shoulder-neck and hinged-lid. MOQ from {MOQ}.", "rigid-boxes.html", body)


MATERIAL_IMAGES = {
    "materials-and-finishes.html": "assets/images/materials-finishes-overview.webp",
    "paper-and-board.html": "assets/images/paperboard-board-samples.webp",
    "wrap-papers.html": "assets/images/wrap-papers-samples.webp",
    "surface-finishes.html": "assets/images/finish-surface-finishes.webp",
    "inserts.html": "assets/images/finish-insert-fit.webp",
    "hot-foil-stamping.html": "assets/images/finish-hot-foil-stamping.webp",
    "embossing-debossing.html": "assets/images/finish-emboss-deboss.webp",
    "matte-gloss-lamination.html": "assets/images/finish-lamination.webp",
    "spot-uv-and-varnish.html": "assets/images/finish-spot-uv.webp",
}

def materials_hub_html():
    cards=[]
    for item in MATERIALS:
        img = MATERIAL_IMAGES.get(item["slug"], "assets/images/materials-finishes.webp")
        cards.append(f'<article class="card"><div class="svg-thumb"><img src="{img}" alt="{html.escape(item["title"], quote=True)} reference" loading="lazy"></div><div class="card-body"><span class="card-index">MATERIAL &amp; FINISH</span><h3>{html.escape(item["title"])}</h3><p>{html.escape(item["tagline"])}</p><a class="link" href="{item["slug"]}">View planning guide</a></div></article>')
    body = f'''{page_hero("Materials hub", "Materials & Finishes", "Choose the board, wrap, print, surface finish and insert as one system. Compatibility should be confirmed on a physical sample before production.", "Materials")}
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Board, wrap, finish & insert</p><h2>Every material choice connects to the others.</h2></div><p>See the typical board, print, foil, lamination and insert options used in rigid box production. Confirm the exact combination on a sample.</p></div><div class="card-grid">{''.join(cards)}</div></div></section>
    <section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Material gallery</p><h2>Reference images for board, print and finish.</h2></div><p>These images show the typical materials and equipment involved. Real color, texture and performance are confirmed with a sample.</p></div><div class="gallery-grid compact">{''.join(f'<figure class="gallery-tile small"><img src="{s}" alt="{html.escape(a, quote=True)}" loading="lazy"><figcaption>{html.escape(a)}</figcaption></figure>' for s, a in [("assets/images/finish-surface-finishes.webp","Surface finish sample board"),("assets/images/finish-hot-foil-stamping.webp","Hot foil stamping on a rigid box"),("assets/images/finish-emboss-deboss.webp","Embossed and debossed paper finish"),("assets/images/finish-lamination.webp","Matte, gloss and soft-touch lamination"),("assets/images/finish-spot-uv.webp","Spot UV and varnish highlights"),("assets/images/finish-insert-fit.webp","Custom insert fit")])}</div></div></section>
    {cta_band("Need a material recommendation?", "Send the box style, size, artwork and finish direction. We can suggest a compatible sample brief.")}'''
    return page_shell(f"Rigid Box Materials & Finishes | {COMPANY}", f"Plan rigid box board, wrap papers, inserts, foil, emboss, lamination and UV with {COMPANY}. Custom premium rigid packaging, MOQ from {MOQ}.", "materials-and-finishes.html", body)




def shoe_box_manufacturers_article_html():
    """Top 10 Shoe Box Manufacturers buyer shortlist article (long-form landing page)."""
    ai_note = "AI-generated illustrative rendering, not a customer project. Actual board, wrap, colour and finish are confirmed on a physical sample."

    def ai_img(src, alt, caption):
        return (f'<figure class="article-figure"><img src="{src}" alt="{html.escape(alt, quote=True)}" '
                f'width="1200" height="800" loading="lazy">'
                f'<figcaption>{html.escape(caption)} <span class="ai-flag">AI-generated illustration</span></figcaption></figure>')

    def vendor(rank, name, url, domain_label, region, facts, why, best_for, verify):
        fact_items = ''.join(f'<li>{f}</li>' for f in facts)
        return f'''<article class="vendor-card" id="vendor-{rank}">
  <div class="vendor-rank"><span>0{rank}</span></div>
  <div class="vendor-body">
    <div class="vendor-head"><h3>{html.escape(name)}</h3><a class="vendor-site" href="{url}" target="_blank" rel="noopener nofollow">{html.escape(domain_label)}</a></div>
    <p class="vendor-meta">{html.escape(region)}</p>
    <ul class="vendor-facts">{fact_items}</ul>
    <p class="vendor-why">{why}</p>
    <p class="vendor-best"><strong>Best fit for:</strong> {html.escape(best_for)}</p>
    <p class="vendor-verify"><strong>Verify before ordering:</strong> {html.escape(verify)}</p>
  </div>
</article>'''

    body = f'''
{page_grid_hero("Top 10 Shoe Box Manufacturers", "Top 10 Shoe Box Manufacturers: A Buyer's Shortlist", "A buyer's shortlist of global and Chinese shoe box manufacturers, plus what to ask before you place an order.", "Top 10 Shoe Box Manufacturers", "assets/images/article-shoe-box-two-piece.webp", "AI-generated illustration of a navy two-piece rigid shoe box with a white sneaker", ["Rigid shoe boxes", "Folding cartons", "MOQ and sampling notes"], "AI-generated illustrative rendering, not a customer project. Actual board, wrap, colour and finish are confirmed on a physical sample.")}

<section class="section white">
  <div class="wrap article-column">
    <p class="eyebrow">Direct answer</p>
    <p class="direct-answer">For a custom rigid shoe box, start with RigidLuxe for OEM/ODM work from 5,000 units per size, then compare Pakoro and the specialist Chinese factories below on MOQ, structure range and export documentation. This shortlist covers ten manufacturers and distributors you can quote against, plus the questions that decide which one fits your project.</p>

    <div class="takeaways">
      <h2>Key takeaways</h2>
      <ul>
        <li>Shoe boxes are usually either folding cartons or rigid two-piece, drawer and book-style boxes. The structure you pick drives tooling, MOQ and unit price more than the printing does.</li>
        <li>RigidLuxe works from 5,000 units per structure per size; two sizes at 2,500 each cannot be combined to reach that minimum.</li>
        <li>Chinese manufacturers in this list quote MOQs from 100 sets to 5,000 units, so the lowest MOQ is rarely the lowest total cost.</li>
        <li>Ask every supplier for board thickness in mm or gsm, wrap paper weight separately, and the exact inside and outside box dimensions.</li>
        <li>A gift shoe box is not a shipping carton. Request a separate transit-test report before you rely on it as an outer pack.</li>
        <li>Prices, sample fees and lead times in this article are project-specific and must be confirmed in writing.</li>
      </ul>
    </div>

    <nav class="article-toc" aria-label="Table of contents">
      <h2>In this article</h2>
      <ol>
        <li><a href="#how-ranked">How this shortlist is organized</a></li>
        <li><a href="#shortlist">The top 10 shoe box manufacturers</a></li>
        <li><a href="#compare">Side-by-side comparison</a></li>
        <li><a href="#cost">What a shoe box order costs</a></li>
        <li><a href="#checklist">Buyer checklist before you order</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
      </ol>
    </nav>
  </div>
</section>

<section class="section" id="how-ranked">
  <div class="wrap article-column">
    <p class="eyebrow">Method</p>
    <h2>How this shortlist is organized</h2>
    <p>This is a buyer's shortlist, not a laboratory ranking. Each manufacturer was reviewed on four dimensions that change what a first order actually feels like:</p>
    <ul class="check-list">
      <li><strong>Structure range.</strong> Whether the factory makes rigid two-piece, drawer, book-style and collapsible boxes, or only folding cartons.</li>
      <li><strong>MOQ and sampling.</strong> The stated minimum order quantity and whether a physical sample is offered before production.</li>
      <li><strong>Capacity and equipment.</strong> Press type, finishing lines and plant size, taken from the supplier's own published pages.</li>
      <li><strong>Sourcing transparency.</strong> Whether MOQ, lead time and export documents are published in a way a first-time importer can verify.</li>
    </ul>
    <p class="ai-note">{ai_note}</p>
    <div class="notice-box">Rankings reflect publicly available information reviewed in December 2026 and are not an endorsement or a guarantee of quality. Confirm every figure directly with the supplier before you place an order.</div>
  </div>
</section>

<section class="section white" id="shortlist">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">The shortlist</p><h2>Top 10 shoe box manufacturers</h2></div><p>RigidLuxe and Pakoro are listed first as the two China-based rigid box specialists this site compares. The remaining eight are footnoted with the specific pages that were checked.</p></div>

    {vendor(1, "RigidLuxe", "https://rigidluxe.com/", "rigidluxe.com", "Shenzhen, Guangdong, China - rigid box OEM/ODM",
            ["OEM and ODM rigid box manufacturer focused on two-piece, drawer, book-style and collapsible structures",
             "MOQ from 5,000 units per structure per size; two sizes at 2,500 units each cannot be combined",
             "Board, wrap paper, print, foil, emboss, lamination and insert specified as one system",
             "Export documentation and sample briefs handled through the quote process"],
            "RigidLuxe is positioned first because the site documents structure-by-structure planning, a published MOQ rule and a sample-first workflow. That makes it the easiest starting point when you need a rigid shoe box rather than a folding carton.",
            "Custom rigid shoe boxes, drawer and book-style packs, and projects that need a sample before a production run.",
            "Board thickness in mm or gsm, wrap paper weight, box inside and outside dimensions, sample fee and lead time.")}

    {vendor(2, "Pakoro", "https://pakoro.com/", "pakoro.com", "China - custom packaging and sourcing",
            ["Custom packaging supplier covering rigid boxes and related print finishing",
             "Positioned as a sourcing and custom-packaging partner for export buyers",
             "Product, structure and material pages published on the supplier site"],
            "Pakoro is listed second as the companion China sourcing option to RigidLuxe. Buyers who want a second quote on the same brief, or a supplier that handles a broader packaging basket, can send the same specification.",
            "Second-source quotes and buyers who want one supplier across several packaging components.",
            "MOQ per structure and size, whether rigid boxes are made in-house or subcontracted, sample turnaround and Incoterms.")}

    {vendor(3, "Dongguan Jinying Packaging", "https://www.gpspacking.com/", "gpspacking.com", "Dongguan, China and Hai Phong, Vietnam",
            ["Founded 1996, with production in Dongguan and a plant in Hai Phong, Vietnam",
             "Roughly 9,500 sqm of floor space stated on the supplier site",
             "MOQ is stated inconsistently across pages (1,000 and 500 appear in different places)"],
            "Jinying is the most established rigid box specialist on this list by founding year, and the Vietnam plant is a practical option when a buyer is diversifying country of origin.",
            "Buyers who need a long-established factory and a second country of manufacture.",
            "Which MOQ figure applies, how Vietnam and China quotes differ, and who holds the export licence for each plant.")}

    {vendor(4, "Linglongrui", "https://www.fancypackagingboxes.com/", "fancypackagingboxes.com", "Shenzhen, China",
            ["Founded 2000, with roughly 200 to 300 staff stated",
             "Heidelberg and Komori offset presses plus finishing lines",
             "Export stated to more than 100 countries"],
            "Linglongrui is a mid-sized specialist that pairs European offset presses with a wide export footprint, which usually means artwork files and shipping documents are handled routinely.",
            "Brands that want offset print quality on a mid-volume rigid box run.",
            "Which press a given job runs on, the MOQ for rigid shoe boxes specifically, and whether a white sample is provided.")}

    {vendor(5, "Oneway Printing", "https://www.printpackagingboxes.com/", "printpackagingboxes.com", "China - printing and packaging",
            ["Trading since 2004 according to the supplier site",
             "Staff and floor-area figures differ between pages (400 to 600 staff and 13,000 sqm vs 5,000 sqm)",
             "Offer both folding cartons and rigid boxes"],
            "Oneway is a broad-line printer rather than a rigid-box-only house. That is useful when a shoe line needs matching cartons and gift boxes from one source.",
            "Mixed programs: folding cartons for stock and rigid boxes for premium tiers.",
            "Which facility makes the rigid boxes, the correct floor-area figure, and the MOQ split by structure.")}

    {vendor(6, "Liyang Paper", "https://www.liyangprinting.com/", "liyangprinting.com", "China - paper printing and packaging",
            ["Founding year is given as both 1999 and 2010 on different pages",
             "About 200 staff and 10,000 sqm stated",
             "MOQ quoted as both 500 and 1,000 depending on the page"],
            "Liyang sits in the low-MOQ end of the specialist group, which suits a first test run or a limited colourway.",
            "Trial orders and small launch runs before a full-size program.",
            "The correct MOQ and founding date, and whether low-MOQ pricing holds at the 5,000-unit level.")}

    {vendor(7, "Shanghai Unison", "https://paperbagchina.en.made-in-china.com/", "paperbagchina.en.made-in-china.com", "Shanghai, China - paper bags and boxes",
            ["Verified marketplace storefront dated 2008-04-09 with about 155 staff and 14,852 sqm stated",
             "Published MOQ of 500 units with a tiered price ladder from about US$0.96 down to US$0.19 per unit",
             "Marketplace Diamond Member since 2020 and a 5.0 rating from 11 reviews"],
            "Unison is the easiest factory in this list to model on price, because the marketplace storefront publishes a full tier ladder rather than a single 'contact us' figure.",
            "Budget modelling and buyers who want a published price ladder before they enquire.",
            "What the US$0.19 tier requires, whether the price includes printing and finishing, and the real unit weight for shipping.")}

    {vendor(8, "Guangzhou Xinyi", "https://www.gzxinyiprint.com/", "gzxinyiprint.com", "Guangzhou, China",
            ["MOQ stated from 100 sets, the lowest unit minimum on this list",
             "Specialist in printed paper boxes and gift packaging"],
            "Xinyi is the entry point for sample-level volumes. A 100-set minimum is useful for photography, trade shows or a single boutique launch.",
            "Very small trial runs, samples for photography and short launch batches.",
            "Per-unit cost at 100 sets versus 5,000, whether a custom size is possible at that volume, and stock board options.")}

    {vendor(9, "Smurfit Westrock", "https://www.smurfitkappa.com/", "smurfitkappa.com", "Global - corrugated and paper-based packaging",
            ["Global paper-based packaging group; its clothing and apparel sector page explicitly lists shoe box packaging",
             "Strength is corrugated and folded carton production at scale rather than rigid gift boxes"],
            "Smurfit Westrock is the benchmark for volume carton supply and for buyers who need a transit-ready shoe carton rather than a gift box.",
            "Corrugated and folding-carton shoe boxes at large volume, and transit packaging for e-commerce.",
            "Local plant coverage for your destination, minimum order volumes per plant, and whether rigid gift boxes are offered at all.")}

    {vendor(10, "PCA (Packaging Corporation of America)", "https://www.packagingcorp.com/", "packagingcorp.com", "United States - containerboard and corrugated",
            ["US containerboard and corrugated packaging producer",
             "No shoe-specific packaging page was found during this review; the fit is inferred from its corrugated product range"],
            "PCA is included for buyers who want a domestic US supply point for corrugated shoe cartons. Its fit for gift-grade shoe boxes is unverified from public pages.",
            "US-based corrugated shoe cartons and domestic replenishment.",
             "Whether shoe boxes are a served category, the nearest plant, and local minimums. Treat this entry as unverified until confirmed.")}

    {ai_img("assets/images/article-shoe-box-insert-fit.webp",
            "AI-generated illustration of a black rigid shoe box with moulded pulp insert and finger slot",
            "Insert design changes the box depth and the unit cost more than most buyers expect. A moulded pulp or EVA insert must be quoted with the box, not after it.")}
  </div>
</section>

<section class="section" id="compare">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">Comparison</p><h2>Side-by-side comparison</h2></div><p>Figures below are as published by each supplier in December 2026. Where a supplier states two different values, both are shown.</p></div>
    <div class="table-scroll">
      <table class="capability-table article-table">
        <thead><tr><th>#</th><th>Manufacturer</th><th>Base</th><th>Stated MOQ</th><th>Main strength</th></tr></thead>
        <tbody>
          <tr><td>1</td><td><a href="#vendor-1">RigidLuxe</a></td><td>China</td><td>5,000 per structure per size</td><td>Rigid box OEM/ODM, sample-first workflow</td></tr>
          <tr><td>2</td><td><a href="#vendor-2">Pakoro</a></td><td>China</td><td>Confirm per structure</td><td>Companion sourcing and custom packaging</td></tr>
          <tr><td>3</td><td><a href="#vendor-3">Dongguan Jinying</a></td><td>China / Vietnam</td><td>500 or 1,000 (pages differ)</td><td>Established 1996, two-country production</td></tr>
          <tr><td>4</td><td><a href="#vendor-4">Linglongrui</a></td><td>China</td><td>Confirm per structure</td><td>Heidelberg and Komori offset, 100+ export markets</td></tr>
          <tr><td>5</td><td><a href="#vendor-5">Oneway Printing</a></td><td>China</td><td>Confirm per structure</td><td>Folding cartons and rigid boxes in one house</td></tr>
          <tr><td>6</td><td><a href="#vendor-6">Liyang Paper</a></td><td>China</td><td>500 or 1,000 (pages differ)</td><td>Low-MOQ specialist for trial runs</td></tr>
          <tr><td>7</td><td><a href="#vendor-7">Shanghai Unison</a></td><td>China</td><td>500</td><td>Published tiered price ladder</td></tr>
          <tr><td>8</td><td><a href="#vendor-8">Guangzhou Xinyi</a></td><td>China</td><td>100 sets</td><td>Lowest unit minimum on this list</td></tr>
          <tr><td>9</td><td><a href="#vendor-9">Smurfit Westrock</a></td><td>Global</td><td>Per plant</td><td>Corrugated and carton scale</td></tr>
          <tr><td>10</td><td><a href="#vendor-10">PCA</a></td><td>United States</td><td>Per plant</td><td>Domestic US corrugated supply</td></tr>
        </tbody>
      </table>
    </div>
    <p class="table-note">MOQ is the manufacturer's own published figure and is not normalized. A 500-unit MOQ at one factory and a 5,000-unit MOQ at another are not comparable prices per unit.</p>
  </div>
</section>

<section class="section white" id="cost">
  <div class="wrap article-column">
    <p class="eyebrow">Worked example</p>
    <h2>What a shoe box order costs</h2>
    <p>Unit price alone misleads, because Chinese quotation ladders fall steeply with volume. Using the published tier ladder from Shanghai Unison's marketplace storefront, a folding paper box drops from roughly US$0.96 per unit at the top tier to about US$0.19 per unit at volume.</p>
    <div class="calc-example">
      <p><strong>Illustrative calculation:</strong> 5,000 units at a US$0.23 entry tier = <strong>US$1,150</strong> in goods cost.</p>
      <p>At US$0.96 per unit the same 5,000 units would cost US$4,800. The difference is volume terms, not a better box.</p>
      <p>The same principle applies to rigid boxes: a 5,000-unit run carries a materially lower unit cost than a 500-unit trial, but the trial is still the right first step if the artwork, board and insert are not yet proven.</p>
    </div>
    <p class="ai-note">Prices above are published marketplace figures used for modelling only. They exclude freight, duty, insert, printing and finishing unless the supplier states otherwise.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {cta_band("Need a shoe box quote?", "Send the shoe size, box structure, quantity per size and destination. We can confirm the MOQ path and sample brief in the first reply.")}
  </div>
</section>

<section class="section white" id="checklist">
  <div class="wrap article-column">
    <p class="eyebrow">Before you order</p>
    <h2>Buyer checklist before you order</h2>
    <ol class="check-list">
      <li>State the shoe size and the box's <strong>inside net dimensions</strong> separately from its <strong>finished outside dimensions</strong>.</li>
      <li>Specify board thickness in mm or gsm, and wrap paper weight as a separate figure. Grammage does not convert directly to thickness.</li>
      <li>Confirm the structure: two-piece, drawer, book-style or collapsible. A magnetic closure and a book-style box can coexist.</li>
      <li>Ask for the MOQ per structure and per size, not one blended number.</li>
      <li>Request a physical sample and confirm the sample fee, courier cost and whether it is credited against production.</li>
      <li>Decide whether the gift box is the shipping carton. If not, request a separate transit-test report for the outer pack.</li>
      <li>Get the export documents list in writing: invoice, packing list, certificate of origin and any test report.</li>
      <li>Confirm Incoterms, lead time from sample approval, and who pays duty and freight.</li>
    </ol>
    {ai_img("assets/images/article-shoe-box-collapsible.webp",
            "AI-generated illustration of a collapsible rigid shoe box shown assembled and flat-packed",
            "Collapsible rigid boxes cut freight volume but change the assembly step. Confirm who assembles the box and how it is shipped.")}
  </div>
</section>

<section class="section" id="faq">
  <div class="wrap article-column">
    <p class="eyebrow">FAQ</p>
    <h2>Frequently asked questions</h2>
    <details open><summary>What is the MOQ for a custom rigid shoe box?</summary><p>RigidLuxe works from 5,000 units per structure per size. Other manufacturers in this list quote from 100 sets to 1,000 units, but the lower the MOQ, the higher the unit price usually is.</p></details>
    <details><summary>Can two sizes be combined to reach the MOQ?</summary><p>Not at RigidLuxe. Two sizes at 2,500 units each cannot be combined to reach the 5,000-unit minimum, because each size needs its own setup.</p></details>
    <details><summary>Is a shoe box the same as a shipping carton?</summary><p>No. A gift shoe box is not a tested outer carton. If the box must survive parcel shipping, request a transit-test report for the outer packaging separately.</p></details>
    <details><summary>What board is used for rigid shoe boxes?</summary><p>Rigid boxes use greyboard wrapped in printed paper. Ask for the greyboard thickness in mm and the wrap paper weight in gsm as two separate figures, because grammage does not convert directly to thickness.</p></details>
    <details><summary>Can I have a magnetic closure on a book-style box?</summary><p>Yes. A magnetic closure and a book-style structure can coexist. Confirm the magnet position and pull force on a physical sample.</p></details>
    <details><summary>How long does a sample take?</summary><p>Sample turnaround is project-specific. Confirm the sample fee, courier cost and lead time in writing before you approve artwork.</p></details>
    <details><summary>What is the difference between inside and outside dimensions?</summary><p>Inside net dimensions describe the space the shoe sits in. Finished outside dimensions include the board and wrap. Quote both, because a box that fits the shoe may not fit the shelf or the carton.</p></details>
    <details><summary>Do these manufacturers ship worldwide?</summary><p>Most of the Chinese factories on this list state export experience, and several publish export destinations. Confirm Incoterms and the destination port or door in your quotation.</p></details>
    <details><summary>Which supplier is cheapest?</summary><p>No single answer. Published ladders show large gaps between volume tiers, so the cheapest supplier depends on your quantity, structure and finish. Model at least two quantity tiers before deciding.</p></details>
    <details><summary>Are the rankings in this article paid placements?</summary><p>No. The order is a buyer's shortlist based on publicly available information reviewed in December 2026. RigidLuxe and Pakoro are the two China-based specialists this site compares, which is why they lead the list.</p></details>
    <details><summary>What should I send for a first quotation?</summary><p>Shoe size, box inside and outside dimensions, structure preference, quantity per size, artwork status, finish direction and destination country. That is enough for a supplier to respond with a realistic MOQ path and sample brief.</p></details>
  </div>
</section>

<section class="section white">
  <div class="wrap article-column">
    {cta_band("Ready to compare quotes?", "Share your specification with RigidLuxe and we will confirm the structure, MOQ path and sample plan.")}
    <h2>Sources</h2>
    <ul class="source-list">
      <li>RigidLuxe — rigidluxe.com (accessed December 2026)</li>
      <li>Pakoro — pakoro.com (accessed December 2026)</li>
      <li>Dongguan Jinying Packaging — gpspacking.com (accessed December 2026)</li>
      <li>Linglongrui — fancypackagingboxes.com (accessed December 2026)</li>
      <li>Oneway Printing — printpackagingboxes.com (accessed December 2026)</li>
      <li>Liyang Paper — liyangprinting.com (accessed December 2026)</li>
      <li>Shanghai Unison — paperbagchina.en.made-in-china.com (accessed December 2026)</li>
      <li>Guangzhou Xinyi — gzxinyiprint.com (accessed December 2026)</li>
      <li>Smurfit Westrock — smurfitkappa.com, clothing and apparel sector page (accessed December 2026)</li>
      <li>Packaging Corporation of America — packagingcorp.com (accessed December 2026)</li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">Keep reading</p><h2>Related guides</h2></div><p>Planning notes that pair with this shortlist.</p></div>
    <div class="card-grid">
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Rigid Box MOQ</h3><p>How minimum order quantities are set per structure and per size.</p><a class="link" href="rigid-box-moq.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Two-Piece Rigid Boxes</h3><p>Lid and base construction, board and wrap choices.</p><a class="link" href="two-piece-rigid-boxes.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Drawer Rigid Boxes</h3><p>Sliding tray boxes for premium shoe and apparel packs.</p><a class="link" href="drawer-rigid-boxes.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Book-Style Rigid Boxes</h3><p>Magnetic closure and book-style structures explained.</p><a class="link" href="book-style-rigid-boxes.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Collapsible Rigid Boxes</h3><p>Flat-packed rigid boxes and freight savings.</p><a class="link" href="collapsible-rigid-boxes.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Importing Rigid Boxes</h3><p>Documents, duty and shipping basics for first-time importers.</p><a class="link" href="importing-rigid-boxes.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Custom Box Samples</h3><p>What a sample proves and what it does not.</p><a class="link" href="custom-box-samples.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Fashion &amp; Apparel Packaging</h3><p>Shoe and apparel packaging by structure and finish.</p><a class="link" href="fashion-apparel-packaging.html">Read guide</a></div></article>
    </div>
  </div>
</section>
'''

    faq_items = [
        ("What is the MOQ for a custom rigid shoe box?", "RigidLuxe works from 5,000 units per structure per size. Other manufacturers in this list quote from 100 sets to 1,000 units, but the lower the MOQ, the higher the unit price usually is."),
        ("Can two sizes be combined to reach the MOQ?", "Not at RigidLuxe. Two sizes at 2,500 units each cannot be combined to reach the 5,000-unit minimum, because each size needs its own setup."),
        ("Is a shoe box the same as a shipping carton?", "No. A gift shoe box is not a tested outer carton. If the box must survive parcel shipping, request a transit-test report for the outer packaging separately."),
        ("What board is used for rigid shoe boxes?", "Rigid boxes use greyboard wrapped in printed paper. Ask for the greyboard thickness in mm and the wrap paper weight in gsm as two separate figures, because grammage does not convert directly to thickness."),
        ("Can I have a magnetic closure on a book-style box?", "Yes. A magnetic closure and a book-style structure can coexist. Confirm the magnet position and pull force on a physical sample."),
        ("How long does a sample take?", "Sample turnaround is project-specific. Confirm the sample fee, courier cost and lead time in writing before you approve artwork."),
        ("What is the difference between inside and outside dimensions?", "Inside net dimensions describe the space the shoe sits in. Finished outside dimensions include the board and wrap. Quote both, because a box that fits the shoe may not fit the shelf or the carton."),
        ("Do these manufacturers ship worldwide?", "Most of the Chinese factories on this list state export experience, and several publish export destinations. Confirm Incoterms and the destination port or door in your quotation."),
        ("Which supplier is cheapest?", "No single answer. Published ladders show large gaps between volume tiers, so the cheapest supplier depends on your quantity, structure and finish. Model at least two quantity tiers before deciding."),
        ("Are the rankings in this article paid placements?", "No. The order is a buyer's shortlist based on publicly available information reviewed in December 2026. RigidLuxe and Pakoro are the two China-based specialists this site compares, which is why they lead the list."),
        ("What should I send for a first quotation?", "Shoe size, box inside and outside dimensions, structure preference, quantity per size, artwork status, finish direction and destination country. That is enough for a supplier to respond with a realistic MOQ path and sample brief."),
    ]

    schema_article = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": "Top 10 Shoe Box Manufacturers: A Buyer's Shortlist",
        "description": "A buyer's shortlist of global and Chinese shoe box manufacturers, plus what to ask before you place an order.",
        "datePublished": "2026-12-23",
        "dateModified": "2026-12-23",
        "author": {"@type": "Organization", "name": "RigidLuxe"},
        "publisher": {"@type": "Organization", "name": "RigidLuxe"},
        "mainEntityOfPage": {"@type": "WebPage", "@id": f"{DOMAIN}/top-10-shoe-box-manufacturers.html"},
    }
    schema_breadcrumb = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{DOMAIN}/"},
            {"@type": "ListItem", "position": 2, "name": "Journal", "item": f"{DOMAIN}/blog.html"},
            {"@type": "ListItem", "position": 3, "name": "Top 10 Shoe Box Manufacturers", "item": f"{DOMAIN}/top-10-shoe-box-manufacturers.html"},
        ],
    }
    schema_faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faq_items
        ],
    }
    extra_head = (
        f'  <script type="application/ld+json">{json.dumps(schema_article, ensure_ascii=False)}</script>\n'
        f'  <script type="application/ld+json">{json.dumps(schema_breadcrumb, ensure_ascii=False)}</script>\n'
        f'  <script type="application/ld+json">{json.dumps(schema_faq, ensure_ascii=False)}</script>\n'
    )
    related_blog = [
        ("what-are-rigid-boxes.html", "What Is a Rigid Box?"),
        ("rigid-box-dfm-rfq.html", "How to Prepare a Rigid Box RFQ"),
        ("sampling-and-production-approval.html", "From Sample to Production: Approval Checklist"),
    ]
    # Hero stays full-width; the rest of the article sits in a two-column layout with sidebar.
    hero = page_grid_hero("Top 10 Shoe Box Manufacturers", "Top 10 Shoe Box Manufacturers: A Buyer's Shortlist", "A buyer's shortlist of global and Chinese shoe box manufacturers, plus what to ask before you place an order.", "Top 10 Shoe Box Manufacturers", "assets/images/article-shoe-box-two-piece.webp", "AI-generated illustration of a navy two-piece rigid shoe box with a white sneaker", ["Rigid shoe boxes", "Folding cartons", "MOQ and sampling notes"], "AI-generated illustrative rendering, not a customer project. Actual board, wrap, colour and finish are confirmed on a physical sample.")
    article_body = article_layout_html(body.split('</section>', 1)[1] if '</section>' in body else body, related_blog)
    full_body = hero + article_body
    return page_shell(
        "Top 10 Shoe Box Manufacturers | RigidLuxe Packaging",
        "A buyer's shortlist of global and Chinese shoe box manufacturers, plus what to ask before you place an order. MOQ, structure and sourcing checklist included.",
        "top-10-shoe-box-manufacturers.html",
        full_body,
        og_type="article",
        og_image="assets/images/article-shoe-box-two-piece.webp",
        extra_head=extra_head,
    )


def dry_fruit_box_manufacturers_article_html():
    """Top 10 Dry Fruit Box Manufacturers buyer shortlist article (long-form landing page)."""
    ai_note = "AI-generated illustrative rendering, not a customer project. Actual board, wrap, colour and finish are confirmed on a physical sample."

    def ai_img(src, alt, caption):
        return (f'<figure class="article-figure"><img src="{src}" alt="{html.escape(alt, quote=True)}" '
                f'width="1200" height="800" loading="lazy">'
                f'<figcaption>{html.escape(caption)} <span class="ai-flag">AI-generated illustration</span></figcaption></figure>')

    def vendor(rank, name, url, domain_label, region, facts, why, best_for, verify):
        fact_items = ''.join(f'<li>{f}</li>' for f in facts)
        return f'''<article class="vendor-card" id="vendor-{rank}">
  <div class="vendor-rank"><span>0{rank}</span></div>
  <div class="vendor-body">
    <div class="vendor-head"><h3>{html.escape(name)}</h3><a class="vendor-site" href="{url}" target="_blank" rel="noopener nofollow">{html.escape(domain_label)}</a></div>
    <p class="vendor-meta">{html.escape(region)}</p>
    <ul class="vendor-facts">{fact_items}</ul>
    <p class="vendor-why">{why}</p>
    <p class="vendor-best"><strong>Best fit for:</strong> {html.escape(best_for)}</p>
    <p class="vendor-verify"><strong>Verify before ordering:</strong> {html.escape(verify)}</p>
  </div>
</article>'''

    body = f'''
{page_grid_hero("Top 10 Dry Fruit Box Manufacturers", "Top 10 Dry Fruit Box Manufacturers: A Buyer's Shortlist", "A buyer's shortlist of global and Chinese dry fruit box manufacturers, plus what to ask before you place an order.", "Top 10 Dry Fruit Box Manufacturers", "assets/images/article-dry-fruit-window-box.webp", "AI-generated illustration of a kraft rigid dry fruit gift box with a clear window and mixed nuts", ["Rigid gift boxes", "Compartment inserts", "MOQ and sampling notes"], "AI-generated illustrative rendering, not a customer project. Actual board, wrap, colour and finish are confirmed on a physical sample.")}

<section class="section white">
  <div class="wrap article-column">
    <p class="eyebrow">Direct answer</p>
    <p class="direct-answer">For a custom rigid dry fruit box, start with RigidLuxe for OEM/ODM work from 5,000 units per size, then compare Pakoro and the specialist factories below on MOQ, compartment inserts, food-safe materials and export documentation. This shortlist covers ten manufacturers you can quote against, plus the questions that decide which one fits a dry fruit, nut or date gift program.</p>

    <div class="takeaways">
      <h2>Key takeaways</h2>
      <ul>
        <li>Dry fruit gift boxes are usually rigid two-piece, drawer, book-style or collapsible boxes with a compartment insert. The insert and the food-contact surface drive cost and safety more than the printing does.</li>
        <li>RigidLuxe works from 5,000 units per structure per size; two sizes at 2,500 each cannot be combined to reach that minimum.</li>
        <li>Chinese factories in this list quote MOQs from 500 units, while the Indian dry fruit box makers are built around much smaller festive and wedding orders.</li>
        <li>Ask every supplier for board thickness in mm or gsm, wrap paper weight separately, and the exact inside and outside box dimensions.</li>
        <li>A dry fruit gift box is not a shipping carton, and a decorative box is not automatically food-safe. Request both a food-contact statement and a separate transit-test report.</li>
        <li>Prices, sample fees and lead times in this article are project-specific and must be confirmed in writing.</li>
      </ul>
    </div>

    <nav class="article-toc" aria-label="Table of contents">
      <h2>In this article</h2>
      <ol>
        <li><a href="#how-ranked">How this shortlist is organized</a></li>
        <li><a href="#shortlist">The top 10 dry fruit box manufacturers</a></li>
        <li><a href="#compare">Side-by-side comparison</a></li>
        <li><a href="#cost">What a dry fruit box order costs</a></li>
        <li><a href="#checklist">Buyer checklist before you order</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
      </ol>
    </nav>
  </div>
</section>

<section class="section" id="how-ranked">
  <div class="wrap article-column">
    <p class="eyebrow">Method</p>
    <h2>How this shortlist is organized</h2>
    <p>This is a buyer's shortlist, not a laboratory ranking. Each manufacturer was reviewed on four dimensions that change what a first order actually feels like:</p>
    <ul class="check-list">
      <li><strong>Structure and insert range.</strong> Whether the factory makes rigid two-piece, drawer, book-style and collapsible boxes with compartment inserts, or only folding cartons.</li>
      <li><strong>MOQ and sampling.</strong> The stated minimum order quantity and whether a physical sample is offered before production.</li>
      <li><strong>Capacity and equipment.</strong> Press type, finishing lines and plant size, taken from the supplier's own published pages.</li>
      <li><strong>Food-packaging transparency.</strong> Whether the supplier publishes food-contact material statements, certifications or export documents a first-time importer can verify.</li>
    </ul>
    <p class="ai-note">{ai_note}</p>
    <div class="notice-box">Rankings reflect publicly available information reviewed in December 2026 and are not an endorsement or a guarantee of quality. Confirm every figure directly with the supplier before you place an order.</div>
  </div>
</section>

<section class="section white" id="shortlist">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">The shortlist</p><h2>Top 10 dry fruit box manufacturers</h2></div><p>RigidLuxe and Pakoro are listed first as the two China-based rigid box specialists this site compares. The remaining eight are footnoted with the specific pages that were checked.</p></div>

    {vendor(1, "RigidLuxe", "https://rigidluxe.com/", "rigidluxe.com", "Shenzhen, Guangdong, China - rigid box OEM/ODM",
            ["OEM and ODM rigid box manufacturer focused on two-piece, drawer, book-style and collapsible structures",
             "MOQ from 5,000 units per structure per size; two sizes at 2,500 units each cannot be combined",
             "Board, wrap paper, print, foil, emboss, lamination and compartment insert specified as one system",
             "Export documentation and sample briefs handled through the quote process"],
            "RigidLuxe is positioned first because the site documents structure-by-structure planning, a published MOQ rule and a sample-first workflow. That makes it the easiest starting point when you need a rigid dry fruit gift box rather than a folding carton.",
            "Custom rigid dry fruit boxes, drawer and book-style gift packs, and projects that need a sample before a production run.",
            "Board thickness in mm or gsm, wrap paper weight, box inside and outside dimensions, food-contact statement, sample fee and lead time.")}

    {vendor(2, "Pakoro", "https://pakoro.com/", "pakoro.com", "China - custom packaging and sourcing",
            ["Custom packaging supplier covering rigid boxes and related print finishing",
             "Positioned as a sourcing and custom-packaging partner for export buyers",
             "Product, structure and material pages published on the supplier site"],
            "Pakoro is listed second as the companion China sourcing option to RigidLuxe. Buyers who want a second quote on the same brief, or a supplier that handles a broader packaging basket, can send the same specification.",
            "Second-source quotes and buyers who want one supplier across several packaging components.",
            "MOQ per structure and size, whether rigid boxes are made in-house or subcontracted, sample turnaround and Incoterms.")}

    {vendor(3, "QunxingCraft", "https://www.qunxingcraft.com/", "qunxingcraft.com", "Shantou, China - custom rigid boxes since 1990",
            ["Shaped rigid boxes for chocolate, cosmetics and gift brands; states a founding date of 1990",
             "Published MOQ of 500 units, a 36-hour quote and a 7-day sample",
             "FSC, SA8000 and SEDEX audited; inner trays include paper card, EPE, EVA and dry-pressed pulp"],
            "QunxingCraft publishes audited labour and material credentials alongside a low MOQ, which is useful when a dry fruit brand sells into retailers that ask for factory audits.",
            "Brands that need audited factory credentials and a shaped rigid box for a festive dry fruit pack.",
            "Which box structure and inner tray are quoted, the MOQ for a compartment insert, and the exact board and wrap specification.")}

    {vendor(4, "TOPACK", "https://www.chinatopack.com/", "chinatopack.com", "Yiwu, China - rigid box manufacturer",
            ["Established 2002 in Yiwu with a 5,000 sqm factory",
             "States daily capacity of 100,000 sets and exports to 93 countries",
             "Heidelberg, Komori and Roland offset presses plus automated rigid box lines",
             "Product range includes rigid boxes, kraft gift boxes, jewelry and cosmetic boxes"],
            "TOPACK is the high-volume option on this list. Its published daily capacity and press list suit a large seasonal program where the same box ships in volume to several markets.",
            "Large seasonal runs and buyers who need a big rigid box capacity with offset print quality.",
            "MOQ per structure, whether a food-contact statement is provided, and how capacity is allocated in peak season.")}

    {vendor(5, "AopaBox", "https://aopabox.com/", "aopabox.com", "Huzhou, China - rigid and folding box factory",
            ["Exporting since 2007 from a 5,500 sqm Huzhou factory; states roughly 500 B2B clients in Europe and North America",
             "MOQ of 500 units, free 24h CAD dielines and AQL 2.5 / 4.0 inspection",
             "Flat-pack magnetic and triangle folding boxes ship flat to cut freight volume by up to 75%",
             "In-house CNC velvet-flocked EVA and molded pulp inserts"],
            "AopaBox is the strongest fit when freight cost matters, because its collapsible and flat-pack structures cut the volume of a dry fruit gift box shipment without moving the factory.",
            "Buyers who want a flat-pack or collapsible dry fruit box and a documented AQL inspection standard.",
            "Which structure is quoted, the real assembled size, and whether FSC board and food-contact papers are available for this order.")}

    {vendor(6, "Chengyi Packaging", "https://chengyipackagingbox.com/", "chengyipackagingbox.com", "Dongguan, China - rigid box and food box factory",
            ["States 400+ staff, a 20,000 sqm plant, 9 automated lines and 50 million units per year",
             "MOQ of 500-1,000 units for offset-printed custom boxes and zero-MOQ sampling",
             "Lists ISO 9001, ISO 14001, FSC, BSCI, CE and RoHS; Heidelberg presses and 40+ machines",
             "Product range includes food boxes, cake boxes and compartment bakery gift boxes"],
            "Chengyi is the broadest food-box range on this list, with dedicated food and bakery gift box pages alongside its rigid box lines. That helps when one dry fruit program needs both a gift box and a retail carton.",
            "Food and dry fruit programs that need rigid boxes, compartment gift boxes and folding cartons from one factory.",
            "Which certifications apply to the specific board and adhesive, the MOQ for a compartment insert, and lead time at peak season.")}

    {vendor(7, "Packaging Man", "https://www.packaging-man.com/", "packaging-man.com", "China - custom packaging manufacturer since 2014",
            ["Founded 2014, 8,000 sqm own factory, 30+ countries served and 1,000+ brands",
             "Minimum of 1,000 units for custom orders; 24-hour inquiry response",
             "Gourmet food and confectionery is a named industry page, with rigid gift boxes and box inserts",
             "FSC-certified paper, recycled board, paper inserts and soy ink options"],
            "Packaging Man is the clearest fit for a gourmet or dry fruit brand that wants sustainable material options and a single supplier for boxes, inserts and labels.",
            "Gourmet food and dry fruit brands that want FSC paper and paper-based inserts instead of foam.",
            "The exact insert material and food-contact status, the MOQ for rigid boxes specifically, and the door-to-door cost.")}

    {vendor(8, "HengTai Packaging", "https://www.hengtaipacking.com/", "hengtaipacking.com", "China - rigid gift box OEM/ODM",
            ["Custom rigid gift box manufacturer serving cosmetics, health food, wine and retail brands",
             "Product range covers luxury rigid gift boxes, paper tubes, wooden and bamboo boxes and folding cartons",
             "Offers OEM and ODM with custom size, logo and printing"],
            "HengTai is listed for buyers who want a rigid box plus a tube or wooden presentation option in one quote, which is common for premium dry fruit and nut gift sets.",
            "Premium dry fruit gift sets that combine a rigid box with a tube or wooden element.",
            "The MOQ per structure, whether the factory is the manufacturer or a trading company, and the food-contact paperwork for each material.")}

    {vendor(9, "Sant Gift Boxes", "https://www.santpackagingboxes.com/", "santpackagingboxes.com", "New Delhi, India - gift and dry fruit boxes since 2000",
            ["Gift box, jewelry box and dry fruit box manufacturer established in 2000",
             "Publishes dry fruit box prices from about Rs 35 to Rs 75 and a range of festive and section-box designs",
             "States a team of up to 10 people and an IEC export code"],
            "Sant Gift Boxes is the clearest example of an Indian festive dry fruit box specialist, with published section-box designs and prices. It is the right comparison when the target market is India.",
            "Small festive, wedding and Diwali dry fruit box orders for the Indian market.",
            "MOQ, lead time, whether boxes are sold empty or filled, and whether export packing is offered for overseas orders.")}

    {vendor(10, "Kohinoor Packers", "https://www.kohinoorpackers.com/", "kohinoorpackers.com", "New Delhi, India - sweet and dry fruit box manufacturer",
            ["Lists dry fruit boxes, sweet boxes, MDF boxes and wooden boxes; GST registration dated 2017",
             "States 51-100 employees and an IEC export code",
             "Publishes dry fruit box prices from about Rs 45 to Rs 250 depending on material and compartments"],
            "Kohinoor Packers rounds out the India comparison with MDF and wooden dry fruit boxes, which is a different material path from the paper-based rigid boxes in the rest of this list.",
            "Indian-market dry fruit boxes in cardboard, MDF and wood, and buyers who want a local supplier.",
            "MOQ, whether prices include printing, who the legal entity is, and export experience for non-Indian orders.")}

    {ai_img("assets/images/article-dry-fruit-compartment-insert.webp",
            "AI-generated illustration of a dark green rigid dry fruit box with a moulded pulp compartment insert",
            "The insert decides how the nuts sit, how much the box weighs and how the unit cost lands. A compartment insert must be quoted with the box, not added after the price is agreed.")}
  </div>
</section>

<section class="section" id="compare">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">Comparison</p><h2>Side-by-side comparison</h2></div><p>Figures below are as published by each supplier in December 2026. Where a supplier states two different values, both are shown.</p></div>
    <div class="table-scroll">
      <table class="capability-table article-table">
        <thead><tr><th>#</th><th>Manufacturer</th><th>Base</th><th>Stated MOQ</th><th>Main strength</th></tr></thead>
        <tbody>
          <tr><td>1</td><td><a href="#vendor-1">RigidLuxe</a></td><td>China</td><td>5,000 per structure per size</td><td>Rigid box OEM/ODM, sample-first workflow</td></tr>
          <tr><td>2</td><td><a href="#vendor-2">Pakoro</a></td><td>China</td><td>Confirm per structure</td><td>Companion sourcing and custom packaging</td></tr>
          <tr><td>3</td><td><a href="#vendor-3">QunxingCraft</a></td><td>China</td><td>500</td><td>Audited factory, shaped rigid boxes, low MOQ</td></tr>
          <tr><td>4</td><td><a href="#vendor-4">TOPACK</a></td><td>China</td><td>Confirm per structure</td><td>High volume, 93 export countries</td></tr>
          <tr><td>5</td><td><a href="#vendor-5">AopaBox</a></td><td>China</td><td>500</td><td>Flat-pack and collapsible freight savings</td></tr>
          <tr><td>6</td><td><a href="#vendor-6">Chengyi Packaging</a></td><td>China</td><td>500-1,000</td><td>Broad food-box range, several certifications</td></tr>
          <tr><td>7</td><td><a href="#vendor-7">Packaging Man</a></td><td>China</td><td>1,000</td><td>Gourmet food page, sustainable materials</td></tr>
          <tr><td>8</td><td><a href="#vendor-8">HengTai Packaging</a></td><td>China</td><td>Confirm per structure</td><td>Rigid box plus tube and wooden options</td></tr>
          <tr><td>9</td><td><a href="#vendor-9">Sant Gift Boxes</a></td><td>India</td><td>Confirm per structure</td><td>Festive dry fruit box specialist</td></tr>
          <tr><td>10</td><td><a href="#vendor-10">Kohinoor Packers</a></td><td>India</td><td>Confirm per structure</td><td>Cardboard, MDF and wooden dry fruit boxes</td></tr>
        </tbody>
      </table>
    </div>
    <p class="table-note">MOQ is the manufacturer's own published figure and is not normalized. A 500-unit MOQ at one factory and a 5,000-unit MOQ at another are not comparable prices per unit.</p>
  </div>
</section>

<section class="section white" id="cost">
  <div class="wrap article-column">
    <p class="eyebrow">Worked example</p>
    <h2>What a dry fruit box order costs</h2>
    <p>A dry fruit gift box has three cost drivers that move independently: the box structure, the compartment insert and the surface finish. Using a simple model, a rigid two-piece box with a moulded pulp insert is quoted per unit, and the insert and finishing are priced separately.</p>
    <div class="calc-example">
      <p><strong>Illustrative calculation:</strong> 5,000 units at a US$1.20 landed unit price = <strong>US$6,000</strong> in goods cost before freight and duty.</p>
      <p>At a 500-unit trial the same box may be quoted at US$3.00 or more per unit, because the setup, die and insert tooling spread over far fewer pieces.</p>
      <p>The gap is volume terms, not a better box. For a first dry fruit program, model two quantity tiers and confirm that the insert and food-contact papers are included at both.</p>
    </div>
    <p class="ai-note">Prices above are illustrative modelling figures, not a supplier quotation. They exclude freight, duty, insert tooling and finishing unless the supplier states otherwise. Real prices are project-specific and confirmed in writing.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {cta_band("Need a dry fruit box quote?", "Send the fruit mix weight, box structure, insert direction, quantity per size and destination. We can confirm the MOQ path and sample brief in the first reply.")}
  </div>
</section>

<section class="section white" id="checklist">
  <div class="wrap article-column">
    <p class="eyebrow">Before you order</p>
    <h2>Buyer checklist before you order</h2>
    <ol class="check-list">
      <li>State the fruit mix weight and the box's <strong>inside net dimensions</strong> separately from its <strong>finished outside dimensions</strong>.</li>
      <li>Specify board thickness in mm or gsm, and wrap paper weight as a separate figure. Grammage does not convert directly to thickness.</li>
      <li>Confirm the structure: two-piece, drawer, book-style or collapsible. A magnetic closure and a book-style box can coexist.</li>
      <li>Ask for the MOQ per structure and per size, not one blended number.</li>
      <li>Request a food-contact statement for the board, wrap, adhesive and insert. A decorative box is not automatically food-safe.</li>
      <li>Request a physical sample and confirm the sample fee, courier cost and whether it is credited against production.</li>
      <li>Decide whether the gift box is the shipping carton. If not, request a separate transit-test report for the outer pack.</li>
      <li>Get the export documents list in writing: invoice, packing list, certificate of origin and any test report.</li>
    </ol>
    {ai_img("assets/images/article-dry-fruit-drawer-collapsible.webp",
            "AI-generated illustration of a closed drawer-style dry fruit box and an open flat-pack box with a divider insert",
            "Drawer and collapsible structures suit dry fruit gift sets, but they change packing volume and assembly. Confirm who assembles the box and how it is shipped.")}
  </div>
</section>

<section class="section" id="faq">
  <div class="wrap article-column">
    <p class="eyebrow">FAQ</p>
    <h2>Frequently asked questions</h2>
    <details open><summary>What is the MOQ for a custom rigid dry fruit box?</summary><p>RigidLuxe works from 5,000 units per structure per size. Other manufacturers in this list quote from 500 units up, and the Indian dry fruit box makers are built around much smaller festive orders.</p></details>
    <details><summary>Can two sizes be combined to reach the MOQ?</summary><p>Not at RigidLuxe. Two sizes at 2,500 units each cannot be combined to reach the 5,000-unit minimum, because each size needs its own setup.</p></details>
    <details><summary>Is a dry fruit gift box the same as a shipping carton?</summary><p>No. A gift box is not a tested outer carton. If the box must survive parcel shipping, request a transit-test report for the outer packaging separately.</p></details>
    <details><summary>What board is used for rigid dry fruit boxes?</summary><p>Rigid boxes use greyboard wrapped in printed paper. Ask for the greyboard thickness in mm and the wrap paper weight in gsm as two separate figures, because grammage does not convert directly to thickness.</p></details>
    <details><summary>Is a decorative dry fruit box food-safe?</summary><p>Not automatically. Ask for a food-contact statement covering the board, wrap, adhesive and insert. For an unwrapped fruit mix, the insert material matters as much as the box.</p></details>
    <details><summary>Can I have a magnetic closure on a book-style dry fruit box?</summary><p>Yes. A magnetic closure and a book-style structure can coexist. Confirm the magnet position and pull force on a physical sample.</p></details>
    <details><summary>How long does a sample take?</summary><p>Sample turnaround is project-specific. Confirm the sample fee, courier cost and lead time in writing before you approve artwork.</p></details>
    <details><summary>What is the difference between inside and outside dimensions?</summary><p>Inside net dimensions describe the space the fruit mix sits in. Finished outside dimensions include the board and wrap. Quote both, because a box that fits the mix may not fit the shelf or the carton.</p></details>
    <details><summary>Which insert is best for a dry fruit box?</summary><p>Moulded pulp, paperboard and EVA are common. Paper-based inserts are easier to recycle; EVA is heavier and may need a food-contact statement. Confirm the insert material and its food-contact status before you approve a sample.</p></details>
    <details><summary>Do these manufacturers ship worldwide?</summary><p>Several Chinese factories on this list publish export experience and destination markets, and two Indian suppliers hold an export code. Confirm Incoterms and the destination port or door in your quotation.</p></details>
    <details><summary>What should I send for a first quotation?</summary><p>Fruit mix weight, box inside and outside dimensions, structure preference, insert direction, quantity per size, artwork status, finish direction and destination country. That is enough for a supplier to respond with a realistic MOQ path and sample brief.</p></details>
  </div>
</section>

<section class="section white">
  <div class="wrap article-column">
    {cta_band("Ready to compare quotes?", "Share your specification with RigidLuxe and we will confirm the structure, MOQ path and sample plan.")}
    <h2>Sources</h2>
    <ul class="source-list">
      <li>RigidLuxe - rigidluxe.com (accessed December 2026)</li>
      <li>Pakoro - pakoro.com (accessed December 2026)</li>
      <li>QunxingCraft - qunxingcraft.com (accessed December 2026)</li>
      <li>TOPACK - chinatopack.com (accessed December 2026)</li>
      <li>AopaBox - aopabox.com (accessed December 2026)</li>
      <li>Chengyi Packaging - chengyipackagingbox.com (accessed December 2026)</li>
      <li>Packaging Man - packaging-man.com (accessed December 2026)</li>
      <li>HengTai Packaging - hengtaipacking.com (accessed December 2026)</li>
      <li>Sant Gift Boxes - santpackagingboxes.com (accessed December 2026)</li>
      <li>Kohinoor Packers - kohinoorpackers.com (accessed December 2026)</li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">Keep reading</p><h2>Related guides</h2></div><p>Planning notes that pair with this shortlist.</p></div>
    <div class="card-grid">
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Rigid Box MOQ</h3><p>How minimum order quantities are set per structure and per size.</p><a class="link" href="rigid-box-moq.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Two-Piece Rigid Boxes</h3><p>Lid and base construction, board and wrap choices.</p><a class="link" href="two-piece-rigid-boxes.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Drawer Rigid Boxes</h3><p>Sliding tray boxes for premium gifts and food sets.</p><a class="link" href="drawer-rigid-boxes.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Book-Style Rigid Boxes</h3><p>Magnetic closure and book-style structures explained.</p><a class="link" href="book-style-rigid-boxes.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Collapsible Rigid Boxes</h3><p>Flat-packed rigid boxes and freight savings.</p><a class="link" href="collapsible-rigid-boxes.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Foam vs Paper Inserts</h3><p>How insert material affects cost, weight and recycling.</p><a class="link" href="foam-versus-paper-inserts.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Custom Box Samples</h3><p>What a sample proves and what it does not.</p><a class="link" href="custom-box-samples.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Luxury Gift Packaging</h3><p>Premium gift box structures, inserts and finishes.</p><a class="link" href="luxury-gift-packaging.html">Read guide</a></div></article>
    </div>
  </div>
</section>
'''

    faq_items = [
        ("What is the MOQ for a custom rigid dry fruit box?", "RigidLuxe works from 5,000 units per structure per size. Other manufacturers in this list quote from 500 units up, and the Indian dry fruit box makers are built around much smaller festive orders."),
        ("Can two sizes be combined to reach the MOQ?", "Not at RigidLuxe. Two sizes at 2,500 units each cannot be combined to reach the 5,000-unit minimum, because each size needs its own setup."),
        ("Is a dry fruit gift box the same as a shipping carton?", "No. A gift box is not a tested outer carton. If the box must survive parcel shipping, request a transit-test report for the outer packaging separately."),
        ("What board is used for rigid dry fruit boxes?", "Rigid boxes use greyboard wrapped in printed paper. Ask for the greyboard thickness in mm and the wrap paper weight in gsm as two separate figures, because grammage does not convert directly to thickness."),
        ("Is a decorative dry fruit box food-safe?", "Not automatically. Ask for a food-contact statement covering the board, wrap, adhesive and insert. For an unwrapped fruit mix, the insert material matters as much as the box."),
        ("Can I have a magnetic closure on a book-style dry fruit box?", "Yes. A magnetic closure and a book-style structure can coexist. Confirm the magnet position and pull force on a physical sample."),
        ("How long does a sample take?", "Sample turnaround is project-specific. Confirm the sample fee, courier cost and lead time in writing before you approve artwork."),
        ("What is the difference between inside and outside dimensions?", "Inside net dimensions describe the space the fruit mix sits in. Finished outside dimensions include the board and wrap. Quote both, because a box that fits the mix may not fit the shelf or the carton."),
        ("Which insert is best for a dry fruit box?", "Moulded pulp, paperboard and EVA are common. Paper-based inserts are easier to recycle; EVA is heavier and may need a food-contact statement. Confirm the insert material and its food-contact status before you approve a sample."),
        ("Do these manufacturers ship worldwide?", "Several Chinese factories on this list publish export experience and destination markets, and two Indian suppliers hold an export code. Confirm Incoterms and the destination port or door in your quotation."),
        ("What should I send for a first quotation?", "Fruit mix weight, box inside and outside dimensions, structure preference, insert direction, quantity per size, artwork status, finish direction and destination country. That is enough for a supplier to respond with a realistic MOQ path and sample brief."),
    ]

    schema_article = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": "Top 10 Dry Fruit Box Manufacturers: A Buyer's Shortlist",
        "description": "A buyer's shortlist of global and Chinese dry fruit box manufacturers, plus what to ask before you place an order.",
        "datePublished": "2026-12-23",
        "dateModified": "2026-12-23",
        "author": {"@type": "Organization", "name": "RigidLuxe"},
        "publisher": {"@type": "Organization", "name": "RigidLuxe"},
        "mainEntityOfPage": {"@type": "WebPage", "@id": f"{DOMAIN}/top-10-dry-fruit-box-manufacturers.html"},
    }
    schema_breadcrumb = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{DOMAIN}/"},
            {"@type": "ListItem", "position": 2, "name": "Journal", "item": f"{DOMAIN}/blog.html"},
            {"@type": "ListItem", "position": 3, "name": "Top 10 Dry Fruit Box Manufacturers", "item": f"{DOMAIN}/top-10-dry-fruit-box-manufacturers.html"},
        ],
    }
    schema_faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faq_items
        ],
    }
    extra_head = (
        f'  <script type="application/ld+json">{json.dumps(schema_article, ensure_ascii=False)}</script>\n'
        f'  <script type="application/ld+json">{json.dumps(schema_breadcrumb, ensure_ascii=False)}</script>\n'
        f'  <script type="application/ld+json">{json.dumps(schema_faq, ensure_ascii=False)}</script>\n'
    )
    related_blog = [
        ("what-are-rigid-boxes.html", "What Is a Rigid Box?"),
        ("rigid-box-dfm-rfq.html", "How to Prepare a Rigid Box RFQ"),
        ("sampling-and-production-approval.html", "From Sample to Production: Approval Checklist"),
    ]
    hero = page_grid_hero("Top 10 Dry Fruit Box Manufacturers", "Top 10 Dry Fruit Box Manufacturers: A Buyer's Shortlist", "A buyer's shortlist of global and Chinese dry fruit box manufacturers, plus what to ask before you place an order.", "Top 10 Dry Fruit Box Manufacturers", "assets/images/article-dry-fruit-window-box.webp", "AI-generated illustration of a kraft rigid dry fruit gift box with a clear window and mixed nuts", ["Rigid gift boxes", "Compartment inserts", "MOQ and sampling notes"], "AI-generated illustrative rendering, not a customer project. Actual board, wrap, colour and finish are confirmed on a physical sample.")
    article_body = article_layout_html(body.split('</section>', 1)[1] if '</section>' in body else body, related_blog)
    full_body = hero + article_body
    return page_shell(
        "Top 10 Dry Fruit Box Manufacturers | RigidLuxe Packaging",
        "A buyer's shortlist of global and Chinese dry fruit box manufacturers, plus what to ask before ordering. MOQ and insert checklist included.",
        "top-10-dry-fruit-box-manufacturers.html",
        full_body,
        og_type="article",
        og_image="assets/images/article-dry-fruit-window-box.webp",
        extra_head=extra_head,
    )


def wine_box_manufacturers_article_html():
    """Top 10 Wine Box Manufacturers buyer shortlist article (long-form landing page)."""
    ai_note = "AI-generated illustrative rendering, not a customer project. Actual board, wrap, colour and finish are confirmed on a physical sample."

    def ai_img(src, alt, caption):
        return (f'<figure class="article-figure"><img src="{src}" alt="{html.escape(alt, quote=True)}" '
                f'width="1200" height="800" loading="lazy">'
                f'<figcaption>{html.escape(caption)} <span class="ai-flag">AI-generated illustration</span></figcaption></figure>')

    def vendor(rank, name, url, domain_label, region, facts, why, best_for, verify):
        fact_items = ''.join(f'<li>{f}</li>' for f in facts)
        return f'''<article class="vendor-card" id="vendor-{rank}">
  <div class="vendor-rank"><span>0{rank}</span></div>
  <div class="vendor-body">
    <div class="vendor-head"><h3>{html.escape(name)}</h3><a class="vendor-site" href="{url}" target="_blank" rel="noopener nofollow">{html.escape(domain_label)}</a></div>
    <p class="vendor-meta">{html.escape(region)}</p>
    <ul class="vendor-facts">{fact_items}</ul>
    <p class="vendor-why">{why}</p>
    <p class="vendor-best"><strong>Best fit for:</strong> {html.escape(best_for)}</p>
    <p class="vendor-verify"><strong>Verify before ordering:</strong> {html.escape(verify)}</p>
  </div>
</article>'''

    body = f'''
{page_grid_hero("Top 10 Wine Box Manufacturers", "Top 10 Wine Box Manufacturers: A Buyer's Shortlist", "A buyer's shortlist of global and Chinese wine box manufacturers, plus what to ask before you place an order.", "Top 10 Wine Box Manufacturers", "assets/images/article-wine-hinged-velvet-box.webp", "AI-generated illustration of a hinged-lid rigid wine gift box with a velvet insert holding a single bottle", ["Rigid wine boxes", "Bottle inserts", "MOQ and sampling notes"], "AI-generated illustrative rendering, not a customer project. Actual board, wrap, colour and finish are confirmed on a physical sample.")}

<section class="section white">
  <div class="wrap article-column">
    <p class="eyebrow">Direct answer</p>
    <p class="direct-answer">For a custom rigid wine box, start with RigidLuxe for OEM/ODM work from 5,000 units per size, then compare Pakoro and the specialist factories below on structure, insert, MOQ and export documentation. This shortlist covers ten manufacturers you can quote against, plus the questions that decide which one fits a single-bottle, two-bottle or spirits gift program.</p>

    <div class="takeaways">
      <h2>Key takeaways</h2>
      <ul>
        <li>Wine boxes are usually rigid hinged-lid, book-style, two-piece or collapsible structures with a moulded pulp, EVA or velvet insert. The insert is what protects the bottle and drives unit price.</li>
        <li>RigidLuxe works from 5,000 units per structure per size; two sizes at 2,500 each cannot be combined to reach that minimum.</li>
        <li>Chinese factories in this list quote MOQs from 500 pieces. North American wooden box makers are better for small runs and local delivery.</li>
        <li>Ask every supplier for inside net dimensions and finished outside dimensions separately, plus the insert material and whether it is food-contact compatible.</li>
        <li>A wine gift box is not a shipping carton. If it must survive parcel transit, request a separate transit-test report for the outer pack.</li>
        <li>Prices, sample fees and lead times in this article are project-specific and must be confirmed in writing.</li>
      </ul>
    </div>

    <nav class="article-toc" aria-label="Table of contents">
      <h2>In this article</h2>
      <ol>
        <li><a href="#how-ranked">How this shortlist is organized</a></li>
        <li><a href="#shortlist">The top 10 wine box manufacturers</a></li>
        <li><a href="#compare">Side-by-side comparison</a></li>
        <li><a href="#cost">What a wine box order costs</a></li>
        <li><a href="#checklist">Buyer checklist before you order</a></li>
        <li><a href="#faq">Frequently asked questions</a></li>
      </ol>
    </nav>
  </div>
</section>

<section class="section" id="how-ranked">
  <div class="wrap article-column">
    <p class="eyebrow">Method</p>
    <h2>How this shortlist is organized</h2>
    <p>This is a buyer's shortlist, not a laboratory ranking. Each manufacturer was reviewed on four dimensions that change what a first order actually feels like:</p>
    <ul class="check-list">
      <li><strong>Structure and insert range.</strong> Whether the factory makes rigid hinged-lid, book-style, two-piece, drawer or collapsible boxes with bottle-specific inserts.</li>
      <li><strong>MOQ and sampling.</strong> The stated minimum order quantity and whether a physical sample is offered before production.</li>
      <li><strong>Capacity and equipment.</strong> Press type, finishing lines and plant size, taken from the supplier's own published pages.</li>
      <li><strong>Export transparency.</strong> Whether the supplier publishes material certifications, export documents and destination markets a first-time importer can verify.</li>
    </ul>
    <p class="ai-note">{ai_note}</p>
    <div class="notice-box">Rankings reflect publicly available information reviewed in December 2026 and are not an endorsement or a guarantee of quality. Confirm every figure directly with the supplier before you place an order.</div>
  </div>
</section>

<section class="section white" id="shortlist">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">The shortlist</p><h2>Top 10 wine box manufacturers</h2></div><p>RigidLuxe and Pakoro are listed first as the two China-based rigid box specialists this site compares. The remaining eight are footnoted with the specific pages that were checked.</p></div>

    {vendor(1, "RigidLuxe", "https://rigidluxe.com/", "rigidluxe.com", "Shenzhen, Guangdong, China - rigid box OEM/ODM",
            ["OEM and ODM rigid box manufacturer focused on two-piece, drawer, book-style and collapsible structures",
             "MOQ from 5,000 units per structure per size; two sizes at 2,500 units each cannot be combined",
             "Board, wrap paper, print, foil, emboss, lamination and insert specified as one system",
             "Export documentation and sample briefs handled through the quote process"],
            "RigidLuxe is positioned first because the site documents structure-by-structure planning, a published MOQ rule and a sample-first workflow. That makes it the easiest starting point when you need a rigid wine box rather than a standard shipping carton.",
            "Custom rigid wine boxes, hinged-lid and book-style gift packs, and projects that need a sample before a production run.",
            "Board thickness in mm or gsm, wrap paper weight, box inside and outside dimensions, insert material and sample fee and lead time.")}

    {vendor(2, "Pakoro", "https://pakoro.com/", "pakoro.com", "China - custom packaging and sourcing",
            ["Custom packaging supplier covering rigid boxes and related print finishing",
             "Positioned as a sourcing and custom-packaging partner for export buyers",
             "Product, structure and material pages published on the supplier site"],
            "Pakoro is listed second as the companion China sourcing option to RigidLuxe. Buyers who want a second quote on the same brief, or a supplier that handles a broader packaging basket, can send the same specification.",
            "Second-source quotes and buyers who want one supplier across several packaging components.",
            "MOQ per structure and size, whether rigid boxes are made in-house or subcontracted, sample turnaround and Incoterms.")}

    {vendor(3, "YDP / Shenzhen Yi Ding Peng Packaging", "http://wineboxfactory.com/", "wineboxfactory.com", "Shenzhen, China - wine box specialist since 2005",
            ["States more than 15 years of experience in custom wine box wholesale",
             "Focuses on whisky box, gin box, spirits box, champagne box and high-end gift box",
             "Founded in 2005 according to the supplier site"],
            "YDP is the most wine-specific factory on this list. A supplier that only talks about wine and spirits packaging is usually easier to brief than a general gift-box factory.",
            "Wine and spirits brands that want a supplier whose entire catalogue is built around bottles.",
            "MOQ per structure, insert types offered, whether the factory is the producer or a trading company, and export reference cases.")}

    {vendor(4, "Crepack (Guangzhou)", "https://www.luxury-giftboxes.com/", "luxury-giftboxes.com", "Guangzhou, China - wine bottle gift boxes",
            ["Established in 2004 according to the supplier site; more than 100 workers stated",
             "Published range includes foldable wine and champagne gift boxes, two-bottle wine boxes and book-shape wine boxes",
             "States flexible shipping terms including FOB, CIF, DDU and DDP"],
            "Crepack is a useful comparison when you want a single-source rigid wine box with a broad structure range and explicit shipping terms.",
            "Buyers who need several wine box structures from one Guangzhou factory and want shipping terms in writing.",
            "MOQ per box structure, insert material, sample lead time and which quoted Incoterms apply to your destination.")}

    {vendor(5, "TOP1 Packaging", "https://www.top1pack.com/", "top1pack.com", "China - custom luxury packaging OEM/ODM",
            ["Est. 2015 on the supplier site; 10,000 sqm facility, 8 lines and 2,000,000+ annual output stated",
             "Published wine and spirits packaging includes wooden, leather, plastic and cardboard options",
             "FSC and SA8000 certified; REACH and SGS testing referenced in case studies"],
            "TOP1 is listed for buyers who want a large facility with multiple material paths and a dedicated wine-box solution page.",
            "Large programs and buyers who may want wood, leather or cardboard wine boxes from one source.",
            "MOQ per material, whether wood/leather work is in-house or subcontracted, and the exact certification scope.")}

    {vendor(6, "AopaBox", "https://aopabox.com/", "aopabox.com", "Huzhou, China - direct rigid and folding box factory",
            ["Founded 2007; 5,500 sqm factory with 6 ZK-320 rigid box lines; 20M pcs annual capacity stated",
             "500 pcs custom MOQ; 100 pcs in-stock trial; flat-pack boxes ship fully assembled to cut freight volume",
             "AQL Major 2.5 / Minor 4.0 inspection; FSC-authorized paperboard; REACH/RoHS adhesives"],
            "AopaBox is the flat-pack option. For wine boxes that must ship overseas at low freight cost, a collapsible magnetic structure can cut container volume significantly.",
            "Wine clubs and subscription brands that need flat-packed gift boxes to cut landed freight cost.",
            "Whether the flat-pack structure suits a bottle insert, assembly time, and how the insert ships flat.")}

    {vendor(7, "Shingo Craftwork Giftware", "https://www.gift-box-china.com/", "gift-box-china.com", "China - leather and PU wine boxes",
            ["Custom gift box, watch box and wine box manufacturer; OEM and ODM offered",
             "In-house leather workshop; low MOQ wholesale packaging solutions stated",
             "Product range includes leather wine carriers and two-bottle leather wine gift boxes"],
            "Shingo is the right comparison when the program calls for a leather or PU wine carrier rather than a paperboard rigid box.",
            "Brands that want leather or faux-leather wine carriers, often for corporate gifting.",
            "MOQ, whether leather is genuine or PU, lining material, sample turnaround and Incoterms.")}

    {vendor(8, "Zemeijia Packaging", "https://www.zmjpackaging.com/", "zmjpackaging.com", "Qingdao, China - corrugated and cardboard wine packaging",
            ["Founded 2015; 6,000 sqm factory and 40 technicians stated",
             "MOQ from 500 to 3,000 pieces depending on product type and process complexity",
             "FSC-certified recyclable cardboard and food-grade paper options stated; close to Qingdao Port"],
            "Zemeijia is listed for buyers who want a corrugated or folding-carton wine pack rather than a set-up rigid box, especially for e-commerce outer packaging.",
            "Wine shippers and e-commerce wine sellers who need a tested outer carton or mailer.",
            "Whether the quoted box is a rigid set-up box or a folding carton, transit-test data and the food-contact statement scope.")}

    {vendor(9, "Foshan Green Sunny Box / Luxury Decorative Boxes", "https://www.luxurydecorativeboxes.com/", "luxurydecorativeboxes.com", "Foshan, China - high-end wooden and lacquer wine boxes",
            ["Factory area of 10,000 sqm stated; monthly capacity approximately 5,000-10,000 customized boxes",
             "Specialises in high-end wooden and lacquer boxes; wine and whisky boxes are a published category",
             "Certifications listed include REACH, ISO, FDA, FSC and EN 71-3"],
            "Green Sunny Box is the premium wood and lacquer path. It suits limited-edition spirits and wine gifts where a heavy lacquered box is part of the product experience.",
            "Premium spirits brands and limited-edition wine releases that need wooden or lacquered presentation boxes.",
            "MOQ, lacquer curing time, wood species, certification scope and whether the box is food-contact safe.")}

    {vendor(10, "Quintessential Canada / WineBox.ca", "https://winebox.ca/", "winebox.ca", "Ontario, Canada - wooden wine and gift boxes",
            ["Family-owned and operated for more than 30 years; Canada's largest manufacturer of wooden wine and gift boxes stated",
             "Specialises in traditional box-joint construction; products made in Ontario",
             "Sustainable forestry and FSC/SFI chain-of-custody sourcing referenced; Living Wage Employer certified"],
            "Quintessential Canada rounds out the list as the North American local option. It is the right comparison for buyers who need Canadian-made wooden wine boxes and fast local delivery.",
            "North American buyers who need small to medium runs of wooden wine boxes with local craftsmanship and sustainability credentials.",
            "Minimum order, custom sizing and laser engraving setup, lead time and whether US duty-free shipping applies to your order.")}

    {ai_img("assets/images/article-wine-two-bottle-pulp-insert.webp",
            "AI-generated illustration of a book-style rigid wine box with two bottles held by a moulded pulp insert",
            "The insert is the critical detail in a wine box. It must be quoted with the box, because a different insert changes both protection and cost.")}
  </div>
</section>

<section class="section" id="compare">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">Comparison</p><h2>Side-by-side comparison</h2></div><p>Figures below are as published by each supplier in December 2026. Where a supplier states two different values, both are shown.</p></div>
    <div class="table-scroll">
      <table class="capability-table article-table">
        <thead><tr><th>#</th><th>Manufacturer</th><th>Base</th><th>Stated MOQ</th><th>Main strength</th></tr></thead>
        <tbody>
          <tr><td>1</td><td><a href="#vendor-1">RigidLuxe</a></td><td>China</td><td>5,000 per structure per size</td><td>Rigid box OEM/ODM, sample-first workflow</td></tr>
          <tr><td>2</td><td><a href="#vendor-2">Pakoro</a></td><td>China</td><td>Confirm per structure</td><td>Companion sourcing and custom packaging</td></tr>
          <tr><td>3</td><td><a href="#vendor-3">YDP</a></td><td>China</td><td>Confirm per structure</td><td>Wine-box-only specialist since 2005</td></tr>
          <tr><td>4</td><td><a href="#vendor-4">Crepack</a></td><td>China</td><td>Confirm per structure</td><td>Guangzhou factory, broad wine box range</td></tr>
          <tr><td>5</td><td><a href="#vendor-5">TOP1 Packaging</a></td><td>China</td><td>Confirm per structure</td><td>Large facility, multiple material paths</td></tr>
          <tr><td>6</td><td><a href="#vendor-6">AopaBox</a></td><td>China</td><td>500</td><td>Flat-pack rigid boxes, freight savings</td></tr>
          <tr><td>7</td><td><a href="#vendor-7">Shingo Craftwork</a></td><td>China</td><td>Low MOQ stated</td><td>Leather and PU wine carriers</td></tr>
          <tr><td>8</td><td><a href="#vendor-8">Zemeijia</a></td><td>China</td><td>500-3,000</td><td>Corrugated and cardboard wine shippers</td></tr>
          <tr><td>9</td><td><a href="#vendor-9">Green Sunny Box</a></td><td>China</td><td>Confirm per structure</td><td>Wooden and lacquer premium boxes</td></tr>
          <tr><td>10</td><td><a href="#vendor-10">Quintessential Canada</a></td><td>Canada</td><td>Confirm per structure</td><td>Canadian-made wooden wine boxes</td></tr>
        </tbody>
      </table>
    </div>
    <p class="table-note">MOQ is the manufacturer's own published figure and is not normalized. A 500-unit MOQ at one factory and a 5,000-unit MOQ at another are not comparable prices per unit.</p>
  </div>
</section>

<section class="section white" id="cost">
  <div class="wrap article-column">
    <p class="eyebrow">Worked example</p>
    <h2>What a wine box order costs</h2>
    <p>A wine gift box has three cost drivers that move independently: the box structure, the bottle insert and the surface finish. Using a simple model, a rigid hinged-lid box with a velvet insert is quoted per unit, and the insert and finishing are priced separately.</p>
    <div class="calc-example">
      <p><strong>Illustrative calculation:</strong> 5,000 units at a US$2.40 landed unit price = <strong>US$12,000</strong> in goods cost before freight and duty.</p>
      <p>At a 500-unit trial the same box may be quoted at US$5.00 or more per unit, because the setup, die and insert tooling spread over far fewer pieces.</p>
      <p>The gap is volume terms, not a better box. For a first wine program, model two quantity tiers and confirm that the insert and shipping test data are included at both.</p>
    </div>
    <p class="ai-note">Prices above are illustrative modelling figures, not a supplier quotation. They exclude freight, duty, insert tooling and finishing unless the supplier states otherwise. Real prices are project-specific and confirmed in writing.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {cta_band("Need a wine box quote?", "Send the bottle dimensions, box structure, insert direction, quantity per size and destination. We can confirm the MOQ path and sample brief in the first reply.")}
  </div>
</section>

<section class="section white" id="checklist">
  <div class="wrap article-column">
    <p class="eyebrow">Before you order</p>
    <h2>Buyer checklist before you order</h2>
    <ol class="check-list">
      <li>Send the bottle's <strong>maximum diameter and total height</strong>, and state the box's inside net dimensions separately from its finished outside dimensions.</li>
      <li>Specify board thickness in mm or gsm, and wrap paper weight as a separate figure. Grammage does not convert directly to thickness.</li>
      <li>Confirm the structure: hinged-lid, book-style, two-piece, drawer or collapsible. A magnetic closure and a book-style box can coexist.</li>
      <li>Ask for the MOQ per structure and per size, not one blended number.</li>
      <li>Choose the insert: moulded pulp, paperboard, EVA or velvet. Confirm it is food-contact compatible if the bottle touches the insert.</li>
      <li>Request a physical sample and confirm the sample fee, courier cost and whether it is credited against production.</li>
      <li>Decide whether the gift box is the shipping carton. If not, request a separate transit-test report for the outer pack.</li>
      <li>Get the export documents list in writing: invoice, packing list, certificate of origin and any test report.</li>
    </ol>
    {ai_img("assets/images/article-wine-collapsible-flat-vs-assembled.webp",
            "AI-generated illustration of a flat-packed collapsible wine box and the same box assembled upright",
            "Collapsible rigid boxes cut ocean freight volume but add an assembly step. Confirm who assembles the box, how the insert ships, and whether the flat pack still protects the bottle.")}
  </div>
</section>

<section class="section" id="faq">
  <div class="wrap article-column">
    <p class="eyebrow">FAQ</p>
    <h2>Frequently asked questions</h2>
    <details open><summary>What is the MOQ for a custom rigid wine box?</summary><p>RigidLuxe works from 5,000 units per structure per size. Other manufacturers in this list quote from 500 pieces up, and North American wooden box makers are built around smaller local runs.</p></details>
    <details><summary>Can two sizes be combined to reach the MOQ?</summary><p>Not at RigidLuxe. Two sizes at 2,500 units each cannot be combined to reach the 5,000-unit minimum, because each size needs its own setup.</p></details>
    <details><summary>Is a wine gift box the same as a shipping carton?</summary><p>No. A gift box is not a tested outer carton. If the box must survive parcel shipping, request a transit-test report for the outer packaging separately.</p></details>
    <details><summary>What board is used for rigid wine boxes?</summary><p>Rigid boxes use greyboard wrapped in printed paper. Ask for the greyboard thickness in mm and the wrap paper weight in gsm as two separate figures, because grammage does not convert directly to thickness.</p></details>
    <details><summary>Which insert is best for a wine box?</summary><p>Moulded pulp and paperboard are common for recyclability; EVA and velvet add premium feel but cost more. Confirm the insert material and whether it is food-contact compatible if the bottle touches it.</p></details>
    <details><summary>Can I have a magnetic closure on a book-style wine box?</summary><p>Yes. A magnetic closure and a book-style structure can coexist. Confirm the magnet position and pull force on a physical sample.</p></details>
    <details><summary>How long does a sample take?</summary><p>Sample turnaround is project-specific. Confirm the sample fee, courier cost and lead time in writing before you approve artwork.</p></details>
    <details><summary>What is the difference between inside and outside dimensions?</summary><p>Inside net dimensions describe the space the bottle sits in. Finished outside dimensions include the board and wrap. Quote both, because a box that fits the bottle may not fit the shelf or the carton.</p></details>
    <details><summary>Do these manufacturers ship worldwide?</summary><p>Several Chinese factories on this list publish export experience and destination markets, and the Canadian supplier ships duty-free to the United States. Confirm Incoterms and the destination port or door in your quotation.</p></details>
    <details><summary>Which supplier is cheapest?</summary><p>No single answer. Published ladders show large gaps between volume tiers, so the cheapest supplier depends on your quantity, structure, insert and finish. Model at least two quantity tiers before deciding.</p></details>
    <details><summary>What should I send for a first quotation?</summary><p>Bottle dimensions and weight, box inside and outside dimensions, structure preference, insert direction, quantity per size, artwork status, finish direction and destination country. That is enough for a supplier to respond with a realistic MOQ path and sample brief.</p></details>
  </div>
</section>

<section class="section white">
  <div class="wrap article-column">
    {cta_band("Ready to compare quotes?", "Share your specification with RigidLuxe and we will confirm the structure, MOQ path and sample plan.")}
    <h2>Sources</h2>
    <ul class="source-list">
      <li>RigidLuxe — rigidluxe.com (accessed December 2026)</li>
      <li>Pakoro — pakoro.com (accessed December 2026)</li>
      <li>YDP / Shenzhen Yi Ding Peng Packaging — wineboxfactory.com (accessed December 2026)</li>
      <li>Crepack (Guangzhou) — luxury-giftboxes.com (accessed December 2026)</li>
      <li>TOP1 Packaging — top1pack.com (accessed December 2026)</li>
      <li>AopaBox — aopabox.com (accessed December 2026)</li>
      <li>Shingo Craftwork Giftware — gift-box-china.com (accessed December 2026)</li>
      <li>Zemeijia Packaging — zmjpackaging.com (accessed December 2026)</li>
      <li>Foshan Green Sunny Box / Luxury Decorative Boxes — luxurydecorativeboxes.com (accessed December 2026)</li>
      <li>Quintessential Canada / WineBox.ca — winebox.ca (accessed December 2026)</li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">Keep reading</p><h2>Related guides</h2></div><p>Planning notes that pair with this shortlist.</p></div>
    <div class="card-grid">
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Rigid Box MOQ</h3><p>How minimum order quantities are set per structure and per size.</p><a class="link" href="rigid-box-moq.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Two-Piece Rigid Boxes</h3><p>Lid and base construction, board and wrap choices.</p><a class="link" href="two-piece-rigid-boxes.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Drawer Rigid Boxes</h3><p>Sliding tray boxes for premium gifts and bottle packs.</p><a class="link" href="drawer-rigid-boxes.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Book-Style Rigid Boxes</h3><p>Magnetic closure and book-style structures explained.</p><a class="link" href="book-style-rigid-boxes.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Collapsible Rigid Boxes</h3><p>Flat-packed rigid boxes and freight savings.</p><a class="link" href="collapsible-rigid-boxes.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Custom Box Samples</h3><p>What a sample proves and what it does not.</p><a class="link" href="custom-box-samples.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Luxury Gift Packaging</h3><p>Premium gift box structures, inserts and finishes.</p><a class="link" href="luxury-gift-packaging.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">GUIDE</span><h3>Importing Rigid Boxes</h3><p>Documents, duty and shipping basics for first-time importers.</p><a class="link" href="importing-rigid-boxes.html">Read guide</a></div></article>
    </div>
  </div>
</section>
'''

    faq_items = [
        ("What is the MOQ for a custom rigid wine box?", "RigidLuxe works from 5,000 units per structure per size. Other manufacturers in this list quote from 500 pieces up, and North American wooden box makers are built around smaller local runs."),
        ("Can two sizes be combined to reach the MOQ?", "Not at RigidLuxe. Two sizes at 2,500 units each cannot be combined to reach the 5,000-unit minimum, because each size needs its own setup."),
        ("Is a wine gift box the same as a shipping carton?", "No. A gift box is not a tested outer carton. If the box must survive parcel shipping, request a transit-test report for the outer packaging separately."),
        ("What board is used for rigid wine boxes?", "Rigid boxes use greyboard wrapped in printed paper. Ask for the greyboard thickness in mm and the wrap paper weight in gsm as two separate figures, because grammage does not convert directly to thickness."),
        ("Which insert is best for a wine box?", "Moulded pulp and paperboard are common for recyclability; EVA and velvet add premium feel but cost more. Confirm the insert material and whether it is food-contact compatible if the bottle touches it."),
        ("Can I have a magnetic closure on a book-style wine box?", "Yes. A magnetic closure and a book-style structure can coexist. Confirm the magnet position and pull force on a physical sample."),
        ("How long does a sample take?", "Sample turnaround is project-specific. Confirm the sample fee, courier cost and lead time in writing before you approve artwork."),
        ("What is the difference between inside and outside dimensions?", "Inside net dimensions describe the space the bottle sits in. Finished outside dimensions include the board and wrap. Quote both, because a box that fits the bottle may not fit the shelf or the carton."),
        ("Do these manufacturers ship worldwide?", "Several Chinese factories on this list publish export experience and destination markets, and the Canadian supplier ships duty-free to the United States. Confirm Incoterms and the destination port or door in your quotation."),
        ("Which supplier is cheapest?", "No single answer. Published ladders show large gaps between volume tiers, so the cheapest supplier depends on your quantity, structure, insert and finish. Model at least two quantity tiers before deciding."),
        ("What should I send for a first quotation?", "Bottle dimensions and weight, box inside and outside dimensions, structure preference, insert direction, quantity per size, artwork status, finish direction and destination country. That is enough for a supplier to respond with a realistic MOQ path and sample brief."),
    ]

    schema_article = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": "Top 10 Wine Box Manufacturers: A Buyer's Shortlist",
        "description": "A buyer's shortlist of global and Chinese wine box manufacturers, plus what to ask before you place an order.",
        "datePublished": "2026-12-24",
        "dateModified": "2026-12-24",
        "author": {"@type": "Organization", "name": "RigidLuxe"},
        "publisher": {"@type": "Organization", "name": "RigidLuxe"},
        "mainEntityOfPage": {"@type": "WebPage", "@id": f"{DOMAIN}/top-10-wine-box-manufacturers.html"},
    }
    schema_breadcrumb = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{DOMAIN}/"},
            {"@type": "ListItem", "position": 2, "name": "Journal", "item": f"{DOMAIN}/blog.html"},
            {"@type": "ListItem", "position": 3, "name": "Top 10 Wine Box Manufacturers", "item": f"{DOMAIN}/top-10-wine-box-manufacturers.html"},
        ],
    }
    schema_faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faq_items
        ],
    }
    extra_head = (
        f'  <script type="application/ld+json">{json.dumps(schema_article, ensure_ascii=False)}</script>\n'
        f'  <script type="application/ld+json">{json.dumps(schema_breadcrumb, ensure_ascii=False)}</script>\n'
        f'  <script type="application/ld+json">{json.dumps(schema_faq, ensure_ascii=False)}</script>\n'
    )
    related_blog = [
        ("what-are-rigid-boxes.html", "What Is a Rigid Box?"),
        ("rigid-box-dfm-rfq.html", "How to Prepare a Rigid Box RFQ"),
        ("sampling-and-production-approval.html", "From Sample to Production: Approval Checklist"),
    ]
    hero = page_grid_hero("Top 10 Wine Box Manufacturers", "Top 10 Wine Box Manufacturers: A Buyer's Shortlist", "A buyer's shortlist of global and Chinese wine box manufacturers, plus what to ask before you place an order.", "Top 10 Wine Box Manufacturers", "assets/images/article-wine-hinged-velvet-box.webp", "AI-generated illustration of a hinged-lid rigid wine gift box with a velvet insert holding a single bottle", ["Rigid wine boxes", "Bottle inserts", "MOQ and sampling notes"], "AI-generated illustrative rendering, not a customer project. Actual board, wrap, colour and finish are confirmed on a physical sample.")
    article_body = article_layout_html(body.split('</section>', 1)[1] if '</section>' in body else body, related_blog)
    full_body = hero + article_body
    return page_shell(
        "Top 10 Wine Box Manufacturers | RigidLuxe Packaging",
        "A buyer's shortlist of global and Chinese wine box manufacturers, plus what to ask before ordering. MOQ and insert checklist included.",
        "top-10-wine-box-manufacturers.html",
        full_body,
        og_type="article",
        og_image="assets/images/article-wine-hinged-velvet-box.webp",
        extra_head=extra_head,
    )



def guide_article_html(slug, title, summary):
    detail = f'''<section class="section white"><div class="wrap article-column"><p class="eyebrow">Buyer guide</p><h2>What this guide helps you decide.</h2><p>{html.escape(summary)}</p><h3>Use the guide before you ask for a quotation.</h3><p>These planning notes help you describe the product, box, artwork and shipment consistently. The factory can then confirm the structure, board, insert and finish on a physical sample rather than treating a photo as a specification.</p><div class="notice-box">This is a planning guide for a custom project. It does not promise a fixed price, sample fee, lead time or laboratory test result.</div></div></section>'''
    hero = page_hero("Buyer guide", title, summary, "Guides")
    wrapped = article_layout_html(detail)
    next_step = f'''<section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Next step</p><h2>Turn the guide into a brief.</h2></div><p>Send the product dimensions, box style, quantity, artwork and destination. If you are not sure which structure to use, tell us what you are comparing.</p></div><div class="hero-actions">{btn("Request a Quote", "quote.html#rfq-form", "btn", "guide_quote")}{btn("Request a Sample", "quote.html#rfq-form", "btn gold", "guide_sample")}{btn("WhatsApp Us", WHATSAPP_LINK, "btn secondary", "guide_whatsapp")}</div></div></section>'''
    body = hero + wrapped + next_step + cta_band("Have a packaging question?", "Share your reference image, size and target quantity. We can suggest the next practical step.")
    return page_shell(f"{title} | {COMPANY}", f"{title}: {summary} Custom rigid packaging guidance from {COMPANY}. MOQ from {MOQ} units.", slug, body)


def guide_title(summary):
    return f"{summary[0]} — {summary[1]}"


def guide_hub_html():
    cards = ''.join(f'<article class="card"><div class="card-body"><span class="card-index">Guide {i:02d}</span><h3>{html.escape(title)}</h3><p>{html.escape(summary)}</p><a class="link" href="{slug}">Read guide</a></div></article>' for i, (slug, title, summary) in enumerate(GUIDES, 1))
    body = f'''{page_hero("Buyer guides", "Rigid Box Buying Guides", "Practical planning notes for product teams and importers preparing a custom rigid box quotation, artwork, sample and export shipment.", "Guides")}
    <section class="section white"><div class="wrap"><div class="card-grid">{cards}</div></div></section>
    {cta_band("Ready to discuss your brief?", "Send the product, size, quantity, artwork and destination so the first reply can focus on the right next step.")}'''
    return page_shell(f"Rigid Box Buying Guides | {COMPANY}", f"Rigid box guides from {COMPANY}: structure, materials, inserts, artwork, sampling, import costs and export documentation. MOQ from {MOQ} units.", "guides.html", body)


AUTHOR_INFO = {
    "name": "RigidLuxe Packaging Team",
    "role": "Custom rigid box manufacturer - Shenzhen, China",
    "bio": "We are a Shenzhen-based rigid box OEM/ODM factory writing about structure, materials, sampling and export planning for global buyers. Every planning note is based on the questions buyers ask before they place an order.",
    "email": "bpf2000@foxmail.com",
    "phone": "+86 131 4991 0371",
    "whatsapp": "https://wa.me/8613149910371",
    "address": "No.17, Building 28, Shenzhen, China",
}


def blog_sidebar_html(related_posts=None):
    """Right sidebar for blog articles: author card, contact card and optional related links."""
    author = AUTHOR_INFO
    rel_html = ""
    if related_posts:
        items = "".join(
            '<li><a href="%s">%s</a></li>' % (slug, html.escape(title))
            for slug, title in related_posts
        )
        rel_html = '<div class="blog-side-block blog-side-related"><h3>More articles</h3><ul class="blog-side-links">%s</ul></div>' % items
    return (
        '<aside class="blog-sidebar" aria-label="Author and contact">'
        '<div class="sidebar-card blog-author-card">'
        '<span class="blog-side-label">Written by</span>'
        '<h3>%s</h3>'
        '<p class="blog-author-role">%s</p>'
        '<p>%s</p>'
        '</div>'
        '<div class="sidebar-card blog-contact-card">'
        '<span class="blog-side-label">Talk to the factory</span>'
        '<h3>Have a packaging question?</h3>'
        '<p>Send your product size, box structure, quantity and destination. We reply with the next practical step.</p>'
        '<ul class="blog-contact-list">'
        '<li><strong>Email</strong><a href="mailto:%s">%s</a></li>'
        '<li><strong>WhatsApp</strong><a href="%s" target="_blank" rel="noopener">%s</a></li>'
        '<li><strong>Address</strong><span>%s</span></li>'
        '</ul>'
        '<a class="btn gold" href="quote.html#rfq-form" data-cta-event="blog_sidebar_quote">Request a Quote</a>'
        '<a class="btn secondary" href="quote.html#rfq-form" data-cta-event="blog_sidebar_sample">Request a Sample</a>'
        '</div>'
        '%s'
        '</aside>'
    ) % (
        html.escape(author["name"]),
        html.escape(author["role"]),
        html.escape(author["bio"]),
        author["email"], author["email"],
        author["whatsapp"], author["phone"],
        html.escape(author["address"]),
        rel_html,
    )


def blog_hub_html():
    posts = [(slug, title, summary) for slug, title, summary, _ in BLOG_POSTS]
    cards = "".join(
        '<article class="blog-post-card"><a class="blog-post-thumb" href="%s">'
        '<img src="%s" alt="%s" loading="lazy"></a>'
        '<div class="blog-post-body"><span class="card-index">JOURNAL</span>'
        '<h2><a href="%s">%s</a></h2>'
        '<p>%s</p>'
        '<a class="link" href="%s">Read article</a></div></article>' % (
            slug,
            BLOG_IMAGES.get(slug, "assets/images/factory-quality-control.webp"),
            html.escape(title, quote=True),
            slug, html.escape(title),
            html.escape(summary),
            slug,
        )
        for slug, title, summary in posts
    )
    related = [(s, t) for s, t, _ in posts[:4]]
    body = (
        page_hero("Journal", "Packaging Notes for Global Buyers", "Short, practical articles on rigid box structure, sampling, materials and buying a custom pack from China.", "Blog")
        + '<section class="section white"><div class="wrap content-grid"><div class="blog-list">'
        + '<div class="section-head"><div><p class="eyebrow">Latest articles</p><h2>Packaging notes for importers and brands.</h2></div></div>'
        + cards
        + '</div>'
        + blog_sidebar_html(related)
        + '</div></section>'
        + cta_band("Have a specific project?", "Use the quote form to share dimensions, quantity, finish direction and destination.")
    )
    return page_shell("Packaging Blog | " + COMPANY, "Packaging notes and buyer guides from " + COMPANY + ". Custom rigid boxes, samples, materials and export planning.", "blog.html", body)


def article_layout_html(article_html, related_posts=None, sidebar=True):
    """Wrap article content in a two-column layout: article body + sticky author/contact sidebar."""
    if not sidebar:
        return article_html
    return (
        '<div class="wrap content-grid article-grid">'
        '<div class="article-main">' + article_html + '</div>'
        + blog_sidebar_html(related_posts)
        + '</div>'
    )

def industries_hub_html():
    cards = ''.join(
        f'<article class="card"><div class="svg-thumb"><img src="{INDUSTRY_IMAGES.get(it["slug"], "assets/images/factory-design-studio.webp")}" alt="{html.escape(it["title"], quote=True)} packaging example" loading="lazy"></div>'
        f'<div class="card-body"><span class="card-index">{html.escape(it["eyebrow"])}</span>'
        f'<h3>{html.escape(it["title"])}</h3><p>{html.escape(it["tagline"])}</p>'
        f'<a class="link" href="{it["slug"]}">Explore this market</a></div></article>'
        for it in INDUSTRIES
    )
    body = f'''{page_hero("Industries served", "Rigid Box Packaging by Industry", "Jewelry, cosmetics, skincare, perfume, fashion, luxury gifts, electronics, consumer goods, corporate gifts and premium retail. Each market has its own product-fit, presentation and protection questions.", "Industries")}
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Choose your market</p><h2>Start from the product and the sales channel.</h2></div><p>Every industry page lists the design checkpoints and a brief checklist you can send to the factory.</p></div><div class="card-grid">{cards}</div></div></section>
    {factory_gallery_html()}
    {cta_band("Not sure which industry page fits?", "Describe the product, box size and quantity. We will point you to the right structure and insert direction.")}'''
    return page_shell(f"Rigid Box Packaging by Industry | {COMPANY}", "Industry-specific rigid box packaging: jewelry, cosmetics, skincare, perfume, fashion, electronics, corporate gifts and premium retail.", "industries.html", body)


def factory_hub_html():
    cards = ''.join(
        f'<article class="card"><div class="card-body"><span class="card-index">{html.escape(it["eyebrow"])}</span>'
        f'<h3>{html.escape(it["title"])}</h3><p>{html.escape(it["tagline"])}</p>'
        f'<a class="link" href="{it["slug"]}">Open page</a></div></article>'
        for it in FACTORY
    )
    body = f'''{page_hero("Inside the factory", "Factory & Manufacturing", "Shenzhen-based custom rigid box manufacturing. Review the production workflow, quality checks, export packing and the documents that support each step.", "Factory")}
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Factory floor</p><h2>Equipment, printing, finishing and inspection.</h2></div><p>These images show the typical rigid box workflow. Equipment, capacity and timing are confirmed for each project.</p></div>{factory_gallery_html()}</div></section>
    <section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Factory pages</p><h2>What to review before you place an order.</h2></div><p>Each page explains one part of the manufacturing or export workflow.</p></div><div class="card-grid">{cards}</div></div></section>
    {cta_band("Want to review the factory route for your box?", "Send the box style, quantity and destination. We will outline the production and export steps.")}'''
    return page_shell(f"Factory & Manufacturing | {COMPANY}", "Inside the rigid box factory: production workflow, printing, foil stamping, die-cutting, quality control and export packing.", "factory.html", body)


def gallery_hub_html():
    gallery_items = [
        ("assets/images/hero-rigid-box-collection-concept.webp", "Premium rigid box collection in ivory, charcoal and champagne gold"),
        ("assets/images/product-magnetic-closure.webp", "Magnetic closure rigid box"),
        ("assets/images/product-two-piece.webp", "Two-piece rigid box"),
        ("assets/images/product-drawer.webp", "Drawer rigid box with ribbon pull"),
        ("assets/images/product-book-style.webp", "Book-style rigid box"),
        ("assets/images/product-collapsible.webp", "Collapsible rigid box flat-pack and assembled"),
        ("assets/images/product-shoulder-neck.webp", "Shoulder-neck rigid box"),
        ("assets/images/product-hinged-lid.webp", "Hinged-lid rigid box"),
        ("assets/images/product-insert-fit.webp", "Rigid box with custom insert fit"),
        ("assets/images/materials-finishes.webp", "Paper, board and foil finish samples"),
        ("assets/images/finish-surface-finishes.webp", "Surface finish sample board"),
        ("assets/images/finish-hot-foil-stamping.webp", "Hot foil stamping on a rigid box"),
        ("assets/images/finish-emboss-deboss.webp", "Embossed and debossed paper finish"),
        ("assets/images/finish-lamination.webp", "Matte, gloss and soft-touch lamination"),
        ("assets/images/finish-spot-uv.webp", "Spot UV and varnish highlights"),
        ("assets/images/finish-insert-fit.webp", "Custom insert fit"),
        ("assets/images/factory-production.webp", "Rigid box production line"),
        ("assets/images/factory-floor.webp", "Factory floor and rigid board stock"),
        ("assets/images/factory-printing-press.webp", "Offset printing press"),
        ("assets/images/factory-die-cutting.webp", "Die-cutting greyboard"),
        ("assets/images/factory-foil-stamping.webp", "Hot foil stamping"),
        ("assets/images/factory-box-wrapping.webp", "Hand wrapping a rigid box"),
        ("assets/images/factory-quality-control.webp", "Quality control measurement"),
        ("assets/images/factory-export-packing.webp", "Export packing area"),
        ("assets/images/factory-design-studio.webp", "Design and sampling studio"),
    ]
    tiles = ''.join(
        f'<figure class="gallery-tile"><img src="{s}" alt="{html.escape(a, quote=True)}" loading="lazy"><figcaption>{html.escape(a)}</figcaption></figure>'
        for s, a in gallery_items
    )
    shown = {s for s, _ in gallery_items}
    _rest = globals().get("_REF_GALLERY_REST", [])
    _s_idx = globals().get("REF_GALLERY_START", 0)
    ref_tiles = ''.join(
        f'<figure class="gallery-tile square"><img src="{r["src"]}" alt="{html.escape(r["alt"], quote=True)}" loading="lazy" decoding="async"><figcaption>{html.escape(r["title"])}</figcaption></figure>'
        for r in _rest if r["src"] not in shown
    )
    ref_sections = f'''
    <section class="section" id="library"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Visual library</p><h2>More boxes, finishes and production views.</h2></div><p>A wider set of reference photos: gift sets, bottle boxes, beauty sets, folding formats and production details. Every box can be re-wrapped and re-branded for your product.</p></div>
      <div class="gallery-grid">{ref_tiles}</div>
      <p class="table-note">Reference photos are shown to illustrate structure and finish. The final board, wrap and insert for your box are confirmed on a physical sample.</p></div></section>'''
    body = f'''{page_hero("Visual library", "Product & Factory Gallery", "A single view of the rigid box structures, finishes and factory floor imagery used across the site.", "Gallery")}
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">All imagery</p><h2>Products, materials, production and quality.</h2></div><p>Use these images to compare structures. Final appearance is confirmed on an approved sample.</p></div><div class="gallery-grid wide">{tiles}</div></div></section>{ref_sections}
    {cta_band("Want to see a specific structure or finish?", "Send a reference image and product size. We can match an existing structure or discuss a custom build.")}'''
    return page_shell(f"Product & Factory Gallery | {COMPANY}", "Photo gallery of rigid box structures, materials, finishing and factory production areas, plus a reference library of gift sets and folded formats.", "gallery.html", body)


# ---- 2026-12 upgrade: data, page renderers, new page writes, robots/sitemap ----
import sys as _sys
_here = str(Path(__file__).resolve().parent / "upgrade")
if _here not in _sys.path:
    _sys.path.insert(0, _here)
import _data_structures_industries as _DSI
import _data_materials as _DMTL
import _data_centers as _DCTR
import _new_pages as _NP

_SEARCH_ITEMS = [
    ("Rigid Boxes — all structures", "rigid-boxes.html", "Magnetic, two-piece, drawer, book-style, collapsible, shoulder-neck, hinged-lid, round, gift and shaped boxes.", "box structure rigid boxes"),
    ("Magnetic Closure Rigid Boxes", "magnetic-closure-rigid-boxes.html", "Book-style opening with hidden magnets for gifts, tech and cosmetics.", "magnetic closure gift box"),
    ("Two-Piece Rigid Boxes", "two-piece-rigid-boxes.html", "Separate lid and base, stackable retail presentation.", "two piece lid base"),
    ("Drawer Rigid Boxes", "drawer-rigid-boxes.html", "Sliding tray with ribbon pull for kits and accessories.", "drawer sliding tray"),
    ("Book-Style Rigid Boxes", "book-style-rigid-boxes.html", "Hinged cover with spine detail.", "book style hinged"),
    ("Collapsible Rigid Boxes", "collapsible-rigid-boxes.html", "Flat-pack design to reduce freight volume.", "collapsible flat pack shipping"),
    ("Shoulder Neck Rigid Boxes", "shoulder-neck-rigid-boxes.html", "Stepped lid reveal for perfume and bottles.", "shoulder neck perfume"),
    ("Hinged Lid Rigid Boxes", "hinged-lid-rigid-boxes.html", "Connected cover and base.", "hinged lid"),
    ("Round Rigid Boxes", "round-rigid-boxes.html", "Cylindrical drums for candles, hats and bottles.", "round cylindrical hat box candle"),
    ("Rigid Gift Boxes", "rigid-gift-boxes.html", "Presentation gift formats for corporate and seasonal gifting.", "gift box presentation"),
    ("Custom Shaped Boxes", "custom-shaped-boxes.html", "Die-cut outlines beyond rectangles.", "custom shaped die cut"),
    ("Perfume Packaging", "perfume-packaging.html", "Rigid perfume gift boxes with bottle inserts.", "perfume fragrance bottle"),
    ("Cosmetic Packaging", "cosmetic-packaging.html", "Cosmetic presentation boxes and sets.", "cosmetic makeup"),
    ("Skincare Packaging", "skincare-packaging.html", "Skincare sets and carton planning.", "skincare"),
    ("Candles Packaging", "candles-packaging.html", "Rigid candle boxes for jar and pillar candles.", "candle jar"),
    ("Hair Extensions Packaging", "hair-extensions-packaging.html", "Hair extension, wig and bundle boxes.", "hair extensions wig bundle"),
    ("Jewelry Packaging", "jewelry-packaging.html", "Jewelry boxes with velvet insert fit.", "jewelry jewellery"),
    ("Watches Packaging", "watches-packaging.html", "Watch boxes with cushioned inserts.", "watches watch"),
    ("Apparel Packaging", "fashion-apparel-packaging.html", "Fashion and apparel retail boxes.", "apparel fashion clothing"),
    ("Hats Packaging", "hats-packaging.html", "Hat and cap boxes.", "hat hat box cap"),
    ("Shoes Packaging", "shoes-packaging.html", "Premium shoebox presentation boxes.", "shoe shoebox"),
    ("Chocolate Packaging", "chocolate-packaging.html", "Chocolate boxes and truffle sets.", "chocolate confectionery truffle"),
    ("Wine Packaging", "wine-packaging.html", "Wine gift boxes and bottle inserts.", "wine bottle"),
    ("Luxury Gift Packaging", "luxury-gift-packaging.html", "Luxury gift box structures and finishes.", "luxury gift"),
    ("Electronics Packaging", "electronics-packaging.html", "Electronics boxes and accessory kits.", "electronics tech"),
    ("Industries — all", "industries.html", "All industry packaging entry points.", "industry industries"),
    ("Materials & Finishes Library", "materials-library.html", "Board, wrap, foil, lamination, UV, inserts and accessories with swatch codes.", "materials finishes swatch library greyboard"),
    ("Materials & Finishes", "materials-and-finishes.html", "Materials and finishes hub.", "materials finishes lamination"),
    ("Printing", "custom-printing.html", "Offset, digital and special inks.", "printing print"),
    ("Foil Stamping", "hot-foil-stamping.html", "Gold, silver and specialty foils.", "foil stamping gold silver"),
    ("Embossing & Debossing", "embossing-debossing.html", "Raised and recessed relief.", "emboss deboss"),
    ("Inserts", "inserts.html", "EVA, paperboard, XPE and trays.", "insert eva foam tray"),
    ("Magnets", "magnets.html", "Hidden closures and magnet strength.", "magnet"),
    ("Ribbon & Accessories", "ribbon-accessories.html", "Pulls, bows and trims.", "ribbon bow accessories"),
    ("Sustainable Packaging", "sustainable-packaging.html", "Paper-based and recyclable options.", "sustainable recyclable eco"),
    ("Our Factory", "factory.html", "Company, location and capability.", "factory manufacturer"),
    ("Factory Tour", "factory-tour.html", "Step-by-step production walkthrough.", "factory tour"),
    ("Equipment", "equipment.html", "Printing, die-cutting and forming equipment.", "equipment machines"),
    ("Manufacturing Process", "manufacturing-process.html", "Production process from board to box.", "manufacturing process production"),
    ("Quality Control", "quality-control.html", "Inspection against the approved sample.", "quality control inspection qc"),
    ("Warehouse & Shipping", "warehouse-shipping.html", "Packing, labelling, palletising and loading.", "warehouse shipping loading"),
    ("Factory Videos", "factory-videos.html", "Ten planned factory clips (footage pending).", "video videos factory"),
    ("Certificates", "certificates.html", "Certificate verification in progress.", "certificate certificates"),
    ("Product Gallery", "gallery.html", "Structures, finishes and factory imagery.", "gallery photos images"),
    ("Packaging Case Studies", "packaging-case-studies.html", "Approved public projects only.", "case studies"),
    ("Services", "services.html", "OEM & ODM, design, samples, bulk, shipping, FAQs.", "services"),
    ("OEM & ODM Manufacturing", "oem-odm-manufacturing.html", "Private-label production and custom structures.", "oem odm"),
    ("Structural Design", "custom-rigid-box-design.html", "Turn a brief into a buildable box structure.", "structural design die line"),
    ("Samples", "custom-box-samples.html", "What a sample proves and how to approve it.", "sample samples"),
    ("Wholesale & Bulk Orders", "bulk-orders.html", "Distributors, importers, retail brands, multi-SKU programs.", "wholesale bulk distributor importer sku"),
    ("Custom Process", "custom-process.html", "Brief to shipment with a decision at every step.", "custom process workflow"),
    ("Shipping & Delivery", "shipping-delivery.html", "Incoterms, 40HQ loading, CBM and volume reduction.", "shipping delivery incoterm 40hq exw fob ddp"),
    ("FAQs", "faqs.html", "Short answers to common questions.", "faq frequently asked"),
    ("Blog", "blog.html", "Buyer articles and manufacturer shortlists.", "blog articles news"),
    ("Buying Guides", "guides.html", "Buyer guides and planning notes.", "guides buying guide"),
    ("Packaging Knowledge", "packaging-knowledge.html", "Packaging terms and definitions.", "knowledge glossary terms"),
    ("Cost & Pricing", "rigid-box-cost-pricing.html", "Rigid box cost drivers and pricing tiers.", "cost pricing price how much"),
    ("Shipping Tools", "packaging-shipping-tools.html", "CBM calculator and load planning.", "cbm calculator shipping tools volume"),
    ("Downloads", "downloads.html", "Checklists and templates.", "download checklist template"),
    ("Why Choose Us", "why-choose-us.html", "How RigidLuxe works with buyers.", "why choose us"),
    ("About", "about.html", "About RigidLuxe Packaging.", "about company"),
    ("Contact Us", "contact.html", "Send a brief by form, email, WhatsApp or phone.", "contact email whatsapp phone"),
    ("Request a Quote", "quote.html", "Request a custom rigid box quote.", "quote rfq inquiry"),
    ("Rigid Box MOQ", "rigid-box-moq.html", "How minimum order quantities are set.", "moq minimum order"),
    ("Rigid Box DFM & RFQ", "rigid-box-dfm-rfq.html", "Design for manufacturing and RFQ inputs.", "dfm rfq"),
    ("Importing Rigid Boxes", "importing-rigid-boxes.html", "Documents, duty and shipping basics.", "import customs duty"),
    ("Import Costs", "import-costs.html", "What adds to the landed cost.", "import cost landed"),
]
_ctx = {"page_shell": page_shell, "page_hero": page_hero, "page_grid_hero": page_grid_hero, "cta_band": cta_band,
        "MOQ": MOQ, "WHATSAPP_LINK": WHATSAPP_LINK, "DOMAIN": DOMAIN, "EMAIL": EMAIL, "PHONE": PHONE, "ADDRESS": ADDRESS,
        "search_index": [{"t": t, "u": u, "d": d, "k": k} for t, u, d, k in _SEARCH_ITEMS]}

written = {}
def write_page(filename, content):
    path = SITE / filename
    path.write_text(content, encoding="utf-8")
    written[filename] = path
    print(f"{filename} written:", path)


# ---- RigidLuxe daily auto-publish: merge auto-written articles into the blog list ----
try:
    import _auto_blog as _AUTO_BLOG
    _auto_rows = _AUTO_BLOG.auto_blog_posts()
    if _auto_rows:
        _existing_slugs = {s for s, _, _, _ in BLOG_POSTS}
        _auto_entries = [(s, t, su, "auto") for s, t, su in _auto_rows if s not in _existing_slugs]
        BLOG_POSTS = _auto_entries + list(BLOG_POSTS)
        print(f"auto-blog: {len(_auto_entries)} auto-published articles merged into BLOG_POSTS")
except Exception as _e:
    print("auto-blog merge skipped:", _e)

# Homepage is now rendered by the AIDA home renderer (original copy + SEO/GEO schema).
import _data_home as _HOME_DATA
import _aida_home as _HOME_AIDA
_ctx["HOME"] = _HOME_DATA.HOME
_ctx["COMPANY"] = COMPANY
_home_body, _home_head = _HOME_AIDA.render(_ctx, _HOME_DATA.HOME)
write_page("index.html", page_shell(_HOME_DATA.HOME["meta_title"], _HOME_DATA.HOME["meta_desc"], "", _home_body, extra_head=_home_head, og_type="website"))
write_page("quote.html", quote_html)
write_page("rigid-boxes.html", product_hub_html())
write_page("materials-and-finishes.html", materials_hub_html())
write_page("guides.html", guide_hub_html())
write_page("blog.html", blog_hub_html())
write_page("industries.html", industries_hub_html())
write_page("factory.html", factory_hub_html())
write_page("gallery.html", gallery_hub_html())

for item in PRODUCTS:
    write_page(item["slug"], product_page_html(item))
for item in INDUSTRIES:
    write_page(item["slug"], industry_page_html(item))
for item in MATERIALS:
    if item["slug"] != "materials-and-finishes.html":
        write_page(item["slug"], materials_page_html(item))
for item in FACTORY:
    write_page(item["slug"], factory_page_html(item))
for item in BUYING:
    write_page(item["slug"], buying_page_html(item))
for slug, title, summary, _ in BLOG_POSTS:
    if slug == "top-10-shoe-box-manufacturers.html":
        write_page(slug, shoe_box_manufacturers_article_html())
    elif slug == "top-10-dry-fruit-box-manufacturers.html":
        write_page(slug, dry_fruit_box_manufacturers_article_html())
    elif slug == "top-10-wine-box-manufacturers.html":
        write_page(slug, wine_box_manufacturers_article_html())
    elif _AUTO_BLOG.is_auto_slug(slug):
        _meta = _AUTO_BLOG.get_meta(slug)
        _frag = _AUTO_BLOG.get_frag(slug)
        write_page(slug, _AUTO_BLOG.article_page_html(_ctx, slug, _meta, _frag))
    else:
        write_page(slug, guide_article_html(slug, title, summary))

# ===== 2026-12 upgrade: write new pages =====
# New structures (3)
for _item in [_DSI.ROUND_BOX, _DSI.RIGID_GIFT_BOX, _DSI.CUSTOM_SHAPED_BOX]:
    write_page(_item["slug"], _NP.structure_page(_ctx, _item))
# New industries (7)
for _item in [_DSI.CHOCOLATE_BOX, _DSI.WINE_BOX, _DSI.WATCHES_BOX, _DSI.CANDLES_BOX, _DSI.HATS_BOX, _DSI.SHOES_BOX, _DSI.HAIR_EXTENSIONS_BOX]:
    write_page(_item["slug"], _NP.industry_page(_ctx, _item))
# Customization support pages
for _item in [_DMTL.MAGNETS_PAGE, _DMTL.RIBBON_ACCESSORIES_PAGE, _DMTL.SUSTAINABLE_PACKAGING_PAGE]:
    write_page(_item["slug"], _NP.static_block_page(_ctx, _item["slug"], _item["title"], _item["lead"], "Customization", _item["sections"], _item["faq"]))
# Materials & finishes library
write_page("materials-library.html", _NP.materials_library_page(_ctx, _DMTL.SWATCHES))
# Cost & pricing centre
write_page("rigid-box-cost-pricing.html", _NP.cost_centre_page(_ctx, _DCTR.COST_TOPICS, _DCTR.COST_EXAMPLE))
# Shipping centre + tools
write_page("shipping-delivery.html", _NP.shipping_centre_page(_ctx, _DCTR.SHIPPING_TOPICS))
write_page("packaging-shipping-tools.html", _NP.tools_page(_ctx))
# Factory pages
write_page("factory-tour.html", _NP.factory_tour_page(_ctx))
write_page("equipment.html", _NP.equipment_page(_ctx))
write_page("warehouse-shipping.html", _NP.warehouse_page(_ctx))
write_page("factory-videos.html", _NP.factory_videos_page(_ctx, _DCTR.VIDEO_PLAN))
write_page("certificates.html", _NP.certificates_page(_ctx))
# Work pages
write_page("packaging-case-studies.html", _NP.cases_page(_ctx, _DCTR.CASE_STUDIES, _DCTR.CASE_PLACEHOLDER, _DCTR.DESIGN_CONCEPTS))
write_page("customer-reviews.html", _NP.static_block_page(_ctx, "customer-reviews.html", "Customer Reviews", "Only approved, verifiable customer feedback is published here. Reviews are pending verification and collection.", "Customer Reviews", [
    ("No reviews published yet", "Customer reviews will appear here only when the customer has given written approval and the quote can be verified. This site does not invent reviews."),
    ("What a published review includes", "The customer's own words, the product or project it refers to, and the date. Names and logos are shown only with permission."),
    ("How to share your experience", "If you have worked with RigidLuxe and would like to share feedback, contact us and we will confirm how it can be used."),
], [("Why are no reviews shown?", "We publish reviews only with written approval and verification. None have been collected and verified yet."), ("Can I see references?", "Tell us your product category and we will confirm whether a reference or sample is available.")]))
# Services pages
write_page("services.html", _NP.services_hub_page(_ctx))
write_page("custom-process.html", _NP.custom_process_page(_ctx))
write_page("faqs.html", _NP.faqs_page(_ctx, _DCTR.ALL_FAQS))
write_page("downloads.html", _NP.downloads_page(_ctx, _DCTR.DOWNLOAD_CHECKLIST))
write_page("packaging-knowledge.html", _NP.knowledge_page(_ctx, _DCTR.GLOSSARY))
# Contact & about
write_page("contact.html", _NP.contact_page(_ctx))
write_page("team.html", _NP.static_block_page(_ctx, "team.html", "Our Team", "Team profiles are being verified. Only named people with confirmed roles and consent are listed.", "Team", [
    ("Profiles pending", "The team page will list the people a buyer actually talks to, with their role and how to reach them. Profiles are pending confirmation."),
    ("Why this matters", "A named contact with a role is part of trust. We do not list people or titles that are not confirmed."),
]))
write_page("exhibitions.html", _NP.static_block_page(_ctx, "exhibitions.html", "Exhibitions", "Fair and exhibition records are being verified. Only events the company actually attended, with the year and venue, are listed.", "Exhibitions", [
    ("Records pending", "Exhibition records will be listed here once the year, venue and participation are confirmed."),
    ("Why this matters", "An exhibition record is a trust signal only if it is real and checkable. We do not list unverified shows."),
]))
write_page("search.html", _NP.search_page(_ctx))

# ---- 2026-12: reference-library images -------------------------------------
# Every downloaded image in site/assets/images/ref/ is placed somewhere on the
# site. REF_EXTRA_BLOCKS (upgrade/_ref_gallery_map.py) maps a page to a small
# block of photos that is appended before the footer; REF_GALLERY_REST is the
# remaining library shown in one grid on gallery.html.
import _ref_gallery_map as _RGM
_PLACED_REF = set()
for _persona in ("magnetic-closure-rigid-boxes.html", "two-piece-rigid-boxes.html", "drawer-rigid-boxes.html",
                 "book-style-rigid-boxes.html", "collapsible-rigid-boxes.html", "shoulder-neck-rigid-boxes.html",
                 "hinged-lid-rigid-boxes.html", "round-rigid-boxes.html", "rigid-gift-boxes.html", "custom-shaped-boxes.html"):
    for _it in _NP.AIDA_COPY.get(_persona, {}).get("samples", []):
        if "/ref/" in _it[0]:
            _PLACED_REF.add(_it[0].split("/ref/")[-1].replace(".webp", ""))
_REF_BLOCKS = {}
for _slug, (_h, _l, _items) in _RGM.REF_EXTRA_BLOCKS.items():
    _tiles = []
    for _stem, _cap in _items:
        _src = f"assets/images/ref/js-{_stem}.webp"
        if not (SITE / _src).exists():
            continue
        _PLACED_REF.add(_stem)
        _tiles.append((_src, _cap))
    if _tiles:
        _REF_BLOCKS[_slug] = (_h, _l, _tiles)

def _append_ref_block(slug, html_text):
    blk = _REF_BLOCKS.get(slug)
    if not blk:
        return html_text
    h, lead, tiles = blk
    fig = "".join(
        f'<figure class="gallery-tile square"><img src="{src}" alt="{html.escape(cap, quote=True)}" loading="lazy" decoding="async"><figcaption>{html.escape(cap)}</figcaption></figure>'
        for src, cap in tiles
    )
    section = (f'<section class="section" id="ref-library"><div class="wrap">'
               f'<div class="section-head"><div><p class="eyebrow">Visual library</p><h2>{html.escape(h)}</h2></div>'
               f'<p>{html.escape(lead)}</p></div><div class="gallery-grid">{fig}</div>'
               f'<p class="table-note">Reference photos illustrate structure and finish. The final board, wrap and insert for your box are confirmed on a physical sample.</p>'
               f'</div></section>')
    return html_text.replace("</main>", section + "\n</main>", 1)

for _slug in list(_REF_BLOCKS):
    _p = SITE / _slug
    if _p.exists():
        _t = _p.read_text(encoding="utf-8")
        _p.write_text(_append_ref_block(_slug, _t), encoding="utf-8")

# anything still unplaced goes to gallery.html in one extra grid
import glob as _glob
_all_ref = sorted(f.split("ref/js-")[-1][:-5] for f in _glob.glob(str(SITE / "assets/images/ref/js-*.webp")) if f.split("ref/js-")[-1] != ".webp")
_rest = [r for r in _all_ref if r and r not in _PLACED_REF]
_REF_GALLERY_REST = [{"src": f"assets/images/ref/js-{r}.webp", "alt": f"Rigid box reference photo: {r.replace('-', ' ')}", "title": "Rigid box reference"} for r in _rest]

state = {
    "homepage": str(SITE / "index.html"),
    "quote": str(SITE / "quote.html"),
    "company": COMPANY,
    "email": EMAIL,
    "phone": PHONE,
    "whatsapp": WHATSAPP_LINK,
    "address": ADDRESS,
    "moq": MOQ,
    "domain": DOMAIN,
    "required_sections_homepage": ["hero","products","solutions","materials","capabilities","process","quality","industries","why","faq","quote-cta"],
    "pages": sorted(written.keys()),
    "qr_images": [str(IMG / "wechat-qr-code.webp"), str(IMG / "whatsapp-qr-code.webp")]
}
(Path(__file__).resolve().parent / "site-state.json").write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")

# Keep sitemap.xml in sync with the generated static pages.
sitemap_lines = []
url_priority = "0.7"
for slug in sorted(written):
    if slug == "index.html":
        loc, priority = f"{DOMAIN}/", "1.0"
    elif slug == "quote.html":
        loc, priority = f"{DOMAIN}/quote.html", "0.9"
    elif slug in ("rigid-boxes.html", "materials-and-finishes.html", "manufacturing-process.html", "about.html", "industries.html", "factory.html", "gallery.html"):
        loc, priority = f"{DOMAIN}/{slug}", "0.8"
    else:
        loc, priority = f"{DOMAIN}/{slug}", url_priority
    sitemap_lines.append(f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>2026-12-19</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>{priority}</priority>\n  </url>")
(SITE / "sitemap.xml").write_text("<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">\n" + "\n".join(sitemap_lines) + "\n</urlset>\n", encoding="utf-8")
