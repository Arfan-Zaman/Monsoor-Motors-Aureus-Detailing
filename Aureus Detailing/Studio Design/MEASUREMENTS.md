# Wash bay measurements (camera solve, 6 Dec 2026)

Worked out from the 18 Nov 2026 site photos, the way a VFX matchmove does it. **Measure on site with a tape before buying materials**; these are about ±10 %.

## Method
1. **Rulers in the photos:** the Lexus RX350 (2nd gen: 1.845 m wide, 4.73 m long, 2.715 m wheelbase) and standard WA face bricks (76 mm brick + 10 mm joint = 86 mm per course).
2. **Vanishing point:** the two awning beams that run back into the bay meet at pixel (976, 610) in photo `8.33.54 PM`. That sets the horizon and shows the phone was tilted 6.1° down and turned 1.6° right.
3. **Phone lens:** 26 mm-equivalent main camera, 4:3 frame (focal length about 1,533 px at 2040 px wide).
4. **Scale:** the Lexus rear is 510 px wide, so it was 5.55 m from the phone. The garage pier's brick courses (36 px each) put the pier at 3.7 m.
5. **Check:** the Blender model was rendered from the solved camera and its edges overlaid on the photo (`01 Clay Renders/camera-match-overlay.jpg`). The awning beams, posts, pier, wall base and car outline line up.

## Results

| What | Size |
|---|---|
| Phone position for photo `8.33.54 PM` | 3.4 m in front of the building, 1.5 m out from the side wall, 1.35 m high |
| Bay width, side-wall face to the post line | **5.4 m** |
| Awning underside | **about 3.55 m** at the wall, rising to about 3.7 m at the posts |
| Awning length | about 14 m, from just in front of the building to 14 m back |
| Posts (white steel, about 90 mm square) | at about 1.5, 4.9, 8.3 and 13.2 m back from the building front |
| Brick side wall | about 15.5 m long, about 3.45 m high to the gutter |
| Roller-door garage | opening about 3.0 m wide × 2.1 m high, room about 6.7 m deep |
| Car when washed | centreline about 2.3 m from the wall, rear about 2.2 m behind the building front |
| Space around the car | about 1.4 m wall-side, about 2.2 m post-side, about 7 m behind the car to the back |

## What this means for the build
- **Sun-block drops:** right side about 14 m (8 drops of 1.83 m) and back about 5.4 m (3 drops). Drop height about 3.4 m, not 3 m. Shade cloth needed is about **37 m, not 24 m**: about $830 instead of $540. Ways back under budget: close only the sun side plus the back end behind the car (about 7.5 m of side and the back = about 6 drops, about 20 m, about $460), and roll the drops up when not filming.
- **Hex light:** a 15-grid kit (about 2.4 × 4 m) fits over the car with about 1.4 m clear to the wall.
- **Wall to paint:** the 15.5 m × 3.45 m side wall is about 53 m². One 10 L tin covers about 40–50 m² per coat on brick, so either paint only the 9 m section behind and beside the car (about 31 m², one tin, 2 coats) or buy a second tin.

Model files: `blender/build_bay.py` (all numbers are at the top), `blender/aureus_bay_*.blend`, and `02 3D Model/` (GLB plus the viewer).
