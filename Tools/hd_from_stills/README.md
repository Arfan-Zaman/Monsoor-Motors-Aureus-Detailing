# HD from stills (free, local)

Turns a low-resolution AI video draft into 1080x1920 by putting the fine detail of our own sharp stills back into matching frames. Real-ESRGAN covers fast movement. Made for the 31 Dec 2026 warranty reel; no credits.

1. Make a work folder with the draft `raw.mp4`, the stills, and `hd/src`, `hd/sr`, `hd/maps`, `hd/out`. Set `HD_WORK` to it.
2. Extract frames: `ffmpeg -i raw.mp4 -fps_mode passthrough hd/src/%04d.png`
3. `hyb.py`: set the still names in `S`. `fuse.py`: set the cut frame `CUT` and which still covers which frames in `key()`, and the frame count (337).
4. `sr.py "range(1,219)"`: upscale movement frames (about 4 s each on the M5).
5. From `$HD_WORK/hd`, run `maps.py <still> "range(a,b)"`, then `fuse.py "range(a,b)"`. Three or four at once is fine.
6. Join `hd/out` with ffmpeg and check a side-by-side at full size.

Needs stills with the same framing as the shots (use them as references when generating the draft). Run with `/opt/miniconda3/bin/python -I`.
