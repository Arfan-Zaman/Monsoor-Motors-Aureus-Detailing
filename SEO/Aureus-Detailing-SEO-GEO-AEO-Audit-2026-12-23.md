# Aureus Detailing: SEO, GEO and AEO audit, and what blocks 50 leads a week

Site: https://www.aureusdetailing.com.au · Checked live on 23 Dec 2026 (crawl of home, services, packages, reviews, about, contact, blog, robots.txt, sitemap.xml; Google/AI-crawler access test; brand and local search check).
Not checked (no access): Google Search Console, GA4, Google Business Profile insights, PageSpeed (Google's free API was over quota today). Search volumes are not verified: they need a SEMrush/Ubersuggest check.

---

## The short answer

The site can't produce 50 leads a week as it stands, for three reasons, in order:

1. **Calls go nowhere.** Every call button and the business data dial `433 205 162`. It has no leading 0, so a phone can't connect it. It's also Monsor's personal number, not the shop line 0434 137 393.
2. **The reviews page is a legal risk and hurts trust.** It shows six "Verified" 5-star reviews from Brisbane, Sydney, the Gold Coast, Melbourne and the Sunshine Coast for a Perth-only service that has just launched. Under the ACCC rules on fake reviews this has to come down today.
3. **Almost nothing can find the site.** ChatGPT, Claude, Perplexity and Bing's crawler get a `403 Forbidden`. Google sees only a few pages. There's no proof of a Google Business Profile, and no directory listings (Yellow Pages, Hotfrog, True Local, Word of Mouth). For a local car detailer, the Google Maps pack is where most leads come from.

Fix 1 and 2 this week. Fix 3 over the next month. Even then, SEO alone takes months to reach 50 a week from a new domain, so Google Business Profile and paid ads have to carry the volume until then (see the lead maths below).

---

## 1. Lead blockers (conversion), fix first

| # | Problem found | Why it costs leads | Fix |
|---|---|---|---|
| L1 | `tel:433205162` on every page (header, hero, reviews, packages, contact). Schema `telephone: "433 205 162"`. | Tapping "Call Now" fails, so mobile callers are lost. | Change to `tel:+61434137393`, shown as **0434 137 393**, everywhere, and in schema. (If the owner wants a separate Aureus line, use that, but always with the 0 / +61.) |
| L2 | Reviews page: six "Verified" reviews, all from interstate cities, one praising the "Monsoor Motors mobile team". "5.0 Based on 6 Verified Perth Reviews". | Illegal risk (ACL s18/s29, ACCC fake review guidance). Visitors who notice will distrust the site. | Remove all six now. Replace them with real Google reviews once collected (embed or link to GBP). |
| L3 | "$10M insured" (About page). | It's a legal claim if it isn't backed by a certificate. | Keep only if a current public liability policy says so; otherwise remove. **Owner to confirm.** |
| L4 | Top banner: "$25 discount for first 100 customers also $50 cash vouchers for next car wash!" | Two offers at once, no end date, no terms. It reads as a gimmick. | Pick one offer, add an end date and a one-line term. |
| L5 | All hero and page images are Unsplash stock photos (5 on home, one per page, and the social/OG image). | Stock photos look generic and can't show real work. Google and AI favour real, original photos. | Swap in real Aureus before/after shots (Car wash reel stills, Customer Images). Real file names + alt text. |
| L6 | Schema name "Aureus Detailing by Monsor motors" (typo, lower case); address "530, Albany Hwy, Victoria Park, WA-6100". | Mismatched name/address (NAP) weakens local ranking. | Use exactly: **Aureus Detailing**, "by Monsoor Motors Pty Ltd", **530 Albany Highway, Victoria Park WA 6100**, on the site, GBP, Facebook and directories. |
| L7 | Email is shown as Cloudflare "[email protected]" (obfuscated), no `mailto:` link. | Some visitors can't email. | Show aureusdetailingperth@gmail.com as a plain mailto link. |
| L8 | No sticky call / book bar on mobile, no WhatsApp/SMS option seen. | Most local searches are on phones. | Sticky bottom bar on mobile: **Call** · **Book**. |

Good, keep it: instant pricing by vehicle type on Packages ($149 Express, $199 Premium, GST incl.); online booking; Mon–Sun 8:30–6:00 hours shown; "free within 20 km" mobile radius; GA4 + Microsoft Clarity installed (so we can measure once lead events are set up).

---

## 2. SEO (Google)

**What's working:** HTTPS, one canonical per page, `index, follow`, sitemap with 16 URLs, one H1 on inner pages, decent titles on Services/Contact/About/Blog, meta descriptions present, Open Graph tags.

**Problems**

| # | Issue | Fix |
|---|---|---|
| S1 | Firewall too strict. Plain browser requests got `406`. After about 20 page loads in a row, every page (including `http://` and the bare domain) returned `403`. Bingbot gets `403` every time. | In Cloudflare (or the host's WAF), allow verified bots (Googlebot, Bingbot) and loosen the rate limit. If Google gets 403s while it crawls, pages drop out. |
| S2 | Only 3 pages appear in a `site:` search (home, terms, one blog). /services, /packages, /workshop and /reviews didn't show. | Submit the sitemap in **Google Search Console** and request indexing for the main pages. Set up **Bing Webmaster Tools** too. |
| S3 | Home H1 is "STAY SHINY. WE COME TO YOU." with no service or place. | H1: **Mobile Car Detailing in Perth: We Come to You**. Keep the slogan as a sub-line. |
| S4 | Home title "Aureus Detailing by Monsoor Motors \| Mobile Car Detailing & Booking" has no city. Meta says "Australia's trusted…". | Title: **Mobile Car Detailing Perth \| Aureus Detailing, Victoria Park** (56 chars). Meta: *Mobile car detailing across Perth. We come to your home or office, or drop off at our Victoria Park workshop. From $149, book online. Call 0434 137 393.* |
| S5 | No suburb pages. The site only says "Perth". | Build 5–8 real suburb pages for the 20 km free zone: Victoria Park, South Perth, Como, Belmont, Cannington, Applecross, Perth CBD, Bentley. Each needs real local detail, not copy-paste. |
| S6 | No page per service. All of them sit on /services. | Separate pages: ceramic coating Perth, interior detailing / steam clean, paint correction, pre-sale detail, fleet/commercial. Each one gets a price, photos, an FAQ and a call to action. |
| S7 | Blog has 4 posts, generic topics. | Write posts that answer local buying questions (see AEO below). One a week, never a sudden spike. |
| S8 | `robots.txt` points to `https://aureusdetailing.com.au/sitemap.xml` (no www) while the site lives on www. | Point it at `https://www.aureusdetailing.com.au/sitemap.xml`. |
| S9 | No backlinks or listings found. | Free citations: Google Business Profile, Bing Places, Apple Business Connect, Yellow Pages, True Local, Hotfrog, StartLocal, Word of Mouth. Link from monsoormotors.com.au Services page to Aureus and back. |

---

## 3. GEO (getting into ChatGPT, Perplexity, Google AI Overviews, Claude)

| # | Issue | Fix |
|---|---|---|
| G1 | **AI crawlers are blocked.** GPTBot, OAI-SearchBot (ChatGPT search), ClaudeBot, PerplexityBot and Bingbot all get `403`. ChatGPT search uses Bing's index too, so it can't see the site either way. (Test used their user-agents from our machine. Check the Cloudflare **Security → Bots → "Block AI bots"** setting to confirm.) | Turn off "Block AI Scrapers and Crawlers" and allow OAI-SearchBot, PerplexityBot, ClaudeBot and Bingbot. If you want, keep GPTBot (training) blocked: it doesn't affect answers. |
| G2 | No `llms.txt` (404). | Add `/llms.txt`: what Aureus is, services + prices, area served, phone, booking link. It's cheap to add. |
| G3 | Schema is thin. `AutoWash` has only name/address/phone. No `geo`, `openingHoursSpecification`, `areaServed`, `priceRange` detail, `makesOffer`, or `parentOrganization` (Monsoor Motors Pty Ltd). | Full LocalBusiness/AutoWash JSON-LD on every page (draft below). Add `Service` + `Offer` schema on Packages with the real prices. |
| G4 | AI tools trust what others say about you: reviews, directories, Reddit, local news. Today there's nothing outside your own social accounts. | Real Google reviews (target 30+), directory listings with the same NAP, and a few mentions (local Facebook groups, a Victoria Park business listing). |
| G5 | Facts are inconsistent: three name spellings, two address formats, a broken phone. | One fact sheet, used everywhere (section 1, L6). AI tools skip businesses whose facts don't agree. |

Draft JSON-LD (fill in real geo coordinates; phone per the owner's choice):

```json
{
  "@context": "https://schema.org",
  "@type": "AutoWash",
  "name": "Aureus Detailing",
  "parentOrganization": {"@type": "Organization", "name": "Monsoor Motors Pty Ltd", "url": "https://monsoormotors.com.au"},
  "url": "https://www.aureusdetailing.com.au",
  "telephone": "+61434137393",
  "email": "aureusdetailingperth@gmail.com",
  "address": {"@type": "PostalAddress", "streetAddress": "530 Albany Highway", "addressLocality": "Victoria Park", "addressRegion": "WA", "postalCode": "6100", "addressCountry": "AU"},
  "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"], "opens": "08:30", "closes": "18:00"}],
  "areaServed": {"@type": "GeoCircle", "geoMidpoint": {"@type": "GeoCoordinates", "latitude": "TBC", "longitude": "TBC"}, "geoRadius": "20000"},
  "priceRange": "$149–$399",
  "image": "https://www.aureusdetailing.com.au/uploads/<real-photo>.jpg",
  "sameAs": ["https://www.facebook.com/aureusdetailing", "https://www.instagram.com/aureusdetailing.au/", "https://www.tiktok.com/@aureusdetailing.com.au", "https://www.youtube.com/channel/UClRDGBr6IgydlCkadbIwzPg"]
}
```
(`priceRange` upper figure: confirm the top package price before publishing.)

---

## 4. AEO (answer engines: featured snippets, "People also ask", voice, AI answers)

| # | Issue | Fix |
|---|---|---|
| A1 | No FAQ anywhere (/faq is a 404; no FAQ blocks on pages). | Add a 6–10 question FAQ on Home, Packages and every service page, each answer 40–60 words, starting with the answer. Mark up with `FAQPage`. |
| A2 | Pages don't answer the questions people ask. | Questions to answer (real facts only): How much does mobile car detailing cost in Perth? · How long does a full detail take? (1 h 30 / 2 h 30 shown on Packages) · Do you need water or power at my place? · Which suburbs do you cover for free? · Ceramic coating vs wax (blog exists, link it) · How often should I detail my car in Perth's summer? · Can you detail a car before I sell it? |
| A3 | Blog posts have no author or date, and no real photos. | Add author (a real person), date, real photos, and a short "quick answer" box at the top of each post. |

---

## 5. The 50-leads-a-week maths (rough guide, not a promise)

- 50 leads/week ≈ 215 a month.
- A good local service site turns about 5–10% of visitors into a call or booking. **This is a general industry rule of thumb, not measured for Aureus.** That means roughly **500–1,000 local visitors a week**.
- A new domain with 16 pages, no reviews and no listings won't get that from organic Google for several months.

So the plan has three channels:

| Channel | What it gives | When |
|---|---|---|
| **Google Business Profile** ("car detailing" category, real photos weekly, posts, reviews) | The Maps pack is the #1 source of local detailing calls | Weeks 1–8. It needs reviews to rank. |
| **Paid**: Google Search / Local Services Ads + Meta ads with the real offer | Immediate leads while SEO builds | Now (budget is the owner's decision) |
| **SEO + GEO + AEO** (this audit) | Free leads that keep growing | Months 2–6 |
| **Monsoor Motors cross-sell**: every car sold gets an Aureus offer | Warm leads from customers you already have | Now |

**Measure it, or we can't tell whether we're near 50:** in GA4, mark `tel:` clicks, booking-form submits and quote-form submits as key events. Also add a "How did you hear about us?" field on the booking form. Without this, the goal can't be tracked.

---

## 6. Action list in order

**This week (blockers)**
1. Fix the phone on every page and in schema: `tel:+61434137393` / 0434 137 393.
2. Delete the six fake interstate reviews. Show "Reviews coming soon. Book now and be one of our first." until real ones arrive.
3. Confirm or remove "$10M insured". Simplify the offer banner to one offer with an end date.
4. Cloudflare: allow Googlebot, Bingbot, OAI-SearchBot, PerplexityBot and ClaudeBot; ease the rate limit; fix the sitemap URL in robots.txt.
5. Google Search Console + Bing Webmaster Tools: verify, submit the sitemap, request indexing.
6. GA4 key events for calls, bookings and quotes.

**Next 2 weeks**
7. Google Business Profile for Aureus (or confirm it exists): category "Car detailing service", exact NAP, hours, service area, real photos, booking link. Ask every customer for a review with a short link.
8. New home title/H1/meta (S3, S4). Full schema (G3). llms.txt (G2). FAQ blocks (A1).
9. Swap stock photos for real Aureus work.
10. Directory listings with identical NAP (S9).

**Weeks 3–8**
11. Service pages: ceramic coating Perth, interior detailing Perth, paint correction Perth, pre-sale detail Perth.
12. Suburb pages for the free 20 km zone (one or two a week).
13. One answer-style blog post a week (A2).
14. Monthly check: indexed pages, GBP calls, leads per channel against the 50/week target.

---

## Facts that need the owner
- Which number is Aureus's public line: 0434 137 393 (shop) or a separate one? (Arfan's last change on the flyer was back to 0434 137 393.)
- Is the "$10M insured" claim backed by a current policy?
- Does an Aureus Google Business Profile exist, and who has manager access?
- Who controls the Cloudflare account and the site admin (the site is a Laravel build)?
- Top package price, for the schema price range.
