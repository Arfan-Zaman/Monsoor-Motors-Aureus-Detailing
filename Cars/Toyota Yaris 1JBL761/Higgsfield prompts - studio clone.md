# Toyota Yaris Ascent (white), WA 1JBL·761: studio clone prompts

Monsoor Motors sale listing (stock no. 94). Made 10 Dec 2026 from the 8 real photos in `Original/`.
Same method as the HiAce, MG ZS and Outlander sets: real photo in, same car out on our grey concrete studio.
Owner's instruction for this car: **keep all the flaws**. Every prompt lists the real flaws and says not to repair them.

## Settings
| Setting | Value |
|---|---|
| Model | `gpt_image_2_6`, quality high, 2K, 4:5, PNG. 2 credits a frame |
| Image reference 1 | the real photo of that angle |
| Studio reference | hero: MG ZS hero job `733c2582` (room only). Other exteriors: this car's hero job `13797e6f` |
| Higgsfield folder | Monsoor Motors → Cars, `efcfe4d8-0cbc-4304-b008-bc02d73f9541` |

Framing: 50mm, 1.2 m high, about 8 m away, level, wall-floor line visible. No number plate. No people, flags, other cars or text.

## The real car (checked against the photos)
- 2019 Toyota Yaris Ascent NCP130R MY18, 5-door hatch, right-hand drive, solid white, 1.3L petrol, 4-speed automatic, 111,596 km.
- Wide black trapezoid lower grille, halogen headlights with chrome strips, no fog lamps, steel wheels with silver six-twin-spoke wheel covers, no roof rails, reverse camera above the rear plate.
- Cabin: black and grey check cloth, urethane wheel with audio buttons, cruise control stalk, small touchscreen audio with phone button, manual air conditioning, key ignition.

## Flaws kept (all visible in the frames)
| Flaw | Where it shows |
|---|---|
| Dent with a sharp vertical crease, front centre of the bonnet | 01 hero, 02 front |
| Dirty water marks on the bonnet | 02 front |
| Scuffs, scratches and a small dent low behind the front left wheel (front door bottom corner) | 03 side |
| Faded, blotchy black door-pillar trims | 01 hero, 03 side, 06 driver's seat |
| Scuffed, scratched silver wheel covers | 01 hero, 03 side |
| Small red paint mark on the rear bumper and a chip near the right tail light | 04 rear |
| Used, dusty rubber floor mat; scuffs on the white door sill | 05 dashboard, 06 driver's seat |

## Frames
| File | Angle | Source photo | Job |
|---|---|---|---|
| `01_front34.jpg` | front three-quarter, front-right | 4.10.06 PM (1) + 4.10.05 PM | `13797e6f-8b3b-4a35-8c40-398c788d6093` |
| `02_front.jpg` | front | 4.10.05 PM | `57e6ec1f-7df2-4ed6-9b6b-d8c4f68723cd` |
| `03_side.jpg` | left side | 4.10.07 PM | `a112229d-1408-4d99-8b54-2f41ec187cff` |
| `04_rear.jpg` | rear | 4.10.07 PM (1) | `5dbdd9e6-4288-44ce-ae85-2f6070dc5725` |
| `05_dashboard.jpg` | dashboard | 4.10.08 PM (1) | `45be073a-b0c3-4faa-bd21-5ca9b07440e0` |
| `06_front_seats.jpg` | driver's seat through the open door | 4.10.08 PM | `2d6ee725-1efb-46b9-8891-1dce90b9d3e4` |
| `01_front34_cutout.png` | hero cut-out | hero job | `d3cc0e73-a16e-4603-aea7-e21aae58610a` |
| `07_odometer_real_photo.jpg` | odometer, 111,596 km | 4.10.08 PM (2) | real photo, not generated |

Cost: 6 frames × 2 = 12 credits, plus the cut-out. No rear-seat, boot or rear three-quarter photos were supplied, so none were invented.

## Prompt pattern (hero; the others swap the view and the flaw list)
Professional car-dealer studio photograph of the exact used car in image 1 and image 2: a 2019 Toyota Yaris Ascent five-door hatchback, right-hand drive, plain solid white. Reproduce this exact car with all of its real flaws, do not redesign it and do not repair it. Take the room only from image 3. View: front three-quarter from the car's front-right corner, 50mm lens, 1.2 m high, about 8 m away, level, wall-floor line visible, car about 72 percent of the frame width. KEEP ALL THE FLAWS, clearly visible, exactly as in the photos: [flaw list for that angle]. Do not add any other damage and do not make the car look new or freshly polished. No number plate. No people, flags, other cars, text or watermark. Photorealistic.
