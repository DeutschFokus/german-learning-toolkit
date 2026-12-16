# Evidence behind the articulation figures

The anatomical figures are drawn by code (`scripts/anatomy.py`, `figures_makharij.py`, `figures_pairs.py`,
`figures_palate.py`). Up to December 2026 their tongue shapes were drawn from the classical descriptions alone. This
file records the imaging studies the shapes were then checked against, what each study found, how the drawings were
changed, and what remains schematic. Every source below was read in full or, where noted, from its published abstract.

## Sources

1. **Israel, A., Proctor, M., Goldstein, L., Iskarous, K. and Narayanan, S. (2012).** Emphatic segments and emphasis
   spread in Lebanese Arabic: a real-time magnetic resonance imaging study. *Interspeech 2012.*
   <https://sail.usc.edu/span/pdfs/israel2012emphatic.pdf> — real-time MRI, one speaker. Read in full.
2. **Hermes, Z., Barlaz, M., Shosted, R., Liang, Z.-P. and Sutton, B. (2017).** Phonetic correlates of pharyngeal and
   pharyngealized consonants in Saudi, Lebanese, and Jordanian Arabic: an rt-MRI study. *Interspeech 2017.*
   <https://www.isca-archive.org/interspeech_2017/hermes17_interspeech.pdf> — real-time MRI, three speakers, one per
   dialect. Read in full.
3. **Altairi, H., Brown, J., Watson, C. and Gick, B. (2017).** Tongue retraction in Arabic: an ultrasound study.
   *Proceedings of the Annual Meetings on Phonology.*
   <https://journals.linguisticsociety.org/proceedings/index.php/amphonology/article/download/3995/3737/5598> —
   ultrasound, eight speakers (Yemeni, Palestinian, Egyptian and Saudi). Read in full.
4. **Heselwood, B. and Al-Tamimi, F. (2011).** A study of the laryngeal and pharyngeal consonants in Jordanian Arabic
   using nasoendoscopy, videofluoroscopy and spectrography. In Z. M. Hassan and B. Heselwood (eds), *Instrumental
   Studies in Arabic Phonetics*, pp. 101–128. John Benjamins. <https://doi.org/10.1075/cilt.319.05hes> — seven
   speakers. Read from the publisher's abstract.
5. **Islamweb fatwa 192131 (28 November 2012)** on the lips in ikhfāʾ shafawī and iqlāb.
   <https://www.islamweb.net/ar/fatwa/192131/> — read in full.

No imaging study of Qur'anic recitation in the reading of Ḥafṣ was found. An MRI study of reciters by Universiti
Sains Islam Malaysia and Universiti Sains Malaysia is published as a protocol only, with no results.

## Findings and how they were applied

**The four covered letters (ṣād, ḍād, ṭāʾ, ẓāʾ).** Against their light partners:

- the tongue root is drawn back and the upper throat narrowed, just below the uvula (sources 1, 2, 3; in source 1 the
  narrowest point was about 40 mm above the glottis, and the mean opening of the throat 5.7 mm against 7.6 mm);
- the body of the tongue is lower (source 3: all eight speakers; source 1: "lowered tongue dorsum");
- the back of the tongue is higher and further back, towards the uvula (source 3: six of eight speakers; source 2:
  "uvularized").

Before the change, the drawings raised the whole middle of the tongue towards the hard palate and left the throat as
for the light letters, and the book's definition of iṭbāq said that the middle of the tongue "rises and presses up
against the palate". Both now follow the evidence. In `anatomy.py` the shared shape `_SPOON_BACK` and the poses
`ta_heavy`, `sad`, `zha` and `dad` lower the middle by about 3–4 mm against the light pose, raise the back to within
3–5 mm of the soft palate, bring the root to within about 4–5 mm of the back wall of the throat (the light pose
leaves 10–12 mm, wider than the 5–8 mm measured in source 1: the schematic throat is generous), and turn the epiglottis
back by 4 degrees. The classical description is kept and read
as the evidence suggests: the palate "covers" a tongue that is hollowed beneath it, raised at the tip and at the back.

Changed: the pairs ṭāʾ/tāʾ, ṣād/sīn and ḍād/ẓāʾ (Lesson 2.6), now drawn on the whole tongue and the upper throat; the
definition of iṭbāq (Lesson 3.1) and its line on Card 2 of the Quick Reference; the captions of those pairs; and a new
figure in Lesson 5.1 comparing sīn (light), khāʾ (raised) and ṣād (raised and covered).

**The raised letters khāʾ, ghayn and qāf.** The back of the tongue rises high towards the uvula (source 3: dorsum
raised; source 2 calls the emphatics' constriction "uvularized" in contrast). The existing poses already showed this and
are unchanged. Source 3 also found the root of the covered letters further back, and their back lower, than for the
uvulars; the new figure in Lesson 5.1 draws that difference.

**Ḥāʾ and ʿayn.** The narrowing is low in the throat and spread over a large region (source 2), and the epiglottis is
drawn back towards the back wall and over the larynx (source 4: "the extent of retraction of the epiglottis into the
pharynx and over the glottis is an important factor distinguishing between laryngeals on the one hand and pharyngeals
on the other"). Source 2 found the two letters "very similar" in shape. The new pose `pharyngeal` lowers the body of
the tongue (source 3), draws the root back, and turns the epiglottis back by 9 degrees, so the breath (ḥāʾ) and the
voice (ʿayn) pass through the narrow slit behind it. Hāʾ and hamzah keep the open throat, with the vocal folds open or
closed.

**The lips in ikhfāʾ shafawī and iqlāb.** Source 5 reports three contemporary positions: closing the lips (and
rejecting a gap), a very slight gap, and either, according to what the reciter received. The book keeps its
convention (a light closure) and now draws both ways in Lesson 4.6, with a Teacher note in those terms.

**Ḍād.** Only what the classical description states is drawn: the edge of the tongue against the upper molars, on
one side or both, with the heavy shape of the tongue in the mid-line. The front of the tongue, on which teachers
differ, is not drawn as touching, and a Teacher note says so.

## What remains schematic

- **The palate diagrams** (reference page after Lesson 2.4) follow the classical description of each makhraj and the
  general pattern of tongue–palate contact for each manner of sound: a full seal for stops, a groove for sīn, a wide
  channel for shīn, open sides for lām, a wide central way for yāʾ. They are not measurements, and their caption says
  so.
- **Sizes.** The magnitudes above are approximate and taken from few speakers. The drawings show the pattern the
  studies share, not one speaker's tract.
- **Speech, not recitation.** All four imaging studies recorded everyday speech in spoken dialects. Recitation may
  differ in degree; a teacher's ear remains the judge.

## For the reviewer

A phonetician should check the new poses against the published contours. A teacher with an ijāzah should confirm that
the drawings of the covered letters, of ḥāʾ and ʿayn, and of the two lip positions match what is taught.
