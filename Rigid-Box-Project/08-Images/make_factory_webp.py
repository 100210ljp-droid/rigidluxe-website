#!/usr/bin/env python3
"""Crop and resize source factory photos to site 1200x675 WebP."""
from pathlib import Path
from PIL import Image

SRC = Path(__file__).resolve().parent
OUT = Path("E:/2026-12-19-06-53-52/Rigid-Box-Project/09-Development/site/assets/images")
OUT.mkdir(parents=True, exist_ok=True)

TARGET = (1200, 675)
QUALITY = 85

# (source_relative, output_filename)
MAPPING = [
    ("24-Peer-Factory/risun_p05-2-s02-img1.webp", "factory-production.webp"),
    ("24-Peer-Factory/risun_p05-2-s03-img5.webp", "factory-floor.webp"),
    ("24-Peer-Factory/risun_p05-2-s03-img2.webp", "factory-printing-press.webp"),
    ("24-Peer-Factory/risun_p05-2-s03-img4.webp", "factory-die-cutting.webp"),
    ("23-Real-Photos/p_12884573.jpg", "factory-foil-stamping.webp"),
    ("24-Peer-Factory/risun_p05-2-s04-img2.webp", "factory-box-wrapping.webp"),
    ("24-Peer-Factory/risun_p05-2-s04-img4.webp", "factory-quality-control.webp"),
    ("23-Real-Photos/p_6169022.jpg", "factory-export-packing.webp"),
    ("23-Real-Photos/p_9594430.jpg", "factory-design-studio.webp"),
]


def crop_fill(im, target):
    tw, th = target
    aspect = tw / th
    w, h = im.size
    # resize so target fits entirely, then center crop
    if w / h > aspect:
        # image is wider: fit height, crop width
        new_h = th
        new_w = int(w * th / h)
        im = im.resize((new_w, new_h), Image.Resampling.LANCZOS)
        left = (new_w - tw) // 2
        im = im.crop((left, 0, left + tw, th))
    else:
        # image is taller or equal: fit width, crop height
        new_w = tw
        new_h = int(h * tw / w)
        im = im.resize((new_w, new_h), Image.Resampling.LANCZOS)
        top = (new_h - th) // 2
        im = im.crop((0, top, tw, top + th))
    return im


for rel, out_name in MAPPING:
    src_path = SRC / rel
    im = Image.open(src_path).convert("RGB")
    im = crop_fill(im, TARGET)
    out_path = OUT / out_name
    im.save(out_path, "webp", quality=QUALITY, method=6)
    print(f"{out_name} <- {rel} ({im.size})")

print("done")
