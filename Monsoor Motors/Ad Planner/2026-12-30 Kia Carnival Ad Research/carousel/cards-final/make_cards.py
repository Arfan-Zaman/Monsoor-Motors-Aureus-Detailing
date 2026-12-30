"""Kia Carnival carousel: seven photo cards, one headline and one small line each. Usage: python -I make_cards.py"""
import os,numpy as np
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__));P=H+'/../final-8-4k/';K=H+'/../../../../Brand Kit/';S=2;W=1080*S
NAVY=(15,39,71);ORANGE=(255,95,21);WARM=(247,245,242)
def font(px,w):
    f=ImageFont.truetype(K+'00 Fonts/Montserrat-Variable.ttf',px*S);f.set_variation_by_axes([w]);return f
# photo, headline parts (text, colour, size), small line, strip start (0-1)
C=[('1-front-three-quarter',[('8 seats. ',WARM,80),('$16,980',ORANGE,80),('  + stamp duty',WARM,31)],'2018 Kia Carnival S',.70),
('4-sliding-door',[('Wide doors. Easy in.',WARM,72)],'Sliding doors on both sides',.70),
('5-three-rows',[('Three rows. Everyone fits.',WARM,64)],'8 seats, one car',.70),
('6-boot',[('Still room for the bags.',WARM,68)],'Deep boot behind the third row',.72),
('7-dashboard',[('Automatic. 3.3L V6.',WARM,72)],'Petrol, 144,399 km',.70),
('2-front',[('Flexible payment options.',WARM,66)],'Ask us what suits you',.70),
('8-rear',[('See it in Victoria Park.',WARM,72)],'6-month warranty, parts and labour',.68)]
logo=Image.open(K+'01 Logo/Monsoor-Logo-Horizontal-White-1600.png').convert('RGBA');logo=logo.crop(logo.getbbox())
def go(a):
    i,(n,head,sub,top)=a
    im=Image.open(P+n+'.jpg').convert('RGB').resize((W,W),Image.LANCZOS);A=np.asarray(im).astype('float32')
    u={1:34,7:92}.get(i,0)*S     # lift the photo so the text clears the wheels; the space below is under the navy fade
    if u:A=np.concatenate([A[u:],A[-u:][::-1]])
    t=np.clip((np.arange(W)/W-top)/(.90-top),0,1);t=(t*t*(3-2*t)*.90)[:,None,None];im=Image.fromarray((A*(1-t)+np.float32(NAVY)*t).round().astype('uint8'))
    d=ImageDraw.Draw(im);x=60*S;last=i==7;base=(918 if last else 960)*S
    w=sum(d.textlength(s,font=font(z,800 if z>40 else 600)) for s,_,z in head);assert w<=960*S,(n,w/S)
    for s,c,z in head:f=font(z,800 if z>40 else 600);d.text((x,base),s,font=f,fill=c,anchor='ls');x+=d.textlength(s,font=f)
    d.text((60*S,base+54*S),sub,font=font(32,600),fill=WARM,anchor='ls')
    if last:d.text((60*S,base+104*S),'0434 137 393',font=font(38,800),fill=ORANGE,anchor='ls');d.text((334*S,base+104*S),'530 Albany Highway  |  MD32748',font=font(23,500),fill=WARM,anchor='ls')
    lw=196*S;l=logo.resize((lw,round(logo.height*lw/logo.width)),Image.LANCZOS);im.paste(l,(W-60*S-lw,base+54*S-l.height+4*S),l)
    im.save(f'{H}/card-{i}.jpg',quality=93,subsampling=0);return im.resize((520,520),Image.LANCZOS)
with ThreadPoolExecutor(4) as p:T=list(p.map(go,enumerate(C,1)))
s=Image.new('RGB',(2130,1070),'white')
for k,t in enumerate(T):s.paste(t,(10+k%4*530,10+k//4*530))
s.save(H+'/preview-all-7.jpg',quality=93)
