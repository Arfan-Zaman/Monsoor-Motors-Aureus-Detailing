# Aureus Detailing: SEO-fixed FAQs (23 Dec 2026)

Built from the live site as it stood on 23 Dec 2026. The home page has 7 FAQs with matching FAQPage schema; Packages and Services have none. Prices and times below come from the live Packages and Services pages.

## What was wrong with the current 7 FAQs

| # | Current question | Problem | Fix |
|---|---|---|---|
| 1 | Mobile and workshop? | Says vans travel "across Perth metro", but the site elsewhere says free within 20 km. Starts with "Yes!" | Answer first, same 20 km rule everywhere |
| 2 | Water and power? | It's a claim to confirm. Our own earlier site brief said customers need a tap and power point | Keep only if true (see owner list) |
| 3 | Suburbs | Fine, but nothing for people outside 20 km | Added "Further out? Call 0434 137 393" |
| 4 | How long? | Says Level 2 takes "2.5 to 3 hours"; the Packages page says 2 h 30 min | Matches the Packages page now |
| 5 | Wax vs ceramic | "4–8 weeks" is an unsourced number, and it's a Services topic on the home page | Moved to Services, number removed |
| 6 | When do I pay? | Doesn't say how (card, EFTPOS, cash) | Added payment methods |
| 7 | Rain | Fine | Tightened |

**Missing** (the questions people search most): **price** ("how much does car detailing cost in Perth"), rescheduling, pre-sale detailing, SUVs/utes/vans/fleets. On Packages: package differences and add-ons. On Services: ceramic coating price, paint correction, headlights.

## SEO rules these FAQs follow
- The first sentence answers the question directly, so Google's People Also Ask, AI Overviews and ChatGPT can lift it as the answer.
- Answers are short (most under 60 words), with real prices, times and place names (Perth, Victoria Park, 20 km).
- Each question appears on one page only. Home covers general questions, Packages covers prices, Services covers treatments. No duplicate FAQ blocks across pages.
- The FAQPage schema text is **exactly** the visible text. Both are generated from one source (`Tools/aureus_faq_build.py`).
- Questions are H3s under one H2, and no answer is hidden behind a script (`<details>` is fine).
- **Be aware:** since 2023, Google only shows the FAQ drop-down in search results for well-known government and health sites. These FAQs won't add that drop-down for Aureus. They still help Google understand the page and answer long questions, and they're what ChatGPT, Perplexity and AI Overviews quote.

## Owner must confirm before publishing
1. **Water and power:** does every mobile unit really carry its own water and power? If not, change answer 4 to: "Usually we use an outdoor tap and power point near the car. No tap or power? Tell us when you book and we'll arrange a self-powered setup."
2. **Rain:** is rescheduling to the next clear day always free, even inside 4 hours of the booking?
3. **Outside 20 km:** do you go further for a fee? If yes, give the fee and I'll add it.
4. **6-month ceramic sealant** in Level 3: that's the live Packages page wording. Keep it only if it matches the product used.
