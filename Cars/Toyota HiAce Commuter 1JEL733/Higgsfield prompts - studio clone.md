# Toyota HiAce Commuter (white, wheelchair lift), WA 1JEL·733: studio clone prompts

Monsoor Motors sale listing. Made 9 Dec 2026 from the 21 real photos in `Original/`.
Same method as the Mazda 3 set: real photo in, same vehicle out on our grey concrete studio.

## Settings
| Setting | Value |
|---|---|
| Model | `gpt_image_2_6`, quality high, 2K, 4:5, PNG. 2 credits a frame |
| Image reference 1 | the real photo of that angle |
| Image reference 2 (exteriors) | grey studio frame, upload `7e437daa-d59d-42c2-b044-2b9ed2d9a5a1` (Mazda 3 `02_side.jpg`), room only |
| Higgsfield folder | Monsoor Motors → Cars, `efcfe4d8-0cbc-4304-b008-bc02d73f9541` |

## Framing (owner's rule, 9 Dec 2026: settle the framing before generating)
Full-frame camera on a tripod, 50mm, camera height 1.2 m, about 8 m away, perfectly level.
Verticals straight, no wide-angle stretch, no looking down on the roof. The wall-floor line is
visible, straight and level behind the van at about door-handle height. Whole van in frame,
centred, about 72% of the frame width, wheels about one third up from the bottom.
The first set (v1) copied the phone photos' high, wide-angle view and looked like a cut-out on a
backdrop; the owner asked for a real studio-shoot look. Approved-style hero: job `bfab14d2`.

## The real vehicle (checked against the photos)
- Toyota HiAce Commuter bus, H200 facelift, high roof, super long wheelbase, right-hand drive, solid white.
- Front: chrome Toyota badge, silver upper grille bar and centre bumper, matte black lower bumper, halogen headlights.
- Black mirrors and door handles, dark privacy glass, silver six-spoke steel-wheel covers.
- Rear: lift-up tailgate, Toyota badge, black handle garnish, three empty badge holes, red high-mount brake light, rear wiper, four parking sensors, blue wheelchair sticker "PLEASE DON'T PARK WITHIN 6 FEET".
- Plates: none fitted in the 3 Dec photos; front plate 1JEL·733 fitted in the 7 Dec photo. Studio shots show no plate. No photo of the rear plate.
- Cabin: grey fabric seats, yellow grab rails, fold-out side step, speckled grey vinyl floor with wheelchair tracks, Ricon wheelchair lift at the rear, roof air-conditioning vents. Odometer photo: 208,725 km.
- Real marks that must show: flaking mark on the bonnet near the windscreen (driver's side), two capped holes on the roof front, faint ghost of removed lettering on the roof sides and rear, chips on the tailgate and bumper, worn gear-lever surround.

## Jobs
| Shot | Reference photo (upload id) | Job | Status |
|---|---|---|---|
| 01 front three-quarter, new framing | `172046` (`0b52eea7`) + studio ref | `bfab14d2-9b4e-47cb-a9bb-f5aa98f3a538` | Keep. Owner approved the framing 9 Dec 2026 |
| 02 front, new framing | `172035` (`fc727696`) + hero job as studio and scale reference | `516e6dfa-a594-4f8a-ac53-8c6c788bc310` | Keep |
| 03 right rear three-quarter, new framing | `172132` (`e9a07fa5`) + hero job | `58dbea02-3041-45a8-8fad-18b7dc06f252` | Keep; sticker text soft at this size |
| 04 rear, new framing | `172120` (`ab040dc0`) + hero job | `36b0aa34-a223-4db6-8010-f1dbb9cabc8f` | Keep; sticker reads correctly |
| 05 left rear three-quarter, new framing | `172107` (`0632698a`) + hero job | `af1f247d-bdc6-4562-a0eb-5dd5b3330ec2` | Keep; sticker shows the wheelchair symbol only |
| 01 front three-quarter v1 | `172046` (`0b52eea7`) | `3e9ee8cd` | Old framing |
| 02 front v1 | `172035` (`fc727696`) | `0665ae5a` | Old framing |
| 03 rear three-quarter v1 | `172132` (`e9a07fa5`) | `e50cbd80` | Old framing; sticker text soft |
| 04 rear v1 | `172120` (`ab040dc0`) | `e7085c97` | Old framing |
| 05 left rear three-quarter v1 | `172107` (`0632698a`) | `180d1a23` | Old framing; brake light came out amber, recoloured red on this Mac |
| 06 wheelchair lift | `172145` (`8a412371`) | `ed90a4dc` | Keep |
| 07 side door and step | `172401` (`79e5bb28`) | `03f2dbd4` | Keep |
| 08 cabin | `172307` (`b7e4c0f5`) | `61b95191` | Keep |
| 09 front cabin | `172346` (`d601cf63`) | `fd09da0a` | Keep; loose tissue box removed from the footwell |

Full prompt text is stored with each job in Higgsfield. Still needed before branding: price, year,
rego and seats. For exteriors 02-05 the approved hero job was passed as image reference 2: it kept the room, light and van size the same in every frame.
