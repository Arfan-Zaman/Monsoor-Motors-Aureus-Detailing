# C-HR Hybrid pre-booking: final ad pack (16 Dec 2026)

Campaign 3 in the Meta ads plan (`Ad Planner/2026-12-16 Meta Ads Plan .../Plan.md`): Leads, Instant form (Higher intent), C-HR postcodes. Main design: v2-A "January".

## Images (all the same design)

| File | Size | Use in Meta |
|---|---|---|
| `CHR-PreBooking-January-4x5.png` | 2160×2700 | Facebook / Instagram Feed (main) |
| `CHR-PreBooking-January-1x1.png` | 2160×2160 | Feed, Marketplace, right column fallback |
| `CHR-PreBooking-January-9x16.png` | 2160×3840 | Stories, Reels (text kept inside the safe zones) |
| `CHR-PreBooking-January-1.91x1.png` | 2400×1256 | Right column, search results, Marketplace link ads |

Upload all four in one ad and assign each to its placement ("Select media by placement"). Tick Meta's AI info / digitally created disclosure (the scene is digitally created; the cars are real). Turn off Advantage+ creative enhancements that change the image (overlays, expansion, touch-ups) and AI text variations.

## Ad copy

**Primary text**

> Three 2019 Toyota C-HR Hybrids land in Perth in January, and pre-booking is open now.
> ▪️ Mode-Nero, black · 101,000 km · $25,990*
> ▪️ Mode-Bruno, brown roof · 106,000 km · $26,990*
> ▪️ G Modellista, pearl white · 44,000 km · $28,990*
> A deposit holds your car at today's price; the price goes up when they arrive. Tap "Book now" and we'll call you back.
> 📍 530 Albany Highway, Victoria Park · 📞 0434 137 393
> *Plus stamp duty. Finance subject to lender approval. MV Dealer Licence MD32748.

**Headline:** Toyota C-HR Hybrid: pre-book for January
**Short headline (tight placements):** C-HR Hybrid from $25,990*
**Description:** + stamp duty · Victoria Park
**Button:** Book now

## Instant form (Higher intent)

- **Form name:** C-HR pre-booking Dec 2026
- **Intro headline:** Pre-book a Toyota C-HR Hybrid
- **Intro text:** Three 2019 C-HR Hybrids arrive in Perth in January. Tell us which one you like and we'll call you to explain the deposit and answer your questions.
- **Questions:**
  1. Full name (prefill)
  2. Phone number (prefill)
  3. Email (prefill, optional)
  4. Which C-HR are you interested in? Mode-Nero (black) / Mode-Bruno (brown roof) / G Modellista (pearl white) / Not sure yet
  5. Will you need finance? Yes / No / Not sure
  6. Do you have a car to trade in? Yes / No
  7. Best time to call? Morning / Afternoon / Evening
- **Privacy policy:** monsoormotors.com.au privacy page (owner to confirm the URL)
- **Review screen:** on (Higher intent)
- **Completion message:** Thanks! We'll call you within one business day. Want to talk now? Call or text 0434 137 393.
- **Completion button:** Call business, 0434 137 393

## Before publishing (owner)

- [ ] Deposit amount and refund terms in writing before taking any deposit
- [ ] Privacy policy URL for the form
- [ ] Prices still $25,990 / $26,990 / $28,990 + stamp duty; change the ads the same day a car is booked ("2 left", "1 left") and stop when all three are booked
- [ ] Publish only this campaign (other campaigns in the account have unpublished edits)
- [ ] Ad account time zone is US Pacific: set any schedule to the viewer's time zone
- [ ] Footer says "530 Albany Hwy" (matches the approved 4:5); the full form "Albany Highway" is used in the copy


## 17 Dec 2026: relaunched as "3A v2" (old ad set switched off)

**Why:** the first ad set was approved on 15 Dec but sat in "Preparing" with 0 impressions for about 21 hours. The same day Meta sent "Verification is required to deliver financial services ads to Australia". The copy, form, carousel cards and Messenger follow-up all talked about a deposit, a locked price, "price goes up" and finance, which most likely read as a financial-services ad.

**What changed (live in Ads Manager, ad set "3A v2 Prospecting – 22 postcodes – Instant form – 17 Dec", US$6/day, ends 31 Dec 11:59 pm Perth):**
- Primary text (both ads): deposit/price-lock line replaced with "Pre-book now and see the Japan auction sheet before you commit. Tap "Book now" and we'll call you back." Finance line removed; footer is now "*Plus stamp duty. MV Dealer Licence MD32748."
- New form "C-HR pre-booking v2 – 17 Dec 2026 (no deposit/finance wording)": intro and ending no longer mention the deposit; Q2 is now "When are you looking to buy?" (Ready to pre-book now / When the cars arrive in January / Just looking for now); the finance question was removed (ask it on the call); data-use line shortened (the old one was rejected).
- Carousel (ad 2): all 8 cards replaced with `Ready Posts/2026-12-15-chr-hybrid-x3-preorder/Carousel v4 - Booking for January (8 slides)/Square 1x1 for ads - AD SAFE v2 (17 Dec)/` (no "Comment G/Bruno/Nero", no deposit, price-lock or finance). Card 7 text: "Pre-book in three steps / We call you back". Built with `src/gen_square_adsafe.py`.
- Messenger follow-up (Chat builder, both ads): greeting and FAQ 1 changed from "How much is the deposit?" to "Which C-HR is still available?".
- Financial-services declaration left unticked (a car pre-booking isn't a financial product).
- Audience: Advantage+ audience, location control = the 22 postcodes, 18+; suggestions = new custom audience "Monsoor FB Page engagers – 365 days", age 21–65+, interests Toyota, Toyota Prius, Hybrids, Used car, Uber, vehicle sales websites.
- Placements: Advantage+ (all). Audience Network (3 placements) can't show instant-form ads and WhatsApp Status can't show a verified-phone form; Meta skips those automatically. All other placements checked in Advanced preview.

**Still open:** deposit amount and terms are explained on the phone call only. The Page's WhatsApp number is +61 433 205 162 (Page setting, not used by this ad).

**Start time (owner, 17 Dec):** the owner asked for a draft starting 10 am Perth. The v2 ad set had already been published (still in review, $0 spent), and Meta locks the start date once it has passed, so the ad set was switched **off** at 7:25 am Perth and Meta rule "C-HR v2 – TURN ON at 10 am Perth (6 pm PT) 17 Dec" (current time > 16 Dec 2026 6:00 PM PT, checked every 30–60 min, Facebook notification) turns it on. Delete that rule after it fires, or it will switch the ad set back on whenever it is paused.

**Videos cleaned (17 Dec, in the same v2 ads, no copies):** the reel itself still showed "Pay a deposit", "price locked today", "Price goes up when they land / Finance available", "Comment G · Bruno · Nero" and "Finance subject to lender approval"; the 16:9 version's side panel said "Deposit locks today's price". Rebuilt from `Carousel Reel - Square Slides (9x16)/gen2.py` (now ad-safe) as `renders/CHR-PreBooking-Reel-9x16-v4-adsafe(-meta).mp4` and `renders/CHR-PreBooking-Reel-16x9-v4-adsafe.mp4` (frame: `src-16x9/frame_v2.html`). Swapped into Ad 1: Feeds group (11 placements) and Stories/Reels group (8) → 9:16 v4; Facebook Search results → 16:9 v4. Ad 2 carousel checked in Advanced preview: clean cards on every placement. Edits saved with the ad set still OFF (10 am rule unchanged). Videos are local only (not in git).

**Audience + budget (17 Dec, same v2 ad set):** removed the "Monsoor FB Page engagers – 365 days" suggestion (mostly the owner's personal followers, many in Bangladesh). Location control unchanged: 22 Perth postcodes only (checked on the map). Detailed-targeting suggestions now: Car dealership, Used car, Vehicle sales websites, Toyota, Toyota Prius, Honda (HR-V is the C-HR's rival), Crossover, Hybrid electric vehicle, Hybrids, Uber (rideshare hybrid buyers), Commuters (behaviour; Meta has no "fuel economy" interest), plus white-collar industries Management, Business and Finance, Healthcare and Medical Services, Architecture and Engineering. Not available in Meta: JDM / Japanese import, fuel economy, warranty, income (income targeting is US-only). Age suggestion 21–65+. Budget US$10/day (daily is locked after publishing). A value rule set ("Age or Placement or Mobile OS +2") is on the ad set — not added by Claude; owner to confirm. Saved with the ad set OFF; 10 am Perth rule turns it on.
