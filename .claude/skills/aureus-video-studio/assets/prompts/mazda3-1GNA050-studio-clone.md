# Mazda 3 sedan, WA 1GNA·050: studio clone prompts (Higgsfield)

Monsoor Motors sale listing. Written 30 Nov 2026 from the 12 real yard photos in
`Monsoor Motors/Cars/Mazda 3 1GNA050/` (WhatsApp Image 2026-11-09 at 8.01.xx AM).
Same method as the Lexus and Elantra studio sets: the real photo goes in, the same car
comes out on our grey studio set, nothing about the car changes.

## How to run each prompt

| Setting | Value |
|---|---|
| Model | `gpt_image_2_6` (GPT Image 2.6), quality high, 2K |
| Aspect | 4:5 (it is cropped to 1080×1350 for the posts) |
| Image reference 1 | the real photo named in the shot (always) |
| Image reference 2 (exterior shots with a plate) | `8.01.27 AM.jpeg` (sharpest plate) |
| Higgsfield folder | Monsoor Motors project → Cars, `folder_id efcfe4d8-0cbc-4304-b008-bc02d73f9541` |
| Cost | about 2.75 credits a frame, 9 frames ≈ 25 credits (check `estimate_image_cost` with the full prompt first) |

Paste the **shot prompt** only (each one is complete on its own). Then run the QC gate
at the bottom before anything is branded. Brand the keepers with
`Tools/car_studio/make_brand_posts.py`. If the generator tidied a flaw away, put it
back with `Tools/car_studio/add_real_flaws.py` or drop the frame.

## The real car (checked against every photo)

- **Car:** facelifted third-generation (BN, 2016–2018) Mazda3 **sedan**, right-hand drive.
- **Paint:** dark charcoal-grey metallic (Mazda's dark grey, slightly warm in sun). Not black, not silver, not blue.
- **Plate:** Western Australia **1GNA·050**: blue characters on white, blue "WESTERN AUSTRALIA" header strip with the WA emblem in the middle. Front frame: white, "WANNEROO [Mazda wing logo] mazda". Rear frame: white, "WANNEROO [Mazda wing logo]".
- **Front:** black grille of thin horizontal bars, chrome "wing" surround that sweeps under both headlights, chrome Mazda wing badge, slim LED headlights with a ring signature, round fog lamps in black pods each with a short horizontal chrome strip above, small round tow-hook cover on the left of the bumper, wide black lower intake.
- **Wheels:** 18-inch gunmetal-grey alloys, 10 thin spokes in 5 pairs, black Mazda centre cap, 5 nuts, black tyres with a low profile. All four the same.
- **Side:** body-colour mirrors and door handles, thin chrome strip along the bottom of the side windows, black B-pillar, black window frames, no side badges.
- **Roof:** one normal-size glass sunroof (seen from inside in `8.01.49 AM (1)`), not a panoramic roof. The roof is hardly visible in the exterior photos, so the prompts tell the generator to keep the roof as the reference shows it.
- **Rear:** chrome Mazda wing badge in the middle of the boot lid, "MAZDA 3" chrome badge on the left, "SKYACTIV TECHNOLOGY" badge on the right, red LED tail lights with clear inner section reaching into the boot lid, rear parking sensors in the bumper, red reflectors with a chrome strip low on each corner.
- **Interior:** light stone (off-white) perforated leather seats, black lower seat sides with red stitching, power driver's seat with memory buttons, black dashboard, floating MZD Connect screen on top of the dash, chrome vent rings, red hazard button between the centre vents, climate panel with chrome-ringed knobs, leather steering wheel with a chrome lower spoke and Mazda badge, chrome-topped auto shifter in a black leather boot, rotary commander knob, light stone armrest, black door cards with light grey inserts, beige headliner, **glass sunroof**, dealer paper mat "YOUR BUSINESS IS APPRECIATED!" in the driver's footwell.
- **Real flaws that must show:** a **Z-shaped split in the driver's seat-cushion leather** (left side, towards the console) with yellow-brown edges; light grime and wear on the driver's seat; **worn, rubbed leather on the steering-wheel rim**; general light road dust on the paint. Nothing else is to be added.

---

## 01 Front (reference: `8.01.27 AM.jpeg`)

```
Edit the reference photo into a professional car-dealer studio listing photo. This is a
real car for sale, so the car itself must stay exactly as photographed; only the
surroundings change.

Keep the car identical, detail for detail: facelifted Mazda3 BN sedan, dark charcoal-grey
metallic paint (not black, not silver, not blue), black horizontal-bar grille with the
chrome wing surround sweeping under both headlights, chrome Mazda wing badge, slim LED
headlights with their ring signature, round fog lamps in black pods with a short chrome
strip above each, the small round tow-hook cover on the left of the bumper, wide black
lower intake, body-colour mirrors. The front number plate must read exactly 1GNA·050:
Western Australia plate, blue characters on white, blue "WESTERN AUSTRALIA" header with
the WA emblem in the centre, in a white frame reading "WANNEROO" with the Mazda logo and
"mazda". Copy the plate character for character from the reference; do not invent,
reorder or restyle any character. Keep the roof exactly as the reference shows it (the real car has one normal-size glass
sunroof; never add a panoramic roof). Keep the real paint condition and light dust, the same
panel gaps, the same wheels and tyres, the same light stone seats visible through the
windscreen. Same camera angle, height and framing as the reference.

New surroundings only: a seamless mid-grey textured concrete wall that curves into a
matching concrete floor, soft diffused overhead studio light with gentle highlights along
the bonnet and roof, a soft contact shadow under the tyres. Replace the yard reflections
in the glass and paint with soft studio reflections. Remove the Monsoor flag, the
building, all other cars, the sky and every sign.

Photoreal, sharp, real paint texture and metallic flake, natural colour, no HDR, no
added gloss, no watermark, no text. 4:5 portrait, whole car in frame.
```

## 02 Side, left profile (reference: `8.01.26 AM.jpeg`)

```
Edit the reference photo into a professional car-dealer studio listing photo of the
same car from the same left-side angle. Only the surroundings change.

Keep the car identical: facelifted Mazda3 BN sedan, dark charcoal-grey metallic paint,
body-colour mirror and door handles, thin chrome strip along the bottom of the side
windows, black B-pillar and window frames, light stone leather seats visible through the
glass, the same slim LED headlight and the same red LED tail light. Wheels: 18-inch
gunmetal-grey alloys with 10 thin spokes in 5 pairs, black Mazda centre caps, 5 nuts,
black low-profile tyres; front and rear wheels the same design. Keep the real paint
condition and light road dust. No side badges.

Remove the black Monsoor flag and its pole that stand in front of the rear wheel and rear
quarter; rebuild the hidden rear wheel, tyre, wheel arch and quarter panel to match the
visible car exactly (same wheel as the front, same paint), with nothing invented.

New surroundings only: seamless mid-grey textured concrete wall curving into a matching
concrete floor, soft diffused overhead studio light, a soft shadow under the car. Replace
the yard reflections in the doors and windows with soft studio reflections. Remove the
other cars, the billboard and signs, the sky, the paper on the ground.

Photoreal, sharp, real paint texture and metallic flake, natural colour, no HDR, no
watermark, no text. 4:5 portrait, whole car in frame with space above and below.
```

## 03 Front three-quarter, right side (reference: `8.01.27 AM (1).jpeg`)

```
Edit the reference photo into a professional car-dealer studio listing photo, same
right-front three-quarter angle, same camera height. Only the surroundings change.

Keep the car identical: facelifted Mazda3 BN sedan, dark charcoal-grey metallic paint,
black horizontal-bar grille with chrome wing surround, chrome Mazda badge, slim LED
headlight with ring signature, round fog lamp in a black pod with a chrome strip,
body-colour mirror and door handles, thin chrome strip under the side windows, black
B-pillar, light stone leather seats visible through the glass. Wheels: 18-inch
gunmetal-grey alloys with 10 thin spokes in 5 pairs, black Mazda centre caps, black
low-profile tyres. If the front plate is visible it must read exactly 1GNA·050 (WA plate,
blue on white, white "WANNEROO mazda" frame), copied from reference image 2; if it is too
side-on to read, keep it as it is in the reference and do not invent characters. Keep the
roof exactly as the reference shows it (one normal-size glass sunroof, never a panoramic
roof). Keep the real paint condition and light road dust.

New surroundings only: seamless mid-grey textured concrete wall curving into a matching
concrete floor, soft diffused overhead studio light, soft contact shadow under the tyres,
soft studio reflections in paint and glass. Remove the Monsoor flag, the blue fence, the
other cars, the shade structures, the sky and all signs.

Photoreal, sharp, real paint texture and metallic flake, natural colour, no HDR, no
watermark, no text. 4:5 portrait, whole car in frame.
```

## 04 Rear (reference: `8.01.28 AM (2).jpeg`)

```
Edit the reference photo into a professional car-dealer studio listing photo of the same
car from the same rear angle. Only the surroundings change.

Keep the car identical: facelifted Mazda3 BN sedan, dark charcoal-grey metallic paint,
chrome Mazda wing badge in the centre of the boot lid, chrome "MAZDA 3" badge on the
left of the boot lid, "SKYACTIV TECHNOLOGY" badge on the right, red LED tail lights with
a clear inner section reaching into the boot lid, rear parking sensors in the bumper, red
reflectors with a short chrome strip low on each bumper corner, the small round cap low
on the bumper, body-colour mirrors. The rear plate must read exactly 1GNA·050: Western
Australia plate, blue characters on white, blue "WESTERN AUSTRALIA" header with the WA
emblem, in a white frame reading "WANNEROO" with the Mazda logo. Copy it character for
character; do not invent or restyle any character. Keep the light stone seats and
headrests visible through the rear window, the real paint condition and light dust.

Remove the Monsoor flag on the left and anything it covers is rebuilt to match the car
exactly. New surroundings only: seamless mid-grey textured concrete wall curving into a
matching concrete floor, soft diffused overhead studio light, soft shadow under the car,
soft studio reflections in the paint and rear window instead of the street. Remove the
other cars, the buildings, the signs, the light poles and the sky.

Photoreal, sharp, real paint texture and metallic flake, natural colour, no HDR, no
watermark, no text. 4:5 portrait, whole car in frame.
```

## 05 Cabin through the driver's door (reference: `8.01.30 AM (1).jpeg`)

```
Edit the reference photo into a professional car-dealer interior listing photo, same
view through the open driver's door. Keep everything inside the car exactly as
photographed, because the condition must be shown honestly; improve only the light and
the view outside.

Keep identical: right-hand-drive Mazda3 BN cabin; light stone (off-white) perforated
leather driver's seat with black lower sides, red stitching and power seat switches on
its side; the Z-shaped split in the seat-cushion leather and the light grime and wear on
the seat exactly as in the photo; black leather steering wheel with chrome lower spoke
and Mazda badge, its rim leather worn as in the photo; floating screen on top of the
dash; chrome vent rings; chrome-topped shifter in a black leather boot; black door card
with light grey insert, chrome door handle and black window-switch panel; the white
dealer paper mat "YOUR BUSINESS IS APPRECIATED!" with shoe prints in the footwell; the
sill, the door seal and the compliance stickers on the B-pillar.

Change only: even, soft daylight with no harsh sun patches or hard shadows; no window
glare; the open door's outer skin and the body around the door opening stay dark
charcoal-grey metallic; through the windscreen and windows show a plain pale grey studio
instead of the car yard; the ground below the door becomes the same grey concrete studio
floor. Remove the other cars and the brick paving.

Photoreal, sharp, real leather grain and perforation, natural colour, no HDR, no
watermark, no added text. 4:5 portrait.
```

## 06 Dashboard (reference: `8.01.49 AM.jpeg`)

```
Edit the reference photo into a professional car-dealer interior listing photo, same
view of the dashboard from behind the front seats. Keep the interior exactly as
photographed; change only the light and the view outside.

Keep identical: right-hand-drive Mazda3 BN dashboard in black with the floating screen
on top, the small black object on the passenger side of the dash top exactly where it
is, chrome-ringed vents, red hazard button between the centre vents, climate panel with
chrome-ringed knobs, instrument cluster with a central analogue dial; leather steering
wheel with chrome lower spoke, Mazda badge, buttons on both spokes, and its worn rim
leather; chrome-topped shifter in a black leather boot, rotary commander knob and the
buttons around it; light stone perforated leather front seats with their real wear;
black door card with light grey insert and chrome handle; rear-view mirror; the dealer
paper mat in the driver's footwell.

Change only: even, soft daylight with no harsh sun patches; through the windscreen and
side windows show a plain pale grey studio instead of the car yard, cars and buildings;
no reflections of the yard in the glass or mirror.

Photoreal, sharp, real leather and plastic texture, natural colour, no HDR, no
watermark, no added text. 4:5 portrait.
```

## 07 Driver's seat, close (reference: `8.01.47 AM.jpeg`)

```
Edit the reference photo into a professional, honest car-dealer interior detail photo of
the driver's seat. Keep everything exactly as photographed; change only the light.

Keep identical: light stone (off-white) perforated leather driver's seat with black
lower side and red stitching; the Z-shaped split in the leather on the left of the seat
cushion with its yellow-brown edges, same size, shape and position; the light grime,
creases and wear on the cushion and bolster; the centre console with the light stone
armrest, chrome-topped shifter in its black leather boot, rotary commander knob and
buttons; the leather steering wheel with chrome lower spoke and its worn, rubbed rim; the
seat-memory buttons on the seat side; the red seat-belt buckle.

Change only: replace the hard sun patches and dark shadows with even, soft daylight so
the whole seat, including the split, is clearly visible. Do not repair, hide, shrink or
soften the split or the wear.

Photoreal, sharp, real leather grain and perforation, natural colour, no HDR, no
watermark, no text. 4:5 portrait.
```

## 08 Rear seats (reference: `8.01.30 AM.jpeg`)

```
Edit the reference photo into a professional car-dealer interior listing photo, same
view of the rear seats through the open rear door. Keep the interior exactly as
photographed; change only the light and the view outside.

Keep identical: light stone (off-white) perforated leather rear bench with black lower
edge and red stitching, the red seat-belt buckles, the backs of the front seats with
their light stone headrests and black seat backs, black door card with light grey insert
and chrome handle on the far door, the dark carpet, the door sill and seal, and every
real mark on the seats.

Change only: even, soft daylight with no harsh sun patches or hard shadows; through the
windows show a plain pale grey studio instead of the car yard and the red car.

Photoreal, sharp, real leather grain and perforation, natural colour, no HDR, no
watermark, no text. 4:5 portrait.
```

## 09 Sunroof (reference: `8.01.49 AM (1).jpeg`)

```
Edit the reference photo into a professional car-dealer interior listing photo, same
upward view of the sunroof and cabin from the back seat. Keep the interior exactly as
photographed; change only the light and the views outside.

Keep identical: beige headliner, the glass sunroof with its black surround and handle,
the overhead console with two map lights and the airbag label, rear-view mirror, light
stone leather front headrests and black seat backs, black dashboard with the floating
screen and chrome vents, steering wheel, chrome-topped shifter and console.

Change only: through the sunroof show clear, soft blue daylight sky with no buildings;
through the windscreen and side windows show a plain pale grey studio instead of the car
yard, signs and cars; even, soft light inside.

Photoreal, sharp, real fabric and leather texture, natural colour, no HDR, no watermark,
no text. 4:5 portrait.
```

---

## QC gate (do this for every frame before branding)

Put each result next to its real photo at full size and check:

- [ ] **Plate** reads 1GNA·050, character for character, with the WA header and the "WANNEROO" frame. A wrong plate means the frame is regenerated or dropped, never fixed by eye.
- [ ] **Paint** is the same dark charcoal grey (not black, blue or silver).
- [ ] **Wheels:** 10 thin spokes in 5 pairs, gunmetal, black Mazda cap, on all visible wheels.
- [ ] **Lights and badges:** LED headlights with ring signature, fog lamps with chrome strip; rear "MAZDA 3", wing badge, "SKYACTIV TECHNOLOGY", LED tail lights, sensors, reflectors.
- [ ] **Body:** chrome window strip, body-colour mirrors and handles, no new body kit, spoiler, tint or badges.
- [ ] **Sunroof:** the real car has one normal-size glass sunroof (not a panoramic roof). If a frame shows the roof, the sunroof must be there, the same size; if the roof is not visible, nothing is drawn.
- [ ] **Interior:** light stone leather with black sides and red stitching, floating screen, chrome-topped shifter, commander knob, dealer paper mat.
- [ ] **Flaws still there:** the Z-shaped split in the driver's seat cushion, the wear on the driver's seat, the worn steering-wheel rim. If any was tidied away, put it back with `add_real_flaws.py` or drop the frame.
- [ ] **Nothing invented:** no extra damage, no other dealer or finance signs, no text.
- [ ] **Sharp at full size** with real texture.
