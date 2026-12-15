import sys
import numpy as np
from PIL import Image, ImageFilter
src,out=sys.argv[1:3]
W,H=2160,3840; F=120
OY={'a':380,'b':400,'c':-50,'d':-100,'f':250,'h':330}
rng=np.random.default_rng(5)
def smooth_row(r,rad): return np.asarray(Image.fromarray(r[None].clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(rad))).astype(np.float32)[0]
for k,oy in OY.items():
    ph=Image.open(f'{src}/{k}.jpg').convert('RGB').resize((2160,2700),Image.LANCZOS)
    P=np.asarray(ph).astype(np.float32); y=oy*2; yb=y+2700
    canvas=np.zeros((H,W,3),np.float32)
    if y>0:
        top=P[0:80]; lum=top.mean(2); g=np.median(top.reshape(-1,3)[lum.reshape(-1)>np.percentile(lum,40)],0)
        col=np.array([np.median(top[:,x][lum[:,x]>=np.percentile(lum[:,x],60)],0) if True else g for x in range(top.shape[1])])
        col=np.where(np.abs(col-g).sum(1,keepdims=True)>40,g,col)   # drop columns a flying chunk darkens
        col=smooth_row(col,160); canvas[:y+F]=col[None]
    if yb<H:
        n=H-yb+F; base_y=yb-F
        src_rows=P[max(0,2700-min(n,1300)):2700][::-1]
        strip=np.asarray(Image.fromarray(src_rows.astype(np.uint8)).filter(ImageFilter.GaussianBlur(28))).astype(np.float32)
        if strip.shape[0]<n: strip=np.concatenate([strip,np.repeat(strip[-1:],n-strip.shape[0],0)],0)
        floor=smooth_row(np.median(P[-60:],0),90)
        t=np.clip(np.arange(n)/max(n*0.9,1),0,1)[:,None,None]**1.2
        canvas[base_y:]=strip[:n]*(1-t)+floor[None]*t
    canvas+=rng.normal(0,2.2,canvas.shape)
    base=Image.fromarray(canvas.clip(0,255).astype(np.uint8))
    a=np.full((2700,2160),255,np.float32)
    if y>0: a[:F]*=np.linspace(0,1,F)[:,None]**1.3
    if yb<H: a[-F:]*=np.linspace(1,0,F)[:,None]**1.3
    base.paste(ph,(0,y),Image.fromarray(a.astype(np.uint8)))
    base.save(f'{out}/plate-{k}.jpg',quality=92)
    if k=='a':
        car=Image.open(f'{src}/a-car.png').convert('RGBA'); c=Image.new('RGBA',(W,H),(0,0,0,0)); c.paste(car,(0,y),car); c.save(f'{out}/plate-a-car.png')
print('plates ok')
