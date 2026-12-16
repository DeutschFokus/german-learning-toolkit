# Project status

**Tajwīd Master Handbook, Edition 1.0** · status on 16 December 2026: **complete, awaiting human review**

All six deliverables of the brief (§19) are built, validated and committed on the branch `claude/exciting-tesla-x4cjo6`.
The current build has 0 errors and 0 warnings in all three books. Before publication, the books still need a review by
a qualified teacher and a printed proof. See "Remaining tasks" below and section 8 of `docs/QA-REPORT.md`.

## Progress

| Deliverable (§19) | State | Where |
|---|---|---|
| 1. Student Edition | Done, 90 pages | `release/Tajwid-Master-Handbook-Student-Edition.pdf` |
| 2. Teacher Edition | Done, 113 pages | `release/Tajwid-Master-Handbook-Teacher-Edition.pdf` |
| 3. Quick Reference Guide | Done, 14 pages | `release/Tajwid-Quick-Reference-Guide.pdf` |
| 4. Editable source project | Done | this directory; how to build and edit it is in `README.md` |
| 5. QA report | Done | `docs/QA-REPORT.md`, `docs/verified-references.md` |
| 6. Project status | Done | this file |

## Completed work

**Content**

- 8 parts, 40 lessons, 4 reviews and 5 masterclasses.
- 60 exercises at five levels and 17 constructed drills.
- 26 common-mistake boxes, 28 takeaways and 7 end-of-part self-checks.
- A progress record and a final assessment.
- A page on the ten readers and their transmitters, a glossary, a transliteration key and a list of sources.

The Teacher Edition is built from the same source, with these additions:

- 155 answers;
- a companion with methodology, course plan, lesson plans, a placement diagnostic and 20 diagnostic cards;
- appendices A1–A6: assessment, remediation, class tracker, advanced notes, verse analyses and points for review.

The Quick Reference has 13 cards.

**Qur'anic text.** All Qur'anic text comes from the Tanzil Uthmani 1.1 text, which agrees with two witnesses in all 6236
verses. 299, 368 and 48 printed elements are checked at every build: 183 distinct verses from 73 sūrahs. Rule marks are
confirmed by an analyser, or reviewed by hand with reasons.

**Figures.** 34 vector figures, generated from `scripts/figures.py`. The anatomical figures come from
`scripts/figures_makharij.py`, `scripts/figures_pairs.py` and `scripts/figures_palate.py`; the tongue shapes of the heavy
letters and of ḥāʾ and ʿayn follow imaging studies of Arabic speakers (`docs/figure-evidence.md`). The side views are drawn on one master section of the
mouth and throat (`scripts/anatomy.py`); the two views from above share one drawing of the upper teeth:

- the five regions and the seventeen points, with the front of the mouth enlarged;
- the throat from the side, the tongue from above under the upper teeth, and qāf and kāf with the tongue moving;
- the upper teeth from above with their classical names;
- ghunnah: nūn and mīm with the soft palate lowered and the voice passing through the nose;
- iẓhār and ikhfāʾ side by side: the tongue tip on the gum, or held off it while the ghunnah sounds;
- where the tongue touches the palate for each makhraj of the middle and front of the tongue;
- light, raised and covered letters compared (sīn, khāʾ, ṣād), and the two lip positions taught in iqlāb;
- 9 pairs of letters that are often confused, with the point numbered, heavy and light in the book's brown and blue,
  the light partner's tongue dashed, and breath and voice drawn differently.

The other figures:

- sound flow, a heaviness ladder, qalqalah timing and the nūn spectrum;
- 7 decision trees;
- a madd timeline and chart;
- a course map.

**Design.** A4 throughout.

- Palette: petrol, emerald, ivory, muted gold and charcoal.
- Fonts: Amiri Quran, Amiri, Source Serif 4 (embedded as Handbook Serif) and Inter.
- Navigation: a clickable contents page, bookmarks and internal links.
- No raster images.

**Build and checks.** One command builds all three books. 15 publication checks guard:

- the Qur'anic text;
- hand-set Arabic, in the books and in the documentation;
- layout and links;
- fonts;
- bookmarks;
- vector-only output;
- rule marks, and the notes of the numbered marks;
- answers.

**Proofreading.** Every page of the three books has been read again as text and against its figures, and all 155 printed answers checked against their questions and verses. Thirty problems were found and fixed, one of them a misleading figure; none was a wrong answer (QA report, 5.2a and 5.2b).

**Figures checked against evidence.** Every label was measured at print size and the small ones enlarged. The tongue
shapes were then checked against four imaging studies of Arabic speakers (MRI, ultrasound, endoscopy): the covered
letters were redrawn with the middle of the tongue lowered and the back raised and drawn back, ḥāʾ and ʿayn with the
epiglottis drawn back, and palate diagrams were added (QA report, 5.2c and 5.2d; `docs/figure-evidence.md`).

## Important decisions

| Decision | Reason |
|---|---|
| The riwāyah is Ḥafṣ ʿan ʿĀṣim by the ṭarīq of al-Shāṭibiyyah. Anything from another ṭarīq is labelled as such (for example, shortening the munfaṣil). | Required by the brief, and it is the reading of the Madinah Muṣḥaf |
| The Qur'anic text is never typed. It is the Tanzil text, printed through `quran.py` and checked against two witnesses. | The brief forbids invented Qur'anic text. A machine check at every build makes this verifiable. |
| Two display choices: Tanzil's variant without tatweel under the small alif, and the basmalah printed apart from verse 1. The text is not changed. | The forms of the Madinah Muṣḥaf. In Ḥafṣ the basmalah is counted as a verse only in al-Fātiḥah. |
| Five labels: Required, Permitted, Convention, Advanced and Teacher. A rule printed without a label is Required. | The brief (§4) asks that obligatory rules, permitted variations, conventions, exceptions and teacher matters be kept apart |
| Book conventions, all labelled: muttaṣil and munfaṣil drilled at 4 counts (5 equally correct); way 1 at the start of a sūrah; seventeen makhārij and seventeen ṣifāt after Ibn al-Jazarī; a pass mark of 80/100 | One clear default for learners. The alternatives are stated beside each default. |
| Rule marks sit under the word, in colour and always with a label: a rule name, or a number keyed to a note | They never touch the Qur'anic letters, and they stay readable in greyscale and for colour-blind readers |
| Answers print only in the Teacher Edition, from the same source file | Students practise without the key, and the two editions cannot drift apart |
| Pages are set explicitly, and an overflowing page is a validation error (L1) | Every page is designed, rather than flowed text that might break badly |
| The Student Edition has 90 pages, above the 60–85 guide | The brief's required scope needs 75 teaching pages. The other 15 are the cover, front matter, part openers and reference pages. Nothing was added to fill space. |
| Static font instances, named Handbook Serif | Chromium embeds variable fonts as Type 3. The Source Serif 4 binaries reserve the name "Source" (`fonts/README.md`). |
| The output is vector only | Sharp at any print resolution, with smaller files |
| Classical works are cited without line, page or ḥadīth numbers; the imaging studies behind the figures are cited by author, year and venue; no web articles are cited in the books | No reference is given that cannot be checked against a named edition (the brief forbids fabricated references) |
| Anatomical figures are sections of the mouth and throat seen through a window, drawn from landmarks with adult proportions. No face, head outline or figure of a person is drawn. | Required by the brief. One master drawing keeps the figures consistent with each other. |
| tanzil.net was not reached directly, and network access was not requested | The text agrees with two independent witnesses. A direct checksum comparison is listed as a review step. |
| The book text is licensed under the repository's MIT licence until the owner decides otherwise | The licence of the book text is the owner's decision |
| After a coverage review against *al-Durr al-naḍīd* (QA report 5.4), only gaps within Ḥafṣ by al-Shāṭibiyyah were added. Other readings appear only as contrasts, and the prostration of recitation is given as a sign and its places, without fiqh rulings. | The book teaches one riwāyah. The schools differ on the prostration, so it is a matter for the teacher. |

## Remaining tasks

These need a person. The details are in section 8 of `docs/QA-REPORT.md`.

1. **Review by a qualified teacher.** A teacher of Ḥafṣ, ideally with an ijāzah, should read every lesson, and in
   particular the 18 points listed in the QA report. These include the degrees of tafkhīm, lip closure, the ḍād, the qalqalah levels, the special words,
   the madd conventions, the constructed drills, the rulings on laḥn, the prostration of recitation and the table of
   the ten readers. Then adjust the text and the labels where the teacher decides
   differently.
2. **Checksum of the Qur'anic text.** Download the Tanzil text from tanzil.net and compare its SHA-256 with
   `data/quran/SHA256SUMS`. Check https://tanzil.net/updates/ before each new edition.
3. **Printed proof.** Check the colours, the hairline lattice of the openers, the legibility of the mark colours and
   the size of the Arabic on the chosen paper.
4. **Licence.** Decide the licence of the book text.
5. **Audio and a classroom trial.** Audio models recorded by a qualified reciter, and a short trial with real
   learners. With tasks 1 and 3, these are what the books need to reach the brief's target of 95; the self-assessment,
   set as an outside reviewer would set it, is 87 (QA report, section 7).
6. **Optional work:**
   - a pass by a professional illustrator over the anatomical figures;
   - validation against PDF/UA, if the books must meet an accessibility standard.

## Resuming work

```bash
cd tajwid-handbook
pip install -r requirements.txt && npm install && npx playwright install chromium
python3 scripts/build.py && python3 scripts/validate.py
```

After a change, copy the PDFs from `dist/` to `release/` only if the validator reports 0 errors. If the content changed,
also run `python3 scripts/stats.py --refs` to update `docs/verified-references.md`. The rules for editing text,
Qur'anic excerpts, labels, figures and fonts are in `README.md`, under "Editing safely".
