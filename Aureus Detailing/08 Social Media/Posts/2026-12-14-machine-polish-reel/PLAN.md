# Post 2: reel "Panel by panel" (machine polish)

**When:** Mon 14 Dec 2026, 6:30 pm Perth · **Format:** reel, 9:16, 1080×1920, about 18 s, no talking
**Keyword:** paint correction Perth / car polish Perth
**Cost:** 0 credits. Free draft first, cut from the master's clips we already own (`Launch Reels/ad/clips/`). Status: PLAN, waiting for the owner's yes.

## The scene
Same driveway, same maroon car and same late-afternoon light as the Post 1 carousel, so the two posts look like one job. Every shot shows the work on the paint; his face appears twice.

| # | Clip (owned) | What you see | Length | Label on screen |
|---|---|---|---|---|
| 1 | `polish.mp4` | Close-up: gloved hands guide the machine polisher across the glossy bonnet | 2.2 s | "Panel by panel." |
| 2 | `p1.mp4` | The master leans over the bonnet, polishing, eyes on the paint | 2.6 s | "Machine polish" |
| 3 | `polish.mp4` (later part) | Close-up again, the pad moving the other way | 1.6 s | none |
| 4 | `p2.mp4` | He works a hand pad along the door, cloth on his shoulder | 2.4 s | "Sealed by hand" |
| 5 | `hero.mp4` | He wipes the bonnet with a microfibre, then looks up and smiles | 3.0 s | "Wipe. Check. Again." |
| 6 | `reveal.mp4` | The finished car, slow move across the front | 3.2 s | "Gold $199 · Aureus $299" |
| 7 | End card | Chrome logo on navy, "by Monsoor Motors Pty Ltd", 0434 137 393, @aureusdetailing.com.au, "Book online" | 1.8 s | |

Total about 17 s. Shot lengths vary on purpose; cuts land on movement (the pad turning, the wipe, his head lifting). Real speed only: no speed ramps, zoom punches or flashes.

## Design
- **Labels:** small frosted-glass pills, warm white Montserrat, in the centre safe area (clear of the top 250 px and bottom 400 px). One label per shot at most.
- **Watermark:** chrome logo top left at about 55%.
- **Colour:** footage as generated, only matched for brightness between shots. No grade or grain filter.
- **Sound:** the polisher and cloth sounds we already own (`ad/audio/asmr/p1.mp3`, `p2.mp3`, `amb.mp3`) as the main track, the original Aureus underscore (`ad/audio/music.mp3`) about 13 dB under. Master at -14 LUFS. A no-music version is also exported for adding a trending track.
- **Cover image:** slide 3 of the carousel look (polisher close-up) with "Panel by panel."

## Left out on purpose
- `hook.mp4` (swirl marks in the sun) and `macro.mp4` (water beading): together with the finished car they would read as a before/after result, and an AI before/after is a fake result under Australian Consumer Law.

## Known faults of the free draft
- The AI van (Hyundai badge, garbled plate) is behind him in shots 2, 4 and 6.
- The car is recognisably a BMW shape; the front grille and part of a plate show in shot 6. I will blur the plate.
- Fixing the van needs new shots (9.75 credits each, cap 22 for this post); not spent unless you ask.

## Caption
Polishing is slow work, and that's the point. We go panel by panel, wipe it down, check it under the light, then go again.

Polish is in our Gold package ($199), and the Aureus package ($299) adds a clay bar and high-gloss machine polish. Workshop in Victoria Park or at your place.

#paintcorrection #carpolish #perthcardetailing #cardetailingperth #victoriapark #detailing #perth

Posting note: turn on the platform's AI-info label.

## How it is built
- Edit with ffmpeg; captions with `Tools/reel_captions.py` (fetched from branch `claude/toyota-promo-video-content-682698`, `--no-ai-label`); end card adapted from `Tools/monsoor_end_card.py` in Aureus colours.
- Output: `Aureus-Reel-Panel-By-Panel.mp4` and `-NO-MUSIC.mp4` (kept on this Mac, not in git), `cover.png`, `caption.txt`.
- Checks: watch the full reel, check each label for spelling and price, check no cut lands on a still pose, check loudness, check the plate blur.
