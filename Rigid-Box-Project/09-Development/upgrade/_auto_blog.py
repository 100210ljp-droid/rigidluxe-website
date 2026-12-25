# -*- coding: utf-8 -*-
"""Auto-publish blog renderer for RigidLuxe (daily 3-article automation).

Reads:
  upgrade/autopublish/_articles_meta.json   (metadata: title/h1/keyword/summary/hero ...)
  upgrade/_auto_fragments.json              (rendered body fragments from _build_articles.py)

Writes (via build_site.py):
  site/<slug>  — page_shell wrapped article
Adds slug to BLOG_POSTS (blog list) and ensures sitemap.xml includes it.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]  # 09-Development
UPG = ROOT / "upgrade"
META_PATH = UPG / "autopublish" / "_articles_meta.json"
FRAG_PATH = UPG / "_auto_fragments.json"


def load_meta():
    if META_PATH.exists():
        try:
            return json.loads(META_PATH.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def load_frags():
    if FRAG_PATH.exists():
        try:
            return json.loads(FRAG_PATH.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def auto_blog_posts():
    """Return list of (slug, title, summary) for BLOG_POSTS ordering (newest first)."""
    meta = load_meta()
    rows = []
    for slug, m in meta.items():
        rows.append((slug, m.get("title", slug), m.get("summary", ""), m.get("date", "")))
    rows.sort(key=lambda r: r[3], reverse=True)
    return [(s, t, su) for s, t, su, _ in rows]


def is_auto_slug(slug):
    return slug in load_meta()


def get_meta(slug):
    return load_meta().get(slug, {})


def get_frag(slug):
    return load_frags().get(slug, {})


def article_page_html(ctx, slug, meta, frag):
    """Render one auto-published article with the same site shell."""
    import html as H
    import json as J

    domain = ctx.get("DOMAIN", "https://rigidluxe.com").rstrip("/")
    title = meta.get("title") or meta.get("h1") or slug
    desc = meta.get("meta_desc") or meta.get("summary") or ""
    h1 = meta.get("h1") or title
    summary = meta.get("summary") or ""
    hero = meta.get("hero_image") or "assets/images/factory-quality-control.webp"
    hero_alt = meta.get("hero_alt") or h1
    hero_cap = meta.get("hero_caption") or "Structure reference. Production is confirmed against an approved physical sample."
    date = meta.get("date") or ""
    read_time = meta.get("read_time") or "7 min read"

    # schema: BlogPosting + BreadcrumbList (FAQPage added by audit_fix_patch from <details>)
    article_schema = {
        "@context": "https://schema.org", "@type": "BlogPosting",
        "headline": h1, "description": desc,
        "datePublished": date, "dateModified": date,
        "author": {"@type": "Organization", "name": "RigidLuxe"},
        "publisher": {"@type": "Organization", "name": "RigidLuxe"},
        "image": f"{domain}/{hero.lstrip('/')}",
        "mainEntityOfPage": {"@type": "WebPage", "@id": f"{domain}/{slug}"},
    }
    crumb_schema = {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{domain}/"},
            {"@type": "ListItem", "position": 2, "name": "Journal", "item": f"{domain}/blog.html"},
            {"@type": "ListItem", "position": 3, "name": h1, "item": f"{domain}/{slug}"},
        ],
    }
    extra_head = (
        f'  <script type="application/ld+json">{J.dumps(article_schema, ensure_ascii=False)}</script>\n'
        f'  <script type="application/ld+json">{J.dumps(crumb_schema, ensure_ascii=False)}</script>\n'
    )

    # hero: eyebrow / h1 / lead (summary) / read + date chips
    chips = f'<div class="hero-chips"><span>{H.escape(read_time)}</span>'
    if date:
        chips += f'<span>{H.escape(date)}</span>'
    chips += "</div>"
    hero_html = f'''<section class="page-hero"><div class="wrap"><nav class="breadcrumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span>Journal</span></nav><p class="eyebrow">Buyer guide</p><h1>{H.escape(h1)}</h1><p>{H.escape(summary)}</p>{chips}<div class="hero-actions"><a class="btn" href="quote.html#rfq-form" data-cta-event="article_hero_quote">Request a Quote</a><a class="btn gold" href="quote.html#rfq-form" data-cta-event="article_hero_sample">Request a Sample</a></div></div></section>'''

    # hero image figure (with AI flag if caption mentions it)
    flag = ' <span class="ai-flag">AI-generated illustration</span>' if "AI-generated" in hero_cap or meta.get("ai_hero") else ""
    hero_visual = (
        f'<figure class="article-figure article-hero-figure"><img src="{H.escape(hero)}" alt="{H.escape(hero_alt)}" '
        f'width="1200" height="800" fetchpriority="high" decoding="async">'
        f'<figcaption>{H.escape(hero_cap)}{flag}</figcaption></figure>'
    )

    sidebar = ""
    related = meta.get("related") or []
    if related:
        lis = "".join(f'<li><a href="{H.escape(r["href"])}">{H.escape(r["title"])}</a></li>' for r in related)
        sidebar = f'<div class="blog-side-block blog-side-related"><h3>More articles</h3><ul class="blog-side-links">{lis}</ul></div>'

    body = (
        hero_html
        + '<section class="section white"><div class="wrap article-grid article-grid-single">'
        + '<div class="article-main">'
        + hero_visual
        + frag.get("body", "")
        + '</div>'
        + '<aside class="blog-sidebar" aria-label="Author and contact">'
        + '<div class="sidebar-card blog-contact-card">'
        + '<span class="blog-side-label">Talk to the factory</span><h3>Have a packaging question?</h3>'
        + '<p>Send your product size, box structure, quantity and destination. We reply with the next practical step.</p>'
        + '<a class="btn gold" href="quote.html#rfq-form" data-cta-event="article_sidebar_quote">Request a Quote</a>'
        + sidebar
        + '</div></aside>'
        + '</div></section>'
        + ctx["cta_band"](
            meta.get("cta_title") or "Ready to price your rigid box?",
            meta.get("cta_copy") or "Send your dimensions, quantity, finish and destination. We reply with the next practical step.",
        )
    )
    return ctx["page_shell"](
        title, desc, slug, body, og_type="article", og_image=hero, extra_head=extra_head,
    )
