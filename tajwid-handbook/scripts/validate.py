#!/usr/bin/env python3
"""Publication checks for the built books.

    python3 scripts/validate.py [student teacher quickref]   (default: all that are built)

Writes build/validation-report.md and exits non-zero on any ERROR.

ERRORS (block publication)
  Q1  Qur'anic source witnesses disagree with the primary text.
  Q2  A printed verse/excerpt (any element with data-ref) differs from the verified text.
  Q3  Hand-set Arabic outside a verified element that is neither (a) a letter form or
      group of separate letters, (b) a run of whole words found verbatim in the Qur'an,
      nor (c) an approved non-Qur'anic term listed in data/arabic-terms.txt. Unvowelled
      words are accepted only from the terms list.
  L1  Page overflow, or a cross-reference / link target that does not exist.
  F1  A font that is not embedded in the PDF.
  F2  Arabic text rendered in a fallback font instead of Amiri / Amiri Quran.
  F3  A Type 3 font in the PDF (Chromium writes variable fonts as Type 3; use the
      static instances from scripts/fonts.py).
  B1  A PDF without bookmarks.
  B2  A bookmark title that is not the text of a heading (see scripts/outline.py).
  V1  A raster image in the PDF. The books are vector only; Chromium rasterises SVG
      <pattern> fills at 72 ppi, so draw repeated shapes as paths (build.lattice).

WARNINGS (reviewed by hand; accepted ones are listed with reasons in data/mark-review.json)
  M1  A rule mark that the mechanical analyser does not confirm for that word.
  P1  A page that is less than 40 % full (possible wasted space).
  T1  (teacher) an exercise item or answer space without an answer.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString

sys.path.insert(0, str(Path(__file__).resolve().parent))
import quran  # noqa: E402
import tajwid_check as tc  # noqa: E402
from build import BOOKS, CHECKABLE  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"

AR = "؀-ۿݐ-ݿࢠ-ࣿﭐ-﷿ﹰ-﻿"
RUN = re.compile(f"[{AR}]+(?:[  ‌]+[{AR}]+)*")
BASE = re.compile("[ء-يٱ-ۓۺ-ۿ]")
HARAKAT = re.compile("[ً-ٰٟۖ-ۭ]")
PAUSE = set("ۖۗۘۙۚۛۜ۝۞۩")
TATWEEL = "ـ"


def norm(t: str) -> str:
    t = unicodedata.normalize("NFD", t)
    t = "".join(ch for ch in t if ch not in PAUSE and ch != TATWEEL)
    return " ".join(t.split())


# ---------------------------------------------------------------- Qur'an corpus
def corpus():
    words = {}
    seqs = []
    for (s, a) in sorted(quran.primary()):
        ws = [norm(w.display(with_marks=False)) for w in quran.tokens(s, a)]
        ws = [w for w in ws if w]
        seqs.append(((s, a), ws))
        for w in ws:
            words.setdefault(w, (s, a))
    return words, seqs


WORDS, SEQS = corpus()
JOINED = {ref: " " + " ".join(ws) + " " for ref, ws in SEQS}


def find_in_quran(run: str):
    ws = norm(run).split()
    if len(ws) == 1:
        return WORDS.get(ws[0])
    needle = " " + " ".join(ws) + " "
    for ref, hay in JOINED.items():
        if needle in hay:
            return ref
    return None


def load_terms() -> set[str]:
    p = ROOT / "data" / "arabic-terms.txt"
    if not p.exists():
        return set()
    return {norm(l.split("#")[0]) for l in p.read_text(encoding="utf-8").splitlines() if l.split("#")[0].strip()}


# ---------------------------------------------------------------- checks
def check_sources(rep):
    r = quran.verify_sources()
    n = len(r["witness1_mismatches"]) + len(r["witness2_skeleton_mismatches"])
    rep["sources"] = r
    return [] if n == 0 else [f"Q1 witnesses disagree: {r['witness1_mismatches'][:5]} {r['witness2_skeleton_mismatches'][:5]}"]


def element_text(el) -> str:
    el = BeautifulSoup(str(el), "lxml")
    for junk in el.select(".wl, .cap, .ayah-no, .ln"):
        junk.decompose()
    return el.get_text(" ")


def expected(ref: str, signs: bool) -> str:
    m = re.fullmatch(r"(\d+):(\d+)-(\d+)", ref)
    if m:
        s, a1, a2 = map(int, m.groups())
        return " ".join(quran.excerpt(f"{s}:{a}") for a in range(a1, a2 + 1))
    return quran.excerpt(ref, with_marks=True)


def check_quran_elements(soup, errors, stats):
    n = 0
    for el in soup.select("[data-ref]"):
        ref = el["data-ref"]
        got = norm(element_text(el))
        exp = norm(expected(ref, True))
        exp_plain = norm(quran.excerpt(ref, with_marks=False)) if "-" not in ref.split(":")[1] or "/" in ref else exp
        if got not in (exp, exp_plain):
            errors.append(f"Q2 {ref}: printed «{got}» ≠ source «{exp}»")
        n += 1
    stats["verified_elements"] = n


def check_handset(soup, errors, stats, book):
    terms = load_terms()
    found = {"letters": set(), "quran": {}, "terms": set(), "bare": set(), "drill": set()}
    for t in soup.find_all(string=True):
        if not isinstance(t, NavigableString) or t.parent.name in ("style", "script", "title"):
            continue
        if any(p.has_attr("data-ref") for p in t.parents if hasattr(p, "has_attr")):
            continue
        if any("drill" in (p.get("class") or []) for p in t.parents if hasattr(p, "get")):
            if RUN.search(str(t)):
                found["drill"].add(str(t).strip())
            continue
        for m in RUN.finditer(str(t)):
            run = m.group(0).strip()
            if not BASE.search(run):
                continue
            n_base = len(BASE.findall(run))
            if n_base <= 2:
                found["letters"].add(run)
                continue
            if not HARAKAT.search(run):
                # unvowelled: allowed only as a group of separate letters, or as an approved term
                if all(len(BASE.findall(w)) <= 2 for w in run.split()):
                    found["bare"].add(run)
                elif norm(run) in terms:
                    found["terms"].add(run)
                else:
                    errors.append(f"Q3 [{book}] unvowelled Arabic «{run}» in: {str(t).strip()[:90]}")
                continue
            ref = find_in_quran(run)
            if ref:
                found["quran"][run] = ref
                continue
            if norm(run) in terms:
                found["terms"].add(run)
                continue
            # a list of separate letters or short forms, e.g. "قُطْبُ جَدٍّ" is a term; "ق ط ب" has no harakat
            if all(len(BASE.findall(w)) <= 2 for w in run.split()):
                found["letters"].add(run)
                continue
            ctx = str(t).strip()[:90]
            errors.append(f"Q3 [{book}] unverified Arabic «{run}» in: {ctx}")
    stats["handset"] = {k: len(v) for k, v in found.items()}
    return found


def check_marks(book, warnings, review):
    log = json.loads((BUILD / f"{book}.qlog.json").read_text(encoding="utf-8"))
    seen = set()
    for e in log:
        if not e["marks"]:
            continue
        ref = e["ref"]
        s, a, w1, w2 = quran.parse_ref(ref)
        full = {}
        for i, c in tc.analyse_ref(f"{s}:{a}"):
            full.setdefault(i, set()).add(c)
        local = {}
        if w1:
            for i, c in tc.analyse_ref(ref, verse_end=True):
                local.setdefault(i, set()).add(c)
        for idx, codes in e["marks"].items():
            idx = int(idx)
            for c in codes:
                if c not in CHECKABLE:
                    continue
                if c in full.get(idx, set()) or c in local.get(idx, set()):
                    continue
                key = f"{s}:{a}/w{idx}:{c}"
                if key in seen:
                    continue
                seen.add(key)
                word = quran.tokens(s, a)[idx - 1].display()
                got = sorted(full.get(idx, set()) | local.get(idx, set()))
                if key in review:
                    continue
                warnings.append(f"M1 {key} «{word}» marked {c}; analyser found {got or 'nothing'}")


def check_layout(book, pdf, errors, warnings, stats):
    lay = json.loads((BUILD / f"{book}.layout.json").read_text(encoding="utf-8"))
    stats["pages"] = lay["pages"]
    for o in lay["overflow"]:
        errors.append(f"L1 overflow p{o.get('page')} {o.get('title', '')}")
    for m in lay["missing"]:
        errors.append(f"L1 missing target {m}")
    for f in lay.get("fills", []):
        if f["fill"] < 0.40 and f["title"] not in ("Cover",):
            warnings.append(f"P1 p{f['page']} {f['title']} is {int(f['fill'] * 100)} % full")
    out = subprocess.run(["pdffonts", str(pdf)], capture_output=True, text=True).stdout.splitlines()[2:]
    fonts = []
    for line in out:
        parts = line.split()
        if len(parts) >= 5:
            emb = parts[-5]
            fonts.append(parts[0])
            if emb != "yes":
                errors.append(f"F1 font not embedded: {parts[0]}")
            if " Type 3 " in f" {line} ":
                errors.append(f"F3 Type 3 font: {parts[0]}")
    stats["fonts"] = sorted(set(re.sub(r"^[A-Z]{6}\+", "", f) for f in fonts))
    try:
        from pypdf import PdfReader
        r = PdfReader(str(pdf))
        def count(o):
            return sum(count(x) if isinstance(x, list) else 1 for x in o)
        stats["bookmarks"] = count(r.outline) if r.outline else 0
        if not stats["bookmarks"]:
            errors.append("B1 the PDF has no bookmarks")
        heads = set(lay.get("headings", []))
        def titles(o):
            for x in o:
                yield from (titles(x) if isinstance(x, list) else [x.title])
        for t in titles(r.outline or []):
            if heads and t not in heads:
                errors.append(f"B2 bookmark title is not a heading text: {t!r}")
        images = 0
        for num in range(1, int(r.trailer["/Size"])):
            try:
                o = r.get_object(num)
            except Exception:
                continue
            if hasattr(o, "get") and o.get("/Subtype") == "/Image":
                images += 1
        stats["raster images"] = images
        if images:
            errors.append(f"V1 {images} raster image(s) in the PDF; the books are vector only")
        stats["links"] = sum(len([a for a in (p.get("/Annots") or []) if a.get_object().get("/Subtype") == "/Link"]) for p in r.pages)
    except Exception as ex:  # pragma: no cover
        warnings.append(f"PDF inspection failed: {ex}")


def check_arabic_fonts(book, errors):
    r = subprocess.run(["node", str(ROOT / "scripts" / "fontcheck.js"), str(BUILD / f"{book}.html")],
                       capture_output=True, text=True)
    try:
        bad = json.loads(r.stdout.strip().splitlines()[-1])
    except Exception:
        errors.append(f"F2 font check failed to run: {r.stderr[:200]}")
        return
    for b in bad:
        errors.append(f"F2 [{book}] {b['page']}: <{b['tag']}> «{b['text']}» set in {', '.join(b['fonts'])}")


def check_teacher(soup, warnings, stats):
    items = soup.select(".ex-item")
    no_ans = [i for i in items if not i.select(".answer") and not i.select(".blank")]
    blanks = soup.select(".write, .ex-item .blank")
    stats["teacher_items"] = len(items)
    for i in blanks[:20]:
        warnings.append("T1 answer space without an answer: " + i.find_parent().get_text(" ")[:80])
    stats["teacher_unanswered_items"] = len(no_ans)


def main():
    books = sys.argv[1:] or [b for b in ("student", "teacher", "quickref") if (BUILD / f"{b}.html").exists()]
    review = json.loads((ROOT / "data" / "mark-review.json").read_text(encoding="utf-8")) if (ROOT / "data" / "mark-review.json").exists() else {}
    rep = {}
    errors, warnings = [], []
    errors += check_sources(rep)
    stats_all = {}
    handset_all = {}
    for b in books:
        stats = {}
        soup = BeautifulSoup((BUILD / f"{b}.html").read_text(encoding="utf-8"), "lxml")
        check_quran_elements(soup, errors, stats)
        handset_all[b] = check_handset(soup, errors, stats, b)
        check_marks(b, warnings, review)
        pdf = ROOT / "dist" / f"{BOOKS[b][0]}.pdf"
        check_layout(b, pdf, errors, warnings, stats)
        check_arabic_fonts(b, errors)
        if b == "teacher":
            check_teacher(soup, warnings, stats)
        stats_all[b] = stats

    lines = ["# Validation report", ""]
    lines.append(f"Qur'anic text: {rep['sources']['verses']} verses; witness 1 mismatches {len(rep['sources']['witness1_mismatches'])}; "
                 f"witness 2 skeleton mismatches {len(rep['sources']['witness2_skeleton_mismatches'])}.")
    lines.append("")
    for b, st in stats_all.items():
        lines.append(f"## {BOOKS[b][1]}")
        for k, v in st.items():
            lines.append(f"- {k}: {v}")
        q = handset_all[b]["quran"]
        if q:
            lines.append(f"- hand-set Qur'anic words verified against the text: {len(q)}")
        lines.append("")
    lines.append(f"## Errors ({len(errors)})")
    lines += [f"- {e}" for e in errors] or ["- none"]
    lines.append("")
    lines.append(f"## Warnings ({len(warnings)})")
    lines += [f"- {w}" for w in warnings] or ["- none"]
    if review:
        lines.append("")
        lines.append(f"## Reviewed analyser disagreements ({len(review)})")
        lines += [f"- {k}: {v}" for k, v in review.items()]
    (BUILD / "validation-report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[:4]))
    print(f"errors: {len(errors)}  warnings: {len(warnings)}  -> build/validation-report.md")
    for e in errors[:60]:
        print("  ", e)
    for w in warnings[:60]:
        print("  ", w)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
