"""Rear picture: Higgsfield take with the real reel frame laid back over the area the frame covers, then exposure and white balance only.
Usage: python -I make_rear.py <take.png> <canvas with real frame.jpg> <out.png>"""
import sys,cv2,numpy as np
w=cv2.imread(sys.argv[1]);c=cv2.imread(sys.argv[2]);g=lambda a:cv2.cvtColor(a,6)
s=cv2.SIFT_create(7000);ka,da=s.detectAndCompute(g(c),None);kb,db=s.detectAndCompute(g(w),None)
m=[p for p,q in cv2.BFMatcher().knnMatch(da,db,k=2) if p.distance<.7*q.distance]
A=np.float32([ka[p.queryIdx].pt for p in m]);B=np.float32([kb[p.trainIdx].pt for p in m]);M,i=cv2.estimateAffinePartial2D(A,B,ransacReprojThreshold=3);i=i.ravel()>0
print('fit',i.sum(),'/',len(m),'median px %.2f'%np.median(np.linalg.norm(cv2.transform(A[None],M)[0]-B,axis=1)[i]),'scale %.3f'%np.hypot(M[0,0],M[1,0]))
r=cv2.warpAffine(c,M,(2048,2048),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
z=np.zeros((2048,2048),'uint8');cv2.fillPoly(z,[np.int32([(262,590),(850,590),(850,985),(945,1010),(945,1250),(1060,1330),(1060,1770),(262,1770)])],255)                      # car and the ground beside it, inside the real strip
z=cv2.warpAffine(z,M,(2048,2048));a=(cv2.GaussianBlur(z,(0,0),9)/255.)[...,None]
f=cv2.GaussianBlur;low=lambda q:f(q.astype('float32'),(0,0),50);zz=f(z,(0,0),50)[...,None]/255.
r=np.clip(r+(low(w)-low(r))*(1-np.clip(zz*1.6-.6,0,1)),0,255);o=w*(1-a)+r*a;print('real pixels %.0f%% of picture'%(100*(a>.99).mean()))
h=np.zeros((2048,2048),'uint8');cv2.circle(h,(1272,1590),17,255,-1);h=cv2.GaussianBlur(h,(0,0),3)[...,None]/255.;o=o*(1-h)+cv2.GaussianBlur(o,(0,0),6)*h     # made-up hub logo
L=cv2.cvtColor((o/255).astype('float32'),cv2.COLOR_BGR2LAB);l=L[...,0]
Y=np.where(l>8,((l+16)/116)**3,l/903.3)*1.22;t=.5;Y=np.where(Y<t,Y,t+(1-t)*(1-np.exp(-(Y-t)/(1-t))));L[...,0]=np.where(Y>.008856,116*np.cbrt(Y)-16,903.3*Y)
n=np.clip((14-np.hypot(L[...,1],L[...,2]))/6,0,1);L[...,1]-=1.6*n;L[...,2]+=.4*n
cv2.imwrite(sys.argv[3],(cv2.cvtColor(L,cv2.COLOR_LAB2BGR).clip(0,1)*255).round().astype('uint8'))
