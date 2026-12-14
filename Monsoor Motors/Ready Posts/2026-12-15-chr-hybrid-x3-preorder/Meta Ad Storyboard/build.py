import html
shots = [
 ("0.0–1.5", "HOOK", "Black studio. The Mode-Nero's LED headlights and lip LEDs snap on.", "Locked off, tiny push-in", "none", "", "Relay click, LED hum, room tone"),
 ("1.5–3.5", "REVEAL · overview", "The light opens up: all three C-HRs side by side.", "Slow pull-back", "3 × C-HR Hybrid<br>Pre-order from $25,990 + stamp duty", "“Three C-HR Hybrids. On their way to Perth.”", "Low music in, −13 dB"),
 ("3.5–5.0", "NERO · detail", "Diamond-mesh grille, fog lamp, LED strip in the lip.", "Slide left to right along the lip", "", "“The Mode-Nero…”", "Soft whoosh on the move"),
 ("5.0–6.5", "NERO · real car", "A real Japan-yard photo of the same kit drops in over the studio.", "Photo drops in, slight handheld drift", "Real car · Japan, 11 Dec", "“…and that's the real one.”", "Paper flick"),
 ("6.5–8.0", "NERO · inside", "Red TRD push-start button.", "Slow push-in", "Mode-Nero · 101,000 km · $25,990", "", "Button press, chime"),
 ("8.0–10.0", "G · overview", "Pearl white G, front three-quarter.", "Slow push-in", "", "“The G in pearl white…”", "Music builds"),
 ("10.0–11.5", "G · real car", "Yard photo: lower front, white lip with silver edge, fog lamps.", "Photo drops in", "", "", "Paper flick"),
 ("11.5–13.0", "G · inside", "Quilted seats and cabin.", "Slight tilt down", "C-HR G · 44,000 km · $28,990", "", "Leather creak"),
 ("13.0–15.0", "BRUNO · overview", "Bruno: brown roof, brown two-layer nose.", "Slow push-in", "", "“…and the Bruno.”", ""),
 ("15.0–16.5", "BRUNO · real car", "Yard photo: brown nose and headlight.", "Photo drops in", "", "", "Paper flick"),
 ("16.5–18.0", "BRUNO · inside", "Brown leather seats, red mats.", "Slow pan", "Mode-Bruno · 106,000 km · $26,990", "", ""),
 ("18.0–19.5", "BRUNO · detail", "Blue titanium twin exhaust tips.", "Quick push", "", "", "Exhaust rumble, short"),
 ("19.5–25.0", "OFFER · overview", "Back to all three, lights at full.", "Slow push-in to the black car", "Deposit locks your price<br>Price rises on arrival", "“Put a deposit down and your price is locked before they land. After that, it goes up.”", "Music lifts"),
 ("25.0–30.0", "CTA · end card", "Monsoor navy, logo, contact.", "Hold", "Which one's yours?<br>Comment G, Bruno or Nero<br>Call or text 0434 137 393<br>530 Albany Hwy, Victoria Park", "“Which one's yours? Comment, or give us a call.”", "Music out, room tone"),
]
cards = ""
for i, (t, tag, act, cam, txt, vo, sfx) in enumerate(shots, 1):
    cards += f"""<div class="card"><img src="f{i:02d}.jpg"><div class="meta">
<div class="row1"><span class="n">{i:02d}</span><span class="t">{t}s</span></div>
<div class="tag">{tag}</div><p class="act">{act}</p>
<p><b>Camera</b>{cam}</p>
{f'<p><b>On screen</b>{txt}</p>' if txt else ''}
{f'<p><b>Voice</b>{vo}</p>' if vo else ''}
{f'<p><b>Sound</b>{sfx}</p>' if sfx else ''}
</div></div>"""
page = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:M;src:url(Montserrat-Variable.ttf);font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:2400px;background:#F7F5F2;font-family:M,sans-serif;color:#0F2747;padding:56px}}
h1{{font-size:44px;font-weight:800;letter-spacing:-.02em}} h1 i{{font-style:normal;color:#FF5F15}}
.sub{{font-size:16px;font-weight:600;letter-spacing:.3em;text-transform:uppercase;color:#5a6a85;margin-top:8px}}
.top{{display:grid;grid-template-columns:1.1fr 1fr 1fr;gap:28px;margin:34px 0 30px}}
.box{{background:#fff;border-radius:14px;padding:22px 26px;border:1px solid #e3e1dc}}
.box h3{{font-size:13px;letter-spacing:.3em;text-transform:uppercase;color:#FF5F15;margin-bottom:10px}}
.box p,.box li{{font-size:17px;line-height:1.5;font-weight:500}} .box ul{{padding-left:20px}}
.arc{{display:flex;gap:8px;margin:0 0 26px}}
.arc span{{flex:1;text-align:center;padding:12px 6px;border-radius:10px;font-size:14px;font-weight:800;letter-spacing:.12em;color:#fff;background:#0F2747}}
.arc span.o{{background:#FF5F15}}
.grid{{display:grid;grid-template-columns:repeat(7,1fr);gap:18px}}
.card{{background:#fff;border-radius:14px;overflow:hidden;border:1px solid #e3e1dc}}
.card img{{width:100%;display:block;aspect-ratio:9/16;object-fit:cover;background:#000}}
.meta{{padding:14px 14px 16px}}
.row1{{display:flex;justify-content:space-between;align-items:baseline}}
.n{{font-size:26px;font-weight:800}} .t{{font-size:13px;font-weight:700;color:#5a6a85}}
.tag{{display:inline-block;margin:6px 0 8px;font-size:11px;font-weight:800;letter-spacing:.14em;color:#fff;background:#0F2747;padding:4px 8px;border-radius:4px}}
.act{{font-size:14px;font-weight:700;line-height:1.35;margin-bottom:8px}}
.meta p{{font-size:12.5px;line-height:1.4;margin-top:6px;font-weight:500}}
.meta b{{display:block;font-size:10px;letter-spacing:.2em;text-transform:uppercase;color:#FF5F15;margin-bottom:1px}}
.foot{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:28px;margin-top:30px}}
</style></head><body>
<h1>C-HR Hybrid ×3 · Meta pre-order ad · <i>storyboard</i></h1>
<div class="sub">30 s paid cut · 9:16 Reels & Stories, 4:5 feed crop · goal: comments, calls and deposits</div>
<div class="top">
<div class="box"><h3>Insight</h3><p>Buyers love a slick studio shot but don't trust it. What moves them to call is seeing <b>the real car</b>: the real kit, the real seats, the real km, and a price they can lock.</p></div>
<div class="box"><h3>Idea: “The real ones”</h3><p>Each car gets the same three beats: the studio <b>overview</b>, then its <b>real Japan-yard photo</b> dropping in over it, then one <b>inside or detail</b> shot with its price. Studio dream, real proof, price.</p></div>
<div class="box"><h3>Rules for the edit</h3><ul><li>Offer on screen by 3 s; hook in the first 1.5 s</li><li>Mixed shot lengths 1.5–5.5 s; cut on movement</li><li>Small text, centre safe area (clear of the top 250 px and bottom 400 px)</li><li>Arfan's locked voice; music about 13 dB under</li><li>Natural colour, no grade, no zoom punches</li></ul></div>
</div>
<div class="arc"><span>HOOK</span><span class="o">REVEAL + OFFER</span><span>NERO</span><span>G</span><span>BRUNO</span><span class="o">DEPOSIT LOCKS PRICE</span><span class="o">COMMENT / CALL</span></div>
<div class="grid">{cards}</div>
<div class="foot">
<div class="box"><h3>How it gets made</h3><ul><li>Studio shots 1–3, 6, 9, 13: image-to-video from the approved reshoot photo, one short gentle move per shot. Cost to be quoted before rendering.</li><li>Real-photo shots: the yard photos as stills with a small handheld drift, cut free in the editor.</li><li>Voice: new lines in Arfan's locked voice, matched to the locked track.</li><li>Exports: 9:16 30 s for paid; 4:5 feed crop; longer organic cut optional.</li></ul></div>
<div class="box"><h3>Truth checks</h3><ul><li>Prices, km and “+ stamp duty” match the ad and DETAILS.md.</li><li>“Deposit locks your price · price rises on arrival” matches the pre-order terms.</li><li>Studio scene is digitally created; label it as AI where Meta requires. Yard and auction photos are the real cars.</li><li>Blank plates only. No claims about condition beyond what the photos show.</li></ul></div>
<div class="box"><h3>Caption + CTA</h3><p>Three C-HR Hybrids on their way: G (pearl), Bruno (brown roof), Mode-Nero (black). Pre-order from $25,990 + stamp duty; a deposit locks your price before they land. Comment G, Bruno or Nero, or call or text 0434 137 393. Meta button: <b>Send message</b> (Messenger) or <b>Call now</b>.</p></div>
</div></body></html>"""
open("storyboard.html", "w").write(page)
