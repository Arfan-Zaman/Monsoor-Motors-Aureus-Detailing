"""Finish the 2026 -> 2027 New Year videos: brand type, logo, confetti or bubbles, music and sound. 1080x1350, 30 fps.
/opt/miniconda3/bin/python -I Tools/new_year_video.py monsoor|aureus FRAMES_DIR OUT.mp4 [SOUND_FROM.mp4] [--still T out.png]
monsoor frames come from Tools/yard_2026_to_2027.py; aureus frames are the upscaled wash clip (1080x1440 PNGs, 24 fps, from Tools/upscale_clip_hd.py)."""
import sys, subprocess, pathlib, tempfile, glob, math
import numpy as np
from PIL import Image, ImageDraw
R=pathlib.Path(__file__).resolve().parents[1]; uri=lambda p: pathlib.Path(p).as_uri(); W,H,FPS,SR=1080,1350,30,48000
MUS=R/"Monsoor Motors/Brand Kit/03 Video/Music/2026-12-13 CC0 Freesound/Commercial-Music-I-Guess_Seth_Makes_Sounds_CC0.mp3"
B={"monsoor":dict(T=14.0,hit=9.8,bye=(.35,4.9),by="SEE YA, 2026!",hy=1006,line="IMPORT · BUY · SELL",acc="#FF5F15",logo=R/"Monsoor Motors/Brand Kit/01 Logo/Monsoor-Logo-White.png",lw=370,lt=34,sub="",
     hours="Mon–Fri 8am–6pm<br>Wed till 7pm · Sat 8am–1pm",site="monsoormotors.com.au<br>530 Albany Hwy, Victoria Park",cols=["#FF5F15","#F7F5F2","#FF5F15","#F7F5F2"]),
   "aureus":dict(T=9.5,hit=5.7,bye=(.15,2.3),by="TIME TO WASH OFF 2026",hy=1040,line="CAR DETAILING IN PERTH",acc="#00A8A8",logo=R/"Aureus Detailing/02 Logo/PNG/aureus-stacked-3d-chrome.png",lw=270,lt=10,sub="by Monsoor Motors Pty Ltd",
     hours="Mon–Sat<br>8:30am–6pm",site="aureusdetailing.com.au<br>Mobile or workshop",cols=[])}
a=sys.argv[1:]; still=None
if "--still" in a: i=a.index("--still"); still=(float(a[i+1]),a[i+2]); a=a[:i]
n,src,out=a[:3]; FPS=24 if n=="aureus" else 30; snd=a[3] if len(a)>3 else None; b=B[n]; NF=int(b["T"]*FPS); hit=b["hit"]
ss=lambda x: np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
def back(x): x=min(max(x,0),1)-1; return 1+2.2*x**3+1.2*x**2
tmp=pathlib.Path(tempfile.mkdtemp())
def layer(name,body):
    h=tmp/f"{name}.html"; p=tmp/f"{name}.png"
    h.write_text(f"""<meta charset=utf-8><style>@font-face{{font-family:M;src:url('{uri(R/'Monsoor Motors/Brand Kit/00 Fonts/Montserrat-Variable.ttf')}');font-weight:100 900}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:M;color:#F7F5F2;text-align:center}}body>*{{position:absolute;left:0;width:1080px}}
h1{{top:{b['hy']}px;font-weight:800;font-size:96px;letter-spacing:-2px;line-height:1;white-space:nowrap}}h2{{top:{b['hy']+22}px;font-weight:800;font-size:{74 if n=='aureus' else 84}px;letter-spacing:-2px;line-height:1;white-space:nowrap}}
.l{{top:{b['hy']+109}px;font-weight:700;font-size:26px;letter-spacing:7px;color:{b['acc']};text-indent:7px}}
.f{{left:70px;width:940px;bottom:40px;border-top:1px solid rgba(247,245,242,.28);padding-top:20px;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;font-weight:500;font-size:21px;line-height:1.4}}
.f :first-child{{text-align:left}}.f :last-child{{text-align:right}}.f b{{font-weight:800;font-size:37px;letter-spacing:-.5px;white-space:nowrap}}.s{{top:{b['lt']+int(b['lw']*.79)}px;font-size:19px;font-weight:600;letter-spacing:.5px}}</style>{body}""")
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome","--headless=new","--allow-file-access-from-files","--hide-scrollbars","--default-background-color=00000000",f"--window-size={W},{H}","--virtual-time-budget=3000",f"--screenshot={p}",uri(h)],check=True,capture_output=True,timeout=60)
    return Image.open(p).convert("RGBA").crop((0,0,W,H))
words=["HAPPY","NEW","YEAR"]
L={"logo":layer("logo",f"<img src='{uri(b['logo'])}' style='width:{b['lw']}px;left:{540-b['lw']/2}px;top:{b['lt']}px'>"+(f"<div class=s>{b['sub']}</div>" if b['sub'] else "")),
   "bye":layer("bye",f"<h2>{b['by']}</h2>"),"line":layer("line",f"<div class=l>{b['line']}</div>"),
   "foot":layer("foot",f"<div class=f><div>{b['hours']}</div><b>0434 137 393</b><div>{b['site']}</div></div>")}
for i,w in enumerate(words): L[f"w{i}"]=layer(f"w{i}","<h1>"+" ".join(f"<span style='opacity:{1 if j==i else 0}'>{x}</span>" for j,x in enumerate(words))+"</h1>")
def put(im,name,al=1,scale=1,dy=0):
    if al<=.003: return
    l=L[name]; x0,y0,x1,y1=l.getbbox(); c=l.crop((x0,y0,x1,y1)); cx,cy=(x0+x1)/2,(y0+y1)/2+dy
    if abs(scale-1)>.002: c=c.resize((max(1,round(c.width*scale)),max(1,round(c.height*scale))),Image.BICUBIC)
    if al<1: c.putalpha(c.getchannel("A").point(lambda v:int(v*al)))
    im.alpha_composite(c,(max(0,round(cx-c.width/2)),max(0,round(cy-c.height/2))))
yy=np.linspace(0,H-1,H)
low=ss((yy-(b["hy"]-110))/190)*.9; top=(1-ss((yy-190)/200))*(.88 if n=="aureus" else 0); navy=np.array([5,16,34.])
rng=np.random.default_rng(27); P=[]
if n=="monsoor":
    for i in range(130): sd=rng.random()<.5; P.append(dict(t=hit+rng.random()*.35,x=-20 if sd else W+20,y=rng.uniform(700,1000),vx=(1 if sd else -1)*rng.uniform(260,1150),vy=-rng.uniform(700,1500),s=rng.uniform(8,17),c=b["cols"][i%4],r=rng.uniform(0,6),w=rng.uniform(4,11)))
else:
    for i in range(34): P.append(dict(t=hit-.6+rng.random()*2.6,x=rng.uniform(40,1040),y=rng.uniform(850,1150),vx=rng.uniform(-30,30),vy=-rng.uniform(110,260),s=rng.uniform(9,34),r=rng.uniform(0,6)))
def fx(im,t):
    o=Image.new("RGBA",(W*2,H*2)); d=ImageDraw.Draw(o); any_=False
    for p in P:
        u=t-p["t"]
        if u<=0: continue
        any_=True
        if n=="monsoor":
            k=1.6; x=p["x"]+p["vx"]*(1-math.exp(-k*u))/k; y=p["y"]+(p["vy"]-560)*(1-math.exp(-k*u))/k+560*u; f=math.cos(p["w"]*u+p["r"]); q=p["r"]+u*2; s=p["s"]
            pts=[(2*(x+math.cos(q)*a*s-math.sin(q)*c*s*.6*f),2*(y+math.sin(q)*a*s+math.cos(q)*c*s*.6*f)) for a,c in((1,1),(1,-1),(-1,-1),(-1,1))]
            al=int(255*min(1,max(0,(985-y)/70)))   # gone before it reaches the headline
            if al: d.polygon(pts,fill=tuple(int(p["c"][j:j+2],16) for j in(1,3,5))+(al,))
        else:
            s=p["s"]*min(1,u*4); x=p["x"]+p["vx"]*u+10*math.sin(u*2+p["r"]); y=p["y"]+p["vy"]*u; al=int(200*min(1,max(0,(y-200)/200)))
            if al<=0: continue
            d.ellipse([2*(x-s),2*(y-s),2*(x+s),2*(y+s)],fill=(200,240,250,al//9),outline=(235,250,255,al),width=3)
            d.arc([2*(x-s*.72),2*(y-s*.72),2*(x+s*.72),2*(y+s*.72)],195,255,fill=(255,255,255,al),width=6)
    if any_: im.alpha_composite(o.resize((W,H),Image.BOX))
files=sorted(glob.glob(src+"/*.png")); base=np.asarray(Image.open(files[0]).convert("RGB")).astype(np.float32); feather=np.clip((np.arange(W)-545)/60,0,1)[None,:,None]
def grade(x):
    x=x/255; x=np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)*1.75
    w=np.clip((x[...,0]-1.9*np.maximum(x[...,1],x[...,2]))/(x[...,0]+1e-6)*4,0,1)[...,None]; x=x*(1+w*np.array([.95,.75,0]))
    x=np.where(x>.7,.7+.3*(1-np.exp(-(x-.7)/.3)),x); x=np.where(x<=.0031308,x*12.92,1.055*np.maximum(x,1e-9)**(1/2.4)-.055)
    return (1-(1-x)*(1-np.array([2,6,14])/255))*255
cache={}
def frame(i):
    j=min(i,len(files)-1)
    if cache.get("j")!=j:
        x=np.asarray(Image.open(files[j]).convert("RGB")).astype(np.float32)
        if n=="monsoor":
            if j: y=base.copy(); cut=int(H*.82)-2; y[:cut]=base[:cut]*(1-feather)+x[:cut]*feather; x=y   # frame 0 is whole, the rest is the right half
            x=grade(x)
        else: x=x[:H]
        cache.update(j=j,x=x)
    t=i/FPS; x=cache["x"]; rev=float(ss((t-hit+.25)/.5)); b0,b1=b["bye"]; by=float(ss((t-b0)/.3)*(1-ss((t-b1)/.35)))
    g=np.clip(low*max(rev,by)+top,0,.95)[:,None,None]
    im=Image.fromarray(np.clip(x*(1-g)+navy*g,0,255).astype(np.uint8)).convert("RGBA")
    fx(im,t); put(im,"logo")
    put(im,"bye",by,.9+.1*back((t-b0)/.4),-10*float(ss((t-b1)/.35)))
    for k in range(3): u=(t-hit-.13*k); put(im,f"w{k}",min(1,max(0,u*8)),.7+.3*back(u/.42))
    put(im,"line",float(ss((t-hit-.55)/.35))); put(im,"foot",float(ss((t-hit-.75)/.4)),1,16*(1-float(ss((t-hit-.75)/.4))))
    return im.convert("RGB")
if still: frame(int(still[0]*FPS)).save(still[1]); sys.exit()
def rd(f,ch=1): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",str(f),"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).copy()
N=int(b["T"]*SR); m=rd(MUS); h=SR//50; e=np.sqrt((m[:len(m)//h*h].reshape(-1,h)**2).mean(1)); drop=next(i for i in range(50*8,len(e)) if e[i:i+10].mean()>.72*e[1000:3000].mean())*h
st=drop-int(hit*SR); mus=np.zeros(N); s0=max(0,-st); seg=m[max(0,st):max(0,st)+N-s0]; mus[s0:s0+len(seg)]=seg; tt=np.arange(N)/SR
mus*=np.clip(tt/.4,0,1)*np.clip((b["T"]-tt)/1.1,0,1)/np.abs(mus).max()*.62*np.where(tt<hit,1.5,1)
sx=np.zeros(N); r2=np.random.default_rng(5)
def noise(t0,d,lo,hi,g):
    k=int(d*SR); f=np.fft.rfft(r2.normal(size=k)); q=np.fft.rfftfreq(k,1/SR); f*=np.exp(-((np.log(q+1)-np.log((lo*hi)**.5))/np.log(hi/lo)*2)**2); z=np.fft.irfft(f,k); z/=np.abs(z).max(); i0=int(t0*SR); z=z*np.sin(np.pi*np.arange(k)/k)**1.5*g; z=z[:N-i0]; sx[i0:i0+len(z)]+=z
if n=="monsoor":
    for i in range(9): noise(1.2+.36*i,1.3,70,700,.10); noise(5.7+.36*i,1.3,70,800,.10)
    for t0 in(9.8,10.1):   # friendly double toot
        k=int(.17*SR); u=np.arange(k)/SR; z=sum(np.sin(2*np.pi*f*h_*u)/h_ for f in(415,523) for h_ in range(1,7))*np.minimum(1,np.minimum(u/.012,(.17-u)/.05)); i0=int(t0*SR); sx[i0:i0+k]+=z*.07
if snd: w=rd(snd)[:N]; w=w/(np.abs(w).max()+1e-6)*.55; w[-SR//2:]*=np.linspace(1,0,SR//2); sx[:len(w)]+=w
mix=np.tanh((mus+sx)*1.1); (tmp/"a.f32").write_bytes(mix.astype(np.float32).tobytes())
ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-f","f32le","-ar",str(SR),"-ac","1","-i",str(tmp/"a.f32"),"-af","loudnorm=I=-14:TP=-1.5:LRA=11","-ar","48000","-ac","2","-c:v","libx264","-crf","16","-preset","medium","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-vf","scale=out_color_matrix=bt709","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
for i in range(NF): ff.stdin.write(frame(i).tobytes())
ff.stdin.close(); ff.wait(); print(out,"music drop",round(drop/SR,2))
