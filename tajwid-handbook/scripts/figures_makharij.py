#!/usr/bin/env python3
"""Figures of Lessons 2.1-2.3, drawn on the master section in anatomy.py.

  makharij-regions  the five regions painted on the section (2.1)
  makharij-map      the seventeen points: whole section plus the front of the mouth enlarged (2.1)
  throat-levels     the three depths of the throat, a side close-up (2.2)
  tongue-map        the tongue from above under the upper teeth (2.3)
  pair-qaf-kaf      qāf and kāf, with the tongue really moving (2.3)

Called from figures.main(). Arabic is set from Unicode text in Amiri; nothing is drawn as artwork.
"""
from __future__ import annotations

import math

import anatomy as A
from figures import C, INK, MUTED, PETROL, SERIF, artext, label_caps, save, svg, text

REG = {"jawf": "#A6823F", "halq": "#2F67B1", "lisan": "#1C5A4B", "shafatan": "#C2185B", "khayshum": "#0E8790"}
TINT = {"jawf": "#F4EBD6", "khayshum": "#D3ECEC", "halq": "#2F67B1"}


# ------------------------------------------------------------------ placing the section in a figure
class View:
    """Shows the crop (x, y, w, h in drawing units) of the section in a box at (bx, by) of width bw."""

    def __init__(self, crop, bx, by, bw):
        self.cx, self.cy, self.cw, self.ch = crop
        self.bx, self.by, self.bw = bx, by, bw
        self.k = bw / self.cw
        self.bh = self.ch * self.k

    def __call__(self, x, y):
        """Centimetres on the section -> figure units."""
        px, py = A.P(x, y)
        return (round(self.bx + (px - self.cx) * self.k, 1), round(self.by + (py - self.cy) * self.k, 1))

    def wrap(self, content, cid, r=8, frame="#D9CDBB", clip=True):
        g = f'<g transform="translate({self.bx - self.cx * self.k:.2f},{self.by - self.cy * self.k:.2f}) scale({self.k:.4f})">{content}</g>'
        if not clip:
            return g
        out = (f'<defs><clipPath id="{cid}"><rect x="{self.bx}" y="{self.by}" width="{self.bw:.1f}" height="{self.bh:.1f}" rx="{r}"/>'
               f'</clipPath></defs><g clip-path="url(#{cid})">{g}</g>')
        if frame:
            out += (f'<rect x="{self.bx}" y="{self.by}" width="{self.bw:.1f}" height="{self.bh:.1f}" rx="{r}" fill="none" '
                    f'stroke="{frame}" stroke-width="1"/>')
        return out


def full_view(bx, by, bw):
    return View((0, 0, A.W, A.H), bx, by, bw)


def cm_crop(x0, y0, x1, y1):
    (a, b), (c, d) = A.P(x0, y0), A.P(x1, y1)
    return (a, b, c - a, d - b)


def badge(x, y, n, col, r=7.6, fs=None):
    fs = fs or r * 1.12
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="#FFFFFF" stroke-width="1.3"/>'
            + text(x, y + fs * .36, n, fs, "#FFFFFF", "middle", 700))


def ring(x, y, col, r=10):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="1.4" stroke-dasharray="2.6 2.1"/>'


def dot(x, y, col, r=2.6):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="#FFFFFF" stroke-width=".9"/>'


def leader(pts, col, w=.8, op=.9):
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-opacity="{op}" stroke-linejoin="round"/>'


def glow_defs(fid, cols):
    return "".join(
        f'<radialGradient id="{fid}-gl-{c.strip("#")}"><stop offset="0" stop-color="{c}" stop-opacity=".55"/>'
        f'<stop offset=".55" stop-color="{c}" stop-opacity=".22"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
        for c in cols)


def glow_tone(col):
    """The colour of a contact glow: the dark brown of heavy letters turns muddy on the tongue, so it glows warmer."""
    return {C["heavy"]: "#B07A45"}.get(col, col)


def glow(fid, x, y, col, r):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{fid}-gl-{col.strip("#")})"/>'


def air_clip(cid):
    return f'<clipPath id="{cid}"><path d="{A.cm(A.AIR)}"/></clipPath>'


# region tints, drawn on the air under the anatomy (drawing units)
NOSE = [(-2.2, -5.0), (8.8, -5.0), (8.8, -1.7), (7.66, -1.8), (7.45, -2.02), (7.0, -2.25), (6.4, -2.42), (5.7, -2.5),
        (5.05, -2.55), (4.5, -2.7), (2.5, -2.85), (0.5, -2.7), (-2.2, -2.45)]
THROAT_BAND = [(7.62, -0.4), (7.56, 0.6), (7.47, 1.6), (7.33, 2.6), (7.18, 3.5), (7.04, 4.25), (6.94, 4.72)]


def region_tints(idp, halq=True):
    g = [f"<defs>{air_clip(idp + '-air')}</defs>", f'<g clip-path="url(#{idp}-air)">']
    x0, y0, w, h = A.window_rect()
    g.append(f'<rect x="{x0 - 20}" y="{y0}" width="{w + 40}" height="{h}" fill="{TINT["jawf"]}"/>')
    g.append(f'<path d="M{" L".join(f"{a},{b}" for a, b in A.pts(NOSE))} Z" fill="{TINT["khayshum"]}"/>')
    if halq:
        g.append(f'<path d="{A.cm(THROAT_BAND, closed=False)}" fill="none" stroke="{REG["halq"]}" stroke-opacity=".6" '
                 f'stroke-width="24" stroke-linecap="round"/>')
        g.append(f'<path d="{A.cm(A.LARYNX_BACK, closed=False)} M{" L".join(f"{a},{b}" for a, b in A.pts(A.LARYNX_FRONT))}" '
                 f'fill="none" stroke="{REG["halq"]}" stroke-opacity=".6" stroke-width="16"/>')
    g.append("</g>")
    return "".join(g)


# ------------------------------------------------------------------ 2.1 the five regions
def fig_regions():
    fid = "rg"
    v = full_view(236, 6, 288)
    over = ""
    for f in A.FOLDS:  # the vocal folds belong to the throat
        over += f'<path d="M{" L".join(f"{a},{b}" for a, b in A.pts(f))} Z" fill="{REG["halq"]}" fill-opacity=".75"/>'
    sec = A.section(fid, "map", under=region_tints(fid), over=over)
    body = [v.wrap(sec, fid + "-c", clip=False)]

    def block(x, y, key, ar, tr, n, desc, anchor="start"):
        col = REG[key]
        out = [artext(x, y, ar, 20, col, anchor)]
        unit = "point" if n == 1 else "points"
        out.append(text(x, y + 18, tr, 13.2, PETROL, anchor, 650, SERIF))
        out.append(text(x, y + 32, f"{n} {unit} · {desc}", 10.4, MUTED, anchor))
        return "".join(out)

    L, Rx = 218, 548
    # khayshūm: left, top
    a = v(0.0, -3.6)
    body.append(block(L, 34, "khayshum", "الخَيْشُوم", "Al-Khayshūm", 1, "nasal passage", "end"))
    body.append(leader([(L + 6, 40), (a[0] - 4, a[1])], REG["khayshum"]) + dot(*a, REG["khayshum"]))
    # shafatān: left, middle, forked to both lips
    u, lo = v(-1.33, -0.42), v(-1.33, 0.92)
    body.append(block(L, 150, "shafatan", "الشَّفَتَان", "Al-Shafatān", 2, "the two lips", "end"))
    j = (L + 14, 156)
    body.append(leader([(L + 6, 156), j], REG["shafatan"]) + leader([j, (u[0] - 3, u[1])], REG["shafatan"])
                + leader([j, (lo[0] - 3, lo[1])], REG["shafatan"]) + dot(*u, REG["shafatan"]) + dot(*lo, REG["shafatan"]))
    # lisān: left, bottom
    t = v(2.6, 0.2)
    body.append(block(L, 262, "lisan", "اللِّسَان", "Al-Lisān", 10, "the tongue", "end"))
    body.append(leader([(L + 6, 268), (t[0], t[1])], REG["lisan"]) + dot(*t, REG["lisan"]))
    # jawf: right, top, forked to the mouth and the throat
    m1, m2 = v(3.4, -1.8), v(7.05, 0.9)
    body.append(block(Rx, 40, "jawf", "الجَوْف", "Al-Jawf", 1, "open space of mouth and throat"))
    j = (Rx - 16, 46)
    body.append(leader([(Rx - 6, 46), j], REG["jawf"]) + leader([j, m1], REG["jawf"]) + leader([j, m2], REG["jawf"])
                + dot(*m1, REG["jawf"]) + dot(*m2, REG["jawf"]))
    # ḥalq: right, lower
    hq = v(7.36, 2.5)
    body.append(block(Rx, 214, "halq", "الحَلْق", "Al-Ḥalq", 3, "the throat"))
    body.append(leader([(Rx - 6, 220), hq], REG["halq"]) + dot(*hq, REG["halq"]))
    H = 6 + v.bh + 4
    save("makharij-regions", svg(760, round(H), "".join(body), "The five articulation regions on a section of the mouth and throat"))


# ------------------------------------------------------------------ 2.1 the seventeen points
# (number, region, letters, x cm, y cm) on the upper side of each point, as in the table of Lesson 2.1
MAIN_PTS = [
    (17, "khayshum", "ن م", 0.0, -3.6),
    (7, "lisan", "ج ش ي", 3.3, -2.2),
    (6, "lisan", "ك", 5.0, -1.98),
    (1, "jawf", "ا و ي", 2.45, -1.32),
    (5, "lisan", "ق", 6.45, -1.25),
    (4, "halq", "غ خ", 7.05, -0.05),
    (3, "halq", "ع ح", 7.06, 2.3),
    (2, "halq", "ء ه", 6.1, 5.5),
]
FRONT_PTS = [
    (12, "lisan", "ط د ت", 0.84, -0.88),
    (10, "lisan", "ن", 1.12, -1.09),
    (11, "lisan", "ر", 1.4, -1.27),
    (9, "lisan", "ل", 1.7, -1.5),
    (15, "shafatan", "ف", 0.0, 0.19),
    (14, "lisan", "ظ ذ ث", 0.24, 0.05),
    (13, "lisan", "ص ز س", 0.63, 0.08),
    (16, "shafatan", "ب م و", -1.12, 0.25),
]
DAD = (3.4, -0.95)
ZOOM = (-1.55, -2.05, 2.0, 1.15)  # stops short of point 1, which sits just behind it


def fig_map():
    fid = "mm"
    body = [f"<defs>{glow_defs(fid, list(REG.values()))}</defs>"]
    # enlarged front of the mouth (left) and the whole section (right)
    vi = View(cm_crop(*ZOOM), 96, 46, 280)
    body.append(vi.wrap(A.section(fid + "i", "natural"), fid + "-ci", r=9))
    body.append(label_caps(vi.bx + 44, vi.by + 14, "enlarged", 7.6, MUTED))  # between the lip outline and the leaders
    vm = full_view(424, 46, 250)
    body.append(vm.wrap(A.section(fid + "m", "natural"), fid + "-cm", clip=False))
    z0, z1 = vm(ZOOM[0], ZOOM[1]), vm(ZOOM[2], ZOOM[3])
    body.append(f'<rect x="{z0[0]}" y="{z0[1]}" width="{z1[0] - z0[0]:.1f}" height="{z1[1] - z0[1]:.1f}" rx="3" fill="none" '
                f'stroke="{PETROL}" stroke-width=".9" stroke-dasharray="3 2"/>')
    body.append(leader([(z0[0], z0[1]), (vi.bx + vi.bw, vi.by)], PETROL, .6, .55))
    body.append(leader([(z0[0], z1[1]), (vi.bx + vi.bw, vi.by + vi.bh)], PETROL, .6, .55))

    def label(n, reg, letters, lx, ly, side):
        col = REG[reg]
        if side == "end":
            return badge(lx, ly, n, col, 7.6) + artext(lx - 11, ly + 6, letters, 17, PETROL, "end")
        return badge(lx, ly, n, col, 7.6) + artext(lx + 11, ly + 6, letters, 17, PETROL, "start")

    # whole section: a top row (nose and palate) and a right column (throat)
    top_m = {17: 400, 1: 458, 7: 532, 6: 610, 5: 650}
    for (n, reg, letters, x, y) in MAIN_PTS:
        col = REG[reg]
        mx, my = vm(x, y)
        if n in top_m:
            lx, ly = top_m[n], 16
            body.append(leader([(lx, ly + 8), (mx, my - 6)], col, .7, .75))
        else:
            lx, ly = 708, my
            body.append(leader([(lx - 9, ly), (mx + 6, my)], col, .7, .75))
        body.append(label(n, reg, letters, lx, ly, "start"))
        body.append(glow(fid, mx, my, col, 13) + badge(mx, my, n, col, 6.4))
    dx, dy = vm(*DAD)
    body.append(ring(dx, dy, REG["lisan"], 9) + text(dx, dy + 3.2, "8", 8.6, REG["lisan"], "middle", 700))
    # enlargement: a top row (gum and roots of the teeth), a left column (lips), a bottom row (tooth edges)
    top_i = {12: 176, 10: 250, 11: 290, 9: 332}
    left_i = {15: 186}  # 15 sits between the upper incisor edge and the lower lip, so its label rises above 16
    bot_i = {14: 192, 13: 262}
    by = vi.by + vi.bh + 16
    for (n, reg, letters, x, y) in FRONT_PTS:
        col = REG[reg]
        mx, my = vi(x, y)
        if n in top_i:
            lx, ly = top_i[n], 16
            body.append(leader([(lx, ly + 8), (mx, my - 7)], col, .7, .8))
            body.append(label(n, reg, letters, lx, ly, "start"))
        elif n in bot_i:
            lx, ly = bot_i[n], by
            body.append(leader([(lx, ly - 8), (mx, my + 7)], col, .7, .8))
            body.append(label(n, reg, letters, lx, ly, "start"))
        else:
            lx, ly = 80, left_i.get(n, my)
            body.append(leader([(lx + 9, ly), (mx - 7, my)], col, .7, .8))
            body.append(label(n, reg, letters, lx, ly, "end"))
        body.append(glow(fid, mx, my, col, 12) + badge(mx, my, n, col, 6.8))
    # legend
    ly = by + 34
    items = [("jawf", "Al-Jawf · 1 point"), ("halq", "Al-Ḥalq · 3 points"), ("lisan", "Al-Lisān · 10 points"),
             ("shafatan", "Al-Shafatān · 2 points"), ("khayshum", "Al-Khayshūm · 1 point")]
    for i, (reg, lab) in enumerate(items):
        x = 10 + i * 150
        body.append(f'<circle cx="{x}" cy="{ly}" r="6" fill="{REG[reg]}"/>' + text(x + 11, ly + 3.6, lab, 10.4, INK, "start", 600))
    body.append(text(4, ly + 22, "Point 8 (ḍād, dashed ring) is on the sides of the tongue, which a mid-line section cannot show: "
                     "see the tongue map in Lesson 2.3.", 10, MUTED))
    save("makharij-map", svg(760, round(ly + 30), "".join(body), "The seventeen articulation points on a section of the mouth and throat"))


# ------------------------------------------------------------------ helpers for the close-ups
def head(x, y, ang, col, s=6.5):
    """A filled arrowhead at (x, y) pointing at angle ang (radians)."""
    a, b = ang + 2.62, ang - 2.62
    return (f'<path d="M{x:.1f},{y:.1f} L{x + s * math.cos(a):.1f},{y + s * math.sin(a):.1f} '
            f'L{x + s * math.cos(b):.1f},{y + s * math.sin(b):.1f} Z" fill="{col}"/>')


def flow(v, cmpts, col, w=1.3, dash="4 3", op=.8):
    """A dashed airflow line through centimetre points, with a head at the last point."""
    q = [v(x, y) for x, y in cmpts]
    d = A.smooth(q, closed=False)
    (x1, y1), (x2, y2) = q[-2], q[-1]
    return (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash}" stroke-opacity="{op}" '
            f'stroke-linecap="round"/>' + head(x2 + (x2 - x1) * .0, y2, math.atan2(y2 - y1, x2 - x1), col))


def italic(x, y, s, size=12, fill=MUTED, anchor="start"):
    return text(x, y, s, size, fill, anchor, 400, SERIF, 'font-style="italic"')


# ------------------------------------------------------------------ 2.2 the three depths of the throat
THROAT_LEVELS = [  # point, Arabic name, English, letters, y cm, airway from-to (cm), colour
    (4, "أَدْنَى الحَلْقِ", "Nearest the mouth", "غ خ", -0.25, (6.15, 8.0), "#5B8FCB"),
    (3, "وَسَطُ الحَلْقِ", "Middle", "ع ح", 2.2, (6.6, 8.0), "#2F67B1"),
    (2, "أَقْصَى الحَلْقِ", "Deepest", "ء ه", 5.5, (5.5, 6.7), "#1B4A86"),
]
THROAT_CENTRE = {4: (6.9, -0.25), 3: (7.03, 2.2), 2: (6.1, 5.5)}
AIRFLOW = [(6.1, 6.32), (6.1, 5.5), (6.28, 4.85), (6.6, 4.15), (6.8, 3.3), (7.03, 2.2), (7.02, 1.0), (6.9, -0.25),
           (6.45, -0.7), (6.0, -1.1), (5.3, -1.52), (4.6, -1.7), (4.3, -1.72)]


def fig_throat():
    fid = "th"
    v = View(cm_crop(4.0, -2.85, 8.4, 6.3), 4, 6, 186)
    under = [f"<defs>{air_clip(fid + '-air')}"
             + "".join(f'<radialGradient id="{fid}-g{n}"><stop offset="0" stop-color="{c}" stop-opacity=".5"/>'
                       f'<stop offset=".6" stop-color="{c}" stop-opacity=".2"/><stop offset="1" stop-color="{c}" stop-opacity="0"/>'
                       f'</radialGradient>' for (n, *_r, c) in THROAT_LEVELS)
             + "</defs>", f'<g clip-path="url(#{fid}-air)">']
    for (n, ar, en, letters, y, (xa, xb), c) in THROAT_LEVELS:
        cx, cy = A.P(*THROAT_CENTRE[n])
        under.append(f'<ellipse cx="{cx}" cy="{cy}" rx="34" ry="24" fill="url(#{fid}-g{n})"/>')
        (x1, y1), (x2, _) = A.P(xa, y), A.P(xb, y)
        under.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y1}" stroke="{c}" stroke-width="2.2"/>')
    under.append("</g>")
    over = "".join(f'<path d="M{" L".join(f"{a},{b}" for a, b in A.pts(f))} Z" fill="{THROAT_LEVELS[2][6]}" fill-opacity=".8"/>'
                   for f in A.FOLDS)
    sec = A.section(fid, "natural", under="".join(under), over=over)
    body = [v.wrap(sec, fid + "-c", r=9, frame="#D9CDBB")]
    body.append(flow(v, AIRFLOW, PETROL, 1.2, "3.5 2.6", .7))
    x0 = 202
    for (n, ar, en, letters, y, _, c) in THROAT_LEVELS:
        mx, my = v(*THROAT_CENTRE[n])
        body.append(leader([(mx + 8, my), (x0, my)], c, .9, .9))
        body.append(badge(mx, my, n, c, 7.4))
        body.append(badge(x0 + 9, my, n, c, 8.6))
        # three lines with clear air between them: the letters' tails, the name's marks, the English caps
        body.append(artext(x0 + 24, my + 8, letters, 23, c, "start"))
        body.append(artext(x0, my + 42, ar, 16, PETROL, "start"))
        body.append(text(x0, my + 66, en, 12.6, PETROL, "start", 650, SERIF))
    # anatomy, lightly named
    t = v(5.0, 1.2)
    body.append(italic(t[0], t[1], "tongue", 12.5, "#8E4F41", "middle"))
    e = v(5.83, 3.95)
    body.append(italic(v.bx + 7, e[1] + 4, "epiglottis", 11.5, MUTED) + leader([(v.bx + 59, e[1]), (e[0] - 1, e[1])], MUTED, .6, .8))
    f = v(5.72, 5.5)
    body.append(italic(v.bx + 7, f[1] - 2, "vocal", 11.5, MUTED) + italic(v.bx + 7, f[1] + 10, "folds", 11.5, MUTED)
                + leader([(v.bx + 37, f[1] + 1), (f[0], f[1])], MUTED, .6, .8))
    m = v(4.3, -1.72)
    body.append(text(m[0] + 2, m[1] - 9, "to the mouth", 11.5, PETROL, "start", 600))
    lb = v(6.1, 6.3)
    H = v.by + v.bh
    body.append(text(lb[0], H + 15, "air from the lungs", 11.5, PETROL, "middle", 600))
    save("throat-levels", svg(330, round(max(H + 22, v(*THROAT_CENTRE[2])[1] + 72)), "".join(body),
                              "The three depths of the throat, seen from the side"))


# ------------------------------------------------------------------ 2.3 the tongue from above
PART = {"tip": "#2C6B78", "lam": "#D4761F", "dad": "#8A4BAF", "mid": "#1C5A4B", "kaf": "#9B6A3C", "qaf": "#6B4226"}
PART_TINT = {"tip": "#D2E5E8", "lam": "#F7D2AE", "dad": "#E0CBEC", "mid": "#CDE4D8", "kaf": "#EEDCC4", "qaf": "#E2CDBD"}
TONGUE_MAP_SCALE = 1.35  # the tongue map fills the page of Lesson 2.3 at this size
# upper teeth from the midline back: width along the arch, depth across it, corner radius (about 4 units to the mm)
UPPER_TEETH = [("central incisor", 32, 19, 5), ("lateral incisor", 25, 18, 5), ("canine", 28, 25, 9),
               ("first premolar", 26, 30, 9), ("second premolar", 25, 30, 9), ("first molar", 37, 38, 10),
               ("second molar", 33, 36, 10)]


def ellipse_pt(cx, cy, a, b, deg):
    t = math.radians(deg)
    return cx + a * math.cos(t), cy + b * math.sin(t)


def upper_arch(cx, top, a, b, gap=1.5, s=1.0, teeth=None, paint=None):
    """The upper teeth from above, as light outlines, their sizes multiplied by s.

    teeth  the teeth from the midline back (default UPPER_TEETH); paint(i) gives (fill, fill opacity, stroke)
    Returns the shapes, each tooth's centre by (side, index), and the points just inside the arch on the
    right side, which the edge of the tongue follows."""
    cy = top + b
    shapes, centre, inner = [], {}, []
    for side in (-1, 1):
        deg = -90.0
        for i, (_, w, d, r) in enumerate(teeth or UPPER_TEETH):
            w, d, r = w * s, d * s, r * s
            start, run = deg, 0.0
            while run < w:
                p0 = ellipse_pt(cx, cy, a, b, deg)
                deg += side * .1
                run += math.dist(p0, ellipse_pt(cx, cy, a, b, deg))
            mid = (start + deg) / 2
            x, y = ellipse_pt(cx, cy, a, b, mid)
            t = math.radians(mid)
            rot = math.degrees(math.atan2(b * math.cos(t), -a * math.sin(t)))
            paint_ = (f'fill="{paint(i)[0]}" fill-opacity="{paint(i)[1]}" stroke="{paint(i)[2]}" stroke-width="1.1"' if paint
                      else 'fill="#FFFFFF" stroke="#A9B2B8" stroke-width="1"')
            shapes.append(f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f})"><rect x="{-w / 2 + 1.3:.1f}" '
                          f'y="{-d / 2:.1f}" width="{w - 2.6:.1f}" height="{d:.1f}" rx="{r:.1f}" {paint_}/></g>')
            centre[(side, i)] = (x, y)
            if side == 1:
                nx, ny = b * math.cos(t), a * math.sin(t)
                nl = math.hypot(nx, ny)
                inner.append((x - nx / nl * (d / 2 + gap), y - ny / nl * (d / 2 + gap)))
    return shapes, centre, inner


def fig_tongue_map():
    fid = "tm"
    S = TONGUE_MAP_SCALE  # the drawing is scaled; the text keeps its size
    W, cx, top, a, b = 760, 350, 22 + 6 * S, 108 * S, 166 * S
    teeth, centre, inner = upper_arch(cx, top, a, b, s=S)
    ty = {i: centre[(1, i)][1] for i in range(len(UPPER_TEETH))}
    # the edge of the tongue: just inside the teeth, round at the tip, then on past the last molar towards the throat
    xl, yl = inner[-1][0] - cx, inner[-1][1]
    xi, yi = inner[0][0] - cx, inner[0][1]
    half = ([(0, yi - 1.5), (xi + 2, yi + 1.5)] + [(x - cx, y) for x, y in inner[1:]]
            + [(xl - 1 * S, yl + 30 * S), (xl - 6 * S, yl + 58 * S), (xl - 15 * S, yl + 84 * S)])
    right = [(cx + x, y) for x, y in half]
    left = [(cx - x, y) for x, y in reversed(half[1:])]
    yb = half[-1][1]
    tng = A.smooth(right + [(cx + 44 * S, yb + 20 * S), (cx - 44 * S, yb + 20 * S)] + left, closed=True, k=.95)
    rim = A.smooth([(cx - x, y) for x, y in reversed(half[1:])] + right, closed=False)

    def edge(y0, y1, sgn=None):
        """The rim of the tongue between two heights: one side, or round the tip when sgn is None."""
        if sgn is None:
            pts_ = [(cx - x, y) for x, y in reversed(half[1:]) if y <= y1] + [(cx + x, y) for x, y in half if y <= y1]
        else:
            pts_ = [(cx + sgn * x, y) for x, y in half if y0 <= y <= y1]
        return A.smooth(pts_, closed=False)

    y_lam_end = ty[3] + 4 * S                      # lām: from the first premolar round the tip
    y_dad0, y_dad1 = ty[3] + 10 * S, ty[6] + 22 * S  # ḍād: the sides from the premolars to the last molar
    y_mid = (ty[3] + ty[5]) / 2 + 6 * S
    y_kaf = yl + 26 * S
    y_qaf = y_kaf + 40 * S
    body = [f'<defs><linearGradient id="{fid}-t" gradientUnits="userSpaceOnUse" x1="0" y1="{yi}" x2="0" y2="{yb + 20 * S}">'
            f'<stop offset="0" stop-color="#F5D6CC"/><stop offset=".72" stop-color="#EDBBAC"/><stop offset=".88" stop-color="#F4D6CD"/>'
            f'<stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
            f'<clipPath id="{fid}-c"><path d="{tng}"/></clipPath></defs>']
    body.append(label_caps(cx, 10, "front of the mouth", 9.5, MUTED, "middle"))
    body.append(f'<path d="{tng}" fill="url(#{fid}-t)"/>')
    z = [f'<g clip-path="url(#{fid}-c)">']
    def ell(cy_, rx, ry, k):
        return (f'<ellipse cx="{cx}" cy="{cy_:.1f}" rx="{rx * S:.1f}" ry="{ry * S:.1f}" fill="{PART_TINT[k]}" '
                f'stroke="{PART[k]}" stroke-width="1.1"/>')
    z.append(ell(yi - 14 * S, 86, 58, "tip"))
    z.append(f'<path d="{edge(0, y_lam_end)}" fill="none" stroke="{PART_TINT["lam"]}" stroke-width="{17 * S:.1f}" stroke-linecap="round" stroke-opacity=".92"/>')
    for sgn in (-1, 1):
        z.append(f'<path d="{edge(y_dad0, y_dad1, sgn)}" fill="none" stroke="{PART_TINT["dad"]}" stroke-width="{22 * S:.1f}" stroke-linecap="round"/>')
    z.append(ell(y_mid, 44, 30, "mid"))
    z.append(ell(y_kaf, 60, 15, "kaf"))
    z.append(ell(y_qaf, 62, 17, "qaf"))
    z.append(f'<line x1="{cx}" y1="{yi + 40 * S:.1f}" x2="{cx}" y2="{yb - 4 * S:.1f}" stroke="#C98C7D" stroke-width="1" stroke-opacity=".55"/>')
    z.append("</g>")
    body += z
    body.append(f'<path d="{rim}" fill="none" stroke="#A65F4F" stroke-width="1.2"/>')
    body.append(f'<path d="{edge(0, y_lam_end)}" fill="none" stroke="{PART["lam"]}" stroke-width="2.3" stroke-linecap="round"/>')
    for sgn in (-1, 1):
        body.append(f'<path d="{edge(y_dad0, y_dad1, sgn)}" fill="none" stroke="{PART["dad"]}" stroke-width="2.3" stroke-linecap="round"/>')
    body += teeth
    # marks on the tongue
    y_tip = yi + 17 * S
    body.append(f'<rect x="{cx - 19}" y="{y_tip - 7.5}" width="38" height="15" rx="7.5" fill="{PART["tip"]}" stroke="#FFFFFF" stroke-width="1.2"/>'
                + text(cx, y_tip + 3.5, "10–14", 9.6, "#FFFFFF", "middle", 700))

    def rim_x(y):
        for (x0, y0), (x1, y1) in zip(half, half[1:]):
            if y0 <= y <= y1:
                return x0 + (x1 - x0) * (y - y0) / (y1 - y0)
        return half[-1][0]

    y_lam = (ty[1] + ty[2]) / 2 + 4 * S
    x_lam = cx - rim_x(y_lam) + 9 * S
    y_dad = (ty[4] + ty[5]) / 2 + 6 * S
    x_dad = cx - rim_x(y_dad) + 10 * S
    for n, (x, y, k) in {7: (cx, y_mid, "mid"), 6: (cx, y_kaf, "kaf"), 5: (cx, y_qaf, "qaf"), 9: (x_lam, y_lam, "lam"),
                         8: (x_dad, y_dad, "dad")}.items():
        body.append(badge(x, y, n, PART[k], 7.6))
    body.append(badge(2 * cx - x_dad, y_dad, 8, PART["dad"], 7.6))

    def block(x, y, side, n, col, letters, title, detail, detail2=None):
        sgn = 1 if side == "right" else -1
        anc = "start" if side == "right" else "end"
        out = [badge(x + sgn * 9, y, n, col, 8.4), artext(x + sgn * 24, y + 7, letters, 19, col, anc),
               text(x, y + 28, title, 13, PETROL, anc, 650, SERIF), text(x, y + 43, detail, 11.4, MUTED, anc)]
        if detail2:
            out.append(text(x, y + 57, detail2, 11.4, MUTED, anc))
        return "".join(out)

    reach = max(x for x, _ in centre.values()) - cx + 19 * S + 16  # past the outer edge of the molars
    R, L = round(cx + reach), round(cx - reach)
    # right column: labels pushed down where they would touch, with elbowed leaders
    want = [("tip", y_tip, 48), ("mid", y_mid, 58), ("kaf", y_kaf, 58), ("qaf", y_qaf, 58)]
    ly, floor = {}, -1e9
    for k, y, h in want:
        ly[k] = max(y, floor + 12)
        floor = ly[k] + h - 12
    body.append(leader([(cx + 20, y_tip), (R - 30, y_tip), (R - 6, ly["tip"])], PART["tip"], .8))
    body.append(f'<rect x="{R}" y="{ly["tip"] - 7.5}" width="38" height="15" rx="7.5" fill="{PART["tip"]}"/>'
                + text(R + 19, ly["tip"] + 3.5, "10–14", 9.6, "#FFFFFF", "middle", 700)
                + text(R + 46, ly["tip"] + 4.5, "Tip · five points", 13, PETROL, "start", 650, SERIF)
                + artext(R, ly["tip"] + 32, "ن ر ط د ت ص ز س ظ ذ ث", 18, PART["tip"], "start"))
    for k, n, letters, title, detail in (("mid", 7, "ج ش ي", "Middle", "against the hard palate"),
                                         ("kaf", 6, "ك", "Back, a little forward", "edge of the hard palate"),
                                         ("qaf", 5, "ق", "Furthest back", "against the soft palate")):
        y = {"mid": y_mid, "kaf": y_kaf, "qaf": y_qaf}[k]
        pts_ = [(cx + 9, y), (R - 6, ly[k])] if abs(ly[k] - y) < .5 else [(cx + 9, y), (R - 30, y), (R - 6, ly[k])]
        body.append(leader(pts_, PART[k], .8))
        body.append(block(R, ly[k], "right", n, PART[k], letters, title, detail))
    body.append(leader([(x_lam - 9, y_lam), (L + 6, y_lam)], PART["lam"], .8))
    body.append(block(L, y_lam, "left", 9, PART["lam"], "ل", "Front edges", "against the gums", "of the front teeth"))
    body.append(leader([(x_dad - 9, y_dad), (L + 6, y_dad)], PART["dad"], .8))
    body.append(block(L, y_dad, "left", 8, PART["dad"], "ض", "Side(s)", "left, right or both,", "by the upper molars"))
    H = max(yb + 20 * S + 26, ly["qaf"] + 52)
    body.append(label_caps(cx, yb + 20 * S + 18, "towards the throat", 9.5, MUTED, "middle"))
    save("tongue-map", svg(W, round(H), "".join(body), "The tongue seen from above under the upper teeth, with the parts that make each letter"))


# ------------------------------------------------------------------ 2.4 the upper teeth and their names
ARCH_TEETH = UPPER_TEETH + [("third molar", 30, 34, 10)]
TEETH_GROUPS = [  # classical name, transliteration, English, colour, teeth from the midline
    ("الثَّنَايَا", "Thanāyā", "central incisors", "#2F67B1", (0,)),
    ("الرَّبَاعِيَات", "Rubāʿiyyāt", "lateral incisors", "#2C8A55", (1,)),
    ("الأَنْيَاب", "Anyāb", "canines", "#8A4BAF", (2,)),
    ("الضَّوَاحِك", "Ḍawāḥik", "first premolars", "#D4761F", (3,)),
    ("الطَّوَاحِن", "Ṭawāḥin", "grinding teeth (3 each side)", "#B0313F", (4, 5, 6)),
    ("النَّوَاجِذ", "Nawājidh", "back molars", "#6B4226", (7,)),
]


def fig_teeth_arch():
    """The upper teeth from above, drawn as on the tongue map, each group in its colour, with a key.

    A key rather than leaders: lines to the front teeth would have to cross the canines."""
    W, cx, top, a, b = 760, 236, 30, 112, 184
    group = {i: g for g in TEETH_GROUPS for i in g[4]}
    teeth, centre, inner = upper_arch(cx, top, a, b, teeth=ARCH_TEETH,
                                      paint=lambda i: (group[i][3], .2, group[i][3]))
    body = [label_caps(cx, 12, "front of the mouth", 9.5, MUTED, "middle")]
    # the palate, inside the teeth
    half = [(0, inner[0][1] - 2)] + [(x - cx, y) for x, y in inner] + [(inner[-1][0] - cx - 8, inner[-1][1] + 22)]
    right = [(cx + x, y) for x, y in half]
    left = [(cx - x, y) for x, y in reversed(half[1:])]
    yb = half[-1][1]
    body.append(f'<path d="{A.smooth(right + [(cx, yb + 12)] + left, closed=True, k=.95)}" fill="#F6EEE9"/>')
    body.append(text(cx, top + b * .55, "palate", 11, MUTED, "middle"))
    body += teeth
    # the key, from the front teeth back
    x0, y0, step = 452, 26, 36
    for k, (ar, tr, en, col, idx) in enumerate(TEETH_GROUPS):
        y = y0 + k * step
        body.append(f'<rect x="{x0}" y="{y - 9}" width="15" height="18" rx="4" fill="{col}" fill-opacity=".2" '
                    f'stroke="{col}" stroke-width="1.1"/>')
        body.append(artext(x0 + 124, y + 6, ar, 18, col, "end"))
        body.append(text(x0 + 140, y - 1, tr, 12.5, PETROL, "start", 650, SERIF) + text(x0 + 140, y + 12, en, 10.5, MUTED))
    H = max(yb + 18, y0 + 5 * step + 20)
    save("teeth-arch", svg(W, round(H), "".join(body), "The upper teeth and their classical names"))


# ------------------------------------------------------------------ 2.3 qāf and kāf
QAF_KAF = {  # contact centre (cm), point, colour, letter, name, description (kept from the verified pair figure)
    "kaf": ((4.95, -2.0), 6, C["light"], "ك", "Kāf",
            "Contact a little further forward, where hard and soft palate meet. Lighter, with a slight breath (hams) on release."),
    "qaf": ((6.38, -1.38), 5, C["heavy"], "ق", "Qāf",
            "The deepest part of the tongue meets the soft palate. Back of tongue raised: full (heavy), no breath escapes."),
}


def wrap_words(s, width, size):
    """Greedy line breaks for Inter at the given size (average advance about 0.53 em)."""
    out, line = [], ""
    for w in s.split():
        t = (line + " " + w).strip()
        if len(t) * size * .53 > width and line:
            out.append(line)
            line = w
        else:
            line = t
    return out + [line]


def fig_qaf_kaf():
    fid = "qk"
    pw, gap, ty0 = 330, 40, 40
    rest = A.TONGUE["rest"]
    free_end = next(i for i, q in enumerate(rest) if q == (5.8, 3.3))
    ghost = (f'<path d="{A.arc(rest, len(rest) - 1, free_end)}" fill="none" stroke="#5C656E" stroke-width="1.1" '
             f'stroke-dasharray="3 2.4" stroke-opacity=".75"/>')
    body = [f'<defs>{glow_defs(fid, [glow_tone(QAF_KAF[k][2]) for k in QAF_KAF])}</defs>']
    H = 0
    for i, key in enumerate(("kaf", "qaf")):  # Arabic order: qāf, the first of the pair, on the right
        (gx, gy), n, col, letter, name, desc = QAF_KAF[key]
        v = View(cm_crop(2.4, -3.0, 8.2, 1.4), i * (pw + gap), ty0, pw)
        gcx, gcy = A.P(gx, gy)
        over = ghost + f'<circle cx="{gcx}" cy="{gcy}" r="17" fill="url(#{fid}-gl-{glow_tone(col).strip("#")})"/>'
        body.append(v.wrap(A.section(f"{fid}{key}", "natural", tongue=key, over=over), f"{fid}-c{key}", r=9))
        mx, my = v(gx, gy)
        body.append(badge(mx, my, n, col, 8))
        # title
        body.append(artext(v.bx + 2, 28, letter, 30, col, "start"))
        body.append(text(v.bx + 34, 24, name, 15, PETROL, "start", 650, SERIF)
                    + text(v.bx + 68, 24, f"· point {n}", 11.5, MUTED))
        # anatomy names: the hard palate on its bone, the soft palate in the air above it
        hp, sp = v(3.6, -2.465), v(6.2, -2.66)
        body.append(italic(hp[0], hp[1], "hard palate", 10, MUTED, "middle"))
        body.append(italic(sp[0], sp[1], "soft palate", 11.5, MUTED, "middle"))
        tg = v(4.4, 0.75)
        body.append(italic(tg[0], tg[1], "tongue", 12, "#8E4F41", "middle"))
        if key == "kaf":
            body.append(flow(v, [(4.45, -1.88), (3.8, -1.73), (3.2, -1.63), (2.6, -1.5)], col, 1.4, "3.6 2.6", .9))
            bt = v(3.15, -1.84)
            body.append(text(bt[0], bt[1], "breath (hams)", 10.5, col, "middle", 600))
        # description
        lines = wrap_words(desc, pw - 4, 11.6)
        y0 = ty0 + v.bh + 20
        for j, l in enumerate(lines):
            body.append(text(v.bx, y0 + j * 15.5, l, 11.6, INK if j == 0 else MUTED, "start", 600 if j == 0 else 400))
        H = max(H, y0 + 15.5 * (len(lines) - 1) + 8)
    # legend for the dashed outline
    body.append(text(2 * pw + gap, 24, "", 1))
    lg = f'<path d="M{2 * pw + gap - 168},{20} h22" stroke="#5C656E" stroke-width="1.1" stroke-dasharray="3 2.4"/>'
    body.append(lg + text(2 * pw + gap - 140, 24, "tongue at rest", 11, MUTED))
    save("pair-qaf-kaf", svg(2 * pw + gap, round(H), "".join(body), "Qāf and kāf: where the back of the tongue meets the palate"))
