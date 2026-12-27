# 2014 Toyota HiAce Commuter: real-yard walkaround ad (plan)

Written 28 Dec 2026. Nothing is generated yet. Waiting on the owner's go.

## Insight
The buyer is checking a tool, not admiring a car. A transport operator, care provider or family wants to see the lift, the wheelchair space, the step and the odometer before they drive to Victoria Park.

## Idea
The walk a careful buyer would do themselves, filmed like a phone in the yard: up to the van, round to the back, the lift, the side door, down the cabin, the odometer. No presenter, no announcements. The van does the talking.

## Story (about 29 s, 9:16, 1080 × 1920)
| Time | Shot (real photo it starts from) | Generated length | Camera | On screen | Sound (made with the shot) |
|---|---|---|---|---|---|
| 0–4 | Front three-quarter under the carport (`20261203_172335`) | 4 s | Two slow steps toward the front corner | 2014 Toyota HiAce Commuter · $34,990 + stamp duty | Yard air, footsteps on concrete |
| 4–7 | Rear, straight on (`172120`) | 3 s | Small step in, slight rise | none | One footstep |
| 7–12 | Rear door open, lift folded (`172145`) | 5 s | Slow push in, then hold still | Wheelchair lift | Quiet cabin air |
| 12–15 | Side door, step and grab rails (`172412`) | 3 s | Tilt up from the step to the seats | Side entry and step | Footstep on the step |
| 15–19 | Cabin floor tracks and seats (`172151`) | 4 s | Slow move down the aisle | Seats move or come out · room for 2 wheelchairs | Cabin room tone |
| 19–22 | Passenger cabin, high roof (`172307`) | 3 s | Small pan across | Air con front and rear | Cabin room tone |
| 22–25 | Odometer (`172252`) | 3 s | Handheld hold | 208,725 km · 3.0L turbo diesel · automatic | Quiet |
| 25–29 | End card | made locally | Still | Logo · $34,990 + stamp duty · 6-month warranty included · 530 Albany Highway, Victoria Park · 0434 137 393 · MV Dealer Licence MD32748 | Room tone out |

Shot lengths vary on purpose (3 to 5 s) and each cut lands on movement.

## Cast, wardrobe, props
None. No people appear, so no consent or likeness questions.

## Location
The real yard, from our own photos. This sets aside the usual Monsoor background (the Japan auction yard element) because the owner asked for the real yard scene for this ad.

## Method (Happy Wan, chosen by the owner 28 Dec 2026)
1. Start frames: the corrected real photos (white balance, gentle straightening), cropped to 9:16.
2. Animate each with Higgsfield **Happy Wan** (`happy_wan`, mode generate, 1080p, 9:16), one shot per photo with the photo as `start_image`, so the first frame is the real van. Happy Wan takes whole-second lengths from 2 to 45 s, so each shot is generated at the length it is used. Real speed, no retiming.
3. Sound comes with each shot (`generate_audio`): yard air, footsteps, cabin room tone. The prompt says no music and no voice. If a shot's sound comes back with music, that shot is muted and gets plain room tone in the edit.
4. Not used: Happy Wan's single long take from reference images. A start image cannot be combined with reference media, so a long take would have the model redraw the yard and the van from references instead of starting on the real photo. That risks the van drifting from the real one. Quoted for comparison below.
5. The lift stays folded. We have no footage of it working, so it is not animated moving. A 10-second phone clip of the real lift going down and up would replace shot 3 and make the ad stronger.
6. Check every clip against its photo: badge, wheel covers, the rear sticker, seat count, right-hand drive. Any clip where the van changes is rejected. Fallback for a rejected shot is a slow push on the real photo, which costs nothing.
7. Edit on this Mac with ffmpeg: small frosted labels, Monsoor logo top left, light white-balance match only. Music is added from the Facebook library at upload.
8. File every job in the Higgsfield Monsoor Motors project, Cars folder, and log it.

## Credit budget
Balance today: 2,517 credits. Happy Wan quotes (full prompt, 9:16, with audio): 20 credits for 5 s at 1080p, 12 for 3 s at 1080p, 10 for 5 s at 720p. That is 4 credits a second at 1080p.

| Item | Credits |
|---|---|
| 7 shots, 25 s in total at 1080p | 100 |
| Up to 3 retakes (about 16 each) | 48 |
| **Cap** | **150** |

Shot 1 is made first (16 credits) and checked before the other six. The quotes were taken without the start photo attached, so shot 1 is re-quoted with the photo before it runs.
For comparison: one 22 s multi-reference take on Happy Wan is 88 credits a take; the same 5 s shot is 12.5 on Kling 4.5 preview and 80 on Seedance 2.5 at 1080p.

## Truth checks
- Price shown as $34,990 + stamp duty: owner to confirm.
- Seat count is left off the video until the owner confirms it (listing says 14, his demo card said 12).
- "Lift", not "ramp": the photos show a Ricon platform lift.
- No NDIS approval wording, no delivery, no finance or deposit wording.
- Copy describes the van, never the viewer's disability or health (Meta rule).
- Van is shown in its real condition; number plate is not visible in the chosen shots (checked again on the clips).
- Labelled as AI-assisted where Meta asks, since the camera movement is generated.

## Deliverables
- `walkaround_9x16.mp4` (about 29 s) for Reels, Stories and feed.
- A 1:1 crop for feed and Marketplace.
- The 8-card carousel already made, as the second creative.
