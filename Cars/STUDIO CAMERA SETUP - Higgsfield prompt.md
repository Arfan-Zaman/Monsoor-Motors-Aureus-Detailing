# Car studio shoot on Higgsfield: full camera setup and prompt brief

Paste the brief below (from "BRIEF START" to "BRIEF END") into Claude with the Higgsfield connector on. Fill in the three lines marked `<< >>` first.
Built from what Arfan has approved and rejected so far (HiAce 9 Dec, Kluger 10 Dec, Civic 11 Dec, C-HR 15 Dec 2026).

---

## BRIEF START

You are shooting a real stock car for **Monsoor Motors** in our studio, using the Higgsfield connector. The result must look like a professional car photographer shot it on a real camera in a real studio. It must not look like AI, a 3D render or a cut-out pasted on a backdrop.

**Car:** << make, model, year, colour, plate >>
**Real photos:** << attach or give the folder in `Cars/` >>
**Output:** << stills / short video / both >>

### 1. Before you spend any credits
1. Load the `aureus-video-studio` skill. Pass `folder_id` on every generation: Monsoor project `fede0767-fd25-4fc1-b998-cf207b85dba4`, Cars subfolder `efcfe4d8-0cbc-4304-b008-bc02d73f9541`.
2. Look at every real photo up close. Write a short part list: body colour and finish, grille, badges, headlights, tail lights, wheels (design, colour, tyre brand if visible), mirrors, roof, body kit, interior trim. List **only the marks that are really there**, with their exact place and size. Say which panels are clean.
3. Give me the shot list, the model you will use and the total credit cost (`estimate_image_cost` / `estimate_video_cost`). Wait for my OK.
4. Generate the **hero shot first** and show it. Only after I approve it, make the other angles with the hero as a reference, so light and studio match across the set.

### 2. The studio (same in every shot)
- Our **grey concrete studio**: smooth, matte, mid-grey polished-concrete floor; a slightly darker grey concrete wall behind. The line where the wall meets the floor is visible behind the car, straight and level. Not the navy and orange background.
- Empty room: no props, no logos, no people, no text.
- The car stands on the floor with a real **contact shadow** under each tyre and a soft, dark shadow under the body. A faint, blurred floor reflection only, not a mirror.
- Pass a clean grey studio frame (room only, no car) as image reference 2.

### 3. Camera (write it into every prompt)
Full-frame camera on a tripod, tethered. Camera **level** (no tilt), **vertical lines straight**, no wide-angle distortion.

| Setting | Value |
|---|---|
| Aperture | f/8 to f/11: whole car sharp from front bumper to rear |
| ISO | 100 |
| Shutter | 1/125 s on strobes (tripod) |
| White balance | 5600 K, locked, the same for every shot |
| Polariser | Circular polariser on the lens to cut glare on the windscreen and side glass |
| Focus | One-third into the car, tack-sharp everywhere, no shallow depth of field |
| Format | 3:2 or 4:5 for sale posts, 9:16 for stories and reels; 4K output |

### 4. The angles (hero first)

| # | Shot | Lens | Camera height | Distance | Notes |
|---|---|---|---|---|---|
| 1 | **Hero: front three-quarter** (driver side) | 50 mm | 1.2 m | ~8 m | Car fills about 70% of frame width. Front wheels turned slightly so the rim face shows toward camera. |
| 2 | Rear three-quarter (opposite side) | 50 mm | 1.2 m | ~8 m | Mirror of the hero. Tail lights on. |
| 3 | Side profile | 85 mm | 0.9 m (wheel-hub to door-handle height) | ~10 m | Exactly square to the car, both wheels round, not oval. |
| 4 | Front straight on | 85 mm | 1.0 m | ~7 m | Centred on the badge, headlights on low. |
| 5 | Rear straight on | 85 mm | 1.0 m | ~7 m | Centred on the badge. |
| 6 | Wheel and tyre detail | 100 mm | wheel-hub height | 2 m | Rim, brake, tyre wall, tread. |
| 7 | Headlight / badge detail | 100 mm macro | at the part | 1 m | Real texture of the lens and chrome. |
| 8 | Dashboard (if interior is in the photos) | 24 mm | from behind the front seats, centred | in car | Steering wheel, screen, gear selector; keep the real trim. |
| 9 | Front seats | 35 mm | through the open driver door | in car | Real fabric or leather grain, real wear only. |
| 10 | Boot | 35 mm | 1.3 m, looking in | 1.5 m | Boot open, floor visible. |

Optional, only if I ask: a low hero at 0.5 m height, 35 mm, for an ad (more dramatic, more distortion).

### 5. Lighting (describe it this way in the prompt)
- **Key:** one very large overhead softbox (light ceiling, about 4 × 8 m) straight over the car. It draws one smooth, soft highlight along the bonnet, roof and boot.
- **Sides:** two tall strip softboxes, one each side, angled at about 45°. They draw long, clean highlight lines down the doors and show the body shape.
- **Rim:** two hard rim lights behind the car, low, to separate the roof line and rear edges from the wall.
- **Fill:** soft, low white bounce in front to open the shadows in the grille and wheel arches.
- **Wall:** gentle light gradient on the wall, a little brighter behind the car, darker toward the corners.
- Neutral 5600 K everywhere. No coloured gels, no neon, no lens flare, no haze.
- Tyres matte black, not glossy. Glass dark with soft reflections of the softboxes, not mirror-white.

### 6. The car must match the real one exactly
- "A real, unretouched studio photograph of the **exact car in image 1**, same condition. Do not make it better or worse."
- Same paint colour and finish, same wheels, badges, grille, lights, kit and trim. No added parts, no different wheels, no restyled bumpers.
- Each real mark is named with its place and "same small size, add nothing else". Never words like *scuffed, faded, dull*: the model overdoes them.
- Number plate: blur it for social posts unless I say keep it.

### 7. Realism and sharpness lines (put in every prompt)
"Shot on a full-frame camera, 50 mm lens, f/8, ISO 100, tripod, level camera, straight verticals. Tack-sharp focus across the whole car, fine detail, real texture of the paint, rubber, glass, chrome and concrete. Real studio light, natural reflections, natural contact shadows. No smoothing, no blur, no CGI or render look, no plastic paint, no cut-out edges, no text, no watermark."

Change the lens and height to match each angle in the table.

### 8. Prompt template (hero)
> A real, unretouched professional studio photograph of the exact [YEAR MAKE MODEL] in [COLOUR] from image 1, same condition, nothing changed. Front three-quarter view from the driver side, front wheels turned slightly toward camera. The car stands in the empty grey concrete studio from image 2: matte mid-grey polished-concrete floor, darker grey concrete wall, the wall-floor line straight and level behind the car. Camera: full-frame, 50 mm lens, 1.2 m high, about 8 m away, level, straight verticals, f/8, ISO 100, 5600 K, circular polariser. The car fills about 70% of the frame width, centred, with even space around it. Lighting: one huge overhead softbox drawing a smooth highlight along bonnet and roof, two tall strip softboxes at 45° each side drawing long highlight lines down the doors, low rim lights behind, soft front fill; neutral white light, gentle gradient on the wall. Real contact shadows under each tyre, faint soft floor reflection. Details that must match image 1: [PART LIST]. Real marks: [MARK, PLACE, "same small size"]; all other panels clean. Tack-sharp across the whole car, real texture of paint, rubber, glass, chrome and concrete. No smoothing, no blur, no CGI look, no cut-out edges, no props, no people, no text, no watermark.

### 9. Video (only if asked)
- Start from the approved hero still as the first frame. 24 fps, locked 5600 K, no colour grade.
- One camera move per clip, slow and physical: a slow dolly arc of about 30° around the front three-quarter; a slow push-in toward the grille; a slider move past the wheel; a slow overhead crane down the bonnet. A tiny handheld breathing is fine.
- No zoom punches, no flashes, no speed ramps, no spinning car, no camera flying through the car.
- The car does not change shape, colour or badges during the move. Reject clips with morphing wheels, badges or lights.
- Vary clip lengths (2 s details, 4–5 s hero moves) when cutting.

### 10. Check before you show me
- Look at each image at full size and crop the badge, wheel and a headlight. Say if anything is soft or wrong.
- Compare part by part with the real photos. If a part is wrong, fix it with a masked edit on that part only, not a full regeneration.
- White balance only afterwards (`Tools/studio_grade.py` default). No contrast, saturation or clarity grade.
- Save finals in the car's folder in `Cars/`, log every generation in `.claude/skills/aureus-video-studio/assets/GENERATION-LOG.md`, and tell me which Higgsfield folder each file went to.

## BRIEF END
