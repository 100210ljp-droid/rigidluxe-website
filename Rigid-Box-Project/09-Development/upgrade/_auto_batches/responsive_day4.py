#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add responsive 800w/480w WebP variants and manifest entries for the Day 4 auto heroes.

upgrade/_build_responsive.py does not scan site/assets/images/auto/, so the auto
heroes are handled here: variants are written to site/assets/images/resp/ and
registered in upgrade/_image_manifest.json.
"""
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
AUTO = ROOT / "site" / "assets" / "images" / "auto"
RESP = ROOT / "site" / "assets" / "images" / "resp"
MANIFEST = ROOT / "upgrade" / "_image_manifest.json"

HEROES = [
    "blind-embossing-proof-raised-logo-hero.webp",
    "types-of-packaging-foam-gift-sets-hero.webp",
    "minimalist-packaging-simple-box-hero.webp",
]


def variants(src: Path):
    out = []
    with Image.open(src) as im:
        w, h = im.size
        for target_w in (800, 480):
            target_h = round(h * target_w / w)
            im2 = im.resize((target_w, target_h), Image.LANCZOS)
            name = f"{src.stem}-{target_w}w.webp"
            im2.save(RESP / name, "WEBP", quality=85, method=6)
            out.append({"w": target_w, "h": target_h, "webp": f"assets/images/resp/{name}", "avif": None})
    return out


def main():
    RESP.mkdir(parents=True, exist_ok=True)
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    for name in HEROES:
        src = AUTO / name
        if not src.exists():
            print("missing", name)
            continue
        with Image.open(src) as im:
            w, h = im.size
        key = f"assets/images/auto/{name}"
        manifest[key] = {"w": w, "h": h, "src": key, "variants": variants(src)}
        print("registered", key, w, "x", h)
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    print("manifest entries:", len(manifest))


if __name__ == "__main__":
    main()
