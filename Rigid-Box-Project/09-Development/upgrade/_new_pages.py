# -*- coding: utf-8 -*-
"""Render new pages for the 2026-12 upgrade. All functions take a `ctx` dict of helpers from build_site.py."""

import html
import json

# ---- AIDA product pages (2026-12) -------------------------------------------
# _data_aida.py holds the original copy for the 7 core structures; _aida_page.py
# renders the shared AIDA layout. Re-exported here so build_site.py can use it
# through the same _NP module.
try:
    import _data_aida as _AIDA_DATA
    AIDA_COPY = _AIDA_DATA.AIDA
except Exception:  # pragma: no cover - build still works without the copy file
    AIDA_COPY = {}

CO_JSON = None


def _j(obj):
    return json.dumps(obj, ensure_ascii=False)


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, indent=None) + '</script>'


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


def faq_list(faqs):
    rows = "".join(f'<details class="faq-item"><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in faqs)
    return f'<div class="faq-list">{rows}</div>'


def link_cards(items, index_label="RELATED"):
    cards = []
    for slug, title, text in items:
        cards.append(f'<article class="card"><div class="card-body"><span class="card-index">{index_label}</span><h3>{html.escape(title)}</h3><p>{html.escape(text)}</p><a class="link" href="{slug}">Read more</a></div></article>')
    return '<div class="card-grid">' + "".join(cards) + '</div>'


def structure_page(ctx, item):
    """Render a newer box-structure page. Uses the shared AIDA layout when copy exists."""
    aida = AIDA_COPY.get(item["slug"])
    if aida:
        import _aida_page
        body, schema = _aida_page.render(ctx, item, aida)
        _t = item["title"]
        _tl = aida.get("meta_title") or (_t + " | Custom Rigid Box Structure | RigidLuxe Packaging")
        _md = aida.get("meta_desc") or f"{_t} from RigidLuxe. Custom premium rigid packaging with MOQ from {ctx['MOQ']} units."
        return ctx["page_shell"](_tl, _md, item["slug"], body, og_type="product", extra_head=schema)
    page_shell, page_grid_hero, cta_band, MOQ, WHATSAPP_LINK, DOMAIN = (
        ctx["page_shell"], ctx["page_grid_hero"], ctx["cta_band"], ctx["MOQ"], ctx["WHATSAPP_LINK"], ctx["DOMAIN"])
    best = "".join(f"<li>{html.escape(x)}</li>" for x in item["best_for"])
    benefits = "".join(f"<li>{html.escape(x)}</li>" for x in item["benefits"])
    specs = "".join(f"<tr><th>{html.escape(k)}</th><td>{html.escape(v)}</td></tr>" for k, v in item["specs"])
    faqs = item["faq"]
    related_items = []
    for slug in item["related"]:
        label = slug.replace(".html", "").replace("-", " ").title()
        related_items.append((slug, label, "Related structure or application page."))
    crumbs = [("Home", f"{DOMAIN}/"), ("Rigid Boxes", f"{DOMAIN}/rigid-boxes.html"), (item["title"], f"{DOMAIN}/{item['slug']}")]
    schema = jsonld(crumb_schema(crumbs)) + jsonld(faq_schema(faqs)) + jsonld({
        "@context": "https://schema.org", "@type": "Product",
        "name": item["title"], "description": item["tagline"],
        "brand": {"@type": "Brand", "name": "RigidLuxe"},
        "category": "Rigid boxes", "url": f"{DOMAIN}/{item['slug']}",
        "offers": {"@type": "Offer", "availability": "https://schema.org/InStock", "priceCurrency": "USD",
                   "price": "0", "priceValidUntil": "2027-12-31", "url": f"{DOMAIN}/quote.html"},
    })
    body = f'''{page_grid_hero(item["eyebrow"], item["title"], item["tagline"], "Products", item["image"], item["image_alt"], [f"MOQ from {MOQ} units", "Custom structure & finish", "OEM / ODM support"])}
    <section class="section white"><div class="wrap split-copy"><div><p class="eyebrow">Overview</p><h2>Design the structure around your product.</h2><p>{html.escape(item["intro"])}</p><p>{html.escape(item["buyer_note"])}</p><div class="hero-actions"><a class="btn" href="quote.html#rfq-form" data-cta-event="product_quote">Request a Quote</a><a class="btn gold" href="quote.html#rfq-form" data-cta-event="product_sample">Request a Sample</a><a class="btn secondary" href="{WHATSAPP_LINK}" target="_blank" rel="noopener" data-cta-event="product_whatsapp">Discuss Your Packaging Project</a></div></div><div class="detail-card"><h3>Best suited for</h3><ul class="plain-list">{best}</ul></div></div></section>
    <section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Why this structure</p><h2>Practical reasons buyers choose it.</h2></div><p>Final structure, board and finish must be confirmed on a physical sample for your exact product.</p></div><ul class="feature-list">{benefits}</ul></div></section>
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Specification planning</p><h2>What to confirm before sampling.</h2></div><p>These are planning fields, not fixed production guarantees. Send the product details for a feasibility review.</p></div><table class="capability-table"><tbody>{specs}</tbody></table></div></section>
    <section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">FAQ</p><h2>Questions for this box style.</h2></div><p>Answers below are general planning guidance. Exact MOQ, sample fee, price and lead time require a project-specific confirmation.</p></div>{faq_list(faqs)}</div></section>
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Related pages</p><h2>Keep planning.</h2></div><p>Compare the next structure or application page.</p></div>{link_cards(related_items)}</div></section>
    {cta_band("Ready to review this rigid box style?", "Send your size, quantity, artwork and destination. The first reply will identify missing inputs and the next practical step.")}'''
    _t = item["title"]
    _tl = _t + " | Custom Rigid Box Structure | RigidLuxe Packaging"
    if len(_tl) < 30:
        _tl = _t + " | Custom Rigid Box Structure & Factory | RigidLuxe Packaging"
    return page_shell(_tl, f'{_t} from RigidLuxe. Custom premium rigid packaging with MOQ from {MOQ} units. Request a quote, sample or WhatsApp review.', item["slug"], body, og_type="website", extra_head=schema)


def industry_page(ctx, item):
    page_shell, page_grid_hero, cta_band, MOQ, WHATSAPP_LINK, DOMAIN = (
        ctx["page_shell"], ctx["page_grid_hero"], ctx["cta_band"], ctx["MOQ"], ctx["WHATSAPP_LINK"], ctx["DOMAIN"])
    best = "".join(f"<li>{html.escape(x)}</li>" for x in item["best_for"])
    benefits = "".join(f"<li>{html.escape(x)}</li>" for x in item["benefits"])
    specs = "".join(f"<tr><th>{html.escape(k)}</th><td>{html.escape(v)}</td></tr>" for k, v in item["specs"])
    faqs = item["faq"]
    related_items = [(s, s.replace(".html", "").replace("-", " ").title(), "Related structure or application page.") for s in item["related"]]
    crumbs = [("Home", f"{DOMAIN}/"), ("By Industry", f"{DOMAIN}/industries.html"), (item["title"], f"{DOMAIN}/{item['slug']}")]
    schema = jsonld(crumb_schema(crumbs)) + jsonld(faq_schema(faqs))
    body = f'''{page_grid_hero(item["eyebrow"], item["title"], item["tagline"], "Industries", item["image"], item["image_alt"], [f"MOQ from {MOQ}", "Custom inserts", "Export packing planning"])}
    <section class="section white"><div class="wrap two-col"><div><p class="eyebrow">What matters</p><h2>Build the pack for the product and the way it is sold.</h2><p>{html.escape(item["intro"])}</p><p>{html.escape(item["buyer_note"])}</p><h3>Best suited for</h3><ul class="check-list">{best}</ul></div><div class="detail-card"><h3>Why buyers choose it</h3><ul class="plain-list">{benefits}</ul></div></div></section>
    <section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Specification planning</p><h2>What to confirm before sampling.</h2></div><p>These are planning fields, not fixed production guarantees.</p></div><table class="capability-table"><tbody>{specs}</tbody></table></div></section>
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">FAQ</p><h2>Common questions for this market.</h2></div><p>These are general planning answers; the factory should confirm the final specification.</p></div>{faq_list(faqs)}</div></section>
    <section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Related pages</p><h2>Connect industry needs to a structure.</h2></div><p>Choose a structure and insert direction, then send the brief for feasibility review.</p></div>{link_cards(related_items)}</div></section>
    {cta_band("Have a packaging brief for this market?", "Share the product, quantity, destination and any reference image so we can recommend a practical next step.")}'''
    _t = item["title"]
    _tl = _t + " | Custom Rigid Box Packaging Solutions | RigidLuxe"
    if len(_tl) < 30:
        _tl = _t + " | Custom Rigid Box Packaging Solutions | RigidLuxe"
    return page_shell(_tl, f'{_t} from RigidLuxe. Custom rigid packaging with MOQ from {MOQ} units. Send your brief for quotation or sample review.', item["slug"], body, extra_head=schema)


def materials_library_page(ctx, swatches):
    """Materials & Accessories & Finishes Library page (Table 7)."""
    page_shell, page_hero, cta_band, MOQ, WHATSAPP_LINK, DOMAIN = (
        ctx["page_shell"], ctx["page_hero"], ctx["cta_band"], ctx["MOQ"], ctx["WHATSAPP_LINK"], ctx["DOMAIN"])
    groups = {}
    for s in swatches:
        groups.setdefault(s["group"], []).append(s)
    parts = []
    for g in ["Greyboard", "Wrap paper", "Lamination & surface", "Inserts & accessories"]:
        cards = []
        for s in groups.get(g, []):
            cost_stars = "●" * s["cost"] + "○" * (5 - s["cost"])
            stock_note = "Stock: confirm with factory" if s["stock"] == "confirm" else s["stock"]
            concept_note = "<p class=\"swatch-note\">Concept rendering — actual swatch appearance varies by paper and light.</p>" if s["image"].startswith("assets/images/sample-") else ""
            cards.append(f'''<article class="card swatch-card" id="{s["code"].lower()}">
  <div class="swatch-thumb"><img src="{s["image"]}" alt="{html.escape(s["name"], quote=True)} swatch reference" loading="lazy"></div>{concept_note}
  <div class="card-body">
    <span class="card-index">{s["code"]}</span>
    <h3>{html.escape(s["name"])}</h3>
    <p>{html.escape(s["what"])}</p>
    <p class="swatch-best"><strong>Best for:</strong> {html.escape(s["best_for"])}</p>
    <ul class="plain-list small"><li><strong>Pros:</strong> {" · ".join(html.escape(x) for x in s["pros"])}</li><li><strong>Cons:</strong> {" · ".join(html.escape(x) for x in s["cons"])}</li></ul>
    <p class="swatch-meta"><span>Relative cost: {cost_stars}</span><span>{html.escape(s["moq"])}</span><span>{stock_note}</span></p>
    <a class="link" href="quote.html?swatch={s["code"]}&product={html.escape(s["name"], quote=True)}#rfq-form" data-cta-event="swatch_request">Request a Swatch</a>
  </div>
</article>''')
        parts.append(f'<div class="swatch-group"><h3 class="swatch-group-title">{html.escape(g)}</h3><div class="card-grid">{ "".join(cards) }</div></div>')

    schema = jsonld(crumb_schema([("Home", f"{DOMAIN}/"), ("Customization", f"{DOMAIN}/materials-and-finishes.html"), ("Materials & Finishes Library", f"{DOMAIN}/materials-library.html")]))
    faq_items = [(s["faq"][0], s["faq"][1]) for s in swatches[:10]]
    body = f'''{page_hero("Materials & finishes library", "Materials & Finishes Library", "Board, wrap paper, surface finishes, inserts and accessories with a swatch code, relative cost guide and sample note. Use the code to request the actual swatch.", "Materials & Finishes Library")}
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">How to use this library</p><h2>Each swatch has a code. Tell us the code.</h2></div><p>Relative cost uses five levels (● lowest to ●●●●● highest) as a planning guide, not a quote. Stock status must be confirmed with the factory before a swatch is sent.</p></div>
    <div class="gallery-grid compact">
      <figure class="gallery-tile small"><img src="assets/images/paperboard-board-samples.webp" alt="Greyboard samples in different weights" loading="lazy"><figcaption>Greyboard thickness comparison</figcaption></figure>
      <figure class="gallery-tile small"><img src="assets/images/wrap-papers-samples.webp" alt="Wrap paper samples in different colours and textures" loading="lazy"><figcaption>Wrap paper comparison</figcaption></figure>
      <figure class="gallery-tile small"><img src="assets/images/finish-surface-finishes.webp" alt="Surface finish sample board with foil and emboss" loading="lazy"><figcaption>Finish comparison under side light</figcaption></figure>
    </div>
    <p class="table-note">Note: grammage (gsm) and measured thickness (mm) are different figures. Greyboard and paper swatches are recorded by gsm today; measured caliper is confirmed when the physical swatch is checked with the factory.</p>
    </div></section>
    <section class="section"><div class="wrap">{ "".join(parts) }</div></section>
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Swatch FAQ</p><h2>Questions about the swatches.</h2></div><p>The answers below are planning guidance. Confirm the exact material with the physical swatch.</p></div>{faq_list(faq_items)}</div></section>
    {cta_band("Want to feel the material before you decide?", "Request a swatch by code. We will confirm stock and send the physical sample for your review.")}'''
    return page_shell("Materials & Finishes Library: Board, Foil, Inserts | RigidLuxe", "Materials and finishes library for custom rigid boxes: greyboard, wrap paper, lamination, foil, emboss, spot UV, inserts and accessories with swatch codes. Request a swatch.", "materials-library.html", body, extra_head=schema)


def cost_centre_page(ctx, topics, example):
    page_shell, page_hero, cta_band, MOQ, WHATSAPP_LINK, DOMAIN = (
        ctx["page_shell"], ctx["page_hero"], ctx["cta_band"], ctx["MOQ"], ctx["WHATSAPP_LINK"], ctx["DOMAIN"])
    toc = "".join(f'<li><a href="#{t["anchor"]}">{html.escape(t["title"])}</a></li>' for t in topics)
    sections = []
    for t in topics:
        paras = "".join(f"<p>{html.escape(p)}</p>" for p in t["body"])
        sections.append(f'''<section class="section {"white" if topics.index(t) % 2 == 0 else ""}" id="{t["anchor"]}">
  <div class="wrap article-column">
    <p class="eyebrow">Cost topic</p>
    <h2>{html.escape(t["title"])}</h2>
    <div class="direct-answer"><p>{html.escape(t["direct"])}</p></div>
    {paras}
    <p class="ai-note">{html.escape(t["note"])}</p>
  </div>
</section>''')
    tiers = "".join(f"<tr><td>{label}</td><td>US${val:0.2f}</td></tr>" for label, val in example["tiers"])
    calc = f'''<section class="section white" id="cost-example"><div class="wrap article-column">
    <p class="eyebrow">Worked example</p><h2>How the unit price is modelled</h2>
    <div class="calc-example"><p><strong>{html.escape(example["formula"])}</strong></p><p>{html.escape(example["example"])}</p></div>
    <table class="article-table"><thead><tr><th>Quantity</th><th>Unit price (modelled)</th></tr></thead><tbody>{tiers}</tbody></table>
    <p class="ai-note">Illustrative modelling only, not a quotation. Variable cost US$2.00 per unit and one-time tooling US$300 are example figures. Real prices depend on structure, size, finish, insert and quantity.</p>
  </div></section>'''
    schema = jsonld(crumb_schema([("Home", f"{DOMAIN}/"), ("Resources", f"{DOMAIN}/guides.html"), ("Rigid Box Cost & Pricing", f"{DOMAIN}/rigid-box-cost-pricing.html")]))
    body = f'''{page_hero("Cost & pricing", "Rigid Box Cost & Pricing", "What moves the price of a custom rigid box: structure, finish, insert, tooling and quantity — plus a worked example that shows how the unit price is modelled.", "Cost & Pricing")}
    <section class="section white"><div class="wrap"><nav class="article-toc" aria-label="On this page"><h2>On this page</h2><ol>{toc}</ol></nav></div></section>
    {"".join(sections)}
    {calc}
    {cta_band("Want a cost model for your box?", "Send the size, structure, finish, insert and quantity. We will confirm the cost drivers and the next quoting step.")}'''
    return page_shell("Rigid Box Cost & Pricing | RigidLuxe", "Custom rigid box cost and pricing guide: how much rigid boxes cost, magnetic box cost, pricing for 500 / 1,000 / 5,000 units, how to reduce costs, tooling costs and shipping cost.", "rigid-box-cost-pricing.html", body, extra_head=schema)


def shipping_centre_page(ctx, topics):
    page_shell, page_hero, cta_band, MOQ, WHATSAPP_LINK, DOMAIN = (
        ctx["page_shell"], ctx["page_hero"], ctx["cta_band"], ctx["MOQ"], ctx["WHATSAPP_LINK"], ctx["DOMAIN"])
    cards = []
    for anchor, title, text in topics:
        cards.append(f'<article class="card"><div class="card-body"><span class="card-index">{html.escape(anchor.split("-")[-1].upper())}</span><h3>{html.escape(title)}</h3><p>{html.escape(text)}</p><a class="link" href="#{anchor}">Read</a></div></article>')
    sections = []
    for anchor, title, text in topics:
        sections.append(f'<section class="section {"white" if topics.index((anchor, title, text)) % 2 == 0 else ""}" id="{anchor}"><div class="wrap article-column"><p class="eyebrow">Shipping topic</p><h2>{html.escape(title)}</h2><p>{html.escape(text)}</p></div></section>')
    schema = jsonld(crumb_schema([("Home", f"{DOMAIN}/"), ("Services", f"{DOMAIN}/services.html"), ("Shipping & Delivery", f"{DOMAIN}/shipping-delivery.html")]))
    body = f'''{page_hero("Shipping & delivery", "Shipping & Delivery", "Plan rigid box freight before you approve the sample: international shipping process, 40HQ loading, flat-packed vs assembled, reducing volume, EXW / FOB / DDP scope and CBM.", "Shipping & Delivery")}
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Six shipping topics</p><h2>Start with the carton and the Incoterm.</h2></div><p>Freight is charged by chargeable weight and volume, so carton size and packing method matter as much as the box price.</p></div><div class="card-grid">{ "".join(cards) }</div><div class="calc-example"><p><strong>CBM calculator:</strong> 总 CBM = 长 × 宽 × 高 × 箱数 ÷ 1,000,000 (cm). Use the on-site calculator on the <a href="packaging-shipping-tools.html#cbm">Shipping Tools</a> page.</p></div></div></section>
    { "".join(sections) }
    {cta_band("Not sure how much a container will hold?", "Send your carton size and quantity. We can model the CBM and suggest a collapsible structure if freight volume matters.")}'''
    return page_shell("Shipping & Delivery: 40HQ Loading, CBM & Incoterms | RigidLuxe", "Rigid box shipping and delivery planning: international shipping process, 40HQ loading, flat-packed vs assembled magnetic boxes, reducing volume, EXW/FOB/DDP scope and CBM.", "shipping-delivery.html", body, extra_head=schema)


def tools_page(ctx):
    """Shipping tools page with CBM calculator (acceptance: 1,001 pcs / 20 per carton / 60×40×30 cm -> 51 cartons, 3.672 m3; mm gives same)."""
    page_shell, page_hero, cta_band, MOQ, WHATSAPP_LINK, DOMAIN = (
        ctx["page_shell"], ctx["page_hero"], ctx["cta_band"], ctx["MOQ"], ctx["WHATSAPP_LINK"], ctx["DOMAIN"])
    dom = DOMAIN
    schema = jsonld(crumb_schema([("Home", f"{dom}/"), ("Resources", f"{dom}/guides.html"), ("Shipping Tools", f"{dom}/packaging-shipping-tools.html")]))
    tool = r'''
<div class="cbm-tool" id="cbm">
  <div class="cbm-grid">
    <div><label for="cbm-qty">Order quantity (pcs)</label><input id="cbm-qty" type="number" min="1" step="1" value="1001" inputmode="numeric"></div>
    <div><label for="cbm-per">Pieces per carton</label><input id="cbm-per" type="number" min="1" step="1" value="20" inputmode="numeric"></div>
    <div><label for="cbm-l">Carton length</label><input id="cbm-l" type="number" min="0" step="any" value="60"></div>
    <div><label for="cbm-w">Carton width</label><input id="cbm-w" type="number" min="0" step="any" value="40"></div>
    <div><label for="cbm-h">Carton height</label><input id="cbm-h" type="number" min="0" step="any" value="30"></div>
    <div><label for="cbm-unit">Unit</label><select id="cbm-unit"><option value="cm">cm (centimetres)</option><option value="mm">mm (millimetres)</option></select></div>
    <div><label for="cbm-gw">Gross weight per carton (kg, optional)</label><input id="cbm-gw" type="number" min="0" step="any" value=""></div>
    <div><label for="cbm-extra">Mixed carton line (optional: qty, pcs/carton, L, W, H, unit)</label><input id="cbm-extra" type="text" placeholder="e.g. 1000, 10, 50, 40, 30, cm"></div>
  </div>
  <div class="cbm-actions"><button class="btn" type="button" id="cbm-calc">Calculate CBM</button><button class="btn secondary" type="button" id="cbm-reset">Reset</button><a class="btn secondary" id="cbm-to-quote" href="quote.html#rfq-form">Send this CBM with my inquiry</a></div>
  <div class="cbm-result" id="cbm-result" role="status" aria-live="polite">Enter values and press Calculate CBM.</div>
  <p class="ai-note">CBM 计算按清单逐行进行：外箱数 = ⌈订单数量 ÷ 每箱件数⌉。尾箱数量决定最后一箱的装箱数；如果尾箱尺寸不同，请用「Mixed carton line」另起一行记录（qty, pcs/carton, L, W, H, unit）。mm 与 cm 结果一致。计算结果为装箱体积，不含 freight 报价。</p>
</div>
'''
    body = f'''{page_hero("Shipping tools", "Shipping Tools & CBM Calculator", "Calculate carton count and cubic metres from order quantity, pieces per carton and carton dimensions. Use the result to estimate chargeable weight and container load.", "Shipping Tools")}
    <section class="section white"><div class="wrap article-column">{tool}</div></section>
    <section class="section"><div class="wrap article-column"><div class="direct-answer"><p><strong>Direct answer:</strong> Carton CBM = length × width × height × carton count ÷ 1,000,000 when dimensions are in cm. Carton count = ⌈order quantity ÷ pieces per carton⌉. With 1,001 pcs and 20 pcs per carton, the answer is 51 cartons, and 60 × 40 × 30 cm gives 3.672 m³.</p></div>
      <h2>Worked acceptance example</h2>
      <table class="article-table"><thead><tr><th>Input</th><th>Value</th></tr></thead><tbody>
        <tr><td>Order quantity</td><td>1,001 pcs</td></tr><tr><td>Pieces per carton</td><td>20 pcs</td></tr><tr><td>Carton size</td><td>60 × 40 × 30 cm (600 × 400 × 300 mm)</td></tr><tr><td>Cartons</td><td>⌈1001 ÷ 20⌉ = 51</td></tr><tr><td>Volume per carton</td><td>0.072 m³</td></tr><tr><td>Total CBM</td><td>51 × 0.072 = 3.672 m³</td></tr>
      </tbody></table>
      <p class="table-note">The calculator uses the same formula. mm and cm inputs produce the same result because mm is converted to cm before the calculation.</p>
    </div></section>
    <section class="section white"><div class="wrap article-column"><h2>How the calculator handles edge cases</h2><ul class="check-list"><li>Empty, zero or negative numbers are rejected with a clear message.</li><li>Wrong unit is reported, not guessed.</li><li>Cartons are rounded up; a part-filled tail carton is still a carton.</li><li>Mixed carton sizes are entered line by line with the Mixed carton line field.</li><li>Gross weight is optional and, if given, is multiplied by carton count.</li></ul></div></section>
    {cta_band("Need a loading plan for a 40HQ?", "Send your carton size and quantity. We can model the CBM and the container load.")}'''
    script = r'''<script>
(function(){
  var ids=["cbm-qty","cbm-per","cbm-l","cbm-w","cbm-h","cbm-unit","cbm-gw","cbm-extra"];
  var out=document.getElementById("cbm-result");
  if(!out) return;
  function num(id){var e=document.getElementById(id);return e?parseFloat(e.value):NaN;}
  function conv(v,u){if(u==="mm") return v/10; return v;}
  function fmt(n){return (Math.round(n*1000)/1000).toString();}
  function calc(){
    var qty=num("cbm-qty"),per=num("cbm-per"),l=num("cbm-l"),w=num("cbm-w"),h=num("cbm-h"),gw=num("cbm-gw"),unit=document.getElementById("cbm-unit").value;
    var errs=[];
    if(!isFinite(qty)||qty<=0) errs.push("Order quantity must be a positive number.");
    if(!isFinite(per)||per<=0) errs.push("Pieces per carton must be a positive number.");
    if(!isFinite(l)||l<=0||!isFinite(w)||w<=0||!isFinite(h)||h<=0) errs.push("Carton length, width and height must be positive numbers.");
    if(["cm","mm"].indexOf(unit)===-1) errs.push("Unit must be cm or mm.");
    if(errs.length){out.innerHTML="<span style='color:#b71c1c'>"+errs.join(" ")+"</span>";return;}
    var cartons=Math.ceil(qty/per);
    var lcm=l,wcm=w,hcm=h;
    if(unit==="mm"){lcm=l/10;wcm=w/10;hcm=h/10;}
    var perCbm=lcm*wcm*hcm/1000000;
    var total=cartons*perCbm;
    var msg="<strong>"+cartons+" cartons</strong> at "+fmt(per)+" pcs per carton (tail carton: "+((qty%per)||per)+" pcs).<br>Volume per carton: "+fmt(perCbm)+" m³. <strong>Total CBM: "+fmt(total)+" m³</strong>.";
    if(isFinite(gw)&&gw>0) msg+="<br>Gross weight: "+fmt(gw)+" kg/carton, total "+fmt(gw*cartons)+" kg.";
    var extra=document.getElementById("cbm-extra").value.trim();
    if(extra){
      var p=extra.split(",").map(function(s){return s.trim();});
      if(p.length>=6){
        var q=parseFloat(p[0]),pc=parseFloat(p[1]),el=parseFloat(p[2]),ew=parseFloat(p[3]),eh=parseFloat(p[4]),eu=p[5];
        if(isFinite(q)&&q>0&&isFinite(pc)&&pc>0&&isFinite(el)&&el>0&&isFinite(ew)&&ew>0&&isFinite(eh)&&eh>0&&["cm","mm"].indexOf(eu)>=0){
          var ec=Math.ceil(q/pc),ef=eu==="mm"?0.1:1,eper=(el*ef)*(ew*ef)*(eh*ef)/1000000,ecbm=ec*eper;
          msg+="<br>Extra line: "+ec+" cartons, "+fmt(ecbm)+" m³. <strong>Grand total: "+fmt(total+ecbm)+" m³</strong>.";
        }else{msg+="<br><span style='color:#b71c1c'>Extra line format: qty, pcs/carton, L, W, H, unit (cm or mm).</span>";}
      }else{msg+="<br><span style='color:#b71c1c'>Extra line needs 6 values: qty, pcs/carton, L, W, H, unit.</span>";}
    }
    out.innerHTML=msg;
    window.__cbmTotal=total;
  }
  document.getElementById("cbm-calc").addEventListener("click",calc);
  document.getElementById("cbm-reset").addEventListener("click",function(){
    document.getElementById("cbm-qty").value=1001;document.getElementById("cbm-per").value=20;
    document.getElementById("cbm-l").value=60;document.getElementById("cbm-w").value=40;document.getElementById("cbm-h").value=30;
    document.getElementById("cbm-unit").value="cm";document.getElementById("cbm-gw").value="";document.getElementById("cbm-extra").value="";
    out.innerHTML="Enter values and press Calculate CBM.";
  });
  calc();
  var cq=document.getElementById("cbm-to-quote");
  if(cq){cq.addEventListener("click",function(e){
    e.preventDefault();
    var t=(window.__cbmTotal||0).toFixed(3);
    var qty=document.getElementById("cbm-qty").value,per=document.getElementById("cbm-per").value,l=document.getElementById("cbm-l").value,w=document.getElementById("cbm-w").value,h=document.getElementById("cbm-h").value,unit=document.getElementById("cbm-unit").value;
    location.href="quote.html?cbm="+encodeURIComponent(t)+"&qty="+encodeURIComponent(qty)+"&pack="+encodeURIComponent(qty+" pcs, "+per+" per carton, "+l+"x"+w+"x"+h+" "+unit)+"#rfq-form";
  });}
})();
</script>'''
    return page_shell("Shipping Tools & CBM Calculator | RigidLuxe", "Free CBM calculator for rigid box cartons: carton count, cubic metres and gross weight. Includes the 1,001 pcs / 20 per carton / 60×40×30 cm acceptance example.", "packaging-shipping-tools.html", body, extra_script=script, extra_head=schema)


def contact_page(ctx):
    page_shell, page_hero, cta_band, MOQ, WHATSAPP_LINK, DOMAIN, EMAIL, PHONE, ADDRESS = (
        ctx["page_shell"], ctx["page_hero"], ctx["cta_band"], ctx["MOQ"], ctx["WHATSAPP_LINK"], ctx["DOMAIN"], ctx["EMAIL"], ctx["PHONE"], ctx["ADDRESS"])
    schema = jsonld({
        "@context": "https://schema.org", "@type": "ContactPage",
        "name": "Contact RigidLuxe", "url": f"{DOMAIN}/contact.html",
        "mainEntity": {"@type": "Organization", "name": "RigidLuxe Packaging Co., Ltd.", "email": EMAIL, "telephone": PHONE,
                       "address": {"@type": "PostalAddress", "streetAddress": ADDRESS, "addressCountry": "CN"}},
    })
    body = f'''{page_hero("Contact", "Contact RigidLuxe", "Send your packaging brief by form, email, WhatsApp or phone. MOQ from 5,000 units. We reply with the next feasibility or quotation step.", "Contact Us")}
    <section class="section white"><div class="wrap two-col"><div><h2>Talk to the factory</h2><p>Send the product, size, quantity, artwork status and destination. The more complete the brief, the faster the useful reply.</p><ul class="check-list"><li>WhatsApp: <a href="{WHATSAPP_LINK}">{PHONE}</a></li><li>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Address: {html.escape(ADDRESS)}</li></ul><div class="hero-actions"><a class="btn" href="quote.html#rfq-form" data-cta-event="contact_quote">Get a Free Quote</a><a class="btn gold" href="{WHATSAPP_LINK}" target="_blank" rel="noopener" data-cta-event="contact_whatsapp">Chat on WhatsApp</a></div></div><div class="detail-card"><h3>What happens next</h3><ol class="plain-list"><li>We review the brief and list missing inputs.</li><li>We confirm the feasible structure and sample brief.</li><li>We send a quotation with cost drivers and tooling lines.</li></ol><p class="ai-note">All contact details are the ones supplied by the factory. Company registration, phone and address are being verified and will be updated in the trust block once confirmed.</p></div></div></section>
    {cta_band("Prefer to send files?", "Use the quote form to upload artwork or reference images with your brief.")}'''
    return page_shell("Contact RigidLuxe Packaging | Get a Rigid Box Quote", "Contact RigidLuxe Packaging: WhatsApp, email and quote form for custom rigid box inquiries. MOQ from 5,000 units.", "contact.html", body, extra_head=schema)


def factory_tour_page(ctx):
    page_shell, page_hero, cta_band, MOQ, WHATSAPP_LINK, DOMAIN = (
        ctx["page_shell"], ctx["page_hero"], ctx["cta_band"], ctx["MOQ"], ctx["WHATSAPP_LINK"], ctx["DOMAIN"])
    steps = [
        ("Office & showroom", "Where briefs are reviewed and samples are shown."),
        ("Raw material store", "Greyboard, wrap paper and inserts held before production."),
        ("Board cutting & V-grooving", "Greyboard is cut to panel size and V-grooved for clean corners."),
        ("Printing", "Sheet-fed offset printing for the wrap paper."),
        ("Lamination & finishing", "Matte, gloss or soft-touch film; foil, emboss and spot UV."),
        ("Die-cutting & wrapping", "Wrapped panels are die-cut and hand-wrapped around the board."),
        ("Assembly & magnets", "Box bodies assembled; magnets set into the flap and wall."),
        ("Insert & final check", "Insert fitted, box checked against the approved sample, then packed."),
    ]
    cards = "".join(f'<div class="process-step"><span class="num">{i+1:02d}</span><h3>{html.escape(t)}</h3><p>{html.escape(d)}</p></div>' for i, (t, d) in enumerate(steps))
    schema = jsonld(crumb_schema([("Home", f"{DOMAIN}/"), ("Our Factory", f"{DOMAIN}/factory.html"), ("Factory Tour", f"{DOMAIN}/factory-tour.html")]))
    body = f'''{page_hero("Factory tour", "Factory Tour", "A step-by-step walkthrough of how a rigid box is made, from raw board to packed carton. Equipment and timing are confirmed per project.", "Factory Tour")}
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Production walkthrough</p><h2>From raw board to packed box.</h2></div><p>This is the typical rigid box workflow. The actual route for your box is confirmed with the quotation and sample.</p></div><div class="process-grid light">{cards}</div></div></section>
    <section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Factory video</p><h2>Video tour is being prepared.</h2></div><p>Factory video footage is pending. The planned clip list is on the Factory Videos page. Until real footage is available, this module is shown without a video player.</p></div><p><a class="btn secondary" href="factory-videos.html">See the video plan</a></p></div></section>
    {cta_band("Want to see the factory for real?", "Ask for a video call or factory visit arrangement. We will confirm what can be shown and when.")}'''
    return page_shell("Inside Our Rigid Box Factory: Facility Tour | RigidLuxe", "RigidLuxe factory tour: office, raw material store, board cutting, V-grooving, printing, finishing, die-cutting, assembly and final check.", "factory-tour.html", body, extra_head=schema)


def equipment_page(ctx):
    page_shell, page_hero, cta_band, MOQ, WHATSAPP_LINK, DOMAIN = (
        ctx["page_shell"], ctx["page_hero"], ctx["cta_band"], ctx["MOQ"], ctx["WHATSAPP_LINK"], ctx["DOMAIN"])
    rows = [
        ("Board cutting", "Greyboard cut to panel size", "Confirm model and count"),
        ("V-grooving", "Clean corners on greyboard", "Confirm model and count"),
        ("Sheet-fed printing", "Wrap paper printing", "Confirm press and colour count"),
        ("Lamination", "Matte, gloss, soft-touch film", "Confirm model"),
        ("Hot foil stamping", "Foil logo and accents", "Confirm model"),
        ("Emboss / deboss", "Relief on wrap", "Confirm model"),
        ("Die-cutting", "Board panels and shaped outlines", "Confirm model"),
        ("Finishing / assembly", "Hand wrapping, magnets, inserts", "Confirm line layout"),
        ("Inspection", "Final check and packing", "Confirm station"),
    ]
    body_rows = "".join(f"<tr><td>{html.escape(a)}</td><td>{html.escape(b)}</td><td>{html.escape(c)}</td></tr>" for a, b, c in rows)
    schema = jsonld(crumb_schema([("Home", f"{DOMAIN}/"), ("Our Factory", f"{DOMAIN}/factory.html"), ("Equipment", f"{DOMAIN}/equipment.html")]))
    body = f'''{page_hero("Factory equipment", "Equipment & Production Lines", "The machine groups used to make a rigid box, from board cutting and printing to finishing and assembly. Equipment model numbers and counts are being confirmed with the factory.", "Equipment")}
    <section class="section white"><div class="wrap article-column"><div class="direct-answer"><p><strong>Direct answer:</strong> A rigid box passes through board cutting, V-grooving, printing, lamination, foil/emboss and die-cutting, then hand assembly and inspection. Equipment counts and models are confirmed per factory and shown once verified.</p></div>
    <table class="article-table"><thead><tr><th>Process</th><th>Used for</th><th>Status</th></tr></thead><tbody>{body_rows}</tbody></table>
    <p class="table-note">Equipment list is a planning overview. Verified model numbers, counts and ownership (own / partner / outsourced) are being confirmed with the factory before being published as a claim.</p></div></section>
    {cta_band("Need a capability check for a specific finish?", "Send the finish and quantity. We will confirm the production route and any outsourcing steps.")}'''
    return page_shell("Factory Equipment & Production Machines | RigidLuxe Packaging", "RigidLuxe factory equipment overview: board cutting, V-grooving, printing, lamination, foil stamping, die-cutting and assembly.", "equipment.html", body, extra_head=schema)


def warehouse_page(ctx):
    page_shell, page_hero, cta_band, MOQ, WHATSAPP_LINK, DOMAIN = (
        ctx["page_shell"], ctx["page_hero"], ctx["cta_band"], ctx["MOQ"], ctx["WHATSAPP_LINK"], ctx["DOMAIN"])
    schema = jsonld(crumb_schema([("Home", f"{DOMAIN}/"), ("Our Factory", f"{DOMAIN}/factory.html"), ("Warehouse & Shipping", f"{DOMAIN}/warehouse-shipping.html")]))
    body = f'''{page_hero("Warehouse & shipping", "Warehouse & Shipping", "How finished rigid boxes are packed, labelled, palletised and loaded for shipment, and what to confirm on the export documents.", "Warehouse & Shipping")}
    <section class="section white"><div class="wrap article-column"><div class="direct-answer"><p><strong>Direct answer:</strong> Finished boxes are counted, inspected against the approved sample, packed into export cartons with inner protection, labelled, palletised where required and loaded for FOB, CIF or DDP shipment. Packing spec and documents are confirmed per order.</p></div>
    <h2>What to confirm before shipment</h2><ul class="check-list"><li>Carton size and pieces per carton (this drives CBM — see the <a href="packaging-shipping-tools.html#cbm">CBM calculator</a>).</li><li>Inner protection: tissue, dividers or a second carton for fragile finishes.</li><li>Carton marking: SKU, quantity, side marks and any buyer mark.</li><li>Pallet plan and whether the buyer requires pallets or floor loading.</li><li>Export documents: invoice, packing list, certificate of origin and any test report.</li><li>Incoterm: EXW, FOB or DDP — confirm what is included in the price.</li></ul>
    <p class="ai-note">Warehouse address, loading capacity and container experience are being confirmed with the factory and will be updated when evidence is available.</p></div></section>
    {cta_band("Want a loading plan for your order?", "Send the carton size and quantity. We can model the CBM and load plan.")}'''
    return page_shell("Warehouse, Packing & Export Shipping | RigidLuxe Packaging", "RigidLuxe warehouse and shipping: packing, labelling, palletising and loading for export, with document checklist.", "warehouse-shipping.html", body, extra_head=schema)


def factory_videos_page(ctx, video_plan):
    page_shell, page_hero, cta_band, MOQ, WHATSAPP_LINK, DOMAIN = (
        ctx["page_shell"], ctx["page_hero"], ctx["cta_band"], ctx["MOQ"], ctx["WHATSAPP_LINK"], ctx["DOMAIN"])
    rows = []
    for i, (title, dur, desc, slug) in enumerate(video_plan):
        rows.append(f'''<article class="card"><div class="card-body"><span class="card-index">VIDEO {i+1:02d} · {html.escape(dur)}</span><h3>{html.escape(title)}</h3><p>{html.escape(desc)}</p><p class="swatch-meta">Status: footage pending</p><a class="link" href="{slug}">Related page</a></div></article>''')
    schema = jsonld(crumb_schema([("Home", f"{DOMAIN}/"), ("Our Factory", f"{DOMAIN}/factory.html"), ("Factory Videos", f"{DOMAIN}/factory-videos.html")]))
    body = f'''{page_hero("Factory videos", "Factory Videos", "Ten planned factory clips covering the production floor, quality checks and loading. Real footage is being filmed; this page lists the plan and the related product pages.", "Factory Videos")}
    <section class="section white"><div class="wrap article-column"><div class="direct-answer"><p><strong>Status:</strong> The factory video plan is ready and the clips are being filmed. No video player is shown until real footage is available, so this page currently acts as the production checklist and index.</p></div></div></section>
    <section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Planned clips</p><h2>Ten clips in production order.</h2></div><p>Each clip will be delivered with a horizontal master, cover frame, English subtitles, a written summary, filming date, authorisation note and the related product page.</p></div><div class="card-grid">{ "".join(rows) }</div></div></section>
    {cta_band("Want to see a specific process?", "Tell us which process matters to your box. We can prioritise that clip or arrange a live video call.")}'''
    return page_shell("Factory Videos: Production & Quality Check | RigidLuxe", "RigidLuxe factory videos: ten planned clips covering factory overview, magnetic and two-piece box production, quality inspection, container loading and finishing.", "factory-videos.html", body, extra_head=schema)


def certificates_page(ctx):
    page_shell, page_hero, cta_band, MOQ, WHATSAPP_LINK, DOMAIN = (
        ctx["page_shell"], ctx["page_hero"], ctx["cta_band"], ctx["MOQ"], ctx["WHATSAPP_LINK"], ctx["DOMAIN"])
    schema = jsonld(crumb_schema([("Home", f"{DOMAIN}/"), ("Our Factory", f"{DOMAIN}/factory.html"), ("Certificates", f"{DOMAIN}/certificates.html")]))
    body = f'''{page_hero("Certificates & compliance", "Certificates", "We only show certificates that have been verified against the certificate holder, scope and validity date. Verification is in progress.", "Certificates")}
    <section class="section white"><div class="wrap article-column"><div class="direct-answer"><p><strong>No certificates are published yet.</strong> Certificates will appear here only after the holder name, scope and expiry date are checked against the original document. This site does not display unverified certification claims.</p></div>
    <h2>What will be shown for each certificate</h2><ul class="check-list"><li>Certificate holder legal name — must match the company the buyer contracts with.</li><li>Scope — what processes or products the certificate covers.</li><li>Validity — issue and expiry dates, and the issuing body.</li><li>A clear image or PDF of the certificate, with any customer or private details removed.</li></ul>
    <p class="ai-note">If you need a specific certificate for your market, tell us which one and we will confirm whether the factory holds it and send the document.</p></div></section>
    {cta_band("Need a specific compliance document?", "Tell us the certificate or test report your market requires. We will confirm what the factory can provide.")}'''
    return page_shell("Factory Certificates & Compliance | RigidLuxe Packaging", "RigidLuxe certificates and compliance: certificates are shown only after holder, scope and validity are verified.", "certificates.html", body, extra_head=schema)


def cases_page(ctx, cases, placeholder, concepts):
    page_shell, page_hero, cta_band, MOQ, WHATSAPP_LINK, DOMAIN = (
        ctx["page_shell"], ctx["page_hero"], ctx["cta_band"], ctx["MOQ"], ctx["WHATSAPP_LINK"], ctx["DOMAIN"])
    schema = jsonld(crumb_schema([("Home", f"{DOMAIN}/"), ("Our Work", f"{DOMAIN}/gallery.html"), ("Packaging Case Studies", f"{DOMAIN}/packaging-case-studies.html")]))
    concept_cards = "".join(f'<article class="card"><div class="card-body"><span class="card-index">DESIGN CONCEPT</span><h3>{html.escape(t)}</h3><p>{html.escape(d)}</p></div></article>' for t, d, _ in concepts)
    body = f'''{page_hero("Our work", "Packaging Case Studies", "Completed projects with written approval to publish. Only public, approved work is listed here; original design concepts are kept separately and clearly labelled.", "Case Studies")}
    <section class="section white"><div class="wrap article-column"><div class="direct-answer"><p><strong>Direct answer:</strong> {html.escape(placeholder)}</p></div></div></section>
    <section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Design concepts</p><h2>Original concepts — not client projects.</h2></div><p>These are our own structural concepts, clearly labelled. They are not case studies and no client, price or result is claimed.</p></div><div class="card-grid">{concept_cards}</div></div></section>
    <section class="section white"><div class="wrap article-column"><h2>What a published case study will include</h2><ul class="check-list"><li>Product category and packaging structure (client name only with written approval).</li><li>Brief, structure choice, insert and finish.</li><li>Sample and production notes, and what was checked.</li><li>No sales, ranking or certification claim without evidence.</li></ul></div></section>
    {cta_band("Have a project you want to discuss?", "Send the brief. We can show relevant structure concepts and discuss a sample.")}'''
    return page_shell("Packaging Case Studies & Design Concepts | RigidLuxe", "RigidLuxe packaging case studies: approved public projects only. Original design concepts are labelled separately.", "packaging-case-studies.html", body, extra_head=schema)


def static_block_page(ctx, slug, title, lead, crumb_label, sections, faqs=None, extra_body=""):
    page_shell, page_hero, cta_band, MOQ, WHATSAPP_LINK, DOMAIN = (
        ctx["page_shell"], ctx["page_hero"], ctx["cta_band"], ctx["MOQ"], ctx["WHATSAPP_LINK"], ctx["DOMAIN"])
    schema = jsonld(crumb_schema([("Home", f"{DOMAIN}/"), (crumb_label, f"{DOMAIN}/{slug}")]))
    if faqs:
        schema += jsonld(faq_schema(faqs))
    secs = "".join(f'<div class="qc-item"><h3>{html.escape(t)}</h3><p>{html.escape(c)}</p></div>' for t, c in sections)
    body = f'''{page_hero(crumb_label, title, lead, crumb_label)}
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">{html.escape(crumb_label)}</p><h2>What to know before you decide.</h2></div><p>These are planning notes. Confirm the exact details for your project in the quotation and sample.</p></div><div class="qc-grid">{secs}</div>{extra_body}</div></section>
    {f'<section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">FAQ</p><h2>Common questions.</h2></div></div>{faq_list(faqs)}</div></section>' if faqs else ''}
    {cta_band("Have a question about this?", "Send the product, quantity and destination and we will confirm the practical next step.")}'''
    _tl = f"{title} | RigidLuxe Packaging"
    if len(_tl) < 30:
        _tl = f"{title} | RigidLuxe Packaging Co., Ltd."
    return page_shell(_tl, lead, slug, body, extra_head=schema)


def faqs_page(ctx, faqs):
    page_shell, page_hero, cta_band, MOQ, WHATSAPP_LINK, DOMAIN = (
        ctx["page_shell"], ctx["page_hero"], ctx["cta_band"], ctx["MOQ"], ctx["WHATSAPP_LINK"], ctx["DOMAIN"])
    schema = jsonld(faq_schema(faqs)) + jsonld(crumb_schema([("Home", f"{DOMAIN}/"), ("Services", f"{DOMAIN}/services.html"), ("FAQs", f"{DOMAIN}/faqs.html")]))
    body = f'''{page_hero("FAQs", "Frequently Asked Questions", "Answers to the questions buyers ask most about rigid boxes, MOQ, samples, lead time, materials, shipping and verification.", "FAQs")}
    <section class="section white"><div class="wrap article-column">{faq_list(faqs)}</div></section>
    {cta_band("Still have a question?", "Send your brief and we will answer with your product, quantity and destination in mind.")}'''
    return page_shell("Rigid Box FAQs: MOQ, Cost, Samples & Lead Time | RigidLuxe", "RigidLuxe FAQs: rigid box definition, MOQ, cost, samples, lead time, materials, shipping and supplier verification.", "faqs.html", body, extra_head=schema)


def services_hub_page(ctx):
    page_shell, page_hero, cta_band, MOQ, WHATSAPP_LINK, DOMAIN = (
        ctx["page_shell"], ctx["page_hero"], ctx["cta_band"], ctx["MOQ"], ctx["WHATSAPP_LINK"], ctx["DOMAIN"])
    cards = [
        ("oem-odm-manufacturing.html", "OEM & ODM Manufacturing", "Private-label production and custom structure development."),
        ("custom-rigid-box-design.html", "Structural Design", "Turn a product and a brief into a buildable box structure."),
        ("custom-box-samples.html", "Samples", "What a sample proves and how to approve it."),
        ("bulk-orders.html", "Wholesale & Bulk Orders", "Distributors, importers, retail brands and multi-SKU programs."),
        ("custom-process.html", "Custom Process", "From brief to shipment with a decision at every step."),
        ("shipping-delivery.html", "Shipping & Delivery", "Incoterms, 40HQ loading, CBM and volume reduction."),
        ("faqs.html", "FAQs", "Short answers to the most common questions."),
    ]
    body = f'''{page_hero("Services", "Packaging Services", "From OEM/ODM manufacturing and structural design to sampling, bulk supply, shipping and FAQs — the full path from brief to shipment.", "Services")}
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">What we do</p><h2>Steps that move a rigid box project forward.</h2></div><p>Each service page explains what to prepare and what the factory confirms in return.</p></div><div class="card-grid">{link_cards([(a, b, c) for a, b, c in cards])}</div></div></section>
    {cta_band("Not sure which service fits your stage?", "Tell us where the project stands and we will point to the next step.")}'''
    return page_shell("Custom Packaging Services: OEM, ODM & Design | RigidLuxe", "RigidLuxe packaging services: OEM & ODM, structural design, samples, bulk orders, custom process, shipping and delivery, FAQs.", "services.html", body)


def custom_process_page(ctx):
    page_shell, page_hero, cta_band, MOQ, WHATSAPP_LINK, DOMAIN = (
        ctx["page_shell"], ctx["page_hero"], ctx["cta_band"], ctx["MOQ"], ctx["WHATSAPP_LINK"], ctx["DOMAIN"])
    steps = [
        ("01 Brief", "Send product size, quantity, structure, finish, insert and destination."),
        ("02 Feasibility & quote", "We confirm structure, material basis, tooling and what is still missing."),
        ("03 Structural design", "Die line and insert drawing, confirmed before sampling."),
        ("04 Sample", "Physical sample for structure, finish and fit; checked against the brief."),
        ("05 Production", "Approved artwork and sample release production with checkpoints."),
        ("06 Inspection & packing", "Final check against the approved sample, then export packing."),
        ("07 Shipment", "Incoterm confirmed; documents, carton marking and loading."),
    ]
    cards = "".join(f'<div class="process-step"><span class="num">{html.escape(t.split()[0])}</span><h3>{html.escape(" ".join(t.split()[1:]))}</h3><p>{html.escape(d)}</p></div>' for t, d in steps)
    schema = jsonld(crumb_schema([("Home", f"{DOMAIN}/"), ("Services", f"{DOMAIN}/services.html"), ("Custom Process", f"{DOMAIN}/custom-process.html")]))
    body = f'''{page_hero("Services", "Custom Process", "From brief to shipment with a decision at every step. The sequence is a proposed buying workflow; timing and handoffs are confirmed per project.", "Custom Process")}
    <section class="section white"><div class="wrap"><div class="process-grid light">{cards}</div></div></section>
    {cta_band("Ready to start at step 01?", "Send your brief and we will confirm the feasible structure and sample plan.")}'''
    return page_shell("Custom Rigid Box Process: From Brief to Shipment | RigidLuxe", "RigidLuxe custom process: brief, feasibility, structural design, sample, production, inspection and shipment.", "custom-process.html", body, extra_head=schema)


def downloads_page(ctx, items):
    page_shell, page_hero, cta_band, MOQ, WHATSAPP_LINK, DOMAIN = (
        ctx["page_shell"], ctx["page_hero"], ctx["cta_band"], ctx["MOQ"], ctx["WHATSAPP_LINK"], ctx["DOMAIN"])
    cards = "".join(f'<article class="card"><div class="card-body"><span class="card-index">DOWNLOAD</span><h3>{html.escape(t)}</h3><p>{html.escape(d)}</p><a class="link" href="quote.html#rfq-form">Request this checklist</a></div></article>' for t, d in items)
    body = f'''{page_hero("Downloads", "Downloads & Checklists", "Practical checklists buyers can use to prepare a brief, a bulk order and a sample approval. Request a copy and we will send it by email.", "Downloads")}
    <section class="section white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Buyer checklists</p><h2>Use these to prepare a stronger brief.</h2></div><p>Each checklist is a short document you can fill in and send back with your inquiry.</p></div><div class="card-grid">{cards}</div></div></section>
    {cta_band("Want the checklists by email?", "Request a copy through the quote form and tell us which checklist you need.")}'''
    return page_shell("Packaging Downloads: RFQ Checklist & Templates | RigidLuxe", "RigidLuxe downloads: RFQ checklist, bulk order brief template, sample approval checklist and CBM packing worksheet.", "downloads.html", body)


def knowledge_page(ctx, glossary):
    page_shell, page_hero, cta_band, MOQ, WHATSAPP_LINK, DOMAIN = (
        ctx["page_shell"], ctx["page_hero"], ctx["cta_band"], ctx["MOQ"], ctx["WHATSAPP_LINK"], ctx["DOMAIN"])
    rows = "".join(f"<tr><td><strong>{html.escape(t)}</strong></td><td>{html.escape(d)}</td></tr>" for t, d in glossary)
    schema = jsonld(crumb_schema([("Home", f"{DOMAIN}/"), ("Resources", f"{DOMAIN}/guides.html"), ("Packaging Knowledge", f"{DOMAIN}/packaging-knowledge.html")]))
    body = f'''{page_hero("Resources", "Packaging Knowledge Base", "Plain-English definitions of the terms used in rigid box buying — structure, board, finish, insert, shipping and verification.", "Packaging Knowledge")}
    <section class="section white"><div class="wrap article-column"><table class="article-table"><thead><tr><th>Term</th><th>Definition</th></tr></thead><tbody>{rows}</tbody></table>
    <p class="table-note">Definitions are planning guidance. Where a term depends on a standard or a project, confirm the exact requirement with the factory.</p></div></section>
    {cta_band("Need a term explained for your project?", "Ask in your brief and we will answer in plain English.")}'''
    return page_shell("Packaging Knowledge Base: Rigid Box Terms | RigidLuxe", "RigidLuxe packaging knowledge base: rigid box terms, board, finish, insert, shipping and verification definitions.", "packaging-knowledge.html", body, extra_head=schema)


def search_page(ctx):
    """On-site search results page. Reads ?q= and filters a static index (no backend)."""
    page_shell, page_hero, cta_band, MOQ, WHATSAPP_LINK, DOMAIN = (
        ctx["page_shell"], ctx["page_hero"], ctx["cta_band"], ctx["MOQ"], ctx["WHATSAPP_LINK"], ctx["DOMAIN"])
    schema = jsonld(crumb_schema([("Home", f"{DOMAIN}/"), ("Search", f"{DOMAIN}/search.html")]))
    html_part = '''<section class="section white"><div class="wrap article-column">
    <p class="eyebrow">Site search</p><h1 id="search-heading">Search results</h1>
    <form class="search-form" role="search" action="search.html" method="get" style="max-width:640px"><label class="sr-only" for="s2">Search RigidLuxe</label><input id="s2" name="q" type="search" placeholder="Search box structures, materials, guides…" autocomplete="off"><button class="btn" type="submit">Search</button></form>
    <div id="search-results" class="search-results" aria-live="polite"><p>Type a keyword to search box structures, industries, materials, guides and tools.</p></div>
    </div></section>'''
    script = '''<script>
(function(){
  var INDEX = __INDEX__;
  var params = new URLSearchParams(location.search);
  var q = (params.get("q") || "").trim().toLowerCase();
  var box = document.getElementById("search-results");
  var heading = document.getElementById("search-heading");
  var input = document.getElementById("s2");
  if(input && q) input.value = params.get("q");
  function render(qq){
    var ql = qq.toLowerCase();
    var hits = [];
    if(ql){
      INDEX.forEach(function(it){
        var hay = (it.t + " " + (it.d || "") + " " + (it.k || "")).toLowerCase();
        if(hay.indexOf(ql) >= 0) hits.push(it);
      });
    }
    if(!ql){box.innerHTML = "<p>Type a keyword to search box structures, industries, materials, guides and tools.</p>"; if(heading) heading.textContent = "Search results"; return;}
    if(!hits.length){
      box.innerHTML = "<p class='search-empty'><strong>No results for \u201c" + qq.replace(/[<>&]/g, function(c){return {"<":"&lt;",">":"&gt;","&":"&amp;"}[c];}) + "\u201d.</strong> Try a different term, or <a href='quote.html#rfq-form'>send us your question</a>.</p>";
      if(heading) heading.textContent = "No results for \u201c" + qq + "\u201d";
      return;
    }
    var out = "<p>" + hits.length + " result" + (hits.length > 1 ? "s" : "") + " for \u201c" + qq.replace(/[<>&]/g, function(c){return {"<":"&lt;",">":"&gt;","&":"&amp;"}[c];}) + "\u201d</p><ul class='search-list'>";
    hits.slice(0, 30).forEach(function(it){
      out += "<li><a href='" + it.u + "'><strong>" + it.t + "</strong></a><span>" + (it.d || "") + "</span></li>";
    });
    out += "</ul>";
    box.innerHTML = out;
    if(heading) heading.textContent = hits.length + " results for \u201c" + qq + "\u201d";
  }
  render(q);
})();
</script>'''.replace("__INDEX__", json.dumps(ctx.get("search_index", []), ensure_ascii=False))
    return page_shell("Search RigidLuxe Packaging | Boxes, Materials & Guides", "Search RigidLuxe box structures, industries, materials, guides and tools.", "search.html", html_part, extra_script=script, extra_head=schema)


# ---------------------------------------------------------------------------
# Homepage 20-module blocks (execution brief Table 5)
# ---------------------------------------------------------------------------
def home_ranked_modules(ctx):
    MOQ, WHATSAPP_LINK = ctx["MOQ"], ctx["WHATSAPP_LINK"]
    return f'''
<section class="section white" id="featured-boxes">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">03 · Featured boxes</p><h2>Five structures buyers ask about first.</h2></div><p>Start with the structure, then confirm the insert, finish and packing for your product.</p></div>
    <div class="card-grid">
      <article class="card"><div class="svg-thumb"><img src="assets/images/product-magnetic-closure.webp" alt="Ivory magnetic closure rigid box with champagne gold trim" loading="lazy"></div><div class="card-body"><span class="card-index">MAGNETIC</span><h3>Magnetic Closure Box</h3><p>Book-style opening with hidden magnets for gifts, tech and cosmetics.</p><a class="link" href="magnetic-closure-rigid-boxes.html">View structure</a></div></article>
      <article class="card"><div class="svg-thumb"><img src="assets/images/product-two-piece.webp" alt="Navy two-piece rigid box with separate lid and base" loading="lazy"></div><div class="card-body"><span class="card-index">TWO-PIECE</span><h3>Two-Piece Box</h3><p>Separate lid and base; clean, stackable retail presentation.</p><a class="link" href="two-piece-rigid-boxes.html">View structure</a></div></article>
      <article class="card"><div class="svg-thumb"><img src="assets/images/product-drawer.webp" alt="Black drawer rigid box with ribbon pull and velvet insert" loading="lazy"></div><div class="card-body"><span class="card-index">DRAWER</span><h3>Drawer Box</h3><p>Sliding tray with optional ribbon pull for kits and accessories.</p><a class="link" href="drawer-rigid-boxes.html">View structure</a></div></article>
      <article class="card"><div class="svg-thumb"><img src="assets/images/product-book-style.webp" alt="Ivory book-style rigid box opened with visible spine" loading="lazy"></div><div class="card-body"><span class="card-index">BOOK-STYLE</span><h3>Book-Style Box</h3><p>Hinged presentation format with cover panels and spine detail.</p><a class="link" href="book-style-rigid-boxes.html">View structure</a></div></article>
      <article class="card"><div class="svg-thumb"><img src="assets/images/product-collapsible.webp" alt="Black collapsible rigid box shown assembled and flat-packed" loading="lazy"></div><div class="card-body"><span class="card-index">COLLAPSIBLE</span><h3>Collapsible Box</h3><p>Flat-pack design to reduce freight volume for large orders.</p><a class="link" href="collapsible-rigid-boxes.html">View structure</a></div></article>
    </div>
    <p style="margin:22px 0 0"><a class="btn secondary" href="rigid-boxes.html">Explore all box structures</a></p>
  </div>
</section>

<section class="section" id="industry-entry">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">06 · Industry entry points</p><h2>Choose your product market.</h2></div><p>Each industry page explains the structure, insert and finish questions that matter for that product.</p></div>
    <div class="card-grid">
      <article class="card"><div class="card-body"><span class="card-index">BEAUTY</span><h3>Perfume</h3><p>Gift and display formats with bottle inserts.</p><a class="link" href="perfume-packaging.html">View industry</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">BEAUTY</span><h3>Cosmetics</h3><p>Presentation and protection for sets.</p><a class="link" href="cosmetic-packaging.html">View industry</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">BEAUTY</span><h3>Skincare</h3><p>Set and carton planning.</p><a class="link" href="skincare-packaging.html">View industry</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">FASHION</span><h3>Jewelry</h3><p>Rigid boxes with velvet insert fit.</p><a class="link" href="jewelry-packaging.html">View industry</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">FASHION</span><h3>Watches</h3><p>Cushioned inserts and luxury unboxing.</p><a class="link" href="watches-packaging.html">View industry</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">FOOD &amp; DRINK</span><h3>Wine</h3><p>Hinged and book-style bottle packs.</p><a class="link" href="wine-packaging.html">View industry</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">FOOD &amp; DRINK</span><h3>Chocolate</h3><p>Truffle sets and gift trays.</p><a class="link" href="chocolate-packaging.html">View industry</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">LIFESTYLE</span><h3>Candles</h3><p>Weight-bearing boxes for jar candles.</p><a class="link" href="candles-packaging.html">View industry</a></div></article>
    </div>
    <p style="margin:22px 0 0"><a class="btn secondary" href="industries.html">View all industries</a></p>
  </div>
</section>

<section class="section white" id="customization-options">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">09 · Customization options</p><h2>Board, print, finish, insert and accessories.</h2></div><p>Choose the surface and the insert together with the structure. Confirm the combination on a sample.</p></div>
    <div class="qc-grid">
      <div class="qc-item"><h3>Board &amp; wrap</h3><p>Greyboard 800–1500 gsm with printed or specialty wrap paper.</p><p><a class="link" href="materials-library.html">Materials library</a></p></div>
      <div class="qc-item"><h3>Print &amp; foil</h3><p>Offset print, gold or silver foil, emboss and deboss.</p><p><a class="link" href="hot-foil-stamping.html">Foil stamping</a></p></div>
      <div class="qc-item"><h3>Inserts</h3><p>EVA, XPE, IXPE, paperboard and flocked inserts shaped to the product.</p><p><a class="link" href="inserts.html">Insert planning</a></p></div>
      <div class="qc-item"><h3>Magnets &amp; ribbon</h3><p>Hidden magnets, ribbon pulls, satin bows and trims.</p><p><a class="link" href="magnets.html">Magnets</a> · <a class="link" href="ribbon-accessories.html">Ribbon</a></p></div>
    </div>
    <p style="margin:22px 0 0"><a class="btn secondary" href="materials-and-finishes.html">Explore customization</a></p>
  </div>
</section>

<section class="section" id="shipping-planning">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">15 · Packing &amp; shipping planning</p><h2>Plan freight before you approve the sample.</h2></div><p>Carton size, packing method and Incoterm decide the freight cost as much as the box price.</p></div>
    <div class="qc-grid">
      <div class="qc-item"><h3>CBM calculator</h3><p>Carton count and cubic metres from quantity and carton size.</p><p><a class="link" href="packaging-shipping-tools.html#cbm">Open calculator</a></p></div>
      <div class="qc-item"><h3>Shipping &amp; delivery</h3><p>International shipping process, 40HQ loading, EXW / FOB / DDP.</p><p><a class="link" href="shipping-delivery.html">Shipping centre</a></p></div>
      <div class="qc-item"><h3>Collapsible boxes</h3><p>Flat-packed structures cut freight volume substantially.</p><p><a class="link" href="collapsible-rigid-boxes.html">Compare flat vs assembled</a></p></div>
    </div>
  </div>
</section>

<section class="section white" id="buyer-guides">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">17 · Buyer guides</p><h2>Read before you brief.</h2></div><p>Short guides that answer the questions buyers ask before the first quotation.</p></div>
    <div class="card-grid">
      <article class="card"><div class="card-body"><span class="card-index">COST</span><h3>Rigid Box Cost &amp; Pricing</h3><p>What moves the price and how the unit price is modelled.</p><a class="link" href="rigid-box-cost-pricing.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">MOQ</span><h3>Rigid Box MOQ</h3><p>How minimum order quantities are set per structure and size.</p><a class="link" href="rigid-box-moq.html">Read guide</a></div></article>
      <article class="card"><div class="card-body"><span class="card-index">QUALITY</span><h3>Quality Control</h3><p>How inspection works against the approved sample.</p><a class="link" href="quality-control.html">Read guide</a></div></article>
    </div>
    <p style="margin:22px 0 0"><a class="btn secondary" href="guides.html">All buying guides</a></p>
  </div>
</section>

<section class="section" id="inquiry-form">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">19 · Start your inquiry</p><h2>Send your brief in one step.</h2></div><p>Use the quote form or start on WhatsApp. We reply with the next feasibility or quotation step.</p></div>
    <div class="hero-actions"><a class="btn" href="quote.html#rfq-form" data-cta-event="home_inquiry_quote">Get a Free Quote</a><a class="btn gold" href="quote.html?topic=sample#rfq-form" data-cta-event="home_inquiry_sample">Request a Sample</a><a class="btn secondary" href="{WHATSAPP_LINK}" target="_blank" rel="noopener" data-cta-event="home_inquiry_whatsapp">Chat on WhatsApp</a></div>
  </div>
</section>

<div class="home-hidden-modules" aria-hidden="true">
  <!-- 04 Verified factory figures: hidden until real numbers are confirmed (evidence gate) -->
  <!-- 07 Factory introduction: existing #factory-floor section -->
  <!-- 08 Factory video: hidden until real footage is available -->
  <!-- 10 Production process: existing #process section -->
  <!-- 11 Quality control: existing #quality section -->
  <!-- 12 Case studies: hidden until approved public cases exist -->
  <!-- 13 Purchasing advantages: hidden until verifiable -->
  <!-- 14 Certificates: hidden until verified -->
  <!-- 16 Customer reviews: hidden until approved -->
  <!-- 18 FAQ: existing #faq section -->
  <!-- 20 Company & footer: existing footer -->
</div>
'''

def aida_page(ctx, item, aida):
    """Render a structure page with the shared AIDA layout. Returns (body, head_schema)."""
    import _aida_page
    return _aida_page.render(ctx, item, aida)
