# MG ZS (white), WA 1IQA·753: studio clone prompts

Monsoor Motors sale listing. Made 9 Dec 2026 from the 28 real photos in `Original/`.
Same method as the HiAce and Mazda 3 sets: real photo in, same car out on our grey concrete studio.
Owner's instruction: do not change the car, generate the exact-looking car.

## Settings
| Setting | Value |
|---|---|
| Model | `gpt_image_2_6`, quality high, 2K, 4:5, PNG. 2 credits a frame |
| Image reference 1 | the real photo of that angle |
| Studio reference | hero: HiAce hero job `bfab14d2` (room only). Other exteriors: the MG hero job `733c2582` |
| Higgsfield folder | Monsoor Motors → Cars, `efcfe4d8-0cbc-4304-b008-bc02d73f9541` |

Framing: same rule as the HiAce (50mm, 1.2 m high, about 8 m away, level, wall-floor line visible).

## The real car (checked against the photos)
- MG ZS compact SUV, facelift, right-hand drive, solid white. Tailgate badge reads "ZS".
- Black hexagonal mesh grille with chrome surround and octagonal MG badge, LED headlights, fog lights in black pods.
- White mirrors and door handles, silver roof rails, shark-fin antenna, black arch and sill cladding with a silver strip low on the doors.
- 17 inch two-tone diamond-cut alloys, five swept twin-spoke design.
- Rear: red wraparound tail lights, MG badge, "ZS" badge low right, spoiler with red brake light, rear wiper, silver skid strip with two chrome finishers.
- Cabin: black leather-look seats with red stitching, round turbine vents, central touchscreen, automatic, twin-dial cluster. Odometer photo: 54,421 km.
- Plate 1IQA·753 in the photos; studio shots show no plate. Window stickers and a loose red item in the boot left out.

## Jobs
| Shot | Reference photo (upload id) | Job | Status |
|---|---|---|---|
| 01 front three-quarter (hero) | `152442` (`56875502`) + `152449` (`6b850ada`) | `733c2582-b2e0-4b75-ad89-7cd08cee35a8` | Keep |
| 02 front | `152432` (`03f0cfe0`) | `d9459d1e-2d3f-415e-9ebd-6c9efa43ec8e` | Keep |
| 03 side (right) | `180522` (`c78f51dd`) | `6b37e16b-aa2f-4af4-b4ba-34a7ddecca72` | Keep |
| 04 rear three-quarter (left) | `152500` (`d464f97a`) + `152401` | `d3f3a2cb-1577-4f04-8957-d93689c1bdd1` | Keep |
| 05 rear | `152401` (`b7500b51`) | `b5a769d9-d260-4982-b3cf-ee9a5e43ef98` | Keep |
| 06 dashboard | `180610` (`89dbfb90`) + `180642` (`8f44765d`) | `e9b98445-af6d-46e1-934d-971668949f7b` | Keep; screen shown off |
| 07 front seats | `180617` (`b5348d7e`) | `7c14a5d7-38b5-414f-825a-432cacc7eb5b` | Keep |
| 08 rear seats | `152508` (`0c29c046`) | `58d9be31-d1eb-44c0-b44f-0ca2f15affb5` | Keep |
| 09 boot | `180339` (`7f3a5b6e`) | `831a8714-569d-4362-8fe6-ae00ad8225ea` | Keep |
| 01 cut-out (for the animated card) | hero job | `b6043cc9-0471-42b8-8c5e-aa3d5ae88f8d` | Keep |

Full prompt text is stored with each job in Higgsfield. Still needed before the cards: year, price and the listing features.
