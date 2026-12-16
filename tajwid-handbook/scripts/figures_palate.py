#!/usr/bin/env python3
"""Where the tongue touches the roof of the mouth (Lessons 2.3-2.4): one small view of the palate from
below for each makhraj of the middle and front of the tongue, drawn on the teeth of the tongue map.

  shaded      where the tongue meets the palate or the teeth
  an arrow    where the air (or the voice) leaves: over the sides, through a groove, over the tip
  no arrow    a full closure, released into the next vowel (or, for nūn, through the nose)

The areas are schematic. They follow the classical descriptions of each makhraj (Ibn al-Jazarī), and the
general pattern of contact for stops, grooved and slit fricatives, laterals and approximants. They are not
measurements; real contact varies from speaker to speaker. Called from figures.main().
"""
from __future__ import annotations

import math

from figures import INK, MUTED, PETROL, PETROL3, SANS, artext, save, svg, text
from figures_makharij import REG, badge, head, upper_arch, wrap_words

CONTACT = REG["lisan"]
PALATE = "#F6E3DA"
PALATE_LINE = "#DDB9AA"
AIR = PETROL3


class Palate:
    """One view of the palate from below, front teeth at the top. v runs from the front of the palate (0) to
    the line of the second molars (1); x is measured from the mid-line."""

    def __init__(self, cx, top, a=76.0, b=112.0, s=0.62):
        self.cx, self.top, self.a, self.b, self.s = cx, top, a, b, s
        self.teeth, self.centre, _ = upper_arch(cx, top, a, b, s=s)
        self.cy = top + b
        self.a2 = a - 38 * s / 2 - 2.5      # the inner edge of the molars
        self.b2 = b - 19 * s / 2 - 2.5      # the inner edge of the incisors
        self.y0 = self.cy - self.b2
        self.y1 = self.centre[(1, 6)][1]

    def y(self, v):
        return self.y0 + v * (self.y1 - self.y0)

    def half(self, y, inset=0.0):
        """Half-width of the palate (less inset) at height y."""
        a, b = self.a2 - inset, self.b2 - inset
        t = (self.cy - y) / b
        return a * math.sqrt(max(0.0, 1 - t * t))

    def outline(self):
        pts = []
        for k in range(0, 61):
            ang = math.radians(180 + k * 3)
            pts.append((self.cx + self.a2 * math.cos(ang), self.cy + self.b2 * math.sin(ang)))
        pts += [(self.cx + self.a2, self.y1 + 18), (self.cx - self.a2, self.y1 + 18)]
        return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"

    def band(self, v0, v1, groove=0.0, inset=0.0):
        """The palate between v0 and v1, full width; with groove, a central channel of that half-width is left open."""
        ya, yb = self.y(v0), self.y(v1)
        ys = [ya + (yb - ya) * k / 24 for k in range(25)]
        if v0 <= 0:      # the cap: start at the very front of the palate
            ys = [self.cy - (self.b2 - inset) + 0.01] + ys[1:]
        right = [(self.cx + self.half(y, inset), y) for y in ys]
        left = [(self.cx - self.half(y, inset), y) for y in ys]
        if groove:
            r = [(max(x, self.cx + groove), y) for x, y in right]
            l_ = [(min(x, self.cx - groove), y) for x, y in left]
            return [self._poly(r + [(self.cx + groove, ys[-1]), (self.cx + groove, ys[0])]),
                    self._poly(l_ + [(self.cx - groove, ys[-1]), (self.cx - groove, ys[0])])]
        return [self._poly(right + list(reversed(left)))]

    def strips(self, v0, v1, w, sides=(-1, 1)):
        """Contact along the teeth, of width w, from v0 to v1 on the given sides."""
        ys = [self.y(v0) + (self.y(v1) - self.y(v0)) * k / 24 for k in range(25)]
        out = []
        for side in sides:
            outer = [(self.cx + side * self.half(y), y) for y in ys]
            inner = [(self.cx + side * max(0.0, self.half(y) - w), y) for y in ys]
            out.append(self._poly(outer + list(reversed(inner))))
        return out

    def arch_band(self, v1, w):
        """A horseshoe of width w along the front of the palate, from one side round to the other, back to v1."""
        y1 = self.y(v1)
        pts_o, pts_i = [], []
        for k in range(0, 91):
            ang = math.radians(180 + k * 2)
            xo, yo = self.cx + self.a2 * math.cos(ang), self.cy + self.b2 * math.sin(ang)
            xi, yi = self.cx + (self.a2 - w) * math.cos(ang), self.cy + (self.b2 - w) * math.sin(ang)
            if yo <= y1:
                pts_o.append((xo, yo))
                pts_i.append((xi, min(yi, y1)))
        return [self._poly(pts_o + list(reversed(pts_i)))]

    @staticmethod
    def _poly(pts):
        return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"


def arrow(points, col=AIR, w=1.3):
    (x1, y1), (x2, y2) = points[-2], points[-1]
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            + head(x2, y2, math.atan2(y2 - y1, x2 - x1), col, 6))


# The cells: letters, point, note (two short lines), and how to draw the contact and the air.
CELLS = [
    ("ت د ط", 12, ("Tip against the roots of the upper", "incisors; the sides seal. ṭāʾ: same contact.")),
    ("ن", 10, ("At the gum, a little behind tāʾ;", "the air goes out through the nose.")),
    ("ر", 11, ("One brief tap of the tip and its top", "on the gum, just behind nūn.")),
    ("ل", 9, ("Front edges on the gum from premolar", "to premolar; air passes at the sides.")),
    ("س ص ز", 13, ("Sides seal, a narrow groove at the", "front: the air whistles (ṣafīr).")),
    ("ث ذ ظ", 14, ("Tip at the edges of the upper incisors;", "air passes over it.")),
    ("ج", 7, ("Middle of the tongue closes against", "the hard palate, then lets go.")),
    ("ش", 7, ("Middle of the tongue near the palate;", "air spreads through a wide channel.")),
    ("ي", 7, ("Middle of the tongue raised; sides touch,", "a wide way stays open (non-madd yāʾ).")),
    ("ك", 6, ("Back of the tongue at the back edge", "of the hard palate. Qāf: further back.")),
    ("ض", 8, ("Edge of the tongue along the upper", "molars: left, right or both.")),
]


def draw(i, P):
    """The contact (shaded) and the air (arrows) of cell i on the palate P."""
    sh, air = [], []
    cx = P.cx
    if i == 0:      # tāʾ, dāl, ṭāʾ: full closure just behind the incisors
        sh += P.band(0, .17) + P.strips(.17, 1, 8)
    elif i == 1:    # nūn: closure at the gum, the tip clear of the teeth
        sh += P.band(.08, .25) + P.strips(.25, 1, 8)
    elif i == 2:    # rāʾ: a narrow band, a tap
        sh += P.band(.2, .3) + P.strips(.3, 1, 6)
    elif i == 3:    # lām: the front edges round the gum to the premolars; the sides open behind them
        sh += P.arch_band(.4, 9)
        for side in (-1, 1):
            y = P.y(.62)
            x = cx + side * (P.half(y) - 5)
            air.append(arrow([(x, P.y(.92)), (x - side * 1.5, P.y(.62)), (x - side * 2, P.y(.47))]))
    elif i == 4:    # sīn, ṣād, zāy: sides sealed, a narrow groove at the front
        sh += P.band(0, .22, groove=3.2) + P.strips(.22, 1, 9)
        air.append(arrow([(cx, P.y(.55)), (cx, P.y(.2)), (cx, P.y(0) - 2)]))
    elif i == 5:    # thāʾ, dhāl, ẓāʾ: the tip at the incisor edges (beyond the palate); sides along the molars
        sh += P.strips(.3, 1, 8)
        (xl, yl), (xr, yr) = P.centre[(-1, 0)], P.centre[(1, 0)]    # the tip at the edges of the incisors
        air.append(f'<ellipse cx="{cx}" cy="{(yl + yr) / 2 + 4:.1f}" rx="{(xr - xl) / 2 + 9:.1f}" ry="5.5" '
                   f'fill="{CONTACT}" fill-opacity=".55"/>')
        air.append(arrow([(cx, P.y(.6)), (cx, P.y(.12)), (cx, P.y(0) - 3)]))
    elif i == 6:    # jīm: full closure across the middle of the hard palate
        sh += P.band(.3, .52) + P.strips(.52, 1, 9)
    elif i == 7:    # shīn: wide channel, sides in contact
        sh += P.band(.18, .38, groove=11) + P.strips(.38, 1, 12)
        air.append(arrow([(cx, P.y(.75)), (cx, P.y(.3)), (cx, P.y(0) - 2)], w=2.2))
    elif i == 8:    # yāʾ: sides along the middle of the palate, a wide way open
        sh += P.strips(.28, .88, 14)
        air.append(arrow([(cx, P.y(.9)), (cx, P.y(.3)), (cx, P.y(.05))], w=1.6))
    elif i == 9:    # kāf: the back edge of the hard palate
        sh += P.band(.84, 1.0) + P.strips(.6, .84, 7)
    elif i == 10:   # ḍād: the edge along the upper molars, one or both sides
        sh += P.strips(.45, 1, 9, sides=(1,))
        sh2 = P.strips(.45, 1, 9, sides=(-1,))
        for side in (1,):
            x = cx + side * (P.half(P.y(.7)) - 13)
            air.append(arrow([(x, P.y(1.0)), (x - side * 1, P.y(.72)), (x - side * 4, P.y(.48))]))
        return ("".join(f'<path d="{d}" fill="{CONTACT}" fill-opacity=".62"/>' for d in sh)
                + "".join(f'<path d="{d}" fill="{CONTACT}" fill-opacity=".26" stroke="{CONTACT}" stroke-opacity=".5" '
                          f'stroke-width=".8" stroke-dasharray="2.4 2"/>' for d in sh2), "".join(air))
    return "".join(f'<path d="{d}" fill="{CONTACT}" fill-opacity=".62"/>' for d in sh), "".join(air)


def fig_palate():
    cols, cw, ch, top0 = 4, 200, 232, 40
    rows = math.ceil((len(CELLS) + 1) / cols)
    W, H = cols * cw, rows * ch + 6
    body = []
    for i, (letters, n, note) in enumerate(CELLS):
        ox, oy = (i % cols) * cw, (i // cols) * ch
        P = Palate(ox + cw / 2, oy + top0)
        contact, air = draw(i, P)
        body.append(f'<path d="{P.outline()}" fill="{PALATE}" stroke="{PALATE_LINE}" stroke-width=".8"/>')
        body.append(contact)
        body.extend(P.teeth)
        body.append(air)
        # the letters and the point
        body.append(artext(ox + cw / 2 + 10, oy + 26, letters, 22, PETROL, "middle"))
        body.append(badge(ox + cw / 2 - 12 - 7.5 * len(letters.replace(" ", "")), oy + 19, str(n), CONTACT, 8))
        for k, line in enumerate(wrap_words(" ".join(note), cw - 16, 10.6)):
            body.append(text(ox + cw / 2, oy + top0 + 150 + k * 13.5, line, 10.6, INK if k == 0 else MUTED, "middle"))
    # the key, in the last cell
    ox, oy = (len(CELLS) % cols) * cw, (len(CELLS) // cols) * ch
    kx, ky = ox + 14, oy + 40
    body.append(text(kx, ky - 14, "FRONT TEETH AT THE TOP", 9.5, MUTED, "start", 700, SANS, 'letter-spacing="1"'))
    body.append(f'<rect x="{kx}" y="{ky}" width="22" height="12" rx="2" fill="{CONTACT}" fill-opacity=".62"/>'
                + text(kx + 30, ky + 10, "the tongue touches here", 10.6, INK))
    body.append(f'<rect x="{kx}" y="{ky + 24}" width="22" height="12" rx="2" fill="{CONTACT}" fill-opacity=".26" '
                f'stroke="{CONTACT}" stroke-opacity=".5" stroke-width=".8" stroke-dasharray="2.4 2"/>'
                + text(kx + 30, ky + 34, "the same, on the other side", 10.6, INK))
    body.append(arrow([(kx, ky + 55), (kx + 22, ky + 55)]) + text(kx + 30, ky + 59, "the way out for the air", 10.6, INK))
    body.append(text(kx, ky + 82, "No arrow: a full closure,", 10.6, MUTED))
    body.append(text(kx, ky + 96, "released into the vowel.", 10.6, MUTED))
    body.append(text(kx, ky + 118, "Schematic, after the classical", 10.6, MUTED))
    body.append(text(kx, ky + 132, "descriptions; real contact", 10.6, MUTED))
    body.append(text(kx, ky + 146, "varies from speaker to speaker.", 10.6, MUTED))
    save("palate-contact", svg(W, H, "".join(body), "Where the tongue touches the roof of the mouth for each makhraj", pad=2))
