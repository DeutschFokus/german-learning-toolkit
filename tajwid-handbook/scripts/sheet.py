#!/usr/bin/env python3
"""Contact sheets (2x2 pages per image) for fast visual QA.
   python3 scripts/sheet.py dist/x.pdf [first-last]"""
import sys, os, pypdfium2 as p
from PIL import Image
pdf = p.PdfDocument(sys.argv[1]); n = len(pdf)
a, b = (1, n)
if len(sys.argv) > 2:
    x, _, y = sys.argv[2].partition("-"); a, b = int(x), int(y or x)
out = os.path.join("build", "sheets", os.path.splitext(os.path.basename(sys.argv[1]))[0]); os.makedirs(out, exist_ok=True)
pages = list(range(a, min(b, n) + 1))
for k in range(0, len(pages), 4):
    grp = pages[k:k + 4]
    ims = [pdf[i - 1].render(scale=1.05).to_pil() for i in grp]
    w, h = ims[0].size
    sheet = Image.new("RGB", (w * 2 + 12, h * 2 + 12), "#777")
    for j, im in enumerate(ims):
        sheet.paste(im, ((j % 2) * (w + 12), (j // 2) * (h + 12)))
    f = f"{out}/s{grp[0]:03d}-{grp[-1]:03d}.png"; sheet.save(f); print(f)
