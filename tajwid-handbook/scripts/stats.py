#!/usr/bin/env python3
"""Content statistics of the built books, for the QA report (docs/QA-REPORT.md).

    python3 scripts/stats.py [student teacher quickref]   (default: all that are built)
    python3 scripts/stats.py --refs      writes docs/verified-references.md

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
from build import BOOKS, SURAH_EN  # noqa: E402
import quran  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"


def verses_of(ref: str) -> list[tuple[int, int]]:
    """'S:A', 'S:A/wN-M' or a reading block 'S:A1-A2' -> the verses it covers."""
    m = re.fullmatch(r"(\d+):(\d+)-(\d+)", ref)
    if m:
        s, a1, a2 = map(int, m.groups())
        return [(s, a) for a in range(a1, a2 + 1)]
    s, a, *_ = quran.parse_ref(ref)
    return [(s, a)]


def printed(book: str) -> tuple[BeautifulSoup, list[dict]]:
    """The book's HTML and the log entries of the Qur'anic elements it actually prints.

    The build log also holds excerpts that were evaluated but not printed (answers, which
    appear only in the Teacher Edition), so it is matched against the data-ref elements."""
    soup = BeautifulSoup((BUILD / f"{book}.html").read_text(encoding="utf-8"), "lxml")
    log = json.loads((BUILD / f"{book}.qlog.json").read_text(encoding="utf-8"))
    want = Counter()
    for el in soup.select("[data-ref]"):
        for s, a in verses_of(el["data-ref"]):
            want[(el["data-ref"] if "-" not in el["data-ref"].split(":")[1] or "/" in el["data-ref"] else f"{s}:{a}")] += 1
    entries = []
    for e in log:
        if want[e["ref"]] > 0:
            want[e["ref"]] -= 1
            entries.append(e)
    missing = +want
    if missing:
        raise SystemExit(f"{book}: printed elements without a log entry: {dict(missing)}")
    return soup, entries


def book_stats(book: str) -> dict:
    soup, log = printed(book)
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
        "Qur'anic elements printed": len(soup.select("[data-ref]")),
        "distinct verses": len(verses),
        "sūrahs": len({s for s, _ in verses}),
        "words with a rule mark": len(soup.select("[data-ref] .w")),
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


def refs_table() -> str:
    """Every verse printed in any book: words printed, rule marks, books. Checked by validate.py (Q2)."""
    rows: dict[tuple[int, int], dict] = {}
    short = {"student": "S", "teacher": "T", "quickref": "Q"}
    for book in BOOKS:
        if not (BUILD / f"{book}.html").exists():
            continue
        for e in printed(book)[1]:
            s, a, w1, w2 = quran.parse_ref(e["ref"])
            r = rows.setdefault((s, a), {"words": set(), "marks": set(), "books": set()})
            n = len(quran.excerpt_words(f"{s}:{a}"))
            r["words"].update(range(w1 or 1, (w2 or w1 or n) + 1) if w1 else range(1, n + 1))
            for idx, codes in e["marks"].items():
                r["marks"].update(f"w{idx} {c}" for c in codes)
            r["books"].add(short[book])
    out = ["# Verified Qur'anic references", "",
           "Generated by `python3 scripts/stats.py --refs` from the build logs. Every verse below is printed",
           "from the Tanzil text through scripts/quran.py, and validate.py compares each printed excerpt with",
           "it at every build (check Q2). Books: S = Student Edition, T = Teacher Edition, Q = Quick Reference.",
           "Words are counted from 1 in the Tanzil text, without the basmalah that Tanzil prefixes to verse 1.", "",
           f"{len(rows)} verses from {len({s for s, _ in rows})} sūrahs.", "",
           "| Ref | Sūrah | Words printed | Rule marks | Books |", "|---|---|---|---|---|"]
    for (s, a), r in sorted(rows.items()):
        n = len(quran.excerpt_words(f"{s}:{a}"))
        ws = sorted(r["words"])
        if ws == list(range(1, n + 1)):
            words = f"whole verse ({n})"
        else:
            spans, start = [], ws[0]
            for prev, cur in zip(ws, ws[1:] + [None]):
                if cur != prev + 1:
                    spans.append(f"{start}" if start == prev else f"{start}–{prev}")
                    start = cur
            words = ", ".join(spans) + f" of {n}"
        marks = ", ".join(sorted(r["marks"], key=lambda m: (int(m.split()[0][1:]), m))) or "—"
        out.append(f"| {s}:{a} | {SURAH_EN.get(s, quran.surah_name(s))} | {words} | {marks} | {' '.join(b for b in 'STQ' if b in r['books'])} |")
    return "\n".join(out) + "\n"


def main():
    if "--refs" in sys.argv:
        (ROOT / "docs").mkdir(exist_ok=True)
        (ROOT / "docs" / "verified-references.md").write_text(refs_table(), encoding="utf-8")
        print("wrote docs/verified-references.md")
        return
    books = sys.argv[1:] or [b for b in BOOKS if (BUILD / f"{b}.html").exists()]
    for b in books:
        print(f"## {BOOKS[b][1]}")
        for k, v in book_stats(b).items():
            print(f"- {k}: {v}")
        print()


if __name__ == "__main__":
    main()
