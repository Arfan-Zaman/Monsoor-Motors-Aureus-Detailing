# December Special – merged Messenger campaign (built 17 Dec 2026)

Ad account 329182567 (billed in **USD**, Ads Manager clock = US Pacific). Status: **published 17 Dec 2026, start 5:00 am Perth (16 Dec 1:00 pm PST); ads in Meta review.**

## Structure
| Level | Setting |
|---|---|
| Campaign | **Dec Special – Cars <$5K + SUVs <$10K – Messenger – 17–31 Dec** · Engagement · Advantage+ campaign budget **US$15/day** (≈ A$23) · highest volume · no special ad category |
| Ad set | **Dec Special – Perth 23 postcodes – Messenger** · Messenger only (old WhatsApp +61 433 205 162 removed) · maximise conversations · ends 31 Dec 7:59 am PST = **11:59 pm 31 Dec Perth** · ads shown **8 am – 9 pm viewer (Perth) time** · 23 postcodes: 6000, 6004, 6051, 6057, 6058, 6060, 6061, 6063, 6100–6105, 6107–6110, 6147, 6148, 6151, 6152, 6155 · age 18+ · Advantage+ audience · placement value rule removed · **manual placements (17 Dec): Facebook Feed, Instagram Feed, Instagram Explore, Facebook Marketplace, Facebook Stories, Instagram Stories**. Removed: Audience Network, Threads, Reels (overlay covers the bottom third of the static), profile feeds, in-stream, search, notifications, and limited spend on excluded placements |
| Ad 1 | **Cars <$5K – Static 4:5 / 9:16 / 1.91** · feeds 4:5, Marketplace 1:1, Stories 9:16 (the real statics, uploaded as high-quality JPG) |
| Ad 2 | **SUVs <$10K – Static 4:5 / 9:16 / 1.91** · same mapping with the SUV statics (Marketplace 1:1) |
| Old draft | "Cars under 5k - Copy" switched **off** (AI text, "Grab a Deal Before They're Gone"). Delete it if you like. |

Removed or turned off on both ads: Meta AI images (the "keys" and white designs), AI text and headline variants ("BREAKING…", "Limited time offer", "Grab a deal before they're gone"), 7 Advantage+ creative enhancements (AI music, overlays, animation, touch-ups, flex media…), machine translation into 18 languages, multi-advertiser ads, and the "Finance available" wording (it would put the ads into Meta's financial-services verification).

## Statics v2 (17 Dec 2026)
All 8 statics (Cars <$5K and SUVs <$10K × 4:5, 1:1, 9:16, 1.91:1) were re-rendered from `Facebook/2026-12 December Special/Static Ads/src/`:
- "Comment 1, 2 or 3" → **"Message us 1, 2 or 3"** (matches the Messenger ad)
- "Finance available*" → **"Trade-ins welcome"**, and the footnote → **"Prices plus stamp duty. Subject to availability…"**, so the ads can't be put into Meta's financial-services category
- The Brand Kit font and logo were copied into `src/` (Montserrat-Variable.ttf, logo.png from Monsoor-Logo-White.png) so renders are on-brand.

Uploaded as `*-v2.jpg`. Both live ads use the 4:5 for feeds, the 9:16 for Stories and the 1:1 for Marketplace. All 7 AI enhancements are off and translation has 0 languages. Published 17 Dec with no errors; account opportunity score 96. The old "Copy" draft is gone, and the owner turned off the old $3/day campaigns.

## Placements and Meta AI (17 Dec 2026, published)
- Advantage+ placements (all), both ads. Feeds, profile feeds, AN native, search, Threads = our 4:5. Stories = 9:16 v2. Marketplace = 1:1 v2. IG Reels, FB Reels, AN rewarded = our 9:16 video (`Videos/*-video-9x16.mp4`).
- Meta AI on: flex media, AI music, text improvements, sticker CTA, plus the essentials. Off: overlays, visual touch-ups, animation, layout details.
- Threads profile = Facebook Page. Opportunity score 99.

## Ad copy
**Cars <$5K** – headline "Budget cars under $5K at Monsoor Motors 🚗"; primary text lists the 2006 Jazz 208,000 km, 2009 Accord 287,000 km and 2007 Corolla 207,500 km, and ends with "Tap Send message…, We reply 8 am – 9 pm", the address and phone, and "Prices plus stamp duty. Subject to availability. MV Dealer Licence MD32748".
**SUVs <$10K** – headline "SUVs under $10K at Monsoor Motors 🚙"; lists the 2009 ML 187,000 km, 2015 Outlander 256,000 km and 2008 RX350 273,000 km, plus "Other cars in stock too, and trade-ins welcome."

## Messenger automated chat (lead capture, nobody disqualified)
1. Greeting: "Hi {first name}! Thanks for messaging Monsoor Motors, Victoria Park. 3 quick questions so we can line up the right car for you."
2. "Which car would you like to see?" – the 3 cars in that ad, plus "Something else – show me other cars".
3. "What's the best number to call or text you on?" (phone; can skip)
4. "When would you like to come in for a look or test drive?" – Today or tomorrow / This weekend / Next week / Just looking for now
5. "What budget are you working with? We have other cars in stock too." – Under $5k / $5–10k / $10–20k / $20k+
6. Closing message: the team will message or call shortly (8 am – 9 pm), more cars in the yard, trade-ins welcome, phone 0434 137 393, address.

Templates: "Dec Special – Cars under 5K – lead chat" and "Dec Special – SUVs under 10K – lead chat". Privacy policy: monsoormotors.com.au/privacy-policy.

## Tracking
- **Lead Tracker – Dec Special Messenger.xlsx** (this folder). Tabs: Dashboard (spend, cost per conversation and per lead, booked, sold, cost per sale, leads waiting, overdue follow-ups, leads by car, budget and timing), Leads (dropdowns, colour-coded status, slow-reply and overdue follow-up highlights), Daily Insights (17–31 Dec, AUD conversion, health flag against the A$8 target and A$15 maximum), Settings & Rules (**update the USD→AUD rate**; 1.55 is a placeholder).
- Leads also appear in Meta Business Suite → Inbox, and in Leads Center (download as CSV).
- Rebuild the workbook for any campaign: `Tools/build_lead_tracker.py`.

## Automation
- **Daily Claude task "Monsoor Dec Special – daily Meta ads + leads report"** (created 17 Dec, Auto mode): runs every day 11:30 am Adelaide = 9:00 am Perth while the Claude app is open. It reads Ads Manager and the inbox (read-only), fills Daily Insights and new leads, and reports one recommended action. Edit or pause it in the app's Scheduled list.
- **Meta rules (created 17 Dec, notify only, on this campaign):** (1) "Dec Special – ALERT cost per conversation over US$10 (3 days)": lifetime impressions > 8,000 and cost per result > US$10 over the last 3 days, checked daily. (2) "Dec Special – ALERT spent US$12+ today with no conversations": today's spend > US$12 and results < 1, checked continuously. Notifications go to Facebook. Manage them under Ads Manager → More → Manage rules.

## Before publishing (owner)
1. The website shows Jazz $5,480, Accord $5,980 and Corolla $6,450 (and ML $10,990). The ads say "under $5,000 / $10,000". Update the website prices first (Australian Consumer Law).
2. Confirm US$15/day. That is about A$320 to 31 Dec, which leaves about A$180 of the A$500 for C-HR. Raise the US$150 account spending limit, or ads stop at US$150.
3. Someone must reply to Messenger 8 am – 9 pm. The ad copy promises it.
4. The old campaigns "SUV Car Sell Under 10K" and "Cars Selling Ad - Under 5k" still showed **Active** in Ads Manager on 17 Dec. Switch them off when this one goes live, so they don't compete.
5. Publish with "Review and publish". Untick the 3 "Vote for Mohammod…" political drafts in the list.

## Follow-up system (18 Dec 2026, Kabir ad account 1765276587199285)
**1. Meta interest audiences (free):**
- RT – Opened form/chat, didn't finish – 30d: all 4 Page forms, both C-HR forms and both Dec Special lead chats.
- RT – Messaged Monsoor Page – 30d
- RT – Engaged any Monsoor post/ad – 14d

**2. Retargeting ad sets (DRAFTS, Perth postcodes only, these audiences only):**
- "Dec Special – FOLLOW-UP retarget (interested people) – Perth": US$3/day, Cars + SUVs ads.
- "C-HR – FOLLOW-UP retarget (interested people) – Perth": shares the C-HR US$10 campaign budget, reel + carousel.

The audiences fill only after the main ads run; Meta needs roughly 100+ people before it will deliver. Publish with the main ads.

**3. Human follow-up:** see the "Follow-up Sequence" sheet in the lead tracker.
- First reply within 5 min (8 am – 9 pm).
- C-HR call within 1 business day.
- Then +24 h and +72 h; "No reply" after 7 days.
- Visit reminders the day before and 2 h before.
- Only contact people who contacted us first.
- The Leads tab now has "Touches done" and "Last contact" columns and C-HR ad options.

**4. Daily 9 am report:** still points at old account 329182567. Updating it to the Kabir account and adding a daily follow-up list needs the owner's OK (auto mode blocked the edit).
