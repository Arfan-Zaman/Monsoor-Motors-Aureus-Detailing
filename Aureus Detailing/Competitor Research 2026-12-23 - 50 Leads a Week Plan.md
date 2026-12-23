# Aureus Detailing: competitor research and the 50-leads-a-week plan

Researched 23 Dec 2026. Labels: **[Real]** = read from a live source today. **[Estimate]** = my calculation from real inputs plus a stated assumption. Nobody publishes their lead numbers, so every "leads per week" figure here is an estimate.

## Tools used
- **Ubersuggest** (connected, free plan): keyword volumes, cost per click, who ranks. The free plan allows 3 reports a day, now used up, so the competitors' website traffic wasn't pulled.
- **Google Maps** (browser): review counts, and review dates sorted newest first to measure review speed.
- **Google Ads Transparency Center**: who runs Google ads and what they look like.
- **Meta Ad Library via AdMakeAI**: who runs Facebook/Instagram ads.
- Firecrawl was out of credits, so it wasn't used.

---

## 1. The market: what Perth searches each month [Real, Ubersuggest, Australia]
| Keyword | Searches/month | Cost per click | Ad competition |
|---|---|---|---|
| car detailing perth | 2,400 | $3.16 | high (0.86) |
| ceramic coating perth | 1,000 | $4.37 | high (0.87) |
| mobile car detailing perth | 590 | $3.75 | high (0.74) |
| mobile car wash perth | 140 | $2.16 | high (0.90) |

These four alone come to about **4,100 searches a month (about 950 a week)**, before "near me" searches, suburb searches and interior/pet-hair searches, which aren't counted here.

## 2. Competitors [Real data, Estimate column marked]
| Competitor | Where | Google reviews | New reviews (measured) | Google ads | Meta ads | Est. leads/week |
|---|---|---|---|---|---|---|
| **Perth Detailing Centre** | Osborne Park (workshop) | 4.9 ★ (566) | ~50 in 6 months = **~2/week** | **Yes, 10 ads, live 22 Dec** | None | **~30–80** |
| **Sharkey Auto Detailing** | 47 Welshpool Rd, East Vic Park (**your nearest**) | 4.9 ★ (405) | ~30 in 6 months = **~1.2/week** | Not checked (domain unknown) | Not found | **~17–48** |
| **Detailer Co** | 114 Labouchere Rd, South Perth (**near you**) | 4.8 ★ (254) | ~44 in 12 months = **~0.85/week** | Yes, 2 ads | Not found | **~12–34** |
| Supernatural Professional Auto Detailing | Workshop | 5.0 ★ (541) | not measured | not checked | not checked | — |
| AutoFX WA | Workshop | 5.0 ★ (322) | not measured | — | — | — |
| Refresh Valet | Scarborough Beach Rd | 4.6 ★ (277) | not measured | — | — | — |
| AABA Car Detailing | Mobile | — | — | **0 ads** | Not found | Organic leader: ~946 clicks/month from "car detailing perth" |
| Hugo's Mobile Car Detailing | Mobile | — | — | — | **0 ads** (975 page likes) | #1 organic for "mobile car detailing perth" (~234 clicks/month) |
| Foam on Wheels | Mobile | — | — | — | Not found | #1 in the Maps pack for "mobile car detailing perth"; title "From $210" |
| Mobile-only listings | Various | Supreme Gloss 11, In The Detail 18, Mobile Car Detailing Perth 26, Champ Car 59 | — | — | — | small |

**How the lead estimate works [Estimate]:** reviews per week ÷ review rate (assumed 5–10% of customers leave a Google review, a common rule of thumb) = jobs per week. Then jobs ÷ booking rate (assumed 50–70% of enquiries book) = leads per week. Example, Perth Detailing Centre: 2 reviews/week ÷ 5–10% = 20–40 jobs/week → about 30–80 enquiries/week. Treat these as ranges, not facts.

## 3. What the winners do (their "winning ads" and content)
1. **Reviews are the ad.** Perth Detailing Centre's live Google ad shows their Maps listing inside the ad: "Book Online Now", "Car detailing service · Osborne Park", **"4.9 ★ (558)"**. The click goes straight to a specific service page (ceramic coating), not the home page. **[Real, Ads Transparency Center]**
2. **Volume of reviews beats everything locally.** The top three near you have 250–570 reviews and keep adding 1–2 a week. The mobile-only businesses have 7–59 reviews, so **the mobile category in the Maps pack is still winnable.**
3. **Nobody runs Meta ads.** None of the Perth detailers I checked has an active Facebook/Instagram ad (AdMakeAI, 23 Dec). **That space is empty: Aureus can own it.**
4. **Price up front.** Foam on Wheels puts "From $210" in its Google title. Aureus starts at **$149**, cheaper, and should say so in titles and ads.
5. **The organic winners are plain local pages**, not big blogs. AABA ranks with a simple "Mobile Car Detailers Perth" page, and Hugo's with a basic site. Clear service + suburb pages win.

## 4. How Aureus gets to 50 leads a week [Estimate, plan]
| Channel | What to do | Target leads/week | Why it's realistic |
|---|---|---|---|
| **Google Search ads** | 3 ad groups (car detailing Perth, mobile car detailing Perth, ceramic coating Perth), 20 km radius, 8:30–6, location + call assets, land on the matching page | **20–25** | At $3–4.40 a click and a 10–15% landing-page conversion, a lead costs about **$25–45**. So 20–25 leads ≈ **$500–1,100/week** (owner's budget call) |
| **Meta ads (empty space)** | Leads campaign + call ads, 20 km, real before/after reels, one offer with an end date. **Install the Meta Pixel first** | **10–15** | No local competitor advertises. Cost per lead unknown, so test small and measure |
| **Google Maps (free)** | Google Business Profile as "Car detailing service", ask every customer for a review, weekly photos and posts | **5–10** (grows) | Mobile-only rivals have 7–59 reviews. 60+ real reviews puts Aureus in the mobile Maps pack |
| **Website SEO (free)** | Suburb + service pages, FAQs (done), fix the firewall/AI-bot block | **3–5** (grows over months) | Local pages like AABA's and Hugo's are what rank |
| **Monsoor Motors cross-sell + repeat** | Aureus offer to every car buyer and seller; monthly maintenance plan | **3–5** | Warm customers you already have |
| **Total** | | **~41–60** | |

### Before spending a dollar
1. Meta Pixel installed (it isn't loaded today).
2. Google Ads conversion tag, or import the Google Analytics events `phone_call_click`, `generate_lead` and `booking_completed` (these already fire).
3. Firewall eased (it blocked my connection after about 30 page loads) and AI bots allowed.
4. Google Business Profile live and linked to Google Ads (the location asset is what makes the competitor's ad strong).
5. Fake interstate reviews removed.

### Ads to build first (copying what works)
- **Google:** headline "Mobile Car Detailing Perth | From $149", description "We come to you within 20 km of Victoria Park. Pay on completion, no deposit. Book online in 60 seconds." Add location (with star rating once reviews exist), call, and sitelinks to Packages / Ceramic / Book.
- **Meta:** 3 real reels from Aureus jobs (dirty → clean, cut on movement, natural sound): (1) "We came to your driveway" mobile reel, (2) an interior pet-hair/stain transformation, (3) a pre-sale detail on a Monsoor car. One offer, one end date, plus a call button or instant form.

## 5. Still unknown (needs access or data)
- Competitors' website traffic. Ubersuggest's free limit is hit; the paid plan or tomorrow's quota will fill this in.
- Sharkey's Google ads (need their website address).
- Actual competitor lead numbers: nobody publishes them. The estimates above come from review speed.
- Aureus's own current leads per week. Mark the key events in Google Analytics and this becomes known.
