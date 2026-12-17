# ChatGPT illustration prompts, version 3

## What is different from version 2

- **Clean references.** `docs/chatgpt-references/clean/` holds each figure with all words and numbers removed, so
  ChatGPT cannot misread a label or paint text. Upload the clean picture; keep the labelled one beside you to check.
- **Edit, not generate.** ChatGPT is asked to *edit the uploaded picture* (keep its pixels' geometry) instead of
  drawing a new one. This is what stops the tongue from drifting.
- **One fixed style sample.** The first finished image becomes the style reference for all the others.
- **A checklist ChatGPT must answer before drawing**, and a fixed correction reply.
- **Nothing leaves the chat unchecked:** you, and then I, compare every image with its reference.

## Steps

1. New ChatGPT chat (an image-capable model). Paste **Message 1**.
2. Upload `clean/08-ghunnah.png` and paste its line. Approve it only when it passes its check. This is your style
   sample.
3. For every other figure: upload its clean picture **and the approved style sample**, paste its line.
4. If a check fails, paste the **Correction** message with the failing line filled in. Never accept "close enough"
   on the heavy letters (15, 16, 17, 20).
5. Download each approved image at full size and send them all to me. I will overlay each on my drawing to confirm the
   shapes match, then place, label and check them.

---

## Message 1 (paste once)

You are a medical illustrator restyling schematic anatomy drawings from a textbook on Qur'an recitation (tajwīd).
For every picture I upload, **edit that picture**; do not draw a new one from scratch.

Geometry is locked. Keep, to the pixel where possible:
- the canvas size, the panels, their rounded frames and the gaps between them;
- the outline of every structure: tongue, lips, teeth, hard palate, soft palate and uvula, epiglottis, vocal folds,
  back wall of the throat, nasal cavity;
- every gap and every contact exactly as drawn. A gap stays a gap, a contact stays a contact.
You may change only the rendering *inside* the outlines: realistic tongue muscle with fine fibre texture, cream bone
with light texture on the palate, ivory enamel teeth, moist pink lips, pale blue-white air spaces, warm beige
surrounding tissue, soft even light, gentle depth. White background.

Remove from every picture: dashed lines, thin straight leader lines, small dots, coloured glows, arrows, wavy lines,
and anything that looks like a mark rather than anatomy. Output contains **no text, letters, numbers or symbols of
any kind**, and no face: never add a nose, chin, eye or skin profile outside the window.

Before each image, answer in one short list: (1) which structures you will keep exactly, (2) what the "Must show"
line requires, (3) anything in the picture you are unsure about. Then produce the image. After it, state yes or no
for each "Must show" item. If any is no, redraw before I ask.

All images belong to one book: same palette, texture, line weight and light as the approved style sample I attach.

Reply only "ready".

---

## Per-figure lines

Upload the clean picture named (plus the style sample from step 3 on), then paste the line.

- **01-makharij-regions** — Keep the five soft region tints. Must show: tongue at rest, lips slightly apart, soft palate up.
- **02-makharij-map** — Two panels. Must show: tongue tip behind the lower incisors; wedge-shaped incisors; plain outline box on the right panel.
- **03-throat-levels** — Must show: open airway, upright epiglottis, vocal folds slightly apart.
- **04-tongue-map** — Remove the coloured zones; plain realistic tongue with a faint midline groove. Must show: same tongue outline, all 16 teeth in place.
- **05-pair-qaf-kaf** — Must show: left, tongue touching where hard and soft palate meet; right, the very back of the tongue touching the soft palate near the uvula, further back than left.
- **06-teeth-arch** — All teeth ivory (remove colours). Must show: 16 teeth, same sizes and places.
- **07-palate-contact** — Keep every green area exactly (render as glossy dark-green tongue contact); add natural palate ridges. Must show: 11 palates identical except the green areas; last palate's left band paler than its right.
- **08-ghunnah** — Must show: soft palate lowered in both; left tongue tip on the gum ridge; right lips closed.
- **09-ghunnah-col** — As 08, narrow crop.
- **10-ikhfa** — Must show: soft palate lowered; left tip touching the gum; right tip below the gum with a visible gap.
- **11-lips-ikhfa** — Must show: left lips touching lightly; right a thin, clearly visible gap; nothing else differs.
- **12-pair-ha-haa** — Must show: left epiglottis upright, throat open; right epiglottis tipped back leaving a narrow slit behind it; vocal folds apart in both.
- **13-pair-ayn-hamzah** — Must show: left vocal folds closed, epiglottis upright; right epiglottis tipped back as in 12, folds closed.
- **14-pair-kha-ghayn** — Must show: back of the tongue high under the uvula with a narrow gap, not touching.
- **15-pair-ta-taa / 16-pair-sad-sin / 17-pair-dad-zha** — Must show in each heavy (right-hand) panel: the top of the tongue **dips in the middle** like the bowl of a spoon; the **back rises** towards the uvula without touching; the **root is pulled back**, so the throat below the uvula is visibly narrower than in the light panel. Light panel: middle smoothly higher, back low, throat wide. The heavy tongue must **not** become a dome. (In 17 both panels are heavy.)
- **18-pair-dhal-zay / 19-pair-tha-sin** — Must show: dhāl/thāʾ tip touching the cutting edges of the upper incisors; zāy/sīn tip just behind the lower incisors, narrow channel under the gum ridge.
- **20-heaviness** — Three panels. Must show: middle panel (khāʾ) highest back of the tongue; right panel (ṣād) dipped middle and narrowest throat; left panel (sīn) widest throat.

---

## Correction (paste when a check fails)

The [structure] is wrong. The reference shows: [the Must-show item]. Edit the last image again from my uploaded
reference: fix only the [structure], keep everything else exactly as it is.
