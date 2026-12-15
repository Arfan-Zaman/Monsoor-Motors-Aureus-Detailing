# Jeep post video: display font research (16 Dec 2026)

Arfan asked to change the font and research design ideas first. Nothing is rebuilt until a font is chosen.

Sheets in this folder:
- `font-options.jpg`: the cover, LIMITED and end-card slides set in six faces.
- `hero-closeups.jpg`: CHEROKEE and the price at full size, one row per face.
- `anybody-width-axis.jpg`: one variable font from width 50 to 150, the basis of the animation idea.

Source script: `specimens.py`.

## What the research says

- **Rugged 4x4 brands build their own wide, engineered type.** INEOS commissioned a custom face, "Formula 4X4", for the Grenadier (Wonderhood Design with Pangram Pangram). It is drawn from the car's machined, embossed, round-edged details. Source: [pangrampangram.com](https://pangrampangram.com/blogs/font-in-use/ineos-grenadier). Land Rover's DEFENDER bonnet lettering is also custom, wide lettering, not a public font. Takeaway: the type should look made the way the car is made, not picked from a menu.
- **2026 type trends** ([Creative Bloq](https://www.creativebloq.com/design/fonts-typography/breaking-rules-and-bringing-joy-top-typography-trends-for-2026)): type that tells a story, "mutant heritage" (classic forms with a crafted twist), deliberate friction (imperfection reads as authentic), variable fonts, and kinetic type. A variable font whose shape changes in motion covers three of these at once.
- **Our own story:** the 2012 KK was the last square-shouldered Cherokee, and in the shoot it breaks out of a clay mould. The font should feel square-shouldered and should be able to "break out".

## How each face was judged

1. **Story:** does it feel square-shouldered or cast?
2. **Monster weight:** a real Black/900.
3. **Reads in one second** on a phone over the clay and car photos.
4. **Numbers:** $8,980, 141,900 KM and 0434 137 393 must look strong and be unmistakable.
5. **Licence:** free for commercial video.
6. **Brand fit:** pairs with Montserrat, which stays for the kickers, lines and fine print (the brand font).

## The six faces

| # | Face | Look | Story | Reads in 1 s | Numbers | Verdict |
|---|---|---|---|---|---|---|
| 0 | Montserrat Black (now) | Round, friendly geometric | Weak | Yes | Good | Baseline. Safe, generic |
| 1 | Boldonse | Tall, tight 70s poster | Retro, not 4x4 | Yes | The comma is tiny ("141.900") | Strong, but the wrong era for this car |
| 2 | Archivo Expanded Black | Wide, neutral, engineered | Square stance | Yes | Clean | Solid but faceless |
| 3 | Big Shoulders Stencil | Condensed stencil, utility | Strongest "cast in a mould" idea | **No**: CHEROKEE breaks up over the clay | Price looks great | Good for one word, not a whole system |
| 4 | **Anybody** (variable width 50–150) | Wide and planted at 125–150; crushed at 50 | **Strong**: the font can squeeze and burst | Yes at width 110–130 | Clear | **Recommended** |
| 5 | **Saira Expanded Black** | Squared, rounded-rectangle forms, like machined badges and dash readouts | **Square-shouldered**, matches the INEOS "machined" idea | Yes | Squared 0, 8 and 9 look engineered | **Runner-up** |

All six are under the SIL Open Font License 1.1: free for commercial use and fine to render into videos and images.

## Recommendation: Anybody, with a "squeeze and burst" animation

- **Styling:** Anybody Black at rest width about 120 (wide, planted, square-shouldered), navy gradient fill, the same contact shadow. Numbers use the same face with tabular figures. Montserrat stays for everything small.
- **Animation (the font itself moves):** each hero word appears crushed at width 50, as if jammed in the mould. On the beat it bursts out to width 140, then settles at 120. The paint splash lands one beat earlier. This replaces the "cast, pour, punch" move. The end-card price keeps the one-off crack-and-snap as the peak.
- **Why not Saira?** Saira looks the most like a 4x4 badge in a still frame, but it can only move with the same transforms any font has. Anybody's width axis makes the "break out" happen inside the letters, which no other option can do. If Arfan prefers the badge look, Saira with "cast, pour, punch" is a strong second.
- **Render note:** animating a font's width is a layout change, which the performance rules normally avoid. It's acceptable here because HyperFrames renders each frame offline (there's no live frame budget to miss), and each hero sits in its own absolutely positioned box, so nothing else moves. The width will be driven through the same seek-safe proxy used for clip-paths.

## Next step (after a pick)

1. Download the chosen font file from Google Fonts' GitHub (OFL) into `post-video/assets/fonts/`. This needs Arfan's OK, since it's a download.
2. Run a short motion test of the chosen face on the LIMITED slide, as before.
3. Rebuild all seven slides, add sound, render, and set loudness.

## Round 2: monster type (Arfan, 16 Dec 2026)

Arfan's answer to the six faces was "monster type": the words themselves must be monstrous. Sheets: `monster-options.jpg` (six of the fattest open-licence faces at monster scale) and `monster-shortlist.jpg` (the best four, larger). Script: `monster.py`.

**What makes type "monster"** (tested, not assumed):
- **Height, not just weight.** Wide faces (Mona Sans, Unbounded, Anybody) reach the frame edges before they get tall, so they stay short, around 120 px. A tall condensed Black face fills 300–470 px and dominates the frame.
- **The car in front of the word.** On the cover and on LIMITED, the car cut-out sits over the lower part of the word, so the car looks as if it's driving out through it. That is the "broke the mould" idea done with type, and it adds depth no font can give on its own.
- **Bleed for words, never for numbers.** Hero words can run slightly off the frame edge and still read (CHEROKEE, LIMITED). The bleed test cut the "$" and "0" off the end-card price and ran it into the kicker line, so prices and the phone number always sit fully inside the frame.

| # | Face | Verdict |
|---|---|---|
| M1 | Mona Sans Expanded Black | Wide and premium, but short at full width: not monster |
| M2 | Unbounded Black | Same problem; rounded and techy |
| M3 | Dela Gothic One | Chunky and readable, but squat |
| M4 | Climate Crisis | The fattest, but too fat to read: its counters close up and the phone number becomes a blob. Rejected |
| **M5** | **Big Shoulders Black** | **Monster.** Tall condensed Black, 300–470 px high, reads over the clay, and its numbers are clear. **Recommended** |
| M6 | Anybody Black, width 115 | Solid, but short at full width |

**Recommendation: Big Shoulders Black at monster scale** (SIL OFL 1.1). Rules:
- One hero word per slide, as tall as the zone allows. The car cut-out sits in front of it wherever the photo has the car below the word: cover, LIMITED, the side view and the rear view.
- Words may bleed up to 4 % past the frame edges; numbers never bleed.
- Montserrat stays for the kickers, lines and fine print.

**Animation that suits it:** the word rises from behind the car. Because the car is in front, the letters appear to climb up out of the clay behind the roofline, staggered letter by letter, and land with weight on the beat with a small camera jolt. The motion is transform only. The price slams in last, using the one crack-and-snap on the end card.

**To build it:** download the Big Shoulders font file (variable weight, SIL OFL) from the official Google Fonts repository on GitHub. This needs Arfan's OK. Cut the car out of the remaining plates with the house BiRefNet tool (local, free). Run a motion test on LIMITED, then rebuild the seven slides.
