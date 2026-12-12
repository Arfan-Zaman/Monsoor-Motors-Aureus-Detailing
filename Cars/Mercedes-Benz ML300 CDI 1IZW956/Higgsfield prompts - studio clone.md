# Mercedes-Benz ML 300 CDI 1IZW956: studio clone notes

- Listing (read 12 Dec 2026): 2009 Mercedes-Benz ML 300CDI (4x4) W164, $10,990 excl. govt charges, stock no. 109, 187,409 km, black, 3.0L turbo diesel V6, automatic, 4MATIC, 5 seats. 6-month parts and labour warranty included in the advertised price.
- Model: `gpt_image_2_6`, high, 2K, 4:5, PNG, 2 credits per frame. Folder `efcfe4d8-0cbc-4304-b008-bc02d73f9541`.
- Room reference (image 2, room only): MG ZS hero job `733c2582-b2e0-4b75-ad89-7cd08cee35a8`.
- Real photos uploaded: 13 (hero angle) `6d42445d-66c3-4e17-9ba3-8b4e325b3d3d`, 12 `1008190a-1ef3-40a3-99f4-82fc961cadc1`, 13 front close-up `3fb507ed-fe91-4cfd-8b4e-cc444163f562`.

## Real details to keep (from photo 13)
Solid black paint; slightly cloudy, off-white headlight lenses; three-bar grille with large star, small star badge on the bonnet; two bonnet vents; round chrome-ringed fog lights; black mesh lower grille; silver skid plate; hairline split in the front bumper beside the plate holder; silver five-twin-spoke alloys with brake dust and dull brown discs; silver mirror caps; weather shields; chrome lower-door strip; aluminium side steps with black dots; silver roof rails; tinted rear glass. Rear: "ML 300 CDI" left, "4MATIC" right, twin exhaust tips, silver rear skid plate, "DIESEL MOTORS" sticker at the top of the rear glass.

## Jobs
| Frame | Job | Result |
|---|---|---|
| Hero v1 (prompt-01-hero.txt) | 2d90713a | rejected: headlights too yellow, paint flat grey-black |
| Hero v2 (edit of v1: headlights and paint matched to real photo) | a1ba3896 | good, bumper split missing |
| Hero v3 (edit of v2: real hairline bumper split added) | fa8a3f96 | keep. `Generated/01_hero_raw.png`; `01_hero.png` = white balance only (wall measured R130 G129 B127, gains 0.987/0.998/1.015) |

| Hero v3 | - | **rejected by owner 12 Dec**: "not looking real as real photo" (glossy mirror floor, flat CG light). Moved to `Generated/Rejected/` |
| Option A: edit of real photo 13, car kept as shot, only surroundings changed to a studio (matte dark floor, overhead softbox) 4:3 | 532867f1 | `Generated/hero_option_A_real-car-kept.png` |
| Option B: new studio photograph, 70mm from 9 m, matte dark floor, softbox reflections, grain 4:5 | 47d9c132 | `Generated/hero_option_B_studio-camera.png` |

Lesson: for a real-photo look use a matte dark floor (no mirror reflections), one overhead softbox with its reflection in the paint, wall falloff, grain and vignette; say "unretouched camera photograph", "no CGI smoothness".

Owner picked **B** on 12 Dec 2026. Set made in that style (prompts in `prompts-02-set.md`, hero B job as image 2):

| Frame | Real photo | Job |
|---|---|---|
| 02 front | 14 (c5a8ab97) | 9267be17 |
| 03 rear-left three-quarter | 18 (43510e41) | 6aba6249 |
| 04 rear | 10 (b4b393d6) | 0a3c1f6c |
| 05 side | 17 (ad899344) | 67066558 |
| 06 dashboard (edit of real photo, windows only) | 03 (1b1cc1a7) | b790efb1 rejected (passenger bolster drawn cracked; real one is only a dull rubbed patch) -> 992046ed keep |
| 07 rear seats (edit of real photo, windows only) | 09 (929088a6) | c816056c |
| 08 odometer | 05 | real photo, `Tools/car_photo_natural.py` only |
| hero cut-out | - | fc6fe31f |

Note: real dashboard photo 03 shows an "Auxiliary battery malfunction" message in the instrument display; it is kept in frame 06, not removed.
