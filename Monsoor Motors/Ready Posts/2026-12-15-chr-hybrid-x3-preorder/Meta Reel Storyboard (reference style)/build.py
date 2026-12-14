shots=[
("0.0–1.4","WIDE · title","All three in the dark studio; tiny centred title.","Slow push-in, locked level","C-HR HYBRID<br>Three arriving · from $25,990 + stamp duty","Low synth drone, room tone"),
("1.4–2.3","ECU · hand","Finger presses the red TRD start button in the Nero.","Static, shallow focus","","Button click, hybrid 'ready' chime"),
("2.3–3.2","NERO · lights","Lip LED strip and fog lamp snap on beside the diamond mesh.","Low slide right, 30 cm off floor","","Relay click, first beat"),
("3.2–4.1","NERO · wheel","Gloss-black wheel and arch catch a rim light.","Low glide forward","","Tyre creak on concrete"),
("4.1–5.2","G · tracking + wipe","Pearl G front three-quarter; a black light column wipes past the lens.","Lateral track; the column is the cut","","Whoosh on the wipe"),
("5.2–6.1","G · wheel","Two-tone machined wheel, pearl paint above.","Slow push-in","","Beat"),
("6.1–7.0","BRUNO · roof","Brown roof and mirror; one highlight slides along the roof.","Slow tilt along the roofline","","Soft riser"),
("7.0–7.9","BRUNO · headlight","Headlight switches on next to the brown two-layer nose.","Static, light comes on","","Click, beat"),
("7.9–8.8","BRUNO · inside","Tan quilted leather seat, red mat.","Slow slide across the stitching","","Leather creak"),
("8.8–10.6","ALL · column reveal","Low wide: black light columns slide past, revealing all three.","Lateral track left to right","","Music lifts, bass hit at the reveal"),
("10.6–12.6","OFFER","Black car head-on, whites either side; small centred caps.","Slow push to the Nero","PRE-ORDER FROM $25,990 + STAMP DUTY<br>Deposit locks your price","Music holds"),
("12.6–15.0","END CARD","Monsoor navy, logo, contact.","Hold","COMMENT G · BRUNO · NERO<br>0434 137 393 · 530 Albany Hwy, Victoria Park","Music out on a single hit"),
]
cards=""
for i,(t,tag,act,cam,txt,snd) in enumerate(shots,1):
    cards+=f'<div class="card"><img src="s{i:02d}.jpg"><div class="m"><div class="r"><span class="n">{i:02d}</span><span class="t">{t}s</span></div><div class="tag">{tag}</div><p class="a">{act}</p><p><b>Camera</b>{cam}</p>'+(f'<p><b>On screen</b>{txt}</p>' if txt else '')+f'<p><b>Sound</b>{snd}</p></div></div>'
page=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:M;src:url(Montserrat-Variable.ttf);font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:2400px;background:#0b0d12;font-family:M;color:#F7F5F2;padding:56px}}
h1{{font-size:42px;font-weight:800;letter-spacing:-.01em}} h1 i{{font-style:normal;color:#FF5F15}}
.sub{{font-size:15px;font-weight:600;letter-spacing:.3em;text-transform:uppercase;color:#8d97ab;margin-top:8px}}
.top{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px;margin:30px 0}}
.box{{background:#151922;border:1px solid #232a38;border-radius:14px;padding:20px 24px}}
.box h3{{font-size:12px;letter-spacing:.3em;text-transform:uppercase;color:#FF5F15;margin-bottom:10px}}
.box p,.box li{{font-size:16px;line-height:1.5;font-weight:500;color:#dfe3ea}} .box ul{{padding-left:20px}}
.grid{{display:grid;grid-template-columns:repeat(6,1fr);gap:18px}}
.card{{background:#151922;border:1px solid #232a38;border-radius:12px;overflow:hidden}}
.card img{{width:100%;display:block;aspect-ratio:9/16;object-fit:cover}}
.m{{padding:12px 14px 16px}} .r{{display:flex;justify-content:space-between;align-items:baseline}}
.n{{font-size:24px;font-weight:800}} .t{{font-size:13px;font-weight:700;color:#8d97ab}}
.tag{{display:inline-block;margin:6px 0 8px;font-size:11px;font-weight:800;letter-spacing:.14em;background:#FF5F15;color:#fff;padding:4px 8px;border-radius:4px}}
.a{{font-size:14px;font-weight:700;line-height:1.35;margin-bottom:6px}}
.m p{{font-size:12.5px;line-height:1.4;margin-top:6px;color:#cfd5df}}
.m b{{display:block;font-size:10px;letter-spacing:.2em;text-transform:uppercase;color:#FF5F15}}
.foot{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px;margin-top:28px}}
</style></head><body>
<h1>C-HR Hybrid ×3 · Meta reel · <i>Higgsfield storyboard</i></h1>
<div class="sub">15 s · 9:16 · premium-brand reel style · keyframes: GPT Image 2.6 (max) from our final studio photo</div>
<div class="top">
<div class="box"><h3>Reference style, adapted</h3><ul><li>12 cuts in 15 s, about 1 s each; wide, then details, then a wide reveal</li><li>Extreme close-ups: a hand on the start button, wheels, lights, roof, leather</li><li>Low, gliding camera; tall black columns wiping across the lens as cuts</li><li>Tiny centred caps text; ends on a wordmark</li><li>Music and sound design carry it; no talking</li></ul></div>
<div class="box"><h3>Story</h3><p>The room is dark. A finger wakes the black car up, its lights come on, and the camera walks past each car's best details: Nero's lights and wheels, G's pearl and two-tone wheels, Bruno's brown roof, headlight and leather. Then the columns slide away to show all three, with the price and how to lock it.</p></div>
<div class="box"><h3>Meta rules kept</h3><ul><li>Offer on screen in the first 1.5 s (small caps under the title)</li><li>Text kept to the centre safe area</li><li>Natural colour, no grade; real C-HR proportions</li><li>AI-made scene: label it where Meta requires</li><li>CTA button: Send message or Call now</li></ul></div>
</div>
<div class="grid">{cards}</div>
<div class="foot">
<div class="box"><h3>How each shot is made on Higgsfield</h3><ul><li>Each keyframe becomes a short image-to-video clip (one simple move, 2–3 s), then trimmed to its slot. Cost will be quoted before rendering.</li><li>Column wipes (5, 10) come from the move itself; no added effects.</li><li>Frames 1, 11 and 12 are the approved photo plus text, made in the editor.</li></ul></div>
<div class="box"><h3>Truth checks</h3><ul><li>Every kit detail matches the auction and yard photos (checked frame by frame).</li><li>Prices + stamp duty and "deposit locks your price" match the pre-order terms.</li><li>Blank plates; no condition claims.</li></ul></div>
<div class="box"><h3>Caption</h3><p>Three C-HR Hybrids on their way: G, Bruno, Mode-Nero. Pre-order from $25,990 + stamp duty; a deposit locks your price before they land. Comment G, Bruno or Nero, or call or text 0434 137 393.</p></div>
</div></body></html>'''
open('storyboard.html','w').write(page)
