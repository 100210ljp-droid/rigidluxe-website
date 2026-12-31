#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
from pathlib import Path

p = Path("upgrade/autopublish/rigidluxe-us-24-progress.json")
d = json.loads(p.read_text(encoding="utf-8"))

new = [
  {
    "day": 5, "id": "164", "slug": "foil-stamping-textured-paper-coverage.html",
    "title": "Foil Stamping: How to Check Coverage on | RigidLuxe",
    "url": "https://rigidluxe.com/foil-stamping-textured-paper-coverage",
    "keyword": "foil stamping", "volume": 1600, "kd": 9,
    "primary_link": "/hot-foil-stamping.html", "status": "verified",
    "notes": "No substitution. Local build, audit_fix_patch, _audit_urls and qa-check (Passed: true) plus article QA on desktop and mobile (passed: true). Hero image generated via ImageGen and stored as 1200x800 q85 WebP with 800w/480w responsive variants and manifest entries. git push succeeded through alternate GitHub IP. Verified live: HTTP 200, zero Chinese characters, 4 FAQ items, 2 tables, 10 quote CTAs, body links to /hot-foil-stamping.html and /custom-printing.html, listed on /blog.html.",
    "published_at": "2026-12-31T11:30+08:00",
  },
  {
    "day": 5, "id": "196", "slug": "hat-boxes-crown-brim-fit.html",
    "title": "Hat Boxes: How to Fit the Crown and Protect the | RigidLuxe",
    "url": "https://rigidluxe.com/hat-boxes-crown-brim-fit",
    "keyword": "hat boxes", "volume": 2900, "kd": 14,
    "primary_link": "/hats-packaging.html", "status": "verified",
    "notes": "No substitution. Full QA chain passed. Hero generated via ImageGen and stored as 1200x800 q85 WebP with responsive variants. Push succeeded through alternate GitHub IP. Verified live: HTTP 200, 4 FAQ items, 2 tables, 10 quote CTAs, body links to /hats-packaging.html and /round-rigid-boxes.html, listed on /blog.html.",
    "published_at": "2026-12-31T11:30+08:00",
  },
  {
    "day": 5, "id": "159", "slug": "paper-thickness-chart-gsm-caliper.html",
    "title": "Paper Thickness Chart: Reading GSM, Caliper and | RigidLuxe",
    "url": "https://rigidluxe.com/paper-thickness-chart-gsm-caliper",
    "keyword": "paper thickness chart", "volume": 480, "kd": 19,
    "primary_link": "/materials-and-finishes.html", "status": "verified",
    "notes": "No substitution. Full QA chain passed. Hero generated via ImageGen and stored as 1200x800 q85 WebP with responsive variants. Push succeeded through alternate GitHub IP. Verified live: HTTP 200, 4 FAQ items, 2 tables, 10 quote CTAs, body links to /materials-and-finishes.html and /materials-library.html, listed on /blog.html.",
    "published_at": "2026-12-31T11:30+08:00",
  },
]

d["history"].extend(new)
d["last_completed_day"] = 5
d["published_count"] = sum(1 for h in d["history"] if h.get("status") == "verified")
d["remaining_count"] = d["total_target"] - d["published_count"]
d["last_run_at"] = "2026-12-31T11:30+08:00"
p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("updated progress", d["published_count"], d["remaining_count"], d["last_completed_day"])
