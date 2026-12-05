# Fonts

All typefaces are licensed under the SIL Open Font License 1.1 (OFL). The licence texts are in the `OFL-*.txt` files next to the fonts.
The files were taken unchanged from the Google Fonts repository (github.com/google/fonts, `ofl/` directory).

| File | Version | Use in the books | Licence |
|---|---|---|---|
| `AmiriQuran-Regular.ttf` | 1.003 | Qur'anic text (`.qv`, `.qinline`, `.qflow`) | OFL 1.1, `OFL-AmiriQuran.txt` |
| `Amiri-Regular.ttf`, `Amiri-Bold.ttf` | 1.002 | Arabic terms, letters, drills, figure labels | OFL 1.1, `OFL-Amiri.txt` |
| `SourceSerif4.ttf`, `SourceSerif4-Italic.ttf` | 4.004 (variable: wght, opsz) | English text, headings | OFL 1.1, `OFL-SourceSerif4.txt` |
| `Inter.ttf` | 4.001 (variable: opsz, wght) | Labels, tables, captions, running heads | OFL 1.1, `OFL-Inter.txt` |

Upstream projects: Amiri and Amiri Quran: github.com/aliftype/amiri (Khaled Hosny, The Amiri Project Authors).
Source Serif 4: github.com/adobe-fonts/source-serif (Adobe). Inter: github.com/rsms/inter (The Inter Project Authors).

## Static instances (`fonts/static/`, generated, not committed)

Chromium writes a variable font into a PDF as a Type 3 font. `scripts/fonts.py` therefore cuts static instances
of the two variable families, one for each weight and optical size the design uses. It also writes
`styles/fonts.css`, which declares them. `build.py` runs it automatically and cuts again only when the
specification, a master font or the fontTools version changes. The first run takes about two minutes.

| CSS family | Instances | Role |
|---|---|---|
| Handbook Serif | opsz 12: 400, 600, 650, 700, italic 400, 650; opsz 20: 300 (as "Handbook Serif Op20") | Running text, tables, captions |
| Handbook Serif Lead | opsz 20: 400, 650, italic 400 | Lead paragraphs, cover subtitle |
| Handbook Serif Subhead | opsz 30: 600 | Sub-heads |
| Handbook Serif Display | opsz 60: 300, 500, 600 | Headings, part numbers |
| Inter | opsz 14: 400, 500, 600, 650, 700 | All sans-serif text |

**Why "Handbook Serif".** The copyright record (name ID 0) of the Source Serif 4 binaries says *"with Reserved Font
Name 'Source'"*. The OFL text that Google Fonts ships with the same files names no Reserved Font Name. Because the two
disagree, the project follows the stricter reading. OFL condition 3 forbids a Modified Version to use a Reserved Font
Name, and a static instance is a Modified Version, so the instances are named Handbook Serif (PostScript names
`HandbookSerif-W400` and so on). Each instance keeps the master's copyright and licence records (name IDs 0, 13, 14).
The books credit the typeface as Source Serif 4 and say that it is embedded as Handbook Serif. Inter reserves no name,
and its instances keep it. Amiri and Amiri Quran are used unmodified. Chromium embeds subsets of all fonts in the PDFs,
as the OFL allows for documents.

The SVG figures in `assets/svg/` name `'Handbook Serif', 'Source Serif 4', serif` and `Inter`. Opened on their own in an
editor such as Inkscape, they display correctly when Source Serif 4 and Inter are installed.
