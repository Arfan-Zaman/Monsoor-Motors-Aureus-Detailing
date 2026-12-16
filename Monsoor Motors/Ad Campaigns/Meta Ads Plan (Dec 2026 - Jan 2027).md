# Meta Ads Plan: December Special + C-HR Pre-Booking

Monsoor Motors · 530 Albany Highway, Victoria Park WA 6100 · MV Dealer Licence MD32748
Written 16 Dec 2026. **Status: plan only. Nothing is live and nothing has been spent.** Every launch, budget and pause needs the owner's yes. **Owner's budget: $500 in total for both campaigns (section 4).**

---

## 1. The two campaigns

| | December Special | C-HR Hybrid pre-booking |
|---|---|---|
| Goal | Awareness → messages → test drive → sale on the yard | Leads → deposit before the cars land |
| Offer | **Cars under $5,000:** 2006 Honda Jazz GLi (208,000 km), 2009 Honda Accord VTi (287,000 km), 2007 Toyota Corolla Conquest (207,500 km). **SUVs under $10,000:** 2009 Mercedes-Benz ML 300 CDI 4x4 diesel (187,000 km), 2015 Mitsubishi Outlander LS (256,000 km), 2008 Lexus RX350 Sports Luxury (273,000 km) | Three 2019 Toyota C-HR Hybrids arriving in Perth in January 2027: Mode-Nero 101,000 km **$25,990**, Mode-Bruno 106,000 km **$26,990**, G (pearl) 44,000 km **$28,990**, all + stamp duty. Deposit holds the car; price goes up on arrival |
| Runs | Thu 17 Dec – Thu 31 Dec (15 days) | Thu 17 Dec – until all three have deposits, latest 31 Jan |
| Creative ready | 4:5 and 1:1 statics in `Facebook/2026-12 December Special/Static Ads/` | Carousel v4 "Booking for January" (8 slides), statics `CHR-PreBooking-STATIC-AD-v2-A-January` and `-B-Price` |
| Creative missing | 9:16 version for Stories/Reels; a "Message us 1, 2 or 3" version (the current image says "Comment"); a 15–20 s real phone video of the six cars on the yard | Reels still waiting for Arfan's review |

---

## 2. Where the buyers live

**Method.** ABS Census 2021 by postcode (postal area), for the 54 Perth postcodes within 25 km of the yard. Distance is straight line from Victoria Park. Each postcode is scored for each buyer type (weights in `Tools/census_suburbs.py`); the full data is in `Suburb-Data-Census-2021.csv` next to this plan. Census data is from August 2021, so treat it as a guide to who lives where, not exact counts today.

### 2a. Cars under $5,000: students, young workers, new arrivals, first or second car

The strongest postcode is **6102 Bentley/St James**: Curtin University is there, so it has the highest share at uni or TAFE and the lowest personal income near the yard. **6107 Cannington and surrounds** is the biggest nearby population.

Core, up to 7 km (158,274 people):

| Postcode | Suburbs | km | People | Personal income /wk | At uni or TAFE | Homes with 0–1 car |
|---|---|---:|---:|---:|---:|---:|
| 6102 | Bentley, St James | 3.7 | 13,949 | $693 | 18.5% | 52.3% |
| 6100 | Victoria Park, Burswood, Lathlain | 0.8 | 15,816 | $1,057 | 11.6% | 55.6% |
| 6101 | East Victoria Park, Carlisle | 2.0 | 17,301 | $1,014 | 10.4% | 49.6% |
| 6103 | Rivervale | 2.3 | 10,897 | $1,015 | 10.0% | 56.9% |
| 6104 | Belmont, Ascot, Redcliffe | 5.0 | 15,082 | $879 | 7.3% | 46.0% |
| 6105 | Cloverdale, Kewdale | 6.7 | 16,283 | $806 | 7.9% | 47.0% |
| 6151 | South Perth, Kensington | 2.6 | 17,226 | $1,131 | 9.9% | 49.5% |
| 6152 | Como, Manning, Karawara, Waterford, Salter Point | 5.2 | 26,227 | $927 | 11.0% | 45.7% |
| 6004 | East Perth | 2.3 | 11,681 | $1,174 | 12.1% | 76.2% |
| 6000 | Perth CBD | 4.1 | 13,812 | $1,142 | 14.9% | 78.5% |
| | *Average, all 54 postcodes within 25 km* | | | *$881* | *7.9%* | *40.8%* |

Second ring, mostly 7–13 km (199,771 people):

| Postcode | Suburbs | km | People | Personal income /wk | At uni or TAFE | Homes with 0–1 car |
|---|---|---:|---:|---:|---:|---:|
| 6107 | Cannington, Beckenham, Kenwick, Queens Park, Wilson, Wattle Grove | 8.3 | 48,583 | $789 | 10.2% | 39.8% |
| 6147 | Langford, Lynwood, Parkwood | 8.5 | 15,038 | $689 | 8.2% | 41.0% |
| 6148 | Riverton, Rossmoyne, Shelley, Ferndale | 6.7 | 18,974 | $779 | 8.1% | 35.8% |
| 6108 | Thornlie | 11.3 | 23,665 | $682 | 7.1% | 36.3% |
| 6109 | Maddington, Orange Grove | 13.2 | 13,143 | $644 | 6.6% | 43.2% |
| 6051 | Maylands | 4.0 | 13,199 | $1,050 | 10.1% | 62.4% |
| 6060 | Yokine, Tuart Hill, Joondanna | 9.1 | 25,486 | $964 | 8.6% | 55.6% |
| 6061 | Mirrabooka, Balga, Nollamara | 12.8 | 41,683 | $713 | 8.5% | 49.8% |
| | *Average, all 54 postcodes within 25 km* | | | *$881* | *7.9%* | *40.8%* |

### 2b. SUVs under $10,000: families on a budget

Bigger households, household income around or below the area's typical, mostly south-east of the yard along Albany Highway and Leach Highway. 378,159 people.

| Postcode | Suburbs | km | People | Household size | Household income /wk | Born overseas |
|---|---|---:|---:|---:|---:|---:|
| 6107 | Cannington, Beckenham, Kenwick, Queens Park, Wilson, Wattle Grove | 8.3 | 48,583 | 2.7 | $1,727 | 50.2% |
| 6147 | Langford, Lynwood, Parkwood | 8.5 | 15,038 | 2.6 | $1,458 | 49.0% |
| 6148 | Riverton, Rossmoyne, Shelley, Ferndale | 6.7 | 18,974 | 2.7 | $1,904 | 46.0% |
| 6155 | Canning Vale, Willetton | 11.4 | 53,765 | 3.1 | $2,243 | 50.9% |
| 6108 | Thornlie | 11.3 | 23,665 | 2.7 | $1,571 | 41.7% |
| 6109 | Maddington, Orange Grove | 13.2 | 13,143 | 2.7 | $1,358 | 43.2% |
| 6110 | Gosnells, Huntingdale, Southern River | 16.4 | 44,873 | 2.8 | $1,618 | 39.1% |
| 6105 | Cloverdale, Kewdale | 6.7 | 16,283 | 2.4 | $1,558 | 44.0% |
| 6104 | Belmont, Ascot, Redcliffe | 5.0 | 15,082 | 2.3 | $1,666 | 37.3% |
| 6102 | Bentley, St James | 3.7 | 13,949 | 2.3 | $1,410 | 48.5% |
| 6101 | East Victoria Park, Carlisle | 2.0 | 17,301 | 2.3 | $1,974 | 35.4% |
| 6103 | Rivervale | 2.3 | 10,897 | 2.1 | $1,723 | 41.3% |
| 6063 | Beechboro | 13.0 | 15,045 | 2.9 | $1,632 | 41.3% |
| 6058 | Forrestfield | 10.6 | 13,181 | 2.5 | $1,614 | 29.1% |
| 6057 | High Wycombe, Maida Vale | 11.2 | 16,697 | 2.6 | $1,816 | 23.8% |
| 6061 | Mirrabooka, Balga, Nollamara | 12.8 | 41,683 | 2.4 | $1,374 | 48.6% |
| | *Average, all 54 postcodes within 25 km* | | | *2.5* | *$1,871* | *38.2%* |

### 2c. C-HR Hybrid ($25,990–$28,990 + stamp duty): professionals, young couples, rideshare drivers

Two groups. Inner suburbs with higher incomes and many 20–34-year-olds (187,168 people):

| Postcode | Suburbs | km | People | Household income /wk | Aged 20–34 | Speak a South Asian language |
|---|---|---:|---:|---:|---:|---:|
| 6100 | Victoria Park, Burswood, Lathlain | 0.8 | 15,816 | $1,896 | 30.6% | 5.9% |
| 6101 | East Victoria Park, Carlisle | 2.0 | 17,301 | $1,974 | 29.3% | 4.3% |
| 6151 | South Perth, Kensington | 2.6 | 17,226 | $2,113 | 22.0% | 1.9% |
| 6152 | Como, Manning, Karawara, Waterford, Salter Point | 5.2 | 26,227 | $1,919 | 23.9% | 2.5% |
| 6004 | East Perth | 2.3 | 11,681 | $2,005 | 38.0% | 5.0% |
| 6000 | Perth CBD | 4.1 | 13,812 | $1,964 | 46.6% | 4.0% |
| 6005 | West Perth | 5.8 | 6,102 | $1,918 | 39.3% | 3.3% |
| 6006 | North Perth | 6.4 | 9,623 | $2,323 | 24.5% | 0.4% |
| 6007 | Leederville | 6.9 | 8,095 | $2,349 | 29.0% | 1.7% |
| 6050 | Mount Lawley, Menora | 5.7 | 15,770 | $2,088 | 22.0% | 1.3% |
| 6153 | Applecross, Mount Pleasant, Ardross | 7.7 | 21,419 | $2,340 | 16.2% | 2.3% |
| 6103 | Rivervale | 2.3 | 10,897 | $1,723 | 34.1% | 5.5% |
| 6051 | Maylands | 4.0 | 13,199 | $1,623 | 31.4% | 5.0% |
| | *Average, all 54 postcodes within 25 km* | | | *$1,871* | *22.1%* | *4.7%* |

The south-east corridor: large, family suburbs with big South Asian communities, where Toyota hybrids are popular for commuting and rideshare driving (350,027 people). It reaches 24 km because pre-order buyers travel further for the right car.

| Postcode | Suburbs | km | People | Household income /wk | Aged 20–34 | Speak a South Asian language |
|---|---|---:|---:|---:|---:|---:|
| 6107 | Cannington, Beckenham, Kenwick, Queens Park, Wilson, Wattle Grove | 8.3 | 48,583 | $1,727 | 28.7% | 14.6% |
| 6155 | Canning Vale, Willetton | 11.4 | 53,765 | $2,243 | 17.4% | 12.2% |
| 6148 | Riverton, Rossmoyne, Shelley, Ferndale | 6.7 | 18,974 | $1,904 | 14.8% | 8.8% |
| 6147 | Langford, Lynwood, Parkwood | 8.5 | 15,038 | $1,458 | 20.7% | 8.1% |
| 6110 | Gosnells, Huntingdale, Southern River | 16.4 | 44,873 | $1,618 | 19.7% | 7.4% |
| 6112 | Armadale, Harrisdale, Piara Waters, Forrestdale | 23.6 | 70,564 | $1,853 | 21.8% | 10.1% |
| 6164 | Success, Atwell, Jandakot, Aubin Grove | 18.2 | 66,124 | $2,210 | 22.6% | 3.5% |
| 6149 | Bull Creek, Leeming | 11.1 | 18,905 | $2,155 | 14.0% | 4.1% |
| 6150 | Murdoch, Bateman, Winthrop | 11.3 | 13,201 | $2,112 | 17.6% | 3.9% |
| | *Average, all 54 postcodes within 25 km* | | | *$1,871* | *22.1%* | *4.7%* |

### 2d. Community languages (people who speak the language at home, Census 2021)

These postcodes hold most of the Bengali, Nepali, Punjabi, Hindi and Urdu speakers near the yard. The Nepali-speaking community in 6107 and 6102 is largely students (Curtin). This supports a small language-targeted test ad set (section 3).

| Postcode | Suburbs | km | Bengali | Nepali | Punjabi | Hindi | Urdu |
|---|---|---:|---:|---:|---:|---:|---:|
| 6107 | Cannington, Beckenham, Kenwick, Queens Park, Wilson, Wattle Grove | 8.3 | 282 | 707 | 2,815 | 792 | 694 |
| 6155 | Canning Vale, Willetton | 11.4 | 444 | 84 | 1,431 | 875 | 610 |
| 6112 | Armadale, Harrisdale, Piara Waters, Forrestdale | 23.6 | 112 | 121 | 2,230 | 817 | 417 |
| 6105 | Cloverdale, Kewdale | 6.7 | 259 | 119 | 203 | 158 | 336 |
| 6110 | Gosnells, Huntingdale, Southern River | 16.4 | 181 | 61 | 740 | 339 | 709 |
| 6102 | Bentley, St James | 3.7 | 56 | 230 | 208 | 160 | 298 |
| 6147 | Langford, Lynwood, Parkwood | 8.5 | 168 | 42 | 280 | 133 | 185 |
| 6061 | Mirrabooka, Balga, Nollamara | 12.8 | 70 | 127 | 1,241 | 534 | 536 |
| 6055 | Guildford, Caversham, Hazelmere | 14.9 | 39 | 163 | 1,591 | 449 | 136 |

### Postcode lists to paste into Meta ("Add locations in bulk", Australia)

- **Cars under $5k:** 6102, 6100, 6101, 6103, 6104, 6105, 6151, 6152, 6004, 6000, 6107, 6147, 6148, 6108, 6109, 6051, 6060, 6061
- **SUVs under $10k:** 6107, 6147, 6148, 6155, 6108, 6109, 6110, 6105, 6104, 6102, 6101, 6103, 6063, 6058, 6057, 6061
- **C-HR:** 6100, 6101, 6151, 6152, 6004, 6000, 6005, 6006, 6007, 6050, 6153, 6103, 6051, 6107, 6155, 6148, 6147, 6110, 6112, 6164, 6149, 6150

Choose **"People living in this location"**, not "living in or recently in", so people driving through the airport or CBD don't use up the budget.

---

## 3. Account and campaign setup

### Before building anything (account checks)

1. Ad account currency **AUD**, time zone **Australia/Perth**. Time zone can't be changed later; if it's wrong, make a new ad account before launch.
2. Ad account, Facebook Page and Instagram account are all in the Monsoor Motors business portfolio.
3. A payment method is on the ad account (the owner adds it; Claude never enters card details).
4. WhatsApp Business number 0434 137 393 linked to the Page, if it is on the WhatsApp Business app.
5. **Special ad category: none.** These ads sell cars, not credit. Keep finance to the existing footnote ("*Finance subject to lender approval") and never put repayment figures in an ad. If Meta rejects an ad and asks for "Financial products and services", that category removes postcode and age targeting: switch the location to a radius around the yard.

### Campaign 1: December Special – Messages

- **Objective:** Engagement. Conversion location: **Messaging apps** (Messenger, Instagram, WhatsApp). Performance goal: maximise number of conversations.
- **Budget:** lifetime budget per ad set, so the ads can run on a schedule (Meta only allows ad scheduling with lifetime budgets). **Schedule 7:00–21:00 Perth time**, when someone can reply.
- **Placements:** Advantage+ placements, with Audience Network unticked.

| | Ad set 1A: Cars under $5k | Ad set 1B: SUVs under $10k |
|---|---|---|
| Locations | Postcodes in 2a (core + second ring), living in | Postcodes in 2b, living in |
| Age | Minimum 18 | Minimum 21 |
| Advantage+ audience suggestions (Meta treats these as hints; use the ones Ads Manager finds) | Used car, Honda, Toyota Corolla, Facebook Marketplace, Gumtree, Carsales; school: Curtin University; life events: new job, recently moved | Sport utility vehicle, Mitsubishi Outlander, Lexus, Mercedes-Benz, camping; parents |
| Creative | Static 4:5 + 1:1 (+ 9:16 when made); carousel of the three cars, one real photo each with year, km and price | Same pattern with the three SUVs |
| Message greeting | "Hi {first name}! Thanks for messaging Monsoor Motors, Victoria Park. Which car would you like to see?" | Same |
| Ice-breaker questions | Is the Honda Jazz still available? / Is the Honda Accord still available? / Is the Toyota Corolla still available? / Can I book a test drive? | Is the Mercedes ML 300 still available? / Is the Outlander still available? / Is the Lexus RX350 still available? / Can I book a test drive? |

**Primary text, Cars under $5k (draft):**

> Three cars under $5,000 at Monsoor Motors, Victoria Park:
> 1. 2006 Honda Jazz GLi, 208,000 km
> 2. 2009 Honda Accord VTi, 287,000 km
> 3. 2007 Toyota Corolla Conquest, 207,500 km
> Message us the number and we'll book your test drive.
> 530 Albany Highway, Victoria Park · 0434 137 393 · MV Dealer Licence MD32748

Headline: **Budget cars under $5K at Monsoor Motors** (Arfan's wording, 16 Dec) · Description: + stamp duty. Subject to availability. · Button: Send message

**Primary text, SUVs under $10k (draft):**

> Three SUVs under $10,000 at Monsoor Motors, Victoria Park:
> 1. 2009 Mercedes-Benz ML 300 CDI, 4x4 diesel, 187,000 km
> 2. 2015 Mitsubishi Outlander LS, 5 seats, 256,000 km
> 3. 2008 Lexus RX350 Sports Luxury, 273,000 km
> Message us the number and we'll book your test drive.
> 530 Albany Highway, Victoria Park · 0434 137 393 · MV Dealer Licence MD32748

Headline: **SUVs under $10,000 in Victoria Park** · Description: + stamp duty. Subject to availability. · Button: Send message

### Campaign 2: Local awareness (December) — on hold, not in the $500 budget

Post the yard video as a normal Reel instead. Use the setup below only if the budget grows.

- **Objective:** Awareness → Reach. **Frequency cap: 2 impressions per 7 days.**
- **Location:** 10 km radius pinned on 530 Albany Highway, people living in. Age minimum 18.
- **Creative:** a real 15–20 s phone video on the yard: the six December cars, someone from the yard saying the offer in plain words, address and phone on the end card. Real footage only on the Monsoor feed.
- **Why:** cheap local reach, and everyone who watches becomes a retargeting audience for Campaigns 1 and 3.

### Campaign 3: C-HR Hybrid pre-booking – Leads

- **Objective:** Leads. Conversion location: **Instant forms**, form type **Higher intent** (adds a review screen, so fewer junk leads).
- **Placements:** Advantage+ placements, Audience Network unticked.

| Ad set | Who | Locations | Notes |
|---|---|---|---|
| 3A Prospecting | New people | Postcodes in 2c (inner + corridor), living in. Age min 21 | Suggestions: Toyota, hybrid vehicle, Toyota Prius, fuel economy, Japanese imports, Uber, DiDi |
| 3B Retargeting (from 1 Jan) | People who know us | Perth, 40 km radius | Custom audiences: Page and Instagram engagers (90 days), people who watched 50%+ of the C-HR videos, people who messaged the Page, people who opened the form and didn't send it |
| 3C Language test (7 days) — on hold, not in the $500 budget | Bengali, Nepali, Punjabi, Hindi, Urdu speakers | 25 km radius around the yard | Same ads. Add a line such as "We speak Bangla" only if it is true at the yard. Keep it only if its cost per lead beats 3A |

Exclude people who already sent the C-HR form from 3A and 3B.

**Instant form:**
1. Which C-HR do you want? Mode-Nero / Mode-Bruno / G (pearl) / Not sure yet
2. When could you pay the deposit? This week / Before the cars arrive / Just looking for now
3. Will you need finance? Yes / No / Not sure
4. Do you have a car to trade in? Yes / No
5. Contact: full name, phone number, postcode
6. Privacy policy link (the website's privacy page; owner to confirm the URL)
7. End screen: "Thanks. We'll call you on the number you gave. Questions now? Call or text 0434 137 393."

**Primary text (draft):**

> Three 2019 Toyota C-HR Hybrids land in Perth in January. Book yours now at the pre-order price:
> Mode-Nero, 101,000 km: $25,990
> Mode-Bruno, 106,000 km: $26,990
> G (pearl), 44,000 km: $28,990
> All + stamp duty. A deposit holds your car. The price goes up when they arrive.
> Monsoor Motors · 530 Albany Highway, Victoria Park · MV Dealer Licence MD32748

Headline: **Toyota C-HR Hybrid: booking for January** · Button: Book now

When a car takes a deposit, change the ads the same day ("2 left", then "1 left"), only when true. Stop the campaign when all three are booked.

---

## 4. Budget: $500 in total (owner's budget, set 16 Dec)

The owner's budget is **$500 for both campaigns together**, 17 Dec to 31 Jan. It also fits Meta's $20 daily limit on ad account 329182567 (section 7). Lifetime budgets, so Meta paces the spend and the 7:00–21:00 schedule works.

| Campaign | Ad set | Dates | Lifetime budget | About per day |
|---|---|---|---:|---:|
| 1 December Special | 1A Cars under $5k | 17–31 Dec | $90 | $6 |
| 1 December Special | 1B SUVs under $10k | 17–31 Dec | $90 | $6 |
| 3 C-HR | 3A Prospecting | 17 Dec – 31 Jan | $260 | $5.65 |
| 3 C-HR | 3B Retargeting | 1–31 Jan | $60 | $1.95 |
| | **Total** | | **$500** | |

December spends about **$265** ($17.65 a day, under Meta's $20 cap); January about **$235**.

**Left out to fit $500:** paid Campaign 2 (awareness) and 3C (language test). Post the yard video as a normal Reel instead, and the census languages still shape 3A, whose corridor covers 6107 and 6155. If Meta says 3B's budget is below its minimum, add its $60 to 3A.

**What to expect (estimates, not promises; full working in `Page-Analysis-2026-12-16.md`):** December Special about 12–35 conversations (A$5–15 each); C-HR about 5–10 form leads (A$30–60 each); 20,000–42,000 ad impressions in the target postcodes. A good outcome is 1–2 December cars sold and 1–2 C-HR deposits from the ads. Replace these with real numbers after four days. For comparison, the Page's organic content reached 15,766 people in the last 30 days but started only 4 conversations.

C-HR spend stops early if all three cars are booked; the money left over stays unspent. At this budget no ad set will reach Meta's "learning" target; that's normal for a local dealer. Judge on real conversations, test drives and sales.

**Rules for changing budget (all changes need the owner's yes, and the total stays $500):**
- Don't judge an ad set until it has spent about $25 (about four days).
- If one December ad set's cost per conversation is more than double the other's, move the rest of its budget to the cheaper one.
- A car sells: take it out of every ad the same day. Advertising a car that's gone can be bait advertising under the Australian Consumer Law.
- Boxing Day (Sat 26 Dec): no room to raise the total under Meta's $20 cap; if one December ad set is clearly ahead, move the other's remaining budget to it.

---

## 5. Timeline

| Date | What |
|---|---|
| Wed 16 Dec | Plan done. Connect Meta to Claude (section 7). Owner works through the checklist (section 8) |
| Thu 17 Dec | Claude builds all campaigns **paused** in Ads Manager; owner reviews; launch on the owner's yes |
| Sat 19 – Sun 20 Dec | First check: messages coming in? replies fast enough? |
| Tue 22 Dec | First budget shift by the rules above |
| Thu 24 Dec | Pause messages ads for Christmas Day unless someone will reply on the 25th |
| Sat 26 Dec | Boxing Day: move budget to the better December ad set if one is clearly ahead (total stays the same) |
| Thu 31 Dec, 23:59 | December Special ends. Campaign 1 off. C-HR retargeting (3B) starts 1 Jan |
| January | C-HRs land: new creative with real yard photos ("Now in Perth"), remaining cars move to their arrival price (owner sets it) |

---

## 6. Where the sale is won: replying fast

- Reply to every message **within 5 minutes between 7:00 and 21:00**. Message ads only work if someone answers quickly. Decide who replies and who covers when they're busy.
- Call every C-HR form lead the same day.
- In Meta Business Suite Inbox, label each chat: **Dec Under 5k**, **Dec SUV**, **C-HR**, then **Test drive booked**, **Deposit**, **Sold**.
- Free extra reach: post each of the six December cars on Facebook Marketplace (and Gumtree/carsales if they aren't already listed).

---

## 7. Connecting Claude so it can watch everything

Right now **no Meta ad account is connected** to any connector here (checked 16 Dec). Claude can already **see** Meta through Claude in Chrome, using Arfan's own Facebook login in his Chrome (read-only so far).

**What Chrome showed (16 Dec 2026):**

| Item | Status |
|---|---|
| Monsoor Motors Page | Arfan manages it. About 1K followers. **Instagram is not connected to the Page.** 10 unread comments and 1 unread message in the Business Suite inbox |
| Business portfolio | **None for Monsoor Motors.** The Page sits under "Other assets". Portfolios Arfan can see belong to other businesses |
| Ad account 727680158732127 (Arfan's own) | Never used. **No payment method, no Page linked** |
| Ad account 329182567 (Mohammod Monsor's, shared with Arfan) | Card on file with automatic payments. 35 older campaigns, none running. **Account spending limit $150** (all of it left). **Meta's daily spending limit $20.** Bills at $75 or on 31 Dec |
| Pixel / dataset | None in Events Manager |

**What this means:** 329182567 is the only account that can run ads today. The owner's $500 budget (section 4) spends under $20 a day, so Meta's daily limit is fine. The $150 account spending limit is not: it stops every ad once $150 is spent. Fix before launch:
- The owner raises the account spending limit to **$500** (Billing & payments → Account spending limit). Owner's card, owner's decision. This also stops the ads from ever spending more than the $500.
- January: set up a Monsoor Motors business portfolio, move the Page and Instagram in, and open an ad account in the company's name so invoices go to Monsoor Motors Pty Ltd.

Steps, in order:

1. **Business portfolio check** (business.facebook.com → Settings, 10 min): the Page, Instagram account and ad account sit in the Monsoor Motors portfolio; Arfan has full control (or at least "manage campaigns" and "view performance") on the ad account and Page; payment method added by the owner.
2. **Connect the ad account** (5 min): Claude sends a Meta login link from the Higgsfield Ads Studio connector, which is already signed in here. Log in with Facebook and pick the Monsoor business, ad account, Page and Instagram. After that Claude can read the account, campaigns, ad sets, ads, results and audiences, and build campaigns paused. **Nothing goes live, no budget changes and nothing is paused without the owner's yes in chat.**
3. **Website tracking (Meta Pixel + Conversions API):** in Events Manager create a dataset (pixel) and send its ID to the website provider (Virtual Yard). Ask them to add the standard events: ViewContent on each car page, Lead on the enquiry form, Contact on phone and WhatsApp taps, and whether they support Conversions API. This lets us show ads again to people who looked at a car on the website and count website leads.
4. **Lead log** (Google Sheet in the Monsoor Google Drive, which Claude can already read): columns Date · Channel (Messenger / Instagram / WhatsApp / Form / Call / Walk-in) · Campaign / ad set · Car · Postcode · Stage (New → Replied → Test drive booked → Test drive done → Deposit → Sold → Lost) · Sale price · Notes. First names only. Keep it in Drive, not in this repo. Claude joins it with Meta spend to give cost per test drive and cost per sale by suburb.
5. **Daily report** (on the owner's yes, once step 2 is done): an 8:00 Perth check each morning with spend, conversations and leads, cost per result, frequency, ads to pause or scale, and leads still waiting for a reply.

---

## 8. Owner checklist before launch

- [ ] All six December cars still unsold; exact price for each
- [ ] **Prices must match the website.** On 16 Dec the site listed the Jazz at $5,480, the Accord at $5,980 and the Corolla at $6,450 (Exc. Gov. Charges), so "Cars under $5,000" can't run until the site shows the December prices or the headline changes. See `Facebook/2026-12 December Special/SEO - Cars Under 5k - Keywords and Image Metadata.md`, section 0
- [ ] C-HR deposit amount and refund terms, in writing, before any deposit is taken
- [ ] Holiday hours for 24, 25, 26, 31 Dec and 1 Jan
- [ ] Who replies to messages, and the backup
- [ ] Privacy policy URL for the lead form
- [ ] AI label: the December statics say "Scene digitally created", so tick Meta's AI disclosure when uploading; same for the C-HR carousel cover
- [x] Budget: $500 in total (owner, 16 Dec)
- [ ] Owner OKs the split in section 4
- [ ] Meta connected (section 7, steps 1–2)
- [ ] Owner agrees to run ads on ad account 329182567 and raises its $150 account spending limit to $500
- [ ] Reply to the 10 unread comments and 1 message on the Page before ads start
- [ ] Connect the Monsoor Motors Instagram account to the Page (if there is one)

---

*Sources: ABS Census 2021 General Community Profile tables G01, G02, G13, G15 and G34 by postal area (ABS Data API); postcode locations from OpenStreetMap. Car details and prices from the team's ad files and `Cars/Toyota C-HR Hybrid (black)/DETAILS.md` and the playbook (12 Dec 2026). Rerun the suburb data with `/opt/miniconda3/bin/python -I Tools/census_suburbs.py --out file.csv`.*
