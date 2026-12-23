# C-HR Hybrid pre-booking: A/B test (built 23 Dec 2026, DRAFT)

Ad account 2417628355652381 "Monsoor Motors" (AUD, Perth GMT+8), business portfolio Monsoor Motors.
Campaign: "C-HR Hybrid Pre-Booking – Leads – Perth Metro – Jan 2027" (Leads, instant forms, ad set budgets, budget sharing OFF, ends 1 Feb 2027 00:00 Perth).
Form: "C-HR pre-booking v2 – 17 Dec 2026 (no deposit/finance wording)", SMS verification on. Messenger follow-up chat on (C-HR FAQs). Financial-services box unticked. Multi-advertiser off. All AI enhancements off.

## UPDATE 23 Dec 2026 (later): merged into ONE ad set, A$25/day, score 100
- Set B (pure broad) deleted at Arfan's request; Set A renamed "C-HR – Broad car buyers (Advantage+ with hints) – Perth 50 km + Mandurah – A$25".
- Audience broadened: age 18–65+; added Mazda, Hyundai, Kia, Mitsubishi Motors, Nissan, Subaru, Automobiles, Family car, behaviour Engaged Shoppers (22 hints in total).
- Applied Meta's last recommendation "reach people interested in your selected cities" (also people elsewhere in Australia interested in Perth/Mandurah) -> campaign score 100, estimated audience 3.4–4.0M.
- Placements checked in Advanced preview: Ad 1 Threads fixed (Use Facebook Page). Only WhatsApp Status is skipped (SMS-verified form); Ad 2 carousel also can't show in Facebook in-stream reels, which Ad 1 covers. Review panel: no errors. Still DRAFT.
- The test is now reel vs carousel wording inside one ad set.

## Original test design (one variable: audience)
| Set | Strategy | Budget | Location | Audience |
|---|---|---|---|---|
| A | Interest-guided | A$15/day | Perth +31 mi (50 km) + Mandurah +10 mi; "reach people interested in location" OFF | Advantage+ with suggestions: age 22–65+; Toyota, Toyota Prius/Corolla/RAV4, Hybrids, Hybrid electric vehicle, Crossover, SUVs, Used car, Car dealership, Vehicle Sales Websites, Honda, Uber, behaviour Commuters (~1.0–1.2M) |
| B | Pure broad | A$15/day | same | Advantage+, no suggestions, 18–65+ (~2.0–2.4M) |

Both sets run the same 2 ads (wording test inside each set):
- **Ad 1 – Reel** (angle: "three land in January" + all 3 cars). Feeds 1:1, Stories/Reels 9:16 reels-safe, Instagram Explore 4:5, Search 9:16.
- **Ad 2 – Carousel 8 cards** (angle: "Only 44,000 km" + price). Card headlines carry model, km, price + stamp duty.

New renders (local, not in git): `Ready Posts/2026-12-15-chr-hybrid-x3-preorder/Carousel Reel - Square Slides (9x16)/renders/CHR-PreBooking-Reel-1x1-v4-adsafe.mp4`, `…-4x5-v4-adsafe.mp4` (blurred-bg, full design, nothing cropped).

## Research used
- Competitors (WA, Dec 2026): 2019 C-HR Hybrid G listed $25,990 (71,591 km, Cars4Us "Reserve now") and $27,990 (82,360 km, "3 months rego"). Japan-import sellers lean on "auction sheet + JEVIC", "low km". Our edge: G Modellista 44,000 km, auction sheet before commit.
- Geography: hybrid SUV = metro commuter car (Ring 2 of the 22 Dec strategy); Mandurah added for Perth commuters. No transport offered, so no regional rings.
- Not available in Meta AU: income, fuel-economy, JDM interests.

## Budget vs goal
Goal 3 leads/day. At A$30/day that needs CPL ≤ A$10; Perth used-car lead forms typically run A$10–25, so expect 1–3/day in week 1. Decide winner only after each set spends A$45+ (rules in the tracker task).

## Tracker
Scheduled task `monsoor-chr-ab-test-6h-tracker` (every 6 h): reads both sets + Leads Center, logs to `AB-Test-Log.md`, pushes a phone notification (new leads first). WhatsApp delivery needs a WhatsApp connector (not available); instant WhatsApp lead alerts can be switched on in Meta Business Suite lead notifications.

## Owner to do before publishing
1. Account Overview "Confirm a few details" (Meta needs these before the first publish) and payment method.
2. Tax info prompt (ABN 31 695 324 193 pre-filled) — Skip or Save, owner's choice.
3. Review and publish, then both ad sets run.
