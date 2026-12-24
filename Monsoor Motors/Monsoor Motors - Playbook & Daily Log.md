# Monsoor Motors: Playbook & Daily Log

> Running record of everything we make for Monsoor Motors: business facts, brand rules, decisions, finished files and how they were made.
> **Add a new entry to the Daily Log at the bottom every day we work.** Newest entries go at the bottom.

---

## 1. Business facts (always use these, exactly as written)

| Item | Value |
|---|---|
| Business name | **Monsoor Motors** |
| Registered company | **Monsoor Motors Pty Ltd** |
| Dealer licence | **MV Dealership Licence MD32748** (spell it *Licence*, the Australian noun) |
| Official phone (shop) | **0434 137 393** |
| Email (official) | **info@monsoormotors.com.au** (older address: monsoormotors@gmail.com) |
| ABN | **31 695 324 193** (Monsoor Motors Pty Ltd) |
| Trading names | **Monsoor Motors** and **Aureus Detailing** (business name of the same Pty Ltd) |
| Director | **Mohammod A Monsor**, Sole Director and Owner |
| Website | **monsoormotors.com.au** |
| Address | **530 Albany Hwy, Victoria Park WA 6100** (Perth) |
| Tagline | *Built on trust. Driven by community!* |
| Services | **Import** (hand-picked at Japanese auctions) · **Buy** (quality used cars + **finance**) · **Sell** (fair offers on your car) |
| ❌ Not offered | **Car rental**. Don't mention it anywhere, ever |
| Positioning | **Your local Perth car dealer**: family-run, honest, fair drive-away prices |

**Watch out:** the old Facebook cover showed **0433 205 162** (Monsor's personal number). Use the official shop number **0434 137 393** everywhere unless told otherwise.

---

## 2. Brand rules (from `Brand Kit/06 Brand Guide/Monsoor-Brand-Guide.pdf`)

**Colours**
| Name | Hex | Use |
|---|---|---|
| Deep Navy | `#0F2747` | Primary, backgrounds, trust |
| Sunset Orange | `#FF5F15` | Accent only, keep rare (~10%) |
| Warm White | `#F7F5F2` | Backgrounds / text on navy |
| Slate Grey | `#5B6675` | Secondary text |
| Deep Orange | `#C2410C` | Orange text on light backgrounds |

**Font:** Montserrat only (`Brand Kit/00 Fonts/Montserrat-Variable.ttf`). Headline ExtraBold · Sub-heading Bold · Price/button SemiBold · Body Regular.

**Logo:** never redraw, stretch, recolour, rotate, or add glows/shadows/outlines. White logo on navy/dark; navy logo on light. Watermark files: `Brand Kit/01 Logo/Watermark/`.

**Photography:** real cars, daylight, honest. Never edit the car itself. **Blur customer number plates.** Ask before showing customer faces / posting customer photos.

**Voice:** honest, clear, local, warm. Never pushy. ✅ "Drive-away price, no surprises." ❌ "Best deal in Perth, guaranteed!!!"

---

## 3. Owner preferences & decisions (learned from feedback)

- **No AI label on Facebook.** Don't use AI-generated images or AI "enhance" tools on posts we want unlabelled. Our own edits (grading, plate blur, templates) add no AI tags. *Exception:* the showroom cover image (supplied by the owner) is AI-made; the owner accepted that for the **cover only**, not for car listings.
- **Cover photo style the owner liked:** showroom scene with two C-HRs + wall sign, **keep the showroom sign exactly as supplied**, cars **softened** (not over-sharpened), bottom navy fade, **IMPORT · BUY · SELL** with orange underline under each header, clear text-size hierarchy, Perth highlighted in orange.
- **Disliked:** plain/flat covers, cluttered small text, cars cut off at the edges, a single orange bar above one word, everything at the same font size.
- Wants **high resolution**, **all contact details**, **logo watermark top-left**, and **"local Perth dealer"** visible.
- Captions: the new brand "vibe" should come through **indirectly** (refresh, same trusted team), not as "we rebranded".
- Keep only the best-quality file in final folders (PNG over JPG).

---

## 4. Finished files (where everything is)

### Facebook profile picture (15 Dec 2026)
- `Brand Kit/02 Social Media/Profile Picture/Facebook-Profile-Billboard-2048.jpg` (and `.png`): roadside billboard with the FINAL 5 Dec artwork against bright sky, 2048×2048. Reads as Monsoor Motors at 170 px. Not uploaded yet.
- `.../Profile Picture/Facebook-Profile-Billboard-Dramatic-Sky-2048.jpg` (and `.png`): same picture with a deeper, more dramatic sky (owner asked, 15 Dec). **This is the one to upload.**
- `Mr Puncture/Backgrounds/Monsoor Billboard E - Final Artwork, Empty Ground 4K.png`: Billboard D with the final artwork. **Billboard C and D show the OLD banner (cars in circle, no licence line)**; use E instead.

### Facebook cover (FINAL)
- `Facebook/Cover Photos/Cover Photo 1.png`: 3280×1440, upload this
- `Facebook/Cover Photos/Cover Photo 1 - Description.txt`: chosen caption + Page setup (action button, contact fields, pinned post)
- `Facebook/Cover Photos/Source Images/`: original showroom image and C-HR auction photos

**Chosen caption (Cover Photo 1):**
> Built on trust. Driven by community. 🧡
>
> Perth, you've helped us grow, so we've given things a little refresh. Same faces, same fair deals, a few new things on the way.
>
> Whether you're importing from Japan, buying your next car or selling your current one, we're here. Finance available.

### Happy Customer posts (Instagram/Facebook feed, 1080×1350)
- `Ready Posts/Upload Ready/01–08 *.jpg`: colour-graded, subjects clear of text, **all plates blurred**, no AI tags
- `Ready Posts/Colour Graded Photos/`: same photos full size without template (website / Marketplace)
- Cars: Hyundai i30, Kia Rio ×2, Toyota Yaris, Mazda CX-5 ×2, BMW X1, Toyota Prado. **Car names were guessed from photos, so confirm before posting.** Pick one of each pair. Get customer permission.

### Weekly social media calendar (both brands)
- `Social Media Calendar/Weekly-Social-Calendar.html`: day-by-day count of static posts and videos (posting 4 days: Mon, Wed, Fri, Sat, all between 5 and 8:30 pm Perth; each business 2 videos + 4–6 statics a week: Monsoor 5 static, videos Wed/Sat; Aureus 4 static, videos Mon/Fri) only (owner asked to keep just the "what to post each day" table; the dated 4-week plan was removed, still in git history). Published (private) at https://claude.ai/artifact/MMmN4vcyPAr3dKavoG2JsT
- `Social Media Calendar/Weekly-Social-Calendar.pdf`: one-page A4 landscape PDF of the same table (printed with headless Chrome; Montserrat installed locally)

### Working / older versions
- `Ready Posts/Facebook Cover/`: earlier cover drafts (plain navy, studio, showroom versions) + `_safe-zone-check.jpg`

---

## 5. Reusable tools (`Tools/`)

Run with: `/opt/miniconda3/bin/python -I "Tools/<script>.py"`

| Script | What it does |
|---|---|
| `make_customer_posts.py` | Takes photos from `Customer Images/`, applies gentle colour grade, blurs listed number plates, lays them into the **Happy Customer** template so people/car stay above the text, saves to `Ready Posts/Upload Ready/` and `Colour Graded Photos/`. Edit the `POSTS` list (file, car name, subject top/bottom) and `PLATES` boxes for new photos. |
| `make_facebook_cover.py` | Builds the Facebook cover at 3280×1440 from `Source Images/Showroom-C-HR-source.webp`: softened cars, bottom fade, services, contacts, watermark, Perth badge, licence line. Outputs to `Ready Posts/Facebook Cover/`; copy the PNG to `Facebook/Cover Photos/` when final. |
| `showroom_cover_v2.py` | Helper used by the cover script (car softening + shared settings). Keep it next to the others. |
| `docx_to_pdf.sh` | Exports a Word document to PDF through Microsoft Word (keeps Montserrat and the exact layout). Usage: `Tools/docx_to_pdf.sh "path/file.docx"`; the PDF is saved next to it. |

Cutting a car out of its background: macOS built-in subject detection (Vision) via a small Swift tool. Ask Claude to set it up again if needed.

---

- `Tools/publish_aureus_public.sh`: publishes a clean public copy of the Aureus Detailing folder to github.com/Arfan-Zaman/Aureus-Detailing (fresh single commit, private items left out).

- `Tools/car_sale_cards.py`: Branded sale cards (1080×1350 at 2x) in the owner's demo layout: logo panel, model title, price flag, feature strip, model strip, footer. Reads `cards.json` in the car folder, renders with headless Chrome. Run: `/opt/miniconda3/bin/python -I Tools/car_sale_cards.py "Cars/<car folder>"`
| `Tools/car_sale_card_video.py` | Animated hero sale card (8 s, 1080×1350, silent MP4): title, stripes and price come out from behind the car. Needs a background-removed cut-out of the hero photo named in `cards.json` (`cutout`). Renders frame by frame with headless Chrome, about 10 minutes |
| `Tools/car_sale_carousel_video.py` | Animated carousel (about 25 s, 1080×1350, silent MP4): opens on the animated hero card, then the other cards slide in from the right with varied hold times. Run after the cards and the animated card: `python -I Tools/car_sale_carousel_video.py "Cars/<car folder>"`. ffmpeg only, no credits. |
| `Tools/car_sale_card_video_v2.py` | Animated hero card, design 2 (10 Dec 2026): same card layout, with an orange and a navy ribbon of bold facts running behind the car for the whole 8 s, big facts that punch in before the title, and a price that counts up. Needs `ribbon`, `ribbon2` and `punch` in `cards.json`. `car_sale_cards.py` also takes an optional `"info": "small line|BIG LINE"` per detail card for a bold fact chip. |
| `Tools/car_sale_soundtrack.py` | Adds an original royalty-free soundtrack to a car carousel reel: 137 BPM slap house synthesised from scratch (no samples, no Content ID claims), timed to the slides, -14 LUFS. Run after the carousel: `python -I Tools/car_sale_soundtrack.py "Cars/<car folder>"`. Writes "<year> <make> <model> <rego> - Reel with music.mp4". |
| `Tools/sky_drama.py` | Deepens the sky in a billboard photo (polariser gradient + cloud clarity) without touching the billboard; give the face corners and horizon line. |
| `Tools/billboard_artwork_swap.py` | Puts flat billboard artwork onto a billboard photo by its four corners, keeping the photo's light falloff and grain; brand colours unchanged. Used for the 15 Dec profile picture. |
| `Tools/cutout_vision.swift` | Free car cut-out for the hero card (no credits): `swift Tools/cutout_vision.swift IN.jpg OUT.png` uses Apple Vision's subject mask. Clean edges on studio frames. |
| `Tools/car_sale_cards_v9.py` | "Coral Atelier" sale cards (current look, 24 Dec 2026): coral name behind the car, frosted soft-navy price panel, coral phone button, hairline specs. `python Tools/car_sale_cards_v9.py "Cars/<car>" [out folder]`, same cards.json as v8. |
| `Tools/car_sale_reel_v9.py` | Matching animated reel with CC0 music + sfx (`Cars/<car>/Music/sfx/`), makes 4:5 and 9:16: `python Tools/car_sale_reel_v9.py "Cars/<car>" <music.mp3> [out folder]`. CC0 tracks: `Brand Kit/03 Video/Music/`. |
| `Tools/car_sale_cards_v3.py` | Sale cards design v3 "bold block": giant model name tucked behind the car (uses the hero cut-out), stamped orange price block, number tiles (`car["stats"]` in cards.json), caption bar and card counter on slides. Same cards.json as v1. |
| `Tools/car_sale_reel_v3.py` | Animation for v3 cards: shutters open, letters drop behind the car, price stamps and counts up, tiles flip; then cards push up with a slow drift. Optional second argument is a music file (trimmed, faded, levelled to -14 LUFS). `preview 1.2 3.0` writes stills. Do not run it with a `pkill -f headless` watchdog in the same shell line (it kills the shell). |
| `Tools/car_sale_reel_v4.py` | Animation v4 "drop" for v3 cards: the car falls into the empty studio, squashes, kicks up dust and an orange floor ring, then the model name falls in behind it; slides use mixed transitions. Needs an empty-room plate (`"plate"` on the hero card in cards.json). Car options `name_style` and `name_cap` set the big name colour and size. `car_sale_reel_v4.py "Cars/<folder>" [music]`, or `preview 0.9 1.3` for check frames. |
| `Tools/car_sale_cards_v5.py`, `Tools/car_sale_reel_v5.py` | Card design v5 "Speed" (owner's pick, 11 Dec 2026) and its reel: leaning outlined model name with an echo trail behind the car, diagonal racing stripes, slanted navy base, italic slanted price and chips; the reel keeps the car drop and dust, then stripes, name, price and chips race in. Same cards.json as v3 (hero needs `cutout` and `plate`). `car_sale_cards_v5.py "Cars/<folder>"` then `car_sale_reel_v5.py "Cars/<folder>" [music]`. Each slide takes a `"story": "line one\|line two"` in cards.json; the reel animates every photo (story bar, story lines, headline, price) and ends on an animated "Call us" card (phone, email, address). `storypreview <clip> <times>` gives check frames; `--reuse-hero` keeps the hero clip. |
| `Tools/car_smarts.py` | Car Smarts education series builder. `reel <episode folder>` renders an animated 9:16 explainer (header, progress bars, headline, drawn art card, captions, Call us end card) timed to one narration clip per scene in `audio/01.wav…`; `still <folder> <secs…>` makes preview frames; `cards <folder>` renders a 1080×1350 carousel. Each episode is an `episode.py` (META + SCENES or CARDS); shared drawings in `Education Series/art.py`. |

## 6. Platform guidelines we follow

**Facebook cover (2026)**
- Upload **1640×720** (or 3280×1440 for 2×). Desktop shows ~1640×624 (top/bottom trimmed); phones show the middle **1280** px width.
- Keep text in the centre safe zone; **keep the bottom-left clear** (profile picture).
- Short, large text; desktop shows the cover at about half size.
- **No video covers** for business Pages (removed in 2021). Interactivity = cover description + action button ("Call now") + Page contact fields + pinned post.
- Cover changes **can't be scheduled**: change it manually at the right time, or schedule an announcement post in Meta Business Suite.

**Best time to post (Sprout Social 2026, local Perth time)**
- **Tue & Wed 12–8 pm** (best) · Mon 12–1 pm · Thu 12–2 pm & ~8 pm · avoid weekends/early mornings.
- **Owner's rule (24 Nov 2026): post between 5 pm and 8:30 pm Perth time** (= 7:30–11 pm on an Adelaide-time clock). Posting days: Mon, Wed, Fri, Sat. Keep posts at least 30 minutes apart across both brands.
- Check *Meta Business Suite → Insights → Audience* for our own followers' active times.

**Google Business Profile:** use natural photos (`Colour Graded Photos`) in Photos; branded templates only in Posts/Updates (they show closer to 4:3, so check the crop).

**AI labels:** Meta labels images carrying AI metadata (C2PA/IPTC) or AI watermarks. Our edited files carry no metadata at all.

---

## 7. Other useful notes

- **Content creator (Perth, ~5 hrs/week):** freelancer rates roughly $35–50/hr (student), $60–90/hr (mid), $100–150+/hr (pro). Per-reel pricing ~$100–300 shoot+edit. Agree whether hours include editing; make sure we own the footage.
- **Photoshop:** no free version. Free alternatives: Photopea (browser), Affinity (`brew install --cask affinity`, installed), GIMP.
- **To-dos / open items**
  - [ ] Upload Cover Photo 1 (Tue/Wed 6–7 pm Perth) and paste the caption
  - [ ] Set Page action button to **Call now**; fill all Page contact fields
  - [ ] Confirm car models on the 8 Happy Customer posts + get customer permissions
  - [ ] Update letterhead, invoice template and email signature to info@monsoormotors.com.au + ABN 31 695 324 193 so all documents match
  - [ ] Long term: shoot a real daylight photo of the Albany Hwy lot to use in a future cover

---

## 8. Daily Log

### 2026-11-11 (Wed)
- Reviewed the Brand Kit, brand guide and customer photos.
- Made **8 Happy Customer posts** from WhatsApp customer photos → colour-graded, re-laid out so subjects aren't covered, **all number plates blurred** (incl. background cars). Confirmed no AI metadata.
- Facebook cover iterations: plain navy → studio composite (real auction photos) → owner's showroom image. **Final = Cover Photo 1** (showroom, softened cars, IMPORT/BUY/SELL with underlines, *Quality cars & finance*, full contacts, Perth badge, licence MD32748 + Pty Ltd, watermark, balanced type, stronger bottom fade).
- Researched Facebook cover guidelines, posting times, AI labels.
- Removed "Car Rental" (service discontinued); added **finance**.
- Chose caption ("Built on trust. Driven by community. 🧡 …") and saved it with the cover.
- Installed Affinity (Homebrew) as a free Photoshop alternative.

### 2026-11-16 (Mon)
- What we made / changed: Appointment letter for the CEO – AI, Digital Marketing & Business Development role (Monsoor Motors Pty Ltd, for Monsoor Motors and Aureus Detailing). Australian contractor terms: authority limits, super, GST, company-paid tool expenses, notices, e-signing, IP, WA law. Justified text, logo watermark (12 cm, 7% opacity, centred), page numbers. Plus a sources and references document.
- Files: `HR/Appointment Letters/` (private, local only, not in git). Template: `Brand Kit/05 Documents/Monsoor-Appointment-Letter-Template.docx`.
- Decisions / feedback: official email info@monsoormotors.com.au; Victoria Park postcode is 6100 (not 6154); Aureus Detailing is a business name of the Pty Ltd; owner prefers justified paragraphs.
- Set up the private GitHub repo `Arfan-Zaman/Monsoor-Motors-Aureus-Detailing` as memory and history. Not uploaded: HR, videos, audio stems, files over 100 MB, third-party tool repos. Added `CLAUDE.md` (auto-loaded project memory), the `save-progress` skill and `Tools/docx_to_pdf.sh`.
- To-do next: Director to check super (12% likely payable, Payday Super) with an accountant; verify both ABNs on ABN Lookup; sign the letter; update the letterhead and invoice template with the new email and ABN.

### 17 Nov 2026 (Aureus launch reel 1)
- What we made / changed: Launch reel 1, "We come to you. Gold detail, $199" (22 s, 9:16, 1080×1920): van arrives, the master detailer speaks to camera, polish, interior, wheels, end card with the launch offer. 38 Higgsfield credits (cap 45).
- Files: `Aureus Detailing/08 Social Media/Launch Reels/reel-1/` → `Aureus-Reel-1-Gold-Mobile-Detail.mp4` (voice + soft whooshes, leave room for music) and `…-CLEAN.mp4` (voice only, for ads); `make_reel.py` rebuilds both from `stills/` and `speaking-raw.mp4` at no cost. Videos stay local (not in git). Plan: `Launch Reels/REEL-1-PLAN.md`. Jobs: generation log.
- Decisions / feedback: mobile detailing, hyper-realistic, consistent logo; trending music is added in the app when posting (about 10–15% volume), never baked in. Captions are burned in for viewers watching muted.
- To-do next: owner to watch with sound on and approve voice and lip-sync; confirm the trainer is fine with an AI voice; turn on the "AI-generated" label when posting; then plan reel 2 (brand launch).

### 17 Nov 2026 (Aureus cinematic ad, public repo, tunnel)
- What we made / changed: Cinematic ad "The shine comes to you" (31.8 s, 9:16): swirl-mark hook → van arrives → the detailer speaks → polish, steam, wheels with animated explanations → flawless-paint close-up → wide reveal → offer. He narrates the whole ad in his own (AI) voice; original music; glass-style graphics in brand colours; cover image. 126.7 Higgsfield credits.
- Files: `Aureus Detailing/08 Social Media/Launch Reels/ad/` → `Aureus-Cinematic-Ad.mp4`, `Aureus-Cinematic-Ad-NO-MUSIC.mp4` (for adding a trending track in the app), `Aureus-Ad-Cover.png`, `make_ad.py` (rebuilds everything free), `fetch.py` (downloads Higgsfield jobs). Plan: `Launch Reels/CINEMATIC-AD-PLAN.md`.
- Public GitHub copy of the Aureus folder only: github.com/Arfan-Zaman/Aureus-Detailing (made by `Tools/publish_aureus_public.sh`; leaves out the trainer's real photos, third-party references and account set-up notes). The main repo stays private.
- Temporary website link: Cloudflare quick tunnel (`cloudflared tunnel --url http://localhost:4173`); the address changes each time and only works while the Mac is awake.
- Decisions / feedback: owner wants Hollywood-style direction, the detailer talking about the solution, a dramatic finished-paint close-up, and transparent brand-colour graphics.
- To-do next: owner to watch with sound on and approve voice; AI label when posting; Higgsfield Ads Studio "micro drama" film is a separate job needing its own budget.

### 17 Nov 2026 (Aureus ad v3: one take)
- What we made / changed: Ad v3 as one continuous take: snow foam → rinse → machine polish → hand wax → steam → wheels → sealed paint → bell → he speaks. Raw footage, ASMR sound first, his own voice, a few glass labels. Two cuts: 30 s for paid ads, 36 s full cut for organic.
- Files: `Aureus Detailing/08 Social Media/Launch Reels/ad/` → `Aureus-Ad-v3-30s.mp4`, `Aureus-Ad-v3-36s.mp4` (+ `-NO-MUSIC`), `make_ad_v3.py`. All Higgsfield jobs filed in four folders of the Higgsfield "Aureus Detailing" project; brief saved in its description.
- Decisions / feedback: owner prefers raw shots to edits; no grade or effects; music must not cover the ASMR; narrator must match his on-camera voice; text minimal, glassy, weather-matched colours; don't spend credits on what can be done free; shots must connect last frame to first frame.
- To-do next: owner listens and approves; decide whether the last (midday) speaking shot needs a golden-hour retake (about 36 credits); owner runs /send-to-project to start the Claude project; reel 2.

### 17 Nov 2026 (Aureus ad v4: clean cuts)
- What we made / changed: owner did not like the connected one-take shots (v3). Ad v4 goes back to separate shots with clean cuts: swirl close-up → van → he speaks (offer) → foam → rinse → polish → hand wax → steam → vents → wheels → wheel rinse → sealed paint → bell → offer. Raw footage, real sound, his own voice, light glass labels. 0 credits.
- Files: `Aureus Detailing/08 Social Media/Launch Reels/ad/Aureus-Ad-v4.mp4`, `Aureus-Ad-v4-NO-MUSIC.mp4`, `make_ad_v4.py`.
- To-do next: owner listens and approves; Higgsfield Ads Studio only if he wants a different concept.

### 17 Nov 2026 (Aureus ad v5: he narrates throughout)
- What we made / changed: Ad v5, 36.7 s. He speaks the whole way in one voice with a rewritten script; separate real-looking shots joined by short dissolves; muted glass visuals (damage reticle, service rail, paint layers, 2 h 30 clock, price, offer card); logo bottom centre; full sound mix mastered to about -14 LUFS.
- Script: "Your car looks fine... until the sun hits it." / on camera: "We come to you. Gold detail, 199. Done properly, or it's not done." / "First, snow foam. It lifts the dirt before I touch the paint." / "Then a machine polish. And wax, sealed in by hand." / "Inside, steam cleans the leather. Every vent gets brushed." / "Wheels, scrubbed by hand. Every spoke." / "Two and a half hours later... that's your car." / "Aureus Detailing. Twenty years of experience. Book online, today."
- Files: `Aureus Detailing/08 Social Media/Launch Reels/ad/Aureus-Ad-v5.mp4`, `Aureus-Ad-v5-NO-MUSIC.mp4`, `make_ad_v5.py`.
- To-do next: owner listens and approves the voice; if he wants a different voice, pick one from Higgsfield's presets by ear (they have no accent labels) and re-voice the on-camera line with voice change.

### 17 Nov 2026 (Aureus ad v6: connected shots removed)
- What we made / changed: owner asked to undo the first-frame/last-frame joins. Ad v6 is ad v5 with every part back on its original standalone shot: no connected footage at all (so the snow foam and rinse part is dropped, as it only existed as connected footage). Ends on the bell, then him wiping the bonnet and smiling. 32.6 s, he narrates throughout. 0 credits.
- Files: `Aureus Detailing/08 Social Media/Launch Reels/ad/Aureus-Ad-v6.mp4`, `Aureus-Ad-v6-NO-MUSIC.mp4`, `make_ad_v6.py`. The connected shots stay on disk (`clips/links/`) and in the Higgsfield folder now named "Connected shots (not used)".
- To-do next: owner listens and approves. If he wants foam and rinse back, they need two standalone 3 s shots from the existing foam and rinse stills (about 20 credits, on his say-so).

### 19 Nov 2026 (SEO agent + daily autonomous SEO started)
- What we made / changed: one-prompt SEO agent skill created and pushed to GitHub (`.claude/skills/monsoor-aureus-seo-agent/SKILL.md`, commits 5177b7d and 5dfe425); daily autonomous SEO job started in Muse, no-approval professional mode, growth tracking from 19 Nov 2026, target 100% more calls (goal, not a promise). Blog draft "Japanese import cars Perth" written (title/meta/H1, SEMrush not verified) — drafted only, not live, awaiting owner approval. Fix-first live checks: robots.txt MISSING (404); /test page live and blank; Contact page phone 0434 137 393 and licence MD32748 correct, "Rent-To-Own" still in site-wide nav and home heading, footer abbreviates address to "530 Albany Hwy"; no wrong numbers found. Duplicates confirmed: /stock (20 cars) vs /stock-list (19 cars) show different prices for 3 cars (Mazda3 $13,500 vs $12,950; RAV4 $13,990 vs $13,450; Yaris Ascent $14,399 vs $13,950); /Victoria-park repeats the stock list; /victoria-park is a near-blank live page; sitemap still lists /test and misses the 2021 X-Trail while listing a Corolla Fielder not on the stock list. Contact page meta description still not verified. Virtual Yard support request prepared with all 7 fixes (files/2026-11-19-virtual-yard-support-request.md) — NOT sent yet, owner sends via Virtual Yard Support Ticket. Nothing on the live site changed. Owner reported baseline late 19 Nov: 4 calls + 6 website enquiries per day (10 leads/day), so the doubling target is 8 calls/day.
- Files: `.claude/skills/monsoor-aureus-seo-agent/SKILL.md`, `assets/SEO-LOG.md`, `assets/GROWTH-TRACKER.md`, `assets/CONVERSATION-LOG.md`; workspace `files/2026-11-19-japanese-import-cars-perth-blog-draft.md`, `files/2026-11-19-virtual-yard-support-request.md`.
- Decisions / feedback: owner approved no-approval mode 19 Nov — agent does the work, pushes to GitHub, logs and reports; only stops if a critical fact is missing or a step would spend money, create an account, or change a legal claim. Growth tracking can now measure against the baseline (4 calls, 6 enquiries/day) from 20 Nov. Facebook still not connected; no GA4/Search Console data.
- To-do next: owner sends the Virtual Yard support request; owner to confirm correct prices for the Mazda3, RAV4 and Yaris Ascent and whether the Golf at $2,500 stays listed; next content item is `sell my car Perth` (service page) on 20 Nov; owner to report each day's call/enquiry count for the growth tracker.

### 20 Nov 2026 (Fri)
- What we made / changed: "sell my car Perth" service page finalised and pushed to the repo (SEO/content/2026-11-20-sell-my-car-perth.md) — title 55 chars, meta 144 chars, H1 "Sell My Car in Perth", written to replace the existing Sell Your Car page. Payment timing/method, what cars are bought, Notice of Disposal handling, trade-ins and valuation turnaround are marked OWNER TO CONFIRM and must not go live guessed. Yesterday's blog draft "Japanese import cars Perth" also pushed to the repo (SEO/content/2026-11-19-japanese-import-cars-perth.md) — it was local-only until today. Live re-check (16:51 ACDT): /stock and /stock-list prices now agree on all shared cars (Mazda3 $12,950, RAV4 $13,450, Yaris Ascent $13,950), but the pages still differ by one car each — 2019 Suzuki Swift GL Navigator ($11,999, Under Offer) only on /stock, 2018 Mitsubishi Outlander ES 7 Seat ($18,950) only on /stock-list. The 2021 Nissan X-Trail ST-L is now on neither page; the 2015 Corolla Fielder Hybrid is now on both, matching the sitemap. Mazda3 is no longer flagged Under Offer on either page. Home page: "Apply for Finance & Rent-to-Own" heading and "530 Albany Hwy" footer still live; phone 0434 137 393 correct. Virtual Yard ticket updated with these findings — still NOT sent. Facebook Page check blocked: personal account is connected, but reading the Page needs the owner to approve professional consent in Facebook.
- Files: `SEO/content/2026-11-20-sell-my-car-perth.md`, `SEO/content/2026-11-19-japanese-import-cars-perth.md`, `.claude/skills/monsoor-aureus-seo-agent/assets/SEO-LOG.md`, `.claude/skills/monsoor-aureus-seo-agent/assets/GROWTH-TRACKER.md` (20 Nov row added; repo copy now carries the baseline 4 calls + 6 enquiries/day, which was local-only until today); workspace `files/2026-11-20-sell-my-car-perth-service-page-draft.md`, `files/2026-11-19-virtual-yard-support-request.md`.
- Decisions / feedback: growth still not measured — no calls/enquiries reported for 19 or 20 Nov. Next content item is `car detailing Victoria Park` (Aureus service page) on 21 Nov.
- To-do next: owner sends the Virtual Yard support request; owner approves professional consent for the Facebook Page; owner confirms Mazda3 availability and the sell-my-car page answers (payment, buying policy, Notice of Disposal, trade-ins); owner reports each day's call/enquiry count.

### 24 Nov 2026 (Tue)
- What we made / changed: weekly social media calendar for Monsoor Motors and Aureus Detailing (rhythm + 4 dated weeks to 27 Dec, Christmas week lighter, nothing on Christmas Day).
- Files: `Social Media Calendar/Weekly-Social-Calendar.html`
- Decisions / feedback: owner wants the calendar as statics + videos per day: 2 videos and 4–6 static posts per week for each business; big posts Tue/Wed evenings; Monsoor feed stays real photos only (no AI label).
- To-do next: owner confirms C-HR and Golf stock/prices, finance wording, drive-away inclusions, holiday hours, customer permissions; then schedule week 1 in Meta Business Suite.

<!-- Next entry template:
### YYYY-MM-DD (Day)
- What we made / changed:
- Files:
- Decisions / feedback:
- To-do next:
-->

### 9 Dec 2026
- Toyota HiAce Commuter (white, wheelchair lift, WA 1JEL·733): 21 yard photos filed in `Cars/Toyota HiAce Commuter 1JEL733/Original/`. Grey-studio versions made in Higgsfield (20 credits): 4 interior frames kept, exterior first drafts set aside, new hero made with studio framing.
- Decisions / feedback: owner wants sale shots to look like a real car shoot in the grey concrete studio, and the framing settled before generating (level camera about 1.2 m, 50mm, wall-floor line visible, van about 70% of the width). Hero first for approval.
- To-do next: owner's OK on the hero, then the other four exteriors; price, year, rego and seats for the branded post.
- Later the same day: owner approved the hero framing; the other four exteriors were re-made to match (28 credits in total). Final 9 frames in `Cars/Toyota HiAce Commuter 1JEL733/Generated/`. Still to do: branded sale post once price, year, rego and seats are known.
- Sale cards: owner sent a demo card (red and black) and asked for the same concept in our colours on all nine photos. Built with the new `Tools/car_sale_cards.py` (navy, orange accent, Montserrat); details from his demo: 2014, $34,980, 12 seater, air con front and rear, Bluetooth, reverse camera, cruise control; wheelchair lift added from the photos. Output in `Cars/Toyota HiAce Commuter 1JEL733/Final - Ready to Post/`. To confirm with owner: seat count, cruise control, and whether the price is drive-away.
- Price corrected by owner to $36,990 (demo card said $34,980); all nine cards re-rendered.
- Owner pasted the real listing text: KDH223R, 3.0L turbo diesel, auto, wheelchair access for up to 2 wheelchairs, movable seats, air con, 6-month warranty. Cards re-made with these features (the demo's 12 seater, Bluetooth, reverse camera and cruise control removed as not in the listing). Caption saved as `Post Caption.md`. Animated hero card made (`01_hero_animated.mp4`) after owner asked for text and animation coming from behind the car; cut-out by Higgsfield background remover (job 1e325982). Open: price ($34,990 in the listing, $36,990 in his message; cards show $36,990) and ramp or lift wording.
- HiAce price settled by owner at $34,990 (matches the listing); cards, caption and animated hero card re-made. Ramp or lift wording in the caption still open.
- Owner asked to save everything in the Monsoor Motors cars folder: full HiAce set (photos, studio frames, cards, animated card, caption, prompts) copied to `Monsoor Motors/Cars/Toyota HiAce Commuter 1JEL733/` in the main folder, with `car_sale_cards.py` and `car_sale_card_video.py` in `Monsoor Motors/Tools/`. Cut-out filed in the Higgsfield Cars folder.
- Animated HiAce card ($34,990) confirmed in `Monsoor Motors/Cars/Toyota HiAce Commuter 1JEL733/Final - Ready to Post/01_hero_animated.mp4`; copy uploaded to Higgsfield Cars folder (media 500fe1d1).
- SEO caption written for the HiAce (Facebook/Instagram, listing title, Google Business Profile post, alt text): `Post Caption - SEO.md` in the car folder (both copies).
- MG ZS 1IQA753 (white, 54,421 km): owner sent 28 yard photos and asked for the same as the HiAce, exact-looking car. Nine studio frames made (5 exteriors, dashboard, front seats, rear seats, boot) and saved in `Cars/MG ZS 1IQA753/Generated/`; hero cut-out ready for the animated card. Cards wait on year, price and listing features from the owner.
- MG ZS Vibe 1IQA753: owner sent the website listing (stock 114: 2025 MG ZS Vibe MY25, $18,450 exc. gov. charges, 54,421 km, 1.5L petrol auto, one owner, rego to 28/02/2027). Nine branded cards, animated hero card (MP4 + GIF) and `Post Caption.md` / `Post Caption - SEO.md` made with `Tools/car_sale_cards.py` and `Tools/car_sale_card_video.py`; saved in `Cars/MG ZS 1IQA753/` and the main `Monsoor Motors/Cars/` folder. Owner confirmed manufacturer warranty; line is in both captions (website sentence is missing the word "warranty"). Listing page can be read with curl (server-rendered).

- MG ZS Vibe animated carousel: `10_carousel_animated.mp4` (25 s, hero animation then eight cards sliding left, ffmpeg xfade, silent) saved in `Monsoor Motors/Cars/MG ZS 1IQA753/Final - Ready to Post/`; Higgsfield Cars folder upload 783cbd73.
- Mitsubishi Outlander LS 1IKS086 (grey, stock 113): owner sent 15 yard photos and the website listing ($8,730 exc. gov. charges, 256,085 km, 2.0L petrol auto, 5 seats, rego to 08/01/2027). Full set made: nine studio frames (19 credits with the cut-out), nine cards, animated hero card, 25 s carousel, `Post Caption.md` and `Post Caption - SEO.md`. Saved in `Cars/Mitsubishi Outlander 1IKS086/` and the main `Monsoor Motors/Cars/` folder; videos in the Higgsfield Cars folder (uploads e52f00bb, f87cf93f). No rear three-quarter photo was supplied, so the passenger side is used instead. Card title now shrinks for long model names. New tool: `Tools/car_sale_carousel_video.py`. If Chrome hangs on a card render, `pkill -f headless` lets the script move on; rerun after.
- Owner asked to mention rego: "Rego to 08/01/2027" (Outlander) and "Rego to 28/02/2027" (MG ZS) added to the hero card spec line and to all four captions; animated cards and carousels re-rendered and saved in the main cars folder. Number plates stay off the studio frames. New Higgsfield uploads (Outlander hero, carousel, MG hero, carousel): e3c9affb bfe6881e a0d112dd 806456fa; the earlier video uploads there are the versions without the rego line.
- 10 Dec 2026, Mitsubishi Outlander ES 7 Seat 1JCL153 (grey, stock 111): a second, different Outlander (checked against 1IKS086 first). Facts from the website listing: $18,950 exc. gov. charges, 102,037 km, 2.4L petrol auto, 7 seats, rego to 17/12/2026. Seven studio frames (no rear-seat photo was supplied, so none invented), seven cards with a new bold fact chip, new ribbon animation (`car_sale_card_video_v2.py`), carousel and two captions in `Cars/Mitsubishi Outlander 1JCL153/`. Owner asked for the same layout with a better animation: running orange ribbon behind the car and bold info. 14 credits.
- Outlander 1JCL153: owner had the rego line removed (expires 17/12/2026); card, videos and captions updated. Higgsfield uploads 3aa998c5 da5d6f2b.
- Outlander 1JCL153 reel with music: `2018 Mitsubishi Outlander ES 1JCL153 - Reel with music.mp4` (21 s, original synthesised track via new `Tools/car_sale_soundtrack.py`), saved in the car folder; Higgsfield upload 3701092e.

- Toyota Yaris Ascent 1JBL761 (stock 94, $13,950): full sale set in `Cars/Toyota Yaris 1JBL761/`, made with all real flaws kept on the owner's instruction (bonnet dent, front-left scuffs, faded pillars, scuffed wheel covers). 6 studio frames (12 credits) + real odometer photo, cards, ribbon animation, carousel, reel with music, captions that name the flaws.
- Yaris 1JBL761 scheduled on the Facebook Page: reel Thu 10 Dec 6:00 pm, seven-card photo post 7:30 pm (Adelaide time), SEO caption on both.
- Outlander ES 1JCL153 scheduled on the Facebook Page: reel Fri 11 Dec 4:30 pm, seven-card photo post 6:00 pm (Adelaide time), SEO caption with Book Now listing link. Car post captions now follow: headline, Book Now link, details, contact, hashtags.
- Toyota Kluger 1DDP822 (2009 Altitude, grey, 328,243 km, $5,459): full sale set in `Cars/Toyota Kluger 1DDP822/`. Owner rejected the first frames (more flaws than the real car, looked artificial); redone to true condition. New card and animation design v3 made at the owner's request (bolder). Reel music: CC0 track "Tropicorp Advertisement" by code_box (Freesound), licence note in the car's `Music/` folder. Rule: show real flaws at real size only, never add wear.
- Kluger 1DDP822 scheduled on Facebook for Sat 12 Dec 2026 (Adelaide time): reel 4:00 pm, photo post 5:30 pm. Volvo S60 T5 R-Design 1IZS323 (2019, blue, 108,572 km, $19,999, WOVR inspected and cleared): full sale set in `Cars/Volvo S60 1IZS323/` from the listing photos, nothing changed on the car; owner asked for a drop-in animation with dust and a white name (now `car_sale_reel_v4.py`). CC0 music "Circuit Synthwave Alt" (Freesound 460358).
- 11 Dec 2026: owner wanted a more modern, bold, eye-catching card design. Rejected Glass, Editorial and Bento (liked only the outlined model name behind the car); chose "Speed" from the second round. Volvo S60 set rebuilt in it (`car_sale_cards_v5.py`, `car_sale_reel_v5.py`). Mock-ups kept in `Cars/Volvo S60 1IZS323/Design options/`.
- 11 Dec 2026: owner wants every reel to end on a bold "Call us" card (phone, email, address popping up) and every photo to carry animated story text. Built into v5; Volvo reel re-rendered (29 s).
- Volvo S60 1IZS323 reel scheduled on Facebook for Mon 14 Dec 2026, 8:00 pm Adelaide time. Photo post not scheduled yet.
- Happy Customer posts: Prado, i30 and Kia Rio were posted 15 Nov. Scheduled Toyota Yaris for Sun 13 Dec 7:00 pm and Mazda CX-5 for Wed 16 Dec 3:00 pm (Adelaide time). BMW X1 scheduled for Fri 18 Dec 7:00 pm. All 8 are now posted or scheduled.
- 11 Dec 2026: Car Smarts education week built with the new `Tools/car_smarts.py` and scheduled on Facebook (Adelaide time): E02 PPSR reel Tue 15 Dec 7:00 pm, E03 auction grades carousel (six cards) Thu 17 Dec 7:00 pm, E04 "Before you sign in WA" reel Sat 19 Dec 5:30 pm. Facts from ppsr.gov.au/carcheck and consumerprotection.wa.gov.au (checked 11 Dec). Narration: preset voice 30fc8796, every line transcribed to check the wording. 8.70 credits.
- 11 Dec 2026: first animated short film, "The Coin Tray" (60 s, wordless, one family car across 20 years, coins in the tray pay for the next family's first trip home; Monsoor banner as end card only). Method: Blender blockout per shot (`blockout.py`) → upload as layout reference → GPT Image 2.6 painted frame (1.75 credits) → Seedance 2.0 Mini 720p animation with native audio (1 credit per second) → local cut with `make_film.py` and an original score from `make_music.py`. Total 81.75 credits. Files in `Short Films/01 The Coin Tray/`. Owner direction: real short film, not a dealership ad; story first. Earlier car-buying story "68,000" kept as a draft in `Education Series/S01 The Bargain/`.
- 11 Dec 2026 (later): "The Coin Tray" v2. Owner wanted on-screen text so the story is easy to follow and a Monsoor Motors card at the end. `make_film.py` now renders captions and the end card as HTML through headless Chrome (CAPS list holds timing and wording).
- 11 Dec 2026 (later): "The Coin Tray" scheduled as a Facebook reel for Fri 18 Dec 2026, 4:30 pm Adelaide time. Reel upload through the browser tool is capped at 10 MB: make a two-pass copy at about 1130 kbps video (`The-Coin-Tray-upload.mp4`). The reel composer makes its file input only on click, so patch `HTMLInputElement.prototype.click` first to catch it without opening the file picker. Schedule options sit at the top of the Share step.

### 11 Dec 2026 — Honda Civic 1FAE916 (stock 121)
- Studio set of 9 frames cloned from the real photos, each checked part by part; hero fixed twice (v2: door strip, plate, paint colour, chrome handles; v3: rear light artefact). 10 sale cards + Call Us card and caption in `Cars/Honda Civic 1FAE916/Final - Ready to Post/`. Odometer card is the real photo. Not posted yet.
- Tools added 11 Dec 2026 (section 5): `Tools/studio_grade.py "Cars/<car>" [--hero-cutout file.png]` grades studio frames (white balance, levels, gentle contrast; hue kept; originals saved in `Generated/ungraded/`). `Tools/car_sale_cards_v6.py "Cars/<car>"` builds the "arch" sale cards (architectural shapes) into `Final - Ready to Post (Arch)/` from the same cards.json as v5.
- 11 Dec 2026: `Tools/car_sale_cards_v7.py "Cars/<car>"` is the "tacho" sale-card template the owner chose (orange-led by his choice, tacho dial behind the car, spec icons). `car_sale_cards_v6.py` (arch) was rejected. `studio_grade.py` now does white balance only by default (owner: no colour grade).
- 11 Dec 2026: `Tools/car_sale_reel_v7.py "Cars/<car>" [music file]` makes the animated reel for the v7 tacho cards; CC0 sound effects named rev / whoosh / thud / chching in `<car>/Music/sfx/` are placed on the beats. Civic 1FAE916 reel made with CC0 music "Full of Energy" (code_box, Freesound 520192); licence note in the car's `Music/` folder.
- 12 Dec 2026: Civic 1FAE916 scheduled on Facebook for Tue 15 Dec 2026: photo post 9:00 pm, reel 11:30 pm (Adelaide time; 6:30 pm and 9:00 pm in Perth). Best-reach rule: the page's followers are 73.6% Perth and Meta's Active times peak is about 10:00 pm Perth, so think in Perth time (Business Suite clock is Adelaide, 2.5 hours ahead in summer) and post in the 6:30 to 9:30 pm Perth window.
- 12 Dec 2026 (later): Car Smarts E03 carousel had dropped out of the Facebook schedule (not in Scheduled, Drafts or Published). Rescheduled for Thu 17 Dec 2026, 10:30 pm Adelaide time (8:00 pm Perth). After scheduling, check the Scheduled list again a day later, since a post can drop out.

### 12 Dec 2026 (Mercedes-Benz ML 300 CDI 1IZW956)
- Owner rejected the first studio hero ("not looking real as real photo": glossy mirror floor, flat light) and the plain adjusted yard photos, then chose studio option B. **Studio look to reuse for dark cars:** matte dark sealed floor, one overhead softbox reflected in the paint, wall falloff, fine grain, "unretouched camera photograph". Interiors: edit the real photo and change only the view through the windows.
- Nine v7 cards and caption in `Cars/Mercedes-Benz ML300 CDI 1IZW956/Final - Ready to Post/`. $10,990, 187,409 km, stock 109, 6-month warranty (from the listing). Not scheduled.
- New tools (section 5): `Tools/car_photo_natural.py` (white balance, black point, highlight roll-off, eased saturation for real photos; no AI), `Tools/hf_put.py` (uploads files to Higgsfield when the media_upload result is hidden by context-mode: one media_upload call per file, then `hf_put.py <source id> <file>`).
- Credits: about 24 spent on this car; check balance before the next job.

### 13 Dec 2026 (Mercedes ML 300 CDI: new Editorial template, v8)
- Owner asked for a bolder, modern template and animation. Shown options A to F; he picked **D Editorial**, then asked for a navy shade at the top and the hero name as a glowing orange outline with a see-through fill.
- New tools (section 5): `Tools/car_sale_cards_v8.py "Cars/<car>"` (Editorial cards: studio photo full frame, glowing orange outline name behind the car, navy top shade, price, spec chips; reads the same cards.json as v7 plus car.hero_name, car.hero_sub, car.stock and per-card "v8" overrides) and `Tools/car_sale_reel_v8.py "Cars/<car>" [music]` (matching reel; set REEL_PREVIEW_DIR for preview frames).
- Fonts for this template: Big Shoulders, Instrument Sans, Geist Mono (OFL) in `Brand Kit/00 Fonts/Display (OFL)/`. Owner asked for a better font, so this template does not use Montserrat. Colours stay navy, orange, warm white.
- Mercedes set re-rendered in v8 (replaces the v7 tacho cards in `Final - Ready to Post/`; v7 versions are in git history). Not scheduled.
- 13 Dec 2026: Mercedes ML 300 CDI reel published on Facebook at 12:50 am Sun 13 Dec Adelaide time with Facebook library music "Inappropriate" by Mark Rudin (same track as the HiAce 1JEL733 reel; owner asked for it). Upload a silent copy and add the track in the Business Suite reel composer (Edit step, Audio). Photo post scheduled Sun 13 Dec, 9:30 pm Adelaide (7:00 pm Perth). The Business Suite clock is Adelaide time: when the owner says "tomorrow" late at night, check the Perth date first.

### 2026-12-15 (Tue): billboard check + Facebook profile picture
- Found Billboard C and D (plain-sky backgrounds, 4 Dec) carry the old banner design, not the 5 Dec final (no cars, big stacked logo, licence MD32748).
- Made the Facebook profile picture without credits: final vector artwork warped onto Billboard D's face, light matched, square crop. Also saved as Billboard E (4K). New tool `Tools/billboard_artwork_swap.py`.
- Owner asked for a more dramatic sky: deeper blue at the top, crisper clouds, billboard unchanged. Saved as the Dramatic-Sky version; new tool `Tools/sky_drama.py`.

### 24 Dec 2026 (Mitsubishi Outlander ES 4x4 1GJC897)
- Six studio display photos from the Drive folder (hero approved first), real marks kept: chip on the front-left bumper, scratch band on the rear bumper, rusty tow ball mount. 12 credits, all first takes, white balance only.
- v8 Editorial cards (7) and captions made free on this Mac: $9,980 excl. govt charges, 206,108 km, from the listing. Files in `Cars/Mitsubishi Outlander 1GJC897/Final - Ready to Post/`. Not scheduled.
- `car_sale_cards_v8.py`, `car_sale_cards_v7.py`, `car_sale_reel_v8.py` and the Display (OFL) fonts were missing from this checkout; restored from git. New free hero cut-out tool `Tools/cutout_vision.swift` (section 5).
- Photo post (7 cards + Facebook caption) scheduled in Business Suite for **Thu 24 Dec 2026, 7:00 pm Adelaide = 4:30 pm Perth** (owner's time, asked late Wed night Perth, so "tomorrow" = Thu). Boost declined. Done in Claude in Chrome; the Add photo/video picker was bypassed by capturing the page's file input, then file_upload.
- v9 "Coral Atelier" cards (coral #FF7452 + soft navy #1E3150, Arfan 24 Dec) and `Tools/car_sale_reel_v9.py` reels with CC0 music. Forester post 6 pm + reel 8 pm Perth Thu 24 Dec; Accord post 6 pm + reel 8 pm Perth Fri 25 Dec. FB + IG, no boost. Reels composer: Share step → Scheduling options → Schedule (Share button alone publishes now).
