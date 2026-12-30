import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import cv2,numpy as np
from hyb import S,base,D,W,H
cv2.setNumThreads(2)
key=sys.argv[1]; ids=eval(sys.argv[2])
st=S[key]; s=1920/st.shape[0]; sm=cv2.resize(st,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
cl=cv2.createCLAHE(3,(8,8)); g=lambda a:cl.apply(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY))
sf=cv2.SIFT_create(4000,contrastThreshold=.01); ka,da=sf.detectAndCompute(g(sm),None)
yy,xx=np.mgrid[0:H,0:W].astype('float32'); dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
last=None
for i in ids:
    f=base(i); gf=g(f); kb,db=sf.detectAndCompute(gf,None)
    m=[a for a,b in cv2.BFMatcher().knnMatch(da,db,k=2) if a.distance<.75*b.distance]
    A,inl=cv2.findHomography(np.float32([ka[x.queryIdx].pt for x in m]),np.float32([kb[x.trainIdx].pt for x in m]),cv2.RANSAC,4) if len(m)>=8 else (None,None)
    n=int(inl.sum()) if A is not None else 0
    if n<25 and last is not None: A=last
    if A is None: print(i,'NOMATCH'); continue
    last=A
    w=cv2.warpPerspective(sm,A,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    fl=cv2.GaussianBlur(dis.calc(gf,g(w),None),(0,0),6)
    P=np.stack([xx+fl[...,0],yy+fl[...,1],np.ones_like(xx)],-1)@np.linalg.inv(A).T
    q=(P[...,:2]/P[...,2:]).astype('float32')
    r=cv2.remap(sm,q[...,0],q[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    lo=lambda a,s:cv2.GaussianBlur(a.astype('float32'),(0,0),s)
    err=np.abs(lo(f,3)-lo(r,3)-(lo(f,40)-lo(r,40))).max(2); cov=float((err<8).mean())
    np.save(f'maps/{key}_{i:04d}.npy',cv2.resize(q,(270,480),interpolation=cv2.INTER_AREA)); print(key,i,n,round(cov,3),flush=True)
