"""Builds deck-visual.html: image-led 16:9 slides with embedded (base64) images.
Run: /opt/miniconda3/bin/python -I build_visual_deck.py
Output is self-contained, ready for Adobe Express import or Chrome PDF print."""
import base64, io, pathlib
from PIL import Image

HERE = pathlib.Path(__file__).parent
V = HERE / "visuals"
ROOT = HERE.parents[2]  # worktree root


def img(path, w=1100, q=74, crop=None):
    p = pathlib.Path(path)
    if not p.is_absolute():
        p = V / p
    im = Image.open(p).convert("RGB")
    if crop:  # (left, top, right, bottom) as fractions
        W, H = im.size
        im = im.crop((int(crop[0]*W), int(crop[1]*H), int(crop[2]*W), int(crop[3]*H)))
    if im.width > w:
        im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=q, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


logo = "data:image/svg+xml;base64," + base64.b64encode((HERE / "assets/Monsoor-Logo-Horizontal-White.svg").read_bytes()).decode()

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{background:#050e1c;font-family:"montserrat",sans-serif;color:#F7F5F2}
.slide{position:relative;width:1920px;height:1080px;overflow:hidden;margin:0 auto 40px;
 background:linear-gradient(150deg,#123056 0%,#0F2747 45%,#0A1B33 100%)}
.abs{position:absolute}
.k{position:absolute;left:120px;top:84px;font-weight:700;font-size:22px;letter-spacing:4px;text-transform:uppercase;color:#FF5F15}
.k i{display:inline-block;width:52px;height:4px;background:#FF5F15;vertical-align:middle;margin-right:18px}
.h{position:absolute;left:120px;top:128px;width:1680px;font-weight:800;font-size:64px;line-height:1.08;letter-spacing:-1px;color:#F7F5F2}
.foot{position:absolute;left:120px;right:120px;bottom:44px;height:30px;border-top:1px solid rgba(247,245,242,.14)}
.foot img{position:absolute;left:0;top:14px;height:28px;opacity:.6}
.foot b{position:absolute;right:0;top:18px;font-size:16px;color:#6F819C;letter-spacing:2px}
.shot{position:absolute;border-radius:18px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.45);border:1.5px solid rgba(247,245,242,.16);background:#0A1B33}
.shot img{display:block;width:100%;height:100%;object-fit:cover;object-position:top}
.bar{position:absolute;left:0;right:0;top:0;height:34px;background:#1b2d48}
.bar span{position:absolute;top:12px;width:11px;height:11px;border-radius:50%;background:#3b4f6d}
.lbl{position:absolute;padding:10px 20px;border-radius:40px;font-weight:700;font-size:18px;letter-spacing:2px;text-transform:uppercase}
.lbl.or{background:#FF5F15;color:#0A1B33}.lbl.gh{border:2px solid rgba(247,245,242,.5);color:#F7F5F2;background:rgba(10,27,51,.75)}
.big{position:absolute;font-weight:900;letter-spacing:-3px;line-height:1}
.cap{position:absolute;font-size:24px;line-height:1.35;color:#AEB8C8}
.cap b{color:#F7F5F2}
.ph{position:absolute;border:3px dashed rgba(255,95,21,.65);border-radius:18px;background:rgba(255,95,21,.05);display:flex;align-items:center;justify-content:center;text-align:center;font-weight:700;font-size:22px;color:#FF5F15;line-height:1.4;padding:20px}
.arrow{position:absolute;font-weight:900;font-size:90px;color:#FF5F15}
.card{position:absolute;background:rgba(255,255,255,.05);border:1.5px solid rgba(247,245,242,.13);border-radius:22px}
.num{position:absolute;width:76px;height:76px;border-radius:50%;border:3px solid #FF5F15;color:#FF5F15;font-weight:900;font-size:32px;text-align:center;line-height:70px;background:#0A1B33}
.t{position:absolute;font-weight:700;font-size:28px;color:#F7F5F2;line-height:1.2}
"""


def browser(x, y, w, h, src, label=None, lab_cls="or"):
    dots = "".join(f'<span style="left:{16+i*20}px"></span>' for i in range(3))
    lab = f'<div class="lbl {lab_cls}" style="left:{x+24}px;top:{y+h-70}px">{label}</div>' if label else ""
    return (f'<div class="shot" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="bar">{dots}</div><img src="{src}" style="position:absolute;top:34px;height:{h-34}px"></div>{lab}')


def photo(x, y, w, h, src, label=None, lab_cls="gh", pos="center"):
    lab = f'<div class="lbl {lab_cls}" style="left:{x+20}px;top:{y+h-66}px">{label}</div>' if label else ""
    return (f'<div class="shot" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<img src="{src}" style="object-position:{pos}"></div>{lab}')


def slide(n, kicker, head, body):
    k = f'<div class="k"><i></i>{kicker}</div>' if kicker else ""
    h = f'<div class="h">{head}</div>' if head else ""
    return (f'<section class="slide" data-canvas-width="1920" data-canvas-height="1080">{k}{h}{body}'
            f'<div class="foot"><img src="{logo}"><b>{n:02d}</b></div></section>')


S = []

# 1 TITLE ---------------------------------------------------------------
hero = img(ROOT / "Cars/Toyota C-HR Hybrid Bruno (white-brown roof)/Auction studio/bruno_auction_front34_left_from_thumb_4k.png", 1400, 80)
S.append(f'''<section class="slide" data-canvas-width="1920" data-canvas-height="1080">
<div class="abs" style="right:0;top:0;width:1060px;height:1080px;overflow:hidden"><img src="{hero}" style="width:100%;height:100%;object-fit:cover;object-position:center"></div>
<div class="abs" style="right:0;top:0;width:1060px;height:1080px;background:linear-gradient(90deg,#0F2747 0%,rgba(15,39,71,.55) 35%,rgba(15,39,71,0) 70%)"></div>
<img class="abs" src="{logo}" style="left:120px;top:96px;height:76px">
<div class="k" style="top:330px"><i></i>Team briefing · 21 Dec 2026</div>
<div class="abs" style="left:120px;top:380px;width:1100px;font-weight:900;font-size:96px;line-height:1.05;letter-spacing:-3px">From attention<br>to <span style="color:#FF5F15">appointments.</span></div>
<div class="cap" style="left:120px;top:620px;width:760px;font-size:30px">30 days of groundwork, and how we turn it into buyers.</div>
<div class="cap" style="left:120px;top:900px;width:900px;font-size:22px"><b>Md Arfan Uz Zaman</b> · CEO – AI, Digital Marketing &amp; Business Development</div>
</section>''')

# 2 TEAM ----------------------------------------------------------------
cols = [("Strategy · Brand · AI content", "Arfan", "CEO – AI, Digital Marketing &amp; BD"),
        ("Websites · Dashboards · Chatbot", "Developer", "Front end + back end"),
        ("Google · SEO · Meta ads", "SEO &amp; Ads", "Specialist")]
b = ""
for i, (what, who, role) in enumerate(cols):
    x = 120 + i*570
    b += f'<div class="card" style="left:{x}px;top:380px;width:530px;height:460px"></div>'
    b += f'<div class="abs" style="left:{x+40}px;top:420px;width:120px;height:120px;border-radius:50%;background:#FF5F15;color:#0A1B33;font-weight:900;font-size:54px;text-align:center;line-height:120px">{i+1}</div>'
    b += f'<div class="t" style="left:{x+40}px;top:580px;font-size:40px;font-weight:800">{who}</div>'
    b += f'<div class="cap" style="left:{x+40}px;top:635px;font-size:22px">{role}</div>'
    b += f'<div class="abs" style="left:{x+40}px;top:720px;width:450px;font-weight:700;font-size:24px;color:#FF5F15;line-height:1.35">{what}</div>'
b += '<div class="cap" style="left:120px;top:890px;width:1680px;font-size:26px">Run like an <b>AI-led agency</b>: AI video, AI copy, a daily SEO agent, one shared playbook.</div>'
S.append(slide(2, "The team", "Three specialists. One growth engine.", b))

# 3 GOOGLE BEFORE / NOW ----------------------------------------------------
b = photo(120, 300, 560, 640, img("before-gbp-3-photos.jpg", 700, crop=(0.045,0,0.32,1)), "Before · only 3 photos", "gh", "top")
b += f'<div class="arrow" style="left:715px;top:560px">→</div>'
b += photo(820, 300, 400, 640, img("now-google-listing.png", 700), "Now", "or", "top")
stats = [("3", "photos on the profile", "before"), ("34 → 38", "Google reviews, all 5★", ""), ("60% → 100%", "profile strength", "")]
for i, (big, cap, _) in enumerate(stats):
    y = 320 + i*210
    b += f'<div class="big" style="left:1300px;top:{y}px;font-size:{86 if i else 96}px;color:{"#FF5F15" if i==2 else "#F7F5F2"}">{big}</div>'
    b += f'<div class="cap" style="left:1304px;top:{y+100}px;font-size:24px">{cap}</div>'
S.append(slide(3, "Google Business Profile", "From a bare listing to a complete profile.", b))

# 4 CONTENT WALL ----------------------------------------------------------
tiles = ["made-chr-flyer.png", "made-reel-chr-trio.jpg", "made-reel-we-buy-cars.png", "made-car-smarts-cover.jpg",
         "made-sale-post-volvo.jpg", "made-road-safety-cover.jpg", "made-aureus-ad-cover.png", "made-aureus-flyer.jpg"]
b = ""
for i, f in enumerate(tiles):
    x = 760 + (i % 4)*270; y = 150 + (i//4)*400
    b += photo(x, y, 250, 380, img(f, 520, 72))
b += '<div class="big" style="left:120px;top:250px;font-size:260px">88</div>'
b += '<div class="t" style="left:128px;top:520px;font-size:40px;font-weight:800">content projects<br>in 30 days</div>'
b += '<div class="big" style="left:120px;top:700px;font-size:88px;color:#FF5F15">23,598</div>'
b += '<div class="cap" style="left:124px;top:800px">views on the Monsoor Facebook page</div>'
S.append(slide(4, "Content · 11 Nov – 10 Dec", "", b))

# 5 BRAND IN THE REAL WORLD -----------------------------------------------
b = photo(120, 290, 1080, 380, img("made-display-board.png", 1500), "6 m yard display board", "gh")
b += photo(120, 700, 1080, 260, img("made-facebook-cover.png", 1500), "Facebook cover", "gh")
b += photo(1240, 290, 560, 670, img("made-flyer-back-categories.png", 800), "C-HR flyer · back", "gh", "top")
S.append(slide(5, "Brand", "One look, everywhere a buyer meets us.", b))

# 6 WEBSITES --------------------------------------------------------------
b = browser(120, 280, 1000, 620, img("now-aureus-website.jpg", 1400), "Aureus · live")
b += browser(1160, 280, 640, 400, img("now-monsoor-website.jpg", 1000), "Monsoor · live")
b += '<div class="ph" style="left:1160px;top:710px;width:310px;height:190px">Admin dashboard<br><span style="font-size:16px;color:#AEB8C8">screenshot · D1</span></div>'
b += '<div class="ph" style="left:1490px;top:710px;width:310px;height:190px">Price estimator<br><span style="font-size:16px;color:#AEB8C8">screenshot · D5</span></div>'
b += '<div class="cap" style="left:120px;top:930px;width:1680px;font-size:24px">Next: <b>360° photos</b> of every car · <b>AI chatbot</b> on both sites</div>'
S.append(slide(6, "Websites &amp; systems", "Websites that take bookings, not just visits.", b))

# 7 SEARCH ----------------------------------------------------------------
b = browser(120, 280, 900, 620, img("now-aureus-blog.jpg", 1300), "SEO blogs · live")
chips = ["Google Analytics", "Search Console", "Keyword research", "AI search (AEO)"]
for i, c in enumerate(chips):
    y = 300 + i*120
    b += f'<div class="card" style="left:1080px;top:{y}px;width:720px;height:96px"></div>'
    b += f'<div class="abs" style="left:1110px;top:{y+28}px;width:40px;height:40px;border-radius:50%;background:#FF5F15;color:#0A1B33;font-weight:900;font-size:24px;text-align:center;line-height:40px">✓</div>'
    b += f'<div class="t" style="left:1176px;top:{y+30}px">{c}</div>'
b += '<div class="cap" style="left:1080px;top:800px;width:720px;font-size:24px">Monsoor pages are written and go live with the new site.</div>'
S.append(slide(7, "Search · SEO &amp; AEO", "Found by buyers who are already looking.", b))

# 8 ADS -------------------------------------------------------------------
ads = [("made-chr-flyer.png", "C-HR Hybrid pre-booking", "from $25,990 + stamp duty", "top", None),
       ("made-flyer-back-categories.png", "Cars under $5k", "budget buyers · first cars", "center;object-fit:contain", (0.03,0.695,0.42,0.845)),
       ("made-flyer-back-categories.png", "SUVs under $10k", "families on a budget", "center;object-fit:contain", (0.03,0.505,0.42,0.655))]
b = ""
for i, (f, t, s, pos, cr) in enumerate(ads):
    x = 120 + i*570
    b += photo(x, 280, 530, 470, img(f, 1000, crop=cr), f"Campaign {i+1}", "or", pos)
    b += f'<div class="t" style="left:{x}px;top:780px;font-size:34px;font-weight:800">{t}</div>'
    b += f'<div class="cap" style="left:{x}px;top:830px">{s}</div>'
b += '<div class="cap" style="left:120px;top:900px;width:1680px;font-size:22px">Facebook + Instagram · Perth · 7 am–9 pm · instant forms + Messenger · real prices only</div>'
S.append(slide(8, "Paid ads · Meta", "Three campaigns, three reasons to act now.", b))

# 9 LEAD FLOW -------------------------------------------------------------
steps = [("See", "Ads, reels,\nGoogle, flyers"), ("Ask", "Form, chat,\ncall, WhatsApp"), ("Log", "Dashboard /\nCRM"),
         ("Reply", "Within the\nhour"), ("Drive", "Test drive,\nfinance"), ("Buy", "Deposit,\nhandover"), ("Review", "Google review,\nreferral")]
b = '<div class="abs" style="left:200px;top:468px;width:1520px;height:4px;background:linear-gradient(90deg,#FF5F15,rgba(255,95,21,.4))"></div>'
for i, (t, s) in enumerate(steps):
    x = 160 + i*255
    b += f'<div class="num" style="left:{x}px;top:432px;{"background:#FF5F15;color:#0A1B33" if i==6 else ""}">{i+1}</div>'
    b += f'<div class="t" style="left:{x-40}px;top:540px;width:156px;text-align:center;font-size:34px;font-weight:800">{t}</div>'
    b += f'<div class="cap" style="left:{x-50}px;top:600px;width:176px;text-align:center;font-size:20px">{s.replace(chr(10), "<br>")}</div>'
b += '<div class="cap" style="left:120px;top:820px;width:1680px;text-align:center;font-size:26px">Every week: <b>more budget to what sells cars</b>, switch off what doesn\'t.</div>'
S.append(slide(9, "The lead flow · live in the next few days", "From first view to five-star review.", b))

# 10 SALES ----------------------------------------------------------------
b = '<div class="big" style="left:110px;top:300px;font-size:420px;color:#FF5F15">15</div>'
b += '<div class="t" style="left:130px;top:720px;font-size:44px;font-weight:800">minutes to reply</div>'
b += '<div class="cap" style="left:130px;top:785px;width:700px">The first dealer to call back usually wins.</div>'
acts = [("Qualify", "budget · car · timing · trade-in"), ("Follow up", "day 1 · day 3 · day 7"), ("Feed back", "which ads bring real buyers"), ("Ask", "a Google review at every handover")]
for i, (t, s) in enumerate(acts):
    y = 300 + i*150
    b += f'<div class="card" style="left:960px;top:{y}px;width:840px;height:128px"></div>'
    b += f'<div class="abs" style="left:990px;top:{y+30}px;font-weight:900;font-size:56px;color:#FF5F15;line-height:1">0{i+1}</div>'
    b += f'<div class="t" style="left:1100px;top:{y+28}px;font-size:32px">{t}</div>'
    b += f'<div class="cap" style="left:1100px;top:{y+72}px;font-size:22px">{s}</div>'
S.append(slide(10, "Sales · Alex", "Ads start the conversation. Sales closes it.", b))

# 11 KPIs -----------------------------------------------------------------
kp = [("Leads / week", "by source"), ("Cost per lead", "and per sale"), ("Reply time", "lead → first reply"), ("Lead → drive → sale", "conversion"),
      ("Google actions", "calls · directions · clicks"), ("Website", "enquiries · estimator · chat"), ("Reviews", "per month")]
b = ""
for i, (t, s) in enumerate(kp):
    x = 120 + (i % 4)*425; y = 300 + (i//4)*290
    b += f'<div class="card" style="left:{x}px;top:{y}px;width:395px;height:260px"></div>'
    b += f'<div class="t" style="left:{x+36}px;top:{y+60}px;width:330px;font-size:32px;font-weight:800">{t}</div>'
    b += f'<div class="cap" style="left:{x+36}px;top:{y+160}px;width:330px;font-size:22px">{s}</div>'
x, y = 120+3*425, 590
b += f'<div class="abs" style="left:{x}px;top:{y}px;width:395px;height:260px;border-radius:22px;background:#FF5F15"></div>'
b += f'<div class="abs" style="left:{x+36}px;top:{y+36}px;font-weight:700;font-size:18px;letter-spacing:3px;color:#0A1B33">BASELINE TO BEAT</div>'
b += f'<div class="big" style="left:{x+36}px;top:{y+80}px;font-size:96px;color:#0A1B33">4 + 6</div>'
b += f'<div class="abs" style="left:{x+36}px;top:{y+190}px;font-size:22px;color:#0A1B33;font-weight:600">calls + enquiries a day</div>'
S.append(slide(11, "How we measure", "Enquiries, test drives, cars sold. Not likes.", b))

# 12 ROADMAP --------------------------------------------------------------
rm = [("This week", "Ads live · flow end to end · first traced leads"), ("January", "New Monsoor site · C-HRs land · 3 yard videos a week"),
      ("Feb – Apr", "360° photos · AI chatbot · weekly blogs · Google leads"), ("Always", "Weekly report · Director approves spend")]
b = '<div class="abs" style="left:120px;top:440px;width:1680px;height:4px;background:rgba(247,245,242,.2)"></div>'
for i, (t, s) in enumerate(rm):
    x = 120 + i*425
    b += f'<div class="abs" style="left:{x}px;top:418px;width:48px;height:48px;border-radius:50%;border:4px solid #FF5F15;background:{"#FF5F15" if i==0 else "#0A1B33"}"></div>'
    b += f'<div class="t" style="left:{x}px;top:510px;font-size:40px;font-weight:900;color:{"#FF5F15" if i==0 else "#F7F5F2"}">{t}</div>'
    b += f'<div class="cap" style="left:{x}px;top:580px;width:380px;font-size:26px">{s}</div>'
S.append(slide(12, "Roadmap", "Foundations done. Now we scale what works.", b))

# 13 CLOSE ----------------------------------------------------------------
asks = [("Director", "approve budgets · confirm stock"), ("Alex", "own every lead"), ("Yard", "photo-ready cars · weekly videos"), ("Everyone", "ask for the review")]
b = ""
for i, (t, s) in enumerate(asks):
    x = 120 + i*425
    b += f'<div class="card" style="left:{x}px;top:330px;width:395px;height:260px"></div>'
    b += f'<div class="abs" style="left:{x+36}px;top:330px;width:80px;height:6px;background:#FF5F15"></div>'
    b += f'<div class="t" style="left:{x+36}px;top:380px;font-size:38px;font-weight:800">{t}</div>'
    b += f'<div class="cap" style="left:{x+36}px;top:450px;width:330px">{s}</div>'
b += '<div class="abs" style="left:120px;top:680px;font-weight:900;font-size:80px;color:#FF5F15">Questions?</div>'
b += '<div class="cap" style="left:120px;top:810px;width:1680px;font-size:22px">Monsoor Motors · 530 Albany Highway, Victoria Park WA 6100 · 0434 137 393 · monsoormotors.com.au · MV Dealership Licence MD32748</div>'
S.append(slide(13, "One team, one flow", "Let's turn attention into sales.", b))

html = f'''<!DOCTYPE html><html lang="en-AU"><head><meta charset="utf-8">
<meta name="hz:slide-selector" content=".slide">
<title>Monsoor Motors · Digital Growth Briefing · 21 Dec 2026</title>
<link rel="stylesheet" href="https://use.typekit.net/ebe5tkq.css">
<style>{CSS}
@page{{size:1920px 1080px;margin:0}}
@media print{{body{{background:none}}.slide{{margin:0;page-break-after:always}}}}
</style></head><body>
{"".join(S)}
</body></html>'''
(HERE / "deck-visual.html").write_text(html)
print("slides", len(S), "bytes", len(html))
