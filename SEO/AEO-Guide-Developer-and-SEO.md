# AEO Guide: Monsoor Motors & Aureus Detailing
**For:** the website developer and the SEO specialist
**Prepared:** 23 Dec 2026 · Monsoor Motors Pty Ltd (ABN 31 695 324 193)
**Builds on:** `Monsoor Motors/SEO/Monsoor-Motors-SEO-Audit-2026-11-16.md`

---

## 1. What AEO is, and why we care

**AEO (Answer Engine Optimisation)** means making our business the answer that AI tools give. Those tools include ChatGPT, Google AI Overviews and AI Mode, Gemini, Perplexity, Copilot, Claude and Siri. People now ask them things like *"Where can I buy a reliable used Toyota hybrid in Perth?"* or *"Best car detailing near Victoria Park?"*, and often they never click a search result.

AEO does not replace SEO. Answer engines lean on the same things search does: being crawlable, being trusted, and having clear facts. AEO adds three things on top:

1. **Be extractable:** short, direct answers that an AI can lift word for word.
2. **Be a clear entity:** our name, address, licence, phone and services are identical everywhere, so AI tools are confident we are one real business.
3. **Be cited elsewhere:** reviews, directories, Facebook and local press that AI tools read and trust.

**The goal is still leads:** website enquiries and calls to **0434 137 393**.

### Fixed facts (use exactly these, everywhere)
| Field | Value |
|---|---|
| Legal name | Monsoor Motors Pty Ltd |
| Trading names | Monsoor Motors (used car dealer), Aureus Detailing (car detailing and car wash) |
| ABN | 31 695 324 193 |
| MV Dealer Licence | MD32748 |
| Address | 530 Albany Highway, Victoria Park WA 6100 |
| Phone | 0434 137 393 |
| Email | the Monsoor info@ address (add before publishing) |
| Website | https://monsoormotors.com.au |
| Opening hours | **TO CONFIRM with the owner before publishing** |
| Aureus web address | **TO CONFIRM** |

What we offer: used cars, pre-orders from Japanese auctions (the customer sees the auction sheet before we bid), rent-to-own, and buying cars from the public. **We do not offer transport or delivery.** Buyers, including regional WA buyers, collect from the yard. Prices are advertised "+ stamp duty".

> **Rule for everyone:** never publish a price, year, kilometre figure, stock claim, review count or result that hasn't been checked against the live listing or the owner. AI tools repeat what we say, including our mistakes.

---

## PART A: For the developer

### A1. Let AI crawlers in (robots.txt)
Many sites block AI bots by accident through a platform default or Cloudflare's "block AI bots" toggle. Check both. We **want** the search and answer bots:

```txt
# robots.txt: monsoormotors.com.au
User-agent: *
Allow: /

# AI search / answer engines: allow
User-agent: OAI-SearchBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Perplexity-User
Allow: /
User-agent: Claude-SearchBot
Allow: /
User-agent: Claude-User
Allow: /
User-agent: Bingbot
Allow: /
User-agent: Googlebot
Allow: /
User-agent: Applebot
Allow: /

# Model-training crawlers: owner's choice (allowing helps long-term brand knowledge)
User-agent: GPTBot
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: Applebot-Extended
Allow: /

Disallow: /admin/
Disallow: /cart/
Sitemap: https://monsoormotors.com.au/sitemap.xml
```
- If Cloudflare sits in front of the site: Security → Bots, and make sure "Block AI bots" or AI Crawl Control isn't blocking the search bots above.
- **Test:** `curl -A "OAI-SearchBot" -I https://monsoormotors.com.au/` should return `200`, not `403` or a challenge page.

### A2. Content must be in the HTML, not only in JavaScript
Most AI crawlers **do not run JavaScript**. If car listings, prices or FAQs only appear after JS loads, AI tools can't see them.
- Use server-side rendering (SSR) or static generation for every page that matters: home, stock list, each car, services, FAQ, contact and Aureus pages.
- **Test:** `curl -s https://monsoormotors.com.au/<car-page> | grep -i "<price or model>"`. If the text isn't in the raw HTML, fix it.
- Don't hide key answers in tabs, accordions that load on click, or images of text.

### A3. Structured data (JSON-LD)
The audit found the car listing schema is **good**, so keep it. It found **no business schema**, which is the biggest gap for AEO. Add these in `<head>` as `application/ld+json`.

**a) Site-wide AutoDealer (home page and contact page)**
```json
{
  "@context": "https://schema.org",
  "@type": ["AutoDealer", "LocalBusiness"],
  "@id": "https://monsoormotors.com.au/#dealer",
  "name": "Monsoor Motors",
  "legalName": "Monsoor Motors Pty Ltd",
  "url": "https://monsoormotors.com.au",
  "logo": "https://monsoormotors.com.au/<logo-path>.png",
  "image": "https://monsoormotors.com.au/<yard-photo>.jpg",
  "telephone": "+61434137393",
  "email": "<business email>",
  "taxID": "31 695 324 193",
  "identifier": [
    {"@type": "PropertyValue", "propertyID": "ABN", "value": "31695324193"},
    {"@type": "PropertyValue", "propertyID": "WA MV Dealer Licence", "value": "MD32748"}
  ],
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "530 Albany Highway",
    "addressLocality": "Victoria Park",
    "addressRegion": "WA",
    "postalCode": "6100",
    "addressCountry": "AU"
  },
  "geo": {"@type": "GeoCoordinates", "latitude": "<CONFIRM>", "longitude": "<CONFIRM>"},
  "areaServed": [{"@type": "City", "name": "Perth"}, {"@type": "State", "name": "Western Australia"}],
  "openingHoursSpecification": "<CONFIRM WITH OWNER>",
  "priceRange": "$$",
  "sameAs": [
    "<Facebook page URL>",
    "<Instagram URL>",
    "<Google Business Profile / Maps URL>"
  ],
  "department": {"@id": "https://monsoormotors.com.au/#aureus"}
}
```

**b) Aureus Detailing (Aureus home or services page)**
```json
{
  "@context": "https://schema.org",
  "@type": ["AutoWash", "LocalBusiness"],
  "@id": "https://monsoormotors.com.au/#aureus",
  "name": "Aureus Detailing",
  "parentOrganization": {"@id": "https://monsoormotors.com.au/#dealer"},
  "telephone": "+61434137393",
  "address": {"@type": "PostalAddress", "streetAddress": "530 Albany Highway", "addressLocality": "Victoria Park", "addressRegion": "WA", "postalCode": "6100", "addressCountry": "AU"},
  "makesOffer": [
    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "<Package name from the live price list>"}, "price": "<CONFIRM>", "priceCurrency": "AUD"}
  ]
}
```
*(Confirm that Aureus works from the same address before publishing. If it doesn't, use its own address.)*

**c) Other schema to add**
| Page | Schema |
|---|---|
| Every page | `BreadcrumbList`, `WebSite` (home only) |
| Each car | keep `Car` / `Vehicle` + `Offer` (price, `availability`, mileage, VIN). Set `availability` to `SoldOut` or remove the page as soon as a car sells |
| FAQ page and FAQ blocks | `FAQPage` with `Question` / `acceptedAnswer`. Google shows fewer FAQ rich results now, but answer engines still read the Q&A clearly |
| Guides and blog | `Article` with `author` (a real person), `datePublished`, `dateModified` |
| How-to content (e.g. "how pre-order works") | `HowTo`, or plain numbered steps in the HTML |
| Reviews shown on site | Only real reviews with a source. **Never** self-serve `AggregateRating` markup from reviews we picked ourselves |

**Validate** every template with Google's Rich Results Test and validator.schema.org before going live. Schema must match what is visible on the page.

### A4. Technical items from the audit (still open, and they matter for AEO)
- Return a real **404** for missing pages. The audit found soft 404s (`200 OK`).
- **Caching:** pages are sent as `no-store, no-cache`. Enable normal caching.
- **Images:** add lazy loading and WebP/AVIF. Car pages load 36–54 images.
- One `<h1>` per page, a unique `<title>` and meta description, and a self-referencing canonical.
- Fast mobile pages: aim to pass Core Web Vitals (LCP < 2.5 s, INP < 200 ms, CLS < 0.1).

### A5. Sitemaps and fast indexing
- `sitemap.xml` with accurate `<lastmod>`, updated when a car is added or sold.
- **Bing matters for AEO:** ChatGPT search and Copilot lean on Bing's index. Set up **Bing Webmaster Tools** (it can import from Google Search Console) and turn on **IndexNow** so new and sold cars update within hours.
- Submit the sitemap in Google Search Console too.

### A6. `llms.txt` (cheap, optional)
A plain-text map for AI tools at `https://monsoormotors.com.au/llms.txt`. It isn't an official standard and no major engine has said it uses it, so it's low priority, but it takes five minutes:
```md
# Monsoor Motors
> Licensed used car dealer (WA MD32748) at 530 Albany Highway, Victoria Park, Perth WA. Phone 0434 137 393. Also runs Aureus Detailing (car detailing and car wash).

## Key pages
- [Cars in stock](https://monsoormotors.com.au/<stock>): current used cars with prices (+ stamp duty)
- [Japanese auction pre-order](https://monsoormotors.com.au/<pre-order>): how pre-orders work; customer sees the auction sheet before we bid
- [Rent-to-own](https://monsoormotors.com.au/<rent-to-own>)
- [We buy cars](https://monsoormotors.com.au/<sell-your-car>)
- [Aureus Detailing](<aureus-url>): detailing packages and prices
- [FAQ](https://monsoormotors.com.au/faq)
- [Contact and hours](https://monsoormotors.com.au/contact)
```

### A7. Tracking AI traffic (GA4)
- Create a GA4 channel group or exploration called **"AI Assistants"** that matches referrers with this regex:
  `chatgpt\.com|chat\.openai\.com|perplexity\.ai|copilot\.microsoft\.com|gemini\.google\.com|claude\.ai|you\.com`
- Track **calls** (`tel:` link clicks) and **enquiry form submits** as key events, so AI visits can be tied to leads.
- Check server logs monthly for hits from OAI-SearchBot, PerplexityBot and Claude-SearchBot, to confirm the bots are reaching the site.

### Developer checklist
- [ ] robots.txt allows the AI search bots; Cloudflare isn't blocking them
- [ ] Key pages render in raw HTML (curl test passes)
- [ ] AutoDealer + Aureus JSON-LD live and validated
- [ ] FAQPage, BreadcrumbList and Article schema on their templates
- [ ] Sold cars update schema `availability` or the page returns 410/redirect
- [ ] Real 404s, caching on, lazy-loaded WebP images
- [ ] Bing Webmaster Tools + IndexNow + sitemaps submitted
- [ ] llms.txt published
- [ ] GA4 "AI Assistants" channel and call/form key events

---

## PART B: For the SEO specialist

### B1. Think in questions, not only keywords
Build a list of the **real questions** Perth buyers ask AI tools. Start with these and check volumes yourself (we have no verified volume data):

**Monsoor Motors**
- Where can I buy a used Toyota hybrid in Perth?
- Is it safe to buy a car from a Japanese auction? How does pre-ordering work?
- What is an auction sheet and how do I read the grade?
- How does rent-to-own a car work in WA? Who offers it?
- Who buys used cars for cash in Perth / Victoria Park?
- How much is stamp duty on a used car in WA? (link to the official WA Revenue calculator, don't quote a rate)
- Licensed used car dealers near Victoria Park

**Aureus Detailing**
- How much does car detailing cost in Perth?
- Best car detailing / car wash near Victoria Park
- Interior detail vs full detail: what's the difference?
- How often should I detail my car in the Perth summer?
- Ceramic coating vs paint protection: is it worth it? *(only if we offer it)*

Sources for more questions: Google "People also ask", Google autocomplete, AnswerThePublic or AlsoAsked, our Facebook Messenger enquiries, and what customers ask on the phone.

### B2. Write answer-first content
Every page and section should open with the answer, then the detail.

**Pattern:**
- **H2 phrased as the question.** Example: "How does a Japanese auction pre-order work?"
- **First 40–60 words give the full, direct answer.** Name us, the place and the fact.
- Then steps, a table or bullets, then proof (photos, an example auction sheet, a real customer story with consent).

**Example:**
> **How does a Japanese auction pre-order work at Monsoor Motors?**
> You tell us the make, model and budget. We find matching cars at Japanese auctions and show you the auction sheet (grade, kilometres and condition notes) **before we bid**. If you approve, we bid, import and comply the car, and you collect it from our yard at 530 Albany Highway, Victoria Park.

Rules:
- Use plain Australian English, short sentences and one idea per paragraph.
- Use real numbers only when checked: prices "+ stamp duty", real kilometres, real dates.
- Add a "Last updated" date on guides and pricing pages, and keep it honest.
- Use comparison tables (e.g. detailing packages: what's included and the price). AI tools love tables.
- Name a real author (e.g. "Written by Md Arfan Uz Zaman, Monsoor Motors") with a short bio. This supports E-E-A-T.
- Show, don't tell: real photos of the yard, the cars and the detailing work. No AI-made "results".

### B3. Pages to build or upgrade (priority order)
1. **FAQ hub:** 15–25 real questions across buying, pre-order, rent-to-own, selling to us, collection (no delivery), stamp duty and warranty. Use `FAQPage` schema.
2. **Japanese auction pre-order guide:** the process, how to read an auction sheet, timelines (confirm with the owner), and costs (+ stamp duty).
3. **Rent-to-own page:** how it works, who it suits and what you need. Have the owner check every term for Australian consumer and credit law before publishing.
4. **"We buy cars" page:** the steps, what to bring and how payment works.
5. **Aureus service pages:** one per package, with the price, what's included, time taken and before/after photos of real cars.
6. **Location page:** "Used cars & detailing in Victoria Park": suburbs served, directions and parking. Make it useful, not keyword-stuffed.

### B4. Entity and off-site signals (where AI tools learn about us)
AI answers lean heavily on **third-party sources**, not just our site.
- **Google Business Profile** for Monsoor Motors, plus Aureus if eligible. Use the correct categories (Used car dealer; Car detailing service), real hours, services with prices, weekly posts, Q&A seeded with real FAQs, and fresh photos.
- **Bing Places for Business:** claim and copy the GBP details (this feeds Copilot and ChatGPT).
- **Apple Business Connect:** claim it (this feeds Siri and Apple Maps).
- **Reviews:** ask every happy customer for a Google review with a short link or QR code, and reply to every review. Never buy, gate or write reviews; that breaks ACCC rules and Google policy.
- **Directories:** carsales dealer profile, Gumtree, Yellow Pages, True Local, Hotfrog, and the local Victoria Park business association. Keep the name, address and phone exactly as in the fact table, character for character.
- **Facebook / Instagram:** the same details, the website link, and posts answering the same FAQs. AI tools do read public social pages.
- **Earned mentions:** local Perth news, community pages and car forums or Reddit (r/perth, r/CarsAustralia). Help genuinely and disclose who you are. Don't spam.
- **Wikidata:** optional. Only if we meet its notability rules.

### B5. Measure AEO
There's no "rank" in AI answers, so measure these monthly:
| What | How |
|---|---|
| Are we mentioned? | Run a fixed set of 20 prompts (from B1) in ChatGPT, Perplexity, Gemini, Google AI Mode and Copilot. Log mentioned / cited / not mentioned in a sheet. Use a clean session with the location set to Perth. |
| Are we cited with a link? | Same test, and note which of our URLs (or third-party sites) get cited |
| AI referral traffic | GA4 "AI Assistants" channel (A7) |
| Leads from AI | Calls and forms from that channel, plus "How did you hear about us?" on the enquiry form with "ChatGPT / AI assistant" as an option |
| Search basics | Google Search Console and Bing Webmaster: impressions, clicks, indexed pages |

Optional tools: Ubersuggest AI Visibility, Semrush AI Toolkit or Ahrefs Brand Radar track brand mentions in AI answers. Check what we already pay for first.

### B6. Monthly AEO routine (about 2 hours)
1. Run the 20-prompt test and update the sheet.
2. Where a competitor is cited and we aren't, see which page or source the AI used, then build a better answer or get listed there.
3. Add 2–4 new real FAQs from that month's Messenger and phone enquiries.
4. Refresh one guide: facts, photos and the "Last updated" date.
5. Check that GBP hours, services and photos are current; reply to new reviews.
6. Check that sold cars are gone or marked sold everywhere (site, schema, carsales, Facebook).

### SEO specialist checklist
- [ ] Question list built (B1) and volumes verified
- [ ] FAQ hub + pre-order guide + rent-to-own + we-buy-cars + Aureus pages live, written answer-first
- [ ] Real author bylines and "Last updated" dates
- [ ] GBP, Bing Places and Apple Business Connect claimed and identical
- [ ] Review request process running
- [ ] Directory listings consistent with the fact table
- [ ] 20-prompt AEO test baseline recorded
- [ ] Monthly routine scheduled

---

## 2. What NOT to do
- Don't publish AI-written pages without a person checking the facts. Wrong prices or terms get repeated by AI tools and can breach Australian Consumer Law.
- Don't invent testimonials, results, review counts, "best in Perth" claims or awards.
- Don't add schema for things that aren't on the page, or fake `AggregateRating` markup.
- Don't block AI search bots "for safety". You disappear from AI answers.
- Don't mention delivery or transport. We don't offer it.
- Don't create dozens of thin "car dealer [suburb]" pages. Build one strong location page instead.

## 3. Open items to confirm with the owner
- [ ] Opening hours (Monsoor and Aureus)
- [ ] Aureus website address and whether it shares the Albany Highway address
- [ ] Current Aureus packages and prices
- [ ] Pre-order timelines and fees wording
- [ ] Rent-to-own terms wording, after a compliance check
- [ ] Social profile and GBP URLs for `sameAs`
- [ ] Is the new website replacing the dealer platform? If so, build A1–A7 into it from day one.
