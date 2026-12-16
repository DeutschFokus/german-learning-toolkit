#!/usr/bin/env python3
"""The master section of the mouth and throat used by the makhārij figures.

A mid-line section seen from the side, facing left, shown through a window so that no face
is drawn: only the inside of the mouth, nose and throat, the teeth and the two lips. The
landmarks are written in centimetres from the edge of the upper incisor (x towards the
back, y downwards), with adult proportions; the throat is shortened by about a fifth so that
the figure stays near square. P() maps them to one 360 x 400 drawing space, and every figure
crops that space with a viewBox.

Two looks share the same geometry:
  natural  tissue colours, for figures that show how a letter is made;
  map      neutral anatomy with the five regions in their colours (Lesson 2.1).

The tongue poses of the heavy (covered) letters and of ḥāʾ and ʿayn, and the turned-back epiglottis that goes with
them, follow imaging studies of Arabic speakers: see docs/figure-evidence.md.

No SVG filters or <pattern> fills are used: Chromium's PDF backend would rasterise them.
Gradients, clip paths and opacity stay vector.
"""
from __future__ import annotations

S = 36.0                      # drawing units per centimetre
OX, OY = 1.5, 4.75            # centimetre position of the drawing's top-left corner (to the front, above)
W, H = 360, 400               # the drawing space


def P(x, y):
    """Centimetres from the upper incisor edge -> drawing units."""
    return (round(S * (x + OX), 1), round(S * (y + OY), 1))


def pts(cm):
    return [P(x, y) for x, y in cm]


def smooth(points, closed=True, k=1.0):
    """A Catmull-Rom curve through the points, written as cubic Bézier segments."""
    n = len(points)

    def p(i):
        return points[i % n] if closed else points[max(0, min(n - 1, i))]

    d = [f"M{points[0][0]:.1f},{points[0][1]:.1f}"]
    for i in range(n if closed else n - 1):
        p0, p1, p2, p3 = p(i - 1), p(i), p(i + 1), p(i + 2)
        c1 = (p1[0] + (p2[0] - p0[0]) * k / 6, p1[1] + (p2[1] - p0[1]) * k / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) * k / 6, p2[1] - (p3[1] - p1[1]) * k / 6)
        d.append(f"C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}")
    return " ".join(d) + (" Z" if closed else "")


def cm(cmpts, closed=True, k=1.0):
    return smooth(pts(cmpts), closed, k)


def arc(cmpts, i, j, k=1.0):
    """Segments i..j (wrapping) of the closed curve through cmpts: lets a stroke follow part of a filled shape."""
    q = pts(cmpts)
    n = len(q)
    d = [f"M{q[i % n][0]:.1f},{q[i % n][1]:.1f}"]
    m = (j - i) % n
    for s_ in range(m):
        a = i + s_
        p0, p1, p2, p3 = q[(a - 1) % n], q[a % n], q[(a + 1) % n], q[(a + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) * k / 6, p1[1] + (p2[1] - p0[1]) * k / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) * k / 6, p2[1] - (p3[1] - p1[1]) * k / 6)
        d.append(f"C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}")
    return " ".join(d)


# ------------------------------------------------------------------ landmarks (cm)
WINDOW = (-1.05, -4.7, 8.45, 6.36)     # left, top, right, bottom; the lips stand out of the left side

AIR = [  # the airway: nose, nasopharynx, back wall of the throat, larynx, then hidden under the tongue
    (-1.2, -4.3), (1.5, -4.42), (4.0, -4.42), (5.4, -4.3), (6.3, -4.08), (7.1, -3.62), (7.55, -2.95),
    (7.7, -2.2), (7.7, -1.2), (7.6, 0.0), (7.5, 1.2), (7.35, 2.4), (7.2, 3.4), (7.05, 4.2), (6.95, 4.7),
    (6.7, 4.85), (6.6, 5.3), (6.55, 5.9), (6.5, 6.6),
    (5.65, 6.6), (5.62, 5.9), (5.6, 5.2), (5.66, 4.55),
    (5.75, 4.1), (5.4, 3.5), (4.5, 3.3), (3.4, 2.8), (2.4, 2.1), (1.7, 1.5), (1.2, 1.0),
    (0.78, 0.55), (0.5, 0.17), (0.1, 0.1), (-0.6, 0.25), (-1.2, 0.25), (-2.2, -4.2),
]
WALL = [(-1.2, -4.3), (1.5, -4.42), (4.0, -4.42), (5.4, -4.3), (6.3, -4.08), (7.1, -3.62), (7.55, -2.95),
        (7.7, -2.2), (7.7, -1.2), (7.6, 0.0), (7.5, 1.2), (7.35, 2.4), (7.2, 3.4), (7.05, 4.2), (6.95, 4.7),
        (6.92, 5.2)]
LARYNX_BACK = [(6.7, 4.85), (6.6, 5.3), (6.55, 5.9), (6.5, 6.6)]
LARYNX_FRONT = [(5.66, 4.55), (5.6, 5.2), (5.62, 5.9), (5.65, 6.6)]
FOOD_PIPE = [(6.9, 5.0), (6.86, 5.8), (6.84, 6.6)]

PALATE_ORAL = [(5.05, -1.98), (4.2, -2.13), (3.4, -2.22), (2.6, -2.08), (2.0, -1.74), (1.5, -1.32),
               (1.15, -1.1), (0.88, -0.98)]
NASAL_FLOOR = [(-1.2, -2.45), (0.5, -2.7), (2.5, -2.85), (4.5, -2.7), (5.05, -2.55)]
PALATE_BLOCK = NASAL_FLOOR + [(5.12, -2.25)] + PALATE_ORAL + [(0.5, -1.02), (0.16, -1.04), (0.12, -1.5),
                                                              (-0.2, -1.92), (-1.2, -1.95)]
PALATE_BONE = [(-1.2, -2.3), (0.5, -2.56), (2.5, -2.72), (4.5, -2.58), (4.98, -2.45), (4.85, -2.28),
               (4.0, -2.36), (3.2, -2.42), (2.3, -2.3), (1.6, -1.86), (1.2, -1.42), (0.98, -1.2),
               (0.6, -1.16), (0.3, -1.22), (0.05, -1.6), (-0.4, -2.02), (-1.2, -2.15)]

VELUM = {
    "up": [(5.05, -2.55), (5.7, -2.5), (6.4, -2.42), (7.0, -2.25), (7.45, -2.02), (7.66, -1.82), (7.55, -1.55),
           (7.3, -1.3), (7.05, -1.1), (6.95, -0.92), (6.9, -0.68), (6.83, -0.55), (6.74, -0.66), (6.69, -0.92),
           (6.6, -1.12), (6.2, -1.42), (5.65, -1.75), (5.05, -1.98)],
    "down": [(5.05, -2.55), (5.9, -2.35), (6.5, -1.85), (6.85, -1.1), (6.95, -0.4), (6.88, 0.05), (6.7, 0.0),
             (6.55, -0.4), (6.25, -1.05), (5.7, -1.6), (5.05, -1.98)],
}

UPPER_INCISOR = [(0.16, -1.04), (0.15, -0.82), (0.11, -0.56), (0.06, -0.3), (0.02, -0.08), (0.04, 0.03), (0.11, 0.04),
                 (0.19, -0.06), (0.29, -0.2), (0.41, -0.36), (0.55, -0.53), (0.68, -0.69), (0.8, -0.83), (0.87, -0.97),
                 (0.5, -1.04)]
UPPER_PULP = [(0.4, -1.05), (0.37, -0.72), (0.3, -0.42), (0.36, -0.44), (0.5, -0.74), (0.6, -1.05)]
UPPER_ROOT = [(0.2, -1.04), (0.5, -1.75), (0.95, -2.2), (1.05, -1.6), (0.86, -0.99)]
LOWER_INCISOR = [(0.47, 0.13), (0.44, 0.34), (0.42, 0.58), (0.43, 0.8), (0.46, 0.98), (0.72, 1.0), (0.98, 0.97),
                  (0.9, 0.8), (0.79, 0.6), (0.67, 0.4), (0.57, 0.22), (0.52, 0.13)]
LOWER_PULP = [(0.62, 1.0), (0.6, 0.72), (0.55, 0.45), (0.62, 0.48), (0.72, 0.74), (0.8, 1.0)]
LOWER_ROOT = [(0.46, 0.97), (0.62, 1.8), (0.84, 2.25), (1.04, 1.6), (0.99, 0.97)]
MANDIBLE = [(0.5, 1.22), (0.35, 2.0), (0.3, 2.8), (0.55, 3.5), (1.1, 3.85), (1.8, 3.8), (1.95, 3.2), (1.7, 2.4),
            (1.4, 1.6), (1.16, 1.18)]

# each lip: front profile first (top to bottom), then its inner side back to the start
LIPS = {
    "open": (
        [(-1.05, -1.95), (-1.22, -1.55), (-1.36, -0.95), (-1.43, -0.45), (-1.32, -0.06), (-1.0, 0.16),
         (-0.5, 0.2), (-0.15, 0.12), (-0.02, -0.3), (0.08, -0.8), (0.14, -1.3), (0.04, -1.75), (-0.45, -1.98)],
        [(-1.0, 0.34), (-1.34, 0.55), (-1.43, 0.95), (-1.32, 1.45), (-1.05, 1.86),
         (-0.5, 1.88), (0.15, 1.75), (0.44, 1.4), (0.4, 0.95), (0.3, 0.45), (-0.05, 0.33), (-0.5, 0.3)],
    ),
}
LIPS["closed"] = (  # bāʾ and mīm: the lips meet along their red parts
    [(-1.05, -1.95), (-1.22, -1.55), (-1.36, -0.95), (-1.43, -0.45), (-1.33, -0.02), (-1.02, 0.24),
     (-0.5, 0.27), (-0.15, 0.2), (-0.02, -0.3), (0.08, -0.8), (0.14, -1.3), (0.04, -1.75), (-0.45, -1.98)],
    [(-1.02, 0.27), (-1.34, 0.52), (-1.43, 0.95), (-1.32, 1.45), (-1.05, 1.86),
     (-0.5, 1.88), (0.15, 1.75), (0.44, 1.4), (0.4, 0.95), (0.3, 0.45), (-0.05, 0.29), (-0.5, 0.27)],
)
LIP_FRONT = {"open": ((0, 5), (0, 4)), "closed": ((0, 5), (0, 4))}     # points of each lip on the outline of the section
LIP_STROKE = {"open": ((0, 9), (8, 4)), "closed": ((0, 9), (8, 4))}    # free surfaces of each lip (wrapping ranges), outlined
VERMILION = {"open": (
    [(-1.37, -0.95), (-1.43, -0.45), (-1.32, -0.06), (-1.0, 0.16), (-0.5, 0.2), (-0.15, 0.12), (-0.3, -0.06),
     (-0.75, -0.12), (-1.08, -0.42)],
    [(-1.0, 0.34), (-0.5, 0.3), (-0.05, 0.33), (-0.2, 0.5), (-0.65, 0.56), (-1.05, 0.8), (-1.4, 1.12),
     (-1.43, 0.95), (-1.34, 0.55)],
), "closed": (
    [(-1.37, -0.95), (-1.43, -0.45), (-1.33, -0.02), (-1.02, 0.24), (-0.5, 0.27), (-0.15, 0.2), (-0.3, 0.0),
     (-0.75, -0.07), (-1.08, -0.4)],
    [(-1.02, 0.27), (-0.5, 0.27), (-0.05, 0.29), (-0.2, 0.46), (-0.65, 0.53), (-1.05, 0.78), (-1.4, 1.1),
     (-1.43, 0.95), (-1.34, 0.52)],
)}

# a hair's gap between the lips: the closed lips with their meeting edges moved 0.07 cm apart (the slight gap some
# teachers keep in iqlāb and ikhfāʾ shafawī)
def _shift(points, dy, cond):
    return [(x, round(y + dy, 3)) if cond(y) else (x, y) for x, y in points]


LIPS["gap"] = (_shift(LIPS["closed"][0], -0.07, lambda y: y > 0.1), _shift(LIPS["closed"][1], 0.07, lambda y: y < 0.4))
VERMILION["gap"] = (_shift(VERMILION["closed"][0], -0.07, lambda y: y > 0.1),
                    _shift(VERMILION["closed"][1], 0.07, lambda y: y < 0.4))
LIP_FRONT["gap"], LIP_STROKE["gap"] = LIP_FRONT["closed"], LIP_STROKE["closed"]

EPIGLOTTIS = [(5.75, 4.3), (5.85, 3.7), (6.1, 3.0), (6.45, 2.35), (6.75, 1.95), (6.82, 2.08), (6.62, 2.6),
              (6.36, 3.3), (6.16, 3.95), (6.06, 4.42)]
def _turn(points, origin, deg):
    """Points turned about origin by deg (positive: the top moves towards the back of the throat)."""
    import math
    c, s_ = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    ox, oy = origin
    return [(round(ox + (x - ox) * c - (y - oy) * s_, 3), round(oy + (x - ox) * s_ + (y - oy) * c, 3)) for x, y in points]


EPI_BASE = (5.9, 4.36)
EPI_POSES = {  # the epiglottis tips back with the tongue root: a little for the heavy letters, more for ḥāʾ and ʿayn
    "rest": EPIGLOTTIS,
    "back": _turn(EPIGLOTTIS, EPI_BASE, 4),
    "deep": _turn(EPIGLOTTIS, EPI_BASE, 9),
}
FOLDS = ([(5.66, 5.42), (6.08, 5.5), (5.66, 5.6)], [(6.56, 5.42), (6.14, 5.5), (6.56, 5.6)])
FOLD_POSES = {  # a teaching convention: the folds drawn as two flaps that meet in the middle
    "rest": FOLDS,
    "open": ([(5.66, 5.42), (5.84, 5.5), (5.66, 5.6)], [(6.56, 5.42), (6.38, 5.5), (6.56, 5.6)]),
    "closed": ([(5.66, 5.42), (6.11, 5.5), (5.66, 5.6)], [(6.56, 5.42), (6.11, 5.5), (6.56, 5.6)]),
}
HYOID = (5.0, 4.47, 0.42, 0.2)
THYROID = [(5.4, 4.75), (5.3, 5.4), (5.34, 6.2)]
TURBINATES = [
    [(0.3, -3.0), (1.0, -3.4), (2.5, -3.55), (4.0, -3.45), (4.85, -3.1), (4.6, -2.98), (3.0, -3.06), (1.5, -3.1)],
    [(1.3, -3.88), (2.5, -4.12), (4.0, -4.12), (4.9, -3.88), (4.6, -3.72), (3.0, -3.78), (1.8, -3.78)],
]

TONGUE = {
    "rest": [(0.76, 0.42), (0.95, 0.06), (1.45, -0.4), (2.2, -0.86), (3.1, -1.2), (4.05, -1.36), (4.9, -1.3),
             (5.6, -1.05), (6.1, -0.56), (6.38, 0.15), (6.48, 1.0), (6.35, 1.9), (6.08, 2.7),
             (5.8, 3.3), (5.45, 3.72), (4.9, 3.9), (4.1, 3.62), (3.2, 3.12), (2.35, 2.5), (1.65, 1.82), (1.2, 1.22),
             (0.95, 0.8)],
    # the back of the tongue, a little forward, closes against the meeting of hard and soft palate
    "kaf": [(0.76, 0.45), (0.9, 0.1), (1.25, -0.3), (1.8, -0.68), (2.5, -1.02), (3.3, -1.36), (4.1, -1.74),
            (4.75, -2.06), (5.3, -2.0), (5.9, -1.55), (6.3, -0.85), (6.48, 0.1), (6.5, 1.2), (6.3, 2.0),
            (6.05, 2.75), (5.8, 3.3), (5.45, 3.72), (4.9, 3.9), (4.1, 3.62), (3.2, 3.12), (2.35, 2.5), (1.65, 1.82),
            (1.2, 1.22), (0.95, 0.8)],
    # the furthest back of the tongue rises to the soft palate, by the uvula
    "qaf": [(0.76, 0.45), (0.9, 0.12), (1.25, -0.26), (1.8, -0.6), (2.5, -0.9), (3.3, -1.1), (4.2, -1.26),
            (5.0, -1.42), (5.62, -1.6), (6.14, -1.56), (6.55, -1.27), (6.79, -0.72), (6.83, 0.1), (6.72, 0.9),
            (6.45, 1.9), (6.1, 2.75), (5.8, 3.3), (5.45, 3.72), (4.9, 3.9), (4.1, 3.62), (3.2, 3.12), (2.35, 2.5),
            (1.65, 1.82), (1.2, 1.22), (0.95, 0.8)],
}

# The poses below share the root and floor of the tongue from (5.8, 3.3); only the tip, blade and body move.
_FLOOR = [(5.8, 3.3), (5.45, 3.72), (4.9, 3.9), (4.1, 3.62), (3.2, 3.12), (2.35, 2.5), (1.65, 1.82), (1.2, 1.22)]
_LOW = [(4.95, -1.25), (5.6, -1.02), (6.1, -0.56), (6.38, 0.15), (6.48, 1.0), (6.35, 1.9), (6.08, 2.7)]
# The heavy (muṭbaq) letters, after imaging studies of Arabic speakers (docs/figure-evidence.md): against the light
# partner the middle of the tongue sits lower, the back rises and draws back towards the soft palate and the
# uvula, and the root draws back, narrowing the upper throat. The tongue is hollowed like a spoon under the palate.
_SPOON_BACK = [(4.8, -1.3), (5.4, -1.36), (5.95, -1.2), (6.4, -0.88), (6.82, -0.2), (7.08, 0.3), (7.12, 0.9),
               (6.88, 1.62), (6.42, 2.35), (6.12, 2.95)]   # the narrowest point: the upper throat, below the uvula
TONGUE.update({
    # nūn: the tip against the gum behind the upper incisors (point 10); the body stays low
    "nun": [(0.84, -0.86), (0.9, -1.0), (1.1, -1.12), (1.45, -1.25), (1.9, -1.3), (2.6, -1.35), (3.4, -1.38),
            (4.2, -1.37)] + _LOW + _FLOOR + [(1.25, 0.75), (1.18, 0.3), (1.04, -0.12), (0.9, -0.5)],
    # ikhfāʾ: the tip held just off the gum (no contact) while the ghunnah sounds
    "nun_ikhfa": [(0.9, -0.62), (0.98, -0.78), (1.15, -0.9), (1.5, -1.04), (1.95, -1.16), (2.6, -1.27), (3.4, -1.33),
                  (4.2, -1.35)] + _LOW + _FLOOR + [(1.25, 0.75), (1.2, 0.3), (1.08, -0.1), (0.95, -0.42)],
    # tāʾ: the tip against the roots of the upper incisors (point 12); body low and flat
    "ta": [(0.74, -0.74), (0.8, -0.9), (0.98, -1.02), (1.35, -1.12), (1.9, -1.2), (2.6, -1.27), (3.4, -1.32),
           (4.2, -1.33)] + _LOW + _FLOOR + [(1.25, 0.75), (1.16, 0.3), (1.0, -0.1), (0.82, -0.42)],
    # ṭāʾ: the same tip; the middle lower, the back raised and drawn back (iṭbāq)
    "ta_heavy": [(0.74, -0.74), (0.8, -0.9), (0.98, -1.03), (1.35, -1.12), (1.9, -1.03), (2.6, -0.93), (3.4, -0.95),
                 (4.15, -1.12)] + _SPOON_BACK + _FLOOR + [(1.25, 0.75), (1.16, 0.3), (1.0, -0.1), (0.82, -0.42)],
    # sīn and zāy: the tip close to the lower incisors (point 13), the blade near the gum leaving a narrow channel
    "sin": [(0.66, 0.2), (0.7, -0.1), (0.84, -0.52), (1.06, -0.88), (1.4, -1.1), (1.95, -1.2), (2.6, -1.27),
            (3.4, -1.32), (4.2, -1.33)] + _LOW + _FLOOR + [(0.96, 0.72)],
    # ṣād: the tip and channel of sīn; the middle lower, the back raised and drawn back (iṭbāq)
    "sad": [(0.66, 0.2), (0.7, -0.1), (0.84, -0.52), (1.06, -0.88), (1.4, -1.1), (1.95, -1.02), (2.6, -0.93),
            (3.4, -0.95), (4.15, -1.12)] + _SPOON_BACK + _FLOOR + [(0.96, 0.72)],
    # thāʾ and dhāl: the tip against the edges of the upper incisors (point 14), the body low
    "tha": [(0.16, 0.08), (0.3, -0.12), (0.55, -0.42), (0.95, -0.74), (1.5, -0.98), (2.2, -1.14), (3.0, -1.25),
            (3.8, -1.31), (4.6, -1.3), (5.3, -1.15), (5.85, -0.86), (6.2, -0.4), (6.4, 0.2), (6.48, 1.0), (6.35, 1.9),
            (6.08, 2.7)] + _FLOOR + [(0.96, 0.64), (0.76, 0.26), (0.5, 0.15), (0.28, 0.15)],
    # ẓāʾ: the tip of thāʾ; the middle lower, the back raised and drawn back (iṭbāq)
    "zha": [(0.16, 0.08), (0.3, -0.12), (0.55, -0.42), (0.95, -0.74), (1.5, -0.93), (2.2, -0.92), (3.0, -0.9),
            (3.8, -1.0)] + _SPOON_BACK + _FLOOR + [(0.96, 0.64), (0.76, 0.26), (0.5, 0.15), (0.28, 0.15)],
    # ḍād: the edges of the tongue meet the upper molars, off the mid-line (see the palate figure); in the mid-line
    # the tongue is hollowed as for the other heavy letters. The classical description gives the tip no place.
    "dad": [(0.76, 0.42), (0.9, 0.06), (1.2, -0.36), (1.7, -0.78), (2.3, -0.93), (3.0, -0.96), (3.7, -1.02),
            (4.3, -1.18)] + _SPOON_BACK + _FLOOR + [(0.95, 0.8)],
    # ḥāʾ and ʿayn: the body low, the root drawn back low in the throat, where the epiglottis tips back towards
    # the back wall (with EPI_POSES["deep"])
    "pharyngeal": [(0.76, 0.42), (0.95, 0.08), (1.45, -0.32), (2.2, -0.74), (3.1, -1.04), (4.05, -1.14), (4.9, -1.04),
                   (5.55, -0.74), (6.0, -0.24), (6.3, 0.42), (6.55, 1.12), (6.72, 1.75), (6.56, 2.42), (6.2, 3.0)]
                  + _FLOOR + [(0.95, 0.8)],
    # khāʾ and ghayn: the back of the tongue raised close under the uvula, leaving a narrow gap
    "kha": [(0.76, 0.45), (0.92, 0.1), (1.3, -0.28), (1.85, -0.62), (2.55, -0.92), (3.35, -1.12), (4.2, -1.27),
            (5.0, -1.37), (5.6, -1.43), (6.1, -1.32), (6.48, -1.02), (6.7, -0.52), (6.8, 0.1), (6.72, 0.9), (6.45, 1.9),
            (6.1, 2.75)] + _FLOOR + [(0.95, 0.8)],
})

LOOK = {
    "natural": dict(tissue=("#F4EBE1", "#EBDDCD"), air="#FFFFFF", wall="#E0B3A4", bone="#FBF7F0", bone_line="#DDCFBA",
                    palate="#F1DDD1", mucosa="#E1AE9F", tongue=("#EEB9A8", "#D58E7C"), tongue_line="#A65F4F",
                    velum=("#F0C6B8", "#E0A595"), velum_line="#B37264", lip=("#E9AC9C", "#CB7F70"), lip_line="#A05B4C",
                    tooth_line="#9FA8AE", turb="#EFD7CC", turb_line="#D3AE9F", epi="#EEC9BB", epi_line="#BA8676",
                    fold="#DCA392", frame="#DCD0BF", root="#E2D6C3", pulp="#F2D3CA"),
    "map": dict(tissue=("#F0ECE6", "#E8E3DB"), air="#FFFFFF", wall="#D3CABD", bone="#F9F7F3", bone_line="#DBD4C8",
                palate="#E9E4DC", mucosa="#CFC4B5", tongue=("#D6E9DD", "#BFD9C8"), tongue_line="#1C5A4B",
                velum=("#E8E2D9", "#DCD4C9"), velum_line="#B8AD9D", lip=("#F8D5E1", "#EDB2C6"), lip_line="#C2185B",
                tooth_line="#A9B0B5", turb="#E5DFD6", turb_line="#CAC0B1", epi="#E5DFD6", epi_line="#B8AD9D",
                fold="#CFC6B8", frame="#D5CDBF", root="#DED7CB", pulp="#ECE8E2"),
}


def window_rect():
    (x0, y0), (x1, y1) = P(WINDOW[0], WINDOW[1]), P(WINDOW[2], WINDOW[3])
    return x0, y0, x1 - x0, y1 - y0


def silhouette(lips="open", r=10):
    """The window with the lips standing out of its left side, as one closed path."""
    x0, y0, w, h = window_rect()
    x1, y1 = x0 + w, y0 + h
    up, lo = LIPS[lips]
    (ua, ub), (la, lb) = LIP_FRONT[lips]
    top = P(*up[ua])
    bot = P(*lo[lb])
    d = (f"M{x0 + r},{y0} H{x1 - r} A{r},{r} 0 0 1 {x1},{y0 + r} V{y1 - r} A{r},{r} 0 0 1 {x1 - r},{y1} "
         f"H{x0 + r} A{r},{r} 0 0 1 {x0},{y1 - r} V{bot[1]} ")
    # lower lip front, bottom to top, then the upper lip front, bottom to top
    lo_front = list(reversed(pts(lo[la:lb + 1])))
    up_front = list(reversed(pts(up[ua:ub + 1])))
    seq = lo_front + up_front
    d += smooth(seq, closed=False, k=.9).replace("M", "L", 1)
    d += f" L{x0},{top[1]} V{y0 + r} A{r},{r} 0 0 1 {x0 + r},{y0} Z"
    return d


def frame_path(lips="open", r=10):
    """The window outline without the stretch the lips cover."""
    x0, y0, w, h = window_rect()
    x1, y1 = x0 + w, y0 + h
    up, lo = LIPS[lips]
    (ua, ub), (la, lb) = LIP_FRONT[lips]
    top, bot = P(*up[ua]), P(*lo[lb])
    return (f"M{x0},{top[1]} V{y0 + r} A{r},{r} 0 0 1 {x0 + r},{y0} H{x1 - r} A{r},{r} 0 0 1 {x1},{y0 + r} "
            f"V{y1 - r} A{r},{r} 0 0 1 {x1 - r},{y1} H{x0 + r} A{r},{r} 0 0 1 {x0},{y1 - r} V{bot[1]}")


EPI_FOR = {"ta_heavy": "back", "sad": "back", "zha": "back", "dad": "back", "pharyngeal": "deep"}


def section(idp, look="natural", tongue="rest", velum="up", lips="open", under="", over="", frame=True,
            tongue_style=None, folds="rest", epi=None):
    """The section as an SVG group in the 360 x 400 drawing space.

    idp    a prefix that keeps this drawing's gradient and clip ids unique in the book's one HTML file
    under  SVG drawn on the air, below the anatomy (region tints, airflow)
    over   SVG drawn above everything (marks, contact glows)"""
    L = LOOK[look]
    x0, y0, w, h = window_rect()
    tng = cm(TONGUE[tongue])
    vel = cm(VELUM[velum])
    defs = (
        f'<linearGradient id="{idp}-tis" gradientUnits="userSpaceOnUse" x1="0" y1="{y0}" x2="0" y2="{y0 + h}">'
        f'<stop offset="0" stop-color="{L["tissue"][0]}"/><stop offset="1" stop-color="{L["tissue"][1]}"/></linearGradient>'
        f'<linearGradient id="{idp}-tng" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{L["tongue"][0]}"/>'
        f'<stop offset=".5" stop-color="{L["tongue"][1]}"/><stop offset=".97" stop-color="{L["tissue"][1]}"/></linearGradient>'
        f'<linearGradient id="{idp}-vel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{L["velum"][0]}"/>'
        f'<stop offset="1" stop-color="{L["velum"][1]}"/></linearGradient>'
        f'<linearGradient id="{idp}-lip" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{L["lip"][0]}"/>'
        f'<stop offset="1" stop-color="{L["lip"][1]}"/></linearGradient>'
        f'<linearGradient id="{idp}-tth" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF"/>'
        f'<stop offset="1" stop-color="#E6ECEF"/></linearGradient>'
        f'<clipPath id="{idp}-win"><path d="{silhouette(lips)}"/></clipPath>'
        f'<clipPath id="{idp}-tcl"><path d="{tng}"/></clipPath>'
        f'<clipPath id="{idp}-vcl"><path d="{vel}"/></clipPath>'
    )
    g = [f"<defs>{defs}</defs>", f'<g clip-path="url(#{idp}-win)">']
    g.append(f'<path d="{silhouette(lips)}" fill="url(#{idp}-tis)"/>')
    g.append(f'<path d="{cm(AIR)}" fill="{L["air"]}"/>')
    g.append(under)
    for t in TURBINATES:
        g.append(f'<path d="{cm(t)}" fill="{L["turb"]}" stroke="{L["turb_line"]}" stroke-width=".8"/>')
    g.append(f'<path d="{cm(WALL, closed=False)}" fill="none" stroke="{L["wall"]}" stroke-width="2.4" stroke-linecap="round"/>')
    for part in (LARYNX_BACK, LARYNX_FRONT):
        g.append(f'<path d="{cm(part, closed=False)}" fill="none" stroke="{L["wall"]}" stroke-width="2" stroke-linecap="round"/>')
    g.append(f'<path d="{cm(FOOD_PIPE, closed=False)}" fill="none" stroke="{L["wall"]}" stroke-width="1.1" stroke-dasharray="3 2.4"/>')
    # tongue (drawn under the palate, so a closure hides its outline)
    t_fill = tongue_style or f"url(#{idp}-tng)"
    g.append(f'<path d="{tng}" fill="{t_fill}"/>')
    g.append(f'<g clip-path="url(#{idp}-tcl)"><path d="{tng}" transform="translate(2.2,4.4)" fill="none" stroke="#FFFFFF" '
             f'stroke-opacity=".4" stroke-width="5.5"/></g>')
    tp = TONGUE[tongue]
    free_end = next(i for i, q in enumerate(tp) if q == (5.8, 3.3))
    g.append(f'<path d="{arc(tp, len(tp) - 1, free_end)}" fill="none" stroke="{L["tongue_line"]}" stroke-width="1.3" stroke-linecap="round"/>')
    g.append(f'<path d="{cm(EPI_POSES[epi or EPI_FOR.get(tongue, "rest")])}" fill="{L["epi"]}" stroke="{L["epi_line"]}" stroke-width="1"/>')
    for f in FOLD_POSES[folds]:
        g.append(f'<path d="M{" L".join(f"{a},{b}" for a, b in pts(f))} Z" fill="{L["fold"]}" stroke="{L["epi_line"]}" stroke-width=".7"/>')
    # hard palate with the front of the upper jaw, its bone, and the lining of the roof of the mouth
    g.append(f'<path d="{cm(PALATE_BLOCK, k=.6)}" fill="{L["palate"]}"/>')
    g.append(f'<path d="{cm(PALATE_BONE, k=.8)}" fill="{L["bone"]}" stroke="{L["bone_line"]}" stroke-width=".9"/>')
    g.append(f'<path d="{cm(PALATE_ORAL, closed=False)}" fill="none" stroke="{L["mucosa"]}" stroke-width="2.6" stroke-linecap="round"/>')
    g.append(f'<path d="{cm(NASAL_FLOOR, closed=False)}" fill="none" stroke="{L["wall"]}" stroke-width="1.6"/>')
    # soft palate
    g.append(f'<path d="{vel}" fill="url(#{idp}-vel)"/>')
    g.append(f'<g clip-path="url(#{idp}-vcl)"><path d="{vel}" transform="translate(1.5,3)" fill="none" stroke="#FFFFFF" '
             f'stroke-opacity=".35" stroke-width="4"/></g>')
    g.append(f'<path d="{vel}" fill="none" stroke="{L["velum_line"]}" stroke-width="1.1"/>')
    # teeth
    for crown, pulp in ((UPPER_INCISOR, UPPER_PULP), (LOWER_INCISOR, LOWER_PULP)):
        g.append(f'<path d="{cm(crown)}" fill="url(#{idp}-tth)" stroke="{L["tooth_line"]}" stroke-width="1" stroke-linejoin="round"/>')
        g.append(f'<path d="{cm(pulp, closed=False)}" fill="{L["pulp"]}" stroke="none"/>')
    g.append("</g>")
    if frame:
        g.append(f'<path d="{frame_path(lips)}" fill="none" stroke="{L["frame"]}" stroke-width="1"/>')
    up, lo = LIPS[lips]
    for lip, ver, (a, b) in zip((up, lo), VERMILION[lips], LIP_STROKE[lips]):
        g.append(f'<path d="{cm(lip, k=.9)}" fill="{f"url(#{idp}-lip)" if look == "map" else f"url(#{idp}-tis)"}"/>')
        g.append(f'<path d="{cm(ver, k=.9)}" fill="url(#{idp}-lip)"/>')
        g.append(f'<path d="{arc(lip, a, b, k=.9)}" fill="none" stroke="{L["lip_line"]}" stroke-width="1.1" stroke-linecap="round"/>')
    g.append(over)
    return "".join(g)


def standalone(idp="t", look="natural", **kw):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 -4 368 408">{section(idp, look, **kw)}</svg>'
