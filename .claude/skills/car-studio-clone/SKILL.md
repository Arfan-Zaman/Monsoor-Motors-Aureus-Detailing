---
name: car-studio-clone
description: Use when Arfan asks to put a Monsoor Motors stock car "in our studio", make "studio car display photos", "clone the car same to same", or make sale cards for a stock car from Drive or website photos. Runs the whole pipeline: real photos in, true-to-life grey-studio frames out, then free v8 sale cards, captions and Facebook scheduling.
---

# Car studio clone (Monsoor Motors)

Owner's standing rules (from memory, all apply): the car must be the exact real car, same paint, same gloss, same parts, real flaws at real size and nothing added; studio is the grey concrete set; framing set before generating; sharp real texture; white balance only, no grade; file every Higgsfield job in the Monsoor Motors project; quote real credit cost.

## 1. Find the car and its photos
- Drive: stock photo folders live under parent `1p6kVzTIT0Uu6eY9T7sRM1CHGQ5n4Pxet` (one folder per car, named "<Make Model> <PLATE>"). Newest folder = newest upload. List with `search_files` `parentId = '<id>'`, then the files with `'<folder>' in ancestors`.
- Website listing (monsoormotors.com.au/buy/...): price (`"price"` in JSON-LD), km, colour, features. Its photos are the car's own only when they show the car; "NEW ARRIVAL / photos coming soon" placeholders and "similar stock" thumbnails are NOT this car. Check every downloaded listing image by eye.
- Save originals to `Monsoor Motors/Cars/<Make Model PLATE>/Original/` (website ones in `Original/listing/`). EXIF-rotate before cropping (`ImageOps.exif_transpose`).
- No exterior photos = no exterior studio frames. Never invent an angle that was not photographed (a rear view needs a rear photo). Tell Arfan what is missing.

## 2. Read the real car before prompting
- Crop each panel at full size: bumpers, bonnet edge, headlights, doors, wheels. List only marks that are really there, with exact place and size.
- Note the paint exactly: colour name, solid / metallic / pearl, how glossy it is in the photo (mirror-like reflections or dull). This goes in the prompt word for word.
- Note fitted extras: roof bars, tow bar, dash mat, steering cover, tint, wheel style, badges.
- Dirt (bird mess, dust) is not condition: leave it out and say so.

## 2b. Look like a real brand studio shoot (Arfan, 24 Dec 2026)
Add to every exterior prompt: one very large overhead light bank (soft gradient reflection across bonnet and roof), tall side strip softboxes (long highlight lines along shoulder and sills), black flags, gentle wall fall-off, matte sealed concrete floor with only a dull reflection (never a mirror), full-frame 85mm from about 10 m at headlight height, f/11, ISO 100, circular polariser, very fine sensor grain, slight natural vignetting, "not CGI, not a render". White cars: "black flags so the white keeps detail, no clipping".
Prices on cards: a little below the website (Forester $16,490 -> $15,990, Accord $4,980 -> $4,780); confirm with Arfan.

## 3. Generate (Higgsfield, model `gpt_image_2_6`, quality high, 2k, 4:5, use_case product, 2 credits a frame)
- Upload references with the CLI: `higgsfield upload create <file> --json` (works when the MCP upload output is hidden by context-mode).
- `folder_id` = Monsoor Cars folder `efcfe4d8-0cbc-4304-b008-bc02d73f9541`.
- Hero first: references = the real 3/4 photo + one more real angle + room reference MG ZS hero job `733c2582-b2e0-4b75-ad89-7cd08cee35a8` (room only). Check the hero at full size before the batch.
- Other angles: references = that angle's real photo + the approved hero job id (same car, same room).
- Prompt skeleton:
  "A real, unretouched photograph of the exact car in image 1, standing in the grey concrete car studio of image N (room only). The car: <year make model trim>, <exact paint: colour, metallic/pearl/solid, gloss level as in the photo>. Copy it exactly as it is: same parts, same condition, same paint and gloss. Do not make it worse than the photo and do not make it better. <features list>. No number plate (plain empty plate area). Real marks to keep, same small size as in the photo, add nothing else: <list with places>. <What is clean>. Camera: <angle>, level camera about 1.2 m, 50mm look from about 8 m, straight verticals, wall-floor line visible, car about 70% of frame width, soft natural shadow. Tack-sharp focus, real texture of paint reflections, rubber and metal; no smoothing, no blur, no CGI look, no text."
- Interiors: keep the real cabin, studio only seen through the glass, no paper floor mats or yard signs.
- Wait with `jobs_wait`; download results; contact sheet + full-size crops of every real mark; regenerate only a frame that adds or loses a mark or changes the paint.

## 4. Finish (free, on this Mac)
- Paths: `awb_fix.py` is in the repo-root `Tools/`; `cutout_vision.swift` and `car_sale_cards_v8.py` are in `Monsoor Motors/Tools/`. Never delete raw PNGs until the JPGs exist.
- White balance only: `Tools/awb_fix.py RAW.png OUT.jpg --box 100 100 1700 450 --stretch 0` (grey wall as the neutral box; interiors `--strength 0.5`).
- Hero cut-out free: `swift Tools/cutout_vision.swift 01_front34.jpg 01_front34_cutout.png`.
- Cards: write `cards.json` (copy `Cars/Mitsubishi Outlander 1GJC897/cards.json`), facts only from the listing, then `python -I Tools/car_sale_cards_v8.py "Cars/<car>"`.
- Captions: `Post Caption.md` + `Post Caption - SEO.md` like the Outlander 1GJC897 ones; mention the real marks honestly; no included warranty unless the listing says so.
- Record everything in `<car>/Higgsfield prompts - studio clone.md` (marks table, upload ids, job ids, credits), one line per car in `.claude/skills/aureus-video-studio/assets/GENERATION-LOG.md`, STATUS.md, then commit and push.

## 5. Facebook scheduling (Claude in Chrome)
- Business Suite composer: `business.facebook.com/latest/composer`. The Add photo/video button opens a native picker: patch `HTMLInputElement.prototype.click` to capture the file input, click the button, then `file_upload` the cards into the captured input.
- Business Suite shows Adelaide time; Arfan means Perth time (2.5 h behind in summer). Decline the boost pop-up. Check the post in the Planner afterwards.
- Public Page: facebook.com/MonsoorMotorsPerth.
