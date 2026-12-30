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
for n,s in(('1-front-three-quarter','merged-frames/1-front-three-quarter.png'),('4-sliding-door','merged-frames/3-sliding-door.png'),('6-boot','merged-frames/4-boot.png'),('7-dashboard','real-photos/6-dashboard.jpg'),('8-rear','merged-frames/5-rear.png')): put(n,cv2.imread(C+s))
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
# natural tone, no HDR: like a longer camera exposure. Remove the lens haze, add about one stop, roll the highlights off. No local contrast, no sharpening
def guided(p,r,e):
    f=lambda z:cv2.blur(z,(2*r+1,2*r+1));m=f(p);v=f(p*p)-m*m;k=v/(v+e);return f(k)*p+f(m-k*m)
from numpy import interp
l=guided(l,12,30.)+(l-guided(l,12,30.))*.85          # the phone had already over-sharpened it
toY=lambda L:np.where(L>8,((L+16)/116)**3,L/903.3);toL=lambda Y:np.where(Y>.008856,116*np.cbrt(Y)-16,903.3*Y)
def shoulder(y,t=.42): return np.where(y<t,y,t+(1-t)*(1-np.exp(-(y-t)/(1-t))))
yy,xx=np.mgrid[0:1080,0:1080].astype('float32')
# soft mask of the ground (below the car and at its left), lifted like the other yard pictures
g=np.zeros((1080,1080),'uint8');cv2.fillPoly(g,[np.int32([(0,600),(100,575),(88,700),(100,800),(165,868),(330,900),(560,935),(700,965),(800,1012),(930,1012),(1010,965),(1080,850),(1080,1080),(0,1080)])],255)
gm=cv2.GaussianBlur(g,(0,0),7)/255.;far=np.clip((yy-interp(xx,[0,160,800,1080],[560,850,990,900]))/170,0,1);far=far*far*(3-2*far)
gain=1.95*(1+1.25*gm*far)*(1+.16*(1-gm)*np.clip((yy-560)/330,0,1))     # ground and lower bumper sit in shade
l0=l;l2=toL(shoulder(np.clip(toY(l)-.0085,.0004,None)*gain))
k=((l2+16)/(l0+16))**.6;a2=a2*k;b2=b2*k
ga=cv2.GaussianBlur(a2,(0,0),18);a2=a2+np.clip(1.5-ga,0,8)*gm
# calm the mixed light: yellow sun and pink reflections on silver are halved; lights, sign and fence keep their colour
c=np.hypot(a2,b2);warm=((a2>2)|(b2>2))*np.clip((34-c)/10,0,1)*(1-gm);warm=cv2.GaussianBlur(warm.astype('float32'),(0,0),3)
sign=np.zeros_like(l);sign[30:300,0:370]=1
for X0,Y0,X1,Y1 in((98,408,214,520),(684,410,1010,554),(88,772,160,814),(750,905,962,948),(368,136,594,174)):sign[Y0:Y1,X0:X1]=1     # real lamp colours
warm=warm*(1-cv2.GaussianBlur(sign,(0,0),4))
a2=a2*(1-.6*warm);b2=b2*(1-.62*warm)
sky=np.clip((l-66)/10,0,1)*np.clip((210-yy)/60,0,1);sky=cv2.GaussianBlur(sky.astype('float32'),(0,0),2)*(1-cv2.GaussianBlur(sign,(0,0),4));a2=a2*(1-.7*sky);b2=b2*(1-.5*sky)-3.5*sky
put('spare-rear-sign',(cv2.cvtColor(cv2.merge([l2.astype('float32'),a2.astype('float32'),b2.astype('float32')]),cv2.COLOR_LAB2BGR).clip(0,1)*255).round().astype('uint8'))
N=['1-front-three-quarter','2-front','3-side','4-sliding-door','5-three-rows','6-boot','7-dashboard','8-rear'];n=520
S=np.full((n*2+30,n*4+50,3),255,'uint8')
for i,k in enumerate(N):y,x=10+i//4*(n+10),10+i%4*(n+10);S[y:y+n,x:x+n]=cv2.resize(cv2.imread(f'{H}/{k}.jpg'),(n,n),interpolation=cv2.INTER_AREA)
put('preview-all-8',S,93)
