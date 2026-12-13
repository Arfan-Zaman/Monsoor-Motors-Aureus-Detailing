# We buy cars: yard reel, shot plan (v2)

Reference: Facebook reel 1013936221552541. Measured: **6.000 s, 180 frames at 30 fps, 1440×2560, one continuous take** (no cut). Speech runs 0.08–5.84 s.

## Script (word for word, same intent)
"We are looking to buy cars of any age, make or model. If you're looking to sell your car, come on down today and chat to our buyers."

## Camera: one continuous gimbal take, 35 mm, f/2.8, chest-to-hip height

| Time | What the camera does | What she does | Line |
|---|---|---|---|
| 0.0–0.8 s | Starts low (about 1 m) just behind the rear corner of a parked white Toyota C-HR; its tail-light fills the left edge, soft and out of focus. Slow truck right past the car while easing forward. | Already walking toward camera down the centre aisle, about 10 m away, billboard high behind her. | "We are looking to buy cars…" |
| 0.8–3.2 s | Car clears frame. Camera slowly backs up and rises slightly, keeping her centred; gentle handheld breathing, no zoom. Rows of Toyota C-HR, Prius and Harrier on both sides lead the eye to her. | Walks at an easy pace, talking, small hand gestures. | "…of any age, make or model. If you're looking to sell your car," |
| 3.2–6.0 s | Camera settles to a stop, slightly low angle, medium-full frame (knees up). Billboard upper left, partly cropped by the frame edge; white Toyota Harrier side behind her right shoulder. | Stops about 1.5 m from camera, hands clasped, warm eye contact, nods on "today", smiles at the end. | "come on down today and chat to our buyers." |

**Light:** bright Perth sun from the right side, long crisp shadows across the brick pavers (as in the reference), blue sky, natural colour. Shallow focus: cars soft, her face sharp.

## Generation
1. Opening keyframe (gpt_image_2_6, 9:16): the 0.0 s frame above. References: character sheet + final billboard.
2. Video: Seedance 2.5 omni_reference, 6 s, 9:16. Start image = keyframe; references = character sheet + billboard. Native audio with her line, outdoor ambience, no music. 480p draft first, then 1080p final of the approved draft.
3. Edit (free, ffmpeg): trim to exactly 6.000 s (180 frames, 30 fps), 1080×1920. White captions one phrase at a time, lower-middle like the reference, timed to her words. "AI-generated" label small, top-left.
