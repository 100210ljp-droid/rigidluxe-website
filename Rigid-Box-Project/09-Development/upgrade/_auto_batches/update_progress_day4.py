#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
from pathlib import Path

p = Path("upgrade/autopublish/rigidluxe-us-24-progress.json")
d = json.loads(p.read_text(encoding="utf-8"))

for h in d["history"]:
    if h.get("day") == 3 and h.get("status") == "pending_push":
        h["status"] = "verified"
        h["notes"] = ("Pushed successfully on 2026-12-30 (commit 7e7c68d carried the Day 3 HTML) and verified live: "
                      "HTTP 200, title and body complete, hero image visible, listed on /blog.html.")

new = [
    {
        "day": 4, "id": "066", "slug": "blind-embossing-proof-raised-logo.html",
        "title": "Blind Embossing: How to Proof a Raised Logo | RigidLuxe",
        "url": "https://rigidluxe.com/blind-embossing-proof-raised-logo",
        "keyword": "blind embossing", "volume": 720, "kd": 15,
        "primary_link": "/embossing-debossing.html", "status": "verified",
        "notes": ("No substitution. Local build, audit_fix_patch, _audit_urls and qa-check (Passed: true) plus "
                  "article QA on desktop and mobile (passed: true). Hero image generated via ImageGen and stored as "
                  "1200x800 q85 WebP with 800w/480w responsive variants and manifest entries. git push first failed "
                  "with a github.com connection reset, then succeeded through an alternate GitHub IP. Verified live: "
                  "HTTP 200, zero Chinese characters, 4 FAQ items, 2 tables, 10 quote CTAs, body links to "
                  "/embossing-debossing.html and /materials-and-finishes.html, listed on /blog.html."),
        "published_at": "2026-12-30T09:46+08:00",
    },
    {
        "day": 4, "id": "186", "slug": "types-of-packaging-foam-gift-sets.html",
        "title": "Types of Packaging Foam for Luxury Gift Sets | RigidLuxe",
        "url": "https://rigidluxe.com/types-of-packaging-foam-gift-sets",
        "keyword": "types of packaging foam", "volume": 170, "kd": 0,
        "primary_link": "/inserts.html", "status": "verified",
        "notes": ("No substitution. Full QA chain passed. Hero generated via ImageGen and stored as 1200x800 q85 WebP "
                  "with responsive variants. Push succeeded through an alternate GitHub IP. Verified live: HTTP 200, "
                  "4 FAQ items, 2 tables, 10 quote CTAs, body links to /inserts.html and "
                  "/foam-versus-paper-inserts.html, listed on /blog.html."),
        "published_at": "2026-12-30T09:46+08:00",
    },
    {
        "day": 4, "id": "151", "slug": "minimalist-packaging-simple-box.html",
        "title": "Minimalist Packaging: Where to Spend on a | RigidLuxe",
        "url": "https://rigidluxe.com/minimalist-packaging-simple-box",
        "keyword": "minimalist packaging", "volume": 110, "kd": 0,
        "primary_link": "/materials-and-finishes.html", "status": "verified",
        "notes": ("No substitution. Full QA chain passed. Hero generated via ImageGen and stored as 1200x800 q85 WebP "
                  "with responsive variants. Push succeeded through an alternate GitHub IP. Verified live: HTTP 200, "
                  "4 FAQ items, 1 table, 10 quote CTAs, body links to /materials-and-finishes.html and "
                  "/luxury-gift-packaging.html, listed on /blog.html."),
        "published_at": "2026-12-30T09:46+08:00",
    },
]

d["history"].extend(new)
d["last_completed_day"] = 4
d["published_count"] = sum(1 for h in d["history"] if h.get("status") == "verified")
d["remaining_count"] = d["total_target"] - d["published_count"]
d["last_run_at"] = "2026-12-30T09:46+08:00"
p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("published:", d["published_count"], "remaining:", d["remaining_count"],
      "last_day:", d["last_completed_day"], "history:", len(d["history"]))
