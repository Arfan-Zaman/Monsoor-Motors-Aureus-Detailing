"""Car Smarts E02: the $2 PPSR check (animated reel). Facts checked 11 Dec 2026 on ppsr.gov.au/carcheck."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from art import tick, cross, row, CAR, SHARE

META = dict(code="E02", title="The $2 check before you pay for a used car", out="E02-PPSR-Check-Reel.mp4")
SCENES = [
    dict(say="About to pay a private seller for a used car?", kicker="Buying a used car?", head="About to pay a <b>private seller?</b>",
         art='<div class=paper><div class="mono grey" style="position:absolute;left:54px;top:46px;font-size:34px">BANK TRANSFER</div>'
             '<div class=big data-at="0.5" style="position:absolute;left:50px;top:110px;font-size:190px">$12,500</div>'
             '<div data-at="0.9" style="position:absolute;left:54px;top:340px;font-weight:700;font-size:44px">To: private seller</div>'
             '<div class="num fx-pop" data-w="used car" style="position:absolute;right:50px;top:290px">?</div></div>'),
    dict(say="Stop. Do one search first. It's called a P P S R check.", cap="Stop. Do one search first. It's called a PPSR check.",
         kicker="Before you pay", head="Stop. Do <b>one search</b> first.",
         art='<div class=paper><div class="stamp fx-stamp" data-w="Stop" style="position:absolute;left:54px;top:40px">STOP</div>'
             '<div class=fx-wipe data-w="one search" style="position:absolute;left:54px;right:54px;top:226px;height:104px;border:6px solid #0F2747;border-radius:60px;'
             'display:flex;align-items:center;padding:0 40px;font-weight:800;font-size:50px">ppsr.gov.au</div>'
             '<div class="pill fx-pop" data-w="P P S R" style="position:absolute;left:54px;top:356px;font-size:46px">PPSR check</div></div>'),
    dict(say="It costs two dollars on the official government website.", kicker="The cost", head="It costs <b>$2</b>",
         art='<div class=paper><div class="big fx-pop" data-w="two dollars" style="position:absolute;left:60px;top:50px;font-size:330px;color:#FF5F15">$2</div>'
             '<div data-w="official" style="position:absolute;left:520px;top:120px;font-weight:900;font-size:60px;line-height:1.1">ppsr<br>.gov.au</div>'
             '<div data-w="government" class=grey style="position:absolute;left:520px;top:290px;font-weight:700;font-size:34px;line-height:1.25">The official<br>government site</div></div>'),
    dict(say="It tells you if there is money owing on the car. It may also show if the car was written off, or stolen.",
         kicker="What you learn", head="What it <b>shows</b>",
         art='<div class=paper>' + row(30, "Money owing on the car", "money owing") + row(178, "Written off", "written off")
             + row(326, "Recorded as stolen", "stolen") + '</div>'),
    dict(say="If money is owing, the car could be repossessed from you, even though you've paid for it.",
         kicker="Why it matters", head="It could be <b>repossessed</b>",
         art='<div class=paper>' + CAR.format(w=470, x=50, y=40) +
             '<div class="pill fx-pop" data-w="money is owing" style="position:absolute;right:50px;top:50px">Money owing</div>'
             '<div class="stamp fx-stamp" data-w="repossessed" style="position:absolute;left:120px;top:150px;font-size:72px">REPOSSESSED</div>'
             '<div data-w="even though" style="position:absolute;left:54px;top:350px;font-weight:800;font-size:46px">Even though you paid for it</div></div>'),
    dict(say="You need the VIN, not the number plate. Search on the day you buy.", kicker="How to do it", head="Use the <b>VIN.</b> Search on the day.",
         art='<div class=paper><div class="mono grey" data-w="VIN" style="position:absolute;left:54px;top:40px;font-size:34px">VIN · 17 CHARACTERS</div>'
             '<div class="mono fx-wipe" data-w="VIN" style="position:absolute;left:54px;top:92px;font-size:62px">JT1AB23C4D5678901</div>'
             '<div data-w="not the number plate" style="position:absolute;left:54px;top:210px;display:flex;align-items:center;gap:26px;font-weight:800;font-size:44px" class=grey>'
             '<span style="border:6px solid #0F274766;border-radius:14px;padding:6px 22px;text-decoration:line-through">1ABC 234</span>Not the number plate</div>'
             '<div class="pill fx-pop" data-w="Search on the day" style="position:absolute;left:54px;top:340px;background:#FF5F15;font-size:44px">Search on the day you buy</div></div>'),
    dict(say="It won't show the odometer reading, or who owned the car. So still get it inspected.", kicker="The limits", head="What it <b>won't</b> show",
         art='<div class=paper>' + row(30, "Odometer reading", "odometer", cross) + row(178, "Who owned the car", "who owned", cross)
             + '<div class="pill fx-pop" data-w="So still" style="position:absolute;left:54px;top:340px;background:#FF5F15;font-size:46px">Still get it inspected</div></div>'),
    dict(say="Two dollars. One search. Send this to a friend who's buying a car.", kicker="Remember", head="<b>$2.</b> One search.",
         art='<div class=paper><div class="big fx-pop" data-w="Two dollars" style="position:absolute;left:60px;top:40px;font-size:230px;color:#FF5F15">$2</div>'
             '<div class="big fx-pop" data-w="One search" style="position:absolute;left:430px;top:86px;font-size:92px;letter-spacing:-2px">One<br>search</div>'
             + SHARE.format(cue="Send this", x=54, y=340) + '</div>'),
]
