# Mitsubishi Outlander ES 7 Seat (grey), WA 1JCL·153: studio clone prompts

Monsoor Motors sale listing (stock no. 111). Made 10 Dec 2026 from the 15 real photos in `Original/`.
Same method as the HiAce, MG ZS and Outlander 1IKS086 sets: real photo in, same car out on our grey concrete studio.
This is a different car from the 2015 Outlander LS 1IKS086 (newer front, 7 seats, 102,037 km).

## Settings
| Setting | Value |
|---|---|
| Model | `gpt_image_2_6`, quality high, 2K, 4:5, PNG. 2 credits a frame |
| Image reference 1 | the real photo of that angle |
| Studio reference | hero: MG ZS hero job `733c2582` (room only). Other exteriors and boot: this car's hero job `e7e74166` |
| Higgsfield folder | Monsoor Motors → Cars, `efcfe4d8-0cbc-4304-b008-bc02d73f9541` |

Framing: 50mm, 1.2 m high, about 8 m away, level, wall-floor line visible. Prompts say: keep the same used, honest condition; do not add damage and do not make it look new.

## The real car (checked against the photos)
- 2018 Mitsubishi Outlander ES 7 Seat (2WD) ZL MY19, right-hand drive, metallic grey.
- Two chrome bars over a black honeycomb grille, chrome C-shaped bumper pieces, halogen projector headlights with LED daytime strips, no fog lamps, silver skid plates.
- Silver roof rails, window visors, tinted rear glass, black cladding with silver door strips, two-tone multi-spoke alloys.
- Rear: red LED tail lights joined by a chrome strip, "OUTLANDER" badge low left on the tailgate.
- Cabin: black dotted cloth seats, touchscreen audio (shown off), climate control, automatic, electric parking brake. Cluster photo: 100,475 km when photographed in September; the listing says 102,037 km and that figure is used.
- Plate 1JCL·153 in the photos; studio shots show no plate. Paper floor mats left out.
- No rear-seat or third-row photo was supplied, so no rear-seat card. The left side photo is blocked by a flag, so only the right side is used.

## Jobs
| Shot | Reference photo (upload id) | Job | Status |
|---|---|---|---|
| 01 front three-quarter (hero) | `1.01.55 PM (1)` (`21f90e39`) + side `1.01.49 PM` (`66617e1a`) | `e7e74166-fa70-4007-95f6-4bf3c0d0bc31` | Keep |
| 02 front | `1.01.55 PM (2)` (`59f85940`) | `8a410fc6-4d21-496a-81b9-bb7f248927f5` | Keep |
| 03 side (right) | `1.01.49 PM` (`66617e1a`) | `875a9e08-f102-4751-a96a-2314989e739f` | Keep |
| 04 rear | `1.01.51 PM (1)` (`2306a72d`) | `6288c76d-c131-4b17-9600-c5858f7737c2` | Keep |
| 05 dashboard | `1.01.50 PM (1)` (`89e53074`) | `1a100aa6-07ac-4c7c-924b-d8072c10f640` | Keep; screen shown off |
| 06 front seats | `1.01.50 PM` (`13cc3342`) | `2ab2c781-cdf3-4d9c-b0e1-21d681499b47` | Keep |
| 07 boot | `1.01.53 PM` (`586a8b28`) | `b054b917-5c21-414c-9cf3-7aed097de247` | Keep |
| 01 cut-out (for the animated card) | hero job | `ede0f13d-72aa-4f67-82ca-0f95040f67a0` | Keep |

Full prompt text is stored with each job in Higgsfield.

## Card and animation design 2 (asked for on 10 Dec 2026)
Same card layout. New: a bold fact chip on each detail card (`"info"` in `cards.json`), and a new hero animation (`Tools/car_sale_card_video_v2.py`): an orange and a navy ribbon of facts run behind the car for the whole clip, big facts punch in before the title, and the price counts up.
