---
name: display-board-design
description: Use for any Monsoor Motors or Aureus Detailing outdoor board, banner, fascia sign, billboard or other large print read from a distance, including every follow-up edit to one, and whenever the owner says a board looks boring, cheap, low quality or not eye-catching. Gives the legibility numbers, contrast rules for our brand colours, the car-dealer layout pattern, sun and glare rules, tested headline treatments, the owner's known preferences, how to run an options round instead of tweaking, and the checks to run before showing a design.
---

# Display board and outdoor banner design

Written 3 Dec 2026 from online research (sources at the bottom) after five rejected rounds on the 602 × 207 cm Monsoor board. Use it with `canvas-design` or `frontend-design` for the craft, and `aureus-video-studio` for any Higgsfield image.

## 1. Confirm before building
Describe the layout, colours and each element in words and get a yes first (owner's rule, 3 Dec 2026). Brand colours only: navy #0F2747, orange #FF5F15, warm white #F7F5F2 and their tints and shades. A real car keeps its real colours.

## 2. Three things only
An outdoor board is read in about 7 seconds. It carries:
1. **One image** that makes people look (for a dealer: one real car).
2. **One line** that says what we do, 9 words or fewer.
3. **The business name** (the official logo), plus one way to reach us (phone).

Everything else (address, licence, website, tagline) is small print in one quiet strip, or left off. Long service lists belong on the website.

## 3. Letter height
Rule of thumb: 1 cm of letter height reads from about 3.6 m (30 ft per inch). Outdoor industry table:

| Read from | Letter height |
|---|---|
| 30–60 m | 10–20 cm |
| 60–90 m | 20–25 cm |
| 90–105 m | 25–38 cm |
| 105–150 m | 38–50 cm |

On the 602 × 207 cm board (preview scale 5 px = 1 cm): main line capitals 35 cm or more (175 px), phone digits 25 cm or more (125 px), nothing under 8 cm (40 px) except the licence line. Heavy weights (700–900), no thin strokes, no script. Mixed case reads further than all capitals for a phrase; capitals are fine for one or two short words.

## 4. Contrast with our colours
Research target is about 12:1 between text and its background.

| Pair | Ratio | Use |
|---|---|---|
| Warm white on navy | 13.8:1 | Main text. Best pair we have |
| Navy on warm white | 13.8:1 | Main text, logo panels |
| Navy on orange | 4.9:1 | Large shapes or very large words only |
| Warm white on orange | 2.8:1 | **Never for text.** It washes out in sun |
| Orange on navy | 4.9:1 | Accent shapes, one short word, underlines |

So orange is a field or a shape, never the background of white text. Never put text over a busy part of a photo; give it a flat navy or white area.

## 5. Bright sun
- Dark navy holds in full sun. Large pale or orange-yellow gradients look over-exposed.
- Keep photos slightly under-exposed with deep shadows; avoid white skies, glow and lens flare.
- No fine gradients, thin lines or small detail: they vanish at distance.
- Ask the printer for UV-stable inks and a matte or satin laminate (gloss glares). Orange fades fastest, so it should not carry key information.

## 6. The car-dealer pattern
What premium dealer boards have in common:
- **One hero car**, three-quarter front view, cut out cleanly, filling 40–50% of the width, sitting on a ground line with a real contact shadow. Wheels turned slightly towards the viewer.
- The car faces **into** the board, towards the text.
- A calm, dark or plain background with one brand shape behind the car (for us: the orange sun from the logo).
- Logo large and unmodified on a flat area, top left or in its own panel.
- One line, one phone number. Lots of empty space. Restraint is what reads as premium; clutter, stickers, bursts and many fonts read as cheap.
- Real stock only: never change a car's colour, condition or features. Blank or blur plates.

## 7. Checks before showing a design
1. **Brevity test:** shrink the preview to about 28 cm wide, look for 5 seconds from 2 m. Can you recall the car, the line, the name and the phone?
2. **Squint test:** blurred, are there only three or four blocks?
3. **Greyscale test:** does all text still read?
4. Word count 9 or fewer in the main line. Nothing overlaps, nothing within 10 cm of the edge.
5. Colours are brand colours only.
6. **Sun test:** simulate glare on the PNG (`rgb = min(rgb*1.25, 1)*0.72 + 0.30`, values 0–1) and look again. Pale tints, light rays and mid-blue skies turn pastel; use darker shades (deep orange #C2410C, deeper navy) for rays, edges and photo skies instead of lighter ones. Learned 3 Dec 2026 on the sunburst board.
7. **Check the PDF, not only the screen:** Chrome's PDF export drops CSS masks and backdrop blur. Bake fades into the image (alpha) and avoid blur-based glass. Render the PDF with `pdftoppm` to check (the Mac `sips` preview is unreliable).

## 8. When the owner says "boring" or "low quality": stop tweaking, show options
The 4 Dec 2026 banner went through eight rounds of one-detail edits (bigger, smaller, move, re-colour) and the owner called it "a low quality loop". Small edits on a weak idea give a slightly different weak idea. When feedback is about **feel** (boring, cheap, not premium, not eye-catching) rather than a specific fix:
1. Don't edit the current version again. Build **three treatments that differ in idea, not in size or colour**: e.g. a type block where size does the work, a bright reversed treatment, a shape with motion. Keep the current one as option A for comparison.
2. Put them behind a URL switch in the same HTML (`?h=...`) so everything else stays identical and the owner compares only the thing in question.
3. Check every option before showing it (section 7: clearances, sun test, PDF), then show one labelled comparison sheet (2 x 2) and its sun-test twin. Ask the owner to pick; don't pre-pick in the design.
4. Concrete feedback ("move the icon", "make the number bigger") is still fixed directly, but check the whole board after each fix, not only the changed part.

Tested headline recipes, with code, are in `references/headline-treatments.md`. Read it before designing any headline or service list.

## 9. Monsoor owner preferences learned on boards (Dec 2026)
- Services are the main message: Buy, Sell, Import, Finance, Warranty, Rent to own (rent to own confirmed 3 Dec 2026). Word order he wants: **BUY. SELL. IMPORT.**
- Phone number big and highlighted, top right. Licence line "MV Dealership Licence MD32748" small (6 cm; owner asked smaller than 8 cm) at the bottom centre of the navy circle, under the logo (asked for 5 Dec 2026, after first leaving it off).
- Likes: the round navy "showroom" circle with the white ring, the three real cars as a cutout with tyre shadows, navy pills with orange ticks, solid copper-glow orange, a big logo.
- Dislikes: plain flat text, small type, boxes that look like forms, cars floating, white outline/echo effects (read as double vision), anything misaligned. Check alignment by measuring pixels, not by eye.
- Font: Montserrat only, set modern (tight tracking -0.03 to -0.045 em, ExtraBold 800 for words, Bold 700 in pills). He chose this over Plus Jakarta Sans.

## 10. Owner's banner editor
The owner edits the banner himself in the **Monsoor Banner Editor** artifact (https://claude.ai/artifact/BiqEoUT7LYb7w84UkciftZ, source `Display Board/Editor/editor-src.html`, built into `index.html` with the logo and settings). Click a section, adjust it with brand-only controls or ask Claude to change just that section; it warns when a section is within 4 cm of the circle's ring, the edge or another section, and "Save version" keeps his settings in the page. To make print files from his version: `read_artifact` the editor, take the JSON in `<script id="state">`, and render it.

## 11. Build
- Preview: HTML/SVG at 3010 × 1035 px, rendered with headless Chrome (see `Display Board/` for working files and the command in `.claude/STATUS.md` history).
- Logo, type and shapes stay vector. An image model may make only the photo; never bake the logo or text into a generated image.
- Print file: ask the printer for bleed, safe area, file type and resolution before exporting. Large format is normally vector PDF with photos at 25–50 dpi at full size.
- Printer pack (done 5 Dec 2026, `Display Board/Print/`): rasterise the 1:10 PDF at 1000 dpi (= 100 dpi at full size), `make_cmyk.py` converts to FOGRA39 CMYK without dull colour (no cyan or black in oranges, ink capped at 300% by taking yellow out of navies), `printer-spec.html` is the A4 instruction page, `make_printer_pack.py` joins it with the artwork page scaled to exact size and `/UserUnit 10` (PDF pages otherwise stop at 5080 mm). Soft-proof the CMYK before sending.

## Sources
- Lamar Advertising, "Creating effective out of home ads" and "Letter height guide" (hosted by Oregon DOT): https://oregon.gov/odot/Get-Involved/Documents/Billboard-Design-Tips.pdf
- FHWA sign legibility research (30 ft per inch, 12:1 contrast, mixed case): https://www.fhwa.dot.gov/publications/research/safety/15027/004.cfm
- FedEx Office business sign design guide: https://www.office.fedex.com/default/hub/business-sign-design-guide
- Easy Signs, building signage dos and don'ts: https://www.easysigns.com/news/details/building-signage
- Third-party skills looked at but **not installed** (unreviewed sources): `banner-design` in github.com/nextlevelbuilder/ui-ux-pro-max-skill, and "automotive-dealer-roadside-signage" on claudskills.com. Already installed and official: `higgsfield-brandkit/references/posters-banners.md`.
