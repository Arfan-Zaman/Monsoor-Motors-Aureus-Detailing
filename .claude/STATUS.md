# Status


## 13 Dec 2026 — Mercedes reel published, photo post scheduled
- **Did:** owner asked to post the reel now with the same Facebook music as the HiAce reel, and the photos tomorrow. HiAce reel music is "Inappropriate" by Mark Rudin (Facebook library). Published the Mercedes reel at 12:50 am Sun 13 Dec Adelaide time (10:20 pm Sat Perth) with that track, a silent upload copy (8.7 MB), the caption with the Book Now link, auto captions off, shared to the Page story; Facebook said no copyright issues. Scheduled the nine-card photo post for Sun 13 Dec 2026, 9:30 pm Adelaide (7:00 pm Perth); first set for Mon 14 by mistake, then moved to Sunday. Boost declined.
- **Files:** this file, playbook; `Mercedes-reel-upload.mp4` (local only).
- **Next:** check the reel and the 9:30 pm post went out. Still open: battery warning check, which scheduled posts to delete, merge to main, Civic warranty.

## 13 Dec 2026 — Mercedes: Editorial (v8) card set and new reel
- **Did:** owner picked option D, then asked for a navy shade at the top and the hero name as a glowing orange outline. Built the template as a tool, rendered nine cards, built a new reel animation (push-in, name rises behind the car, price counts up, chips pop, digits land on the end card) with the CC0 music and effects.
- **Files:** `Tools/car_sale_cards_v8.py`, `Tools/car_sale_reel_v8.py`, `Cars/Mercedes-Benz ML300 CDI 1IZW956/cards.json` (hero_name, hero_sub, stock, per-card v8 overrides), `Final - Ready to Post/` (01 to 09, contact sheet, reel mp4s local only), `Music/`.
- **Next:** owner approves; then schedule. Still open: battery warning check, which scheduled posts to delete, merge to main, Civic warranty.

## 13 Dec 2026 — Mercedes: template options round 2 (modern fonts)
- **Did:** owner asked for a better font and modern designs. Display fonts copied from the canvas-design skill into `Brand Kit/00 Fonts/Display (OFL)/` (Big Shoulders, Bricolage Grotesque, Instrument Sans, Geist Mono; all OFL, nothing downloaded). Rendered D Editorial, E Bento tiles, F Night glass. Listing re-read: unchanged ($10,990, $53 per week*, 187,409 km, stock 109).
- **Files:** `Cars/Mercedes-Benz ML300 CDI 1IZW956/Template options/` (options_D_E_F.jpg, option_D/E/F.jpg, render_options_v2.py), `Brand Kit/00 Fonts/Display (OFL)/`.
- **Next:** owner picks; build as `Tools/car_sale_cards_v8.py` plus slide cards and reel animation. Note: these fonts are outside the brand guide (Montserrat); owner asked for the change.

## 13 Dec 2026 — Mercedes: three bold template options for the owner's pick
- **Did:** owner asked for a new bold template and animation. No new design skills in the skills catalogue; used the installed brand and motion design skills. Rendered three hero options on the Mercedes (brand colours, Montserrat): A Power slab, B Name behind the car, C Weekly price.
- **Files:** `Cars/Mercedes-Benz ML300 CDI 1IZW956/Template options/` (options_A_B_C.jpg, option_A/B/C.jpg, render_options.py).
- **Next:** owner picks one; build it as `Tools/car_sale_cards_v8.py` with slide cards and a new reel animation. C uses "$53 per week*": confirm the finance wording first.

## 12 Dec 2026 — Mercedes ML 300 CDI 1IZW956: studio set, v7 cards and caption done
- **Did:** owner picked hero B (matte floor, softbox, grain). Made front, rear-left, rear, side, dashboard, rear seats in that style; dashboard redone once (passenger bolster had been drawn cracked; real one is a dull rubbed patch). Odometer is the real photo, natural adjustment only. Built nine v7 cards and the caption. Not scheduled or posted.
- **Files:** `Cars/Mercedes-Benz ML300 CDI 1IZW956/` (`Generated/`, `cards.json`, `prompts-02-set.md`, `Final - Ready to Post/01-09 + caption.txt`), GENERATION-LOG, playbook.
- **Next:** owner to check the "Auxiliary battery malfunction" message seen in real dashboard photo 03. Owner's OK on the set, then schedule. Still open: which scheduled posts to delete; merge branch into main; Civic warranty.

## 12 Dec 2026 — Mercedes ML 300 CDI: two new studio heroes for the owner's pick
- **Did:** owner asked for the studio after all, but it must read as a real photo. Made two options (4 credits): A keeps the real car from photo 13 and changes only the surroundings; B is a new studio shot with matte dark floor, softbox reflections, grain. Hero v3 moved to `Generated/Rejected/`.
- **Files:** `Cars/Mercedes-Benz ML300 CDI 1IZW956/Generated/hero_option_A_real-car-kept.png`, `hero_option_B_studio-camera.png`, notes file, GENERATION-LOG.
- **Next:** owner picks A or B, then the other angles in that style (about 16 credits; about 44 left), cards, caption.

## 12 Dec 2026 — Mercedes ML 300 CDI: studio hero rejected, switched to real photos
- **Did:** owner said the generated studio hero does not look like a real photo. Stopped generating. New tool `Tools/car_photo_natural.py` adjusts the real photos only (white balance from neutral pixels, black point, highlight roll-off, saturation x0.88; no sharpening, no AI). Ran it on photos 13, 18, 03, 17; plates blurred on 13 (boxes still too wide, tighten).
- **Files:** `Tools/car_photo_natural.py`, `Cars/Mercedes-Benz ML300 CDI 1IZW956/Adjusted/`.
- **Next:** owner's OK on the real-photo look, then all 18 photos, tight plate blur on every photo, v7 cards and caption. List `car_photo_natural.py` and `hf_put.py` in playbook section 5.

## 12 Dec 2026 — Mercedes-Benz ML 300 CDI 1IZW956: studio hero made, waiting for OK
- **Did:** unzipped the 18 yard photos, read the listing ($10,990, 187,409 km, stock 109, 6-month warranty). Made the studio hero from real photo 13 (three passes, 6 credits): v1 rejected (headlights too yellow, paint flat), v2 matched headlights and paint to the real photo, v3 added the car's real hairline bumper split. White balance only on top (wall was slightly warm). Compared with photo 13 part by part.
- **Files:** `Cars/Mercedes-Benz ML300 CDI 1IZW956/` (`Original/01-18.jpg`, `Generated/01_hero.png`, `01_hero_raw.png`, `prompt-01-hero.txt`, `Higgsfield prompts - studio clone.md`), `Tools/hf_put.py` (new upload helper), GENERATION-LOG.
- **Next:** owner's OK on the hero, then the other angles (about 8 frames, 16 credits; about 48 left), v7 cards and caption. Still open: which scheduled posts to delete; merge branch into main; Civic warranty.

## 12 Dec 2026 — Car Smarts E03 auction-grades carousel rescheduled
- **Did:** the E03 carousel (first scheduled for Thu 17 Dec 7:00 pm) was no longer in Scheduled, Drafts or Published; cause unknown. Owner said to reschedule. Scheduled again on the Monsoor Motors page for Thu 17 Dec 2026, 10:30 pm Adelaide time (8:00 pm Perth), six cards, saved Facebook caption, boost declined. Seen in the Scheduled list.
- **Files:** this file, playbook.
- **Next:** still open: which scheduled posts to delete; whether a warranty applies to the Civic. Plan the week of 20 Dec.

## 12 Dec 2026 — Civic 1FAE916 reel and photo post scheduled on Facebook
- **Did:** owner asked for Tuesday at the best-reach time. Page audience is 73.6% Perth; Meta's "Active times" peak is 12:30 am Adelaide time (10:00 pm Perth). Scheduled on the Monsoor Motors page for Tue 15 Dec 2026: 11-card photo post at 9:00 pm Adelaide time (6:30 pm Perth) and the animated reel at 11:30 pm Adelaide time (9:00 pm Perth, just ahead of the peak; also shares to the Page story). Both carry the caption plus a Book Now link to the listing. Auto captions off on the reel. Boost declined. Both seen in the Planner.
- **Files:** this file, playbook; `Civic-reel-upload.mp4` (8.8 MB upload copy, local only).
- **Next:** the Planner shows nothing on Thu 17 Dec, although Car Smarts E03 was scheduled for 7:00 pm that day: check with the owner. Still open: which scheduled posts to delete; whether a warranty applies to the Civic.

## 11 Dec 2026 — Civic: animated reel with CC0 music and sound effects
- **Did:** built the reel for the v7 tacho design (32.5 s, 1080x1350, 30 fps): the dial revs up, the name lands, the car drives in, the price counts up, then the nine photo cards and the Call Us card. Music: "Full of Energy" by code_box (Freesound, CC0). Sound effects (all CC0): engine rev, whoosh on the car and every photo change, thud on the name, cash register on the price. Mixed to -14 LUFS.
- **Files:** `Tools/car_sale_reel_v7.py`, `Cars/Honda Civic 1FAE916/Music/` (track, sfx, LICENCE.md), `Final - Ready to Post/2007 Honda Civic VTi-L 1FAE916 - Reel with music.mp4` and `10_carousel_animated.mp4` (silent). Videos stay local, not in git.
- **Next:** owner approves, then post or schedule the reel and the photo post. Still open: which scheduled posts to delete; whether a warranty applies to the Civic.

## 11 Dec 2026 — Civic: v7 cards now one orange gradient, background blends into the base
- **Did:** owner asked for an orange gradient with the background blending into the bottom. Hero: one continuous orange gradient (no white panel), text straight on it, dial kept clear of the text. Slides: the studio photo fades into the orange gradient base, no hard edge. Reframed the front, rear and boot cards so the car sits above the fade.
- **Files:** `Tools/car_sale_cards_v7.py`, `Cars/Honda Civic 1FAE916/cards.json`, `Final - Ready to Post/`.
- **Next:** owner approves, then post or schedule. Still open: which scheduled posts to delete; whether a warranty applies to the Civic.

## 11 Dec 2026 — Civic: v7 "tacho" template in orange, full set built
- **Did:** owner picked option B (Tacho) and asked for more orange instead of navy. Built it as a reusable template: orange ground, tachometer dial behind the car, warm white info panel, spec icons, road-line divider; slides and Call Us card on an orange base. Rendered the full Civic set (10 cards + Call Us) with the white-balanced photos.
- **Files:** `Tools/car_sale_cards_v7.py`, `Cars/Honda Civic 1FAE916/Final - Ready to Post/` (now the v7 set; the v5 set can be rebuilt with `car_sale_cards_v5.py`).
- **Next:** owner approves, then post or schedule. Still open: which scheduled posts to delete; whether a warranty applies to the Civic.

## 11 Dec 2026 — Civic: template options, round 2
- **Did:** owner asked for better proportions and relevant designs. Re-rendered three hero options on one grid (60 px margins, car about 86% of the width, info panel the bottom third) with car-themed elements: spec icons, a road-line divider, and a tachometer dial in option B. A Brochure, B Tacho, C Showroom window.
- **Files:** `Cars/Honda Civic 1FAE916/Template options/` (options_A_B_C.jpg, option_A/B/C.jpg, render_options.py).
- **Next:** owner picks one, then build it as `Tools/car_sale_cards_v7.py` and render the full Civic set.

## 11 Dec 2026 — Civic: grade undone (white balance only), arch template dropped
- **Did:** owner rejected the colour grade and the v6 arch template ("cheap"). Frames redone from the originals with white balance only (interiors' warm cast removed, exteriors unchanged). Arch card set removed. Three new hero options rendered for him to pick: A Gallery, B Cover, C Night glow.
- **Files:** `Tools/studio_grade.py` (white balance only by default), `Cars/Honda Civic 1FAE916/Generated/`, `Final - Ready to Post/` (v5 set rebuilt), `Template options/`. `Tools/car_sale_cards_v6.py` is kept but rejected; do not use.
- **Next:** owner picks a template option, then build it as a tool and render the full set.

## 11 Dec 2026 — Civic frames graded; new "arch" card template (v6)
- **Did:** graded and white-balanced the nine Civic studio frames (brighter studio, deeper blacks, more contrast, warm cast removed from the interiors; paint hue unchanged at 222). Built a new sale-card template, v6 "arch": architectural shapes (orange arch, navy stairs, quarter circles, ring, dot grid), brand colours only. Owner chose "Architectural blocks".
- **Files:** `Tools/studio_grade.py`, `Tools/car_sale_cards_v6.py`, `Cars/Honda Civic 1FAE916/Generated/` (graded; originals in `Generated/ungraded/`), `Final - Ready to Post (Arch)/` (new set), `Final - Ready to Post/` (v5 set, rebuilt with graded frames).
- **Next:** Arfan picks which set to post. Still open: which scheduled posts to delete; whether a warranty applies to the Civic.

## 11 Dec 2026 — Honda Civic 1FAE916 sale set finished
- **Did:** fixed the hero again (removed a silver sliver and light haze on the rear quarter that the real car does not have), generated the other eight studio frames, checked each against its real photo, built the 10 sale cards + Call Us card (v5 design) and wrote the caption. Odometer card uses the real photo (183,205 km). No warranty line on the cards.
- **Files:** `Cars/Honda Civic 1FAE916/Generated/` (01–09 + cut-out + real odometer photo), `cards.json`, `Final - Ready to Post/` (01–11, contact sheet, caption.txt).
- **Next:** Arfan to approve, then post or schedule. Still open: which scheduled posts to delete; whether a warranty applies to the Civic.

## 11 Dec 2026: Honda Civic 1FAE916 hero checked part by part and fixed
- Compared the hero with the real photos part by part and measured the paint. Fixed three mismatches with one edit (2 credits, job 6c24dff7): silver strip on the lower doors made body-colour, plate made dark with the silver bracket, paint made the real richer blue. Door handles are now chrome like the real car.
- Files: `Cars/Honda Civic 1FAE916/Generated/01_front34.jpg`, `Higgsfield prompts - studio clone.md`
- Next: owner's OK on the hero, then the other angles, cut-out, sale cards and caption.

## 11 Dec 2026: Honda Civic VTi-L 1FAE916, studio hero frame
- Unpacked the 22 Civic photos into `Cars/Honda Civic 1FAE916/Original/`, checked them on close crops (no marks found), wrote the hero prompt and generated the front three-quarter studio frame (2 credits, job 7febc166). It matches real photo 04.
- Files: `Cars/Honda Civic 1FAE916/` (Original, Generated/01_front34.jpg, prompt-01-hero.txt, Higgsfield prompts - studio clone.md)
- Next: owner's OK on the hero, then the other angles (about 18 credits), cut-out, sale cards and caption.

## 11 Dec 2026: The Coin Tray uploaded to Arfan's Google Drive
- Created `Monsoor Motors content/Short Film - The Coin Tray/` in Arfan's personal Drive (through Chrome) and uploaded `The-Coin-Tray-upload.mp4` (9.2 MB copy; browser upload limit is 10 MB). Folder: https://drive.google.com/drive/folders/1u-GP7xT7H-WV7cvQaOyyTK9ZNBwMsR_F
- Note: the parent folder is "anyone with the link can view", so the new folder inherits that.
- Files: `.claude/STATUS.md` (Drive only; no project files changed)
- Next: drag the full-quality `The-Coin-Tray.mp4` (28.5 MB) into the same Drive folder by hand if wanted.

## 11 Dec 2026: "The Coin Tray" scheduled on Facebook
- **Did:** owner approved and asked to schedule. Scheduled the film as a reel on the Monsoor Motors page for Fri 18 Dec 2026, 4:30 pm Adelaide time (also shares to the Page story). Caption says it is an animated short made with AI tools. Auto closed captions turned off (wordless film). Uploaded a 9.65 MB copy (The-Coin-Tray-upload.mp4) because the browser upload limit is 10 MB. Seen in the Scheduled list.
- **Files:** this file, playbook; The-Coin-Tray-upload.mp4 local only
- **Next:** that Friday now has two posts (film 4:30 pm, BMW X1 7:00 pm). Open: which scheduled posts to delete; PPSR reel wording (Tue 15 Dec).

## 11 Dec 2026: "The Coin Tray" v2, story captions and Monsoor end card
- **Did:** owner asked for text to make the story clearer and a Monsoor Motors card at the end. Added ten short captions (year labels in orange, one line each, navy band, Montserrat) and replaced the banner strip with a full end card (logo, "Every car carries a family's story.", phone, website, address, licence). Film is now 61 s, 29.8 MB, -13.8 LUFS. No credits spent. Not posted or scheduled.
- **Files:** Short Films/01 The Coin Tray/make_film.py, overlays/ (caption and end card HTML and PNG); The-Coin-Tray.mp4 local only
- **Next:** owner watches with sound and gives notes. Then caption, AI label and schedule if approved. Open: which scheduled posts to delete; PPSR reel wording.

## 11 Dec 2026: "The Coin Tray" short film, first full cut
- **Did:** painted shots 2 to 8 from the Blender layouts (14 credits), animated them on Seedance 2.0 Mini (56 credits), wrote an original piano score in code, cut the 60 s film with natural sound and the Monsoor banner end card. 1080x1920, 24 fps, 30.8 MB, -13.8 LUFS. Balance 126.41. Not posted or scheduled.
- **Files:** Short Films/01 The Coin Tray/ (The-Coin-Tray.mp4 local only, make_film.py, make_music.py, frames/, prompts/, clips/ and audio/ local only); .gitignore (Short Films audio); GENERATION-LOG.md
- **Next:** owner watches with sound and gives notes. Then caption, AI label and schedule if approved. Open: which scheduled posts to delete; PPSR reel wording.

## 11 Dec 2026: "The Coin Tray" look test (shot 1)
- **Did:** tidied the car park layout in Blender, uploaded shot 1 as reference, painted it with GPT Image 2.6 (1.75 credits), animated 10 s on Seedance 2.0 Mini with native audio (10 credits). Balance 196.41.
- **Files:** Short Films/01 The Coin Tray/ (blockout.py, blockout/, frames/shot01-painted.png, prompts/shot01-video.txt, clips/shot01-test.mp4 local only); GENERATION-LOG.md
- **Next:** owner verdict on the look. If yes: paint and animate shots 2 to 8 (about 82 credits), cut with music, add banner end card. Open: which scheduled posts to delete; PPSR reel wording.

## 11 Dec 2026: animated short film "The Coin Tray" (story and Blender blockout)
- **Did:** owner asked for a real animated short, not a dealership ad. Researched which animated shorts get views (wordless, object or animal hero, family and memory). Wrote "The Coin Tray": one family car across 20 years, wordless, loops, Monsoor banner only as a 3 s end card. Blocked and rendered the eight shots in Blender as layout references. Earlier car-buying story "68,000" kept as a second option. No Higgsfield credits spent.
- **Files:** Short Films/01 The Coin Tray/ (Story.md, blockout.py, blockout/shot01-08.png, _sheet.jpg); Education Series/S01 The Bargain/ (Story.md, blockout.py, blockout/)
- **Next:** owner approval of story and layouts, then a 12 credit look test (one painted frame plus one 10 s Seedance 2.0 Mini shot). Open: which scheduled posts to delete; PPSR reel (Tue 15 Dec) says PPSR never shows odometer, WA Consumer Protection says it sometimes may.
Claude updates this file after every step and pushes it to GitHub. Newest entry at the top.

---

## 11 Dec 2026: Car Smarts E02, E03, E04 built and scheduled on Facebook
- **What I did:** Built three education pieces for next week and scheduled them on the Monsoor Motors Facebook page (Adelaide time). E02 "The $2 PPSR check" animated reel (50 s): Tue 15 Dec, 7:00 pm. E03 "Japanese auction grades explained" six-card carousel: Thu 17 Dec, 7:00 pm. E04 "Before you sign: no cooling-off period in WA" animated reel (47 s): Sat 19 Dec, 5:30 pm. Facts checked on ppsr.gov.au/carcheck and consumerprotection.wa.gov.au on 11 Dec. Narration is the Car Smarts preset voice; every line was transcribed and matches the script (one line came back with stray words and was redone). All three seen in the Scheduled list. Higgsfield spend: 8.70 credits (208.16 left).
- **Files changed:** `Tools/car_smarts.py` (new), `Education Series/art.py`, `Education Series/E02 PPSR Check/`, `E03 Auction Grades/`, `E04 Before You Sign/` (episode files, captions, cards), `.gitignore` (narration audio stays local), generation log, playbook, this file.
- **What's next:** Meta's composer showed no AI label switch for the two reels (AI voice); add the label on the published reels if Facebook offers it. Plan the week of 20 Dec.

## 11 Dec 2026: BMW X1 Happy Customer post scheduled
- **What I did:** Scheduled the BMW X1 Happy Customer post on the Monsoor Motors Facebook page for Fri 18 Dec 2026, 7:00 pm Adelaide time (owner gave the day, I chose the time). Saved caption plus the Victoria Park and phone line. Shares to the Page story. Seen in the Scheduled list.
- **Files changed:** this file, playbook.
- **What's next:** All 8 Happy Customer posts are now posted or scheduled. Six raw customer-yard photos (cars only) have no post made.

## 11 Dec 2026: two Happy Customer posts scheduled on Facebook
- **What I did:** Checked the 8 Happy Customer posts against the Facebook page. Already posted: Prado, Hyundai i30, Kia Rio (all 15 Nov). Not posted: Toyota Yaris, Mazda CX-5 (two photos), BMW X1. Scheduled the Yaris for Sun 13 Dec 2026, 7:00 pm and the Mazda CX-5 (both photos) for Wed 16 Dec 2026, 3:00 pm, Adelaide time, with the saved captions. Both share to the Page story. Seen in the Scheduled list. Also copied the missing C-HR Hybrid (black) folder to the local main copy.
- **Files changed:** this file, playbook.
- **What's next:** BMW X1 customer post is the only one left. Six raw customer photos (Prado rear and front, Honda Civic, two Nissan X-Trail, BMW side) have no post made. Customer permission and car names were never confirmed in writing.

## 11 Dec 2026: Volvo S60 1IZS323 reel scheduled on Facebook
- **What I did:** Scheduled the Volvo S60 story reel (29 s, Speed design, Call us ending) on the Monsoor Motors Facebook page for Mon 14 Dec 2026, 8:00 pm Adelaide time (Meta Business Suite, Australia/Broken_Hill), with the Facebook caption (Book Now link, WOVR line). Shares to the Page story too. Seen in the Scheduled list.
- **Files changed:** this file, playbook.
- **What's next:** The nine-card photo post is not scheduled; owner to say if and when.

## 11 Dec 2026: Volvo S60 reel now tells a story on every photo and ends on a "Call us" card
- **What I did:** Owner asked for an end card (Call us, number, email, address, all bold, popping up) and story text with animation on every photo. Each photo is now its own animated clip: a story bar fills along the top, two short story lines pull in, the headline words punch up, the price slides in. New last card "Call us" with phone, email and address; in the reel it builds up piece by piece and the phone block rings. Reel is now 29 s. Static cards also carry the story lines, plus `09_call_us.jpg` for the photo post.
- **Files changed:** `Tools/car_sale_cards_v5.py`, `Tools/car_sale_reel_v5.py`, `Cars/Volvo S60 1IZS323/cards.json` (story lines), `Final - Ready to Post/`, playbook, generation log.
- **What's next:** Owner reviews and says when to schedule the Volvo.

## 11 Dec 2026: Volvo S60 1IZS323 rebuilt in the new "Speed" card design (v5)
- **What I did:** Owner asked for a more modern, bolder card design. Showed six mock-ups (A Glass, B Editorial, C Bento, then D Sticker Pop, E Stacked Type, F Speed); owner chose **F Speed**. Built it as a reusable design: leaning outlined model name with a motion-echo trail behind the car, diagonal racing stripes, slanted navy base, italic slanted price and spec chips. Re-rendered all eight Volvo cards and the reel (car drop and dust kept, stripes shoot across, outlined name falls in and fans out, price and chips race in), same CC0 music.
- **Files changed:** `Tools/car_sale_cards_v5.py` (new), `Tools/car_sale_reel_v5.py` (new), `Cars/Volvo S60 1IZS323/` (cards.json hero shift, Final - Ready to Post, Design options), playbook, generation log.
- **What's next:** Owner reviews the Speed set and says when to schedule the Volvo. Use v5 for the next cars unless told otherwise.

## 10 Dec 2026: Kluger scheduled on Facebook; Volvo S60 1IZS323 sale set with drop animation (v4)
- **What I did:** Scheduled the Kluger 1DDP822 on the Monsoor Motors Facebook page for Sat 12 Dec 2026, Adelaide time: reel 4:00 pm, ten-photo post 5:30 pm, new sales caption with the Book Now link. Built the 2019 Volvo S60 T5 R-Design 1IZS323 set from the 14 listing photos: nine studio frames with every real part named in the prompt (none rejected), eight v3 cards with a white model name, a new animation (car drops in, squash, dust, shockwave ring, white name falls behind the car), mixed slide transitions, reel with CC0 music "Circuit Synthwave Alt", captions.
- **Files changed:** `Cars/Toyota Kluger 1DDP822/Post Caption - Facebook.md`, `Cars/Volvo S60 1IZS323/` (new), `Tools/car_sale_reel_v4.py` (new), `Tools/car_sale_cards_v3.py` (name_style, name_cap options), playbook, generation log.
- **What's next:** Owner reviews the Volvo set and says when to schedule it. Check the rear bumper frame against the car (lower bumper is not in any photo). Listing rego expiry 29/09/2026 has passed, so no rego line is shown.

## 10 Dec 2026: Toyota Kluger 1DDP822 sale set, new bold card design (v3)
- **Did:** nine studio frames of the 2009 Kluger Altitude that match the real car (first set overdid the flaws and was redone: only the real roof-edge peel, one small dent on each rear door, rusty tow bar, armrest split). New card design v3 "bold block" (giant model name behind the car, stamped price block, number tiles, caption bar on slides) and a new animation (shutters, letter drop, price count-up, tile flips, cards push up). Reel uses a CC0 track from Freesound. Captions written.
- **Files:** `Cars/Toyota Kluger 1DDP822/` (Original, Generated, cards.json, Final - Ready to Post, Music, captions, prompts), `Tools/car_sale_cards_v3.py`, `Tools/car_sale_reel_v3.py`, generation log, playbook.
- **Next:** owner reviews the new design; rego on the listing expired 23/11/2026 so no rego line is shown; tailgate badge reads KX-R while the listing says Altitude (owner to confirm).

## 10 Dec 2026: Outlander ES 1JCL153 scheduled on Facebook; Yaris captions checked
- **Did:** scheduled on the Monsoor Motors Facebook Page (Business Suite, Adelaide time): Outlander ES 1JCL153 reel with music for Fri 11 Dec 4:30 pm and the seven-card photo post for Fri 11 Dec 6:00 pm. Both carry the full SEO caption plus a "Book Now" line with the listing link (same pattern as the owner's Outlander LS posts). Checked the two Yaris posts in the scheduled list: full caption on both, no listing link.
- **Files:** none (Business Suite only).
- **Next:** owner decides whether to add the "Book Now" listing link to the two Yaris posts before 6 pm today.

## 10 Dec 2026: Yaris 1JBL761 scheduled on Facebook
- **Did:** scheduled on the Monsoor Motors Facebook Page in Meta Business Suite (timezone Australia/Broken_Hill = Adelaide time): the reel with music for Thu 10 Dec 6:00 pm, and the seven-card photo post for Thu 10 Dec 7:30 pm. Both use the SEO Facebook caption. Reel also shares to the Page story. Boost offer declined.
- **Files:** none (Business Suite only).
- **Next:** nothing; both publish on their own. Instagram is not connected to the Page.

## 10 Dec 2026: Toyota Yaris Ascent 1JBL761 sale set (all flaws kept)
- **Did:** made the full set for the white 2019 Yaris Ascent (stock 94, $13,950, 111,596 km, rego to 27/06/2027, 6 month warranty). Six studio frames keep every real flaw: bonnet dent, scuffs behind the front left wheel, faded door pillars, scuffed wheel covers, red mark on the rear bumper, used floor mat. Seventh card is the real odometer photo. Cards with fact chips, ribbon animated hero card, carousel, reel with music, both captions (the captions name the flaws).
- **Files:** `Cars/Toyota Yaris 1JBL761/` (Original, Generated, cards.json, prompts log, Post Caption.md, Post Caption - SEO.md, Final - Ready to Post); copy in `Monsoor Motors/Cars/`.
- **Next:** owner checks and posts. No rear-seat or boot photos were supplied, so those cards do not exist; send photos to add them.

## 10 Dec 2026: Outlander 1JCL153 reel with music
- **Did:** added an original, royalty-free slap-house track (synthesised here, no samples, so no copyright claims) timed to the reel: hit on frame one, pops on the punch-in facts, drop when the title lands, whoosh on every slide. -14 LUFS.
- **Files:** new `Tools/car_sale_soundtrack.py`; `Cars/Mitsubishi Outlander 1JCL153/Final - Ready to Post/2018 Mitsubishi Outlander ES 1JCL153 - Reel with music.mp4` (also in `Monsoor Motors/Cars/`; Higgsfield upload 3701092e).
- **Next:** owner listens and posts. Do not add an in-app song on top.

## 10 Dec 2026: Outlander 1JCL153 rego line removed
- **Did:** owner chose to drop "Rego to 17/12/2026" (a week from expiry). Removed from the hero card, animated card, carousel and both captions; videos re-rendered.
- **Files:** `Cars/Mitsubishi Outlander 1JCL153/` (cards.json, captions, Final - Ready to Post); copied to `Monsoor Motors/Cars/`. New Higgsfield uploads: 3aa998c5 da5d6f2b (d310d706 and c8d0a58b are the older versions with rego).
- **Next:** owner posts.

## 10 Dec 2026: Mitsubishi Outlander ES 7 Seat 1JCL153 full set, new animation design
- **Did:** confirmed it is a different car from 1IKS086; found its listing (stock 111, $18,950, 102,037 km, rego to 17/12/2026). Seven studio frames (14 credits), seven cards with a bold fact chip, new hero animation with running orange and navy ribbons, punch-in facts and a counting price, 21 s carousel, two captions.
- **Files:** `Cars/Mitsubishi Outlander 1JCL153/` (also in `Monsoor Motors/Cars/`); new `Tools/car_sale_card_video_v2.py`; `Tools/car_sale_cards.py` takes `"info"` per card. Higgsfield video uploads: d310d706 c8d0a58b.
- **Next:** owner reviews the new animation. Rego runs out on 17/12/2026: renew or drop the line. No rear-seat photo was supplied, so there is no rear-seat card.

## 9 Dec 2026: Rego expiry on Outlander and MG ZS posts
- **Did:** added "Rego to ..." to both hero cards and all four captions; re-rendered both animated cards and carousels.
- **Files:** `Cars/Mitsubishi Outlander 1IKS086/` and `Cars/MG ZS 1IQA753/` (cards.json, captions, Final - Ready to Post); copied to `Monsoor Motors/Cars/`. Higgsfield uploads: e3c9affb bfe6881e a0d112dd 806456fa.
- **Next:** owner posts. Earlier video uploads in the Higgsfield Cars folder are the versions without rego.

## 9 Dec 2026: Mitsubishi Outlander LS 1IKS086 full set
- **Did:** nine studio frames from the 15 yard photos, nine cards at $8,730, animated hero card, 25 s carousel, both captions (from the website listing, stock 113). Card title auto-shrinks for long model names; new carousel tool.
- **Files:** `Cars/Mitsubishi Outlander 1IKS086/` (all), `Tools/car_sale_cards.py`, `Tools/car_sale_card_video.py`, `Tools/car_sale_carousel_video.py`, playbook, generation log. Copied to `Monsoor Motors/Cars/` and `Monsoor Motors/Tools/`.
- **Next:** owner reviews and posts. Open: website HiAce price ($36,990) differs from the cards ($34,990); MG ZS website sentence is missing the word "warranty".

## 9 Dec 2026: MG ZS Vibe animated carousel
- **Did:** one 25 s video (1080x1350, silent): animated hero card, then the other eight cards slide in from the right with varied lengths. Made with ffmpeg xfade slideleft, no credits.
- **Files:** `Cars/MG ZS 1IQA753/Final - Ready to Post/10_carousel_animated.mp4` (local and main folder; Higgsfield upload 783cbd73).
- **Next:** owner reviews; add music or change speed if asked.

## 9 Dec 2026: MG ZS Vibe 1IQA753 cards, animated card and captions
- **Did:** read the website listing (2025 MG ZS Vibe MY25, $18,450 exc. gov. charges, 54,421 km, one owner); built nine branded cards, the animated hero card and both captions.
- **Files:** `Cars/MG ZS 1IQA753/cards.json`, `Final - Ready to Post/`, `Post Caption.md`, `Post Caption - SEO.md`; copied to `Monsoor Motors/Cars/MG ZS 1IQA753/`.
- **Warranty:** owner confirmed manufacturer warranty; line added to both captions.
- **Next:** fix the website sentence ("Comes with manufacturer with the advertised price" is missing the word "warranty"). HiAce: website shows $36,990 but cards say $34,990; owner to align.

## 9 Dec 2026: MG ZS 1IQA753 studio set (9 frames)
- **Did:** extracted 28 yard photos, generated nine studio frames matching the real car, cut out the hero.
- **Files:** `Cars/MG ZS 1IQA753/` (Original, Generated, prompts file), generation log, playbook.
- **Next:** owner gives year, price and features; then cards, animated card and SEO caption with `Tools/car_sale_cards.py` and `Tools/car_sale_card_video.py`.

## 9 Dec 2026: Toyota HiAce Commuter studio set finished (9 frames)

**Update 5:** whole HiAce set copied to the main `Monsoor Motors/Cars/Toyota HiAce Commuter 1JEL733/` folder, card scripts to `Monsoor Motors/Tools/`. Next: ramp or lift wording, then post.

**Update 4:** price settled at $34,990; nine cards, caption and animated card re-rendered. Files: `cards.json`, `Post Caption.md`, `Final - Ready to Post/`. Next: owner confirms ramp or lift wording, then post.

**Update 3:** cards re-made from the owner's real listing text; animated hero card added (`Tools/car_sale_card_video.py`); caption file written. Next: owner confirms the price ($34,990 or $36,990) and ramp or lift wording.

**Update 2:** nine branded sale cards made in the owner's demo layout with `Tools/car_sale_cards.py`; files in `Final - Ready to Post/`. Next: owner confirms seats, cruise control and price wording, then caption and posting.

**Update:** owner approved the hero framing; front, both rear three-quarters and rear re-made to match (8 credits, 28 in total). Next: price, year, rego and seats, then the branded post.

### Earlier the same day

**What I did**
- Unpacked the 21 HiAce photos and made grey-studio versions in Higgsfield: 9 first drafts, then a re-shot hero (front three-quarter) with proper studio framing after the owner asked for a real car-shoot look. 20 credits used.

**Files changed**
- `Cars/Toyota HiAce Commuter 1JEL733/` (Original, Generated, prompts file); generation log.

**What's next**
- Owner approves the hero, then exteriors 02-05 in the same framing (about 8 credits). Need price, year, rego and seat count for the branded post.

---

## 24 Nov 2026: posting times moved to 5–8:30 pm Perth

**What I did**
- Moved every post into the owner's ideal window, 5 pm to 8:30 pm Perth, at least 30 minutes apart across both brands. Days and counts unchanged. Republished the page, rebuilt the one-page PDF, and replaced the old "Tue/Wed 6–7 pm" default in playbook section 6.

**Files changed**
- `Social Media Calendar/Weekly-Social-Calendar.html`, `Social Media Calendar/Weekly-Social-Calendar.pdf`
- `Monsoor Motors - Playbook & Daily Log.md`, `.claude/STATUS.md`

**What's next**
- Sync the main folder on the Mac once its file reorganisation is committed.

---

## 24 Nov 2026: calendar saved as PDF

**What I did**
- Exported the "What to post each day" table to a one-page A4 landscape PDF and checked it renders fully (Montserrat, nothing cut off).

**Files changed**
- `Social Media Calendar/Weekly-Social-Calendar.pdf`
- `Monsoor Motors - Playbook & Daily Log.md`, `.claude/STATUS.md`

**What's next**
- Merge the branch into main when the owner says.

---

## 24 Nov 2026: posting days changed to Mon, Wed, Fri, Sat

**What I did**
- Moved every post onto Monday, Wednesday, Friday and Saturday as asked. Counts unchanged: Monsoor 5 static + 2 video (videos Wed, Sat), Aureus 4 static + 2 video (videos Mon, Fri). Republished to the same link.

**Files changed**
- `Social Media Calendar/Weekly-Social-Calendar.html`
- `Monsoor Motors - Playbook & Daily Log.md`, `.claude/STATUS.md`

**What's next**
- Start posting to the table; merge the branch into main when the owner says.

---

## 24 Nov 2026: calendar set to 4 posting days

**What I did**
- Moved every post onto Monday to Thursday; Friday to Sunday have no posts. Counts unchanged: Monsoor 5 static + 2 video (videos Tue, Thu), Aureus 4 static + 2 video (videos Mon, Wed). Republished to the same link.

**Files changed**
- `Social Media Calendar/Weekly-Social-Calendar.html`
- `Monsoor Motors - Playbook & Daily Log.md`, `.claude/STATUS.md`

**What's next**
- Start posting to the table; merge the branch into main when the owner says.

---

## 24 Nov 2026: calendar trimmed to "what to post each day"

**What I did**
- Kept only the daily table (statics and videos per business, with times and topics). Removed the slot grid, the four dated weeks and the rules section; they stay in git history. Republished to the same link.

**Files changed**
- `Social Media Calendar/Weekly-Social-Calendar.html`
- `Monsoor Motors - Playbook & Daily Log.md`, `.claude/STATUS.md`

**What's next**
- Start posting to the table; merge the branch into main when the owner says.

---

## 24 Nov 2026: calendar redone as statics + videos per day

**What I did**
- Rebuilt the calendar in the format asked: each day shows how many static posts and videos each business posts. Monsoor: 5 statics + 2 videos (videos Tue and Thu). Aureus: 4 statics + 2 videos (videos Wed and Sat). All four weeks (30 Nov – 27 Dec) refilled to match and checked by script. Republished to the same link.

**Files changed**
- `Social Media Calendar/Weekly-Social-Calendar.html`
- `Monsoor Motors - Playbook & Daily Log.md`, `.claude/STATUS.md`

**What's next**
- Owner confirms the flagged facts, then week 1 gets scheduled in Meta Business Suite.

---

## 24 Nov 2026: weekly social media calendar

**What I did**
- Built a weekly social calendar for both brands: fixed weekly slots (Perth time) plus the next four weeks (30 Nov – 27 Dec) planned post by post with captions, photo sources and items to confirm. Published it as a private page.

**Files changed**
- `Social Media Calendar/Weekly-Social-Calendar.html`
- `Monsoor Motors - Playbook & Daily Log.md`, `.claude/STATUS.md`

**What's next**
- Owner confirms the flagged facts (stock, prices, finance wording, holiday hours, permissions), then week 1 gets scheduled in Meta Business Suite.

---

## 21 Nov 2026: outfit locked (olive watch dial)

**What I did**
- Changed the Seiko dial to olive, matching the sunglass lenses (0.5 credit), and composited only the two watches onto the final sheet so nothing else changed. Saved as the element `Arfan-CEO-Outfit-Locked` and filed in the CEO Intro project.
- Wardrobe work total: 9.75 of the 10 credits allowed.

**Files changed**
- `Brand Kit/Characters/Arfan-CEO/Wardrobe/Arfan-CEO-Wardrobe-Sheet-Final.png`, `PERSONA.md`
- `.claude/skills/aureus-video-studio/assets/ASSET-REGISTER.md`, `GENERATION-LOG.md`
- `.claude/STATUS.md`

**What's next**
- Arfan to delete superseded elements in the web app and import the locked ones into the CEO Intro project.

---

## 21 Nov 2026: final outfit element (burnt wooden buttons, Ray-Ban Meta glasses)

**What I did**
- Edited the wardrobe sheet once more (1 credit, GPT Image 2.6 at medium quality): real burnt wooden buttons and Arfan's Ray-Ban Meta Wayfarer Gen 2 glasses (shiny black, green lenses). Saved as the element `Arfan-CEO-Outfit-Final` and filed in the CEO Intro project.
- Wardrobe work total: 9.25 of the 10 credits allowed.

**Files changed**
- `Brand Kit/Characters/Arfan-CEO/Wardrobe/` (final sheet, glasses photo, old versions), `PERSONA.md`
- `.claude/skills/aureus-video-studio/assets/ASSET-REGISTER.md`, `GENERATION-LOG.md`
- `.claude/STATUS.md`

**What's next**
- Arfan to delete superseded elements in the web app (Arfan-CEO, Arfan-CEO-Master, Arfan-CEO-Wardrobe, Japan-Auction-Yard-Plate, Perth-Foreshore-Skyline-Plate, Monsoor-CHR-Hybrid-Black) and import the final ones into the CEO Intro project's Elements tab.

---

## 21 Nov 2026: new Cinema Studio project and Arfan's wardrobe reference

**What I did**
- Created the Higgsfield Cinema Studio project "Monsoor Motors - CEO Intro" with folders in the tutorial's order (storyboard, characters, locations, props, voice, shot 1, shot 2, final edit) and filed every asset into it, including the storyboard, floor plan and previs video.
- Downloaded the real outfit product photos into `Brand Kit/Characters/Arfan-CEO/Wardrobe/` and made a wardrobe sheet: v3 has a matte ramie-cotton shirt and looser, longer trousers.
- Credits for this work: 8.25 of Arfan's 10.

**Files changed**
- `Brand Kit/Characters/Arfan-CEO/Wardrobe/`, `PERSONA.md`
- `.claude/skills/aureus-video-studio/assets/ASSET-REGISTER.md`, `GENERATION-LOG.md`
- `.claude/STATUS.md`

**What's next**
- Burnt wooden buttons need one more edit (2.75 credits, over the 10 cap): Arfan to approve. Then replace the wardrobe element and import elements into the project in the web app.

---

## 21 Nov 2026: Arfan's final character element and personality

**What I did**
- Made a 2K close-headshot sheet from the master full-body sheet (2.75 credits) and created the final character element `Arfan-CEO-Final` (headshots + full-body v2 + portrait crop). Its description is his personality, speech, body language, locked voice and outfit.
- Removed the older versions of Arfan from the Higgsfield project and moved the old local sheets to `Old versions (do not use)/`.
- Wrote `Brand Kit/Characters/Arfan-CEO/PERSONA.md` (public-safe). Saved his full background to local memory only.

**Files changed**
- `Brand Kit/Characters/Arfan-CEO/` (headshots, crop, PERSONA.md, old versions folder)
- `.claude/skills/aureus-video-studio/SKILL.md`, `assets/ASSET-REGISTER.md`, `assets/GENERATION-LOG.md`
- `.claude/STATUS.md`

**What's next**
- Arfan to delete the old elements `Arfan-CEO` and `Arfan-CEO-Master` in the Higgsfield web app. Then the shot 1 draft (27 credits).

---

## 21 Nov 2026: voice version 10 locked

**What I did**
- Arfan locked version 10 as his final voice track. Saved it as `Arfan-script-voice-LOCKED.wav`, renamed take 7 so only one file says LOCKED, and updated the plan and asset register.

**Files changed**
- `Ready Posts/2026-11-21-ceo-intro-video/voice/Arfan-script-voice-LOCKED.*`, `Arfan-script-voice-7.*`, `PLAN.md`
- `.claude/skills/aureus-video-studio/assets/ASSET-REGISTER.md`
- `.claude/STATUS.md`

**What's next**
- Shot 1 draft, 27 credits, when Arfan says go.

---

## 21 Nov 2026: Arfan voice version 10 (three pronunciation fixes)

**What I did**
- Generated take 9 with take 8 as the audio reference and only the three fixes stated (longer "lot", drawn-out "mates", deeper M and N). The rest of take 9 drifted, so version 10 joins take 9's opening onto take 8's untouched remainder (23.4 s).

**Files changed**
- `Ready Posts/2026-11-21-ceo-intro-video/voice/Arfan-script-voice-9.*`, `Arfan-script-voice-10.*`
- `.claude/skills/aureus-video-studio/assets/GENERATION-LOG.md`
- `.claude/STATUS.md`

**What's next**
- Arfan to confirm version 10 as the locked track. Then the shot 1 draft (27 credits).

---

## 21 Nov 2026: real cost plan for the video

**What I did**
- Got real Higgsfield quotes for every step and wrote a costed plan: minimal path 320 credits (drafts 96 + 720p finals 224), floor 224, 1080p path 608.
- Checked the transaction list: 183.39 credits spent this session (voice clones 120, voice lines 32.9, images 30.25). Corrected my earlier underquote on voice takes in the plan, the log and memory.

**Files changed**
- `Ready Posts/2026-11-21-ceo-intro-video/PLAN.md` (Cost section)
- `.claude/skills/aureus-video-studio/assets/GENERATION-LOG.md`
- `.claude/STATUS.md`

**What's next**
- Arfan to lock take 7 or take 8, then approve the first spend: shot 1 draft, 27 credits.

---

## 21 Nov 2026: Arfan voice take 8

**What I did**
- Arfan liked take 7's accent and asked for it closer to his own voice and very slightly husky. Made take 8 (natural pitch, slight husky cue, same accent and script). Filed in the project's Voices folder.

**Files changed**
- `Ready Posts/2026-11-21-ceo-intro-video/voice/Arfan-script-voice-8.*`
- `.claude/skills/aureus-video-studio/assets/GENERATION-LOG.md`
- `.claude/STATUS.md`

**What's next**
- Arfan to say whether take 8 replaces locked take 7. Then the test still.

---

## 21 Nov 2026: voice locked, project organised, realism workflow adopted

**What I did**
- Re-voiced Arfan's script with his new opening ("That means a lot. Hello mates, this is Arfan.") and locked it: `Arfan-script-voice-7-LOCKED.wav`, 23.0 s.
- Studied Higgsfield's tutorial (youtu.be/1BzzdY-nK9A) and wrote its method into the video skill as section 9, with how to use the AI direction model (Cinema Studio 4.0).
- Applied it: made a three-quarter angle of the auction yard and saved both views as the element `Japan-Auction-Yard-2-Views`. Filed the outfit photos in the project.

**Files changed**
- `.claude/skills/aureus-video-studio/SKILL.md` (section 9), `assets/ASSET-REGISTER.md`, `assets/GENERATION-LOG.md`
- `Ready Posts/2026-11-21-ceo-intro-video/PLAN.md`, `voice/Arfan-script-voice-7-LOCKED.*`, `location/Japan-Auction-Yard-Plate-v1-three-quarter.png`
- `.claude/STATUS.md`

**What's next**
- Test still: Arfan, Monsoor and the C-HR on the auction yard (about 2.75 credits). Then keyframes and 480p drafts.

---

## 21 Nov 2026: Arfan voice versions 5 and 6

**What I did**
- Version 5: Arfan recorded his greeting; generated the opening in that voice (`Arfan-CEO-Opening`) and spliced it onto take 3.
- Version 6: one new full take with a fuller, stronger tone, British-Australian blend, fully fluent (pitch one step lower).
- Both filed in the Higgsfield project's Voices folder.

**Files changed**
- `Ready Posts/2026-11-21-ceo-intro-video/voice/Arfan-script-voice-5.*`, `Arfan-script-voice-6.*`
- `.claude/skills/aureus-video-studio/assets/ASSET-REGISTER.md`, `GENERATION-LOG.md`
- `.claude/STATUS.md`

**What's next**
- Arfan to pick the final voice track (5 or 6). Then keyframe stills on the auction yard background.

---

## 21 Nov 2026: standard background (Japanese auction yard) and re-voiced opening

**What I did**
- Arfan rejected the Perth foreshore background. Made a 2K Japanese auction yard plate and saved it as the element `Japan-Auction-Yard-Plate`: the one background for all Monsoor Motors videos. Filed in the project's Locations folder.
- Re-voiced only Arfan's opening ("Thank you for the opportunity. Hello, this is Arfan.") in two tones and spliced each onto take 3: versions 4A and 4B.

**Files changed**
- `Ready Posts/2026-11-21-ceo-intro-video/location/` (two plates), `voice/Arfan-script-voice-4A.*`, `4B.*`, `PLAN.md`
- `.claude/skills/aureus-video-studio/SKILL.md`, `assets/ASSET-REGISTER.md`, `assets/GENERATION-LOG.md`
- `.claude/STATUS.md`

**What's next**
- Arfan to pick 4A or 4B. Then make the two keyframe stills on the auction yard background.

---

## 21 Nov 2026: everything filed in the Monsoor Motors project; blocking and Monsoor's voice approved

**What I did**
- Made three folders in the Higgsfield project Monsoor Motors (Characters, Cars, Voices) and filed all 13 assets: every Arfan sheet, Monsoor's sheet, the C-HR sheet and photos, the voice lines and Monsoor's voice reference.
- Wrote the rule into the video skill and saved it to memory: file every Monsoor asset in the project when it is made.
- Arfan approved the 3D blocking and Monsoor's voice line. Marked both in the plan.

**Files changed**
- `.claude/skills/aureus-video-studio/SKILL.md`, `assets/ASSET-REGISTER.md`
- `Ready Posts/2026-11-21-ceo-intro-video/PLAN.md`
- `.claude/STATUS.md`

**What's next**
- Price and make the two keyframe stills (start of each shot), filed in the project.

---

## 21 Nov 2026: Arfan approved voice take 3

**What I did**
- Arfan approved `Arfan-script-voice-3.wav` as his final voice track. Marked it in the plan and the generation log.

**Files changed**
- `Ready Posts/2026-11-21-ceo-intro-video/PLAN.md`
- `.claude/skills/aureus-video-studio/assets/GENERATION-LOG.md`
- `.claude/STATUS.md`

**What's next**
- Arfan to approve Monsoor's voice line and the 3D blocking. Then make the two keyframe stills (priced first).

---

## 21 Nov 2026: Arfan's script, take 3 (fluent, accent, 23 s)

**What I did**
- Regenerated Arfan's script in voice `Arfan-CEO-2` with a delivery cue (fluent flow, correct pronunciation, light British accent with an Australian tone) and a 23 s time window. Result is 23.0 s and fits shot 2.

**Files changed**
- `Ready Posts/2026-11-21-ceo-intro-video/voice/Arfan-script-voice-3.wav` and `.mp3`
- `.claude/skills/aureus-video-studio/assets/GENERATION-LOG.md`
- `.claude/STATUS.md`

**What's next**
- Arfan to approve take 3. Then approve the blocking and move to keyframe stills.

---

## 21 Nov 2026: both scripts voiced

**What I did**
- Arfan re-recorded his voice (`Arfan-CEO-2`). Generated Monsoor's script in his cloned real voice (8.7 s, fits shot 1) and Arfan's script in his new voice (30.4 s; shot 2 allows about 22 s).

**Files changed**
- `Ready Posts/2026-11-21-ceo-intro-video/voice/Monsoor-script-voice-1.*`, `Arfan-script-voice-2.*`, `Arfan-voice-sample-lines-2.md`, `PLAN.md`
- `.claude/skills/aureus-video-studio/assets/ASSET-REGISTER.md`, `GENERATION-LOG.md`
- `.claude/STATUS.md`

**What's next**
- Arfan to approve both voices. Then settle the timing of his part: lengthen shot 2 to about 31 s or trim the script.

---

## 21 Nov 2026: Arfan voice test line

**What I did**
- Generated Arfan's full script in his cloned voice `Arfan-CEO-1` (2.1 credits) for him to hear. It runs 31.1 s against about 22 s planned for shot 2.

**Files changed**
- `Ready Posts/2026-11-21-ceo-intro-video/voice/Arfan-voice-test-1.wav` and `.mp3` (audio may stay local)
- `.claude/skills/aureus-video-studio/assets/GENERATION-LOG.md`
- `.claude/STATUS.md`

**What's next**
- Arfan to say whether it sounds like him. Then fix the timing (faster rate, shorter script, or a longer shot).

---

## 21 Nov 2026: Monsoor's voice reference found

**What I did**
- Checked the last Monsoor Motors reel (Mercedes ML300 review reel, 20 Nov 2026). It used Monsoor's real voice, cloned from a 15 s clip of a Facebook reel. Copied that reference into the CEO intro folder and recorded its Higgsfield ID in the asset register and plan.

**Files changed**
- `Ready Posts/2026-11-21-ceo-intro-video/voice/monsor-voice-ref.wav`, `PLAN.md`
- `.claude/skills/aureus-video-studio/assets/ASSET-REGISTER.md`
- `.claude/STATUS.md`

**What's next**
- Both voices are ready (Arfan `Arfan-CEO-1`, Monsoor via audio reference). Next: approve blocking, then keyframe stills.

---

## 21 Nov 2026: Arfan's voice clone created

**What I did**
- Arfan recorded his sample lines in the Higgsfield voice recorder; the voice `Arfan-CEO-1` is created and ready. Recorded its ID in the asset register and the plan.
- The separate local recording `voice/arfan-voice-ref.wav` came out silent (room noise only), so it was not used.

**Files changed**
- `.claude/skills/aureus-video-studio/assets/ASSET-REGISTER.md`
- `Ready Posts/2026-11-21-ceo-intro-video/PLAN.md`
- `.claude/STATUS.md`

**What's next**
- Test the voice on one script line. Still needed: a real recording of Monsoor's voice.

---

## 21 Nov 2026: C-HR element sheet, script opening, voice sample lines

**What I did**
- Made a 2K six-view grey studio sheet of the real black Toyota C-HR Hybrid (2.75 credits) and saved it as the element `Monsoor-CHR-Hybrid-Black-Sheet` in the Higgsfield project Monsoor Motors.
- Changed Arfan's opening line to "Thank you for the opportunity. Hello, this is Arfan." in the plan and the previs labels.
- Wrote seven short sample lines for Arfan to read for his voice clone.

**Files changed**
- `Cars/Toyota C-HR Hybrid (black)/` (photos and sheet)
- `Ready Posts/2026-11-21-ceo-intro-video/PLAN.md`, `voice/Arfan-voice-sample-lines.md`, `previs/previs_post.py`, storyboard
- `.claude/skills/aureus-video-studio/assets/ASSET-REGISTER.md`, `GENERATION-LOG.md`
- `.claude/STATUS.md`

**What's next**
- Arfan records the sample lines; then create his Higgsfield voice. Confirm which recording is Monsoor's real voice (the files on record are the AI "master detailer" voice).

---

## 21 Nov 2026: CEO intro previs v3 and both characters filed in Monsoor Motors project

**What I did**
- Reworked the intro: Arfan stays on his mark and the camera travels to his side; stronger trust script ending "You choose the car. We bring it to your home."; richer 3D set (showroom, hero C-HR on plinth, stock cars, banners). Rendered the full 32 s video in Blender (EEVEE). Free.
- Filed Monsoor's approved full-body sheet (element `MA-Monsor-Owner-v2`) in the Higgsfield project Monsoor Motors, next to Arfan's master sheets (element `Arfan-CEO-Master`).

**Files changed**
- `Ready Posts/2026-11-21-ceo-intro-video/PLAN.md` (version 3)
- `Ready Posts/2026-11-21-ceo-intro-video/previs/` (scripts, .blend, storyboard, floor plan; the .mp4 stays local)
- `.claude/skills/aureus-video-studio/assets/ASSET-REGISTER.md`
- `.claude/STATUS.md`

**What's next**
- Arfan to approve blocking and script, then send real C-HR photos and two voice samples, and confirm home delivery terms.

---

## 21 Nov 2026: CEO intro video 3D previs (two shots) and master element

**What I did**
- Reworked the intro video into two shots (27 s) and rendered the whole video as 3D blocking in Blender: framing, lenses, camera moves, the walk, gestures and script timing. Free, no credits.
- Saved Arfan's chosen master sheets as the element `Arfan-CEO-Master` and filed them in the Higgsfield project Monsoor Motors.

**Files changed**
- `Ready Posts/2026-11-21-ceo-intro-video/PLAN.md` (version 2)
- `Ready Posts/2026-11-21-ceo-intro-video/previs/` (scripts, .blend, storyboard, floor plan; the .mp4 stays local)
- `.claude/skills/aureus-video-studio/assets/ASSET-REGISTER.md`
- `.claude/STATUS.md`

**What's next**
- Arfan to approve the blocking and script, then send the founder's photos and OK, real C-HR photos and two voice samples.

---

## 21 Nov 2026: "Meet our new CEO" intro video plan

**What I did**
- Wrote the plan for the Monsoor Motors intro video: founder introduces Arfan, Arfan takes over the scene and makes his promise, C-HR behind them. Six scenes, draft script, nine-step workflow. No credits spent.

**Files changed**
- `Ready Posts/2026-11-21-ceo-intro-video/PLAN.md`
- `.claude/STATUS.md`

**What's next**
- Arfan to approve the script and send: founder's photos and written OK, real C-HR photos, a 30 s voice sample from each of them. Then build the founder's character sheet.

---

## 21 Nov 2026: Arfan chose full-body sheet v2 as the master

**What I did**
- Arfan preferred v2 over v3. Marked v2 (job `26e6c1c6`) as the master full-body sheet and v3 as not used. No credits spent.

**Files changed**
- `.claude/skills/aureus-video-studio/assets/ASSET-REGISTER.md`, `GENERATION-LOG.md`
- `.claude/STATUS.md`

**What's next**
- Use element `Arfan-CEO`, face sheet v3 and full-body sheet v2 as references for any image or video of Arfan.

---

## 21 Nov 2026: Arfan (CEO) full-body sheet v3 (neck balanced)

**What I did**
- Arfan said the neck looked long. Made v3 as an edit of v2: balanced neck, plain point collar, natural build, same face (2.75 credits; 8.25 of the 10 allowed used).

**Files changed**
- `Brand Kit/Characters/Arfan-CEO/Arfan-CEO-Full-Body-Sheet-v3.png`
- `.claude/skills/aureus-video-studio/assets/prompts/arfan-ceo-full-body-sheet.md`, `ASSET-REGISTER.md`, `GENERATION-LOG.md`
- `.claude/STATUS.md`

**What's next**
- Arfan to approve v3 as the master full-body sheet. 1.75 credits left in this budget, not enough for another 2K run.

---

## 21 Nov 2026: Arfan (CEO) full-body sheet v2 (face fix)

**What I did**
- Made full-body sheet v2 with a stronger face block: fuller face, calm expression (2.75 credits; 5.5 of the 10 allowed used).

**Files changed**
- `Brand Kit/Characters/Arfan-CEO/Arfan-CEO-Full-Body-Sheet-v2.png`
- `.claude/skills/aureus-video-studio/assets/prompts/arfan-ceo-full-body-sheet.md`, `ASSET-REGISTER.md`, `GENERATION-LOG.md`
- `.claude/STATUS.md`

**What's next**
- Arfan to pick v1 (truer shirt) or v2 (truer face). 4.5 credits left in the budget for one more run if wanted.

---

## 21 Nov 2026: Arfan (CEO) full-body sheet and reference elements

**What I did**
- Saved Arfan's sheet v3 as the Higgsfield character element `Arfan-CEO`.
- Found real product photos (black linen shirt, coffee gurkha trousers, black Chelsea boot, Seiko SRPD55) and saved each as a reference element.
- Made the full-body sheet at 2K with sculpted studio lighting using those elements: 2.75 credits of the 10 allowed.

**Files changed**
- `Brand Kit/Characters/Arfan-CEO/Arfan-CEO-Full-Body-Sheet-v1.png`
- `.claude/skills/aureus-video-studio/assets/prompts/arfan-ceo-full-body-sheet.md`, `ASSET-REGISTER.md`, `GENERATION-LOG.md`
- `.claude/STATUS.md`

**What's next**
- Arfan to approve. Optional second run (2.75 credits) to make the face fuller and the expression calmer, closer to his photos.

---

## 21 Nov 2026: Arfan (CEO) character sheet v3 (eyes and lighting fixed)

**What I did**
- Arfan said the eyes and eyebrows looked fake. Made v3 with natural eyes and brows and a real studio lighting setup (2.75 credits). Profiles and both hands are now correct too.

**Files changed**
- `Brand Kit/Characters/Arfan-CEO/Arfan-CEO-Character-Sheet-v3.png`
- `.claude/skills/aureus-video-studio/assets/prompts/arfan-ceo-character-sheet.md`, `ASSET-REGISTER.md`, `GENERATION-LOG.md`
- `.claude/STATUS.md`

**What's next**
- Arfan to approve v3. Then save it as a Higgsfield reference element for future videos.

---

## 21 Nov 2026: Arfan (CEO) character sheet made

**What I did**
- Made 2 character sheets at 2K on a grey background with GPT Image 2.6, using all 14 of Arfan's photos (5.5 credits). Both look like him.
- Saved the prompt for reuse and recorded the job IDs.

**Files changed**
- `Brand Kit/Characters/Arfan-CEO/Arfan-CEO-Character-Sheet-v2a.png`, `-v2b.png`
- `.claude/skills/aureus-video-studio/assets/prompts/arfan-ceo-character-sheet.md`, `ASSET-REGISTER.md`, `GENERATION-LOG.md`
- `.claude/STATUS.md`

**What's next**
- Arfan to pick v2a or v2b. Optional: one more run to fix the small faults (profile or three-quarter direction, left hand), then save the winner as a Higgsfield reference element.

---

## 21 Nov 2026: Arfan (CEO) character sheet, first try

**What I did**
- Uploaded Arfan's 14 reference photos (10 face angles, 4 hand shots) to Higgsfield and saved copies in the Brand Kit.
- Made 2 sheets with Soul 2.0 (under 1 credit). Both rejected: no panels, no grey background, face changed in one.

**Files changed**
- `Brand Kit/Characters/Arfan-CEO/source/` (14 photos)
- `.claude/skills/aureus-video-studio/assets/ASSET-REGISTER.md`, `GENERATION-LOG.md`
- `.claude/STATUS.md`

**What's next**
- Arfan to choose: GPT Image 2.6 with all 14 photos (about 5.5 credits for 2 versions at 2K), or train a Soul ID first.

---

## 20 Nov 2026: rule merged into main

**What I did**
- Merged the latest `main` from GitHub into this branch (no conflicts), then pushed it to `main`. Every session now gets the push + status rule.

**Files changed**
- `.claude/STATUS.md` (this entry). `CLAUDE.md` and `Tools/autosave.sh` are now on `main`.

**What's next**
- Nothing pending for this task. The next session that works here adds its own entry above this one.

---

## 20 Nov 2026: push + status rule set up

**What I did**
- Added the rule "after every step, push to GitHub and update this file" to `CLAUDE.md`, so every future session follows it.
- Fixed auto-save: on new worktree branches it ran a plain `git push`, which failed without telling anyone because the branch had no upstream. It now runs `git push -u origin HEAD` the first time.
- Created this status file.

**Files changed**
- `CLAUDE.md` (Git rules section)
- `Tools/autosave.sh` (push step)
- `.claude/STATUS.md` (new)

**What's next**
- Merge this branch (`claude/github-push-status-workflow-15710a`) into `main` so all sessions pick up the rule. Local `main` is also 8 commits behind `origin/main`.
