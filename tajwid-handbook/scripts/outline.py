#!/usr/bin/env python3
"""Finish a rendered PDF: correct bookmark titles and set viewer preferences.

Chromium builds each bookmark title from the laid-out lines of its heading and drops
the space where the heading wraps ("Stopping, Starting andSpecial Cases"). render.js
records the real heading texts in build/<book>.layout.json; finish() puts them back.
A title is replaced only when it equals a heading text with all whitespace ignored, so
nothing else can change.

The PDF is updated incrementally: Chromium's bytes stay as they are and only the
changed objects are appended.

    python3 scripts/outline.py <book>      (normally run by build.py)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from pypdf import PdfWriter
from pypdf.generic import BooleanObject, DictionaryObject, NameObject, TextStringObject

ROOT = Path(__file__).resolve().parent.parent


def _key(t: str) -> str:
    return re.sub(r"\s+", "", t)


def finish(pdf: Path, headings: list[str]) -> int:
    want = {_key(h): h for h in headings}
    w = PdfWriter(str(pdf), incremental=True)
    root = w.root_object
    fixed = 0

    def walk(node):
        nonlocal fixed
        item = node.get("/First")
        while item is not None:
            it = item.get_object()
            title = str(it.get("/Title", ""))
            good = want.get(_key(title))
            if good is not None and good != title:
                it[NameObject("/Title")] = TextStringObject(good)
                fixed += 1
            if "/First" in it:
                walk(it)
            item = it.get("/Next")

    if "/Outlines" in root:
        walk(root["/Outlines"].get_object())
    # open with the bookmarks panel, and show the document title rather than the file name
    root[NameObject("/PageMode")] = NameObject("/UseOutlines")
    prefs = root.get("/ViewerPreferences")
    prefs = prefs.get_object() if prefs is not None else DictionaryObject()
    prefs[NameObject("/DisplayDocTitle")] = BooleanObject(True)
    root[NameObject("/ViewerPreferences")] = prefs
    w.write(str(pdf))
    return fixed


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "scripts"))
    from build import BOOKS  # noqa: E402
    for book in sys.argv[1:] or list(BOOKS):
        lay = json.loads((ROOT / "build" / f"{book}.layout.json").read_text(encoding="utf-8"))
        n = finish(ROOT / "dist" / f"{BOOKS[book][0]}.pdf", lay["headings"])
        print(f"{book}: {n} bookmark titles restored")
