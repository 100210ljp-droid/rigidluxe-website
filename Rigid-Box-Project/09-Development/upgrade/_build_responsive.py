# -*- coding: utf-8 -*-
"""Generate 800w / 480w WebP + AVIF variants and a manifest for every raster image used on the site."""
import json, pathlib
from PIL import Image

SITE = pathlib.Path(__file__).resolve().parent.parent / "site"
IMG = SITE / "assets" / "images"
OUT = SITE / "assets" / "images" / "resp"
OUT.mkdir(parents=True, exist_ok=True)

manifest = {}
widths = [800, 480]
for f in sorted(IMG.glob("*.webp")):
    im = Image.open(f)
    w, h = im.size
    stem = f.stem
    entry = {"w": w, "h": h, "src": f"assets/images/{f.name}", "variants": []}
    for tw in widths:
        if tw >= w:
            continue
        th = round(h * tw / w)
        small = im.resize((tw, th), Image.LANCZOS)
        wp = OUT / f"{stem}-{tw}w.webp"
        small.save(wp, "WEBP", quality=78, method=5)
        av = OUT / f"{stem}-{tw}w.avif"
        try:
            small.save(av, "AVIF", quality=50)
            av_rel = f"assets/images/resp/{av.name}"
        except Exception as e:
            av_rel = None
        entry["variants"].append({"w": tw, "h": th, "webp": f"assets/images/resp/{wp.name}", "avif": av_rel})
    manifest[f"assets/images/{f.name}"] = entry

# also handle jpg if any
for f in sorted(IMG.glob("*.jpg")):
    pass

# 2026-12: reference-library product images (site/assets/images/ref/*.webp).
# They are emitted as <img width/height> and square 1:1 thumbs on the AIDA pages;
# 800w variants cover the gallery and the 480w variants cover mobile.
REF = IMG / "ref"
if REF.exists():
    for f in sorted(REF.glob("*.webp")):
        im = Image.open(f)
        w, h = im.size
        stem = f.stem
        entry = {"w": w, "h": h, "src": f"assets/images/ref/{f.name}", "variants": []}
        for tw in widths:
            if tw >= w:
                continue
            th = round(h * tw / w)
            small = im.resize((tw, th), Image.LANCZOS)
            wp = OUT / f"{stem}-{tw}w.webp"
            small.save(wp, "WEBP", quality=78, method=5)
            entry["variants"].append({"w": tw, "h": th, "webp": f"assets/images/resp/{wp.name}", "avif": None})
        manifest[f"assets/images/ref/{f.name}"] = entry
    print("ref entries:", sum(1 for k in manifest if "/ref/" in k))

pathlib.Path(__file__).resolve().parent.joinpath("_image_manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
print("manifest entries:", len(manifest), "variants:", sum(len(v["variants"]) for v in manifest.values()))
print("resp files:", len(list(OUT.glob("*"))))
