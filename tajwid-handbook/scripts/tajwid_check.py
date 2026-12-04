"""Mechanical tajwid analyser used to verify the handbook's examples.

It reads the Tanzil Uthmani orthography (which encodes many tajwid decisions:
missing sukun on a hidden/merged nun, small mim for iqlab, maddah sign over
lengthened vowels, shaddah on the merged letter) and reports *events* per word.

It is a verification tool, not a teaching authority: it covers the rule families
used for examples and exercise answers (nun/tanwin, mim sakinah, ghunnah,
qalqalah, madd, lam al-ta'rif, lam of Allah).  Anything it cannot decide is
reported as "unknown" and must be checked by a human.

Event codes
  izhar, idgham_g, idgham_ng, iqlab, ikhfa, izhar_mutlaq, tanwin_wasl
  ikhfa_shafawi, idgham_shafawi, izhar_shafawi
  ghunnah                      (shaddah on nun / mim)
  qalqalah_sughra, qalqalah_kubra
  madd_tabii, madd_muttasil, madd_munfasil, madd_lazim, madd_arid, madd_lin,
  madd_badal, madd_iwad, madd_silah_sughra, madd_silah_kubra
  lam_shamsiyyah, lam_qamariyyah
  allah_heavy, allah_light
"""
from __future__ import annotations

import sys
from dataclasses import dataclass

sys.path.insert(0, __import__("os").path.dirname(__file__))
import quran  # noqa: E402

FATHA, DAMMA, KASRA = "َ", "ُ", "ِ"
FATHATAN, DAMMATAN, KASRATAN = "ً", "ٌ", "ٍ"
SUKUN, SHADDA, MADDAH = "ْ", "ّ", "ٓ"
HAMZA_ABOVE, DAGGER = "ٔ", "ٰ"
SMALL_WAW, SMALL_YEH, SMALL_HIGH_YEH = "ۥ", "ۦ", "ۧ"
IQLAB_HIGH, IQLAB_LOW = "ۢ", "ۭ"
SILENT_ZERO, SILENT_RECT = "۟", "۠"
VOWELS = {FATHA, DAMMA, KASRA}
TANWIN = {FATHATAN, DAMMATAN, KASRATAN}

HAMZAS = set("ءأإؤئ")
THROAT = set("ءأإؤئهعحغخ")
IDGHAM_G = set("ينمو")
IDGHAM_NG = set("لر")
IKHFA = set("تثجدذزسشصضطظفقك")
QALQALAH = set("قطبجد")
SUN = set("تثدذرزسشصضطظلن")
MOON = set("ابجحخعغفقكمهوي") | HAMZAS
HEAVY = set("خصضغطقظ")

LETTER_RANGE = [(0x0621, 0x064A), (0x0671, 0x0671), (0x06CC, 0x06CC), (0x0640, 0x0640)]


def is_base(ch: str) -> bool:
    o = ord(ch)
    return any(a <= o <= b for a, b in LETTER_RANGE)


@dataclass
class Cl:
    base: str
    marks: str

    @property
    def letter(self) -> str:
        if self.base == "ـ" and HAMZA_ABOVE in self.marks:
            return "ء"
        if self.base in "ىی":
            return "ي"
        return self.base

    def has(self, m: str) -> bool:
        return m in self.marks

    @property
    def vowel(self):
        for v in (FATHA, DAMMA, KASRA, FATHATAN, DAMMATAN, KASRATAN):
            if v in self.marks:
                return v
        return None

    @property
    def silent(self) -> bool:
        return SILENT_ZERO in self.marks or SILENT_RECT in self.marks


def clusters(word: str) -> list[Cl]:
    out: list[Cl] = []
    for ch in word:
        if is_base(ch):
            out.append(Cl(ch, ""))
        elif out:
            out[-1].marks += ch
    return out


def first_pronounced(cls: list[Cl]):
    for i, c in enumerate(cls):
        if c.silent:
            continue
        return i, c
    return None, None


def _noon_rule(next_letter: str, next_cl: Cl, same_word: bool) -> str:
    if next_letter in THROAT:
        return "izhar"
    if next_letter == "ب":
        return "iqlab"
    if next_letter in IDGHAM_G:
        return "izhar_mutlaq" if same_word else "idgham_g"
    if next_letter in IDGHAM_NG:
        return "idgham_ng"
    if next_letter in IKHFA:
        return "ikhfa"
    return "unknown"


def _ends_with_madd_letter(cls: list[Cl]):
    """Return (index, kind) if the word ends in a madd letter (ignoring silent)."""
    idx = len(cls) - 1
    while idx >= 0 and cls[idx].silent:
        idx -= 1
    if idx < 1:
        return None
    last, prev = cls[idx], cls[idx - 1]
    if last.vowel or last.has(SUKUN) or last.has(SHADDA):
        return None
    if last.letter == "ا" and prev.has(FATHA):
        return idx
    if last.letter == "و" and prev.has(DAMMA):
        return idx
    if last.letter == "ي" and prev.has(KASRA):
        return idx
    return None


def analyse_words(words: list[str], verse_end: bool = True, start_of_reading=True):
    """Return list of (word_index_1based, code) events for consecutive words."""
    ev: list[tuple[int, str]] = []
    W = [clusters(w) for w in words]
    for wi, cls in enumerate(W):
        n = wi + 1
        last_word = wi == len(W) - 1
        nxt = W[wi + 1] if not last_word else None
        # ---- internal letters
        for ci, c in enumerate(cls):
            L = c.letter
            after = cls[ci + 1] if ci + 1 < len(cls) else None
            # nun sakinah inside word
            if L == "ن" and after is not None and not c.vowel and not c.has(SHADDA):
                if c.has(IQLAB_HIGH):
                    ev.append((n, "iqlab"))
                elif c.has(SUKUN) or not c.marks.strip(MADDAH):
                    if after.letter not in "اوي" or after.vowel or after.has(SHADDA):
                        ev.append((n, _noon_rule(after.letter, after, True)))
            if L == "م" and after is not None and not c.vowel and not c.has(SHADDA):
                if after.letter == "ب":
                    ev.append((n, "ikhfa_shafawi"))
                elif after.letter == "م":
                    ev.append((n, "idgham_shafawi"))
                elif c.has(SUKUN):
                    ev.append((n, "izhar_shafawi"))
            if L in "نم" and c.has(SHADDA):
                ev.append((n, "ghunnah"))
            if L in QALQALAH and c.has(SUKUN) and after is not None:
                ev.append((n, "qalqalah_sughra"))
            # madd with maddah sign inside word
            if c.has(MADDAH) and ci > 0 and L in "اويى":
                rest = cls[ci + 1 :]
                if rest and rest[0].letter in HAMZAS:
                    ev.append((n, "madd_muttasil"))
                elif rest and (rest[0].has(SHADDA) or rest[0].has(SUKUN)):
                    ev.append((n, "madd_lazim"))
            if c.has(DAGGER) and MADDAH in c.marks:
                rest = cls[ci + 1 :]
                if rest and rest[0].letter in HAMZAS:
                    ev.append((n, "madd_muttasil"))
            # badal: hamzah then madd letter (no maddah)
            if L in HAMZAS and after is not None and not after.silent and not after.vowel and not after.has(MADDAH) and not after.has(SUKUN):
                if (after.letter == "ا" and c.has(FATHA)) or (after.letter == "و" and c.has(DAMMA)) or (
                    after.letter == "ي" and c.has(KASRA)):
                    ev.append((n, "madd_badal"))
            if L == "ا" and c.has(MADDAH) and ci == 0:
                ev.append((n, "madd_badal"))  # آ at word start = hamzah + alif
        # ---- lam al-ta'rif
        for ci in range(len(cls) - 1):
            c, d = cls[ci], cls[ci + 1]
            if c.letter in "ٱا" and d.letter == "ل" and (ci == 0 or (ci == 1 and cls[0].letter in "وفبك")):
                if ci + 2 < len(cls):
                    e = cls[ci + 2]
                    if d.has(SUKUN) and e.letter in MOON:
                        ev.append((n, "lam_qamariyyah"))
                    elif not d.marks and e.has(SHADDA) and e.letter in SUN and "".join(x.letter for x in cls).find("لله") < 0:
                        ev.append((n, "lam_shamsiyyah"))
                break
        # ---- word end: nun / tanwin / mim / madd across words
        if not cls:
            continue
        lastc = cls[-1]
        # find carrier of tanwin (may be before final alif / alif maqsura)
        tan = None
        for c in reversed(cls[-3:]):
            if any(t in c.marks for t in TANWIN):
                tan = c
                break
        word_final_noon = lastc.letter == "ن" and not lastc.vowel and not lastc.has(SHADDA)
        if nxt is not None:
            if lastc.letter in QALQALAH and lastc.has(SUKUN):
                ev.append((n, "qalqalah_sughra"))
            fi, fc = first_pronounced(nxt)
            nl = fc.letter if fc else ""
            if fc is not None and fc.base == "ٱ":
                if tan is not None or word_final_noon:
                    ev.append((n, "tanwin_wasl"))
            elif tan is not None or word_final_noon:
                carrier = tan if tan is not None else lastc
                if IQLAB_HIGH in carrier.marks or IQLAB_LOW in carrier.marks or (
                        word_final_noon and lastc.has(IQLAB_HIGH)):
                    ev.append((n, "iqlab"))
                else:
                    ev.append((n, _noon_rule(nl, fc, False)))
            elif lastc.letter == "م" and not lastc.vowel and not lastc.has(SHADDA):
                if nl == "ب":
                    ev.append((n, "ikhfa_shafawi"))
                elif nl == "م":
                    ev.append((n, "idgham_shafawi"))
                else:
                    ev.append((n, "izhar_shafawi"))
            mi = _ends_with_madd_letter(cls)
            if mi is not None and cls[mi].has(MADDAH) and nl in HAMZAS:
                ev.append((n, "madd_munfasil"))
            # silah: small waw / yeh after pronoun ha
            if lastc.letter == "ه" and (SMALL_WAW in lastc.marks or SMALL_YEH in lastc.marks):
                ev.append((n, "madd_silah_kubra" if MADDAH in lastc.marks else "madd_silah_sughra"))
        # ---- stop at the end of the excerpt
        if last_word and verse_end:
            core = [c for c in cls if not c.silent]
            if core and core[-1].letter in QALQALAH and (core[-1].vowel or core[-1].has(SUKUN)) and not core[-1].has(SHADDA):
                ev.append((n, "qalqalah_kubra"))
            if len(core) >= 2:
                pen = core[-2]
                pp = core[-3] if len(core) >= 3 else None
                if pen.letter == "ا" and pp is not None and pp.has(FATHA) and not pen.vowel:
                    ev.append((n, "madd_arid"))
                elif pen.letter in "وي" and not pen.vowel and not pen.has(SHADDA) and pp is not None:
                    if (pen.letter == "و" and pp.has(DAMMA)) or (pen.letter == "ي" and pp.has(KASRA)):
                        ev.append((n, "madd_arid"))
                    elif pp.has(FATHA) and (pen.has(SUKUN) or not pen.marks):
                        ev.append((n, "madd_lin"))
                elif pen.has(DAGGER):
                    ev.append((n, "madd_arid"))
            if tan is not None and FATHATAN in tan.marks and core and core[-1].letter in "اى" and tan.letter != "ة":
                ev.append((n, "madd_iwad"))
        # ---- lam of Allah
        joined = "".join(c.letter for c in cls)
        if joined.endswith("لله") and any(c.has(SHADDA) for c in cls[-2:]):
            if cls[0].letter in "لب" and KASRA in cls[0].marks:
                ev.append((n, "allah_light"))
            elif wi > 0:
                prevw = W[wi - 1]
                pc = prevw[-1] if prevw else None
                tprev = any(t in "".join(c.marks for c in prevw[-2:]) for t in TANWIN)
                prev_madd = _ends_with_madd_letter(prevw)
                vowel_before = None
                if tprev:
                    vowel_before = KASRA  # tanwin + hamzat al-wasl -> kasrah on nun
                elif prev_madd is not None:
                    vowel_before = prevw[prev_madd - 1].vowel
                elif pc is not None and pc.has(SUKUN):
                    vowel_before = KASRA  # sukun meeting sukun -> kasrah (usually)
                elif pc is not None:
                    vowel_before = pc.vowel
                ev.append((n, "allah_light" if vowel_before == KASRA else "allah_heavy"))
            elif start_of_reading:
                ev.append((n, "allah_heavy"))
    return ev


def analyse_ref(ref: str, verse_end: bool | None = None):
    s, a, w1, w2 = quran.parse_ref(ref)
    words_all = [w.text.replace(quran.TATWEEL_ALEF, DAGGER) for w in quran.tokens(s, a)]
    if w1 is None:
        w1, w2 = 1, len(words_all)
    ws = words_all[w1 - 1 : w2]
    if verse_end is None:
        verse_end = w2 == len(words_all)
    ev = analyse_words(ws, verse_end=verse_end, start_of_reading=(w1 == 1))
    return [(i + w1 - 1, c) for i, c in ev]  # report verse-relative word numbers


if __name__ == "__main__":
    for r in sys.argv[1:]:
        ws = quran.excerpt_words(r)
        print(r, quran.excerpt(r))
        for i, c in analyse_ref(r):
            s, a, w1, _ = quran.parse_ref(r)
            print("   w%d %-18s %s" % (i, c, quran.tokens(s, a)[i - 1].text))
