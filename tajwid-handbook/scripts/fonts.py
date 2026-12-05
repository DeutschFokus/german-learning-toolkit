#!/usr/bin/env python3
"""Static font instances for print.

Chromium writes a variable font into a PDF as a Type 3 font: glyph procedures
without hinting, which screen viewers draw less crisply and print preflight
checks often reject. The books therefore use static instances cut from the
variable masters in fonts/. The SIL OFL 1.1 allows this.

Names. Source Serif 4 declares "Reserved Font Name 'Source'" in its copyright
notice (name ID 0), and OFL condition 3 forbids a Modified Version to use a
Reserved Font Name. Its instances are therefore named "Handbook Serif"; the
copyright and licence records of the master are kept in every instance. Inter
reserves no name, and its instances keep it.

    python3 scripts/fonts.py [--force]

Writes fonts/static/*.ttf and styles/fonts.css (one @font-face per instance).
build.py runs this first; instances are cut again only when this spec, a
master font or the fontTools version changes.

Optical size. The masters have an "opsz" axis that Chromium would set from
the font size. Static fonts cannot follow the size, so each text role gets the
instance nearest to the sizes it is set in:
  Handbook Serif          opsz 12  running text, tables, captions (7-12 pt)
  Handbook Serif Op20     opsz 20  only weight 300: large numerals in figures
  Handbook Serif Lead     opsz 20  lead paragraphs, cover subtitle (11-13 pt)
  Handbook Serif Subhead  opsz 30  .h3 sub-heads
  Handbook Serif Display  opsz 60  h1, h2, part numbers
  Inter                   opsz 14  all sans text (set below 14 px)
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import fontTools
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "fonts"
OUT = SRC / "static"
CSS = ROOT / "styles" / "fonts.css"

SERIF = "Handbook Serif"  # instances of Source Serif 4, renamed (see above)

# (CSS family, master file, style, opsz, weights)
FAMILIES = [
    (SERIF, "SourceSerif4.ttf", "normal", 12, [400, 600, 650, 700]),
    (SERIF, "SourceSerif4-Italic.ttf", "italic", 12, [400, 650]),
    (SERIF, "SourceSerif4.ttf", "normal", 20, [300]),
    (SERIF + " Lead", "SourceSerif4.ttf", "normal", 20, [400, 650]),
    (SERIF + " Lead", "SourceSerif4-Italic.ttf", "italic", 20, [400]),
    (SERIF + " Subhead", "SourceSerif4.ttf", "normal", 30, [600]),
    (SERIF + " Display", "SourceSerif4.ttf", "normal", 60, [300, 500, 600]),
    ("Inter", "Inter.ttf", "normal", 14, [400, 500, 600, 650, 700]),
]


def instances():
    for family, master, style, opsz, weights in FAMILIES:
        for w in weights:
            slug = family.lower().replace(" ", "-")
            name = f"{slug}-{style}-{w}" + (f"-op{opsz}" if family == SERIF and opsz != 12 else "")
            yield dict(family=family, master=master, style=style, opsz=opsz, weight=w, file=f"{name}.ttf")


def spec_hash() -> str:
    h = hashlib.sha256(json.dumps(FAMILIES).encode())
    h.update(fontTools.version.encode())
    for m in sorted({f[1] for f in FAMILIES}):
        h.update((SRC / m).read_bytes())
    return h.hexdigest()


def set_names(font: TTFont, inst: dict) -> None:
    """Give each instance its own family / PostScript name, so the PDF lists it honestly."""
    family = inst["family"] + ("" if inst["opsz"] in (12, 14) or inst["family"] != SERIF else f" Op{inst['opsz']}")
    sub = f"W{inst['weight']}" + (" Italic" if inst["style"] == "italic" else "")
    ps = (family.replace(" ", "") + "-" + sub.replace(" ", ""))[:63]
    name = font["name"]
    for rec in list(name.names):
        if rec.nameID in (1, 2, 3, 4, 6, 16, 17, 21, 22, 25):
            name.removeNames(nameID=rec.nameID)
    for nid, val in ((1, family), (2, "Italic" if inst["style"] == "italic" else "Regular"),
                     (3, f"{ps};static instance"), (4, f"{family} {sub}"), (6, ps),
                     (16, family), (17, sub)):
        name.setName(val, nid, 3, 1, 0x409)
        name.setName(val, nid, 1, 0, 0)
    font["OS/2"].usWeightClass = inst["weight"]


def build(force: bool = False) -> list[Path]:
    OUT.mkdir(exist_ok=True)
    stamp = OUT / ".spec"
    want = spec_hash()
    todo = list(instances())
    if not force and stamp.exists() and stamp.read_text() == want and all((OUT / i["file"]).exists() for i in todo):
        write_css(todo)
        return []
    for old in OUT.glob("*.ttf"):
        old.unlink()
    made = []
    for inst in todo:
        vf = TTFont(SRC / inst["master"])
        axes = {a.axisTag for a in vf["fvar"].axes}
        loc = {"wght": inst["weight"]}
        if "opsz" in axes:
            loc["opsz"] = inst["opsz"]
        font = instancer.instantiateVariableFont(vf, loc)
        set_names(font, inst)
        path = OUT / inst["file"]
        font.save(path)
        made.append(path)
        print(f"  font {path.relative_to(ROOT)}")
    stamp.write_text(want)
    write_css(todo)
    return made


def write_css(todo: list[dict]) -> None:
    lines = ["/* GENERATED by scripts/fonts.py from fonts/*.ttf (variable masters, SIL OFL 1.1). Do not edit. */"]
    for i in todo:
        lines.append(f'@font-face {{ font-family: "{i["family"]}"; src: url("../fonts/static/{i["file"]}"); '
                     f'font-weight: {i["weight"]}; font-style: {i["style"]}; }}')
    text = "\n".join(lines) + "\n"
    if not CSS.exists() or CSS.read_text(encoding="utf-8") != text:
        CSS.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    made = build(force="--force" in sys.argv)
    print(f"static fonts: {len(made)} cut, {len(list(instances()))} in spec -> {CSS.relative_to(ROOT)}")
