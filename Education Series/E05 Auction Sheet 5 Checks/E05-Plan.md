# Car Smarts E05: "13,000 km = good car? Wrong." 5 checks on an auction sheet

**Reference:** CarLab reel "How to check auction sheet" (Facebook, 85 s, about 704k views). Same lesson and order, rebuilt in Monsoor's own look and words. Not a copy of their graphics, audio or sheet.
**Status:** plan, 13 Dec 2026. Waiting for Arfan's OK before any voice or render.

## What the reference does (why it works)
- Hook in 4 s: a big low-km number, then "Wrong!" A common belief is busted, so you keep watching.
- One real sheet stays on screen; the camera moves box to box, and each box gets a white card with the meaning.
- Five numbered checks with a progress bar: Grade → Mileage (ex-rental flag) → Chassis no. → Body map codes → Inspector comment.
- Payoff: the comment matches the A1 on the map, so "sheet = car".
- Checklist recap, then Save / Share / Follow.

## Our version
- **Format:** 9:16, 1080×1920, 30 fps, about 75 s (organic). Text inside the safe area (clear of the top 250 px and bottom 400 px).
- **Look (brand colours only):** warm white #F7F5F2 frosted background with soft navy tints; white cards with a navy #0F2747 type; orange #FF5F15 only for rings, the "WRONG" stamp and the step dots. Montserrat. No green (ticks are navy/orange).
- **Sheet:** an "Example sheet" redrawn in HTML (Toyota C-HR, made-up chassis number), labelled EXAMPLE on screen, as in E01.
- **Voice:** Car Smarts narrator, Higgsfield preset 30fc8796 (seed_audio), brisk pace; every line transcribed back to check the words.
- **Sound:** soft paper and tick sounds on each card, low music bed about 13 dB under the voice.
- **Captions:** burnt in, 2–4 words, Montserrat Bold.

## Script and storyboard
| # | Time | Voiceover | On screen |
|---|---|---|---|
| 1 | 0–3 | "Only 13,000 km. So it's a good car, right?" | Car card; km counter rolls 4,994 → 13,354. Headline "Low km = good car?" |
| 2 | 3–5.5 | "Wrong. Check this sheet first." | Orange "WRONG" stamp; line strikes the headline; example sheet flies in. |
| 3 | 5.5–11 | "Buying a Japanese import? Every auction car is inspected, and this sheet records its real condition." | Japan → Perth dotted route, then a 3-step line: Auction → Inspection → Auction sheet. |
| 4 | 11–19 | "Check one: the grade. 4.5 is very good, just light marks. Beside it, exterior and interior: B and B, tidy inside and out." | Progress 1/5. Grade box zooms out of the sheet; "4.5" card, then EXT B / INT B cards. |
| 5 | 19–30 | "Check two: kilometres. Low isn't enough. See レンタ here? It means rental, so this car was a rental in Japan. And today's odometer must read the same or a little higher. Never lower." | 2/5. Km box; "Low km ≠ safe" warning; レンタ ringed → "Ex-rental" card; Sheet 13,354 km = Odometer ? |
| 6 | 30–38 | "Check three: the chassis number. The sheet and the car must match exactly. One character off? Stop." | 3/5. Chassis box; Sheet = Car; ZYX10-2104417 vs ZYX10-2104418, last digit orange, "STOP". |
| 7 | 38–52 | "Check four: the car map. A is a scratch, and 1 means small. G is a chip in the windscreen. W is a repair mark or wavy panel. X: a part needs replacing. XX: already replaced." | 4/5. Car diagram; codes pop on panels; legend builds below. |
| 8 | 52–62 | "Check five: the inspector's notes. Here: slightly dirty inside, a small scratch outside. That's the A1 on the map." | 5/5. Japanese note line with English chips; A1 on the map ringed: "matches". |
| 9 | 62–66 | "The sheet and the car should tell the same story." | Sheet = Car. |
| 10 | 66–71 | "Pre-ordering with Monsoor? You see the auction sheet before we bid." | Checklist recap of the 5 checks. |
| 11 | 71–75 | "Save this, and send it to a mate who's buying a car." | Save / Send buttons, then end card: logo, 0434 137 393, monsoormotors.com.au, 530 Albany Hwy, Victoria Park. Small print: "Example sheet. Layouts and grade rules vary between auction houses." |

About 170 words. Shot lengths vary (2.5 s to 14 s), cuts land on motion.

## Facts checked
From E01's fact-checked notes (USS rulebook via Jalopnik, Integrity Exports): 4.5 = very slight marks; interior B = good, tidy; A = scratch, 1 small to 3 big; G = stone chip in glass; W = repair mark or wavy panel; X = needs replacing, XX = replaced. レンタ on a sheet marks an ex-rental. Monsoor shows pre-order customers the sheet before bidding (Arfan, 1 Dec).
**One fix to the reference:** CarLab says "X = parts changed". The correct meaning is X = needs replacing and XX = already replaced, so ours says that.

## Tools (chosen after comparing the options online)
- **HyperFrames** (HeyGen, Apache 2.0) plus its official skills `hyperframes`, `hyperframes-registry` and `media-use` (already installed): HTML + GSAP rendered to MP4, deterministic and editable. Picked over Remotion for card-and-text explainers; Remotion's skill is popular too, but it is React-based and would add a second pipeline.
- **Higgsfield seed_audio** for the narrator voice; **whisper.cpp large-v3-turbo** (downloaded today, also reads Bangla) to transcribe and check every line and time the captions.
- **ffmpeg** for the final mix and the loudness check.
- Not used: `reverse-any-video`, which copies a video frame for frame including its audio. That would be copying CarLab, not making our own.

## Deliverables
`E05-Auction-Sheet-5-Checks.mp4` (with music), `…-NO-MUSIC.mp4`, cover PNG, captions and a Facebook post pack. Videos stay local (not in git).
