# Monsoor Motors yard hero photo (27 Dec 2026)

Model: `auto` (ran on nano_banana_3), `use_case: places`, 3:2, 4k, `thinking_level: high`, folder Monsoor Motors / Locations.
References, in order: 1 the WhatsApp yard photo of 12 Dec, 2 the sign front-on (video frame), 3 the front row (video frame), 4 a wide Google listing photo (lot shape only).

## Shared body (used after each camera paragraph)
Keep the real place as in image 1 and image 3. The sign is reproduced exactly as in image 2: orange background, navy arch with the white car-and-sun logo and the words MONSOOR MOTORS, the stacked words BUY. SELL. IMPORT. on its left, the phone number 0434 137 393 at top right, and three navy pills reading Finance, Warranty, Rent to own. All sign text spelled exactly and legible. Image 4 is only for the shape of the lot; ignore its signs and flags. Cars are ordinary clean used cars like those in the references: small hatchbacks, sedans and compact SUVs in white, silver, red, grey and blue. Remove the freestanding A-frame sign, every other business's signs and flags, windscreen price stickers and papers, and all people. Number plates are blank white. The left 45 percent of the frame is calm and uncluttered for a website headline. Light: clear mid-morning sun, blue sky with a few small white clouds, crisp natural shadows, natural colour, no colour grade, no HDR look. Tack-sharp focus across the whole frame, deep depth of field, real visible texture of brick, corrugated steel, car paint and glass, no smoothing, no blur.

## Opening line (all four)
A real, unretouched photograph of the exact used-car yard shown in the reference images: Monsoor Motors, Victoria Park, Perth, Western Australia.

## Camera paragraphs
- **A top-down:** a drone about 30 metres up, pointing straight down, 35 mm lens. The long yard runs diagonally from lower left to upper right; the sign is seen only as a thin orange edge, no sign text visible.
- **B high drone:** a drone about 12 metres up above the street entrance, tilted down about 35 degrees, 24 mm lens, level horizon; sky across the top fifth; sign right of centre facing the camera.
- **C low crane:** on a pole about 4 metres above the driveway entrance, tilted down slightly, 24 mm, horizon about 40 percent from the top; sign large right of centre with the front row beneath it.
- **D ground level:** at the driveway entrance at about 1.2 metres, 24 mm; the same blue Mitsubishi ASX from image 1 in front, front three-quarter view, blank plate.

## What we learned
- Main sign text came out correct on every angle. The small website line at the sign's bottom-left came out garbled every time: fix it afterwards, do not rely on the prompt.
- Neighbouring signs can creep in at the frame edge on the high angle: crop or edit them out.

---

# v2: cinematic landscape (27 Dec 2026, six drafts)

16:9, 4k, thinking high. References: 1 the real yard photo, 2 the sign front-on, 3 the v1 low-crane draft (job bc74d95d) as "the same yard tidied up".

## What changed from v1 (and why it worked better)
- **Labelled blocks** in capitals: CAMERA, COMPOSITION, SIGN, CARS, SKY AND LIGHT, LOOK. One job per block.
- **The place is listed as fixed facts** (brick, blue fence on limestone wall, cream brick office with blue hipped roof and green posts, floodlight pole) before anything else.
- **Sign block names every line**, including the two small ones (MV Dealership Licence MD32748, monsoormotors.com.au) and "at its real size". Result: the small lines came out correct, which v1 never managed.
- **Cars named by model**, with "true proportions, grille, lights, badges and wheels; no invented or blended models", plus one named hero car and its colour in COMPOSITION. Without a named hero car the model tends to keep the old cars from the reference (drafts 4 and 6).
- **Sky written as a real time of day** with sun position and what the cloud does, not adjectives.
- **LOOK block**: true colour, natural contrast, no HDR, no heavy grade, no flare streaks, no vignette, then the sharpness and texture line.
- A tidy earlier draft as a third reference keeps the layout steady.

## Template
A real photograph in wide landscape format, framed like a still from a car commercial, of the exact used-car yard in the reference images: Monsoor Motors, 530 Albany Highway, Victoria Park, Perth, Western Australia. Image 1 is the real yard, image 2 is the real sign, image 3 is the same yard tidied up. Keep this place exactly: [fixed facts]. CAMERA: [height, lens, horizon]. COMPOSITION: [hero car and colour, sign, rows, calm left 45 percent]. SIGN: [every line]. CARS: [model list, colours, blank plates, no stickers, no people]. SKY AND LIGHT: [time, sun position, cloud]. LOOK: [as above].

## Six skies used
1 golden hour, sun behind camera left, thin gold cirrus. 2 just after sunrise, one pink band of high cloud. 3 blue hour, cobalt to orange, floodlight on. 4 ten in the morning, polarised deep blue, tall cumulus. 5 rain just cleared, dark cloud left, sun from right, wet brick. 6 bird's-eye at 25 m and 50 degrees, golden hour long shadows.

## Still to fix next time
- Add "no neighbouring business signs on the left boundary" (a green sign appeared in 2 and 6).
- Name a hero car in every variation, and say "replace every car from the references".

---

# v3: golden hour, four named cars, cinema set-up (27 Dec 2026, four drafts)

Full prompt text: `Monsoor Motors/Website/Hero Photo 2026-12-27/drafts v3 golden hour four cars/prompt-draft-1.txt`.
References: 1 the approved v2 golden-hour frame (job 5edc2f99) as "the approved frame: keep its place, layout, sky and framing", 2 the sign front-on, 3 the real yard.

## Blocks added to the v2 template
- **CAMERA** as a real kit: ARRI Alexa 65, 35 mm cinema prime at f/8, polariser, low ISO, tripod height, fine natural grain.
- **CARS** each with model code, factory paint name and two or three identifying parts (grille type, roof, wheels).
- **LIGHTING** as a crew would set it: sun as key from behind camera left, a 6 m x 6 m white bounce as fill on the right (one stop), a black flag for windscreen glare, "no lighting equipment visible".
- **BILLBOARD** with its hex colours, "printed matte panel with visible panel joins and fixing screws, lit only by the sun, not glowing".
- **REALISM** as physical detail: metallic flake, orange-peel, panel gaps, brake dust, tyre lettering, worn brick, weathered wall; then the negatives (no waxy or plastic surfaces, no perfect symmetry).

## Still to fix next time
- Add "no reflection of the billboard or any lettering in the car paint or glass": all four drafts put scrambled orange sign reflections on bonnets and roofs.

---

# v4: full yard, two aligned rows (27 Dec 2026)

Concept and layout: `Monsoor Motors/Website/Hero Photo 2026-12-27/drafts v4 full yard/SHOT-CONCEPT-v4.md`.

## New blocks that worked
- **ALIGNMENT**: "every car parked nose-out at the same angle, parallel to its neighbours, front bumpers on one straight line, an equal gap of about 80 centimetres, front wheels straight, no car overlaps or is skewed". Rows came out straight in both takes.
- **RIGHT ROW / LEFT ROW** as numbered lists from nearest to furthest, each car with model, paint and two identifying parts.
- **Camera on the aisle centre line** gives the V of two rows leading to the office.

## What did not work
- A **REFLECTIONS** block ("no reflection of the billboard, no orange patches, no lettering on any car") was ignored because reference image 1 already had those patches. Faults in a reference are copied. Clean the reference first, or leave it out.
- A whole-image **edit pass** removed the patches but garbled the billboard's small lines and made the texture painterly. Use the edit only as a patch source: blend the fixed areas back into the original with a feathered mask.

---

# v5: graded look, plate frames, seamless billboard, model comparison (27 Dec 2026)

References: 1 the cleaned v4 frame (upload a5b41f53), 2 the sign front-on, 3 a drawn Monsoor plate frame (upload d9b88c84).

## Blocks added
- **NUMBER PLATES**: blank white plate in "the dealer plate frame from image 3: slim navy surround, MONSOOR MOTORS in small white capitals along the bottom edge, same on every car".
- **BILLBOARD**: "one single seamless smooth panel: no panel joins, no seams, no vertical lines, no screws".
- **CAMERA**: Sony VENICE 2, ARRI Signature Prime 29 mm at T5.6, polariser, soft graduated ND for the sky.
- **LIGHTING**: sun key, two 6 m bounces, black negative fill for body shape, verandah lights on.
- **COLOUR GRADE**: Kodak 2383 print-film style, warm highlights, clean cool shadows, neutral whites so white cars and the billboard keep true colour; no teal-and-orange, no crushed blacks.
- **DETAIL**: damp brick sheen, drain grate, tyre lettering, calipers, LED headlight structure, gutters, lichen, sagging power lines.

## Model result (same prompt, same references)
- **gpt_image_2_6, quality max, 4k (12 cr): best.** Followed every block: no reflections on cars, seamless billboard, all sign text correct, plate frames. Output 3840x2160.
- **nano_banana_3 (2 cr at 4k, 6.25 cr at 8k):** sharpest and most photographic texture, but keeps painting the billboard onto bonnets and roofs whatever the prompt says. 8K gives 10880x6120.
- **nano_banana_pro request (4 cr):** ran as nano_banana_2; garbled the billboard's small lines.
- Rule for this shot: use GPT Image max for the final; use nano_banana_3 only for quick layout drafts.
