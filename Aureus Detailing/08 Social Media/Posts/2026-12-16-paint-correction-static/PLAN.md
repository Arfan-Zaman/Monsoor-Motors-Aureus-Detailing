# Post 3: static "One-step or two-step?" (paint correction)

**When:** Wed 16 Dec 2026, 5:30 pm Perth · **Format:** single image, 1080×1350
**Keyword:** swirl mark removal / paint correction Perth
**Cost:** 0 credits. Free draft from stills we already own. Status: PLAN, waiting for the owner's yes.

## The scene
Two photos side by side across the top 60% of the post, same maroon car and afternoon light as Posts 1 and 2:
- **Left, "The problem":** extreme close-up of the paint in the sun, covered in fine swirl marks (`ad/stills/hook-still.png`). Small glass label: "Swirl marks".
- **Right, "The fix":** the master leaning over the bonnet with the machine polisher, face, hands and polisher all in frame (`ad/stills/p1.png`). Small glass label: "Machine polish".

A thin aqua line divides the two photos. Chrome logo with "by Monsoor Motors Pty Ltd" top left.

## The text (navy glass panel, bottom 40%)
- Kicker: PAINT CORRECTION · EXTRAS
- Headline: **Swirl marks? Two ways to fix them.**
- Two cards side by side:
  - **One-step · $120** — "A single-stage machine polish for light swirl marks, haze and oxidation."
  - **Two-step · $200** — "A heavy compound cut, then an ultrafine finishing polish, for deeper scratches and swirls."
- Footer: "Added to any package. We look at your paint first and tell you which one it needs."

Prices and wording are the booking page's own. The page's percentage figures ("50 to 65%", "85 to 95%") are left out until the owner confirms them.

## Why it is not a before/after
The left photo shows what swirl marks are; nothing claims it is a customer's car or shows an "after" of the same panel. It is an explainer, labelled AI with the platform toggle.

## Known fault of the free draft
- The AI van (Hyundai badge) is behind the master in the right photo; the tighter crop hides most of it.

## Caption
Not every scratch needs the same fix. Light swirls and haze usually come out with a one-step machine polish ($120 extra). Deeper scratches need a heavier cut and then a fine finishing polish, our two-step ($200 extra).

Bring the car to 530 Albany Hwy or ask us to look at it on your driveway, and we'll tell you which one it needs before we start.

#paintcorrection #swirlmarks #carpolish #perthcardetailing #cardetailingperth #perth

## How it is built
`Tools/aureus_carousel.py` gets a two-photo option and price cards; output `01-paint-correction.png` + `caption.txt` in this folder. Checks: full-size view, prices against the booking page, text margins.
