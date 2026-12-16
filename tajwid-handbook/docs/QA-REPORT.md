# Quality Assurance Report

**Tajwīd Master Handbook, Edition 1.0** · Ḥafṣ ʿan ʿĀṣim, ṭarīq al-Shāṭibiyyah · report date 15 December 2026

This report covers the three PDFs in `release/`, built from this repository's branch
`claude/exciting-tesla-x4cjo6`. Every figure in it can be regenerated:

```bash
python3 scripts/build.py && python3 scripts/validate.py && python3 scripts/stats.py
```

## 1. Summary

| Book | Pages | Validation | Qur'anic elements | Verses (sūrahs) | Figures | Exercises |
|---|---|---|---|---|---|---|
| Student Edition | 90 | 0 errors, 0 warnings | 299 | 173 (72) | 34 | 60 (73 items) |
| Teacher Edition | 113 | 0 errors, 0 warnings | 368 | 183 (73) | 34 | 60, with 155 answers |
| Quick Reference Guide | 14 | 0 errors, 0 warnings | 48 | 44 (32) | 9 | none |

What a machine can prove is proved at every build:

- Every Qur'anic word printed is identical to the verified Tanzil text, which agrees with two witnesses across all 6236 verses.
- All other Arabic, in the books and in this report, is a letter group, verbatim Qur'anic words, or an approved term.
- No font is missing or substituted.
- No page overflows, and no link is broken.
- Every numbered mark in a masterclass has its note.
- No graphic is raster.

What a machine cannot prove are the rulings and how they are taught.

- **Section 5** lists what was checked against the classical position, what was corrected, and what was added after a
  coverage review against a second handbook (5.4).
- **Section 8** lists the points a qualified teacher should confirm before the books are used in class.

The self-assessment (section 7) is **87 / 100**, set as an outside reviewer would set it, below the target of 95. The
missing points depend on a review by a qualified teacher, audio, a classroom trial and a printed proof. None of these
can be done inside this project.

## 2. Deliverables (brief §19)

| Deliverable | Location | Status |
|---|---|---|
| Student Edition, 60–85 pages or more if beneficial | `release/Tajwid-Master-Handbook-Student-Edition.pdf`, 90 pages | Done. 75 pages are teaching pages: lessons, reviews, masterclasses, the progress record and the final assessment. The other 15 are the cover, 3 pages of front matter, 8 part openers and 3 reference pages (the ten readers, the glossary, transliteration and sources). |
| Teacher Edition | `release/Tajwid-Master-Handbook-Teacher-Edition.pdf`, 113 pages | Done. It contains the full student text with answers, plus: a 12-page companion (pp. 6–17: methodology, lesson cycle, course plan, lesson plans, placement diagnostic and 20 diagnostic cards), and 10 pages of appendices A1–A6 (pp. 101–110: assessment, remediation, class tracker, advanced notes, verse analyses and points for review). |
| Quick Reference Guide | `release/Tajwid-Quick-Reference-Guide.pdf`, 14 pages | Done: a title page and 13 cards |
| Editable source project | this directory; see `README.md` | Done. It holds the text, templates, styles, figure code and SVGs, fonts with their licences, the Qur'anic data with provenance, the build, the validator and the proofing tools. |
| QA report | this file and `docs/verified-references.md` | Done |
| Project status | `PROJECT-STATUS.md` | Done |

## 3. Major improvements over the original handbook

The original was *The art of Qur'an recitation — A practical handbook of Tajwīd*. It ran to 42 pages, with:

- 19 one-page lessons;
- three sūrah studies;
- a two-page oral assessment;
- a five-page teacher's key;
- a quick reference.

Its lessons were clear and practical. This edition keeps that approach and extends it.

| Area | Original | This edition |
|---|---|---|
| Scope | Foundations and connected-recitation rules in 19 lessons. The 17 makhārij appeared as a reference table. | 8 parts and 49 numbered units: 40 lessons (the last two are the progress record and the final assessment), 4 reviews and 5 masterclasses. Topics added or completed: the 17 makhārij taught region by region; all ṣifāt, with a per-letter table generated from the classical groups; qalqalah levels; the full rules of rāʾ; the lām of verbs; idghām kāmil and nāqiṣ; mithlayn, mutajānisayn and mutaqāribayn; madd lāzim in words and in the opening letters; ṣilah; rawm and ishmām; sakt; hamzat al-waṣl in nouns; the special words of Ḥafṣ. After the coverage review (5.4): tartīl, the rulings on laḥn, taṭrīb, idghām ṣaghīr and kabīr, ḥarfī muthaqqal and mukhaffaf, aṣlī and farʿī madd, a Qur'anic example of each kind of stop, the sign of prostration and its places, and a page on the ten readers and their transmitters |
| Diagrams | None. The PDF contains no images or drawings. | 34 vector figures. The anatomy is drawn on one section of the head and, for the views from above, one arch of teeth, and the tongue shapes of the heavy letters and of ḥāʾ and ʿayn follow imaging studies (5.2d): the seventeen points and their regions; the throat from the side; the tongue from above, under the upper teeth; the upper teeth with their classical names; ghunnah through the nasal passage; iẓhār and ikhfāʾ compared; the two lip positions taught in iqlāb and ikhfāʾ shafawī; where the tongue touches the palate for each makhraj; light, raised and covered letters compared; 9 diagrams of letters often confused, with breath and voice drawn differently. Also sound flow; a heaviness ladder; qalqalah timing; the nūn spectrum; 7 decision trees; a madd timeline and chart; a course map |
| Practice | Oral work in every lesson: demonstration, listening, oral check, home practice | The same oral work. Added: 60 written exercises at five levels (recognition 13, understanding 19, guided application 9, independent application 11, mastery 8); 17 constructed drills; 26 common-mistake boxes; 7 end-of-part self-checks; a progress record; a final assessment |
| Teacher support | Teacher notes in the lessons and a 5-page key | A 113-page edition. It adds 155 printed answers, a lesson cycle with demonstration, a course plan and lesson plans, a placement diagnostic, and 20 diagnostic cards. Each card gives what the teacher hears, the likely cause, the correction, a retry drill and a success indicator. Also added: an assessment rubric, a remediation table, a class tracker, and notes on where teachers differ. |
| Kinds of ruling | The madd lengths used are marked as "this edition's practice measures"; alternatives appear in teacher notes | One system throughout. A point that is not an obligatory rule is marked Permitted, Convention, Advanced or Teacher. A rule printed without a label is Required. The key is on page 2. |
| Madd lengths | One practice length per type in the lessons, with alternatives in teacher notes ("Five for both is another taught measure"; "two, four or six are transmitted") | A chart in the student text of the lengths permitted for each type in Ḥafṣ by al-Shāṭibiyyah. The book's 4 counts is labelled Convention, with the rule of keeping lengths consistent. Muttaṣil 6 at a stop is shown. Shortening the munfaṣil is marked as coming from outside al-Shāṭibiyyah. |
| Qur'anic examples | 56 distinct references in 87 captions | 173 verses from 72 sūrahs (Student), 183 from 73 (Teacher). Every printed element is checked at every build (section 4). |
| Fonts | Times New Roman embedded beside the four design fonts, probably as a fallback | No fallback: every Arabic text node is checked to be set in Amiri or Amiri Quran (F2). No Type 3 fonts. |
| Navigation | Linked contents, 12 bookmarks, 55 links | Bookmarks for every part and lesson (72, 87 and 14), with 66, 72 and 13 internal links |
| Sources | Line ranges of two poems with no edition named; web articles without URLs | Classical works named without unverifiable line numbers (section 5.1); the imaging studies behind the figures cited by author, year and venue (5.2d) |

## 4. Verified Qur'anic text

**Source.** The text is the Tanzil Quran Text, Uthmani 1.1, used verbatim. Provenance, checksums and licences are in
`data/quran/README.md`. No Qur'anic word is typed in the content. Every excerpt is requested by reference
(`qv`, `qinline`, `qflow`) and produced by `scripts/quran.py`.

| Check | Result |
|---|---|
| Q1: primary = witness 1, an independent copy of the Tanzil text, compared after removing pause marks and the tatweel option | 0 of 6236 verses differ |
| Q1: primary = witness 2, the KFGQPC Ḥafṣ text from Qur'anpedia (dump version 2026-09-30), compared by consonant skeleton | 0 of 6236 verses differ |
| Q2: every printed element equals the excerpt it names | 299 + 368 + 48 elements, 0 differences |
| Q3: hand-set Arabic outside those elements | 0 unverified runs (breakdown below) |
| D1: Arabic quoted in the documentation, this report included | 0 unverified runs |
| Words with a rule mark under them | 178 (Student), 243 (Teacher), 19 (Quick Reference). Each mark has a label under the word: the rule's name, or in the masterclasses a number keyed to a note (70 in the Student Edition, 135 in the Teacher Edition). |
| M1: marks the analyser can judge | All confirmed, except 5 checked by hand and recorded in `data/mark-review.json` (listed below) |

Q3 breakdown of the hand-set Arabic, in distinct runs:

| | Qur'anic words found verbatim | Approved terms | Single letters | Letter groups | Drill syllables |
|---|---|---|---|---|---|
| Student | 101 | 160 | 99 | 35 | 61 |
| Teacher | 170 | 161 | 115 | 44 | 61 |
| Quick Reference | 23 | 49 | 59 | 14 | 3 |

**Verified references.** `docs/verified-references.md` lists all 183 verses: the words printed, their rule marks, and the
books each appears in. These analyser disagreements were reviewed by hand:

| Ref | Mark | Why the analyser cannot decide | Ruling checked |
|---|---|---|---|
| 2:1, 19:1, 36:1 | madd lāzim | The opening letters (muqaṭṭaʿāt) are outside its scope | Lām, mīm, sīn, kāf and ṣād take 6. In 19:1, hā and yā take 2 and ʿayn 4 or 6 (Lesson 6.5). |
| 111:1, word 5 | qalqalah at a stop | It does not model a doubled letter at a stop | The closure of the shaddah is held, then released with qalqalah (A5) |
| 106:2, word 1 | madd badal | The long ī after hamzah is written as a small yāʾ | Hamzah followed by a long vowel is badal, 2 counts (A5) |

**Display choices.** The text itself is not changed. Page 2 of the Student and Teacher Editions states these choices.

- The books use the Tanzil variant without tatweel under the small alif.
- The basmalah is printed apart from verse 1, as in the Madinah Muṣḥaf. In Ḥafṣ it is a verse only in al-Fātiḥah.
- Rule marks are drawn under words, never on or inside letters.
- No exercise asks the reader to write on Qur'anic text.

**A numeric claim checked against the text.** The Teacher Edition says that every sūrah ending in tanwīn carries the
small mīm of iqlāb on its last word, because the next sūrah begins with bāʾ. In the text, 36 sūrahs end in tanwīn and
all 36 carry it:

- U+06E2 after fatḥatān (14) and ḍammatān (12);
- U+06ED after kasratān (10).

## 5. Scholarly corrections

### 5.1 To the original handbook

| Issue | Correction |
|---|---|
| The basmalah read before al-Ikhlāṣ was captioned "Qur'an 1:1". In Ḥafṣ it is a verse only of al-Fātiḥah. | The basmalah is printed on its own in Lesson 1.5. 1:1 is cited only for al-Fātiḥah. |
| Line ranges were cited for al-Muqaddimah (9–26, 41–52, 62–72, 73–83, 101–105) and Tuḥfat al-aṭfāl (6–29, 35–55), with no edition named. Without the edition the numbers cannot be checked. | Not carried over. The works are named without line numbers. The one quotation, the first half-line of the Muqaddimah's line on the obligation of tajwīd, is given without a number. |
| Web articles were cited by title only, without URL or date | Not carried over. The books cite the classical works and the conventions of the Madinah Muṣḥaf. The Teacher Edition's further reading is "listed for orientation", without quotation or page references. |

The other differences from the original are coverage and labelling (section 3).

### 5.2 Found and corrected during production

Teaching content:

- **Nūn-spectrum figure.** It said that ikhfāʾ and iqlāb "merge". It now shows what remains of the nūn in each rule.
- **Tongue map.** Its label for the tip read "eleven letters, four points". The tip serves five points (10–14), and the
  redrawn map says so. The old map also coloured the ḍād band in the colour of the lips; the bands now use their own colours.
- **Colours of the letter pairs.** Red and blue only told the two letters of a pair apart. As the heavy letter was red
  in several pairs, a learner could read red as heavy, and then ẓāʾ and ghayn, which are heavy, stood in blue, and dhāl,
  thāʾ, ḥāʾ and ʿayn, which are light, in red. The pairs, and qāf and kāf in Lesson 2.3, now use the book's colours for
  heavy (brown) and light (blue), and the introduction of Lesson 2.6 says so.
- **Decision trees.** Lesson 4.8 used the wrong tree. A duplicated hamzat al-waṣl tree was removed.
- **Idghām kāmil and nāqiṣ.** Nāqiṣ with ي و; kāmil with ghunnah with ن م; kāmil without ghunnah with ل ر.
- **Lām of a verb.** It also merges into a following lām, as in قُل لَّآ (6:50).
- **Wording.** Inḥirāf, and the lām of Allah.
- **Answers.** Corrected:
  - a review item that pointed to the wrong word;
  - two word indices in madd al-farq;
  - the rāʾ of وَٱنْحَرْ and the nūn of بِإِذْنِ in drafts of Part VIII.
- **Review IV.** Corrected:
  - the sūrah name (al-Naṣr);
  - recitation checks that now match their passages;
  - the verse order of the answer table;
  - the scope of the idghām statement;
  - three mīm sākinah items, given new verified examples.
- **Rule analyser** (`tajwid_check.py`). It found badal on a silent wāw, tagged Allāh as a sun-letter word, and
  missed qalqalah ṣughrā on a word-final letter. After the fixes, M1 confirms every mark or lists it for review.
- **Figures** use verified Qur'anic words only.
- **Al-Fātiḥah.** The heavy letters of the sūrah now include غ, which occurs twice in 1:7.
- **52:37.** The small low sīn of ٱلْمُصَۣيْطِرُونَ is labelled Permitted. Ṣād and sīn are both related from Ḥafṣ, and
  ṣād is the better known. In 88:22 Ḥafṣ reads ṣād only.
- **Masterclass notes.** In the review of all 70 numbered marks against their notes, three problems were found and fixed.
  - Verse 1:3 of al-Fātiḥah had numbered marks but no numbered notes. It now has them, and check N1 guards every verse study.
  - Note 3 of 1:2 now names the ʿāriḍ that its mark shows.
  - In 113:2 the doubled rāʾ is now described as held on one firm contact, not only as "one tap".
- **Unvowelled terms.** Arabic terms that were printed without vowels are now vowelled, and Q3 rejects unvowelled words
  unless they are in the approved list.

### 5.2a Found in a full proofread of the Student Edition

After the self-assessment was lowered (section 7), every page of the Student Edition was read again, as text and against
its figures. Sixteen problems were found and fixed. Because the Teacher Edition is built from the same source, the
corrections reach it too.

One was a misleading figure:

- **Ikhfāʾ.** The page on how ikhfāʾ is produced reused the ghunnah figure, which shows the tongue tip on the gum: the
  opposite of ikhfāʾ, where the tip must not touch. It is replaced by a new figure that sets iẓhār (tip on the gum) beside
  ikhfāʾ (tip held off it), with the voice leaving through the nose in both.

Four were wrong references or captions:

- the rāʾ's "never a roll" pointed to Lesson 3.3; takrīr is taught in 3.2;
- the qalqalah of bāʾ pointed to Lesson 3.4; qalqalah is 3.3;
- the full comparison of the four nūn rules pointed to the first page of Lesson 4.1, not the page that holds it;
- a caption of the tafkhīm ladder described the order of the heavy letters, while the figure shows the degrees by vowel.
  It now describes the figure and says it is one scheme, as the same figure does in Lesson 5.1.

Six made the rules less exact than they should be:

- the lām of a verb: the one exception in Ḥafṣ, the sakt in 83:14, was missing;
- its key takeaway named only rāʾ as a letter the lām merges into, not lām;
- muttaṣil at a stop: six is an added option, not a replacement for four or five;
- madd al-farq: the box said "three words" and named two, and described the change loosely. It now names all three
  and says that the hamzat al-waṣl becomes a six-count alif (ibdāl), or is eased (tashīl);
- iṭbāq: two descriptions did not make clear that the palate closes over the raised tongue;
- an example of skipping a silent letter after tanwīn showed no silent letter. It now uses 99:7.

Five were editorial:

- a review question called the madd wāw of a word its "ending";
- the five exercise levels were defined in different words on pages 4 and 7;
- the rāʾ was "one light tap" on one page and "one firm tap" on two others ("light" could also be read as tarqīq);
- a mistakes box called a gargle-like ghayn wrong, while the pair figure describes ghayn as "a smooth gargled sound";
- the checklist of Review II had no line for Lesson 2.5.

### 5.2b Found in a check of the answers, the teacher's pages and the Quick Reference

The rest of the material was then read in the same way. Fourteen more problems were found and fixed. None was a wrong
ruling or a wrong answer.

- **Answers.** All 155 printed answers of the Teacher Edition were checked against their questions and verses, and all
  were correct. Two were made more exact: R5.3 asks for every lām of Allah in 110:3, and the answer now says that the
  verse has none; R6.1 gives six counts at a stop on the hamzah as an addition to four or five, as Lesson 6.2 does.
- **Teacher's pages** (four). The intensive course of 16 sessions did not add up and left out Part VIII and the final
  assessment; it is now set out part by part. The plan for Lesson 2.1 named a figure that belongs to Part III; it now
  names the map of the seventeen points. The plan for Lesson 4.5 asked for "three groups" of letters that the lesson
  does not make; it now sorts the five heavy letters from the rest. The quality printed beside the Arabic
  *al-rakhāwah* was spelled *Rikhwah*; it is now *Rakhāwah* in all three books.
- **Quick Reference** (eight, three of them also in the Student Edition). Two made a rule less exact: the note on the
  ghunnah said that its heaviness always follows the next letter, which is true only in ikhfāʾ (elsewhere it is light),
  and common mistake 9 said to look at the letter before the rāʾ, where the rule judges by the vowel. One caption was
  wrong: the mīm sākinah tree asks two questions, not three. Three were editorial: "Lessons" before a single lesson,
  *fil-arḍ* beside *fi-l-arḍ*, and a note on the lām of Allah that repeated its table. Two were layout: the letters ب
  and م sat out of line in the mīm table, and the bottom edge of one box in the mīm tree was cut off. All seven
  decision trees now have a margin, so that no box can touch the edge.

### 5.2c Legibility of the figures

Every label in every figure was measured at its printed size. Several were too small for paper, and are fixed:

- the decision trees: their Arabic example words printed at 4½–6½ pt, too small for the vowel marks. They now print at
  about 10–12 pt, the English lines at 6 pt or more, and every tree runs the full text width;
- the ghunnah figure in Lesson 4.7 was the full figure squeezed into a column (labels about 3 pt). It is replaced by a
  column version, as was done for ikhfāʾ;
- the notes in the heaviness ladder rose from about 4 pt to 6 pt;
- in the letter pairs the numbered marker sat on the tongue tip and hid the contact; a dot now marks the contact and the
  marker stands beside it on a short leader;
- the small mīm of iqlāb, printed on its own, showed as a stray mark; it is now shown on a nūn.

What remains under 6 pt is the bold figure inside the round point markers (about 5 pt), the subtitles of the course
map and the count ticks of the madd chart.

### 5.2d The articulation figures checked against imaging studies

Until this point the tongue shapes were drawn from the classical descriptions alone. They were then checked against
four imaging studies of Arabic speakers: two with real-time MRI, one with ultrasound of eight speakers, one with
endoscopy and X-ray video of seven. The sources, their findings and every change are recorded in
`docs/figure-evidence.md`.

One drawing was wrong in a way that matters:

- **The covered letters (ṣād, ḍād, ṭāʾ, ẓāʾ).** The figures raised the middle of the tongue to the hard palate, and
  Lesson 3.1 said that the middle "rises and presses up against the palate". The studies agree on a different shape:
  the middle of the tongue sits lower than for the light partner, while the back rises and draws back towards the
  uvula and the root narrows the upper throat. The drawings, the definition of iṭbāq, the line on Card 2 of the Quick
  Reference and the captions now show this; the classical "covering" is kept and explained as the palate closing over
  a hollowed tongue. The three heavy pairs of Lesson 2.6 are now drawn on the whole tongue and the upper throat.

One was incomplete:

- **Ḥāʾ and ʿayn.** The throat was shown narrowing but the epiglottis did not move. The studies place the narrowing low
  in the throat, with the epiglottis drawn back towards the back wall; the figure now shows it, with the breath and
  the voice passing through the slit behind it.

Three figures were added: a page of palate diagrams showing where the tongue touches for each makhraj of the middle and
front of the tongue (after Lesson 2.4); light, raised and covered letters compared, with the four studies cited
(Lesson 5.1); and the two lip positions taught in iqlāb and ikhfāʾ shafawī (Lesson 4.6). The palate diagrams follow
the classical descriptions and are labelled schematic. For ḍād only the classical description (the edge of the tongue
at the molars) is drawn; the front of the tongue, on which teachers differ, carries a Teacher note.

Limits: the studies recorded everyday speech in spoken dialects, from one to eight speakers; no imaging study of
recitation in the reading of Ḥafṣ was found. The drawings show the pattern the studies share, not measurements.

### 5.3 Rulings re-checked in the final review

The following were checked against the established position for Ḥafṣ by al-Shāṭibiyyah. All were found to be stated
correctly, with differences of opinion labelled.

Opening letters and connected words:

- 19:1, with ʿayn 4 or 6;
- the mīm of الٓمٓ joined to ٱللَّهُ (3:1–2), 6 or 2;
- iẓhār of the nūn in يسٓ joined to وَٱلْقُرْءَانِ (36:1–2), and in نٓ وَٱلْقَلَمِ (68:1);
- the incomplete idghām in بَسَطتَ (5:28), and the two ways in نَخْلُقكُّم (77:20).

Special words:

- ishmām and rawm in تَأْمَ۫نَّا (12:11);
- ḍaʿf and ḍuʿf (30:54);
- سَلَٰسِلَا۟ at a stop (76:4);
- sakt or idghām between مَالِيَهْ (69:28) and هَلَكَ (69:29);
- the three ways between al-Anfāl and al-Tawbah;
- al-ism and lism when starting on ٱلِٱسْمُ (49:11);
- ibdāl and tashīl in ءَآلذَّكَرَيْنِ (6:143–144), ءَآللَّهُ (10:59, 27:59) and ءَآلْـَٰٔنَ (10:51, 10:91);
- the rāʾ of فِرْقٍ (26:63), and of مِصْرَ and ٱلْقِطْرِ at a stop.

Lengths and counts:

- muttaṣil 6 at a stop;
- the seventeen ṣifāt;
- the seventeen makhārij, with the counts of sixteen and fourteen mentioned.

Attributions:

- the verse-by-verse stop as a ḥadīth of Umm Salamah (Abū Dāwūd, al-Tirmidhī);
- the Muqaddimah half-line on the obligation of tajwīd.

### 5.4 Coverage review against al-Durr al-naḍīd

The owner asked whether the books cover the topics of *al-Durr al-naḍīd fī aḥkām al-tajwīd* by ʿAbdullāh al-Hararī,
from a summary of its thirteen chapters and its appendix on the ten readers. Eleven chapters were already covered.
The gaps that belong to Ḥafṣ by al-Shāṭibiyyah were added, each checked against the source named:

| Added | Where | Checked against |
|---|---|---|
| Tartīl as the Qur'an's own word (73:4), with the views of three and of four paces | 1.1 | Tajwīd manuals and lectures, which differ on the count |
| The rulings on laḥn: a clear error forbidden by consensus, with allowances for learners and for a tongue that cannot make the sound; a hidden error forbidden or disliked, by different views | 1.1, A6 | A summary of the manuals at alitkaan.com; islamweb fatwa no. 240469 |
| The warning against taṭrīb, singing that adds or stretches a madd | 1.1 | Ibn al-Jazarī, *al-Tamhīd*; al-Suyūṭī, *al-Itqān* |
| The sign ۩ and the fifteen places of prostration, with the five that the schools count differently | 1.4, 7.5, Quick Reference card 9, A6 | The places are read from the text by `quran.sajdah_refs()`. The agreed ten and the disputed five: *al-Mawsūʿah al-fiqhiyyah* (dorar.net), al-Jazīrī, *al-Fiqh ʿalā al-madhāhib al-arbaʿah* |
| The strength of ṣafīr (ṣ, then z, then s), and tafashshī for ش alone with the other views | 3.2, A6 | A tajwīd manual at hodaalquran.com; *Nihāyat al-qawl al-mufīd* for the views on tafashshī |
| Idghām ṣaghīr and kabīr. Al-Sūsī's merge in لِبَعْضِ شَأْنِهِمْ (24:62) is the kabīr example, from another riwāyah. Two pairs that other readers merge and Ḥafṣ reads clearly: 58:1 (in 4.9) and 7:163 (Review IV, item 7) | 4.9, Review IV | al-Shāṭibiyyah and its commentaries (al-Jaʿbarī, *al-Wāfī*); al-Dānī, *Jāmiʿ al-bayān* |
| Ḥarfī muthaqqal and mukhaffaf in the opening letters | 6.5 | The standard division of madd lāzim |
| Aṣlī and farʿī madd | 6.6 | The standard division |
| A Qur'anic example of each kind of stop: 1:4, 2:3, 1:2 and 6:36 | 7.1 | Ibn al-Jazarī, *al-Nashr* (quoted at jamharah.net); al-Suyūṭī, *al-Itqān* |
| The ten readers with their cities and transmitters, and the terms qirāʾah, riwāyah and ṭarīq | Reference page, 1.1, glossary | al-Qāḍī, *al-Budūr al-zāhirah* (quoted at islamweb) |

Two traps were avoided. In 24:62 the ḍād is voweled, so the merge is idghām kabīr and not a meeting of a sākin letter;
the book presents it that way. And the death dates of the readers differ between sources (ʿĀṣim 127 or 128, Abū Jaʿfar
128 or 130), so the table gives none.

Left out on purpose, because they belong to other readings: other readers' madd lengths, Warsh's long badal, imālah
outside 11:41, the sākin yāʾ of maḥyāy (6:162) and other readers' merges. The readers page names some of them as
examples of what would be an error in Ḥafṣ. On the prostration of recitation the book gives the sign and its places,
and no ruling of fiqh.

## 6. Technical checks

| Check | Student | Teacher | Quick Ref |
|---|---|---|---|
| L1: page overflow, missing targets, broken links | 0 | 0 | 0 |
| F1: fonts embedded / F3: none Type 3 | 20 of 20, CID TrueType | 20 of 20 | 12 of 12 |
| F2: Arabic text nodes set in a fallback font (checked in Chromium) | 0 | 0 | 0 |
| V1: raster images | 0 | 0 | 0 |
| N1: numbered marks without a note | 0 | 0 | 0 |
| B1: bookmarks / B2: titles equal to heading texts | 72, all match | 87, all match | 14, all match |
| Internal links | 66 | 72 | 13 |
| Tagged PDF, language set, opens with bookmarks, shows document title | yes | yes | yes |
| File size | 3.8 MB | 4.7 MB | 0.8 MB |

**Visual review.** During production, every page of all three books was rendered with PDFium and reviewed on contact
sheets for layout, Arabic shaping and mark position. Sample pages were also rendered with Poppler, as a check that
the marks are not an artefact of one renderer. After the coverage additions (5.4), every changed page was rendered with
Poppler and checked again, with close-ups of the inline Arabic:

- Student Edition: 3, 6, 7, 10, 28, 46, 47, 64, 65, 68, 73, 86 and 87;
- Teacher Edition: 3, 10, 11 and 108;
- Quick Reference: 10 and 13.

Three defects found in that check were fixed: Arabic marks touching a gloss line in the new stop table (7.1), the kasrah
of an inline excerpt touching the next line in Review IV, and an oversized sign glyph in a lesson-plan cell. The three
sūrah captions that still used Tanzil's spellings (37, 61, 64) now use the book's transliteration.

**Redrawn makhārij figures.** The five figures of Lessons 2.1–2.3 (Student pages 14–18) were redrawn on one anatomical
section of the head (`scripts/anatomy.py`), with landmarks in centimetres and adult proportions, seen through a frame
so that no face is drawn. The articulation map enlarges the front of the mouth and places point 15 (ف) between the
upper incisors and the lower lip. The throat is seen from the side with its three depths, the tongue map from above
under the upper teeth, and the qāf and kāf panel shows the tongue moving against a ghost of its resting position.
The numbers in the makhārij table carry their region colours.

A second pass on the same pages fixed one typography defect: in the throat figure the letter pairs touched the Arabic
names of the depths below them, and the three lines of each label are now spaced apart. It also drew the throat
region of the regions figure in a stronger blue, enlarged the tongue map by about a third so that its page is full,
narrowed the zoom box of the map so that it no longer crowds point 1, and added the viewing direction to the caption
of the qāf and kāf panels. The changed pages were rendered and checked: Student 14–19, Teacher 27–31 and Quick
Reference 2.

After the owner approved the look, the rest of Part II was redrawn on the same section: the upper teeth (Lesson 2.4),
ghunnah (2.5) and the eight remaining letter pairs (2.6). New poses were added to the section and checked against
its landmarks: the tongue for nūn, tāʾ, ṭāʾ, sīn, ṣād, thāʾ, ẓāʾ, ḍād and khāʾ, closed lips, and the vocal folds open
and closed. Each pair shows its point numbered as on the map. Where iṭbāq is the difference (ṭāʾ and tāʾ, ṣād and
sīn), the light partner's tongue is dashed in the heavy panel. Heavy letters are brown and light ones blue, as in the
marked text. The throat pairs draw breath as a dashed arrow and voice
as a wavy one, with the folds apart or together, and hamzah as a closure. Ḍād is marked with a dashed ring and a
note, because its contact is at the sides of the tongue and a mid-line section cannot show it. The descriptions under
the panels are the verified texts of the earlier figures; only the ṭāʾ text was later reworded for clarity (5.2a). The introduction of Lesson 2.6 now explains these
conventions, and the ghunnah caption names the closures (points 10 and 16) and the nasal passage (17).

Two layouts changed with it. On page 20 the ghunnah figure runs across the full width under the table, with the
rule and mistakes boxes beside the table. The letter pairs are set wider, and a pair row that starts a page no longer
draws a second rule under the running head. The changed pages were rendered and checked: Student 19–23 and
Teacher 32–36. No page overflows, the page counts are unchanged (88, 111 and 14), and V1 is still 0, as the figures
use gradients and clipping but no patterns or filters.

**Technical defects found and fixed during production.** The validator gained a check for each new class of defect.

- **Type 3 fonts.** Chromium writes variable fonts as Type 3. `fonts.py` now cuts static instances (check F3).
- **Raster backgrounds.** The backgrounds of the cover and part openers were SVG pattern fills, which Chromium
  rasterised at 72 ppi: 18 raster images. They are now vector paths (check V1). The Student PDF fell from 7.9 to 3.1 MB,
  and the Teacher PDF from 9.3 to 3.9 MB.
- **Bookmark titles.** Chromium dropped the space at line breaks, giving "Stopping, Starting andSpecial Cases".
  `outline.py` now restores titles from the headings (check B2).
- **Font name.** The Source Serif 4 instances carried the Reserved Font Name "Source". They are renamed Handbook Serif
  (`fonts/README.md`).
- **Typesetting.** Pause signs are set on a tatweel, letter groups no longer break across lines, and fallback fonts
  are removed (check F2).
- **Numbered notes.** Verse 1:3 of the Fātiḥah masterclass had numbered marks without numbered notes (check N1).
- **Unused figure.** One figure was generated but never placed. It is now the sound-flow strip of Lesson 3.1.
- **Verse captions.** A caption could break a sūrah name at its hyphen, as in "Al- / Fātiḥah". Names in captions no longer break.
- **Arabic in the documentation.** Four runs in a draft of this report did not match the text: three crossed a verse
  boundary, and one word was misspelt. They are corrected, and check D1 now guards the documentation.

**Constraints of the brief.**

- **No portraits, faces or living creatures.** The anatomical figures are labelled sections of the mouth and throat, cut
  off by a frame: no face or outline of a head is drawn.
- **No AI-generated Arabic lettering or calligraphy.** All Arabic is live text in the OFL fonts Amiri Quran and Amiri by Khaled Hosny.
- **No writing over Qur'anic text.** Answers go on lines beside or below the text, and page 2 says so.
- **No claim to replace a teacher.** See the statement on page 2 and the Teacher labels throughout.

## 7. Self-assessment (brief §18)

These scores are set as an outside reviewer would set them, taking nothing on the author's word. Earlier versions of
this section gave 93, then 94. The scores were lowered because three errors came to light late, in books already
marked finished: the tongue map gave the tip four points instead of five (5.2), the letter pairs of the throat figure
touched the Arabic names below them (section 6), and the colours of the letter pairs let two heavy letters read as
light (5.2). A full proofread of the Student Edition then found sixteen more, one of them a misleading figure (5.2a),
and a check of every answer, the teacher's pages and the Quick Reference found fourteen small ones (5.2b); all are
fixed. The figures were then made legible at print size (5.2c) and checked against imaging studies, which corrected
the shape of the tongue in the covered letters (5.2d). Other errors may remain, and no one trained in tajwīd has yet
read the books.

| Criterion | Weight | Evidence | Score |
|---|---|---|---|
| Scholarly and Qur'anic accuracy | 35 | All Qur'anic text verified by machine against two witnesses at every build (section 4): the strongest part of the project. The rulings are the established position for Ḥafṣ by al-Shāṭibiyyah, with differences of opinion labelled and corrections logged (section 5). No invented quotation, reference or verse number. **But the rulings were checked mostly against secondary sources and summaries published online, not against the classical works themselves, and no qualified teacher has reviewed them.** | 31 |
| Educational methodology | 25 | A stated objective for each lesson. A sequence from sound to letter to rule to verse. Worked verse examples. 60 exercises at five levels. Reviews with self-checks and 26 mistake boxes. Masterclasses on six sūrahs. A final assessment with a progress record. For the teacher: plans, a placement diagnostic and a rubric. **Tajwīd is learned by ear, and there is no audio, so on its own, for self-study, the book is weak. It works as a classroom book with a teacher, as it says, but it has not been tried with learners.** | 21 |
| Visual teaching quality | 20 | 34 figures, all vector, in one style: the anatomy on one section of the head and one arch of teeth, the letter pairs in one visual key with heavy and light in the colours of the marked text, palate diagrams for each makhraj of the tongue, and seven decision trees. The tongue shapes of the heavy letters and of ḥāʾ and ʿayn follow imaging studies (5.2d), and every label prints at 6 pt or more except the figures in the round markers. **The diagrams are drawn by code, not by a professional anatomical illustrator; the studies behind them recorded everyday speech, not recitation; the key (a wave for voice, arrowheads for narrowing) has to be learned; and no learner has tested the figures.** | 17 |
| Typography and design | 15 | One design system (petrol, emerald, ivory, muted gold, charcoal). Amiri Quran for the Qur'an, with optical sizes for the English text. No overflow, no fallback fonts, vector only, clickable navigation. **No printed proof yet. Every figure label was measured at print size and the small ones enlarged (5.2c); captions are about 7 pt, and a few pages end with a quarter of the page blank.** | 13 |
| Technical quality and maintainability | 5 | A reproducible build, 15 publication checks at every build, documented editing rules, and provenance and checksums for all data. | 5 |
| **Total** | 100 | | **87** |

What would bring the score to 95 or more:

- a qualified teacher, ideally one with an ijāzah, reading every lesson, not only the points in section 8;
- audio recorded by a qualified reciter, to go with the lessons;
- a short trial with real learners, and the revisions it brings;
- a printed proof;
- a pass by a professional illustrator over the anatomical figures.

None of these can be done inside this project.

## 8. Matters requiring human review

**Rulings and wording.** These come from the Teacher Edition's list (A6) and from this review. A qualified teacher of
Ḥafṣ should confirm them before the books are used in class.

| Point | Why | Where |
|---|---|---|
| Degrees of tafkhīm | Schemes differ (five or three degrees). The book teaches heavy and light, and describes both schemes for teachers. | 5.1, A4 |
| Lip closure in iqlāb and ikhfāʾ shafawī | Two practices are taught. The book follows the light closure and labels the point Teacher. | 4.4, 4.6, A4 |
| Description of the ḍād | Only a model can teach it, and how it is realised is debated | 2.3, T6, A4 |
| Qalqalah levels and the colour of the echo | Teachers differ | 3.3, A4 |
| How the takrīr of the rāʾ is described | The book warns against rolling with "one tap" (3.2, 5.2), "one firm contact" (8.3) and "no vibration" (the list of common mistakes). Teachers describe the concealment of takrīr differently. | 3.2, 5.2, 8.3 |
| Special words of Ḥafṣ | Several have two reported ways. They are listed without preference except where stated. | 7.6 |
| Madd combinations; muttaṣil 6 at a stop; the book's 4-count convention | Choices within al-Shāṭibiyyah | 6.2–6.6, A4 |
| The pause before Āmīn | Practice described briefly | 8.1 |
| The scope of the obligation of tajwīd, and the rulings on laḥn | Short summaries of questions of fiqh, labelled Teacher: clear errors forbidden by consensus, hidden ones forbidden or disliked, with allowances for learners | 1.1, A6 |
| The ḥadīth of Umm Salamah on stopping at verse ends | Attributed to Abū Dāwūd and al-Tirmidhī without ḥadīth numbers | 7.1 |
| The examples of the four kinds of stop | Taken from al-Nashr; scholars sometimes grade the same stop differently | 7.1 |
| The prostration of recitation | The fifteen places come from the text. The five places the schools count differently, the ruling and the manner are matters of fiqh: the book gives no ruling and refers the learner to the teacher. | 1.4, 7.5, A6 |
| Ṣafīr and tafashshī | The order ṣ, z, s is the common teaching; authors differ on the letters of tafashshī | 3.2 |
| The ten readers | Names, cities and transmitters follow al-Budūr al-zāhirah; the readers' Arabic names are vowelled by hand; no dates are given because sources differ | Reference |
| The Muqaddimah half-line | Wording and translation ("Taking up tajwīd is a firm obligation") | 1.1 |
| The 17 constructed drills | Check that each models its target sound as you teach it | Parts I–V; one in the Quick Reference |
| Transliteration of spoken forms | Latin only points to a sound | throughout |
| Arabic terms and mnemonics in `data/arabic-terms.txt` | The vowelling of non-Qur'anic Arabic is set by hand | glossary, headings |

**Production steps.**

| Step | Why |
|---|---|
| Download the Tanzil text from tanzil.net and compare its SHA-256 with `data/quran/SHA256SUMS` | The primary copy comes from a verbatim mirror and agrees with two witnesses. tanzil.net itself could not be reached from the production environment. |
| Print a physical proof on the chosen paper | Check the petrol and gold, the hairline lattice of the openers, the legibility of the rule-mark colours, and the size of the Arabic |
| Check accessibility if required | The PDFs are tagged by Chromium. They have not been validated against PDF/UA. |
| Choose the licence of the book text | The repository is MIT. The owner may want a different licence for the book. |
