#!/usr/bin/env python3
"""Turns the originals in tools/originals/ into the optimized web images in public/img/.
Run after adding or replacing a work image:  python3 tools/prepare_images.py  (needs: pip install pillow)
Naming: tools/originals/<id>.jpg|png|webp  ->  public/img/work/<id>.webp (full), <id>-t.webp (4:3 thumbnail)
"""
import os, glob
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(HERE, "originals"); OUT = os.path.join(HERE, "..", "public", "img")
os.makedirs(os.path.join(OUT, "work"), exist_ok=True)

def top_crop(im, ratio):  # keep the top of tall screenshots (the hero), ratio = h/w
    w, h = im.size; ch = min(h, int(w * ratio)); cw = int(ch / ratio)
    x = (w - cw) // 2
    return im.crop((x, 0, x + cw, ch))

for p in sorted(glob.glob(os.path.join(SRC, "*"))):
    name, ext = os.path.splitext(os.path.basename(p))
    im = Image.open(p).convert("RGB")
    if name == "founder":
        im.thumbnail((760, 1100)); im.save(os.path.join(OUT, "founder.webp"), "WEBP", quality=84, method=6)
        sq = im.copy(); sq.thumbnail((480, 700)); sq.save(os.path.join(OUT, "founder-sm.webp"), "WEBP", quality=82, method=6); continue
    if name.startswith("svc-"):  # square service backgrounds (top of the design)
        t = top_crop(im, 1.0).resize((640, 640), Image.LANCZOS); t.save(os.path.join(OUT, name + ".webp"), "WEBP", quality=80, method=6); continue
    if im.width > 1000: im = im.resize((1000, int(im.height * 1000 / im.width)), Image.LANCZOS)
    im.save(os.path.join(OUT, "work", name + ".webp"), "WEBP", quality=84, method=6)
    top_crop(im, .75).resize((640, 480), Image.LANCZOS).save(os.path.join(OUT, "work", name + "-t.webp"), "WEBP", quality=80, method=6)
    top_crop(im, 1.25).resize((560, 700), Image.LANCZOS).save(os.path.join(OUT, "work", name + "-p.webp"), "WEBP", quality=80, method=6)
print("done")
