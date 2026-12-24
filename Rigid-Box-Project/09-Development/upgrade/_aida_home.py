# -*- coding: utf-8 -*-
"""AIDA homepage renderer for RigidLuxe.

Attention -> split hero with direct answer, fact chips and primary CTA
Interest  -> ten structures, industry entry points
Desire    -> why choose RigidLuxe, stats, gallery, process steps
Action    -> buyer guides, FAQ, CTA band, quote checklist

SEO/GEO: Organization + WebSite + FAQPage + BreadcrumbList JSON-LD, one H1,
descriptive H2s, an extractable direct-answer paragraph and FAQ block.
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


def organization_schema(ctx):
    return {
        "@context": "https://schema.org", "@type": "Organization",
        "name": "RigidLuxe Packaging Co., Ltd.",
        "url": ctx["DOMAIN"] + "/",
        "logo": ctx["DOMAIN"] + "/assets/images/logo-rigidluxe.svg",
        "description": ctx["HOME"].get("answer_short", ""),
        "email": ctx.get("EMAIL", ""),
        "telephone": ctx.get("PHONE", ""),
        "contactPoint": {
            "@type": "ContactPoint",
            "contactType": "sales",
            "email": ctx.get("EMAIL", ""),
            "availableLanguage": ["English", "Chinese"],
        },
    }


def website_schema(ctx):
    return {
        "@context": "https://schema.org", "@type": "WebSite",
        "name": ctx["COMPANY"],
        "url": ctx["DOMAIN"] + "/",
        "inLanguage": "en",
        "publisher": {"@type": "Organization", "name": "RigidLuxe Packaging Co., Ltd."},
    }


def _hero(ctx, h):
    chips = "".join(f"<span>{_e(c)}</span>" for c in h["hero_chips"])
    return f'''<section class="page-hero split aida-hero" id="hero"><div class="wrap page-hero-grid">
      <div>
        <nav class="breadcrumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span>Custom rigid box manufacturer</span></nav>
        <p class="eyebrow">{_e(h["hero_eyebrow"])}</p>
        <h1>{_e(h["hero_h1"])}</h1>
        <p class="aida-lead">{_e(h["hero_lead"])}</p>
        <div class="direct-answer aida-answer"><p><strong>Direct answer:</strong> {_e(h["answer_short"])}</p></div>
        <div class="hero-chips">{chips}</div>
        <div class="hero-actions"><a class="btn" href="quote.html#rfq-form" data-cta-event="hero_quote">Get a Free Quote</a><a class="btn gold" href="quote.html?topic=sample#rfq-form" data-cta-event="hero_sample">Request a Sample</a><a class="btn secondary" href="{ctx['WHATSAPP_LINK']}" target="_blank" rel="noopener" data-cta-event="hero_whatsapp">WhatsApp Contact</a></div>
      </div>
      <figure class="page-visual"><img src="{h['hero_image']}" alt="{_e(h['hero_alt'])}" loading="eager" decoding="async" fetchpriority="high" style="width:100%;height:auto"><figcaption>{_e(h['hero_caption'])}</figcaption></figure>
    </div></section>'''


def _structures(h):
    cards = []
    for i, (name, slug, desc) in enumerate(h["structures"], 1):
        cards.append(
            f'<article class="card"><div class="card-body"><span class="card-index">Structure {i:02d}</span>'
            f'<h3>{_e(name)}</h3><p>{_e(desc)}</p><a class="link" href="{slug}">View structure →</a></div></article>'
        )
    return f'''<section class="section white" id="products"><div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Interest · rigid box structures</p><h2>{_e(h["structures_heading"])}</h2></div><p>{_e(h["structures_lead"])}</p></div>
      <div class="card-grid">{"".join(cards)}</div>
      <p style="margin:22px 0 0"><a class="btn secondary" href="rigid-boxes.html">Explore all rigid box structures</a></p>
    </div></section>'''


def _why(h):
    items = "".join(f'<div class="why-item"><h3>{_e(t)}</h3><p>{_e(c)}</p></div>' for t, c in h["why_items"])
    stats = "".join(f'<div class="stat"><strong>{_e(v)}</strong><span>{_e(l)}</span></div>' for v, l in h["stats"])
    return f'''<section class="section" id="why"><div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Desire · why RigidLuxe</p><h2>{_e(h["why_heading"])}</h2></div><p>{_e(h["why_lead"])}</p></div>
      <div class="why-grid">{items}</div>
      <div class="aida-stats">{stats}</div>
    </div></section>'''


def _gallery(h):
    figs = "".join(
        f'<figure class="gallery-tile square"><img src="assets/images/ref/{t[0]}" alt="{_e(t[1])}" loading="lazy" decoding="async"><figcaption>{_e(t[2])}</figcaption></figure>'
        for t in h["gallery_tiles"]
    )
    return f'''<section class="section white" id="gallery"><div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Desire · structure library</p><h2>{_e(h["gallery_heading"])}</h2></div><p>{_e(h["gallery_lead"])}</p></div>
      <div class="gallery-grid">{figs}</div>
      <p style="margin:22px 0 0"><a class="btn secondary" href="gallery.html">Open the full gallery</a></p>
    </div></section>'''


def _industries(h):
    cards = "".join(
        f'<article class="card"><div class="card-body"><span class="card-index">Industry</span><h3>{_e(t)}</h3><p>{_e(c)}</p><a class="link" href="{slug}">View industry →</a></div></article>'
        for t, slug, c in h["industries"]
    )
    return f'''<section class="section" id="industries"><div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Interest · by industry</p><h2>{_e(h["industries_heading"])}</h2></div><p>Each industry page explains the structure, insert and finish questions that matter for that product.</p></div>
      <div class="card-grid">{cards}</div>
      <p style="margin:22px 0 0"><a class="btn secondary" href="industries.html">View all industries</a></p>
    </div></section>'''


def _process(h):
    steps = "".join(
        f'<div class="process-step"><span class="num">{i:02d}</span><h3>{_e(t)}</h3><p>{_e(c)}</p></div>'
        for i, (t, c) in enumerate(h["process_steps"], 1)
    )
    return f'''<section class="section dark" id="process"><div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Desire · how it is made</p><h2>{_e(h["process_heading"])}</h2></div><p>{_e(h["process_lead"])}</p></div>
      <div class="process-grid">{steps}</div>
      <p style="margin:24px 0 0"><a class="btn gold" href="how-to-order.html">See the ordering process</a></p>
    </div></section>'''


def _guides(h):
    cards = "".join(
        f'<article class="card"><div class="card-body"><span class="card-index">Guide</span><h3>{_e(t)}</h3><p>{_e(c)}</p><a class="link" href="{slug}">Read guide →</a></div></article>'
        for t, slug, c in h["buyer_guides"]
    )
    return f'''<section class="section white" id="guides"><div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Action · buyer guides</p><h2>{_e(h["buyer_guides_heading"])}</h2></div><p>Short guides that answer the questions buyers ask before the first quotation.</p></div>
      <div class="card-grid">{cards}</div>
      <p style="margin:22px 0 0"><a class="btn secondary" href="guides.html">All buying guides</a></p>
    </div></section>'''


def _faq(h):
    items = "".join(
        f'<details class="faq-item"><summary>{_e(q)}</summary><p>{_e(a)}</p></details>'
        for q, a in h["faq"]
    )
    return f'''<section class="section" id="faq"><div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Action · FAQ</p><h2>Questions buyers ask first.</h2></div><p>These are planning answers. Final MOQ, price, sample fee and lead time are confirmed for your exact brief.</p></div>
      <div class="faq-list">{items}</div>
    </div></section>'''


def _cta(h, whatsapp):
    return f'''<section class="cta-band" id="quote-cta"><div class="wrap cta-inner"><div><h2>{_e(h["cta_title"])}</h2><p>{_e(h["cta_copy"])}</p></div><div class="cta-actions"><a class="btn gold" href="quote.html#rfq-form" data-cta-event="footer_quote">Request a Quote</a><a class="btn ghost" href="quote.html?topic=sample#rfq-form" data-cta-event="footer_sample">Request a Sample</a><a class="btn ghost" href="{whatsapp}" target="_blank" rel="noopener" data-cta-event="footer_whatsapp">WhatsApp Contact</a></div></div></section>'''


def render(ctx, home):
    """Return (body_html, extra_head_schema) for index.html."""
    domain = ctx["DOMAIN"]
    schema = (
        jsonld(crumb_schema([("Home", f"{domain}/")]))
        + jsonld(faq_schema(home["faq"]))
        + jsonld(organization_schema(ctx))
        + jsonld(website_schema(ctx))
    )
    parts = [
        _hero(ctx, home),
        _structures(home),
        _why(home),
        _gallery(home),
        _industries(home),
        _process(home),
        _guides(home),
        _faq(home),
        _cta(home, ctx["WHATSAPP_LINK"]),
    ]
    return "\n".join(parts), schema
