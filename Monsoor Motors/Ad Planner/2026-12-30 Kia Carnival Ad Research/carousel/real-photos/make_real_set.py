"""Kia Carnival carousel: crops of the REAL photos only. No colour grade. Hides number plates and old prices.
Usage: python -I make_real_set.py <folder with the listing photos 11,15,17.jpg>"""
import sys,os,cv2,numpy as np
H=os.path.dirname(os.path.abspath(__file__));O=H+'/../../../../Cars/Kia Carnival 1HJU563/Original/WhatsApp Image 2026-12-17 at 7.33.';W=sys.argv[1]
o=lambda n:cv2.imread(O+n+'.jpeg');w=lambda n:cv2.imread(f'{W}/{n:02d}.jpg')
def soft(im,poly,k,f=3):
    m=np.zeros(im.shape[:2],'uint8');cv2.fillPoly(m,[np.int32(poly)],255);a=cv2.GaussianBlur(m,(0,0),f)[...,None]/255.
    return (im*(1-a)+cv2.GaussianBlur(im,(0,0),k)*a).astype('uint8')
def plate(im,q):                       # plain plate, slightly shaded like the original
    m=np.zeros(im.shape[:2],'uint8');cv2.fillPoly(m,[np.int32(q)],255);a=cv2.GaussianBlur(m,(0,0),1)[...,None]/255.
    return (im*(1-a)+np.float32([196,202,204])*a).astype('uint8')
def save(n,im,b):
    x0,y0,x1,y1=b;c=im[y0:y1,x0:x1];assert c.shape[0]==c.shape[1],(n,c.shape)
    cv2.imwrite(f'{H}/{n}.jpg',cv2.resize(c,(1080,1080),interpolation=cv2.INTER_AREA if c.shape[0]>1080 else cv2.INTER_CUBIC),[1,95]);print(n,c.shape[0])
# 1 front three-quarter: old price and stickers on the windscreen replaced with the earlier clean-glass patch
a=o('40 AM');h=cv2.imread(H+'/../hero-real-yard.png');s=cv2.SIFT_create(6000)
ka,da=s.detectAndCompute(cv2.cvtColor(h,6),None);kb,db=s.detectAndCompute(cv2.cvtColor(a,6),None)
m=[p for p,q in cv2.BFMatcher().knnMatch(da,db,k=2) if p.distance<.7*q.distance]
A=np.float32([ka[p.queryIdx].pt for p in m]);B=np.float32([kb[p.trainIdx].pt for p in m]);M,i=cv2.estimateAffinePartial2D(A,B,ransacReprojThreshold=2)
print('glass patch fit',int(i.sum()),'px err',round(float(np.median(np.linalg.norm(cv2.transform(A[None],M)[0]-B,axis=1)[i.ravel()>0])),2))
hw=cv2.warpAffine(h,M,(a.shape[1],a.shape[0]),flags=cv2.INTER_CUBIC);g=np.zeros(a.shape[:2],'uint8')
cv2.fillPoly(g,[np.int32([(520,576),(600,576),(622,610),(672,655),(650,662),(560,655),(545,625),(520,600)])],255);t=cv2.GaussianBlur(g,(0,0),2)[...,None]/255.
a=(a*(1-t)+hw*t).astype('uint8');a=plate(a,[(840,1005),(900,959),(898,1003),(836,1050)])
save('1-front',a,(0,300,966,1266))
# 2 sliding door
b=soft(o('36 AM (1)'),[(1045,372),(1185,372),(1185,425),(1045,425)],9);save('3-sliding-door',b,(0,220,1200,1420))
save('4-three-rows',o('36 AM'),(120,0,1086,966))
save('spare-third-row',w(17),(760,440,1856,1536))
save('spare-boot-seats-up',w(11),(256,0,1792,1536))
save('5-boot',o('37 AM'),(0,200,1200,1400))
save('6-dashboard',w(15),(512,0,2048,1536))
# 8 side: whole car needs more height, so plain sky is added above
c=o('37 AM (2)');c=soft(c,[(395,265),(505,265),(505,318),(395,318)],7);x=c[:,80:1200];top=cv2.GaussianBlur(x[:12],(0,0),25).mean(0,keepdims=True);sl=(x[:40].mean((0,1))-x[60:100].mean((0,1)))/60
pad=np.concatenate([top+sl*k for k in range(154,0,-1)]).clip(0,255);pad+=np.random.default_rng(1).normal(0,.8,pad.shape);save('2-side',np.concatenate([pad.clip(0,255).astype('uint8'),x]),(0,0,1120,1120))
# 9 rear with the yard sign
d=o('37 AM (1)');d=soft(d,[(765,655),(850,655),(850,745),(765,745)],8);d=plate(d,[(370,969),(567,992),(563,1081),(367,1056)])
save('7-rear-sign',d,(0,330,1200,1530))
