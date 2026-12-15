# Jeep Cherokee post video (4:5): type, motion and design rules

Proposal, 16 Dec 2026. Applies to the 1080 × 1350 feed video and, once approved, to the 9:16 reel.
Motion tests: `type-tests/renders/type-tests.mp4` (local only) and `type-tests/options-strip.jpg`.

## The concept: the words break the mould too

The shoot's idea is "They broke the mould": the 2012 KK was the last square-shouldered Cherokee, and in every frame the car is breaking out of a clay mould. Until now the type just appeared on top of that story. From here on the type tells the same story:

1. **Cast.** A pale navy imprint of the word appears, like a shape pressed into the wall.
2. **Pour.** Navy pours up into the imprint from below, with a liquid edge.
3. **Break out.** On the beat, the word punches forward (4.5 %) and settles.

The orange paint is thrown, never placed: it always lands one beat before the word it sits behind.

## What was wrong with v1 (audit)

| Finding | Rule or law broken | Fix |
|---|---|---|
| Every hero word used the same move: zoom down from 1.35–1.6× with a 10–14 px blur | CLAUDE.md "AI tells": the same shot repeated; Law of Similarity used against us (everything looks equal) | One signature move (cast, pour, break out) with varied timing, plus one different peak move on the end card |
| Every small line did the same 10 px fade-up | Same as above | Lines rise out of a slot (masked), so they appear to come out of the ground |
| Text alignment changed slide to slide (centred, right, left) with no system | H6 (grid), Law of Common Region | Two text zones per slide on a 64 px margin grid; fine print always in the same place |
| Cover had three focal points: CHEROKEE, price and phone | H1 / Von Restorff: one dominant element per view | Cover keeps CHEROKEE and the price; the phone moves to the end card only |
| km counter used proportional digits, so its width jittered while counting | H12: tabular figures in numbers | `font-variant-numeric: tabular-nums` on every number |
| Hero tracking −0.07 em: letters touched and left hairline seams at the joins | H11 (documented type levels), craft polish | Tracking −0.045 em, so letters never touch |
| Navy kicker and logo sat on the clay wall at low contrast | H14: contrast | Colour follows the background (rule 3) |
| Animated blur on large gradient type | Animation performance: keep blur off big layers | No animated blur at all |

## Rules

### 1. Content per slide
- One hero word, at most one number, at most one supporting line, and the fine print. Everything else goes in the caption.
- The price appears twice only: on the cover and on the end card, always with "+ STAMP DUTY".
- The phone number appears once, on the end card, in orange.

### 2. Type scale (Montserrat only)
| Level | Size | Weight | Tracking | Notes |
|---|---|---|---|---|
| Hero | 186–296 px, sized to fill the zone | 900 | −0.045 em | Line height 0.84, uppercase |
| Number | 112–176 px | 900 | −0.045 em | Tabular figures; units at 0.5 em |
| Line | 28 px | 800 | +0.13 em | Uppercase, dot separators |
| Kicker | 26 px | 800 | +0.30 em | Uppercase |
| Fine print | 24 px | 600 | +0.01 em | Sentence case; nothing smaller than 24 px |

### 3. Colour follows the background
- Light wall or floor: navy vertical gradient (#3A6AAE → #0F2747 → #081528).
- Clay wall or dark interior: warm-white gradient with a soft navy shadow.
- Orange (#FF5F15) is for the paint splashes and the phone number only, under 10 % of the frame. Dot separators turn navy when they sit on orange.
- No other colours, no boxes, no flat gradient panels, no outlines, no glow.

### 4. Layout
- 64 px side margins. Two text zones per slide: the **hero zone** (top band, y 44–300, or bottom band, y 900–1240, whichever the car leaves empty) and the **info zone** (bottom band, on the side away from the car).
- Fine print always bottom left: x 64, y 1288.
- Nothing in the bottom-right 120 × 120 px corner (Instagram and Facebook put the mute icon there).
- Splashes only ever sit behind type, never on the car.
- One contact shadow for every hero word: `drop-shadow(0 12px 22px rgba(8,21,40,.30))`.

### 5. Motion grammar
| Element | Move | Timing | Ease |
|---|---|---|---|
| Hero word | Cast (imprint fades in, 1.05 → 1) | 0.22 s | ease-out |
| | Pour (navy rises with a liquid edge) | 0.44 s | in-out |
| | Break out (scale 1 → 1.045 → 1) | 0.07 s up, 0.42 s settle | out, expo-out |
| Paint | Thrown (scale 0.25 → 1, small rotation) | 0.22 s, one beat before the word lands | back-out |
| Number | Rises out of a slot, counts up | 0.5 s rise, 0.7 s count | expo-out |
| Supporting line | Rises out of a slot, 0.2 s after the number | 0.45 s | expo-out |
| Slide change | Whole slide pushes left; no per-element exits | 0.42 s | expo-in-out |
| **Peak (end-card price only)** | **Crack and snap**: the price arrives in two halves split along a jagged crack, slams together on the beat, and keeps a hairline offset | 0.3 s in, 0.45 s settle | expo-in, expo-out |

- Big moves land on the beat (170 bpm, one beat = 0.354 s). Slide lengths stay varied (6–13 beats), never metronomic.
- Vary the signature move by timing (lands on beat 1 or 2) and by pour direction (from below on front views, from the left on side views), so it never feels stamped out.
- The cover's CHEROKEE is on screen from frame 0 (it is the thumbnail); it only does the break-out punch.

### 6. Render and performance rules
- Animate `transform` and `opacity`. Nothing that triggers layout (`width`, `height`, `top`, `left`, `margin`, `letter-spacing`).
- No animated blur. No animated CSS variables.
- Clip-path shapes are driven by a seek-safe proxy that writes the shape each frame. A plain GSAP clip-path tween inside a HyperFrames scene jumps to its end state instead of animating (tested 16 Dec 2026).
- Static clip-paths (the crack halves) are fine; the halves move with transforms only.
- Counters write text through one proxy with tabular figures, inside a fixed box.

### 7. Sound (unchanged)
- Music: "Exhilarate", Kevin MacLeod (CC BY 4.0), about 13 dB under the hits.
- Pour = mud; break-out = punch or slam; paint = splat; crack and snap = boom with debris; swipes = whoosh. All CC0 or CC BY, credited in the caption.

## The three options tested

| Option | What happens | Fits the concept | Risk |
|---|---|---|---|
| **A · Mould, pour, punch** | Pale imprint, navy pours in, punch on the beat | Strongest: the word is literally cast and breaks out | Slightly slower to read (about 0.6 s to full word) |
| **B · Crack and snap** | Word arrives in two cracked halves that slam together | Strong: the broken mould | Too violent to repeat on every slide |
| **C · Thrown** | Letters fly in along the paint's throw line, skewed by speed | Weak: energy, not the story | Generic kinetic type; closest to what every other ad does |

**Recommendation:** A as the signature on slides 1–6, with B used once as the peak on the end-card price (Peak-End rule). C is not recommended.
