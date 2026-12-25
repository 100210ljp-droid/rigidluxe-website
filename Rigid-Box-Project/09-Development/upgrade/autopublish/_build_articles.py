#!/usr/bin/env python3
"""Render daily auto-publish blog articles for RigidLuxe from a JSON batch file.

Usage:
    python upgrade/autopublish/_build_articles.py upgrade/_auto_batches/batch-YYYY-MM-DD.json

Batch JSON schema:
{
  "date": "2026-12-26",
  "articles": [
    {
      "id": "001",
      "slug": "rigid-boxes-vs-folding-cartons.html",
      "cluster": "硬盒基础",
      "keyword": "rigid boxes vs folding cartons",
      "title": "...",          # SEO title <= 60 chars
      "h1": "...",
      "meta_desc": "...",      # <= 155 chars
      "summary": "...",        # card summary
      "read_time": "7 min read",
      "hero_image": "assets/images/...",
      "hero_alt": "...",
      "hero_caption": "...",
      "direct_answer": "...",  # 40-70 word direct answer
      "sections": [
        {"h2": "...", "paras": ["..."], "h3": [{"t": "...", "paras": ["..."]}],
         "table": {"caption": "...", "headers": ["..."], "rows": [["..."]]},
         "list": ["..."], "list_ordered": false,
         "image": {"src": "...", "alt": "...", "caption": "...", "ai": true},
         "cta": {"text": "...", "href": "/quote.html"}   # optional inline CTA
        }
      ],
      "faqs": [["Question?", "Answer."]],
      "links": [{"href": "/rigid-boxes.html", "anchor": "..."}],   # internal links used in body
      "related": [{"href": "...", "title": "..."}],                # related articles
      "cta_title": "...",
      "cta_copy": "..."
    }
  ]
}

The script writes one HTML file per article into site/, appends the metadata to
upgrade/autopublish/_articles_meta.json (used by the next build), and prints paths.
"""
import json
import sys
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # 09-Development (upgrade/autopublish/_file -> 09-Development)
SITE = ROOT / "site"
META = ROOT / "upgrade" / "autopublish" / "_articles_meta.json"
DOMAIN = "https://rigidluxe.com"


def e(s):
    return html.escape(str(s), quote=True)


def img_block(im):
    """Render a figure. AI images get an explicit flag in the caption."""
    flag = ' <span class="ai-flag">AI-generated illustration</span>' if im.get("ai") else ""
    caption = f'<figcaption>{e(im.get("caption", ""))}{flag}</figcaption>' if im.get("caption") else ""
    return (
        f'<figure class="article-figure"><img src="{e(im["src"])}" alt="{e(im.get("alt", ""))}" '
        f'width="1200" height="800" loading="lazy">{caption}</figure>'
    )


def table_block(t):
    head = "".join(f"<th>{e(h)}</th>" for h in t["headers"])
    rows = "".join(
        "<tr>" + "".join(f"<td>{e(c)}</td>" for c in row) + "</tr>" for row in t["rows"]
    )
    cap = f'<p class="table-note">{e(t["caption"])}</p>' if t.get("caption") else ""
    return (
        f'<div class="table-scroll"><table class="article-table"><thead><tr>{head}</tr></thead>'
        f'<tbody>{rows}</tbody></table></div>{cap}'
    )


def linkify(text, links):
    """Replace known anchor phrases with links, only for the first occurrence.

    links: [{"href": "/x.html", "anchor": "..."}] — anchors are applied in order and
    only if the phrase exists in the text. We never double-link the same anchor.
    """
    for ln in links:
        anchor = ln.get("anchor", "")
        if anchor and anchor in text and f'href="{ln["href"]}"' not in text:
            text = text.replace(anchor, f'<a href="{e(ln["href"])}">{anchor}</a>', 1)
    return text


def render_article(a):
    slug = a["slug"]
    sections_html = []
    for i, sec in enumerate(a.get("sections", [])):
        parts = []
        if sec.get("h2"):
            parts.append(f"<h2>{e(sec['h2'])}</h2>")
        for para in sec.get("paras", []):
            parts.append(f"<p>{linkify(para, a.get('links', []))}</p>")
        for sub in sec.get("h3", []) or []:
            parts.append(f"<h3>{e(sub['t'])}</h3>")
            for para in sub.get("paras", []):
                parts.append(f"<p>{linkify(para, a.get('links', []))}</p>")
        if sec.get("image"):
            parts.append(img_block(sec["image"]))
        if sec.get("table"):
            parts.append(table_block(sec["table"]))
        if sec.get("list"):
            tag = "ol" if sec.get("list_ordered") else "ul"
            items = "".join(f"<li>{linkify(e(x), a.get('links', []))}</li>" for x in sec["list"])
            parts.append(f"<{tag}>{items}</{tag}>")
        if sec.get("cta"):
            parts.append(
                f'<p class="article-inline-cta"><a class="btn" href="{e(sec["cta"].get("href", "/quote.html"))}" '
                f'data-cta-event="article_inline_quote">{e(sec["cta"].get("text", "Request a Quote"))}</a></p>'
            )
        sections_html.append("\n".join(parts))

    # auto-insert a mid-article inline CTA if the author did not place one
    mid_cta = (
        '<p class="article-inline-cta"><a class="btn" href="/quote.html" data-cta-event="article_inline_quote">'
        "Request a quote for your box</a></p>"
    )
    if not any(s.get("cta") for s in a.get("sections", [])):
        sections_html.insert(max(1, len(sections_html) // 2), mid_cta)

    faq_html = ""
    if a.get("faqs"):
        acc = "".join(
            f'<details class="faq-item"><summary>{e(q)}</summary><p>{e(ans)}</p></details>'
            for q, ans in a["faqs"]
        )
        faq_html = (
            '<section class="article-column"><h2>Frequently asked questions</h2>'
            f'<div class="faq-list">{acc}</div></section>'
        )

    related_html = ""
    if a.get("related"):
        lis = "".join(f'<li><a href="{e(r["href"])}">{e(r["title"])}</a></li>' for r in a["related"])
        related_html = f'<div class="blog-side-block blog-side-related"><h3>More articles</h3><ul class="blog-side-links">{lis}</ul></div>'

    article_body = (
        '<section class="section white"><div class="wrap article-grid article-grid-single">'
        '<div class="article-main article-column">'
        f'<p class="eyebrow">Buyer guide</p>'
        '<h2>Direct answer</h2>'
        f'<p class="direct-answer">{e(a.get("direct_answer", ""))}</p>'
        + "\n".join(sections_html)
        + "</div>"
        f'<aside class="blog-sidebar" aria-label="Author and contact"><div class="sidebar-card blog-contact-card">'
        '<span class="blog-side-label">Talk to the factory</span><h3>Have a packaging question?</h3>'
        '<p>Send your product size, box structure, quantity and destination. We reply with the next practical step.</p>'
        '<a class="btn gold" href="/quote.html" data-cta-event="blog_sidebar_quote">Request a Quote</a>'
        f'{related_html}</div></aside>'
        "</div></section>"
        + faq_html
    )

    return article_body


def main(batch_path):
    batch = json.loads(Path(batch_path).read_text(encoding="utf-8"))
    date = batch.get("date", "")
    meta = json.loads(META.read_text(encoding="utf-8")) if META.exists() else {}
    out = []
    for a in batch["articles"]:
        slug = a["slug"]
        body = render_article(a)
        # The site-level build step injects header/footer/page_shell via _publish_articles.py
        # Here we only write the article fragment to a temp json so publish step can wrap it.
        out.append({"meta": {k: a.get(k) for k in (
            "id", "slug", "cluster", "keyword", "title", "h1", "meta_desc", "summary",
            "read_time", "hero_image", "hero_alt", "hero_caption", "links", "related",
            "primary_link", "volume", "kd")},
            "body": body, "faqs": a.get("faqs", []), "cta_title": a.get("cta_title", ""),
            "cta_copy": a.get("cta_copy", "")})
        meta[slug] = {
            "id": a.get("id", ""), "slug": slug, "cluster": a.get("cluster", ""),
            "keyword": a.get("keyword", ""), "title": a.get("title", ""),
            "h1": a.get("h1", ""), "meta_desc": a.get("meta_desc", ""),
            "summary": a.get("summary", ""), "read_time": a.get("read_time", "7 min read"),
            "hero_image": a.get("hero_image", ""), "hero_alt": a.get("hero_alt", ""),
            "hero_caption": a.get("hero_caption", ""), "date": date,
            "related": a.get("related", []),
            "primary_link": a.get("primary_link", ""),
            "volume": a.get("volume"), "kd": a.get("kd"),
            "links": a.get("links", []),
        }
    META.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    frag_path = ROOT / "upgrade" / "_auto_fragments.json"
    existing = json.loads(frag_path.read_text(encoding="utf-8")) if frag_path.exists() else {}
    for o in out:
        existing[o["meta"]["slug"]] = o
    frag_path.write_text(json.dumps(existing, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"fragments written: {len(out)} -> {frag_path}")
    for o in out:
        print(" ", o["meta"]["slug"])


if __name__ == "__main__":
    main(sys.argv[1])
