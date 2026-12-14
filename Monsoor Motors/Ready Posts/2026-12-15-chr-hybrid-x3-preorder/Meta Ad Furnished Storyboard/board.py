S=[
("1","WELCOME","0.0–2.2","Presenter walks through the Victoria Park yard toward camera, Monsoor sign and flags behind.","Walk toward camera, gentle handheld","—","“G'day from Monsoor Motors, Victoria Park.”","Street ambience, footsteps",4),
("1","WELCOME","2.2–3.5","Cut to the three C-HRs in the dark studio.","Slow push-in","Pre-order from $25,990 + stamp duty","“Three C-HR Hybrids are on their way.”","Music in, −13 dB",3),
("2","FEATURES","3.5–4.6","Nero: LED lip strip and fog lamp snap on beside the diamond mesh.","Low slide right","Mode-Nero · 101,000 km · $25,990","“The Mode-Nero…”","Relay click",2),
("2","FEATURES","4.6–5.7","Nero: gloss-black wheel catches a rim light.","Low glide forward","(tag stays)","—","Tyre creak",2),
("2","FEATURES","5.7–6.8","G: low tracking shot, light column wipes past.","Lateral track, wipe = cut","C-HR G · Pearl · 44,000 km · $28,990","“…the G in pearl…”","Whoosh",2),
("2","FEATURES","6.8–7.9","G: two-tone machined wheel.","Slow push-in","(tag stays)","—","Beat",2),
("2","FEATURES","7.9–9.0","Bruno: headlight switches on next to the brown nose.","Static, light on","Mode-Bruno · 106,000 km · $26,990","“…and the Bruno.”","Click",2),
("2","FEATURES","9.0–10.1","Bruno: brown roof and mirror, highlight slides along.","Tilt along roofline","(tag stays)","—","Riser",2),
("2","FEATURES","10.1–11.0","Finger presses the red TRD start button.","Static","1.8 Hybrid · Push start","“All 1.8 hybrids, push start…”","Button + ready chime",2),
("2","FEATURES","11.0–12.0","Tan quilted half-leather seat.","Slide across stitching","Radar cruise · Half-leather","“…radar cruise and half-leather.”","Leather creak",2),
("3","EASY WAY TO BUY","12.0–16.0","Columns slide past to reveal the line-up; three steps count in, one per beat.","Lateral track","1 Pick your C-HR · 2 Deposit locks your price · 3 Finance available*","“Pick yours, put a deposit down, and your price is locked. Finance available.”","Three beat hits",4),
("4","IMPORT & HANDOVER","16.0–18.5","The three C-HRs in a Japanese auction yard at sunrise.","Slow push-in","Sourced in Japan","“We source them in Japan…”","Morning ambience",3),
("4","IMPORT & HANDOVER","18.5–20.5","Car carrier arriving at a Perth port.","Slow drift on the water","Japan → Perth · arriving January","“…ship them to Perth…”","Ship horn, gulls",3),
("4","IMPORT & HANDOVER","20.5–24.0","Monsoor's owner hands the keys to a couple beside the bow-wrapped Nero at 530 Albany Hwy.","Push in to the key","Handed over at 530 Albany Hwy","“…and hand them over right here.”","Laughs, keys jingle",4),
("5","CALL TO ACTION","24.0–26.0","Back to the three in the studio.","Slow push (reuse shot 2)","Price rises on arrival","“The price goes up when they land.”","Music lifts",0),
("5","CALL TO ACTION","26.0–30.0","End card: logo, contact. Meta button: Send message / Call now.","Hold","Which one's yours? Comment G · Bruno · Nero · 0434 137 393","“Which one's yours? Comment, or give us a call.”","Music out on a hit",0),
]
tot=sum(s[8] for s in S)
cards=""
for i,(sec,secn,t,act,cam,txt,vo,snd,g) in enumerate(S,1):
    cost=f"Happy Wan 1080p · {g} s · {g*4} cr" if g else "Editor only · 0 cr"
    cards+=f'<div class="card"><img src="s{i:02d}.jpg"><div class="m"><div class="r"><span class="n">{i:02d}</span><span class="t">{t}s</span></div><div class="tag">{sec} · {secn}</div><p class="a">{act}</p><p><b>Camera</b>{cam}</p><p><b>On screen</b>{txt}</p><p><b>Voice-over</b>{vo}</p><p><b>Sound</b>{snd}</p><p class="c">{cost}</p></div></div>'
page=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:M;src:url(Montserrat-Variable.ttf);font-weight:100 900}}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:2400px;background:#F7F5F2;font-family:M;color:#0F2747;padding:56px}}
h1{{font-size:42px;font-weight:800}} h1 i{{font-style:normal;color:#FF5F15}}
.sub{{font-size:15px;font-weight:600;letter-spacing:.28em;text-transform:uppercase;color:#5a6a85;margin-top:8px}}
.arc{{display:grid;grid-template-columns:2.2fr 6.6fr 4fr 8fr 6fr;gap:8px;margin:28px 0 22px}}
.arc div{{background:#0F2747;color:#fff;border-radius:10px;padding:12px 14px;font-size:13px;font-weight:800;letter-spacing:.12em}}
.arc div span{{display:block;font-size:11px;font-weight:600;letter-spacing:.05em;opacity:.75;margin-top:3px}} .arc div.o{{background:#FF5F15}}
.grid{{display:grid;grid-template-columns:repeat(8,1fr);gap:14px}}
.card{{background:#fff;border:1px solid #e3e1dc;border-radius:12px;overflow:hidden}} .card img{{width:100%;display:block}}
.m{{padding:10px 12px 14px}} .r{{display:flex;justify-content:space-between;align-items:baseline}}
.n{{font-size:22px;font-weight:800}} .t{{font-size:12px;font-weight:700;color:#5a6a85}}
.tag{{display:inline-block;margin:5px 0 6px;font-size:10px;font-weight:800;letter-spacing:.1em;background:#0F2747;color:#fff;padding:3px 7px;border-radius:4px}}
.a{{font-size:13px;font-weight:700;line-height:1.3;margin-bottom:4px}}
.m p{{font-size:11.5px;line-height:1.35;margin-top:5px}} .m b{{display:block;font-size:9.5px;letter-spacing:.18em;text-transform:uppercase;color:#FF5F15}}
.m p.c{{margin-top:8px;font-size:11px;font-weight:700;color:#5a6a85;border-top:1px solid #eee;padding-top:6px}}
.foot{{display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:20px;margin-top:26px}}
.box{{background:#fff;border:1px solid #e3e1dc;border-radius:12px;padding:18px 22px}} .box h3{{font-size:12px;letter-spacing:.28em;text-transform:uppercase;color:#FF5F15;margin-bottom:8px}}
.box p,.box li{{font-size:14.5px;line-height:1.5;font-weight:500}} .box ul{{padding-left:18px}}
</style></head><body>
<h1>C-HR Hybrid ×3 · Meta pre-order ad · <i>furnished storyboard</i></h1>
<div class="sub">30 s · 9:16 Reels & Stories (4:5 feed crop) · every frame generated · voice-over + burned-in subtitles for sound-off viewing</div>
<div class="arc"><div>1 · WELCOME<span>0–3.5 s · offer by 3 s</span></div><div>2 · FEATURES<span>3.5–12 s · 2 shots per car + shared features</span></div><div>3 · EASY WAY TO BUY<span>12–16 s · three steps</span></div><div>4 · IMPORT & HANDOVER<span>16–24 s · Japan → Perth (January) → keys</span></div><div class="o">5 · CALL TO ACTION<span>24–30 s · price rises · comment or call</span></div></div>
<div class="grid">{cards}</div>
<div class="foot">
<div class="box"><h3>Video cost · Happy Wan 1080p</h3><p>4 credits per second, sound off (music and voice added in the edit). 14 clips, {tot} s generated in total = <b>{tot*4} credits</b>; about {round(tot*4*1.25)} with a 25% retake buffer. 720p would be {tot*2} credits. Shots 15–16 are made in the editor for free.</p></div>
<div class="box"><h3>Voice and music</h3><ul><li>Female presenter voice-over, warm Australian, friendly; one voice for the whole ad</li><li>Music about 13 dB under the voice; room tone under everything</li><li>Subtitles burned in (most Reels play muted)</li></ul></div>
<div class="box"><h3>Must confirm before render</h3><ul><li>Arrival: January (confirmed by Arfan, 15 Dec 2026)</li><li>Presenter: AI presenter (label as AI on Meta) or a staff member with consent</li><li>Handover is a staged scene, not a real customer; no testimonial wording</li></ul></div>
<div class="box"><h3>Meta set-up</h3><p>Objective: leads or messages. Button: Send message (or Call now). Caption: Three C-HR Hybrids on their way: G, Bruno, Mode-Nero. Pre-order from $25,990 + stamp duty; a deposit locks your price before they land. Comment G, Bruno or Nero, or call or text 0434 137 393. *Finance subject to lender approval.</p></div>
</div></body></html>'''
open('storyboard.html','w').write(page); print(tot, tot*4)
