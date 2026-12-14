import subprocess,os
F=[
("n_presenter.png","","G'day from Monsoor Motors, Victoria Park."),
("base_wide.jpg","PRE-ORDER FROM<br><big>$25,990</big> + STAMP DUTY","Three C-HR Hybrids are on their way."),
("kf04.png","MODE-NERO<br>101,000 KM · <o>$25,990</o>","The Mode-Nero…"),
("kf03.png","MODE-NERO<br>101,000 KM · <o>$25,990</o>",""),
("kf05.png","C-HR G · PEARL<br>44,000 KM · <o>$28,990</o>","…the G in pearl…"),
("kf06.png","C-HR G · PEARL<br>44,000 KM · <o>$28,990</o>",""),
("kf09.png","MODE-BRUNO<br>106,000 KM · <o>$26,990</o>","…and the Bruno."),
("kf07.png","MODE-BRUNO<br>106,000 KM · <o>$26,990</o>",""),
("kf02.png","1.8 HYBRID · PUSH START","All 1.8 hybrids, push start…"),
("kf08.png","RADAR CRUISE · HALF-LEATHER","…radar cruise and half-leather."),
("kf10.png","<o>1</o> PICK YOUR C-HR<br><o>2</o> DEPOSIT LOCKS YOUR PRICE<br><o>3</o> FINANCE AVAILABLE*","Pick yours, put a deposit down, and your price is locked."),
("n_japan.png","SOURCED IN JAPAN","We source them in Japan…"),
("n_ship.png","JAPAN → PERTH<br>LANDED IN <o>[X] WEEKS</o>","…ship them to Perth…"),
("n_handover.png","HANDED OVER AT<br>530 ALBANY HWY","…and hand them over right here."),
("base_tight.jpg","PRICE RISES<br><o>ON ARRIVAL</o>","The price goes up when they land."),
("END","",""),
]
css="""@font-face{font-family:M;src:url(Montserrat-Variable.ttf);font-weight:100 900}*{margin:0;padding:0}
body{width:1080px;height:1920px;overflow:hidden;font-family:M;color:#F7F5F2;background:#000;position:relative}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.45) 0,rgba(0,0,0,0) 30%,rgba(0,0,0,0) 62%,rgba(0,0,0,.55) 100%)}
.t{position:absolute;top:300px;left:0;right:0;text-align:center;font-size:34px;font-weight:700;letter-spacing:.22em;padding-left:.22em;line-height:1.55;text-shadow:0 2px 18px rgba(0,0,0,.6)}
.t big{font-size:62px;letter-spacing:.08em} o{color:#FF5F15}
.sub{position:absolute;bottom:430px;left:90px;right:90px;text-align:center;font-size:36px;font-weight:600;line-height:1.3;text-shadow:0 2px 14px rgba(0,0,0,.8)}"""
open('f.css','w').write(css)
for i,(img,txt,sub) in enumerate(F,1):
    if img=="END":
        h=f"""<html><head><link rel=stylesheet href=f.css></head><body style="background:#0F2747"><img src=logo.png style="position:absolute;left:390px;top:640px;width:300px">
<div class=t style="top:960px;font-size:40px">WHICH ONE'S YOURS?</div><div class=t style="top:1030px;font-size:24px;opacity:.85">COMMENT G · BRUNO · NERO</div>
<div class=t style="top:1090px;font-size:48px"><o>0434 137 393</o></div><div class=t style="top:1175px;font-size:20px;opacity:.7">530 ALBANY HWY · VICTORIA PARK</div>
<div class=sub>Which one's yours? Comment, or give us a call.</div></body></html>"""
    else:
        h=f"""<html><head><link rel=stylesheet href=f.css></head><body><div class=bg style="background-image:url({img})"></div><div class=sh></div>
<div class=t>{txt}</div>{f'<div class=sub>{sub}</div>' if sub else ''}</body></html>"""
    open(f'p{i:02d}.html','w').write(h)
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome","--headless=new","--disable-gpu","--hide-scrollbars","--allow-file-access-from-files","--window-size=1080,1920","--virtual-time-budget=3000",f"--screenshot={os.getcwd()}/p{i:02d}.png",f"file://{os.getcwd()}/p{i:02d}.html"],capture_output=True)
from PIL import Image
for i in range(1,17): Image.open(f'p{i:02d}.png').convert('RGB').resize((540,960),Image.LANCZOS).save(f's{i:02d}.jpg',quality=88)
s=Image.new('RGB',(8*270,2*480))
for i in range(16): s.paste(Image.open(f's{i+1:02d}.jpg').resize((270,480)),((i%8)*270,(i//8)*480))
s.save('contact.jpg',quality=85)
