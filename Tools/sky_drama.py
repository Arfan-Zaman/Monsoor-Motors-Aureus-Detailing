"""Make the sky in a billboard photo deeper and more dramatic (polariser look + cloud clarity), billboard untouched.
Usage: python -I sky_drama.py IN OUT x1,y1 x2,y2 x3,y3 x4,y4 HORIZON_Y
Corners = billboard face (TL,TR,BR,BL). Sky = bright blue or bright white pixels above HORIZON_Y.
Blue test needs V>0.68 so bluish-grey steel is not painted blue (15 Dec 2026)."""
import sys,cv2,numpy as np
inp,outp=sys.argv[1:3]; quad=np.int32([[int(v) for v in p.split(",")] for p in sys.argv[3:7]]); hz=int(sys.argv[7])
im=cv2.imread(inp); h,w=im.shape[:2]
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(np.float32); H,Sa,V=hsv[...,0],hsv[...,1]/255,hsv[...,2]/255
blue=(H>90)&(H<125)&(Sa>0.12)&(V>0.68)
cloud=(Sa<0.18)&(V>0.80)
sky=(blue|cloud).astype(np.uint8)
# keep only regions connected to the top edge region & remove small bits inside structure
sky=cv2.morphologyEx(sky,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
n,lab,st,_=cv2.connectedComponentsWithStats(sky)
keep=np.zeros_like(sky)
for i in range(1,n):
    if st[i,cv2.CC_STAT_AREA]>20000: keep[lab==i]=1
# exclude billboard face and ground
face=np.zeros((h,w),np.uint8);cv2.fillPoly(face,[np.int32(quad.tolist())],1)
keep=cv2.erode(keep,np.ones((3,3),np.uint8))
band=(cv2.dilate(face,np.ones((13,13)))>0)&(face==0)&((blue|cloud)|(V>0.75))
keep[band]=1
keep[cv2.dilate(face,np.ones((3,3)))>0]=0
keep[hz:]=0
m=cv2.GaussianBlur(keep.astype(np.float32),(0,0),1.2)
m=m[...,None]
lab=cv2.cvtColor(im.astype(np.float32)/255,cv2.COLOR_BGR2LAB)
L,a,b=cv2.split(lab)
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(np.float32)
blueness=np.clip((hsv[...,1]/255-0.08)/0.35,0,1)          # 0 cloud, 1 clear blue
yy=np.linspace(0,1,h,dtype=np.float32)[:,None]*np.ones((1,w),np.float32)
grad=np.clip(1-yy/0.72,0,1)**1.2                           # strongest at top
# 1) cloud clarity: big-radius local contrast
mm=m[...,0]
base=cv2.GaussianBlur(L*mm,(0,0),45)/(cv2.GaussianBlur(mm,(0,0),45)+1e-4)
L2=L+0.75*(L-base)*mm
# 2) polariser: darken + deepen the blue, more at the top
L2=L2-blueness*(10+18*grad)
b2=b-blueness*(6+9*grad)
a2=a+blueness*(0.5+1.0*grad)
# 3) clouds: crisper whites, slight shadow underside
L2=np.where(blueness<0.3,L2+3,L2)
out=cv2.cvtColor(cv2.merge([np.clip(L2,0,100),a2,b2]),cv2.COLOR_LAB2BGR)
out=np.clip(out,0,1)*255
res=im*(1-m)+out*m
res=(res+0.5).astype(np.uint8)
cv2.imwrite(outp,res)
