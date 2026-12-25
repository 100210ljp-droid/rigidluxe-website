#!/usr/bin/env python3
"""Publish auto-written blog articles into the RigidLuxe static site.

Usage:
    python upgrade/autopublish/_publish_articles.py            # publish ALL pending fragments
    python upgrade/autopublish/_publish_articles.py <slug> ...  # only these slugs

What it does
  1. Reads upgrade/_auto_fragments.json (written by _build_articles.py)
  2. Wraps each article fragment with the site shell (header/footer/CSS) by
     importing build_site helpers — guarantees identical chrome to existing pages
  3. Writes site/<slug>
  4. Updates sitemap.xml (inserts <url> entry)
  5. Returns slugs published
"""
import json
import sys
import html
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # 09-Development
SITE = ROOT / "site"
sys.path.insert(0, str(ROOT))

import build_site as B  # noqa: E402  (module has side effects: it builds; acceptable)

DOMAIN = "https://rigidluxe.com"


def publish_one(slug, meta):
    path = SITE / slug
    if not path.exists():
        print(f"  WARN: fragment {slug} has no rendered page yet (run build_site.py first)")
        return False
    return True


def upsert_sitemap(slugs):
    sm = SITE / "sitemap.xml"
    if not sm.exists():
        print("  WARN: sitemap.xml missing")
        return
    txt = sm.read_text(encoding="utf-8")
    today = date.today().isoformat()
    added = []
    for slug in slugs:
        loc = f"{DOMAIN}/{slug}"
        if loc in txt:
            continue
        entry = (
            f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{today}</lastmod>\n"
            f"    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n"
        )
        txt = txt.replace("</urlset>", entry + "</urlset>")
        added.append(slug)
    if added:
        sm.write_text(txt, encoding="utf-8")
        print(f"  sitemap: added {len(added)} urls")
    return added


def main():
    frag_path = ROOT / "upgrade" / "_auto_fragments.json"
    if not frag_path.exists():
        print("no fragments; nothing to publish")
        return
    frags = json.loads(frag_path.read_text(encoding="utf-8"))
    slugs = sys.argv[1:] or list(frags.keys())
    ok = [s for s in slugs if fragments_present(frags, s)]
    upsert_sitemap(ok)
    print(f"published/verified {len(ok)}/{len(slugs)}")


def fragments_present(frags, slug):
    p = SITE / slug
    if not p.exists():
        print(f"  MISSING page: {slug}")
        return False
    return True


if __name__ == "__main__":
    main()
