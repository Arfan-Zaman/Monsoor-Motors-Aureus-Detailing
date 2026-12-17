# Rebuild spec: C-HR Pre-Booking + December Special in the NEW ad account
Written 18 Dec 2026. Use this file as the single source when Arfan says "go". Nothing here runs until he says so.

## Why we are moving
Old ad account **329182567** (personal, "Mohammod Monsor", USD, US Pacific time) has **never delivered one impression** on any campaign, Nov 2023 – Dec 2026. Ads were approved and Active but nothing showed, and there are no ads in the Ad Library for Page "Monsoor Motors" (1023708250829560). The block is at account level, so a new account is the fix.

## New account: must be true before we start
- In a Business portfolio (best: a new "Monsoor Motors Pty Ltd" portfolio verified with ABN 31 695 324 193).
- **Currency AUD, time zone Australia/Perth.** Both are permanent.
- Card added by Arfan. Claude never enters card details.
- Arfan has ad access to Page "Monsoor Motors" (1023708250829560), and the Page is linked to the account.
- Higgsfield Meta connector re-bound to the new account (`meta_ads_connect`), so the build can run by API.
- Send Claude the account name and ID.

## Build method (fast path)
1. **API (Higgsfield `meta_ads_write`)**: campaigns, ad sets, targeting, budgets and schedules, image/video upload, creatives, ads. Everything is created **PAUSED**.
2. **Lead form**: forms belong to the Page, not the ad account, so we **reuse "C-HR pre-booking v2 – 17 Dec 2026 (no deposit/finance wording)"**. No rebuild needed.
3. **UI only (Ads Manager)**: Messenger chat-builder greeting and FAQ, a per-placement check in Advanced preview, and turning off Advantage+ creative enhancements if the API leaves any on.
4. Arfan reviews, then **Arfan or Claude (on his "publish") turns them on**. Then the old campaigns are switched OFF.

## Campaign A: C-HR Pre-Booking
- Objective: Leads, instant form. Special ad category: none. **Do not tick financial services.**
- Ad set "3A v2 Prospecting – 22 postcodes – Instant form"
  - Daily budget **A$15** (about US$10). Start on "go", end 31 Dec 2026 11:59 pm Perth.
  - Location: the same **22 Perth postcodes** as old ad set 52621236502395, read from the old ad set by API before building. **Perth only, nothing outside.**
  - Age 21–65+, Advantage+ audience on with these suggestions:
    - Behaviour: Commuters.
    - Industries: Management; Business and Finance; Healthcare and Medical Services; Architecture and Engineering.
    - Interests: Car dealership, Honda, Crossover (automobile), Hybrid electric vehicle, Toyota, Toyota Prius, Uber, Used car, Vehicle Sales Websites, Hybrids.
  - **No Page-engager audience.** Last year's Page engagers are mostly the owner's followers, not buyers.
  - Placements: Advantage+. Meta skips Audience Network and WhatsApp Status for this form type; that is expected.
- Ad 1, reel:
  - Feeds and Stories/Reels use `Ready Posts/2026-12-15-chr-hybrid-x3-preorder/Carousel Reel - Square Slides (9x16)/renders/CHR-PreBooking-Reel-9x16-v4-adsafe-meta.mp4` (8 MB).
  - Search results use `…/renders/CHR-PreBooking-Reel-16x9-v4-adsafe.mp4`.
- Ad 2, carousel: 8 cards from `Ready Posts/2026-12-15-chr-hybrid-x3-preorder/Carousel v4 - Booking for January (8 slides)/Square 1x1 for ads - AD SAFE v2 (17 Dec)/01…08-*-1x1-adsafe.png`. Card 7: headline "Pre-book in three steps", description "We call you back".
- Primary text (both ads), CTA **Book now**: copy it exactly from `Facebook/2026-12 C-HR x3 Pre-Order Ad/Final Ad Pack/README - Ad Copy and Lead Form.md` (section "17 Dec 2026: relaunched as 3A v2").
- Statics backup: `Facebook/2026-12 C-HR x3 Pre-Order Ad/Final Ad Pack/CHR-PreBooking-January-*.png`.

## Campaign B: December Special (Messenger)
- Objective: Engagement → messages (Messenger), Advantage+ campaign budget **A$20/day**. 17–31 Dec, ending 31 Dec 11:59 pm Perth (the start is "go").
- Ad set "Dec Special – Perth 23 postcodes – Messenger": the **23 postcodes** read from old ad set 52621202272595 by API.
- Ad "Cars under $5K": `Ad Campaigns/2026-12 December Special - Budget Cars/Cars under $5k/Cars-Under-5k-{4x5,1x1,9x16-REELS-SAFE,1.91x1}.png`.
- Ad "SUVs under $10K": same layout in `SUVs under $10k/`.
- Copy, headlines and the Messenger auto-chat: `Ad Campaigns/2026-12 December Special - Budget Cars/Campaign Setup, Tracking & Automation.md`.
- Alert rules: re-create the two alert rules in the new account.

## Lessons: do not repeat these
1. **No finance, deposit, "price goes up", "price locked" or "Comment G" wording** in copy, images, video frames, forms or chat. Any of these can push ads into Meta's financial-services verification and stop delivery. Check every visual frame, not just the text.
2. **Replace in place.** Don't make copies of ads.
3. **Perth postcodes only**, never region-wide or "Australia".
4. Don't edit live ads after publishing unless asked. Edits send them back to "In review" or "Preparing".
5. **Create PAUSED, publish only on Arfan's word.** "Draft" means don't publish.
6. Turn off Meta AI enhancements, AI text variants, music, translations and multi-advertiser ads.
7. Every placement gets fitted creative. Never drop a placement for looks (memory: meta-ads-every-placement-gets-creative).
8. Prices show "+ stamp duty". MV Dealer Licence MD32748 goes in the fine print.
9. Not available in AU targeting: JDM / Japanese import, fuel economy, warranty and Carsales interests, and income. Don't promise these.
10. A new account starts with a low daily cap (around A$/US$20–50). Keep combined budgets inside it.
11. Video uploads must be under 10 MB for the browser upload path. The API can take larger files.
12. Ads Manager UI gotchas:
    - The "Publish draft items?" prompt: close it with its top-right X. The bottom "Close" button closes the editor.
    - Detailed-targeting typing: focus the input with JS, then type.

## Old account: after the new campaigns are live
Switch OFF C-HR (52620919619795) and Dec Special (52621202272195) in 329182567. Don't delete them (keep the history). Disable the old alert rules 1005703608890636 and 1694815768719459.
