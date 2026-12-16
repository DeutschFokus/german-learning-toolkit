#!/usr/bin/env python3
"""Generate every educational illustration as an editable SVG in assets/svg/.

All figures are abstract teaching schematics (no faces, no figures). Arabic
labels are typeset from Unicode text in the Amiri font; no Arabic is drawn as
artwork. Geometry lives in this file so it can be corrected and regenerated.
"""
from __future__ import annotations
import re

import html
import sys as _sys
from pathlib import Path
_sys.path.insert(0, str(Path(__file__).resolve().parent))
import quran  # noqa: E402  Qur'anic words in figures come only from the verified text

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "svg"
OUT.mkdir(parents=True, exist_ok=True)

# palette (mirrors styles/tokens.css)
PETROL, PETROL2, PETROL3 = "#0E3B45", "#175260", "#2C6B78"
EMERALD, GOLD, GOLD2, GOLDSOFT = "#1C5A4B", "#A6823F", "#C9AE76", "#EADFC6"
INK, MUTED, LINE = "#22272C", "#5C656E", "#D9D2C3"
IVORY, IVORY2 = "#F6F1E6", "#FBF8F2"
C = {"izhar": "#2F67B1", "idgham_g": "#2C8A55", "idgham_ng": "#737A83", "iqlab": "#0E8790", "ikhfa": "#8A4BAF",
     "ghunnah": "#C2185B", "qalqalah": "#D4761F", "madd": "#B0313F", "heavy": "#6B4226", "light": "#3E86B8"}

SANS = "Inter, sans-serif"
SERIF = "'Handbook Serif', 'Source Serif 4', serif"  # in the books: the static instances (scripts/fonts.py)
AR = "Amiri, serif"


def esc(s):
    return html.escape(str(s))


def svg(w, h, body, title="", pad=0):
    """pad: margin added round the canvas so strokes on its edge are not clipped."""
    vb = f"{-pad} {-pad} {w + 2 * pad} {h + 2 * pad}" if pad else f"0 0 {w} {h}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{esc(title)}">'
            f'<title>{esc(title)}</title>{body}</svg>')


def text(x, y, s, size=10, fill=INK, anchor="start", weight=400, family=SANS, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}" font-weight="{weight}" {extra}>{esc(s)}</text>')


def artext(x, y, s, size=16, fill=PETROL, anchor="middle", weight=400):
    return (f'<text x="{x}" y="{y}" font-family="{AR}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}">{esc(s)}</text>')


import re as _re
_AR_RUN = _re.compile(r"([\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF][\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\s·,()/→]*[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]|[\u0600-\u06FF])")


def has_ar(s):
    return any("\u0600" <= ch <= "\u06FF" for ch in s)


def mixed(x, y, s, size=8, fill=INK, anchor="start", weight=400, ar_scale=1.5):
    parts = []
    for i, chunk in enumerate(_AR_RUN.split(s)):
        if not chunk:
            continue
        if i % 2 == 1:
            parts.append(f'<tspan font-family="{AR}" font-size="{size * ar_scale:.1f}" font-weight="400">{esc(chunk)}</tspan>')
        else:
            parts.append(esc(chunk))
    return (f'<text x="{x}" y="{y}" font-family="{SANS}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}">{"".join(parts)}</text>')


def label_caps(x, y, s, size=7.2, fill=PETROL, anchor="start"):
    return text(x, y, s.upper(), size, fill, anchor, 700, SANS, 'letter-spacing="1.1"')


def save(name, content, fscale=1.0):
    """Write an SVG. fscale enlarges all font sizes (figures are designed for a target print width)."""
    if fscale != 1.0:
        content = re.sub(r'font-size="([0-9.]+)"', lambda m: f'font-size="{float(m.group(1)) * fscale:.1f}"', content)
    (OUT / f"{name}.svg").write_text(content, encoding="utf-8")


def arrow_path(d, col, width=2, head=True, dash=None):
    mid = f'marker-end="url(#ah-{col.strip("#")})"' if head else ""
    da = f'stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{width}" stroke-linecap="round" {da} {mid}/>'


def marker_defs(*cols):
    return "<defs>" + "".join(
        f'<marker id="ah-{c.strip("#")}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>' for c in cols) + "</defs>"


# The anatomical figures of Part II are drawn on one master section (anatomy.py): figures_makharij.py
# has Lessons 2.1-2.4, figures_pairs.py the ghunnah figure and the letter pairs of 2.5-2.6.


# =====================================================================
#  TIMING, CHARTS, DECISION TREES
# =====================================================================
def fig_qalqalah():
    O = "#D4761F"
    body = [marker_defs(O, MUTED)]
    def row(y, title, segs, ok, bad="✗ adds a syllable"):
        body.append(text(0, y - 6, title, 8.4, PETROL if ok else "#A2352B", "start", 700))
        x = 0
        for (wd, lab, kind) in segs:
            fill = {"vowel": "#CFE3E6", "close": "#EADFC6", "burst": O, "schwa": "#F2B8B0", "next": "#EEF0F2"}[kind]
            body.append(f'<rect x="{x}" y="{y}" width="{wd}" height="26" fill="{fill}" stroke="#fff" stroke-width="1.4"/>')
            body.append(text(x + wd / 2, y + 16.5, lab, 7.4, INK, "middle", 600))
            x += wd
        body.append(text(x + 8, y + 16.5, "✓ correct" if ok else bad, 8, EMERALD if ok else "#A2352B", "start", 700))
    row(24, "Correct · in the middle of a word (e.g. yaq-ṭaʿūn)", [(70, "ya", "vowel"), (60, "q closes", "close"), (26, "pop", "burst"), (70, "ṭa…", "next")], True)
    row(84, "Correct · at a stop (e.g. …al-falaq)", [(70, "…la", "vowel"), (60, "q closes", "close"), (40, "pop", "burst")], True)
    row(144, "Mistake · an extra vowel after the release", [(70, "…la", "vowel"), (60, "q closes", "close"), (26, "pop", "burst"), (62, "-a / -e", "schwa")], False)
    row(204, "Mistake · no release: the sound is swallowed", [(70, "…la", "vowel"), (60, "q closes", "close")], False, "✗ letter not heard")
    body.append(text(0, 258, "The release is part of the consonant: lips, jaw and tongue must not move into the shape of a new vowel.", 7.6, MUTED))
    save("qalqalah-timing", svg(520, 264, "".join(body).replace("✓", "✓").replace("✗", "✗"), "Qalqalah timing"))


def fig_madd_timeline():
    R = "#B0313F"
    body = []
    rows = [("Short vowel (ḥarakah)", 1, "one count", "the unit"),
            ("Natural madd · ṭabīʿī", 2, "2 counts", "always"),
            ("Muttaṣil / munfaṣil", 4, "4 counts", "this book (5 also valid)"),
            ("ʿĀriḍ · līn (at a stop)", 4, "2 · 4 · 6", "choose one, stay consistent"),
            ("Lāzim", 6, "6 counts", "always")]
    for i, (lab, n, cnt, note) in enumerate(rows):
        y = 18 + i * 34
        body.append(text(0, y + 4, lab, 8.6, PETROL, "start", 650))
        body.append(text(0, y + 15, note, 7, MUTED))
        for k in range(6):
            x = 168 + k * 30
            if k < n:
                body.append(f'<circle cx="{x}" cy="{y}" r="8.5" fill="{R}"/>')
                body.append(text(x, y + 3, k + 1, 7, "#fff", "middle", 700))
            else:
                body.append(f'<circle cx="{x}" cy="{y}" r="8.5" fill="none" stroke="{LINE}" stroke-dasharray="2 2"/>')
        if i == 3:
            for k in (1, 3, 5):
                x = 168 + k * 30
                body.append(f'<line x1="{x + 12}" y1="{y - 10}" x2="{x + 12}" y2="{y + 10}" stroke="{GOLD}" stroke-width="1.4"/>')
        body.append(f'<rect x="{150}" y="{y - 13}" width="{n * 30 + 6}" height="26" rx="13" fill="{R}" fill-opacity=".07"/>')
        body.append(text(340, y + 3.5, cnt, 9, R, "start", 700))
    body.append(text(0, 190, "One count = the time of one short vowel at your present pace. Faster reading shortens every count equally;", 7.4, MUTED))
    body.append(text(0, 200, "the proportions 1 : 2 : 4 : 6 never change. Counts are not seconds.", 7.4, MUTED))
    save("madd-timeline", svg(500, 206, "".join(body), "Relative durations of madd"))


def fig_madd_chart():
    R, G = "#B0313F", "#C9AE76"
    rows = [("Ṭabīʿī (natural)", [2], [], "a madd letter with no cause after it"),
            ("Badal", [2], [], "hamzah before the madd letter"),
            ("ʿIwaḍ", [2], [], "stopping on fatḥatān → ā"),
            ("Ṣilah ṣughrā", [2], [], "pronoun hāʾ, next letter not hamzah"),
            ("Muttaṣil", [4], [5], "hamzah after madd, same word (6 at a stop on hamzah)"),
            ("Munfaṣil", [4], [5], "hamzah begins the next word"),
            ("Ṣilah kubrā", [4], [5], "pronoun hāʾ, next word begins with hamzah"),
            ("ʿĀriḍ li-l-sukūn", [4], [2, 6], "stop makes a temporary sukūn"),
            ("Līn", [4], [2, 6], "wāw/yāʾ sākinah after fatḥah, at a stop"),
            ("Lāzim", [6], [], "permanent sukūn or shaddah after madd")]
    body = []
    x0 = 150
    for k in range(7):
        x = x0 + k * 40
        body.append(f'<line x1="{x}" y1="14" x2="{x}" y2="{24 + len(rows) * 24}" stroke="{LINE}" stroke-width=".6"/>')
        body.append(text(x, 10, k, 7.6, MUTED, "middle", 600))
    body.append(text(x0 + 6 * 40 + 14, 10, "counts", 7, MUTED))
    for i, (lab, main, alts, cond) in enumerate(rows):
        y = 22 + i * 24
        body.append(text(0, y + 10, lab, 8.4, PETROL, "start", 650))
        m = main[0]
        body.append(f'<rect x="{x0}" y="{y + 2}" width="{m * 40}" height="11" rx="5.5" fill="{R}"/>')
        for a in alts:
            body.append(f'<circle cx="{x0 + a * 40}" cy="{y + 7.5}" r="5" fill="#fff" stroke="{G}" stroke-width="2"/>')
        body.append(text(x0 + 6 * 40 + 14, y + 10.5, cond, 7.2, MUTED))
    yb = 30 + len(rows) * 24
    body.append(f'<rect x="0" y="{yb}" width="22" height="9" rx="4.5" fill="{R}"/>')
    body.append(text(28, yb + 8, "length used in this book's drills", 7.4, INK))
    body.append(f'<circle cx="220" cy="{yb + 4.5}" r="4.5" fill="#fff" stroke="{G}" stroke-width="2"/>')
    body.append(text(230, yb + 8, "other length transmitted via al-Shāṭibiyyah (also correct)", 7.4, INK))
    save("madd-chart", svg(640, yb + 14, "".join(body), "Madd types and their lengths"))


# ---------- decision-tree engine ----------
def tree(name, title, nodes, edges, W, H):
    """nodes: id -> (x, y, w, h, lines, kind) ; kind: q (question) | a (answer, colour) | s (start)
       edges: (from, to, label)"""
    body = [marker_defs(PETROL3)]
    for a, b, lab in edges:
        x1, y1, w1, h1, *_ = nodes[a]
        x2, y2, w2, h2, *_ = nodes[b]
        sx, sy = x1 + w1 / 2, y1 + h1
        ex, ey = x2 + w2 / 2, y2
        if abs(sy - ey) < 2 or y2 < y1 + h1:  # side link
            sx, sy = (x1 + w1, y1 + h1 / 2) if x2 > x1 else (x1, y1 + h1 / 2)
            ex, ey = (x2, y2 + h2 / 2) if x2 > x1 else (x2 + w2, y2 + h2 / 2)
            d = f"M{sx},{sy} L{ex - (4 if x2 > x1 else -4)},{ey}"
            lx, ly = (sx + ex) / 2, sy - 4
        else:
            my = sy + (ey - sy) * 0.45
            d = f"M{sx},{sy} L{sx},{my} L{ex},{my} L{ex},{ey - 4}"
            lx, ly = (sx + ex) / 2 if abs(sx - ex) > 4 else sx + 4, my - 3.5
        body.append(f'<path d="{d}" fill="none" stroke="{PETROL3}" stroke-width="1.1" marker-end="url(#ah-{PETROL3.strip("#")})"/>')
        if lab:
            tw = len(lab) * 4.7 + 8
            anchor_x = lx if abs(sx - ex) > 4 else sx + 4 + tw / 2
            body.append(f'<rect x="{anchor_x - tw / 2}" y="{ly - 7.5}" width="{tw}" height="11.5" rx="5.5" fill="#fff" stroke="{PETROL3}" stroke-width=".6"/>')
            body.append(text(anchor_x, ly + 1, lab, 7.6, PETROL3, "middle", 700))
    for nid, (x, y, w, h, lines, kind) in nodes.items():
        if kind == "s":
            body.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2}" fill="{PETROL}"/>')
            fc = "#fff"
        elif kind == "q":
            body.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{IVORY2}" stroke="{PETROL}" stroke-width="1"/>')
            fc = PETROL
        else:
            col = C.get(kind, kind)
            body.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{col}" fill-opacity=".10" stroke="{col}" stroke-width="1.3"/>')
            body.append(f'<rect x="{x}" y="{y}" width="4" height="{h}" fill="{col}"/>')
            fc = col
        gaps = [18.5 if has_ar(ln) else 10.8 for ln in lines]
        gaps = [g + (4 if k and has_ar(lines[k - 1]) else 0) for k, g in enumerate(gaps)]  # room under the vowels
        total = sum(gaps)
        ty = y + h / 2 - total / 2
        for k, ln in enumerate(lines):
            ty += gaps[k]
            first = k == 0
            col = fc if first else (INK if kind != "s" else "#E8EEEC")
            body.append(mixed(x + w / 2, ty - 3.2, ln, 8.2 if first else 7.4, col, "middle", 700 if first else 400, ar_scale=1.75))
    save(name, svg(W, H, "".join(body), title, pad=2))


def fig_trees():
    # ---- nun sakinah / tanwin
    N = {
        "s": (190, 0, 220, 26, ["Nūn sākinah or tanwīn", "look at the next pronounced letter"], "s"),
        "q1": (205, 42, 190, 34, ["Is it a throat letter?", "ء ه ع ح غ خ"], "q"),
        "a1": (440, 46, 160, 26, ["IẒHĀR", "clear nūn, no added hold"], "izhar"),
        "q2": (205, 94, 190, 26, ["Is it bāʾ?  ب"], "q"),
        "a2": (440, 94, 160, 26, ["IQLĀB", "hidden mīm + ghunnah 2"], "iqlab"),
        "q3": (205, 138, 190, 34, ["Next word begins with", "ي ن م و"], "q"),
        "a3": (440, 142, 160, 26, ["IDGHĀM WITH GHUNNAH", "merge, hold 2 counts"], "idgham_g"),
        "q4": (205, 190, 190, 26, ["Is it lām or rāʾ?  ل ر"], "q"),
        "a4": (440, 190, 160, 26, ["IDGHĀM WITHOUT GHUNNAH", "merge completely"], "idgham_ng"),
        "a5": (205, 238, 190, 30, ["IKHFĀʾ (15 letters)", "hide nūn, ghunnah 2, prepare next"], "ikhfa"),
        "x": (0, 132, 175, 50, ["Inside one word?", " · ".join(quran.tokens(*sa)[i - 1].display() for sa, i in [((87, 16), 4), ((13, 4), 10), ((6, 99), 23), ((61, 4), 10)]), "→ clear nūn (iẓhār muṭlaq)"], "q"),
    }
    E = [("s", "q1", ""), ("q1", "a1", "yes"), ("q1", "q2", "no"), ("q2", "a2", "yes"), ("q2", "q3", "no"),
         ("q3", "a3", "yes"), ("q3", "q4", "no"), ("q4", "a4", "yes"), ("q4", "a5", "no"), ("q3", "x", "check")]
    tree("tree-nun", "Decision tree for nūn sākinah and tanwīn", N, E, 600, 272)
    # ---- mim sakinah
    M = {
        "s": (150, 0, 220, 26, ["Mīm sākinah", "look at the next letter"], "s"),
        "q1": (165, 46, 190, 24, ["Is it bāʾ?  ب"], "q"),
        "a1": (390, 46, 170, 26, ["IKHFĀʾ SHAFAWĪ", "light lip closure, ghunnah 2"], "ikhfa"),
        "q2": (165, 92, 190, 24, ["Is it mīm?  م"], "q"),
        "a2": (390, 92, 170, 26, ["IDGHĀM SHAFAWĪ", "one doubled mīm, ghunnah 2"], "idgham_g"),
        "a3": (150, 140, 220, 30, ["IẒHĀR SHAFAWĪ (26 letters)", "close the lips once, no hold"], "izhar"),
        "n": (390, 136, 170, 38, ["Take special care before", "و  and  ف"], "q"),
    }
    tree("tree-mim", "Decision tree for mīm sākinah", M,
         [("s", "q1", ""), ("q1", "a1", "yes"), ("q1", "q2", "no"), ("q2", "a2", "yes"), ("q2", "a3", "no"), ("a3", "n", "")], 560, 176)
    # ---- ra
    W = lambda r: quran.excerpt(r, with_marks=False)  # every Arabic word below comes from the verified text
    RA = {
        "s": (200, 0, 200, 24, ["Find the rāʾ"], "s"),
        "q1": (200, 40, 200, 26, ["Does rāʾ carry a vowel?", "(in the reading you are doing)"], "q"),
        "q1a": (0, 92, 180, 26, ["Fatḥah or ḍammah?"], "q"),
        "a1": (0, 136, 85, 34, ["HEAVY", "رَ  رُ"], "heavy"),
        "a2": (95, 136, 85, 34, ["LIGHT", "رِ"], "light"),
        "q2": (220, 92, 200, 26, ["Rāʾ is sākinah (or stopped on).", "Look at the letter before it."], "q"),
        "q4": (220, 140, 200, 34, ["Is that letter a yāʾ sākinah?", W("2:54/w17") + " · " + W("2:20/w25") + " (at a stop)"], "q"),
        "a3": (440, 144, 160, 26, ["LIGHT", "after yāʾ sākinah"], "light"),
        "q5": (220, 196, 200, 34, ["Nearest vowel before the rāʾ", "(skip one sākin letter): kasrah?"], "q"),
        "a4": (0, 196, 180, 34, ["HEAVY", "after fatḥah or ḍammah"], "heavy"),
        "q6": (220, 252, 200, 46, ["Original kasrah, in the same", "word, and no heavy letter", "after the rāʾ in that word?"], "q"),
        "a5": (440, 256, 160, 38, ["LIGHT", W("2:49/w5") + " · " + W("11:17/w29")], "light"),
        "a6": (0, 248, 180, 62, ["HEAVY", W("89:28/w1") + " · " + W("6:7/w6"), "kasrah of hamzat al-waṣl, or a", "heavy letter follows"], "heavy"),
    }
    REdges = [("s", "q1", ""), ("q1", "q1a", "yes"), ("q1a", "a1", "yes"), ("q1a", "a2", "kasrah"), ("q1", "q2", "no"),
              ("q2", "q4", ""), ("q4", "a3", "yes"), ("q4", "q5", "no"),
              ("q5", "a4", "no"), ("q5", "q6", "yes"), ("q6", "a5", "yes"), ("q6", "a6", "no")]
    tree("tree-ra", "Decision tree for heavy and light rāʾ", RA, REdges, 600, 312)
    # ---- lam of Allah
    L = {
        "s": (140, 0, 220, 24, ["The name " + W("2:15/w1") + " / " + W("3:26/w2")], "s"),
        "q1": (140, 40, 220, 26, ["What vowel is heard just", "before the lām?"], "q"),
        "a1": (0, 96, 170, 40, ["HEAVY LĀM (tafkhīm)", "at a fresh start, or after", "fatḥah or ḍammah"], "heavy"),
        "a2": (330, 96, 170, 40, ["LIGHT LĀM (tarqīq)", "after kasrah, including a kasrah", "added to tanwīn or a sukūn"], "light"),
    }
    tree("tree-lam", "The lām of the name of Allah", L, [("s", "q1", ""), ("q1", "a1", "a · u · start"), ("q1", "a2", "i")], 500, 140)
    # ---- hamzat al-wasl
    H = {
        "s": (170, 0, 220, 26, ["Starting on a hamzat al-waṣl  ٱ"], "s"),
        "q1": (170, 40, 220, 26, ["Is it the article  ٱلْ ?"], "q"),
        "a1": (430, 40, 150, 26, ["Begin with a", "al-…"], "izhar"),
        "q2": (170, 86, 220, 26, ["Is it a verb?"], "q"),
        "q3": (170, 130, 220, 38, ["Look at the 3rd letter, counting ٱ.", "Does it have an original ḍammah?"], "q"),
        "a2": (430, 130, 150, 38, ["Begin with u", W("16:125/w1") + "  →  udʿu"], "ikhfa"),
        "a3": (170, 186, 220, 30, ["Begin with i", "3rd letter has fatḥah or kasrah"], "madd"),
        "a4": (0, 76, 150, 54, ["NOUN: begin with i", W("6:118/w4") + " · " + W("4:157/w6") + " · " + W("4:12/w56"), W("5:106/w12") + " · " + W("4:176/w8")], "madd"),
        "x": (420, 180, 160, 54, ["ḍammah not original: begin with i", W("38:6/w5") + " · " + W("18:21/w19"), W("10:71/w30") + " · " + W("20:64/w4")], "q"),
    }
    tree("tree-wasl", "Which vowel begins a hamzat al-waṣl", H,
         [("s", "q1", ""), ("q1", "a1", "yes"), ("q1", "q2", "no"), ("q2", "a4", "no"), ("q2", "q3", "yes"),
          ("q3", "a2", "yes"), ("q3", "a3", "no"), ("a3", "x", "")], 580, 236)
    # ---- madd identification
    MD = {
        "s": (180, 0, 240, 30, ["A madd letter  ا و ي  (or a small one)", "with its matching vowel before it"], "s"),
        "q1": (200, 48, 200, 24, ["What comes right after it?"], "q"),
        "a1": (0, 96, 140, 40, ["MUTTAṢIL · 4 (or 5)", "hamzah in the same word"], "madd"),
        "a2": (148, 96, 140, 40, ["MUNFAṢIL · 4 (or 5)", "hamzah begins next word"], "madd"),
        "a3": (312, 96, 140, 40, ["LĀZIM · 6", "permanent sukūn / shaddah"], "madd"),
        "a4": (460, 96, 140, 40, ["ʿĀRIḌ · 2 / 4 / 6", "last letter made sākin by a stop"], "madd"),
        "q2": (200, 160, 200, 26, ["None of these. Is there a", "hamzah just before it?"], "q"),
        "a5": (0, 210, 180, 30, ["BADAL · 2", "yes: hamzah before the madd"], "madd"),
        "a6": (420, 210, 180, 30, ["ṬABĪʿĪ · 2", "no: a natural madd"], "madd"),
    }
    tree("tree-madd", "Identifying a madd", MD,
         [("s", "q1", ""), ("q1", "a1", ""), ("q1", "a2", ""), ("q1", "a3", ""), ("q1", "a4", ""), ("q1", "q2", ""),
          ("q2", "a5", "yes"), ("q2", "a6", "no")], 600, 244)
    # ---- stopping on a word ending
    S = {
        "s": (190, 0, 220, 24, ["Stopping on the last letter of a word"], "s"),
        "q1": (190, 40, 220, 24, ["How does the word end?"], "q"),
        "a1": (0, 86, 140, 50, ["TĀʾ MARBŪṬAH  ة", "becomes a quiet hāʾ", W("101:1/w1") + "  →  al-qāriʿah"], "ikhfa"),
        "a2": (150, 86, 140, 50, ["FATḤATĀN (not on ة)", "becomes ā, 2 counts (ʿiwaḍ)", W("13:38/w8") + "  →  azwājā"], "madd"),
        "a3": (300, 86, 140, 50, ["OTHER VOWEL OR TANWĪN", "becomes sukūn", W("112:1/w4") + "  →  aḥad"], "izhar"),
        "a4": (450, 86, 150, 50, ["PRONOUN HĀʾ WITH ṢILAH", "the ṣilah is dropped", W("2:107/w5") + "  →  lah"], "iqlab"),
        "n": (110, 154, 380, 30, ["Then check: madd before the last letter? → ʿāriḍ 2/4/6.", "Qalqalah letter? → clear release. Rāʾ? → apply the rāʾ tree."], "q"),
    }
    tree("tree-stop", "What happens to a word ending at a stop", S,
         [("s", "q1", ""), ("q1", "a1", ""), ("q1", "a2", ""), ("q1", "a3", ""), ("q1", "a4", "")], 600, 186)


def fig_nun_spectrum():
    Q = lambda r: quran.excerpt(r, with_marks=False)
    cols = [("Iẓhār", "izhar", "full", "short, natural", "no", Q("78:38/w9-10")),
            ("Ikhfāʾ", "ikhfa", "none: tongue moves toward the next letter", "2 counts", "no — hidden", Q("113:2/w1-2")),
            ("Iqlāb", "iqlab", "none: lips close lightly (m)", "2 counts", "no — becomes hidden mīm", Q("86:7/w2-3")),
            ("Idghām + ghunnah", "idgham_g", "none: merged into ي ن م و", "2 counts", "yes", Q("99:7/w1-2")),
            ("Idghām, no ghunnah", "idgham_ng", "none: becomes ل / ر", "none", "yes, completely", Q("78:36/w2-3"))]
    body = []
    heads = ["", "Tongue contact for n", "Ghunnah held", "Merged with next?"]
    xs = [0, 150, 340, 440]
    for x, h in zip(xs, heads):
        body.append(label_caps(x, 12, h, 6.6, PETROL))
    body.append(f'<line x1="0" y1="18" x2="560" y2="18" stroke="{PETROL}" stroke-width="1"/>')
    for i, (name, code, contact, gh, merged, ex) in enumerate(cols):
        y = 26 + i * 34
        col = C[code]
        body.append(f'<rect x="0" y="{y}" width="4" height="26" fill="{col}"/>')
        body.append(text(10, y + 11, name, 8.8, col, "start", 700))
        body.append(artext(140, y + 24, ex, 13, PETROL, "end"))
        # contact bar
        full = 1.0 if code == "izhar" else 0.0
        body.append(f'<rect x="150" y="{y + 6}" width="170" height="8" rx="4" fill="#EEF0F2"/>')
        if full:
            body.append(f'<rect x="150" y="{y + 6}" width="170" height="8" rx="4" fill="{col}"/>')
        body.append(mixed(150, y + 24, contact, 6.8, MUTED, "start", 400))
        # ghunnah dots
        ng = 0 if gh in ("none",) else (2 if "2" in gh else 1)
        for k in range(2):
            filled = k < ng
            body.append(f'<circle cx="{348 + k * 16}" cy="{y + 10}" r="5.5" fill="{"#C2185B" if filled else "none"}" stroke="#C2185B" stroke-width="{0 if filled else .8}"/>')
        body.append(text(340, y + 24, gh, 6.8, MUTED))
        body.append(text(440, y + 13, merged, 8, INK, "start", 600))
        body.append(f'<line x1="0" y1="{y + 30}" x2="560" y2="{y + 30}" stroke="{LINE}" stroke-width=".5"/>')
    save("nun-spectrum", svg(560, 26 + 5 * 34, "".join(body), "What remains of the nūn in each rule"))


def fig_sound_flow():
    """Shiddah, tawassuṭ, rakhāwah: one panel under each of the three columns of Lesson 3.1."""
    body = []
    panels = [("blocked, then released", "wall"), ("partly blocked, partly flowing", "half"), ("flows freely", "open")]
    pw, gap = 170, 25
    for i, (label, kind) in enumerate(panels):
        x = i * (pw + gap)
        y = 8
        body.append(f'<rect x="{x}" y="{y}" width="{pw}" height="18" rx="9" fill="#EEF0F2"/>')
        wx = x + 104
        if kind == "wall":
            body.append(f'<rect x="{wx}" y="{y - 5}" width="8" height="28" fill="{PETROL}"/>')
            body.append(f'<path d="M{x + 8},{y + 9} L{wx - 3},{y + 9}" stroke="#2F67B1" stroke-width="3" marker-end="url(#ah-2F67B1)"/>')
        elif kind == "half":
            body.append(f'<rect x="{wx}" y="{y - 5}" width="8" height="14" fill="{PETROL}"/>')
            body.append(f'<path d="M{x + 8},{y + 13} L{x + pw - 6},{y + 13}" stroke="#2F67B1" stroke-width="2" stroke-dasharray="4 3" marker-end="url(#ah-2F67B1)"/>')
        else:
            body.append(f'<path d="M{x + 8},{y + 9} L{x + pw - 6},{y + 9}" stroke="#2F67B1" stroke-width="3" marker-end="url(#ah-2F67B1)"/>')
        body.append(text(x, y + 38, label, 9, MUTED))
    save("sound-flow", svg(560, 50, marker_defs("#2F67B1") + "".join(body), "Shiddah, tawassuṭ and rakhāwah"))


def fig_tafkhim_ladder():
    rows = [("1", "Heavy letter with fatḥah + alif", "طَا  قَا  صَا", 1.00),
            ("2", "with fatḥah", "طَ  قَ  صَ", 0.85),
            ("3", "with ḍammah", "طُ  قُ  صُ", 0.70),
            ("4", "with sukūn", "أَطْ  أَقْ  أَصْ", 0.55),
            ("5", "with kasrah", "طِ  قِ  صِ", 0.40)]
    body = []
    for i, (n, lab, ex, f) in enumerate(rows):
        y = 10 + i * 30
        w = 260 * f
        body.append(f'<rect x="0" y="{y}" width="{w}" height="20" rx="3" fill="#6B4226" fill-opacity="{0.25 + 0.6 * f:.2f}"/>')
        body.append(text(8, y + 14, f"{n} · {lab}", 10.5, "#fff" if f > .6 else INK, "start", 650))
        body.append(artext(280, y + 15, ex, 15, PETROL, "start"))
    body.append(text(0, 168, "Even at its lowest degree (with kasrah) a heavy letter", 10.5, MUTED))
    body.append(text(0, 182, "is never as thin as a light letter.", 10.5, MUTED))
    save("tafkhim-ladder", svg(420, 188, "".join(body), "Degrees of heaviness"))


def fig_course_map():
    parts = [("I", "Foundations", "signs, timing, opening formulas"), ("II", "Makhārij", "where each letter is made"),
             ("III", "Ṣifāt", "how each letter sounds"), ("IV", "Joining letters", "nūn, mīm, ghunnah, lām, idghām"),
             ("V", "Heavy & light", "tafkhīm, tarqīq, rāʾ, lām of Allah"), ("VI", "Lengthening", "every type of madd"),
             ("VII", "Stopping & starting", "waqf, ibtidāʾ, signs, hamzat al-waṣl"), ("VIII", "Sūrah masterclasses", "al-Fātiḥah to al-Nās")]
    body = []
    for i, (n, t, d) in enumerate(parts):
        col, row = i % 4, i // 4
        x, y = col * 148, row * 92 + 8
        body.append(f'<rect x="{x}" y="{y}" width="136" height="74" rx="6" fill="{IVORY2}" stroke="{PETROL if i < 7 else GOLD}" stroke-width="{1 if i < 7 else 1.6}"/>')
        body.append(text(x + 10, y + 26, n, 20, GOLD, "start", 300, SERIF))
        body.append(text(x + 10, y + 46, t, 9.4, PETROL, "start", 700))
        body.append(text(x + 10, y + 60, d, 6.8, MUTED))
        if col < 3:
            body.append(arrow_path(f"M{x + 138},{y + 37} L{x + 146},{y + 37}", PETROL3, 1.2))
    body.append(arrow_path("M580,82 C600,90 600,96 590,100 L20,96 C6,96 4,98 4,100", PETROL3, 1.0, True, "3 3"))
    save("course-map", svg(600, 186, marker_defs(PETROL3) + "".join(body), "The course in eight parts"))


def main():
    import figures_makharij as M  # imported here: it builds on this module's helpers
    M.fig_regions()
    M.fig_map()
    M.fig_throat()
    M.fig_tongue_map()
    M.fig_qaf_kaf()
    import figures_pairs as PR
    PR.fig_ghunnah()
    PR.fig_ikhfa()
    PR.fig_ghunnah_col()
    PR.fig_pairs()
    PR.fig_heaviness()
    PR.fig_lips()
    import figures_palate as PL
    PL.fig_palate()
    M.fig_teeth_arch()
    fig_qalqalah()
    fig_madd_timeline()
    fig_madd_chart()
    fig_trees()
    fig_nun_spectrum()
    fig_sound_flow()
    fig_tafkhim_ladder()
    fig_course_map()
    print(f"figures written to {OUT.relative_to(ROOT)}: {len(list(OUT.glob('*.svg')))} files")


if __name__ == "__main__":
    main()
