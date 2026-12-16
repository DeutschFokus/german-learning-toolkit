#!/usr/bin/env python3
"""Build the Tajwid Master Handbook.

  python3 scripts/build.py              # all books
  python3 scripts/build.py student      # one book (student | teacher | quickref)

Steps: static font instances (fonts.py) -> SVG figures (figures.py) -> Jinja templates
-> HTML and Qur'an log (build/<book>.html, build/<book>.qlog.json) -> Chromium PDF with
page numbers, cross-references and bookmarks (render.js -> dist/, build/<book>.layout.json)
-> bookmark titles and viewer settings (outline.py).

Then run scripts/validate.py for the publication checks (build/validation-report.md).
"""
from __future__ import annotations

import html
import json
import re
import subprocess
import sys
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from markupsafe import Markup

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import outline  # noqa: E402
import quran  # noqa: E402

BOOKS = {
    "student": ("Tajwid-Master-Handbook-Student-Edition", "Tajwīd Master Handbook · Student Edition"),
    "teacher": ("Tajwid-Master-Handbook-Teacher-Edition", "Tajwīd Master Handbook · Teacher Edition"),
    "quickref": ("Tajwid-Quick-Reference-Guide", "Tajwīd Quick Reference Guide"),
}

LABELS = {
    "izhar": "Iẓhār", "idgham_g": "Idghām + ghunnah", "idgham_ng": "Idghām, no ghunnah", "iqlab": "Iqlāb",
    "ikhfa": "Ikhfāʾ", "izhar_mutlaq": "Clear nūn (one word)", "tanwin_wasl": "Tanwīn + kasrah",
    "izhar_shafawi": "Iẓhār shafawī", "ikhfa_shafawi": "Ikhfāʾ shafawī", "idgham_shafawi": "Idghām shafawī",
    "ghunnah": "Ghunnah", "qalqalah_sughra": "Qalqalah", "qalqalah_kubra": "Qalqalah (stop)",
    "madd_tabii": "Madd 2", "madd_muttasil": "Muttaṣil 4/5", "madd_munfasil": "Munfaṣil 4/5",
    "madd_lazim": "Lāzim 6", "madd_arid": "ʿĀriḍ 2/4/6", "madd_lin": "Līn 2/4/6", "madd_badal": "Badal 2",
    "madd_iwad": "ʿIwaḍ 2", "madd_silah_sughra": "Ṣilah 2", "madd_silah_kubra": "Ṣilah 4/5",
    "lam_shamsiyyah": "Sun letter", "lam_qamariyyah": "Moon letter",
    "allah_heavy": "Heavy lām", "allah_light": "Light lām",
    "ra_heavy": "Heavy rāʾ", "ra_light": "Light rāʾ", "heavy": "Heavy", "light": "Light",
    "stop": "Stop", "silent": "Silent", "note": "", "sakt": "Sakt", "hamzat_wasl": "Hamzat al-waṣl",
    "mithlayn": "Mithlayn", "mutajanisayn": "Mutajānisayn", "mutaqaribayn": "Mutaqāribayn",
}
CSS_OF = {
    "izhar": "izhar", "izhar_mutlaq": "izhar", "tanwin_wasl": "izhar", "izhar_shafawi": "izhar", "lam_qamariyyah": "izhar",
    "idgham_g": "idgham_g", "idgham_shafawi": "idgham_g", "idgham_ng": "idgham_ng", "lam_shamsiyyah": "idgham_ng",
    "mithlayn": "idgham_ng", "mutajanisayn": "idgham_ng", "mutaqaribayn": "idgham_ng",
    "iqlab": "iqlab", "ikhfa": "ikhfa", "ikhfa_shafawi": "ikhfa", "ghunnah": "ghunnah",
    "qalqalah_sughra": "qalqalah", "qalqalah_kubra": "qalqalah",
    "allah_heavy": "heavy", "ra_heavy": "heavy", "heavy": "heavy", "allah_light": "light", "ra_light": "light",
    "light": "light", "stop": "stop", "sakt": "stop", "silent": "silent", "note": "note", "hamzat_wasl": "note",
}
# codes the mechanical analyser can confirm
CHECKABLE = {
    "izhar", "idgham_g", "idgham_ng", "iqlab", "ikhfa", "izhar_mutlaq", "tanwin_wasl", "izhar_shafawi", "ikhfa_shafawi",
    "idgham_shafawi", "ghunnah", "qalqalah_sughra", "qalqalah_kubra", "madd_muttasil", "madd_munfasil", "madd_lazim",
    "madd_arid", "madd_lin", "madd_badal", "madd_iwad", "madd_silah_sughra", "madd_silah_kubra", "lam_shamsiyyah",
    "lam_qamariyyah", "allah_heavy", "allah_light",
}

PARTS = ["contents", "part1", "part2", "part3", "part4", "part5", "part6", "part7", "part8", "reference"]
LOG: list[dict] = []
CURRENT = {"book": None}


def parse_marks(spec: str | None):
    out: dict[int, list[tuple[str, str]]] = {}
    if not spec:
        return out
    for part in spec.split(";"):
        part = part.strip()
        if not part:
            continue
        idx, rest = part.split(":", 1)
        if "=" in rest:
            code, lab = rest.split("=", 1)
        else:
            code, lab = rest, None
        code = code.strip()
        if code not in LABELS and not code.startswith("madd"):
            raise ValueError(f"unknown mark code {code!r}")
        lab = LABELS.get(code, code) if lab is None else lab.strip()
        out.setdefault(int(idx), []).append((code, lab))
    return out


_AR_RUN = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]+(?:[ \u00A0]+[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]+)*")


_TAG = re.compile(r"(<[^>]+>)")
_AR_STYLED = re.compile(r'class="[^"]*\b(?:ar|ar-lg|qinline|qtext|qv|letters|drill|wsign)\b')
_VOID = {"br", "img", "hr", "wbr", "input", "meta", "link"}
_SKIP = {"svg", "style", "script", "title", "textarea"}


def arwrap(s) -> Markup:
    """Wrap bare Arabic runs in <span class="ar"> so they are set in Amiri.

    Works on plain text and on HTML: only text outside tags is touched, and never text that is
    already inside an Arabic-styled element (span.ar, qinline, a verse block, a drill)."""
    if s is None:
        return Markup("")
    out, stack = [], []
    for tok in _TAG.split(str(s)):
        if not tok:
            continue
        if tok.startswith("<"):
            m = re.match(r"<\s*(/)?\s*([a-zA-Z0-9]+)", tok)
            if m:
                name = m.group(2).lower()
                if m.group(1):
                    while stack:
                        if stack.pop()[0] == name:
                            break
                elif name not in _VOID and not tok.endswith("/>"):
                    stack.append((name, name in _SKIP or bool(_AR_STYLED.search(tok))))
            out.append(tok)
        elif any(flag for _, flag in stack):
            out.append(tok)
        else:
            out.append(_AR_RUN.sub(_ar_span, tok))
    return Markup("".join(out))


_BASE = re.compile(r"[\u0621-\u064A\u0671-\u06D3]")


def _ar_span(m) -> str:
    """A run of separate letters (e.g. a letter group) must not break across lines."""
    run = m.group(0)
    letters = all(len(_BASE.findall(w)) <= 2 for w in run.split())
    return f'<span class="ar{" nw" if letters and " " in run else ""}">{run}</span>'


def qv(ref: str, marks: str | None = None, size: str = "lg", inst: str | None = None, cap: bool = True,
       center: bool = False, name: bool = True, numbers: bool = False, cls: str = "", stop: bool | None = None,
       ayah_no: bool = False):
    """Qur'anic verse/excerpt block. Text comes only from the verified source."""
    s, a, w1, w2 = quran.parse_ref(ref)
    words = quran.excerpt_words(ref)
    start = w1 or 1
    mk = parse_marks(marks)
    for i in mk:
        if not (start <= i < start + len(words)):
            raise IndexError(f"mark on word {i} outside excerpt {ref}")
    pieces = []
    n = 0
    for k, w in enumerate(words):
        idx = start + k
        txt = html.escape(w.display(with_marks=False))
        marks_txt = (" " + " ".join(w.marks)) if w.marks else ""
        if idx in mk:
            code, lab = mk[idx][0]
            labs = " · ".join(l for _, l in mk[idx] if l)
            n += 1
            num = f'<b class="ln">{n}</b>' if numbers else ""
            pieces.append(f'<span class="w m-{CSS_OF.get(code, "madd" if code.startswith("madd") else "note")}">'
                          f'<span class="wt">{txt}</span><span class="wl">{num if numbers else html.escape(labs)}</span></span>{marks_txt}')
        else:
            pieces.append(txt + marks_txt)
    if ayah_no:
        pieces.append(f'<span class="ayah-no">۝{to_ar_digits(a)}</span>')
    full = quran.is_full_verse(ref)
    LOG.append({"book": CURRENT["book"], "ref": ref, "marks": {str(k): [c for c, _ in v] for k, v in mk.items()},
                "text": quran.excerpt(ref), "full": full})
    ref_label = f"{s}:{a}" + ("" if full else f" (part)")
    surah = SURAH_EN.get(s, quran.surah_name(s))
    capt = ""
    if cap:
        capt = (f'<div class="cap"><b>Qur\'an {ref_label}</b>' + (f"<span>{surah}</span>" if name else "")
                + (f'<span class="inst">· {arwrap(inst)}</span>' if inst else "") + "</div>")
    classes = f"qv s-{size}" + (" marked" if mk else "") + (" center" if center else "") + (f" {cls}" if cls else "")
    return Markup(f'<div class="{classes}" data-ref="{ref}"><div class="qtext" dir="rtl" lang="ar">'
                  + " ".join(pieces) + f"</div>{capt}</div>")


def qflow(s: int, a1: int, a2: int, size: str = "sm", title: str | None = None):
    """Consecutive whole verses as one flowing, unmarked reading block, each closed by its verse number."""
    pieces = []
    for a in range(a1, a2 + 1):
        ref = f"{s}:{a}"
        words = quran.excerpt_words(ref)
        pieces.append(" ".join(html.escape(w.display(with_marks=False)) + ((" " + " ".join(w.marks)) if w.marks else "")
                               for w in words) + f' <span class="ayah-no">\u06dd{to_ar_digits(a)}</span>')
        LOG.append({"book": CURRENT["book"], "ref": ref, "marks": {}, "text": quran.excerpt(ref), "full": True})
    surah = SURAH_EN.get(s, quran.surah_name(s))
    cap = f'<div class="cap"><b>Qur\'an {s}:{a1}\u2013{a2}</b><span>{surah}</span></div>'
    return Markup(f'<div class="qv qflow s-{size}" data-ref="{s}:{a1}-{a2}"><div class="qtext" dir="rtl" lang="ar">'
                  + " ".join(pieces) + f"</div>{cap}</div>")


def qinline(ref: str, signs: bool = False):
    LOG.append({"book": CURRENT["book"], "ref": ref, "marks": {}, "text": quran.excerpt(ref), "full": quran.is_full_verse(ref)})
    return Markup(f'<span class="qinline" lang="ar" data-ref="{ref}">{html.escape(quran.excerpt(ref, with_marks=signs))}</span>')


def qtext(ref: str):
    """Raw verified text (for figures)."""
    return quran.excerpt(ref, with_marks=False)


AR_DIGITS = "٠١٢٣٤٥٦٧٨٩"


def to_ar_digits(n: int) -> str:
    return "".join(AR_DIGITS[int(d)] for d in str(n))


SURAH_EN = {1: "Al-Fātiḥah", 2: "Al-Baqarah", 3: "Āl ʿImrān", 4: "Al-Nisāʾ", 5: "Al-Māʾidah", 6: "Al-Anʿām",
            7: "Al-Aʿrāf", 9: "Al-Tawbah", 10: "Yūnus", 11: "Hūd", 12: "Yūsuf", 13: "Al-Raʿd", 16: "Al-Naḥl",
            17: "Al-Isrāʾ", 18: "Al-Kahf", 19: "Maryam", 20: "Ṭā Hā", 22: "Al-Ḥajj", 23: "Al-Muʾminūn", 24: "Al-Nūr",
            25: "Al-Furqān", 26: "Al-Shuʿarāʾ", 27: "Al-Naml", 30: "Al-Rūm", 32: "Al-Sajdah", 33: "Al-Aḥzāb",
            36: "Yā Sīn", 37: "Al-Ṣāffāt", 38: "Ṣād", 39: "Al-Zumar", 41: "Fuṣṣilat", 49: "Al-Ḥujurāt", 50: "Qāf", 52: "Al-Ṭūr",
            53: "Al-Najm", 55: "Al-Raḥmān", 56: "Al-Wāqiʿah", 58: "Al-Mujādilah", 61: "Al-Ṣaff", 64: "Al-Taghābun", 67: "Al-Mulk",
            68: "Al-Qalam", 69: "Al-Ḥāqqah", 70: "Al-Maʿārij", 73: "Al-Muzzammil", 74: "Al-Muddaththir",
            75: "Al-Qiyāmah", 76: "Al-Insān", 77: "Al-Mursalāt", 78: "Al-Nabaʾ", 79: "Al-Nāziʿāt", 80: "ʿAbasa",
            81: "Al-Takwīr", 82: "Al-Infiṭār", 83: "Al-Muṭaffifīn", 84: "Al-Inshiqāq", 85: "Al-Burūj",
            86: "Al-Ṭāriq", 87: "Al-Aʿlā", 88: "Al-Ghāshiyah", 89: "Al-Fajr", 90: "Al-Balad", 91: "Al-Shams",
            92: "Al-Layl", 93: "Al-Ḍuḥā", 94: "Al-Sharḥ", 95: "Al-Tīn", 96: "Al-ʿAlaq", 97: "Al-Qadr",
            98: "Al-Bayyinah", 99: "Al-Zalzalah", 100: "Al-ʿĀdiyāt", 101: "Al-Qāriʿah", 102: "Al-Takāthur",
            103: "Al-ʿAṣr", 104: "Al-Humazah", 105: "Al-Fīl", 106: "Quraysh", 107: "Al-Māʿūn", 108: "Al-Kawthar",
            109: "Al-Kāfirūn", 110: "Al-Naṣr", 111: "Al-Masad", 112: "Al-Ikhlāṣ", 113: "Al-Falaq", 114: "Al-Nās"}


def fig(name: str, caption: str | None = None, width: str | None = None, cls: str = ""):
    p = ROOT / "assets" / "svg" / f"{name}.svg"
    svg = p.read_text(encoding="utf-8")
    svg = re.sub(r"<\?xml[^>]*>", "", svg)
    style = f' style="width:{width};margin-left:auto;margin-right:auto"' if width else ""
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    return Markup(f'<figure class="fig {cls}"{style} data-fig="{name}">{svg}{cap}</figure>')


_STARS = ([(13, 0), (16.8, 9.2), (26, 13), (16.8, 16.8), (13, 26), (9.2, 16.8), (0, 13), (9.2, 9.2)],
          [(3.8, 3.8), (13, 7.6), (22.2, 3.8), (18.4, 13), (22.2, 22.2), (13, 18.4), (3.8, 22.2), (7.6, 13)])


def lattice(op: str = ".20", w: int = 210, h: int = 297, size: int = 26):
    """The eight-point lattice of the cover and part openers, as plain vector paths.

    An SVG <pattern> fill would be rasterised by Chromium's PDF backend (at 72 ppi), so the
    tiles are drawn out: one path for the stars and one for the circles, covering w x h."""
    stars, rings, r = [], [], 3.2
    for row in range(-(-h // size)):
        for col in range(-(-w // size)):
            x, y = col * size, row * size
            for star in _STARS:
                stars.append("M" + "L".join(f"{round(x + px, 2):g} {round(y + py, 2):g}" for px, py in star) + "Z")
            rings.append(f"M{round(x + 13 - r, 2):g} {y + 13}a{r} {r} 0 1 0 {2 * r:g} 0a{r} {r} 0 1 0 {-2 * r:g} 0")
    return Markup(f'<g fill="none" stroke="#C9AE76" stroke-opacity="{op}" stroke-width=".35">'
                  f'<path d="{"".join(stars)}"/><path d="{"".join(rings)}"/></g>')


def qref(ref: str):
    """Short caption-less reference label for exercise items."""
    s, a, *_ = quran.parse_ref(ref)
    return Markup(f'<span class="qref">{s}:{a}</span>')


def mark_word(text: str, code: str, label: str | None = None):
    """Mark a constructed (non-Qur'anic) word."""
    lab = LABELS.get(code, code) if label is None else label
    return Markup(f'<span class="w m-{CSS_OF.get(code, "madd" if code.startswith("madd") else "note")}">'
                  f'<span class="wt">{html.escape(text)}</span><span class="wl">{html.escape(lab)}</span></span>')


def dots(n: int, of: int | None = None):
    full = "".join("<i></i>" for _ in range(n))
    empty = "".join('<i class="o"></i>' for _ in range((of or n) - n))
    return Markup(f'<span class="dots" aria-label="{n} counts">{full}{empty}</span>')


def chip(code: str, label: str | None = None):
    return Markup(f'<span class="chip m-{CSS_OF.get(code, "madd")}"><i></i>{html.escape(label or LABELS.get(code, code))}</span>')


def sifat_rows():
    """Per-letter qualities generated from the classical letter groups in data/rules/sifat.json."""
    d = json.loads((ROOT / "data" / "rules" / "sifat.json").read_text(encoding="utf-8"))
    g = lambda k: set((d[k]["letters"] if isinstance(d[k], dict) else d[k]).split())
    hams, shid, taw, ist, itb, idh = g("hams"), g("shiddah"), g("tawassut"), g("istila"), g("itbaq"), g("idhlaq")
    other = {"safir": ("Ṣafīr", g("safir")), "qalqalah": ("Qalqalah", g("qalqalah")), "inhiraf": ("Inḥirāf", g("inhiraf")),
             "takrir": ("Takrīr", g("takrir")), "tafashshi": ("Tafashshī", g("tafashshi")), "istitalah": ("Istiṭālah", g("istitalah"))}
    rows = []
    for L in d["letters"].split():
        extra = [name for name, st in other.values() if L in st]
        if L in "وي":
            extra.append("Līn (when sākin after fatḥah)")
        rows.append({"l": L, "hams": "Hams" if L in hams else "Jahr",
                     "shiddah": "Shiddah" if L in shid else ("Tawassuṭ" if L in taw else "Rakhāwah"),
                     "isti": "Istiʿlāʾ" if L in ist else "Istifāl", "itbaq": "Iṭbāq" if L in itb else "Infitāḥ",
                     "idhlaq": "Idhlāq" if L in idh else "Iṣmāt", "other": ", ".join(extra), "heavy": L in ist})
    return rows


def build_env():
    env = Environment(loader=FileSystemLoader([str(ROOT / "templates"), str(ROOT / "content")]),
                      undefined=StrictUndefined, autoescape=False, trim_blocks=True, lstrip_blocks=True)
    env.filters['arwrap'] = arwrap
    env.globals.update(lattice=lattice, sifat_rows=sifat_rows, qref=qref, qv=qv, qflow=qflow, qinline=qinline, qtext=qtext, fig=fig, mark_word=mark_word, dots=dots, chip=chip,
                       ar_digits=to_ar_digits, LABELS=LABELS, SAJDAH_REFS=quran.sajdah_refs(), SURAH_EN=SURAH_EN)
    return env


def render_book(key: str):
    CURRENT["book"] = key
    env = build_env()
    env.globals["book_short"] = {"student": "Tajwīd Master Handbook", "teacher": "Tajwīd Master Handbook · Teacher Edition",
                                 "quickref": "Tajwīd Quick Reference"}[key]
    env.globals["T"] = key == "teacher"
    tpl = env.get_template(f"{key}.j2")
    parts = [p for p in PARTS if (ROOT / "content" / "student" / f"{p}.j2").exists()]
    out = tpl.render(book_key=key, book_title=BOOKS[key][1], parts=parts)
    (ROOT / "build").mkdir(exist_ok=True)
    path = ROOT / "build" / f"{key}.html"
    path.write_text(out, encoding="utf-8")
    return path


def main():
    keys = sys.argv[1:] or ["student", "teacher", "quickref"]
    import fonts  # static instances of the variable fonts (see scripts/fonts.py)
    fonts.build()
    subprocess.run([sys.executable, str(ROOT / "scripts" / "figures.py")], check=True)
    for k in keys:
        LOG.clear()
        h = render_book(k)
        (ROOT / "build" / f"{k}.qlog.json").write_text(json.dumps(LOG, ensure_ascii=False, indent=1), encoding="utf-8")
        pdf = ROOT / "dist" / f"{BOOKS[k][0]}.pdf"
        (ROOT / "dist").mkdir(exist_ok=True)
        subprocess.run(["node", str(ROOT / "scripts" / "render.js"), str(h), str(pdf), BOOKS[k][1],
                        str(ROOT / "build" / f"{k}.layout.json")], check=True)
        lay = json.loads((ROOT / "build" / f"{k}.layout.json").read_text(encoding="utf-8"))
        fixed = outline.finish(pdf, lay["headings"])
        print(f"built {pdf.relative_to(ROOT)}" + (f" ({fixed} bookmark titles restored)" if fixed else ""))


if __name__ == "__main__":
    main()
