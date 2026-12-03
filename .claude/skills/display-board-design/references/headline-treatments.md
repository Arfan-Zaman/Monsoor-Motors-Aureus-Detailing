# Headline and service-list treatments for outdoor boards

Tested on the 602 x 207 cm Monsoor banner (`Display Board/Banner-Cutout.html`, switch `?h=slab|stack|bright|speed`). All four print correctly to PDF and pass the sun test. Use them as starting points; pick three that differ in idea for any options round (SKILL.md section 8).

## Why a headline looks boring
- Every word the same size, in the same colour, in a neat stack: the eye has nowhere to land.
- A box behind each word: reads as a form or a menu, not a message.
- Effects that only show up close (thin outlines, soft glows, fine gradients): invisible at 30 m, or worse, they blur the letters.
What works from the road is **contrast of scale** (one huge thing), **contrast of tone** (the brightest thing on the board), or **direction** (a slant that suggests motion). Use one of those per treatment, not all three.

## B. Type block ("stack"): size does the shouting
Each word is scaled so every line is exactly the same width, so short words become huge (BUY is about 38 cm tall, IMPORT about 18 cm). The last line sits reversed on a navy bar to anchor the block. No boxes behind the big words.
- Fit to width after the font loads: set the font size to 100 px, measure `getBoundingClientRect().width`, then size = 100 x target width / measured width. Run it in `document.fonts.ready.then(...)` and render with `--virtual-time-budget=4000` so headless Chrome waits.
- Place by **capital tops**, not text boxes: Montserrat capitals start about 0.155 em below the box top and are 0.70 em tall. Spread the gaps so the block's top and bottom match the column next to it.
- Works best when the widest word goes last and sits where the layout leaves the least width (on the Monsoor banner, the circle's ring cuts into the bottom-left).

## C. Bright block: the brightest marks on the board
Same block as B, but the big words are warm white with a solid navy extrusion (14 x 1 px `text-shadow` steps, no blur) and navy full stops. White on orange alone is only 2.8:1, so the navy edge is essential: it gives every letter a dark outline that survives glare. This is the treatment to use when the owner says "people should look at these first".

## D. Speed bars: motion
Three navy bars with `transform: skewX(-12deg)` and `transform-origin: 0 100%`, each moved right by `tan(12deg) x (distance from the bottom)` so their leading edges form one slanted line. A 14 px warm-white inset stripe on the leading edge, warm-white text, orange full stops, a short copper long shadow. Car-badge energy; good for a sportier brief.

## A. White slabs (the version the owner called boring)
Navy words on equal warm-white slabs with a copper long shadow. Very legible but static: three identical rectangles. Keep it only as a comparison baseline.

## Effects that print and survive sun
- Long flat shadows: stacked `text-shadow` or `box-shadow` steps of 1 px with no blur. A blurred text-shadow printed as a dark box in Chrome's PDF (3 Dec 2026).
- Gradients inside shapes are fine (`linear-gradient`, `radial-gradient`). CSS `mask` and `backdrop-filter` are dropped in the PDF: bake fades into the image alpha instead.
- Avoid offset outlines (`-webkit-text-stroke` echoes): at banner size they read as double vision.

## Checks for any treatment
- Measure clearance from round shapes: outer ring edge x = cx - sqrt(R^2 - (cy - y)^2) for each row's top and bottom y; keep at least 40 px (8 cm).
- Measure the padding inside bars from the rendered pixels; even left and right padding within about 5 px.
- Render the PDF, rasterise it with `pdftoppm`, and compare with the PNG (a mean pixel difference of about 5 is normal anti-aliasing; a big jump means something was dropped).
