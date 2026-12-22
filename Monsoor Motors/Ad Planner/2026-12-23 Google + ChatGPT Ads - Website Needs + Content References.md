# Monsoor Motors: Google + ChatGPT ads, what the website needs, and content to copy

Checked live on 23 Dec 2026: monsoormotors.com.au (home, stock, contact, finance, sell your car, services, about, robots.txt, sitemap, AI-bot access), Google and OpenAI help pages, and competitors' live ads in the Meta Ad Library (via AdMakeAI) plus public YouTube view counts.

Labels: **[Confirmed]** = seen on the live site or in an official source. **[Check]** = likely, but confirm before acting. No search volumes or costs per click are quoted, because none were verified.

---

## 1. The short answer

1. **The website can't run ads properly yet.** It has no Google tag, no GA4, no Google Ads conversion tag and no Meta Pixel **[Confirmed: none in the page code]**. Ads would spend money with no way to know which clicks became calls or enquiries. Fix this first.
2. **Google:** start with **Search ads** (calls + enquiries) and a **stock feed (Vehicle ads)**. Vehicle ads are available in Australia **[Confirmed: Google Merchant Center help]**. They show your real cars with photo, price and km in Google results, which is what the big Perth dealers run on Meta for months at a time.
3. **ChatGPT:** ads are live in Australia through self-serve **ChatGPT Ads Manager**, with a minimum of **A$25 a day** per campaign. You can target by city and run product-feed campaigns **[Confirmed: OpenAI Help Center]**. It's new, so run it only as a small test after Google tracking works. Most AI visibility still comes free from a well-built website (section 4).
4. **Content:** copy the formats that are proven to keep running or get views (section 5): stock carousels, "WA was made for 4x4s"-style range ads, a fixed-price offer, and "should you buy a used X?" explainers.

---

## 2. Website: what must be fixed before any ad spend

| # | Issue found | Status | Fix |
|---|---|---|---|
| W1 | No Google tag, GA4, Google Ads tag, Meta Pixel, or GTM | **[Confirmed]** | Install Google Tag Manager → GA4 + Google Ads conversion tag + Meta Pixel. The site runs on the dealer platform (virtualyard), so ask platform support how to add GTM. |
| W2 | No conversion events | **[Confirmed]** | Key events: click on `tel:0434137393`, "Enquire Now" form submit (VDP + contact), Sell Your Car form, Finance/Rent-to-Own form. Also import these into Google Ads. |
| W3 | Contact page Google snippet says **"Call 0433 205 162"** | **[Confirmed]** | Change the contact meta description to 0434 137 393. This is what people see in Google. |
| W4 | No H1 on Stock, Sell Your Car, Services, About. Home H1 is "Search Our Vehicles" | **[Confirmed]** | One clear H1 per page (templates in the SEO agent skill, section 6). |
| W5 | Missing meta descriptions on Stock, Services, About | **[Confirmed]** | Write them (140–160 characters). Ad landing pages need good snippets too. |
| W6 | No AutoDealer / LocalBusiness schema | **[Confirmed]** | Add AutoDealer JSON-LD: name, ABN, licence MD32748, address, phone, hours, geo. It helps Google ads, Maps and AI answers. |
| W7 | `robots.txt` returns 404 | **[Confirmed]** | Ask the platform to serve `User-agent: *` / `Allow: /` / `Sitemap: https://monsoormotors.com.au/sitemap.xml`. |
| W8 | No reviews shown on site | **[Confirmed]** | Show real Google reviews (widget or link). Ad clickers check reviews before they call. |
| W9 | Prices show "Exc. Gov. Charges"; ads use "+ stamp duty" | **[Confirmed]** | Keep ads and site consistent. For vehicle ads, Google checks the feed price matches the landing page. **[Check]** the Australian price rules in Merchant Center before uploading. |
| W10 | Vehicle detail pages (VDPs) for the feed | **[Check]** | Each car needs its own URL with price, km, year, make, model, VIN or stock number, and photos. Ask the platform whether it can export a Google vehicle feed (most dealer platforms can). |
| W11 | Finance / Rent-to-Own page | **[Check]** | Google restricts financial claims. Ads may say "finance available" generally. No rates, approval promises or "bad credit OK" unless the owner confirms and the policy allows it. |

Good already: phone links use 0434 137 393; AI crawlers (GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, PerplexityBot) and Bingbot all get through (200); HTTPS; sitemap with 30 URLs; licence MD32748 in the footer.

---

## 3. Google Ads: launch plan

**Step 0 (before spending):** W1–W3 done. Google Business Profile linked. Conversion tracking tested with a real call and a real form.

**Campaign 1: Search (calls + enquiries).** Phrase and exact match, a 30–40 km radius around 530 Albany Highway, people *in* the area.

| Ad group | Example keywords | Landing page |
|---|---|---|
| Used cars local | used cars Victoria Park, used car dealer Perth, used cars for sale Perth | /stock |
| Japanese imports | japanese import cars Perth, import car from japan Perth, japanese hybrid import | Imports page (build it if missing) |
| Sell your car | sell my car Perth, we buy cars Perth, cash for cars Victoria Park | /sell-your-car |
| Rent to own / finance **[Check]** | rent to own car Perth, car finance Perth | /finance |
| Brand | monsoor motors | home |

Negative keywords: jobs, salary, wreckers, parts, scrap, rental/hire (rent-to-own only), auction login, free.

Ad assets: call (0434 137 393), location, sitelinks (Stock, Sell Your Car, Imports, Rent to Own), and callouts ("Licensed dealer MD32748", "Japanese auction imports", "We buy cars", "See the auction sheet before we bid" for pre-orders only).

**Campaign 2: Vehicle ads (Performance Max with a Merchant Center vehicle feed).** Shows each car with photo, price and km. It's the Google version of what John Hughes and Westside run on Meta (section 5). Needs W10.

**Budget:** the owner's call. After 2 weeks, cost per lead = spend ÷ tracked leads; scale only the ad groups with the lowest cost per lead.

---

## 4. ChatGPT: getting shown there

### A. Free: be the answer ChatGPT gives (do this first)
ChatGPT search pulls from the web, largely Bing's index.
- Bots allowed: **already OK [Confirmed]**.
- Register in **Bing Webmaster Tools** and submit the sitemap.
- Add `/llms.txt`: who Monsoor is, services, the import process, pre-order steps, address, phone, licence.
- Add AutoDealer schema (W6) and an FAQ on the Imports, Sell and Finance pages. Answer the real questions: "how does importing a car from Japan work?", "how long does it take?", "do I see the auction sheet?" (yes, for pre-orders), "do you deliver?" (no, buyers collect from the yard).
- Get real Google reviews, and keep the name, address and phone identical on Google, Facebook, carsales and directories.

### B. Paid: ChatGPT ads
- **[Confirmed]** Self-serve ChatGPT Ads Manager, AUD 25/day minimum per campaign. Objectives: views, clicks or conversions. Location targeting goes down to city level where available. Product-feed campaigns exist.
- **[Check]** OpenAI's ad policies for vehicles and finance before you run anything about finance or rent-to-own.
- Recommendation: a 2-week test at the minimum, **Clicks** objective, Perth only, one campaign for "Japanese import / pre-order" pointing to the imports page. Compare its cost per lead with Google. It's new and unproven for local dealers, so keep it small.

---

## 5. Content references with proven numbers

"Proven" here means one of two things: an ad a large dealer has kept running for months (advertisers switch off what doesn't sell), or public view counts. Numbers were read on 23 Dec 2026.

### A. Perth dealer ads that keep running (Meta Ad Library)
| Advertiser | Format | Running since | What it is | Library link |
|---|---|---|---|---|
| **Westside Auto Wholesale** (78,853 page likes) | Stock **carousel** of real 4x4s with price in the headline | 1 Jul 2026 (about 6 months) | "WA was made for 4x4s. Find yours at Westside… 500+ 4x4s ready for work and adventure" | facebook.com/ads/library?id=1700597361205778 |
| Westside Auto Wholesale | Dynamic (DCO) offer | **26 May 2025 (about 19 months)** | "Fixed price servicing from $249" | facebook.com/ads/library?id=726319853149526 |
| Westside Auto Wholesale | Dynamic (DCO) offer | 2 Jul 2025 (about 18 months) | "Full car service from $249" | facebook.com/ads/library?id=707113362296321 |
| **John Hughes** (9,085 page likes, Victoria Park) | Stock **carousels** (18 of the 30 ads we read) linking to filtered stock search | 22 Jun 2026 (about 6 months) | One card per model, price + warranty tick-list, "Shop now" | e.g. facebook.com/ads/library?id=1773138300534883 |
| John Hughes | Offer carousel | Nov 2026 | "3 MGs. 3 reasons to upgrade", with real prices | (in library) |

**Takeaway:** the long-running dealer ads aren't cinematic. They're **real cars, real prices, one clear range promise**, in carousel form, plus **one simple fixed-price offer**. 3MT True Value Auto (a Victoria Park competitor) runs no Meta ads right now and has 117 TikTok followers, so there's room locally.

### B. Video formats with public view counts (YouTube)
| Channel | Video | Views | Format to copy |
|---|---|---|---|
| Toprank Importers (US JDM importer) | "R34 Skyline GT-R for sale at Toprank JDM Importers" | ~2.4M | **Walk-around of one import for sale**: start, rev, details, price |
| Auto Expert John Cadogan (AU) | "Top 20 Ways to Beat a Car Dealer" | ~1.2M | Buyer-side advice. Trust comes from being on the buyer's side |
| ReDriven (AU) | "How to inspect a used car" | ~240K | **Inspection checklist** at the yard |
| ReDriven (AU) | "Should you buy a used Mazda CX-9? What goes wrong?" | ~200K | **"Should you buy a used X?"** per model you stock |
| Hagerty | Feature on TopRank's JDM classics | ~610K | Behind the scenes at the importer |

(Counts read from YouTube search results; rounded.)

### C. Monsoor content system built on these
Brand rules still apply: real cars only, "+ stamp duty" next to every price, no delivery or transport claims, finance wording kept general, and big-brand "show, don't tell" for video.

| Pillar | Copies | Weekly | Look |
|---|---|---|---|
| **1. Stock carousel ads** (always on) | Westside / John Hughes | Refresh when stock changes | Clean real photos, the car big, one strip: year · model · km · price + stamp duty. Navy-night end card. |
| **2. Range-promise ad** | "WA was made for 4x4s" | 1 evergreen | "Japanese hybrids, hand-picked at auction. See the sheet before we bid." with 4–6 real cars |
| **3. Walk-around of one import** (30–60 s reel, 3–8 min YouTube) | Toprank R34 for sale | 1 | Handheld, natural sound: start-up, panel gaps, interior, auction sheet on screen, price at the end |
| **4. "Should you buy a used ___?"** | ReDriven | 1 | Talking to camera at the yard next to that model: 3 good points, 3 things to check, link to stock |
| **5. Buyer-side advice** | Cadogan, ReDriven inspection | 1 every 2 weeks | "5 things to check on a Japanese import" (Car Smarts series) |
| **6. One simple offer** | Westside fixed-price servicing | 1 evergreen | One price, one action. For example an Aureus pre-sale detail for buyers, or a free valuation for sellers |

**Use each piece three times:** a reel for Meta/TikTok, a YouTube long version, and the same facts on the website (stock page, FAQ, blog). That last step is what helps Google and ChatGPT.

---

## 6. Order of work

1. W1–W3: tags, conversions, contact snippet phone. **This week.**
2. Google Business Profile linked + Bing Webmaster + robots.txt + schema + llms.txt.
3. Google Search campaign live (5 ad groups above).
4. Ask the platform for the vehicle feed → Merchant Center → vehicle ads.
5. Meta: rebuild in the new ad account with stock carousels + a range-promise ad (see `2026-12-18 New Ad Account - Rebuild Spec + Lessons.md`).
6. ChatGPT ads: 2-week test at A$25/day, only after steps 1–3 work.
7. Weekly content per section 5C. Review cost per lead per channel every 2 weeks.

## Facts / access needed from the owner
- Who can add GTM/tags on the dealer platform (support contact or admin login)?
- Can the platform export a Google vehicle inventory feed?
- Google Ads account: existing or new? Who's billed?
- Ad budget for the first 2-week test (Google, plus ChatGPT if wanted).
- Are finance/rent-to-own ads wanted on Google? (Policy check first.)
