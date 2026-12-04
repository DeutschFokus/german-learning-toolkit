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
TISSUE, TISSUE_LINE = "#EFE3D3", "#B99C83"
AIR = "#FFFFFF"
TONGUE, TONGUE_LINE = "#E4B4A3", "#9B5A49"
LIP, LIP_LINE = "#DDA898", "#9B5A49"
TOOTH_LINE = "#9AA3A8"
C = {"izhar": "#2F67B1", "idgham_g": "#2C8A55", "idgham_ng": "#737A83", "iqlab": "#0E8790", "ikhfa": "#8A4BAF",
     "ghunnah": "#C2185B", "qalqalah": "#D4761F", "madd": "#B0313F", "heavy": "#6B4226", "light": "#3E86B8"}

SANS = "Inter, sans-serif"
SERIF = "'Source Serif', serif"
AR = "Amiri, serif"


def esc(s):
    return html.escape(str(s))


def svg(w, h, body, title=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">'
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


# =====================================================================
#  VOCAL TRACT (mid-sagittal teaching schematic, facing left)
# =====================================================================
AIR_PATH = ("M18,112 C70,92 170,80 252,86 C296,90 326,112 330,150 L332,372 L292,372 "
            "C290,340 284,318 276,300 C262,262 232,248 180,246 C140,244 110,236 92,228 L60,224 L18,220 Z")
NASAL_FLOOR = ("M18,142 C110,136 200,136 246,146 ")
PALATE_HARD = ("M18,140 C110,134 196,134 244,146 L246,160 C204,151 150,148 112,163 "
               "C100,168 92,174 85,180 L62,180 L18,178 Z")
VELUM_UP = ("M240,145 C268,146 292,156 300,176 C303,186 300,196 293,198 C286,199 283,192 281,186 "
            "C272,170 256,162 238,160 Z")
VELUM_DOWN = ("M240,145 C262,150 278,166 282,190 C284,204 280,214 273,215 C266,215 264,208 263,201 "
              "C259,184 252,170 238,160 Z")
UPPER_LIP = "M18,176 L62,179 C66,190 62,200 52,204 C40,206 26,202 18,199 Z"
LOWER_LIP = "M18,214 C28,209 44,208 54,210 C62,213 64,224 60,236 C50,244 30,244 18,242 Z"
UPPER_TOOTH = "M65,177 L77,176 C81,187 81,199 75,208 L69,208 C65,198 63,187 65,177 Z"
LOWER_TOOTH = "M68,236 L72,212 C75,209 80,209 81,213 L80,238 Z"
EPIGLOTTIS = "M262,286 C266,272 274,262 284,258 C282,268 276,280 270,292 Z"
FOLD_L = "M270,330 L298,334 L270,338 Z"
FOLD_R = "M332,330 L306,334 L332,338 Z"
JAW = "M18,242 C60,250 90,268 150,284 C200,296 240,300 262,300 L262,380 L18,380 Z"

TONGUES = {
    # each: tip -> upper surface -> back -> root -> underside
    "neutral": ("M84,218 C92,206 120,188 168,180 C214,174 250,184 266,206 C276,226 276,252 270,276 "
                "L262,300 C236,286 186,268 136,258 C108,252 90,240 84,230 Z"),
    "qaf": ("M84,218 C92,208 120,194 166,186 C206,178 236,170 258,170 C272,176 278,196 276,220 "
            "C276,250 272,264 268,280 L262,300 C236,286 186,268 136,258 C108,252 90,240 84,230 Z"),
    "kaf": ("M84,218 C92,206 122,186 168,172 C200,162 226,156 246,158 C266,166 274,190 274,214 "
            "C276,246 272,264 268,280 L262,300 C236,286 186,268 136,258 C108,252 90,240 84,230 Z"),
    "jim": ("M84,214 C96,196 122,166 160,152 C196,146 228,156 252,174 C270,192 276,226 272,262 "
            "L262,300 C236,286 186,268 136,258 C108,252 90,240 84,226 Z"),
    "ta": ("M86,184 C94,182 112,190 140,192 C190,190 240,186 264,206 C276,226 276,252 270,276 "
           "L262,300 C236,286 186,268 136,258 C108,252 92,230 84,208 C82,196 82,188 86,184 Z"),
    "ta_heavy": ("M86,184 C96,182 114,186 136,178 C170,166 220,154 252,166 C272,184 276,226 272,262 "
                 "L262,300 C236,286 186,268 136,258 C108,252 92,230 84,208 C82,196 82,188 86,184 Z"),
    "sin": ("M82,212 C92,204 118,194 160,188 C206,182 248,188 266,208 C276,228 276,252 270,276 "
            "L262,300 C236,286 186,268 136,258 C108,252 90,236 82,222 Z"),
    "sad": ("M82,212 C92,204 116,186 146,172 C180,158 226,152 254,166 C272,186 276,226 272,262 "
            "L262,300 C236,286 186,268 136,258 C108,252 90,236 82,222 Z"),
    "tha": ("M68,203 C74,198 96,196 130,192 C190,186 246,188 266,208 C276,228 276,252 270,276 "
            "L262,300 C236,286 186,268 136,258 C108,252 88,236 76,218 C70,212 66,207 68,203 Z"),
    "zha": ("M68,203 C76,198 98,190 130,178 C170,162 224,154 252,168 C272,186 276,226 272,262 "
            "L262,300 C236,286 186,268 136,258 C108,252 88,236 76,218 C70,212 66,207 68,203 Z"),
    "nun": ("M88,180 C96,178 112,186 138,190 C190,190 240,186 264,206 C276,226 276,252 270,276 "
            "L262,300 C236,286 186,268 136,258 C108,252 92,230 86,206 C84,194 84,184 88,180 Z"),
}


def tract(tongue="neutral", velum="up", lips="open", tint=None, marks=(), arrows=(), extra="", clip=None,
          show_jaw=True):
    """Return SVG group for the vocal tract.  marks: list of (x,y,colour,num_or_None,ring)"""
    g = []
    g.append(f'<rect x="0" y="60" width="350" height="320" fill="{TISSUE}"/>')
    g.append(f'<path d="{AIR_PATH}" fill="{AIR}"/>')
    if tint:
        g.append(tint)
    if show_jaw:
        g.append(f'<path d="{JAW}" fill="{TISSUE}"/>')
    g.append(f'<path d="{PALATE_HARD}" fill="{TISSUE}" stroke="{TISSUE_LINE}" stroke-width="1"/>')
    g.append(f'<path d="{VELUM_UP if velum == "up" else VELUM_DOWN}" fill="#E8D3C3" stroke="{TISSUE_LINE}" stroke-width="1"/>')
    g.append(f'<path d="{TONGUES[tongue]}" fill="{TONGUE}" stroke="{TONGUE_LINE}" stroke-width="1.1"/>')
    g.append(f'<path d="{EPIGLOTTIS}" fill="#E8D3C3" stroke="{TISSUE_LINE}" stroke-width=".9"/>')
    g.append(f'<path d="{FOLD_L}" fill="#D9B8A6" stroke="{TISSUE_LINE}" stroke-width=".8"/>')
    g.append(f'<path d="{FOLD_R}" fill="#D9B8A6" stroke="{TISSUE_LINE}" stroke-width=".8"/>')
    g.append(f'<path d="{UPPER_TOOTH}" fill="#FFFFFF" stroke="{TOOTH_LINE}" stroke-width="1"/>')
    g.append(f'<path d="{LOWER_TOOTH}" fill="#FFFFFF" stroke="{TOOTH_LINE}" stroke-width="1"/>')
    if lips == "closed":
        g.append(f'<path d="M18,176 L62,179 C68,192 66,204 56,208 C40,210 26,208 18,206 Z" fill="{LIP}" stroke="{LIP_LINE}" stroke-width="1"/>')
        g.append(f'<path d="M18,207 C28,207 44,208 56,209 C64,214 64,226 60,236 C50,244 30,244 18,242 Z" fill="{LIP}" stroke="{LIP_LINE}" stroke-width="1"/>')
    elif lips == "fa":
        g.append(f'<path d="{UPPER_LIP}" fill="{LIP}" stroke="{LIP_LINE}" stroke-width="1"/>')
        g.append(f'<path d="M18,212 C30,206 52,204 68,207 C72,214 66,226 60,236 C50,244 30,244 18,242 Z" fill="{LIP}" stroke="{LIP_LINE}" stroke-width="1"/>')
    else:
        g.append(f'<path d="{UPPER_LIP}" fill="{LIP}" stroke="{LIP_LINE}" stroke-width="1"/>')
        g.append(f'<path d="{LOWER_LIP}" fill="{LIP}" stroke="{LIP_LINE}" stroke-width="1"/>')
    # soft outline of the posterior pharyngeal wall and nasal roof
    g.append(f'<path d="M18,112 C70,92 170,80 252,86 C296,90 326,112 330,150 L332,372" fill="none" stroke="{TISSUE_LINE}" stroke-width="1"/>')
    g.append(extra)
    for a in arrows:
        g.append(a)
    for (x, y, col, num, ring) in marks:
        if ring:
            g.append(f'<circle cx="{x}" cy="{y}" r="9" fill="none" stroke="{col}" stroke-width="1.4" stroke-dasharray="2.4 2"/>')
        g.append(f'<circle cx="{x}" cy="{y}" r="5.4" fill="{col}" stroke="#fff" stroke-width="1.1"/>')
        if num is not None:
            g.append(text(x, y + 2.3, num, 6.3, "#fff", "middle", 700))
    return "".join(g)


def arrow_path(d, col, width=2, head=True, dash=None):
    mid = f'marker-end="url(#ah-{col.strip("#")})"' if head else ""
    da = f'stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{width}" stroke-linecap="round" {da} {mid}/>'


def marker_defs(*cols):
    return "<defs>" + "".join(
        f'<marker id="ah-{c.strip("#")}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>' for c in cols) + "</defs>"


# 17 articulation points: (num, x, y, letters, short label, label side)
POINTS = [
    (1, 180, 222, "ا و ي", "Jawf · open space: long vowels"),
    (2, 302, 334, "ء ه", "Deepest throat"),
    (3, 302, 262, "ع ح", "Middle throat"),
    (4, 304, 212, "غ خ", "Nearest throat"),
    (5, 262, 176, "ق", "Back of tongue · soft palate"),
    (6, 238, 165, "ك", "Back of tongue, a little forward"),
    (7, 176, 158, "ج ش ي", "Middle of tongue · hard palate"),
    (8, 146, 178, "ض", "Side(s) of tongue · upper molars"),
    (9, 121, 167, "ل", "Front edges of tongue · gums"),
    (10, 105, 170, "ن", "Tip · gums (just below lām)"),
    (11, 100, 183, "ر", "Tip and its top · gums"),
    (12, 86, 191, "ط د ت", "Tip · roots of upper incisors"),
    (13, 84, 217, "ص س ز", "Tip · near the lower incisors"),
    (14, 71, 201, "ظ ذ ث", "Tip · edges of upper incisors"),
    (15, 58, 213, "ف", "Inner lower lip · upper incisors"),
    (16, 30, 209, "ب م و", "Both lips"),
    (17, 130, 108, "ن م", "Khayshūm · nasal passage (ghunnah)"),
]
REGION_COL = {1: "#A6823F", 2: "#2F67B1", 3: "#2F67B1", 4: "#2F67B1", 16: "#C2185B", 15: "#C2185B", 17: "#0E8790"}


def region_col(n):
    return REGION_COL.get(n, "#1C5A4B")


def fig_makharij_map():
    # diagram at x offset 150, labels left (front points) and right (throat)
    ox, oy = 150, -40
    marks = [(x, y, region_col(n), n, n == 8) for (n, x, y, _, _) in POINTS]
    body = [f'<g transform="translate({ox},{oy})">{tract(marks=marks)}</g>']
    # label columns: rows sorted by the height of their point to avoid crossings
    left = [17, 7, 9, 10, 8, 11, 12, 14, 16, 15, 13]
    right = [6, 5, 4, 1, 3, 2]
    W = 760
    for i, n in enumerate(left):
        _, x, y, letters, lab = POINTS[n - 1]
        ly = 26 + i * 35
        col = region_col(n)
        body.append(f'<path d="M150,{ly - 4} L{ox + x - 6},{oy + y}" stroke="{col}" stroke-width=".55" fill="none" opacity=".75"/>')
        body.append(f'<circle cx="8" cy="{ly - 4}" r="7.5" fill="{col}"/>')
        body.append(text(8, ly - 0.6, n, 8.4, "#fff", "middle", 700))
        body.append(artext(20, ly + 3, letters, 19, PETROL, "start"))
        body.append(text(20, ly + 19, lab, 9.4, MUTED))
    for i, n in enumerate(right):
        _, x, y, letters, lab = POINTS[n - 1]
        ly = 40 + i * 58
        col = region_col(n)
        body.append(f'<path d="M540,{ly - 4} L{ox + x + 6},{oy + y}" stroke="{col}" stroke-width=".55" fill="none" opacity=".75"/>')
        body.append(f'<circle cx="549" cy="{ly - 4}" r="7.5" fill="{col}"/>')
        body.append(text(549, ly - 0.6, n, 8.4, "#fff", "middle", 700))
        body.append(artext(562, ly + 3, letters, 19, PETROL, "start"))
        body.append(text(562, ly + 19, lab, 9.4, MUTED))
    legend = [("#A6823F", "Al-Jawf · 1 point"), ("#2F67B1", "Al-Ḥalq · 3 points"), ("#1C5A4B", "Al-Lisān · 10 points"),
              ("#C2185B", "Al-Shafatān · 2 points"), ("#0E8790", "Al-Khayshūm · 1 point")]
    for i, (col, lab) in enumerate(legend):
        x = 20 + i * 136
        body.append(f'<circle cx="{x}" cy="428" r="6" fill="{col}"/>')
        body.append(text(x + 10, 431.5, lab, 9.6, INK, "start", 600))
    body.append(text(20, 450, "Point 8 (ḍād) lies on the sides of the tongue, which a mid-line section cannot show: see the tongue map.", 9.4, MUTED))
    save("makharij-map", svg(W, 458, "".join(body), "The seventeen articulation points on a cross-section of the vocal tract"))


def fig_regions():
    tint = (f'<clipPath id="airclip"><path d="{AIR_PATH}"/></clipPath>'
            f'<g clip-path="url(#airclip)"><rect x="0" y="140" width="350" height="240" fill="{GOLD}" fill-opacity=".20"/>'
            f'<rect x="0" y="60" width="350" height="88" fill="#0E8790" fill-opacity=".24"/>'
            f'<rect x="268" y="196" width="80" height="150" fill="#2F67B1" fill-opacity=".26"/></g>')
    body = [f'<g transform="translate(10,-50)">{tract(tint=tint)}'
            f'<path d="{TONGUES["neutral"]}" fill="none" stroke="#1C5A4B" stroke-width="3"/>'
            f'<path d="{UPPER_LIP}" fill="none" stroke="#C2185B" stroke-width="2.6"/><path d="{LOWER_LIP}" fill="none" stroke="#C2185B" stroke-width="2.6"/></g>']
    items = [("#0E8790", "الخَيْشُوم", "Al-Khayshūm", "Nasal passage: the ghunnah", 1),
             ("#A6823F", "الجَوْف", "Al-Jawf", "Open space: the long vowels", 1),
             ("#2F67B1", "الحَلْق", "Al-Ḥalq", "Throat: six letters", 3),
             ("#1C5A4B", "اللِّسَان", "Al-Lisān", "Tongue: eighteen letters", 10),
             ("#C2185B", "الشَّفَتَان", "Al-Shafatān", "Lips: four letters", 2)]
    for i, (col, ar, tr, desc, n) in enumerate(items):
        y = 26 + i * 64
        body.append(f'<rect x="372" y="{y - 14}" width="5" height="46" fill="{col}"/>')
        body.append(artext(386, y + 4, ar, 20, col, "start"))
        body.append(text(386, y + 21, tr, 13, PETROL, "start", 650, SERIF))
        body.append(text(386, y + 36, desc, 11, MUTED))
        body.append(text(640, y + 8, f"{n}", 22, col, "end", 300, SERIF))
        body.append(text(640, y + 22, "point" + ("s" if n > 1 else ""), 9.5, MUTED, "end"))
    save("makharij-regions", svg(650, 340, "".join(body), "The five articulation regions"))


def fig_throat():
    body = []
    # schematic column of the throat
    body.append(f'<rect x="60" y="20" width="90" height="250" rx="10" fill="{TISSUE}" stroke="{TISSUE_LINE}"/>')
    body.append(f'<rect x="80" y="20" width="50" height="250" fill="#fff"/>')
    body.append(arrow_path("M105,262 L105,30", PETROL3, 1.6, True, "4 3"))
    body.append(text(105, 13, "towards the mouth", 11, MUTED, "middle"))
    levels = [(70, "أدنى الحلق", "Adnā al-ḥalq · nearest the mouth", "غ  خ", "Friction high in the throat, near the uvula. Ghayn voiced, khāʾ voiceless."),
              (145, "وسط الحلق", "Wasaṭ al-ḥalq · middle throat", "ع  ح", "The throat narrows in the middle. ʿAyn voiced and tight; ḥāʾ an airy, voiceless friction."),
              (222, "أقصى الحلق", "Aqṣā al-ḥalq · deepest", "ء  ه", "At the vocal folds. Hamzah a clean closure and release; hāʾ open breath.")]
    cols = ["#5B8FCB", "#2F67B1", "#1B4A86"]
    for (y, ar, lab, letters, desc), col in zip(levels, cols):
        body.append(f'<rect x="80" y="{y - 22}" width="50" height="44" fill="{col}" fill-opacity=".18"/>')
        body.append(f'<line x1="80" y1="{y}" x2="130" y2="{y}" stroke="{col}" stroke-width="2"/>')
        body.append(artext(36, y + 9, letters, 26, col, "middle"))
        body.append(f'<line x1="150" y1="{y}" x2="170" y2="{y}" stroke="{col}" stroke-width=".8"/>')
        body.append(artext(178, y - 4, ar, 20, col, "start"))
        body.append(text(178, y + 18, lab.split(" · ")[1].capitalize(), 15, PETROL, "start", 650))
    save("throat-levels", svg(330, 280, "".join(body), "The three levels of the throat"))


def fig_tongue_map():
    body = []
    # tongue seen from above, tip at top
    tongue = ("M170,30 C200,30 222,50 228,84 C236,130 240,190 236,240 C232,286 210,320 170,326 "
              "C130,320 108,286 104,240 C100,190 104,130 112,84 C118,50 140,30 170,30 Z")
    body.append(f'<path d="{tongue}" fill="#F6E3DA" stroke="{TONGUE_LINE}" stroke-width="1.4"/>')
    body.append('<clipPath id="tclip"><path d="' + tongue + '"/></clipPath>')
    zones = [  # (path, colour, opacity)
        ("M90,252 L250,252 L250,340 L90,340 Z", "#6B4226", .22),   # back (root region) qaf/kaf
        ("M90,170 L250,170 L250,246 L90,246 Z", "#1C5A4B", .18),   # middle
        ("M90,0 L250,0 L250,82 L90,82 Z", "#2F67B1", .20),          # tip
    ]
    for d, col, op in zones:
        body.append(f'<path d="{d}" fill="{col}" fill-opacity="{op}" clip-path="url(#tclip)"/>')
    # sides band for dad (rear sides) and lam (front edges)
    body.append(f'<path d="M112,96 C106,140 104,190 106,232" fill="none" stroke="#C2185B" stroke-width="7" stroke-opacity=".55" stroke-linecap="round"/>')
    body.append(f'<path d="M228,96 C234,140 236,190 234,232" fill="none" stroke="#C2185B" stroke-width="7" stroke-opacity=".55" stroke-linecap="round"/>')
    body.append(f'<path d="M118,70 C124,48 146,34 170,34 C194,34 216,48 222,70" fill="none" stroke="#D4761F" stroke-width="6" stroke-opacity=".65" stroke-linecap="round"/>')
    body.append(f'<line x1="170" y1="40" x2="170" y2="318" stroke="{TONGUE_LINE}" stroke-width=".6" stroke-dasharray="3 3"/>')
    # labels
    rows = [
        (300, "ق  ك", "Back: qāf, then kāf just forward", "#6B4226"),
        (222, "ج  ش  ي", "Middle, against the hard palate", "#1C5A4B"),
        (150, "ض", "Side(s), against the upper molars", "#C2185B"),
        (82, "ل", "Front edges, against the gums", "#D4761F"),
        (22, "ن  ر  ط  د  ت  ص  س  ز  ظ  ذ  ث", "Tip: eleven letters, four points", "#2F67B1"),
    ]
    for y, letters, lab, col in rows:
        body.append(f'<line x1="244" y1="{y}" x2="272" y2="{y}" stroke="{col}" stroke-width=".8"/>')
        body.append(artext(280, y + 6, letters, 19, col, "start"))
        body.append(text(280, y + 24, lab, 12, MUTED))
    body.append(label_caps(104, 352, "tip at top · back of the tongue at bottom", 9.5, MUTED, "start"))
    save("tongue-map", svg(560, 360, "".join(body), "Regions of the tongue seen from above"))


def fig_teeth():
    """Upper dental arch with the classical names used in the makharij."""
    import math
    body = []
    cx, cy, rx, ry = 220, 236, 132, 196
    names = [("الثَّنَايَا", "Thanāyā", "central incisors", "#2F67B1"),
             ("الرَّبَاعِيَات", "Rubāʿiyyāt", "lateral incisors", "#2C8A55"),
             ("الأَنْيَاب", "Anyāb", "canines", "#8A4BAF"),
             ("الضَّوَاحِك", "Ḍawāḥik", "first premolars", "#D4761F"),
             ("الطَّوَاحِن", "Ṭawāḥin", "grinding teeth (3 each side)", "#B0313F"),
             ("النَّوَاجِذ", "Nawājidh", "back molars", "#6B4226")]
    seq = [0, 1, 2, 3, 4, 4, 4, 5]
    widths = [30, 24, 24, 24, 28, 28, 28, 26]
    ang = -90.0 + 1.2
    for side in (-1, 1):
        a = -90.0 + side * 1.5
        for k, t in enumerate(seq):
            w = widths[k]
            da = w / (rx * 0.0174533) * 0.98
            mid = a + side * da / 2
            x = cx + rx * math.cos(math.radians(mid))
            y = cy + ry * math.sin(math.radians(mid))
            col = names[t][3]
            rot = mid + 90
            body.append(f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f})">'
                        f'<rect x="{-w / 2 + 1:.1f}" y="-15" width="{w - 2:.1f}" height="30" rx="6" fill="{col}" fill-opacity=".22" stroke="{col}" stroke-width="1.1"/></g>')
            a += side * da
    body.append(text(cx, cy - 40, "palate", 11, MUTED, "middle"))
    body.append(label_caps(cx, 20, "front of the mouth", 9.5, MUTED, "middle"))
    for i, (ar, tr, en, col) in enumerate(names):
        y = 80 + i * 40
        body.append(f'<rect x="440" y="{y - 12}" width="10" height="14" rx="2" fill="{col}" fill-opacity=".22" stroke="{col}"/>')
        body.append(artext(460, y + 1, ar, 17, col, "start"))
        body.append(text(560, y - 3, tr, 11.5, PETROL, "start", 650))
        body.append(text(560, y + 11, en, 10, MUTED))
    save("teeth-arch", svg(700, 360, "".join(body), "The upper teeth and their classical names"))


# ---------------- letter comparison panels -----------------------------------
def mini(tongue, marks, note_top, letter, en, col, velum="up", lips="open", extra="", crop=(30, 120, 300, 230)):
    x0, y0, w, h = crop
    g = tract(tongue=tongue, velum=velum, lips=lips, marks=marks, extra=extra)
    return (f'<svg x="0" y="0" width="{w}" height="{h}" viewBox="{x0} {y0} {w} {h}">{g}</svg>')


def _wrap(t, width, fs):
    """Greedy wrap by estimated glyph width (Inter ~0.53 em)."""
    maxc = max(8, int(width / (fs * 0.53)))
    lines, line = [], ""
    for w in t.split():
        if line and len(line) + 1 + len(w) > maxc:
            lines.append(line); line = w
        else:
            line = (line + " " + w).strip()
    lines.append(line)
    return lines


def pair_figure(name, title, left, right, crop=(30, 120, 300, 200)):
    """left/right: dict(tongue, marks, letter, name, desc, col, velum, lips, extra)"""
    x0, y0, w, h = crop
    k = 0.78  # display scale of the anatomical panels
    dw, dh = w * k, h * k
    W = 2 * dw + 30
    body = []
    for i, p in enumerate((right, left)):  # Arabic order: first letter on the right
        ox = 0 if i == 1 else dw + 30
        g = tract(tongue=p.get("tongue", "neutral"), velum=p.get("velum", "up"), lips=p.get("lips", "open"),
                  marks=p.get("marks", ()), extra=p.get("extra", ""))
        body.append(f'<g transform="translate({ox},30)"><svg width="{dw}" height="{dh}" viewBox="{x0} {y0} {w} {h}">{g}</svg>'
                    f'<rect x="0" y="0" width="{dw}" height="{dh}" fill="none" stroke="{LINE}"/></g>')
        body.append(artext(ox + 4, 24, p["letter"], 26, p["col"], "start"))
        body.append(text(ox + 44, 20, p["name"], 13, PETROL, "start", 700))
        lines = _wrap(" ".join(p["desc"]), dw, 10.4)
        p["_lines"] = lines
        for j, l in enumerate(lines):
            body.append(text(ox, 30 + dh + 16 + j * 13.5, l, 10.4, INK if j == 0 else MUTED, "start", 600 if j == 0 else 400))
    H = 30 + dh + 16 + 13.5 * max(len(left["_lines"]), len(right["_lines"])) + 2
    save(name, svg(W, H, "".join(body), title))


def fig_pairs():
    R, B = "#B0313F", "#2F67B1"
    pair_figure("pair-qaf-kaf", "Qāf and kāf",
                {"tongue": "kaf", "marks": [(240, 160, B, None, False)], "letter": "ك", "name": "Kāf", "col": B,
                 "desc": ["Contact a little further forward, where", "hard and soft palate meet. Lighter, with", "a slight breath (hams) on release."]},
                {"tongue": "qaf", "marks": [(262, 172, R, None, False)], "letter": "ق", "name": "Qāf", "col": R,
                 "desc": ["The deepest part of the tongue meets", "the soft palate. Back of tongue raised:", "full (heavy), no breath escapes."]})
    pair_figure("pair-ta-taa", "Ṭāʾ and tāʾ",
                {"tongue": "ta", "marks": [(87, 184, B, None, False)], "letter": "ت", "name": "Tāʾ", "col": B,
                 "desc": ["Tip at the roots of the upper incisors.", "Tongue body low and flat: light.", "A little breath follows the release."]},
                {"tongue": "ta_heavy", "marks": [(87, 184, R, None, False), (200, 160, R, None, True)], "letter": "ط", "name": "Ṭāʾ", "col": R,
                 "desc": ["Same tip contact as tāʾ, but the back", "and middle rise and cover the tongue", "(iṭbāq): the heaviest letter."]})
    pair_figure("pair-sad-sin", "Ṣād and sīn",
                {"tongue": "sin", "marks": [(82, 214, B, None, False)], "letter": "س", "name": "Sīn", "col": B,
                 "desc": ["Tip close to the lower incisors; air", "whistles through a narrow channel.", "Tongue body flat: light, breathy hiss."]},
                {"tongue": "sad", "marks": [(82, 214, R, None, False), (200, 158, R, None, True)], "letter": "ص", "name": "Ṣād", "col": R,
                 "desc": ["Same tip and whistle as sīn, but the", "tongue body rises like a spoon toward", "the palate: deep, full ṣafīr."]})
    pair_figure("pair-dhal-zay", "Dhāl and zāy",
                {"tongue": "sin", "marks": [(82, 214, B, None, False)], "letter": "ز", "name": "Zāy", "col": B,
                 "desc": ["Tip near the lower incisors (as sīn),", "voiced: a buzzing whistle (ṣafīr).", "The tip stays behind the teeth."]},
                {"tongue": "tha", "marks": [(72, 203, R, None, False)], "letter": "ذ", "name": "Dhāl", "col": R,
                 "desc": ["Tip touches the edges of the upper", "incisors, slightly visible. Voiced,", "soft friction, no whistle."]})
    pair_figure("pair-tha-sin", "Thāʾ and sīn",
                {"tongue": "sin", "marks": [(82, 214, B, None, False)], "letter": "س", "name": "Sīn", "col": B,
                 "desc": ["Tip behind the lower incisors; air", "is focused into a sharp whistle.", "Teeth close together."]},
                {"tongue": "tha", "marks": [(72, 203, R, None, False)], "letter": "ث", "name": "Thāʾ", "col": R,
                 "desc": ["Tip at the edges of the upper incisors;", "soft breathy friction across the tip,", "never a whistle."]})
    pair_figure("pair-dad-zha", "Ḍād and ẓāʾ",
                {"tongue": "zha", "marks": [(72, 203, B, None, False), (200, 160, B, None, True)], "letter": "ظ", "name": "Ẓāʾ", "col": B,
                 "desc": ["Tip at the edges of the upper incisors", "(as dhāl) with the tongue body raised:", "heavy, continuous friction."]},
                {"tongue": "sad", "marks": [(142, 178, R, None, True), (200, 158, R, None, True)], "letter": "ض", "name": "Ḍād", "col": R,
                 "desc": ["Side(s) of the tongue press the upper", "molars (see tongue map); tip stays", "behind the teeth. Heavy, with istiṭālah."]})
    # throat pairs
    def throat_mark(y, col, kind):
        if kind == "closure":
            return f'<line x1="282" y1="{y}" x2="326" y2="{y}" stroke="{col}" stroke-width="5"/>'
        if kind == "narrow":
            return (f'<path d="M276,{y - 12} C292,{y} 292,{y} 276,{y + 12}" fill="none" stroke="{col}" stroke-width="3.4"/>'
                    f'<path d="M332,{y - 12} C314,{y} 314,{y} 332,{y + 12}" fill="none" stroke="{col}" stroke-width="3.4"/>')
        return (f'<path d="M300,{y + 24} L300,{y - 16}" stroke="{col}" stroke-width="2" stroke-dasharray="3 2" marker-end="url(#ah-{col.strip("#")})" fill="none"/>')
    crop_t = (160, 150, 200, 220)
    defs = marker_defs(R, B)
    pair_figure("pair-ha-haa", "Ḥāʾ and hāʾ",
                {"marks": [], "extra": defs + throat_mark(334, B, "open"), "letter": "ه", "name": "Hāʾ", "col": B,
                 "desc": ["Deepest throat. Breath passes freely", "through open vocal folds; soft and", "airy, no squeezing."]},
                {"marks": [], "extra": defs + throat_mark(262, R, "narrow"), "letter": "ح", "name": "Ḥāʾ", "col": R,
                 "desc": ["Middle throat narrows; strong", "smooth friction, still voiceless.", "Never scratchy like khāʾ."]}, crop_t)
    pair_figure("pair-ayn-hamzah", "ʿAyn and hamzah",
                {"marks": [], "extra": defs + throat_mark(334, B, "closure"), "letter": "ء", "name": "Hamzah", "col": B,
                 "desc": ["Vocal folds close fully, then release", "cleanly: a crisp catch (shiddah).", "Nothing is squeezed above it."]},
                {"marks": [], "extra": defs + throat_mark(262, R, "narrow"), "letter": "ع", "name": "ʿAyn", "col": R,
                 "desc": ["Middle throat squeezes while the", "voice continues (tawassuṭ): a tight,", "voiced sound, not a plain vowel."]}, crop_t)
    pair_figure("pair-kha-ghayn", "Khāʾ and ghayn",
                {"marks": [], "extra": defs + throat_mark(212, B, "narrow"), "letter": "غ", "name": "Ghayn", "col": B,
                 "desc": ["Same place as khāʾ, near the uvula,", "with voice: a smooth gargled sound.", "Back of tongue raised: heavy."]},
                {"marks": [], "extra": defs + throat_mark(212, R, "narrow"), "letter": "خ", "name": "Khāʾ", "col": R,
                 "desc": ["Nearest part of the throat; voiceless", "rasping friction (hams). Back of", "tongue raised: heavy."]}, crop_t)


def fig_ghunnah():
    col = "#C2185B"
    defs = marker_defs(col, "#0E8790")
    air = arrow_path("M306,360 L306,200 C306,150 280,124 230,112 L70,110 L22,124", col, 2.2, True, "5 3")
    nun = f'<g transform="translate(0,0)">{tract(tongue="nun", velum="down", marks=[(92,180,"#0E8790",None,False)], arrows=[air], extra=defs)}</g>'
    mim = f'<g>{tract(tongue="neutral", velum="down", lips="closed", marks=[(30,207,"#0E8790",None,False)], arrows=[air], extra=defs)}</g>'
    body = [f'<svg x="0" y="20" width="330" height="290" viewBox="10 80 330 290">{nun}</svg>',
            f'<svg x="350" y="20" width="330" height="290" viewBox="10 80 330 290">{mim}</svg>',
            artext(4, 15, "نّ", 24, PETROL, "start"), text(34, 13, "Nūn: tip at the gums", 17, PETROL, "start", 700),
            artext(354, 15, "مّ", 24, PETROL, "start"), text(384, 13, "Mīm: lips closed", 17, PETROL, "start", 700),
            f'<rect x="0" y="20" width="330" height="290" fill="none" stroke="{LINE}"/>',
            f'<rect x="350" y="20" width="330" height="290" fill="none" stroke="{LINE}"/>',
            ]
    save("ghunnah", svg(680, 314, "".join(body), "Ghunnah: nasal resonance with an oral closure"))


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
            tw = len(lab) * 4.1 + 8
            anchor_x = lx if abs(sx - ex) > 4 else sx + 4 + tw / 2
            body.append(f'<rect x="{anchor_x - tw / 2}" y="{ly - 7.5}" width="{tw}" height="10.5" rx="5" fill="#fff" stroke="{PETROL3}" stroke-width=".6"/>')
            body.append(text(anchor_x, ly + .6, lab, 6.6, PETROL3, "middle", 700))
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
        gaps = [15 if has_ar(ln) else 10.5 for ln in lines]
        total = sum(gaps)
        ty = y + h / 2 - total / 2
        for k, ln in enumerate(lines):
            ty += gaps[k]
            first = k == 0
            col = fc if first else (INK if kind != "s" else "#E8EEEC")
            body.append(mixed(x + w / 2, ty - 3.2, ln, 7.6 if first else 6.9, col, "middle", 700 if first else 400))
    save(name, svg(W, H, "".join(body), title))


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
         [("s", "q1", ""), ("q1", "a1", "yes"), ("q1", "q2", "no"), ("q2", "a2", "yes"), ("q2", "a3", "no"), ("a3", "n", "")], 560, 172)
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
        "a6": (0, 252, 180, 46, ["HEAVY", W("89:28/w1") + " · " + W("6:7/w6"), "kasrah of hamzat al-waṣl, or a", "heavy letter follows"], "heavy"),
    }
    REdges = [("s", "q1", ""), ("q1", "q1a", "yes"), ("q1a", "a1", "yes"), ("q1a", "a2", "kasrah"), ("q1", "q2", "no"),
              ("q2", "q4", ""), ("q4", "a3", "yes"), ("q4", "q5", "no"),
              ("q5", "a4", "no"), ("q5", "q6", "yes"), ("q6", "a5", "yes"), ("q6", "a6", "no")]
    tree("tree-ra", "Decision tree for heavy and light rāʾ", RA, REdges, 600, 300)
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
        "a4": (0, 80, 150, 44, ["NOUN: begin with i", W("6:118/w4") + " · " + W("4:157/w6") + " · " + W("4:12/w56"), W("5:106/w12") + " · " + W("4:176/w8")], "madd"),
        "x": (420, 182, 160, 40, ["ḍammah not original: begin with i", W("38:6/w5") + " · " + W("18:21/w19"), W("10:71/w30") + " · " + W("20:64/w4")], "q"),
    }
    tree("tree-wasl", "Which vowel begins a hamzat al-waṣl", H,
         [("s", "q1", ""), ("q1", "a1", "yes"), ("q1", "q2", "no"), ("q2", "a4", "no"), ("q2", "q3", "yes"),
          ("q3", "a2", "yes"), ("q3", "a3", "no"), ("a3", "x", "")], 580, 226)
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
        "a1": (0, 86, 140, 44, ["TĀʾ MARBŪṬAH  ة", "becomes a quiet hāʾ", W("101:1/w1") + "  →  al-qāriʿah"], "ikhfa"),
        "a2": (150, 86, 140, 44, ["FATḤATĀN (not on ة)", "becomes ā, 2 counts (ʿiwaḍ)", W("13:38/w8") + "  →  azwājā"], "madd"),
        "a3": (300, 86, 140, 44, ["OTHER VOWEL OR TANWĪN", "becomes sukūn", W("112:1/w4") + "  →  aḥad"], "izhar"),
        "a4": (450, 86, 150, 44, ["PRONOUN HĀʾ WITH ṢILAH", "the ṣilah is dropped", W("2:107/w5") + "  →  lah"], "iqlab"),
        "n": (110, 148, 380, 30, ["Then check: madd before the last letter? → ʿāriḍ 2/4/6.", "Qalqalah letter? → clear release. Rāʾ? → apply the rāʾ tree."], "q"),
    }
    tree("tree-stop", "What happens to a word ending at a stop", S,
         [("s", "q1", ""), ("q1", "a1", ""), ("q1", "a2", ""), ("q1", "a3", ""), ("q1", "a4", "")], 600, 180)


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
    body = []
    # shiddah / tawassut / rikhwah
    groups = [("Shiddah · closure", "the sound is blocked, then released", "أ ج د ق ط ب ك ت", 0.0),
              ("Tawassuṭ · in between", "partly blocked, partly flowing", "ل ن ع م ر", 0.5),
              ("Rikhwah · flow", "the sound flows freely", "the other 16 letters", 1.0)]
    for i, (t, d, ex, f) in enumerate(groups):
        y = 14 + i * 46
        body.append(text(0, y + 4, t, 9, PETROL, "start", 700))
        body.append(text(0, y + 15, d, 7.2, MUTED))
        body.append(f'<rect x="190" y="{y - 6}" width="200" height="18" rx="9" fill="#EEF0F2"/>')
        wall = 190 + 200 * (0.35 if f < 1 else 2)
        if f == 0:
            body.append(f'<rect x="{190 + 70}" y="{y - 10}" width="8" height="26" fill="{PETROL}"/>')
            body.append(f'<path d="M196,{y + 3} L254,{y + 3}" stroke="#2F67B1" stroke-width="3" marker-end="url(#ah-2F67B1)"/>')
        elif f == 0.5:
            body.append(f'<rect x="{190 + 70}" y="{y - 10}" width="8" height="12" fill="{PETROL}"/>')
            body.append(f'<path d="M196,{y + 6} L380,{y + 6}" stroke="#2F67B1" stroke-width="2" stroke-dasharray="3 2" marker-end="url(#ah-2F67B1)"/>')
        else:
            body.append(f'<path d="M196,{y + 3} L382,{y + 3}" stroke="#2F67B1" stroke-width="3" marker-end="url(#ah-2F67B1)"/>')
        body.append(artext(560, y + 7, ex, 15, PETROL, "end") if "the other" not in ex else text(560, y + 6, ex, 7.6, MUTED, "end"))
    save("sound-flow", svg(560, 140, marker_defs("#2F67B1") + "".join(body), "Shiddah, tawassuṭ and rikhwah"))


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
        body.append(text(8, y + 13.5, f"{n} · {lab}", 7.8, "#fff" if f > .6 else INK, "start", 650))
        body.append(artext(280, y + 15, ex, 15, PETROL, "start"))
    body.append(text(0, 166, "Even at its lowest degree (with kasrah) a heavy letter is never as thin as a light letter.", 7.2, MUTED))
    save("tafkhim-ladder", svg(420, 172, "".join(body), "Degrees of heaviness"))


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


def fig_waqf_signs():
    pass


def main():
    fig_makharij_map()
    fig_regions()
    fig_throat()
    fig_tongue_map()
    fig_teeth()
    fig_pairs()
    fig_ghunnah()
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
