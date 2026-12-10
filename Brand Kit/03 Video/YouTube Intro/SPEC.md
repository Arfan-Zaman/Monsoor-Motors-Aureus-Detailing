# Monsoor Motors: YouTube intro (30 s, version 2: 3D)

1920×1080, 60 fps. The music is the clock: 120 BPM, 1 bar = 2 s.

**Look:** one continuous Three.js world (`compositions/world.html`): a night drive down a navy road under a navy-gradient sky with an orange horizon band, a city of lit towers set well back, and orange taillight and white headlight trails. Traffic keeps left, as in Australia. Text is HTML layered on top (`hook`, `promise`, `pillars`, `trust`, `logo`).
**Palette:** navy #071426 / #0F2747 / #16365F; orange #FF5F15 / #C2410C / #FFB27F (gradients); warm white #F7F5F2. No other colours.
**Logo:** official artwork layers only, with no recolouring, glow or rotation. The 3D sun glides into the exact screen spot of the logo's sun (x 1010, y 265, r 131 px), then the official sun takes over.

| Time | Beat | 3D world | Text |
|---|---|---|---|
| 0–4 | Hook | Low, fast, slightly shaky drive; trails streak past | "Buying a car / shouldn't feel like / a **gamble.**" |
| 4–8 | Promise | Camera rises; the sun rises over the skyline; road reflection | "At Monsoor Motors, we do it / the **honest** way." |
| 8–12 | 01 Import | Dotted globe on the right; an orange route draws Japan → Perth, the pin lands | IMPORT · Hand-picked at Japanese auctions · auction sheet before we bid |
| 12–16 | 02 Buy | 3D gauge: segments light up and the needle sweeps | BUY · Quality used cars · finance and warranty |
| 16–20 | 03 Sell | Glossy extruded price tag swings in; an orange tick lands | SELL · Fair offers on your car |
| 20–24 | Promise | Camera rises over the road; traffic thins | Licensed. Local. **Honest.** + licence / Victoria Park / drive-away chips |
| 24–30 | Logo | Impact flash; the sun glides into the logo; the camera settles | Car wipe, wordmark, tagline, contact bar |

Rebuild the audio: `/opt/miniconda3/bin/python -I tools/make_audio.py`, then ffmpeg `loudnorm=I=-15:TP=-1.5` to `assets/music.wav`, and `volume=-4dB` to `assets/sfx.wav`.
