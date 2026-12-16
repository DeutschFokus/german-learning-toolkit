#!/usr/bin/env python3
"""Figures of Lessons 2.5-2.6, drawn on the master section in anatomy.py.

  ghunnah   nūn and mīm with the soft palate lowered: the voice passes through the nose (2.5)
  pair-*    eight of the nine letter pairs of Lesson 2.6; qāf and kāf is drawn in figures_makharij.py

What the panels show, the same way in every pair:
  a numbered badge     the point of articulation, numbered as on the map of Lesson 2.1
  brown and blue       a heavy and a light letter, the colours of the marked text throughout the book
  a dashed tongue      the tongue of the light partner, where raising the body (iṭbāq) is the difference
  a dashed arrow       breath without voice; a wavy arrow: voice
  the vocal folds      drawn apart for breath, together for voice and for the catch of hamzah

The descriptions under the panels are the verified texts of the earlier pair figures; the ṭāʾ text
was reworded in the proofread (QA report 5.2a) to say that the palate closes over the raised tongue.
Called from figures.main(). Arabic is set from Unicode text in Amiri; nothing is drawn as artwork.
"""
from __future__ import annotations

import math
import unicodedata
from functools import lru_cache
from pathlib import Path

from fontTools.ttLib import TTFont

import anatomy as A
from figures import C, INK, MUTED, PETROL, SANS, SERIF, artext, esc, save, svg, text
from figures_makharij import REG, View, badge, cm_crop, glow_defs, glow_tone, head, italic, leader, ring, wrap_words

HEAVY, LIGHT = C["heavy"], C["light"]   # the book's colours for heavy and light letters, as in the marked text
QUALITY = {"Ṭāʾ": HEAVY, "Ṣād": HEAVY, "Ḍād": HEAVY, "Ẓāʾ": HEAVY, "Khāʾ": HEAVY, "Ghayn": HEAVY,
           "Tāʾ": LIGHT, "Sīn": LIGHT, "Zāy": LIGHT, "Dhāl": LIGHT, "Thāʾ": LIGHT, "Hāʾ": LIGHT, "Ḥāʾ": LIGHT,
           "Hamzah": LIGHT, "ʿAyn": LIGHT}
GHOST = "#5C656E"
ON_TONGUE = "#8E4F41"              # labels set on the tongue
FOLD_HI = "#7E4A3E"                # vocal folds when they are the point


# ------------------------------------------------------------------ drawing helpers
def ghost_tongue(pose):
    """The free outline of another tongue pose, dashed."""
    tp = A.TONGUE[pose]
    end = tp.index((5.8, 3.3))
    return (f'<path d="{A.arc(tp, len(tp) - 1, end)}" fill="none" stroke="{GHOST}" stroke-width="1.1" '
            f'stroke-dasharray="3 2.4" stroke-opacity=".8"/>')


def catmull(q, n=10):
    """Points along the Catmull-Rom curve through q (the curve A.smooth draws)."""
    out = []
    for i in range(len(q) - 1):
        p0, p1, p2, p3 = q[max(i - 1, 0)], q[i], q[i + 1], q[min(i + 2, len(q) - 1)]
        for s in range(n):
            t = s / n
            out.append(tuple(.5 * (2 * b + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t * t
                                   + (-a + 3 * b - 3 * c + d) * t ** 3) for a, b, c, d in zip(p0, p1, p2, p3)))
    return out + [q[-1]]


def airflow(v, cmpts, col, voiced, w=1.3, amp=2.1, wave=8.5):
    """Breath (dashed) or voice (a wave) along centimetre points, with an arrowhead at the last point."""
    q = [v(x, y) for x, y in cmpts]
    (x1, y1), (x2, y2) = q[-2], q[-1]
    tip = head(x2, y2, math.atan2(y2 - y1, x2 - x1), col, 7)
    if not voiced:
        return (f'<path d="{A.smooth(q, closed=False)}" fill="none" stroke="{col}" stroke-width="{w}" '
                f'stroke-dasharray="4 3" stroke-linecap="round"/>' + tip)
    pts_, run, out = catmull(q), 0.0, []
    total = sum(math.dist(a, b) for a, b in zip(pts_, pts_[1:]))
    for (xa, ya), (xb, yb) in zip(pts_, pts_[1:]):
        seg = math.dist((xa, ya), (xb, yb))
        if not seg:
            continue
        nx, ny = -(yb - ya) / seg, (xb - xa) / seg
        steps = max(1, int(seg / .8))
        for k in range(steps):
            t = k / steps
            s = run + seg * t
            fade = min(1.0, (total - s) / 9.0, s / 6.0)        # flat at both ends, so the head sits cleanly
            off = amp * fade * math.sin(2 * math.pi * s / wave)
            out.append((xa + (xb - xa) * t + nx * off, ya + (yb - ya) * t + ny * off))
        run += seg
    out.append(q[-1])
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in out)
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"/>' + tip


def name_tag(x, y, name, tag, size=15):
    """The name and a quiet tag as one line of text, so the tag follows the name at its real width."""
    return (f'<text x="{x}" y="{y}" font-family="{SERIF}" font-size="{size}" font-weight="650" fill="{PETROL}">{esc(name)}'
            f'<tspan dx="5" font-family="{SANS}" font-size="11.5" font-weight="400" fill="{MUTED}">{esc(tag)}</tspan></text>')


@lru_cache(maxsize=None)
def _amiri():
    font = TTFont(str(Path(__file__).resolve().parents[1] / "fonts" / "Amiri-Regular.ttf"))
    return font.getBestCmap(), font["hmtx"].metrics, font["head"].unitsPerEm


def ar_width(s, size):
    """The advance of Arabic letters set in Amiri, marks excluded: wide letters push the name along."""
    cmap, hmtx, upm = _amiri()
    return sum(hmtx[cmap[ord(c)]][0] for c in s if ord(c) in cmap and not unicodedata.combining(c)) * size / upm


def title(x, letter, name, tag, col, y=24, size=30):
    return (artext(x + 2, y + 4, letter, size, col, "start")
            + name_tag(x + 2 + ar_width(letter, size) + 9, y, name, tag))


def describe(x, y0, desc, width, size=11.6, lh=15.5):
    lines = wrap_words(desc, width, size)
    body = "".join(text(x, y0 + j * lh, l, size, INK if j == 0 else MUTED, "start", 600 if j == 0 else 400)
                   for j, l in enumerate(lines))
    return body, y0 + lh * (len(lines) - 1)


def legend(x_right, y, label):
    """A dashed sample and its label, set flush right."""
    w = len(label) * 11 * .5
    return (f'<path d="M{x_right - w - 30:.1f},{y - 4} h22" stroke="{GHOST}" stroke-width="1.1" stroke-dasharray="3 2.4"/>'
            + text(x_right, y, label, 11, MUTED, "end"))


def wave_sample(x, y, col, length=26):
    """A short wave, the key for voice."""
    d = "M" + " L".join(f"{x + t:.1f},{y + 2.1 * math.sin(2 * math.pi * t / 8.5):.1f}" for t in range(0, length + 1))
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="1.3"/>' 


def folds(pose, col):
    """The vocal folds of a pose, drawn again in a colour when they are the point."""
    return "".join(f'<path d="M{" L".join(f"{a},{b}" for a, b in A.pts(f))} Z" fill="{col}" fill-opacity=".9"/>'
                   for f in A.FOLD_POSES[pose])


# ------------------------------------------------------------------ 2.6 the tongue pairs
TONGUE_CROP = cm_crop(-0.9, -2.4, 4.4, 1.05)    # the front of the mouth, close enough to read the tip


def tongue_pair(name, alt, left, right):
    """Two panels: the first letter of the pair on the right, as Arabic reads.

    Each side: letter, name, n (point), col, pose, at (cm of the badge) and desc; optionally ghost (a pose),
    ghost_label, low (label the low body), raised (label the raised body), side (ḍād: ring and note)."""
    fid = name.replace("pair-", "p").replace("-", "")
    pw, gap, ty0 = 245, 30, 46   # room under the title for the tails of the letters
    body = [f"<defs>{glow_defs(fid, sorted({glow_tone(left['col']), glow_tone(right['col'])}))}</defs>"]
    bottom = 0
    for i, p in enumerate((left, right)):
        v = View(TONGUE_CROP, i * (pw + gap), ty0, pw)
        over = ghost_tongue(p["ghost"]) if p.get("ghost") else ""
        gx, gy = A.P(*p["at"])
        over += f'<circle cx="{gx}" cy="{gy}" r="15" fill="url(#{fid}-gl-{glow_tone(p["col"]).strip("#")})"/>'
        body.append(v.wrap(A.section(f"{fid}{i}", "natural", tongue=p["pose"], over=over), f"{fid}-c{i}", r=8))
        if p.get("raised"):
            x, y = v(2.95, -0.62)
            body.append(italic(x, y, "body raised (iṭbāq)", 10.5, ON_TONGUE, "middle"))
        if p.get("low"):
            x, y = v(2.95, -0.62)
            body.append(italic(x, y, "body low and flat", 10.5, ON_TONGUE, "middle"))
        if p.get("side"):
            rx, ry = v(3.3, -1.62)
            body.append(ring(rx, ry, p["col"], 9) + text(rx, ry + 3.3, str(p["n"]), 8.8, p["col"], "middle", 700))
            x, y = v(3.05, -0.92)
            body.append(italic(x, y, "sides press", 10.5, ON_TONGUE, "middle")
                        + italic(x, y + 13, "the upper molars", 10.5, ON_TONGUE, "middle"))
        else:
            mx, my = v(*p["at"])                        # the contact point itself stays visible:
            bx, by = mx + 26, my + 24                    # the badge sits below and behind it, on a leader
            body.append(f'<circle cx="{mx}" cy="{my}" r="2.2" fill="{p["col"]}"/>'
                        + leader([(mx + 2, my + 2), (bx - 5, by - 5)], p["col"], .9, 1)
                        + badge(bx, by, str(p["n"]), p["col"], 7.4))
        body.append(title(v.bx, p["letter"], p["name"], f"· point {p['n']}", p["col"]))
        txt, last = describe(v.bx, ty0 + v.bh + 20, p["desc"], pw - 4)
        body.append(txt)
        bottom = max(bottom, last + 8)
        if p.get("ghost_label"):
            body.append(legend(2 * pw + gap, 24, p["ghost_label"]))
    save(name, svg(2 * pw + gap, round(bottom), "".join(body), alt))


# ------------------------------------------------------------------ 2.6 the throat pairs
THROAT_LOW = cm_crop(4.4, 1.35, 8.16, 6.05)     # the middle and the deepest throat
THROAT_HIGH = cm_crop(4.4, -2.6, 8.16, 2.1)     # the nearest throat, under the uvula
LEVEL = {2: (6.11, 5.5), 3: (7.06, 2.2), 4: (6.86, -0.3)}          # centre of each depth (cm), as in Lesson 2.2
BADGE_AT = {2: (7.05, 5.5), 3: (7.78, 2.2), 4: (7.9, -0.3)}       # the badge, in the tissue behind the airway
WALL_AT = {2: 6.62, 3: 7.42, 4: 7.64}                              # the back of the airway at each depth (cm)
FLOW_LOW = [(6.11, 6.03), (6.11, 5.5), (6.28, 4.85), (6.6, 4.15), (6.85, 3.3), (7.06, 2.2), (7.08, 1.5)]
FLOW_HIGH = [(7.16, 2.08), (7.15, 1.0), (7.08, 0.2), (6.9, -0.32), (6.66, -0.9), (6.2, -1.36), (5.6, -1.6),
             (4.95, -1.72), (4.5, -1.77)]


def squeeze(v, y, col):
    """The middle of the throat narrowing at depth y (cm): two heads pointing in from the walls."""
    (fx, fy), (bx, by) = v(6.84, y), v(7.34, y)
    return head(fx + 7, fy, 0, col, 7) + head(bx - 7, by, math.pi, col, 7)


def throat_pair(name, alt, left, right):
    """Each side: letter, name, n (depth), col, desc, crop, folds ('open', 'closed'), flow ('breath', 'voice',
    'stop'), squeeze (bool), tongue (pose), and notes [(x cm, y cm, text, anchor)]."""
    fid = name.replace("pair-", "p").replace("-", "")
    pw, gap, ty0 = 177, 30, 46
    body = [f"<defs>{glow_defs(fid, sorted({glow_tone(left['col']), glow_tone(right['col'])}))}</defs>"]
    bottom = 0
    for i, p in enumerate((left, right)):
        v = View(p["crop"], i * (pw + gap), ty0, pw)
        col, n = p["col"], p["n"]
        cx, cy = A.P(*LEVEL[n])
        under = (f"<defs><clipPath id=\"{fid}-air{i}\"><path d=\"{A.cm(A.AIR)}\"/></clipPath></defs>"
                 f'<g clip-path="url(#{fid}-air{i})">'
                 f'<ellipse cx="{cx}" cy="{cy}" rx="34" ry="26" fill="url(#{fid}-gl-{glow_tone(col).strip("#")})"/></g>')
        over = ""
        if n == 2:
            over += folds(p["folds"], FOLD_HI)
        body.append(v.wrap(A.section(f"{fid}{i}", "natural", tongue=p.get("tongue", "rest"), folds=p["folds"],
                                     under=under, over=over), f"{fid}-c{i}", r=8))
        # the air: breath, voice, or held below closed folds
        if p["flow"] == "stop":
            x, y0 = v(6.11, 6.03)
            _, y1 = v(6.11, 5.68)
            body.append(f'<path d="M{x},{y0} V{y1 + 1.5}" stroke="{col}" stroke-width="1.3" stroke-dasharray="4 3"/>'
                        f'<path d="M{x - 7},{y1} h14" stroke="{col}" stroke-width="2.4" stroke-linecap="round"/>')
        else:
            pts_ = FLOW_LOW if p["crop"] == THROAT_LOW else FLOW_HIGH
            body.append(airflow(v, pts_, col, p["flow"] == "voice"))
        if p.get("squeeze"):
            body.append(squeeze(v, LEVEL[n][1], col))
        # the depth, numbered as in Lesson 2.2
        wx, wy = v(WALL_AT[n], LEVEL[n][1])
        bx, by = v(*BADGE_AT[n])
        body.append(leader([(bx - 7.5, by), (wx + 1, wy)], col, .9, .9) + badge(bx, by, str(n), col, 7.4))
        for (x, y, s, anchor) in p.get("notes", ()):
            tx, ty = v(x, y)
            body.append(italic(tx, ty, s, 10.5, MUTED, anchor))
        body.append(title(v.bx, p["letter"], p["name"], f"· point {n}", col))
        txt, last = describe(v.bx, ty0 + v.bh + 20, p["desc"], pw - 2, 11.2, 15)
        body.append(txt)
        bottom = max(bottom, last + 8)
    save(name, svg(2 * pw + gap, round(bottom), "".join(body), alt))


def fig_pairs():
    tongue_pair(
        "pair-ta-taa", "Ṭāʾ and tāʾ: the same tip contact; for ṭāʾ the body of the tongue is raised",
        {"letter": "ت", "name": "Tāʾ", "n": 12, "col": QUALITY["Tāʾ"], "pose": "ta", "at": (0.82, -0.9), "low": True,
         "desc": "Tip at the roots of the upper incisors. Tongue body low and flat: light. A little breath follows the release."},
        {"letter": "ط", "name": "Ṭāʾ", "n": 12, "col": QUALITY["Ṭāʾ"], "pose": "ta_heavy", "at": (0.82, -0.9), "raised": True,
         "ghost": "ta", "ghost_label": "tongue of tāʾ",
         "desc": "Same tip contact as tāʾ, but the middle and back of the tongue rise and the palate closes over them (iṭbāq): the heaviest letter."})
    tongue_pair(
        "pair-sad-sin", "Ṣād and sīn: the same tip and whistle; for ṣād the body of the tongue is raised",
        {"letter": "س", "name": "Sīn", "n": 13, "col": QUALITY["Sīn"], "pose": "sin", "at": (0.62, 0.06), "low": True,
         "desc": "Tip close to the lower incisors; air whistles through a narrow channel. Tongue body flat: light, breathy hiss."},
        {"letter": "ص", "name": "Ṣād", "n": 13, "col": QUALITY["Ṣād"], "pose": "sad", "at": (0.62, 0.06), "raised": True,
         "ghost": "sin", "ghost_label": "tongue of sīn",
         "desc": "Same tip and whistle as sīn, but the tongue body rises like a spoon toward the palate: deep, full ṣafīr."})
    tongue_pair(
        "pair-dad-zha", "Ḍād and ẓāʾ: the sides of the tongue at the upper molars, or the tip at the upper incisors",
        {"letter": "ظ", "name": "Ẓāʾ", "n": 14, "col": QUALITY["Ẓāʾ"], "pose": "zha", "at": (0.2, 0.02),
         "desc": "Tip at the edges of the upper incisors (as dhāl) with the tongue body raised: heavy, continuous friction."},
        {"letter": "ض", "name": "Ḍād", "n": 8, "col": QUALITY["Ḍād"], "pose": "dad", "at": (3.3, -1.66), "side": True,
         "desc": "Side(s) of the tongue press the upper molars (see tongue map); tip stays behind the teeth. Heavy, with istiṭālah."})
    tongue_pair(
        "pair-dhal-zay", "Dhāl and zāy: the tip at the upper incisors, or close to the lower incisors",
        {"letter": "ز", "name": "Zāy", "n": 13, "col": QUALITY["Zāy"], "pose": "sin", "at": (0.62, 0.06),
         "desc": "Tip near the lower incisors (as sīn), voiced: a buzzing whistle (ṣafīr). The tip stays behind the teeth."},
        {"letter": "ذ", "name": "Dhāl", "n": 14, "col": QUALITY["Dhāl"], "pose": "tha", "at": (0.2, 0.02),
         "desc": "Tip touches the edges of the upper incisors, slightly visible. Voiced, soft friction, no whistle."})
    tongue_pair(
        "pair-tha-sin", "Thāʾ and sīn: the tip at the upper incisors, or behind the lower incisors",
        {"letter": "س", "name": "Sīn", "n": 13, "col": QUALITY["Sīn"], "pose": "sin", "at": (0.62, 0.06),
         "desc": "Tip behind the lower incisors; air is focused into a sharp whistle. Teeth close together."},
        {"letter": "ث", "name": "Thāʾ", "n": 14, "col": QUALITY["Thāʾ"], "pose": "tha", "at": (0.2, 0.02),
         "desc": "Tip at the edges of the upper incisors; soft breathy friction across the tip, never a whistle."})
    throat_pair(
        "pair-ha-haa", "Ḥāʾ and hāʾ: the middle of the throat narrowed, or the deepest point open",
        {"letter": "ه", "name": "Hāʾ", "n": 2, "col": QUALITY["Hāʾ"], "crop": THROAT_LOW, "folds": "open", "flow": "breath",
         "notes": [(4.55, 5.0, "breath", "start"), (4.55, 5.3, "through open", "start"), (4.55, 5.6, "folds", "start")],
         "desc": "Deepest throat. Breath passes freely through open vocal folds; soft and airy, no squeezing."},
        {"letter": "ح", "name": "Ḥāʾ", "n": 3, "col": QUALITY["Ḥāʾ"], "crop": THROAT_LOW, "folds": "open", "flow": "breath",
         "squeeze": True, "notes": [(4.55, 5.0, "breath", "start")],
         "desc": "Middle throat narrows; strong smooth friction, still voiceless. Never scratchy like khāʾ."})
    throat_pair(
        "pair-ayn-hamzah", "ʿAyn and hamzah: the middle of the throat squeezed with voice, or the folds closed",
        {"letter": "ء", "name": "Hamzah", "n": 2, "col": QUALITY["Hamzah"], "crop": THROAT_LOW, "folds": "closed", "flow": "stop",
         "notes": [(4.55, 5.0, "folds closed,", "start"), (4.55, 5.3, "then released", "start")],
         "desc": "Vocal folds close fully, then release cleanly: a crisp catch (shiddah). Nothing is squeezed above it."},
        {"letter": "ع", "name": "ʿAyn", "n": 3, "col": QUALITY["ʿAyn"], "crop": THROAT_LOW, "folds": "closed", "flow": "voice",
         "squeeze": True, "notes": [(4.55, 5.0, "voice", "start")],
         "desc": "Middle throat squeezes while the voice continues (tawassuṭ): a tight, voiced sound, not a plain vowel."})
    throat_pair(
        "pair-kha-ghayn", "Khāʾ and ghayn: the same place under the uvula, without voice or with it",
        {"letter": "غ", "name": "Ghayn", "n": 4, "col": QUALITY["Ghayn"], "crop": THROAT_HIGH, "tongue": "kha", "folds": "closed",
         "flow": "voice", "notes": [(4.55, 1.85, "voice", "start")],
         "desc": "Same place as khāʾ, near the uvula, with voice: a smooth gargled sound. Back of tongue raised: heavy."},
        {"letter": "خ", "name": "Khāʾ", "n": 4, "col": QUALITY["Khāʾ"], "crop": THROAT_HIGH, "tongue": "kha", "folds": "open",
         "flow": "breath", "notes": [(4.55, 1.85, "breath", "start")],
         "desc": "Nearest part of the throat; voiceless rasping friction (hams). Back of tongue raised: heavy."})


# ------------------------------------------------------------------ 2.5 ghunnah
GHUNNAH_CROP = cm_crop(-1.5, -4.65, 7.95, 1.6)
NASAL_FLOW = [(7.0, 1.55), (7.05, 0.9), (7.2, 0.2), (7.32, -0.6), (7.33, -1.5), (7.1, -2.4), (6.45, -3.2), (5.4, -3.62),
              (4.0, -3.63), (2.5, -3.63), (1.0, -3.6), (-0.3, -3.55), (-1.4, -3.5)]


def nasal_panels(name, alt, panels, key, crop=GHUNNAH_CROP, flow_pts=NASAL_FLOW, whole=True, pw=330, gap=40,
                 narrow=False):
    """Two sections with the soft palate lowered and the voice leaving through the nose.

    Each panel: letter, name, tag, tongue pose, lips, badges [(n, colour, cm)], rings [(colour, cm, label)].
    key: the second item of the key line, as (sample, label). whole: the crop shows the soft palate, so it is
    labelled and its raised position is dashed. narrow: set for a column (no Arabic letter in the titles, the
    key on two lines)."""
    fid = {"ghunnah": "gh", "ikhfa": "ik", "ghunnah-col": "gc"}[name]
    ty0 = 32 if narrow else 44
    teal = REG["khayshum"]
    body = [f"<defs>{glow_defs(fid, [teal, REG['lisan'], REG['shafatan']])}</defs>"]
    raised = (f'<path d="{A.cm(A.VELUM["up"])}" fill="none" stroke="{GHOST}" stroke-width="1.1" '
              f'stroke-dasharray="3 2.4" stroke-opacity=".8"/>') if whole else ""
    H = 0
    for i, (letter, pname, tag, pose, lips, badges, rings) in enumerate(panels):
        v = View(crop, i * (pw + gap), ty0, pw)
        nx, ny = A.P(2.2, -3.62)
        under = (f"<defs><clipPath id=\"{fid}-air{i}\"><path d=\"{A.cm(A.AIR)}\"/></clipPath></defs>"
                 f'<g clip-path="url(#{fid}-air{i})"><ellipse cx="{nx}" cy="{ny}" rx="{3.6 * A.S:.0f}" ry="{.75 * A.S:.0f}" '
                 f'fill="url(#{fid}-gl-{teal.strip("#")})"/></g>')
        over = raised + "".join(f'<circle cx="{A.P(*at)[0]}" cy="{A.P(*at)[1]}" r="15" fill="url(#{fid}-gl-{col.strip("#")})"/>'
                                for (_, col, at) in badges)
        body.append(v.wrap(A.section(f"{fid}{i}", "natural", tongue=pose, velum="down", lips=lips, under=under,
                                     over=over), f"{fid}-c{i}", r=9))
        body.append(airflow(v, flow_pts, teal, True))
        for (n, col, at) in badges:
            mx, my = v(*at)
            body.append(badge(mx, my, str(n), col, 7.6))
        for (col, at, label) in rings:
            rx, ry = v(*at)
            body.append(ring(rx, ry, col, 8.5))
            if label:
                lx, ly = v(1.35, -0.42) if narrow else v(1.9, -0.55)
                body.append(italic(lx, ly, label[0], 10.5, ON_TONGUE, "start") + italic(lx, ly + 13, label[1], 10.5, ON_TONGUE, "start")
                            + leader([(lx - 3, ly - 4), (rx + 7, ry + 4)], ON_TONGUE, .7, .8))
        kx, ky = v(0.5, -4.08)
        body.append(badge(kx, ky, "17", teal, 7.6))
        if whole:
            sx, sy = v(5.55, 0.42)
            tx, ty = v(6.6, -0.32)
            body.append(italic(sx, sy, "soft palate", 10.5, ON_TONGUE, "end") + italic(sx, sy + 13, "lowered", 10.5, ON_TONGUE, "end")
                        + leader([(sx + 3, sy - 4), (tx - 2, ty + 2)], ON_TONGUE, .7, .8))
        body.append(name_tag(v.bx + 1, 22, pname, tag) if narrow else title(v.bx, letter, pname, tag, PETROL, size=28))
        H = ty0 + v.bh
    # the key, under the panels
    y = H + 18
    body.append(wave_sample(2, y - 4, teal) + text(34, y, "voice, out through the nose", 11, MUTED))
    if key:
        kx, y2 = (2, y + 17) if narrow else (232, y)
        body.append(key[0](kx, y2 - 4) + text(kx + 30, y2, key[1], 11, MUTED))
    else:
        y2 = y
    save(name, svg(2 * pw + gap, round(y2 + 6), "".join(body), alt))


def _dashed_sample(x, y):
    return f'<path d="M{x},{y} h22" stroke="{GHOST}" stroke-width="1.1" stroke-dasharray="3 2.4"/>'


def _ring_sample(x, y):
    return ring(x + 11, y, REG["lisan"], 6.5)


def fig_ghunnah():
    nasal_panels(
        "ghunnah", "Ghunnah: nūn and mīm with the soft palate lowered",
        (("نّ", "Nūn", "· tip at the gum", "nun", "open", [(10, REG["lisan"], (1.0, -1.08))], []),
         ("مّ", "Mīm", "· lips closed", "rest", "closed", [(16, REG["shafatan"], (-0.95, 0.255))], [])),
        (_dashed_sample, "soft palate raised, as for other letters"))


def fig_ghunnah_col():
    """The ghunnah figure sized for a column (Lesson 4.7): front of the mouth and the nose, as in fig_ikhfa."""
    nasal_panels(
        "ghunnah-col", "Ghunnah: nūn and mīm, the voice leaving through the nose",
        (("نّ", "Nūn", "· tip at the gum", "nun", "open", [(10, REG["lisan"], (1.0, -1.08))], []),
         ("مّ", "Mīm", "· lips closed", "rest", "closed", [(16, REG["shafatan"], (-0.95, 0.255))], [])),
        None, crop=IKHFA_CROP, flow_pts=IKHFA_FLOW, whole=False, pw=155, gap=20, narrow=True)


IKHFA_CROP = cm_crop(-1.25, -4.5, 3.35, 0.6)        # the front of the mouth and the nose, close enough to see the tip
IKHFA_FLOW = [(3.3, -3.63), (2.5, -3.63), (1.0, -3.6), (-0.3, -3.55), (-1.12, -3.5)]


def fig_ikhfa():
    """Iẓhār and ikhfāʾ side by side: the voice leaves through the nose in both, but in ikhfāʾ the tip never
    meets the gum. Cropped to the front of the head, as the figure sits in a column."""
    nasal_panels(
        "ikhfa", "Iẓhār and ikhfāʾ: the tip on the gum, or held off it while the ghunnah sounds",
        (("نْ", "Iẓhār", "· tip on the gum", "nun", "open", [(10, REG["lisan"], (1.0, -1.08))], []),
         ("نْ", "Ikhfāʾ", "· tip off the gum", "nun_ikhfa", "open", [],
          [(REG["lisan"], (1.0, -1.08), ("no contact", "at the gum"))])),
        (_ring_sample, "where the tip would touch the gum"), crop=IKHFA_CROP, flow_pts=IKHFA_FLOW, whole=False,
        pw=155, gap=20, narrow=True)
