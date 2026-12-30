import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import cv2,numpy as np,os
from hyb import S,base,D,W,H
cv2.setNumThreads(2); ids=eval(sys.argv[1]); CUT=92
def key(i): return 'flat' if i<63 else 'six' if i<126 else 'twelve'
T={}
for k,s in S.items(): T[k]=(s,1920/s.shape[0])
def smap(i,k):
    acc=0;tw=0
    for j in range(i-3,i+4):
        p=f'maps/{k}_{j:04d}.npy'
        if (j<CUT)!=(i<CUT) or not os.path.exists(p): continue
        w=np.exp(-(j-i)**2/(2*1.3**2)); acc=acc+w*np.load(p); tw+=w
    return cv2.resize((acc/tw).astype('float32'),(W,H),interpolation=cv2.INTER_CUBIC)
lo=lambda a,s:cv2.GaussianBlur(a.astype('float32'),(0,0),s)
def lowb(a,s):  # fast wide blur
    b=cv2.resize(a.astype('float32'),(W//4,H//4),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(b,(0,0),s/4),(W,H),interpolation=cv2.INTER_CUBIC)
def warp(i,k):
    st,s=T[k]; q=smap(i,k)/s; return cv2.remap(st,q[...,0],q[...,1],cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
def amask(i,k):
    f=base(i);w=warp(i,k); e=np.abs(lo(f,3)-lo(w,3)-(lowb(f,40)-lowb(w,40))).max(2)
    e=cv2.dilate(cv2.resize(e,(270,480),interpolation=cv2.INTER_AREA),np.ones((5,5),np.uint8)); return np.clip(1.6-cv2.GaussianBlur(e,(0,0),2)/9,0,1),f,w
for i in ids:
    k=key(i); a,f,w=amask(i,k); A=[a]
    for j in (i-1,i+1):
        if 1<=j<=337 and (j<CUT)==(i<CUT) and os.path.exists(f'maps/{k}_{j:04d}.npy'): A.append(amask(j,k)[0])
    qs=smap(i,k); hh=1920; ww=T[k][0].shape[1]*T[k][1]
    v=np.minimum(np.minimum(qs[...,0],ww-1-qs[...,0]),np.minimum(qs[...,1],hh-1-qs[...,1])); v=np.clip((v-6)/40,0,1)[...,None]
    a=cv2.resize(np.mean(A,0).astype('float32'),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*v
    p=f'sr/{i:04d}.png'; b=cv2.imread(p) if os.path.exists(p) else f
    out=(lowb(f,14)+w-lowb(w,14))*a+b*(1-a)
    cv2.imwrite(f'out/{i:04d}.png',np.clip(out,0,255).round().astype('uint8'))
