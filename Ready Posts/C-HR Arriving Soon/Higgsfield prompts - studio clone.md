# C-HR Hybrid flyer: studio frames from the yard photos (11 Dec 2026)

Model `gpt_image_2_6`, high, 2K, 4:3, 2 credits a frame. Filed in the Higgsfield Monsoor Motors > Cars folder.
Room reference: MG ZS hero job `733c2582-b2e0-4b75-ad89-7cd08cee35a8` (pearl frame); the pearl frame `acf7825f` then served as room/camera/framing reference for the other two so all three match.
Flyer crops: same crop size for every car (`flyer_crop.jpg` in each car's `Generated/`), made with a 2150x1162 box.

| Car | Final job | Notes |
|---|---|---|
| Pearl white G | acf7825f-9ffb-46fb-a7ba-005755bbc760 | refs: yard photos 01, 13, 02 + room |
| Bruno two-tone | 8f7f730e-a80e-4e09-855a-2f2bbc4cf920 (final; see wheel and paint notes) | v1 621ebe93 had bright silver wheels (real: dark smoked gunmetal), fixed in 17d9c3ed; that one added a Toyota badge on the front bar. The real Bruno has NO front badge, only a smooth brown bar; removed in 9b46ecca |
| Black Mode-Nero | 4d1c979e-6bd1-4d60-b5f9-a5a9ad3c5e44 (edits of c1506207: lip 7a300602, sticker 4d1c979e) | refs: yard photos 01, 03, 02 + pearl frame |

Lessons: check wheels and the front badge against the real photos at full size; the model adds a Toyota emblem by default.
Credits: 10 (five frames).

## Body-kit check and edits (11 Dec 2026, 4 credits)
Each car compared part by part, real yard close-up against the generated frame. Close-up references uploaded from `Reference close-ups/`.
- Pearl white: Modellista lip (black lower section, chrome strip), mesh, gill vents, two-tone wheels, weather shields all match. No edit.
- Black Mode-Nero: LED strips were at the outer lip corners; real ones sit in the lip directly under each fog light. Fog lights were halogen; real are LED. Fixed in 7a300602 with `black-lip-left/right.jpg`.
- Bruno: real car has no round fog lights (plain gloss black pockets) and a thicker, deeper brown V bar. Fixed in 6b9360c9 with `bruno-lower-front.jpg`, `bruno-front-bar.jpg`.
- Shades: pearl white and the bruno chocolate-brown metallic checked by eye against daylight photos (yard photos have a blue overcast cast, so numbers mislead). Match.
Total credits for the flyer images: 14.
- Black bonnet sticker (2 credits, job 4d1c979e): the model had made a big chrome "Mode-Nero" script above the near (car's right) headlight. The real one is a thin white script decal with a small boxed TRD badge on the car's LEFT side, i.e. above the far headlight in this front-left view. Refs `black-bonnet-sticker.jpg`, `black-sticker-position.jpg`. Total for the flyer images now 16 credits.
- Bruno wheels and brown (4 credits): the brown looked flat and plastic and the wheels flat satin. First edit 1bc08ae1 overshot (bronze-orange paint, bright silver wheels). Second edit 8436b520 toned down: dark chocolate metallic with flake and copper glint on edges only; wheels dark smoked gunmetal with metallic sheen. Refs `bruno-wheels.jpg`, `bruno-roof-1/2.jpg`. Lesson: ask for "dark" and "only a thin glint" or the model goes too bright. Total for flyer images now 20 credits.
- Bruno wheels and paint, round 2 (owner said not right; 4 credits): Toyota release (global.toyota/jp/newsroom/toyota/25556484.html) shows the black-painted wheels are Mode-Nero only; Mode-Bruno keeps the standard G 18-inch wheel, same as the pearl G. Brightened yard photos confirm. Paint is Brown Mica Metallic: in a reflection-free crop it is a muted cocoa brown with a grey metallic sheen, much less warm than "chocolate". Steps: 2a4a8ac3 got the wheels right (copied from pearl frame acf7825f + real wheel crop) but glittery orange paint; local recolour attempts failed (blocky artefacts); pasted 2a4a8ac3 wheels onto 8436b520's smooth paint locally, uploaded that composite, then 8f7f730e changed only the colour using a real paint swatch (`bruno-paint-swatch.jpg`). Lesson: give the model a clean swatch of the real paint, not words; real "brown" was far greyer than any description. Total for the flyer images now 24 credits.
- Headlights, all three (6 credits): the model drew "jewel" lamps (busy chrome, one big projector with a blue ring, LED dot rows). Real 2019 C-HR G LED lamp (`real-headlight.jpg`, from pearl yard photos 13 and 01): dark smoked interior, small cluster of LED units at the outer end, fine LED segment row along the TOP edge, slim chrome boomerang trim at the bottom, clean clear lens. Edits 18c84aec (pearl), 0cb8f87d (Bruno), cf813d16 (black). The black edit garbled the bonnet sticker, so for all three only the headlight areas were pasted (lamp-shaped masks, local) onto the approved frames; raw edits kept as `headlight_edit_raw.png`. Lesson: when only one part changes, paste that part locally so approved details are never re-drawn. Total for the flyer images now 30 credits.

## Switch to the real auction studio photos (11 Dec 2026, 12 credits)
- Pearl and black now use their real auction studio photos; the Bruno has no auction photo, so it keeps its studio frame.
- White balance fixed locally with `Tools/awb_fix.py` from the neutral studio wall: pearl had a warm/yellow cast (70% correction kept a natural pearl white), black was near neutral.
- Upscaled to 4K with Higgsfield bytedance upscale: pearl ddc050a3, black ed7659c1 (4 credits). Files in each car's `Auction studio/`.
- Tried outpaint to 16:9 to fit the old 2:1 boxes (8b28710c, 3a72bce0, 4 credits) and upscales of those (c62f02e4, 13fd68eb, 4 credits): wasted. Outpaint redrew the black car as a side view (never use outpaint on a real car photo). Fixed instead by changing the flyer photo boxes to 1.40:1 so the real photos fit whole.
- Black bonnet sticker is too small in the auction photo to read; the upscaler made it blocky, invisible at flyer size.
- Bruno real auction photos (sent 11 Dec, 10 photos, `Cars/.../Bruno.../Auction studio/bruno-auction-01..10.jpg`). Flyer uses 03 (front-right three-quarter; faces the other way from the pearl and black, not mirrored because mirroring a real car flips badges and steering). AWB near neutral (gains within 2%), 4K upscale a26cf842 (2 credits). The tiny HYBRID door badge comes out as garbled letters at 4K; invisible at flyer size. Photo 01 is a front-left thumbnail, only 170x135. The real auction photo also shows the Bruno has round fog lights (the generated frame wrongly removed them; that frame is no longer used). All three cards now use real photos; the generated studio frames are kept only as archive.
