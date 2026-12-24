# -*- coding: utf-8 -*-
"""New mega-menu header + 8-column footer + mobile accordion for RigidLuxe.
Inserted into build_site.py, replacing the old flat header/footer."""

# Navigation config: 8 primary menus (execution brief Table 1)
# Each group: (group title, [(label, href, note_or_None), ...])
NAV_CONFIG = [
    ("Rigid Boxes", "rigid-boxes.html", [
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
    ("By Industry", "industries.html", [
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
    ("Customization", "materials-and-finishes.html", [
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
    ("Our Factory", "factory.html", [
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
    ("Our Work", "gallery.html", [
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
    ("About & Contact", "about.html", [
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
            f'<a class="nav-link" href="{hub}" aria-haspopup="true" aria-expanded="false">{html.escape(label)}</a>'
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
