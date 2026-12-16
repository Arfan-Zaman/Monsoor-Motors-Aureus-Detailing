"""Frame a car whole inside its own photo for a 1.9:1 card. Uses the car mask only to find
the car's box; the background stays. If the photo is too narrow/short for the frame, the
edges are extended with a soft blur of the same photo."""
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
S="."  # folder with <name>_src.jpg + <name>_mask.png (mask: Tools/car_cutout.swift)
W,H=1120,700; A=W/H
def bbox(k):
    m=np.array(Image.open(f"{S}/{k}_mask.png").convert("L"))>110
    op=ndimage.binary_opening(m,structure=np.ones((9,9))); lab,n=ndimage.label(op)
    if n>1: op=lab==(int(np.argmax(ndimage.sum(op,lab,range(1,n+1))))+1)
    rows=op.sum(1); bw=(op.sum(0)>0).sum()
    ys=[y for y in range(op.shape[0]) if rows[y]>=0.06*bw]; xs=np.where(op.any(0))[0]
    return xs[0],ys[0],xs[-1],ys[-1]
def frame(k, padx=0.05, pady=0.07, yshift=0.0):
    im=Image.open(f"{S}/{k}_src.jpg").convert("RGB"); iw,ih=im.size
    x0,y0,x1,y1=bbox(k); bw,bh=x1-x0,y1-y0
    cw=bw*(1+2*padx); ch=bh*(1+2*pady)
    if cw/ch<A: cw=ch*A
    else: ch=cw/A
    cx=(x0+x1)/2; cy=(y0+y1)/2+bh*yshift
    L,T=cx-cw/2,cy-ch/2
    # keep inside the photo where possible
    if cw<=iw: L=min(max(L,0),iw-cw)
    if ch<=ih: T=min(max(T,0),ih-ch)
    pad=int(max(0,-L,-T,L+cw-iw,T+ch-ih))+2
    if pad>2:
        a=np.array(im); a=np.pad(a,((pad,pad),(pad,pad),(0,0)),mode="reflect")
        ext=Image.fromarray(a).filter(ImageFilter.GaussianBlur(6))
        fe=Image.new("L",ext.size,0); fe.paste(Image.new("L",im.size,255),(pad,pad)); fe=fe.filter(ImageFilter.GaussianBlur(4))
        big=ext.copy(); big.paste(im,(pad,pad)); im=Image.composite(big,ext,fe); L+=pad; T+=pad
    out=im.crop((int(L),int(T),int(L+cw),int(T+ch))).resize((W,H),Image.LANCZOS)
    out.save(f"{S}/{k}_tile.jpg",quality=93); return pad
if __name__=="__main__":
    ks=sys.argv[1].split(",")
    for k in ks: print(k, "extended" if frame(k)>2 else "")
    tiles=[Image.open(f"{S}/{k}_tile.jpg").resize((320,200)) for k in ks]
    sh=Image.new("RGB",(320*5,200*((len(ks)+4)//5)),"white")
    for i,t in enumerate(tiles): sh.paste(t,((i%5)*320,(i//5)*200))
    sh.save(S+"/../framesheet.jpg",quality=85)
