import cv2,numpy as np,sys
D=__import__('os').environ['HD_WORK'].rstrip('/')+'/'
W,H=1080,1920
S={k:cv2.imread(D+f) for k,f in dict(six='six.png',twelve='twelve.png',flat='flat.png').items()}
def base(i):
    return cv2.resize(cv2.imread(f'{D}hd/src/{i:04d}.png'),(1080,1922),interpolation=cv2.INTER_LANCZOS4)[1:1921]
def register(i,key):
    """warp the high-res still onto the frame: feature homography, then dense flow"""
    f=base(i); st=S[key]; s=1920/st.shape[0]; sm=cv2.resize(st,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    g=lambda a:cv2.createCLAHE(3,(8,8)).apply(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY))
    sf=cv2.SIFT_create(6000,contrastThreshold=.01); ka,da=sf.detectAndCompute(g(sm),None); kb,db=sf.detectAndCompute(g(f),None)
    m=[a for a,b in cv2.BFMatcher().knnMatch(da,db,k=2) if a.distance<.75*b.distance]
    A,inl=cv2.findHomography(np.float32([ka[x.queryIdx].pt for x in m]),np.float32([kb[x.trainIdx].pt for x in m]),cv2.RANSAC,4)
    M=A@np.diag([s,s,1.])
    w=cv2.warpPerspective(st,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); fl=d.calc(g(f),g(w),None); fl=cv2.GaussianBlur(fl,(0,0),6)
    yy,xx=np.mgrid[0:H,0:W].astype('float32')
    w=cv2.remap(w,xx+fl[...,0],yy+fl[...,1],cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
    return f,w,len(m),int(inl.sum()),float(np.abs(fl).mean())
def blend(f,w,sr=None):
    b=sr if sr is not None else f
    lo=lambda a,s:cv2.GaussianBlur(a.astype('float32'),(0,0),s)
    err=cv2.GaussianBlur(np.abs(lo(f,3)-lo(w,3)-(lo(f,40)-lo(w,40))).max(2),(0,0),5)
    a=np.clip(1.6-err/9,0,1)[...,None]
    out=lo(f,14)+(w-lo(w,14))
    return np.clip(out*a+b*(1-a),0,255).astype('uint8'),float(a.mean())
if __name__=='__main__':
    for i,k,box in [(20,'flat',(200,1050)),(100,'six',(330,560)),(240,'twelve',(560,560))]:
        f,w,n,inl,fl=register(i,k); sr=cv2.imread(f'{D}hd/sr/{i:04d}.png'); h,a=blend(f,w,sr); print(i,k,'matches',n,'inliers',inl,'flow',round(fl,2),'coverage',round(a,2))
        x,y=box; cv2.imwrite(f'{D}hd/cmp_{i}.png',np.hstack([q[y:y+520,x:x+470] for q in (f,sr,h)]))
