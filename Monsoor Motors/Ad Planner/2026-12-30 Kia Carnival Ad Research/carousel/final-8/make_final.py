"""Kia Carnival final eight: straightens the tilted pictures and matches the rear photo's tone to the others.
Usage: python -I make_final.py   (positive degrees = turn clockwise)"""
import os,shutil,cv2,numpy as np
H=os.path.dirname(os.path.abspath(__file__));C=H+'/../';O=C+'../../../Cars/Kia Carnival 1HJU563/Original/WhatsApp Image 2026-12-17 at 7.33.'
def soft(im,poly,k,f=3):
    m=np.zeros(im.shape[:2],'uint8');cv2.fillPoly(m,[np.int32(poly)],255);a=cv2.GaussianBlur(m,(0,0),f)[...,None]/255.
    return (im*(1-a)+cv2.GaussianBlur(im,(0,0),k)*a).astype('uint8')
def plate(im,q):
    m=np.zeros(im.shape[:2],'uint8');cv2.fillPoly(m,[np.int32(q)],255);a=cv2.GaussianBlur(m,(0,0),1)[...,None]/255.
    return (im*(1-a)+np.float32([196,202,204])*a).astype('uint8')
def turn(im,deg,cx,cy,size,out):       # one resample: rotate about (cx,cy) and cut a square centred there
    k=out/size;M=cv2.getRotationMatrix2D((cx,cy),-deg,k);M[:,2]+=out/2-np.array([cx,cy])
    if k<1: im=cv2.GaussianBlur(im,(0,0),.45/k)
    ok=cv2.warpAffine(np.full(im.shape[:2],255,'uint8'),M,(out,out),flags=cv2.INTER_NEAREST);print('  empty px',int((ok==0).sum()))
    return cv2.warpAffine(im,M,(out,out),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def put(n,im,q=95): cv2.imwrite(f'{H}/{n}.jpg',im,[1,q]);print(n,im.shape[:2])
for n,s in(('1-front-three-quarter','merged-frames/1-front-three-quarter.png'),('4-sliding-door','merged-frames/3-sliding-door.png'),('6-boot','merged-frames/4-boot.png'),('7-dashboard','real-photos/6-dashboard.jpg')): put(n,cv2.imread(C+s))
put('2-front',turn(cv2.imread(C+'merged-frames/2-front.png'),2.5,1024,1024,1958,2048))
# side: from the wider original, plain sky added above
c=soft(cv2.imread(O+'37 AM (2).jpeg'),[(395,265),(505,265),(505,318),(395,318)],7);P=260
top=cv2.GaussianBlur(c[:12],(0,0),25).mean(0,keepdims=True);sl=(c[:40].mean((0,1))-c[60:100].mean((0,1)))/60
pad=np.concatenate([top+sl*min(k,170) for k in range(P,0,-1)]);pad+=np.random.default_rng(1).normal(0,.8,pad.shape)
put('3-side',turn(np.concatenate([pad.clip(0,255).astype('uint8'),c]),3.8,640,P+366,1120,1080))
put('5-three-rows',turn(cv2.imread(O+'36 AM.jpeg'),2.5,610,483,924,1080))
# rear: straighten, then white balance the blue shade (sunlit side and the red sign and lights are left alone) and lift exposure
d=cv2.imread(O+'37 AM (1).jpeg');d=soft(d,[(765,655),(850,655),(850,745),(765,745)],8);d=soft(d,[(722,408),(822,408),(822,482),(722,482)],9);d=plate(d,[(370,969),(567,992),(563,1081),(367,1056)])
d=turn(cv2.copyMakeBorder(d,0,0,40,40,cv2.BORDER_REFLECT_101),-3.2,40+582,922,1165,1080)   # up to 30 px of edge background mirrored
L=cv2.cvtColor(d.astype('float32')/255,cv2.COLOR_BGR2LAB);l,a,b=cv2.split(L)
blue=np.clip((-b-1.5)/6,0,1)*np.clip((14-abs(a))/6,0,1);w=cv2.ximgproc.guidedFilter(l,blue,24,20) if hasattr(cv2,'ximgproc') else cv2.GaussianBlur(blue,(0,0),6)
fence=np.zeros_like(l);fence[262:312,0:172]=1;w=w*(1-cv2.GaussianBlur(fence,(0,0),4)*np.clip((-b-14)/8,0,1))   # keep the real blue fence
b2=b+w*np.clip(-b-3.5,0,None)*.88;a2=a+w*.6
# contrast: clear the lens haze (wide local contrast), true blacks, clean highlights, then a gentle S curve
g=l+.38*(l-cv2.GaussianBlur(l,(0,0),45))+.35*(l-cv2.GaussianBlur(l,(0,0),1.2))
lo,hi=np.percentile(g,.8),np.percentile(g,99.3);x=np.clip((g-lo)/(hi-lo),0,1)*.95+.025
x=x**.70;l2=100*(x+.30*(x-.5)*x*(1-x)*4*.62)
ga=cv2.GaussianBlur(a2,(0,0),18);a2=a2+np.clip(1-ga,0,8)*np.clip((np.arange(1080)[:,None]-600)/150,0,1)     # green lens flare on the ground
c=np.hypot(a2,b2);k=1+.22*np.clip((c-12)/14,0,1);a2=a2*k;b2=b2*k     # only real colours (lights, sign), not the silver
put('8-rear-sign',(cv2.cvtColor(cv2.merge([l2.astype('float32'),a2.astype('float32'),b2.astype('float32')]),cv2.COLOR_LAB2BGR).clip(0,1)*255).round().astype('uint8'))
N=['1-front-three-quarter','2-front','3-side','4-sliding-door','5-three-rows','6-boot','7-dashboard','8-rear-sign'];n=520
S=np.full((n*2+30,n*4+50,3),255,'uint8')
for i,k in enumerate(N):y,x=10+i//4*(n+10),10+i%4*(n+10);S[y:y+n,x:x+n]=cv2.resize(cv2.imread(f'{H}/{k}.jpg'),(n,n),interpolation=cv2.INTER_AREA)
put('preview-all-8',S,93)
