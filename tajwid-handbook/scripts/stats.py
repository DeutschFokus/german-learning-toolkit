#!/usr/bin/env python3
"""Content statistics of the built books, for the QA report (docs/QA-REPORT.md).

    python3 scripts/stats.py [student teacher quickref]   (default: all that are built)

Reads build/<book>.html, build/<book>.qlog.json and build/<book>.layout.json, and the
PDFs in dist/. Run scripts/build.py first.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

from bs4 import BeautifulSoup
from pypdf import PdfReader

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build import BOOKS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"


def book_stats(book: str) -> dict:
    soup = BeautifulSoup((BUILD / f"{book}.html").read_text(encoding="utf-8"), "lxml")
    log = json.loads((BUILD / f"{book}.qlog.json").read_text(encoding="utf-8"))
    lay = json.loads((BUILD / f"{book}.layout.json").read_text(encoding="utf-8"))
    pdf = PdfReader(str(ROOT / "dist" / f"{BOOKS[book][0]}.pdf"))

    def count(o):
        return sum(count(x) if isinstance(x, list) else 1 for x in o)

    verses = {tuple(map(int, re.match(r"(\d+):(\d+)", e["ref"]).groups())) for e in log}
    levels = Counter()
    for ex in soup.select(".ex"):
        b = ex.select_one(".lvl-badge")
        lvl = next((c for c in (b.get("class") or []) if re.fullmatch(r"l\d", c)), "?") if b else "?"
        levels["Level " + lvl[1:]] += 1
    boxes = Counter(b.get_text(strip=True) for b in soup.select(".box .bt .badge"))
    badges = Counter(b.get_text(strip=True) for b in soup.select(".badge"))
    return {
        "pages": lay["pages"],
        "bookmarks": count(pdf.outline) if pdf.outline else 0,
        "internal links": sum(len([a for a in (p.get("/Annots") or []) if a.get_object().get("/Subtype") == "/Link"]) for p in pdf.pages),
        "Qur'anic elements printed": len(log),
        "distinct verses": len(verses),
        "sūrahs": len({s for s, _ in verses}),
        "rule marks under words": sum(len(v) for e in log for v in e["marks"].values()),
        "lessons": len(soup.select(".lesson-head")),
        "exercises": len(soup.select(".ex")),
        "exercise items": len(soup.select(".ex-item")),
        "exercises by level": dict(sorted(levels.items())),
        "answers printed": len(soup.select(".answer")),
        "figures placed": len(soup.select("figure.fig")),
        "distinct figures": len({f.get("data-fig") for f in soup.select("figure.fig")}),
        "constructed drills": len(soup.select(".drill")),
        "common-mistake boxes": len(soup.select(".box.mistake")),
        "diagnostic cards (hear, cause, correction)": len(soup.select(".mfw")),
        "key takeaways": len(soup.select(".takeaway")),
        "self-check panels": len(soup.select(".panel.cando")),
        "labelled boxes": dict(sorted(boxes.items())),
        "label badges in all (boxes, tables, text)": dict(sorted(badges.items())),
    }


def main():
    books = sys.argv[1:] or [b for b in BOOKS if (BUILD / f"{b}.html").exists()]
    for b in books:
        print(f"## {BOOKS[b][1]}")
        for k, v in book_stats(b).items():
            print(f"- {k}: {v}")
        print()


if __name__ == "__main__":
    main()
