#!/usr/bin/env python3
"""Rasterise PDF pages with PDFium for visual QA.
   python3 scripts/preview.py dist/x.pdf [pages e.g. 1,3-5] [scale]"""
import sys, os, pypdfium2 as p
pdf = p.PdfDocument(sys.argv[1]); n = len(pdf)
sel = range(1, n + 1)
if len(sys.argv) > 2 and sys.argv[2] != "all":
    sel = []
    for part in sys.argv[2].split(","):
        a, _, b = part.partition("-"); sel += range(int(a), int(b or a) + 1)
scale = float(sys.argv[3]) if len(sys.argv) > 3 else 1.4
out = os.path.join("build", "png", os.path.splitext(os.path.basename(sys.argv[1]))[0]); os.makedirs(out, exist_ok=True)
for i in sel:
    f = f"{out}/p{i:03d}.png"; pdf[i - 1].render(scale=scale).to_pil().save(f); print(f)
