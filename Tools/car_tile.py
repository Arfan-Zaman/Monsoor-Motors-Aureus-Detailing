"""Car tile for flyers/stock lists: places one cut-out car whole on a soft studio backdrop
(wall + floor + contact shadow), 1140x600. Needs <name>_src.png and <name>_mask.png
(mask from: swiftc -O Tools/car_cutout.swift -o car_cutout; ./car_cutout in.png mask.png).
Edit S (working folder) before running:  python -I Tools/car_tile.py hiace,mg,...
Used for the C-HR flyer back page (17 Dec 2026). Blur plates afterwards.
"""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops
S="/private/tmp/claude-501/s/064050956630/scratchpad"
W,H=1140,600
def backdrop():
    bg=Image.new("RGB",(W,H)); d=ImageDraw.Draw(bg)
    for y in range(H):  # wall -> floor
        t=y/H
        if t<0.62: c=tuple(int(a+(b-a)*(t/0.62)) for a,b in zip((236,238,241),(214,218,224)))
        else: c=tuple(int(a+(b-a)*((t-0.62)/0.38)) for a,b in zip((200,205,212),(226,229,233)))
        d.line([(0,y),(W,y)],fill=c)
    glow=Image.new("L",(W,H),0); ImageDraw.Draw(glow).ellipse([W*0.1,-H*0.3,W*0.9,H*0.75],fill=90)
    bg=Image.composite(Image.new("RGB",(W,H),(250,250,251)),bg,glow.filter(ImageFilter.GaussianBlur(120)))
    return bg
BOTTOM={'asx'}
def compose(k, out, crop=None):
    src=Image.open(f"{S}/cut/{k}_src.png").convert("RGB"); m=Image.open(f"{S}/cut/{k}_mask.png").convert("L").resize(src.size)
    m=m.point(lambda v:255 if v>128 else int(v*1.6))
    import numpy as np
    from scipy import ndimage
    a=np.array(m)>100
    op=ndimage.binary_opening(a,structure=np.ones((9,9)))
    lab,n=ndimage.label(op)
    if n>1:
        sizes=ndimage.sum(op,lab,range(1,n+1)); keep=lab==(int(np.argmax(sizes))+1)
        keep=ndimage.binary_dilation(keep,iterations=6)
        m=Image.fromarray((np.array(m)*keep).astype("uint8"))
    # trim thin poles/flags above the roof: rows narrower than 6% of the car's width
    arr=np.array(m); rows=(arr>100).sum(1); bbw=((arr>100).sum(0)>0).sum()
    for y in range(arr.shape[0]):
        if rows[y]==0: continue
        if rows[y] < 0.06*bbw: arr[y,:]=0
        else: break
    m=Image.fromarray(arr).filter(ImageFilter.GaussianBlur(1.2))
    bb=m.point(lambda v:255 if v>60 else 0).getbbox()
    car=src.crop(bb); cm=m.crop(bb)
    sc=min(W*0.92/car.width, H*0.84/car.height)
    car=car.resize((int(car.width*sc),int(car.height*sc)),Image.LANCZOS); cm=cm.resize(car.size,Image.LANCZOS)
    if k in BOTTOM:
        sc2=min(W*0.92/ (car.width/sc), H*0.92/(car.height/sc)); car=src.crop(bb); cm=m.crop(bb)
        car=car.resize((int(car.width*sc2),int(car.height*sc2)),Image.LANCZOS); cm=cm.resize(car.size,Image.LANCZOS)
        bg=backdrop(); x=(W-car.width)//2; y=H-car.height; bg.paste(car,(x,y),cm); bg.save(out,quality=93); return
    bg=backdrop(); x=(W-car.width)//2; base=int(H*0.95); y=base-car.height
    sh=Image.new("L",(W,H),0); sd=ImageDraw.Draw(sh)
    sd.ellipse([x+car.width*0.04,base-26,x+car.width*0.96,base+16],fill=150)
    sh=sh.filter(ImageFilter.GaussianBlur(16))
    bg=Image.composite(Image.new("RGB",(W,H),(120,126,136)),bg,sh)
    contact=Image.new("L",(W,H),0); ImageDraw.Draw(contact).rectangle([x+car.width*0.08,base-8,x+car.width*0.92,base+3],fill=170)
    bg=Image.composite(Image.new("RGB",(W,H),(70,75,85)),bg,contact.filter(ImageFilter.GaussianBlur(7)))
    bg.paste(car,(x,y),cm); bg.save(out,quality=93)
if __name__=="__main__":
    import os
    ks=sys.argv[1].split(",")
    for k in ks: compose(k, f"{S}/cut/{k}_card.jpg")
    tiles=[Image.open(f"{S}/cut/{k}_card.jpg").resize((416,240)) for k in ks]
    sh=Image.new("RGB",(416*5,240*((len(ks)+4)//5)),"white")
    for i,t in enumerate(tiles): sh.paste(t,((i%5)*416,(i//5)*240))
    sh.save(S+"/cutsheet.jpg",quality=85)
