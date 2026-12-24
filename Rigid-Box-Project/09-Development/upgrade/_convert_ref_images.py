# -*- coding: utf-8 -*-
"""Convert downloaded jsbrandpacking images to WebP for the RigidLuxe site, with a source register."""
import json, pathlib, re, urllib.parse
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "_ref_dl"
OUT = ROOT.parent / "site" / "assets" / "images" / "ref"
OUT.mkdir(parents=True, exist_ok=True)

# skip brand logo strip image
SKIP = {"cropped-cropped-cropped-custom-paper-box-manufacturer-1.png"}

manifest = {}
for f in sorted(SRC.iterdir()):
    if f.name in SKIP or f.stat().st_size < 1000:
        continue
    try:
        im = Image.open(f).convert("RGB")
    except Exception:
        continue
    w, h = im.size
    # cap long edge at 1400
    if max(w, h) > 1400:
        s = 1400 / max(w, h)
        im = im.resize((round(w * s), round(h * s)), Image.LANCZOS)
        w, h = im.size
    stem = "js-" + re.sub(r"[^a-z0-9]+", "-", f.stem.lower()).strip("-")
    stem = re.sub(r"-+", "-", stem)[:70]
    name = stem + ".webp"
    im.save(OUT / name, "WEBP", quality=80, method=5)
    manifest[f"assets/images/ref/{name}"] = {
        "w": w, "h": h,
        "source_file": f.name,
        "source": "https://jsbrandpacking.com/wp-content/uploads/",
    }

(ROOT / "_ref_image_manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
print("converted:", len(manifest), "files")
