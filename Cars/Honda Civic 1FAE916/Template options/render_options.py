import sys, subprocess, tempfile, math
from pathlib import Path
sys.path.insert(0,'Tools')
import car_sale_cards_v3 as k
from PIL import Image
C=Path('Cars/Honda Civic 1FAE916/Generated').resolve(); S=Path('/private/tmp/claude-501/s/015640348416/scratchpad/civic')
bg=(C/'01_front34.jpg').as_uri(); cut=(C/'01_front34_cutout.png').as_uri(); logo=k.LOGO.as_uri()
logo_navy=(Path('Brand Kit/01 Logo/Monsoor-Logo-Navy.png').resolve()).as_uri()
N,O,W,DK,MID="#0F2747","#FF5F15","#F7F5F2","#0A1C35","#1B3A66"
def ico(kind,col):
    p={'km':'<path d="M6 34a18 18 0 1 1 36 0"/><path d="M24 34l9-12"/><circle cx="24" cy="34" r="2.5" fill="'+col+'"/>',
       'gear':'<path d="M12 12v24M24 12v24M36 12v12M12 24h24"/><circle cx="12" cy="10" r="3"/><circle cx="24" cy="10" r="3"/><circle cx="36" cy="10" r="3"/><circle cx="12" cy="38" r="3"/><circle cx="24" cy="38" r="3"/>',
       'fuel':'<rect x="9" y="8" width="20" height="32" rx="3"/><path d="M13 18h12M29 16l8 6v14a3 3 0 0 1-6 0v-8h-2"/>',
       'svc':'<path d="M30 8a9 9 0 0 0-8 12L8 34l6 6 14-14a9 9 0 0 0 12-8l-6 4-5-5z"/>'}[kind]
    return f'<svg width="46" height="46" viewBox="0 0 48 48" fill="none" stroke="{col}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
def specs(fg,sub,line):
    items=[('km','183,205','KM'),('gear','Automatic','5 SEATS'),('fuel','4 Cylinder','PETROL'),('svc','Full','SERVICE HISTORY')]
    return '<div class="sp">'+''.join(f'<div style="border-color:{line}">{ico(i,O)}<span><b style="color:{fg}">{v}</b><i style="color:{sub}">{l}</i></span></div>' for i,v,l in items)+'</div>'
base=f"""<!doctype html><meta charset=utf-8><style>@font-face{{font-family:M;src:url('{k.FONT.as_uri()}');font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1350px;overflow:hidden;font-family:M;color:{W};background:{N}}}
.a{{position:absolute}} .ph{{position:absolute;left:0;top:0;width:1080px;height:1350px;object-fit:cover}}
.sp{{position:absolute;left:60px;top:1168px;width:960px;display:grid;grid-template-columns:repeat(4,1fr)}}
.sp div{{display:flex;align-items:center;gap:12px;padding-left:20px;border-left:1px solid}} .sp div:first-child{{padding-left:0;border-left:0}}
.sp b{{display:block;font-weight:800;font-size:27px;line-height:1.1}} .sp i{{font-style:normal;display:block;font-size:12.5px;letter-spacing:2.5px;font-weight:700;margin-top:4px}}
.lab{{font-size:15px;letter-spacing:6px;font-weight:700;color:{O}}}
.foot{{position:absolute;left:60px;right:60px;bottom:34px;font-size:15px;font-weight:500;display:flex;justify-content:space-between}}
</style>"""
foot=lambda col:f'<div class="foot" style="color:{col}"><span>530 Albany Highway, Victoria Park WA 6100</span><span>monsoormotors.com.au · MV Dealer Licence MD32748</span></div>'
def info(fg,sub,line,top=944):
    return f"""<div class="a lab" style="left:60px;top:{top}px">VTi-L · AUTOMATIC SEDAN</div>
<div class=a style="left:56px;top:{top+18}px;font-size:124px;font-weight:900;letter-spacing:-4px;line-height:1.12;color:{fg}">$8,990</div>
<div class=a style="left:62px;top:{top+158}px;font-size:14px;font-weight:500;color:{sub}">Excl. govt charges</div>
<div class="a lab" style="right:60px;top:{top+28}px;text-align:right">CALL OR TEXT<div style="font-size:50px;letter-spacing:-.5px;color:{fg};font-weight:800;margin-top:8px">0434 137 393</div></div>
<div class=a style="left:60px;top:{top+196}px;width:960px;height:0;border-top:3px dashed {O};opacity:.9"></div>
{specs(fg,sub,line)}"""
sh="transform:translateY(-130px)"
# A: Brochure
A=base+f"""<img class=ph src="{bg}" style="{sh}">
<div class=a style="left:0;top:0;width:1080px;height:300px;background:linear-gradient(rgba(10,28,53,.5),rgba(10,28,53,0))"></div>
<div class=a style="left:0;top:156px;width:1080px;text-align:center;font-size:262px;font-weight:800;letter-spacing:6px;line-height:1;color:{W}">CIVIC</div>
<img class=ph src="{cut}" style="{sh}">
<div class=a style="left:0;top:900px;width:1080px;height:450px;background:{N};border-top:8px solid {O}"></div>
<img class=a src="{logo}" style="left:60px;top:44px;height:96px">
<div class=a style="right:60px;top:74px;font-size:22px;letter-spacing:8px;font-weight:700">2007 <span style="color:{O}">HONDA</span></div>
{info(W,'rgba(247,245,242,.7)','rgba(247,245,242,.28)')}{foot('rgba(247,245,242,.75)')}"""
# B: Tacho
ticks=""
cx,cy,R=540,640,470
for i in range(0,81):
    ang=math.radians(-225+i*270/80); big=i%10==0; ln=44 if big else 22
    col=O if i>=68 else ('rgba(247,245,242,.85)' if big else 'rgba(120,160,255,.6)')
    x=cx+R*math.cos(ang); y=cy+R*math.sin(ang)
    ticks+=f'<div class=a style="left:{x:.1f}px;top:{y:.1f}px;width:{ln}px;height:{5 if big else 3}px;background:{col};transform-origin:0 50%;transform:rotate({math.degrees(ang)+180:.2f}deg)"></div>'
    if False:
        nx=cx+(R-84)*math.cos(ang); ny=cy+(R-84)*math.sin(ang)
        ticks+=f'<div class=a style="left:{nx-30:.0f}px;top:{ny-24:.0f}px;width:60px;text-align:center;font-size:40px;font-weight:700;color:rgba(247,245,242,.5)">{i//10}</div>'
B=base+f"""<div class=a style="left:0;top:0;width:1080px;height:1350px;background:radial-gradient(760px 620px at 50% 46%,#22467C,{DK} 72%)"></div>
{ticks}
<div class=a style="left:0;top:880px;width:1080px;height:470px;background:linear-gradient({DK},#071428)"></div>
<div class=a style="left:0;top:178px;width:1080px;text-align:center;font-size:236px;font-weight:900;letter-spacing:2px;line-height:1;color:{W}">CIVIC</div>
<img class=ph src="{cut}" style="transform:translateY(1632px) scaleY(-1);opacity:.2;-webkit-mask-image:linear-gradient(transparent 60%,#000 82%)">
<img class=ph src="{cut}" style="{sh}">
<img class=a src="{logo}" style="left:60px;top:44px;height:96px">
<div class=a style="right:60px;top:74px;font-size:22px;letter-spacing:8px;font-weight:700">2007 <span style="color:{O}">HONDA</span></div>
{info(W,'rgba(247,245,242,.7)','rgba(247,245,242,.28)')}{foot('rgba(247,245,242,.75)')}"""
# C: Showroom window (light)
z="transform:translateY(-130px) scale(1.035);transform-origin:50% 62%"
Cc=base.replace(f"background:{N}}}",f"background:{W}}}",1)+f"""
<div class=a style="left:0;top:150px;width:1080px;text-align:center;font-size:214px;font-weight:900;letter-spacing:4px;line-height:1;color:{N}">CIVIC</div>
<div class=a style="left:60px;top:352px;width:960px;height:540px;border-radius:36px;overflow:hidden;box-shadow:0 30px 60px rgba(10,28,53,.28)"><img class=ph src="{bg}" style="left:-60px;top:-352px;{z}"></div>
<img class=ph src="{cut}" style="{z}">
<div class=a style="left:60px;top:352px;width:14px;height:120px;background:{O};border-radius:36px 0 0 0"></div>
<img class=a src="{logo_navy}" style="left:60px;top:40px;height:104px">
<div class=a style="right:60px;top:74px;font-size:22px;letter-spacing:8px;font-weight:700;color:{N}">2007 <span style="color:{O}">HONDA</span></div>
{info(N,'rgba(15,39,71,.65)','rgba(15,39,71,.22)')}{foot('rgba(15,39,71,.75)')}"""
outs=[]
for n,h in (('A',A),('B',B),('C',Cc)):
    with tempfile.TemporaryDirectory() as td:
        p=Path(td)/'c.html'; p.write_text(h); png=Path(td)/'c.png'
        subprocess.run([k.CHROME,"--headless=new","--disable-gpu","--hide-scrollbars","--allow-file-access-from-files",f"--user-data-dir={td}/p","--force-device-scale-factor=1","--window-size=1080,1350","--virtual-time-budget=3000",f"--screenshot={png}",p.as_uri()],check=True,capture_output=True,timeout=120)
        im=Image.open(png).convert('RGB'); im.save(S/f'opt2_{n}.jpg',quality=92); outs.append(im.resize((640,800),Image.LANCZOS))
shh=Image.new('RGB',(1936,800),'white'); [shh.paste(im,(i*648,0)) for i,im in enumerate(outs)]; shh.save(S/'opts2.jpg',quality=90)
