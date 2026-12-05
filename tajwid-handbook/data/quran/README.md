# Qur'anic text: sources, checks and licences

Every Qur'anic word in the three books is printed from `tanzil-uthmani-1.1-pausemarks.txt` through
`scripts/quran.py`. Nothing Qur'anic is typed by hand. The other files are witnesses: at every
validation run `scripts/validate.py` compares the primary text with them (check Q1). It also
compares every printed excerpt with the primary text (check Q2).

The files are stored exactly as obtained. To confirm, run:

```bash
cd data/quran && sha256sum -c SHA256SUMS
```

## Files

| File | Role | Origin | SHA-256 |
|---|---|---|---|
| `tanzil-uthmani-1.1-pausemarks.txt` | Primary text | Tanzil Quran Text, Uthmani, version 1.1, with pause marks, sajdah signs and tatweel below superscript alef. This copy comes from a verbatim mirror of the tanzil.net download: `data/quran-uthmani.txt` in github.com/rzrizaldy/quran-turn. It carries the Tanzil notice unchanged. | `6933e133dd56db778c801bf738848454e43648105a151e8d84d86a7cae39ec5f` |
| `tanzil-uthmani.json` | Witness 1 | The same Tanzil text without pause marks and without the tatweel option. File `data/tanzil/uthmani.json` of github.com/risan/quran-json, whose manifest records the source https://tanzil.net/pub/download/index.php?quranType=uthmani&outType=txt-2&agree=true, revision `e20bba6abe2cc37f77f5aae5266f39cc55b9ca77` and this SHA-256. | `adaebb377c60eba1bab6ef652959c7a0b4ccb4d0ca42145945c14ecdbeb4b761` |
| `kfgqpc-hafs-witness.json` | Witness 2 | The Ḥafṣ text of the King Fahd Glorious Qur'an Printing Complex (KFGQPC), in a different Unicode encoding. It comes from the Qur'anpedia data dump https://api.quranpedia.net/dumps/mushafs-2.json.gz, dump version 2026-09-30, via file `data/quranpedia/qpc-hafs.json` of risan/quran-json (manifest revision `8528abfcb55d808562ae9675217c07890322178f`). | `0136b913aeb5a6a0389681f988215791ddd848c4347f7cf5e9d2574db7f1da49` |
| `tanzil-chapters.json` | Sūrah names and verse counts | File `data/tanzil/chapters.json` of risan/quran-json, made from Tanzil's metadata https://tanzil.net/res/text/metadata/quran-data.xml. | `5b18adae945fcb6f9fbb865dd7dc596f89a63607a4e6617ca9e37f7f10d3386b` |

All risan/quran-json files are taken from a clone at commit `6523a9ad3b73bb7e8cb3a9cdf0ea774b8bab3123` (1 October 2026).

## What the checks establish

| Check | Method | Result |
|---|---|---|
| Primary = witness 1 | Remove the pause-mark tokens and the tatweel option from the primary text, then compare it with witness 1 verse by verse. | 0 of 6236 verses differ |
| Primary = witness 2, letter by letter | Compare the consonant skeleton (base letters only) of every verse. Tanzil's basmalah prefix on verse 1 is removed first. | 0 of 6236 verses differ |
| Printed text = primary (Q2) | Compare the text of every element of the HTML that carries a `data-ref` with the excerpt the reference names. | 0 differences in all three books |
| Hand-set Arabic (Q3) | Every other Arabic run must be a letter or letter group, a run of whole words found verbatim in the Qur'an, or a term listed in `data/arabic-terms.txt`. | 0 unverified runs |

Witness 1 is an independent copy of the same Tanzil text, and witness 2 is a different edition from a
different publisher. Agreement with both is strong evidence that the primary copy is complete and uncorrupted.
Even so, before printing, download the text once from tanzil.net itself and compare its SHA-256 with the
value above. The production environment could not reach tanzil.net.

## How the text is presented (the text itself is not changed)

1. **Tatweel option.** Tanzil offers its text with or without a tatweel below the superscript alef (ـٰ).
   The books use the variant without it, which is also the form of witness 1 (`quran.USE_TATWEEL = False`).
2. **Basmalah.** The Tanzil file places the basmalah before verse 1 of every sūrah except 1 and 9.
   `quran.py` leaves it out of verse 1. In Ḥafṣ the basmalah is counted as a verse only in al-Fātiḥah (1:1).
   The Madinah Muṣḥaf prints it apart from verse 1, and so does the book (Lesson 1.5 prints it on its own).
3. **Excerpts.** An excerpt is a run of whole words (`"S:A/w3-5"`). Pause marks belong to the word before
   them and are never counted as words.
4. **Rule marks** are drawn *under* words by CSS. They never alter, colour or split a letter or sign.

## Licences and credits

### Tanzil Project

The primary text, and witness 1 and the chapter metadata derived from it, are the work of the Tanzil
Project (https://tanzil.net), licensed under Creative Commons Attribution 3.0, with the terms below. The
terms ask for this notice in every file derived from the text. JSON cannot hold a comment, so the notice
is reproduced here for `tanzil-uthmani.json` and `tanzil-chapters.json`, verbatim from the primary file:

```
# PLEASE DO NOT REMOVE OR CHANGE THIS COPYRIGHT BLOCK
#====================================================================
#
#  Tanzil Quran Text (Uthmani, Version 1.1)
#  Copyright (C) 2007-2026 Tanzil Project
#  License: Creative Commons Attribution 3.0
#
#  This copy of the Quran text is carefully produced, highly 
#  verified and continuously monitored by a group of specialists 
#  at Tanzil Project.
#
#  TERMS OF USE:
#
#  - Permission is granted to copy and distribute verbatim copies 
#    of this text, but CHANGING IT IS NOT ALLOWED.
#
#  - This Quran text can be used in any website or application, 
#    provided that its source (Tanzil Project) is clearly indicated, 
#    and a link is made to tanzil.net to enable users to keep
#    track of changes.
#
#  - This copyright notice shall be included in all verbatim copies 
#    of the text, and shall be reproduced appropriately in all files 
#    derived from or containing substantial portion of this text.
#
#  Please check updates at: http://tanzil.net/updates/
#
#====================================================================
```

The books name the source and link to tanzil.net on the edition page of the Student and Teacher
Editions, which also quote the terms of use. They also do so on the sources page and on the first card
of the Quick Reference. Check https://tanzil.net/updates/ before each new edition.

### Qur'anpedia (KFGQPC Ḥafṣ text)

Witness 2 is republished here from the Qur'anpedia data dumps under the Qur'anpedia.net Data License
(https://api.quranpedia.net/dumps/LICENSE.md). That licence asks for a credit with a link and the dump version:
**Qur'anpedia.net, https://api.quranpedia.net/dumps/, dump version 2026-09-30.** The KFGQPC text is used only
for checking. No Qur'anic text from it is printed in the books.

### risan/quran-json

The JSON files come from github.com/risan/quran-json, licensed under Creative Commons Attribution-ShareAlike
4.0 (CC BY-SA 4.0), and are stored unchanged.
