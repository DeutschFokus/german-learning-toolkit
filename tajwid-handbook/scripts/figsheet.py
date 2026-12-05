"""Render all SVG figures on one HTML sheet for visual QA: build/figsheet.html"""
from pathlib import Path
R=Path(__file__).resolve().parent.parent
items=''.join(f'<div class=f><h4>{p.stem}</h4>{p.read_text()}</div>' for p in sorted((R/'assets/svg').glob('*.svg')))
(R/'build/figsheet.html').write_text(f'''<!doctype html><meta charset=utf-8><link rel=stylesheet href="../styles/fonts.css"><link rel=stylesheet href="../styles/tokens.css"><style>body{{background:#fff;width:900px;font-family:Inter}} .f{{border-bottom:1px solid #ccc;padding:10px}} svg{{width:100%;height:auto}}</style>{items}''')
