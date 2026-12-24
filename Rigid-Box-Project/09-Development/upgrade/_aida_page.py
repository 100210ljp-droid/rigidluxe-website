# -*- coding: utf-8 -*-
"""AIDA product page renderer shared by the 7 core structures (build_site.py) and
the 3 newer structures in _data_structures_industries.py.

Attention  -> split hero with the direct answer, fact chips and primary CTA
Interest   -> what the structure does, finishes, comparison table
Desire     -> reasons to choose it, gallery, spec table, production line, process steps
Action     -> RFQ checklist prefilled to the quote form, FAQ, related pages, CTA band

SEO/GEO: one H1, descriptive H2s, a direct answer block that a search or AI
overview can quote, FAQPage + BreadcrumbList + Product JSON-LD, and every
image has a descriptive alt with real width and height.
"""
import html
import json

DOMAIN_FALLBACK = "https://rigidluxe.com"


def _e(s):
    return html.escape(str(s), quote=True)


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'


def crumb_schema(items):
    return {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)],
    }


def faq_schema(faqs):
    return {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs],
    }


def product_schema(item, aida, domain):
    return {
        "@context": "https://schema.org", "@type": "Product",
        "name": item["title"],
        "description": aida["answer_short"],
        "brand": {"@type": "Brand", "name": "RigidLuxe"},
        "category": "Custom rigid boxes",
        "url": f"{domain}/{item['slug']}",
        "image": f"{domain}/assets/images/product-{item['slug'].replace('-rigid-boxes.html', '').replace('.html', '')}.webp",
        "offers": {
            "@type": "Offer",
            "availability": "https://schema.org/InStock",
            "priceCurrency": "USD",
            "price": "0",
            "priceValidUntil": "2027-12-31",
            "url": f"{domain}/quote.html",
            "seller": {"@type": "Organization", "name": "RigidLuxe Packaging Co., Ltd."},
        },
    }


def _hero(img, alt, answer, chips, primary_href, whatsapp, domain, crumb_label="Products"):
    chip_html = "".join(f"<span>{_e(c)}</span>" for c in chips)
    return f'''<section class="page-hero split aida-hero"><div class="wrap page-hero-grid">
      <div><nav class="breadcrumb" aria-label="Breadcrumb"><a href="index.html">Home</a><a href="rigid-boxes.html">Rigid Boxes</a><span>{_e(crumb_label)}</span></nav>
        <p class="eyebrow">{_e(crumb_label)}</p><h1>{_e(answer["title"])}</h1>
        <p class="aida-lead">{_e(answer["tagline"])}</p>
        <div class="direct-answer aida-answer"><p><strong>Direct answer:</strong> {_e(answer["answer_short"])}</p></div>
        <div class="hero-chips">{chip_html}</div>
        <div class="hero-actions"><a class="btn" href="{primary_href}" data-cta-event="hero_quote">Request a Quote</a><a class="btn gold" href="{primary_href}" data-cta-event="hero_sample">Request a Sample</a><a class="btn secondary" href="{whatsapp}" target="_blank" rel="noopener" data-cta-event="hero_whatsapp">WhatsApp Contact</a></div>
      </div>
      <figure class="page-visual"><img src="{img}" alt="{_e(alt)}" loading="eager" decoding="async" fetchpriority="high" style="width:100%;height:auto"><figcaption>{_e(answer.get("hero_caption", "Structure reference. Final board, wrap and fit are confirmed on a physical sample."))}</figcaption></figure>
    </div></section>'''


def _gallery(tiles, heading, note):
    figs = "".join(
        f'<figure class="gallery-tile square"><img src="{s}" alt="{_e(a)}" loading="lazy" decoding="async" style="width:100%;height:auto"><figcaption>{_e(c)}</figcaption></figure>'
        for s, a, c in tiles
    )
    return f'''<section class="section white" id="styles"><div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Attention · styles and finishes</p><h2>{heading}</h2></div><p>{note}</p></div>
      <div class="gallery-grid">{figs}</div></div></section>'''


def _interest(item, aida):
    covers = "".join(
        f'<article class="qc-item"><h3>{_e(t)}</h3><p>{_e(c)}</p></article>' for t, c in aida["covers"]
    )
    rows = "".join(
        f'<tr><td><strong>{_e(a)}</strong></td><td>{_e(b)}</td><td>{_e(c)}</td></tr>' for a, b, c in aida["finish_rows"]
    )
    return f'''<section class="section" id="what-it-is"><div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Interest · what it does</p><h2>What a {_e(item.get("short") or item["title"])} box is built to do.</h2></div><p>{_e(item["intro"])}</p></div>
      <div class="qc-grid">{covers}</div>
      <h3 class="subhead">Finish options &amp; what they are best for</h3>
      <div class="table-scroll"><table class="capability-table article-table"><thead><tr><th>Finish</th><th>What it does</th><th>Best on</th></tr></thead><tbody>{rows}</tbody></table></div>
      <p class="table-note">Finishes are quoted for your exact wrap, size and quantity. Foil and emboss are confirmed on a proof before the print run.</p>
    </div></section>'''


def _why(item, aida):
    feats = "".join(f'<li>{_e(x)}</li>' for x in item["benefits"])
    return f'''<section class="section white" id="why"><div class="wrap split-copy">
      <div><p class="eyebrow">Interest · why buyers choose it</p><h2>Practical reasons this structure works.</h2>
        <p>{_e(item["buyer_note"])}</p>
        <ul class="feature-list">{feats}</ul></div>
      <div class="detail-card"><h3>Best suited for</h3><ul class="plain-list">{''.join(f'<li>{_e(x)}</li>' for x in item["best_for"])}</ul>
        <p class="ai-note">Suitability is a planning guide. Send the product details so the fit, board and insert can be confirmed on a sample.</p></div>
    </div></section>'''


def _compare(aida):
    rows = "".join(
        f'<tr><td><strong>{_e(a)}</strong></td><td>{_e(b)}</td><td>{_e(c)}</td><td>{_e(d)}</td></tr>' for a, b, c, d in aida["comparison"]
    )
    return f'''<section class="section" id="compare"><div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Desire · compare structures</p><h2>How it compares with other rigid box structures.</h2></div><p>Still comparing? The structure selector compares every format side by side.</p></div>
      <div class="table-scroll"><table class="capability-table article-table"><thead><tr><th>Structure</th><th>How it opens</th><th>Where it wins</th><th>Watch-out</th></tr></thead><tbody>{rows}</tbody></table></div>
      <p class="table-note">Comparison is a planning aid, not a price ranking. See the <a href="rigid-box-structure-selector.html">rigid box structure selector</a> for the full comparison.</p>
    </div></section>'''


def _outcomes(aida):
    cards = "".join(f'<article class="qc-item"><h3>{_e(t)}</h3><p>{_e(c)}</p></article>' for t, c in aida["outcomes"])
    return f'''<section class="section white" id="outcomes"><div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Desire · the result</p><h2>What changes when the box is right.</h2></div><p>These are the outcomes buyers ask for most often when they choose this structure.</p></div>
      <div class="qc-grid">{cards}</div>
    </div></section>'''


def _specs(item, aida):
    rows = "".join(
        f'<tr><th>{_e(k)}</th><td>{_e(v)}</td></tr>' for k, v in item["specs"]
    )
    notes = "".join(
        f'<tr><td><strong>{_e(a)}</strong></td><td>{_e(b)}</td><td>{_e(c)}</td></tr>' for a, b, c in aida["spec_notes"]
    )
    return f'''<section class="section" id="specs"><div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Desire · specification</p><h2>What to confirm before you approve a sample.</h2></div><p>None of these fields is fixed until the sample and the quotation. They are the planning fields a factory needs to answer well.</p></div>
      <div class="table-scroll"><table class="capability-table"><tbody>{rows}</tbody></table></div>
      <h3 class="subhead">Planning notes by field</h3>
      <div class="table-scroll"><table class="capability-table article-table"><thead><tr><th>Planning field</th><th>What to decide</th><th>Confirm on</th></tr></thead><tbody>{notes}</tbody></table></div>
    </div></section>'''


def _process():
    steps = [
        ("01", "Brief", "Product size, weight, quantity, artwork and destination."),
        ("02", "Feasibility", "Structure, board, insert and the inputs still missing."),
        ("03", "Drawing", "Die line and insert layout, checked before sampling."),
        ("04", "Sample", "Physical sample for fit, finish and closure feel."),
        ("05", "Production", "Approved sample and artwork release the print and assembly."),
        ("06", "Inspection", "Final check against the approved sample, then packing."),
    ]
    cards = "".join(f'<div class="process-step"><span class="num">{n}</span><h3>{_e(t)}</h3><p>{_e(c)}</p></div>' for n, t, c in steps)
    return f'''<section class="section white" id="process"><div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Desire · how it is made</p><h2>From brief to packed carton.</h2></div><p>This is the typical sequence for a rigid box project. The actual route and timing are confirmed for each order.</p></div>
      <div class="process-grid light">{cards}</div>
    </div></section>'''


def _action(item, aida, whatsapp):
    fields = "".join(f"<li>{_e(x)}</li>" for x in aida["quote_fields"])
    faqs = aida["faq"]
    faq_items = "".join(
        f'<details class="faq-item"><summary>{_e(q)}</summary><p>{_e(a)}</p></details>' for q, a in faqs
    )
    links = "".join(
        f'<article class="card"><div class="card-body"><span class="card-index">RELATED</span><h3>{_e(t)}</h3><p>{_e(n)}</p><a class="link" href="{u}">Read more</a></div></article>'
        for u, t, n in aida["related_links"]
    )
    return f'''<section class="section" id="quote"><div class="wrap split-copy">
      <div><p class="eyebrow">Action · start the quote</p><h2>Send the short brief and get a useful reply.</h2>
        <p>Every quotation from RigidLuxe starts with the same questions. Answer the ones you can — the rest can be settled on a call.</p>
        <ul class="check-list">{fields}</ul>
        <div class="hero-actions"><a class="btn" href="quote.html#rfq-form" data-cta-event="product_quote">Request a Quote</a><a class="btn gold" href="quote.html#rfq-form" data-cta-event="product_sample">Request a Sample</a><a class="btn secondary" href="{whatsapp}" target="_blank" rel="noopener" data-cta-event="product_whatsapp">WhatsApp Contact</a></div>
      </div>
      <div class="detail-card"><h3>What happens after you send it</h3><ol class="plain-list"><li>We check the brief and list anything missing.</li><li>We confirm the closest structure, board and insert direction.</li><li>We send a quotation with the cost drivers and the next step to a sample.</li></ol>
        <p class="ai-note">A reply is usually sent within one business day. Quotations are valid for 30 days and are confirmed against the final artwork.</p></div>
    </div></section>
    <section class="section white" id="faq"><div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Action · questions</p><h2>{_e(item["title"])} FAQ.</h2></div><p>Short answers to the questions buyers ask before the first sample.</p></div>
      <div class="faq-list">{faq_items}</div>
    </div></section>
    <section class="section" id="related"><div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Keep planning</p><h2>Related structures and guides.</h2></div><p>Compare the next structure or read the guide that answers the next question.</p></div>
      <div class="card-grid">{links}</div>
    </div></section>'''


def render(ctx, item, aida, hero_image=None):
    """Return the full AIDA HTML body for a structure page (without <main> shell)."""
    domain = ctx.get("DOMAIN", DOMAIN_FALLBACK).rstrip("/")
    whatsapp = ctx.get("WHATSAPP_LINK", "")
    moq = ctx.get("MOQ", "5,000")
    answer = {
        "title": item["title"],
        "tagline": item["tagline"],
        "answer_short": aida["answer_short"],
        "hero_caption": "Structure reference. Final board, wrap and fit are confirmed on a physical sample.",
    }
    img = hero_image or aida.get("hero_image") or item.get("image", "assets/images/hero-rigid-box-collection-concept.webp")
    alt = aida.get("hero_alt") or item.get("image_alt") or f"{item['title']} shown as a structure reference for custom rigid packaging"
    if aida.get("hero_caption"):
        answer["hero_caption"] = aida["hero_caption"]
    primary_href = "quote.html?product=" + item["title"].replace(" ", "%20") + "&box_style=" + item["title"].replace(" ", "%20") + "#rfq-form"
    parts = [
        _hero(img, alt, answer, aida["at_a_glance"], primary_href, whatsapp, domain),
        _gallery(aida["samples"], f"{item['title']} styles: real boxes, different finishes.", "Real finished boxes from the reference library. Every box can be re-wrapped and re-branded for your product."),
        _interest(item, aida),
        _why(item, aida),
        _compare(aida),
        _outcomes(aida),
        _specs(item, aida),
        _process(),
        _action(item, aida, whatsapp),
        f'''<section class="cta-band"><div class="wrap cta-inner"><div><h2>{_e(aida["cta_title"])}</h2><p>{_e(aida["cta_copy"])}</p></div><div class="cta-actions"><a class="btn gold" href="quote.html#rfq-form" data-cta-event="cta_quote">Request a Quote</a><a class="btn ghost" href="{whatsapp}" target="_blank" rel="noopener" data-cta-event="cta_whatsapp">WhatsApp Contact</a></div></div></section>''',
    ]
    crumbs = crumb_schema([("Home", f"{domain}/"), ("Rigid Boxes", f"{domain}/rigid-boxes.html"), (item["title"], f"{domain}/{item['slug']}")])
    schema = jsonld(crumbs) + jsonld(faq_schema(aida["faq"])) + jsonld(product_schema(item, aida, domain))
    return "\n".join(parts), schema
