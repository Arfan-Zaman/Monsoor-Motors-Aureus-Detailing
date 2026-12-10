"""Car Smarts E04: before you sign in WA (animated reel). Facts checked 11 Dec 2026 on
consumerprotection.wa.gov.au/buying-used-car and ppsr.gov.au/carcheck."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from art import tick, row, SIGN, SHARE

META = dict(code="E04", title="Before you sign: no cooling-off period in WA", out="E04-Before-You-Sign-Reel.mp4")
LINES = "".join(f'<div style="position:absolute;left:54px;top:{y}px;width:{w}px;height:16px;border-radius:8px;background:#0F274726"></div>'
                for y, w in [(110, 760), (156, 820), (202, 640), (248, 780)])


def step(n, title, cue, extra):
    return (f'<div class=paper><div class="num fx-pop" data-at="0.25" style="position:absolute;left:54px;top:50px">{n}</div>'
            f'<div data-w="{cue}" style="position:absolute;left:240px;right:40px;top:58px;font-weight:900;font-size:62px;line-height:1.08">{title}</div>{extra}</div>')


SCENES = [
    dict(say="In Western Australia, there is no cooling-off period when you buy a car.", kicker="Buying a car in WA", head="<b>No</b> cooling-off period",
         art='<div class=paper><div class="mono grey" style="position:absolute;left:54px;top:44px;font-size:34px">CONTRACT TO BUY A VEHICLE</div>' + LINES +
             '<div class="stamp fx-stamp" data-w="no cooling-off" style="position:absolute;left:70px;top:296px;font-size:66px">NO COOLING-OFF</div></div>'),
    dict(say="Once you sign, changing your mind can cost you. So do three things first.", kicker="Before you sign", head="Do <b>3 things</b> first",
         art='<div class=paper>' + SIGN.format(w=420, x=54, y=40, cue="Once you sign") +
             '<div data-w="changing your mind" style="position:absolute;left:54px;top:190px;font-weight:800;font-size:48px">Changing your mind can cost you</div>'
             '<div class="num fx-pop" data-w="three things" style="position:absolute;left:54px;top:290px">3</div>'
             '<div data-w="three things" style="position:absolute;left:240px;top:322px;font-weight:900;font-size:58px">things to do first</div></div>'),
    dict(say="One. Run the two dollar P P S R check, to see if money is owing on the car.", cap="One. Run the two dollar PPSR check, to see if money is owing on the car.",
         kicker="Step 1", head="Run the <b>PPSR check</b>",
         art=step(1, "$2 at ppsr.gov.au", "two dollar", row(300, "Is money owing on the car?", "money is owing", size=46))),
    dict(say="Two. Pay a qualified mechanic to inspect the car before you buy.", kicker="Step 2", head="Get it <b>inspected</b>",
         art=step(2, "A qualified mechanic", "qualified mechanic",
                  '<div class="pill fx-pop" data-w="before you buy" style="position:absolute;left:54px;top:320px;background:#FF5F15;font-size:46px">Before you buy, not after</div>')),
    dict(say="Three. Read the whole contract. Only sign when you are sure.", kicker="Step 3", head="Read the <b>whole contract</b>",
         art=step(3, "Every page, every line", "Read the whole",
                  '<div class="pill fx-pop" data-w="Only sign" style="position:absolute;left:54px;top:320px;background:#FF5F15;font-size:46px">Only sign when you are sure</div>')),
    dict(say="Buying privately? There is no statutory warranty. A licensed dealer can only sell cars with no money owing.",
         kicker="Good to know", head="Private or <b>dealer?</b>",
         art='<div class=paper><div data-at="0.3" style="position:absolute;left:54px;top:44px;font-weight:800;font-size:36px;letter-spacing:4px" class=grey>PRIVATE SALE</div>'
             '<div data-w="no statutory warranty" style="position:absolute;left:54px;top:96px;font-weight:900;font-size:54px">No statutory warranty</div>'
             '<div style="position:absolute;left:54px;right:54px;top:222px;height:4px;background:#0F27471f"></div>'
             '<div data-w="A licensed dealer" style="position:absolute;left:54px;top:256px;font-weight:800;font-size:36px;letter-spacing:4px;color:#FF5F15">LICENSED DEALER</div>'
             '<div data-w="can only sell" style="position:absolute;left:54px;top:308px;font-weight:900;font-size:54px;line-height:1.1">Can only sell cars with no money owing</div></div>'),
    dict(say="Take your time. Then sign. Send this to someone who's buying a car.", kicker="Remember", head="Take your time. <b>Then sign.</b>",
         art='<div class=paper>' + SIGN.format(w=560, x=54, y=50, cue="Then sign") + SHARE.format(cue="Send this", x=54, y=320) + '</div>'),
]
