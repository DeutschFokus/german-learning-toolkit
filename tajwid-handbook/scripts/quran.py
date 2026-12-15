"""Verified access to the Qur'anic text used in the handbook.

Every Qur'anic string printed in the books is produced by this module from the
Tanzil Uthmani 1.1 text (CC BY 3.0, verbatim). Nothing Qur'anic is typed by hand.

Sources (see data/quran/SHA256SUMS):
  * tanzil-uthmani-1.1-pausemarks.txt  Tanzil default download (pause marks and
    sajdah signs on, tatweel below superscript alef on). PRIMARY.
  * tanzil-uthmani.json  Independent SHA-pinned Tanzil snapshot (no pause marks,
    no tatweel option). WITNESS 1: must equal the primary after removing the
    pause-mark tokens and the tatweel option.
  * kfgqpc-hafs-witness.json  King Fahd Complex Hafs text (different encoding).
    WITNESS 2: consonant skeleton must agree.

Excerpts are addressed as  "S:A"  or  "S:A/w3-5"  (words 3 to 5, 1-based; pause
marks are attached to the preceding word and are never counted as words).
Tanzil prefixes the basmalah to verse 1 of every surah except 1 and 9; this
module removes that prefix. In Hafs the basmalah is counted as a verse only in
al-Fatihah (1:1); elsewhere the Madinah Mushaf prints it apart from verse 1, and
so does the book (Lesson 1.5 prints it on its own).
"""
from __future__ import annotations

import json
import re
import unicodedata
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "quran"

PAUSE_MARKS = set("ۖۗۘۙۚۛۜ")
SAJDAH = "۩"
NON_WORD = PAUSE_MARKS | {SAJDAH, "۞"}
TATWEEL_ALEF = "ـٰ"

# Display option: Tanzil offers "tatweel below superscript alef" as a download
# option. Both outputs are verbatim Tanzil products; witness 1 is the variant
# without it.  Set by build configuration after the typographic test.
USE_TATWEEL = False

BASMALAH_WORDS = 4

PAUSE_NAMES = {
    "ۖ": ("ṣalā", "continuing is preferred"),
    "ۗ": ("qalā", "stopping is preferred"),
    "ۘ": ("mīm (lāzim)", "a stop is necessary for the meaning"),
    "ۙ": ("lā", "do not stop here"),
    "ۚ": ("jīm (jāʾiz)", "stopping and continuing are equally allowed"),
    "ۛ": ("muʿānaqah", "paired dots: stop at one of the two places, not both"),
    "ۜ": ("sakt", "a brief pause without breath"),
}


@dataclass
class Word:
    text: str
    marks: list[str] = field(default_factory=list)  # pause marks after it

    def display(self, with_marks: bool = True) -> str:
        t = self.text if USE_TATWEEL else self.text.replace(TATWEEL_ALEF, "ٰ")
        if with_marks and self.marks:
            return t + " " + " ".join(self.marks)
        return t


def _load_primary() -> dict[tuple[int, int], str]:
    out = {}
    with open(DATA / "tanzil-uthmani-1.1-pausemarks.txt", encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\r\n")
            if not line or line.startswith("#"):
                continue
            s, a, t = line.split("|", 2)
            out[(int(s), int(a))] = t
    return out


@lru_cache(maxsize=1)
def primary() -> dict[tuple[int, int], str]:
    return _load_primary()


@lru_cache(maxsize=1)
def chapters() -> dict[int, dict]:
    raw = json.load(open(DATA / "tanzil-chapters.json", encoding="utf-8"))
    items = raw["chapters"] if isinstance(raw, dict) and "chapters" in raw else raw
    if isinstance(items, dict):
        items = list(items.values())
    return {int(c["id"]): c for c in items}


def tokens(sura: int, aya: int) -> list[Word]:
    text = primary()[(sura, aya)]
    words: list[Word] = []
    for tok in text.split(" "):
        if tok and all(ch in NON_WORD for ch in tok):
            if words:
                words[-1].marks.append(tok)
            continue
        words.append(Word(tok))
    if aya == 1 and sura not in (1, 9):
        words = words[BASMALAH_WORDS:]
    return words


REF_RE = re.compile(r"^(\d{1,3}):(\d{1,3})(?:/w(\d+)(?:-(\d+))?)?$")


def parse_ref(ref: str):
    m = REF_RE.match(ref.strip())
    if not m:
        raise ValueError(f"bad Qur'an reference: {ref!r}")
    s, a = int(m.group(1)), int(m.group(2))
    w1 = int(m.group(3)) if m.group(3) else None
    w2 = int(m.group(4)) if m.group(4) else w1
    if (s, a) not in primary():
        raise KeyError(f"no such verse {s}:{a}")
    return s, a, w1, w2


def excerpt_words(ref: str) -> list[Word]:
    s, a, w1, w2 = parse_ref(ref)
    ws = tokens(s, a)
    if w1 is None:
        return ws
    if not (1 <= w1 <= w2 <= len(ws)):
        raise IndexError(f"{ref}: verse has {len(ws)} words")
    return ws[w1 - 1 : w2]


def excerpt(ref: str, with_marks: bool = True) -> str:
    ws = excerpt_words(ref)
    # a pause mark after the final word of a partial excerpt is still printed
    return " ".join(w.display(with_marks) for w in ws)


def is_full_verse(ref: str) -> bool:
    s, a, w1, w2 = parse_ref(ref)
    return w1 is None or (w1 == 1 and w2 == len(tokens(s, a)))


def sajdah_refs() -> list[tuple[int, int]]:
    """Verses that carry the sign of prostration (۩) in the primary text, in Muṣḥaf order."""
    return sorted(k for k, t in primary().items() if SAJDAH in t)


def label(ref: str) -> str:
    s, a, w1, w2 = parse_ref(ref)
    return f"{s}:{a}"


def surah_name(s: int) -> str:
    c = chapters().get(s, {})
    return c.get("transliteration", str(s))


# ---------------------------------------------------------------- witnesses
ARABIC_LETTERS = re.compile(r"[ء-غف-يٱ]")


def skeleton(text: str) -> str:
    """Consonant skeleton for cross-checking different encodings."""
    t = text.replace("ی", "ي").replace("ى", "ي")
    t = t.replace("ٱ", "ا").replace("أ", "ا").replace("إ", "ا")
    t = t.replace("آ", "ا").replace("ؤ", "و").replace("ئ", "ي")
    t = t.replace("ء", "")
    return "".join(ARABIC_LETTERS.findall(t))


def verify_sources() -> dict:
    """Return a report proving primary == witness 1, and skeleton == witness 2."""
    prim = primary()
    w1 = json.load(open(DATA / "tanzil-uthmani.json", encoding="utf-8"))
    w2 = json.load(open(DATA / "kfgqpc-hafs-witness.json", encoding="utf-8"))
    d1 = []
    for c, vs in w1.items():
        for v in vs:
            t = prim[(int(c), v["verse"])].replace(TATWEEL_ALEF, "ٰ")
            stripped = " ".join(
                x for x in t.split(" ") if not (x and all(ch in NON_WORD for ch in x))
            )
            if stripped != v["text"]:
                d1.append(f"{c}:{v['verse']}")
    d2 = []
    for c, vs in w2.items():
        for v in vs:
            key = (int(c), v["verse"])
            p = prim[key]
            if key[1] == 1 and key[0] not in (1, 9):
                p = " ".join(p.split(" ")[BASMALAH_WORDS:])
            if skeleton(p) != skeleton(v["text"]):
                d2.append(f"{c}:{v['verse']}")
    return {
        "verses": len(prim),
        "witness1_mismatches": d1,
        "witness2_skeleton_mismatches": d2,
    }


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        for r in sys.argv[1:]:
            print(r, excerpt(r))
    else:
        rep = verify_sources()
        print("verses:", rep["verses"])
        print("witness 1 mismatches:", len(rep["witness1_mismatches"]))
        print("witness 2 skeleton mismatches:", len(rep["witness2_skeleton_mismatches"]),
              rep["witness2_skeleton_mismatches"][:20])
