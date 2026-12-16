---
name: meta-ads-placement-creative
description: Use whenever building, fixing or reviewing a Meta (Facebook/Instagram) ad for Monsoor Motors or Aureus Detailing — placements, per-placement creative, Advantage+ creative/AI enhancements, publishing checks. Rule - never drop a placement because the visual doesn't fit; make the right visual for it. Accept Meta AI enhancements that keep the facts and brand.
---

# Meta ads: a fitting creative for every placement (owner rule, 17 Dec 2026)

**The owner's rule:** if a placement shows our ad badly (cropped, covered by Meta's buttons, blank, or needs video), **do not switch the placement off and move on**. Make the creative that placement needs, give it to that placement, and keep the placement on. Only remove a placement when the data (after ~US$20 spend per ad) shows it spends without conversations, or when it is truly useless for the goal (see "Off by default" below) — and say why.

**Advanced AI creative:** Meta's Advantage+ creative / AI enhancements are **not** rejected by default. Review each one in the preview. Turn it on if it keeps our main context: real cars, real prices, real kilometres, real address and phone, brand colours and logo, no false claims. Turn it off only if a variant breaks that (invented urgency like "Grab a deal before they're gone", "BREAKING", "Limited time offer"; AI-generated people, yards or different cars; cropping that hides price, phone or car names; finance claims). Record which were kept and why.

## Placement → asset map (statics)

| Placement group | Asset | Safe zone |
|---|---|---|
| Facebook Feed, Instagram Feed, Instagram Explore, Facebook/Instagram profile feed, Threads feed | **4:5** (1080×1350) | full frame |
| Facebook Marketplace, right column, Facebook Business Explore | **1:1** (1080×1080) | full frame |
| Facebook/Instagram **Stories** | **9:16** (1080×1920) | keep text out of top 14% (270 px) and bottom 20% (380 px) |
| Facebook/Instagram **Reels**, Reels overlay | **Reels-safe 9:16** | all text, prices and phone between y 270 and 1250 (bottom 35% is covered by Meta's caption and buttons) |
| Facebook search results, Audience Network native/banner | **1.91:1** (1200×628) | full frame |
| In-stream video, Reels in-stream, Audience Network rewarded video, Messenger stories | **Video** (MP4, 9:16 + 1:1, 6–15 s, Reels-safe layout, captions burned in, works muted) | as Reels |

Make every size from the same source design (HTML in the campaign's `src/` folder, rendered with headless Chrome at 2×), so the content is identical. Brand font `Brand Kit/00 Fonts/Montserrat-Variable.ttf` and logo `Brand Kit/01 Logo/Monsoor-Logo-White.png` must sit next to the HTML, or the render falls back to Helvetica with no logo — check the render before uploading.

Video from statics: `Tools/static_to_video.sh` (slow push-in over the Reels-safe still; real photos only; no AI morphing of cars).

## Off by default (explain each time)
- Audience Network: on only if there is a video ad and a placement-fitting asset; watch for junk clicks in the first 3 days.
- Marketing messages / WhatsApp Status: only with a connected WhatsApp Business number.

## Build checklist (in Ads Manager)
1. Advantage+ placements on (or manual with every useful placement ticked). No "Allow limited spending" games.
2. In each ad, map assets per placement group (Edit media → Crop step → Replace per shape; then per-placement edit for Marketplace, Reels).
3. A separate **video ad** in the same ad set for video-only placements.
4. Advanced preview → check every placement tile: nothing cropped, nothing covered, no blank tiles. Fix and re-check.
5. Advantage+ creative tab → review each enhancement's examples; keep the ones that pass the context test above.
6. Text: our copy only; AI text variants only if each one is factually true.
7. Translation: off unless the team can reply in that language.
8. Multi-advertiser ads: off (shows competitors beside us).
9. Publish only the items for this campaign in "Review draft items" (untick unrelated drafts, e.g. political posts).
10. After publishing: check status (Processing → Active), errors column empty; log in `.claude/STATUS.md` and the campaign's setup notes.

## Messenger ads specifics
- Images must say "Message us", never "Comment".
- No "Finance available" on images or copy unless we want Meta's financial-services category.
- Automated chat: car wanted → phone → visit time → budget; never disqualify; closing message offers other stock and trade-ins.

## Ours vs Meta AI: use whichever makes the better impression (set 17 Dec 2026)
It is not compulsory for our own asset to run everywhere. For each placement, open Advanced preview and compare our version with Meta's AI version (Advantage+ creative tab, step through every example), then keep the one that looks better and suits that placement.
- **Turn on when the examples keep the facts** (real cars, prices, km, phone, brand): Flex media, Add music (video/Reels placements), Text improvements (only if every example headline comes from our own copy and is true), Create sticker CTA (Stories), and the four essentials (relevant comments, enhance CTA, brightness/contrast, spotlights).
- **Leave off when it hurts a text-heavy static**: Add overlays (stacks extra text on the design), Visual touch-ups (crops can cut price or phone), Add animation and Add details to layout (no catalogue).
- **Never accept**: AI images that change or invent cars, false urgency, invented offers, finance claims, or translations nobody asked for.
- After choosing, check the Placements tab: no warning badge. Threads needs a Threads profile (set "Use Facebook Page") or it won't deliver.

Dec Special result (17 Dec): both ads have ours on feeds/Stories/Marketplace/search/AN, our 9:16 video on IG Reels, FB Reels and AN rewarded, Meta's music, sticker, text and flex media on top. Opportunity score 99.
