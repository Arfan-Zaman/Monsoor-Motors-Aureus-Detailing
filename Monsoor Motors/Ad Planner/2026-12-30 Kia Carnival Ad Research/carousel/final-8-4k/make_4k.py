"""Finishes the Higgsfield 4K upscales: blurs background number plates and puts the original pixels back where the upscaler invented lettering.
Usage: python -I make_4k.py <folder with <name>.img upscales>"""
import sys,os,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__));U=sys.argv[1];W=4096
z=lambda x,y,s,*b:[(x+a*s/460,y+c*s/460,x+d*s/460,y+e*s/460) for a,c,d,e in b]
PL={'2-front':z(0,.28,.16,(22,264,65,326),(132,216,166,274),(240,176,264,222))+z(.72,.2,.28,(108,304,138,352)),
'5-three-rows':z(.36,0,.30,(182,206,218,250),(298,258,340,310),(50,111,74,133),(133,150,150,172)),'8-rear':z(0,.27,.26,(212,116,258,158)),'6-boot':z(0,.24,.34,(142,98,168,126))}
OR={'7-dashboard':[(.052,.295,.196,.434),(.150,.400,.236,.478),(.178,.436,.292,.572)],'6-boot':[(.458,.510,.540,.622),(.430,.578,.464,.598),(.59,.575,.655,.622)]}
def soft(b,f):
    m=np.zeros((W,W),'uint8')
    for x0,y0,x1,y1 in b:m[int(y0*W):int(y1*W),int(x0*W):int(x1*W)]=255
    return cv2.GaussianBlur(m,(0,0),f)[...,None]/255.
def go(n):
    i=cv2.imread(f'{U}/{n}.img')
    if n in OR:
        o=cv2.resize(cv2.imread(f'{H}/../final-8/{n}.jpg'),(W,W),interpolation=cv2.INTER_LANCZOS4);a=soft(OR[n],10);i=(i*(1-a)+o*a).astype('uint8')
    if n in PL:a=soft(PL[n],7);i=(i*(1-a)+cv2.GaussianBlur(i,(0,0),26)*a).astype('uint8')
    cv2.imwrite(f'{H}/{n}.jpg',i,[1,92]);return cv2.resize(i,(520,520),interpolation=cv2.INTER_AREA)
N=['1-front-three-quarter','2-front','3-side','4-sliding-door','5-three-rows','6-boot','7-dashboard','8-rear']
with ThreadPoolExecutor(4) as p:T=list(p.map(go,N))
S=np.full((1070,2130,3),255,'uint8')
for k,t in enumerate(T):y,x=10+k//4*530,10+k%4*530;S[y:y+520,x:x+520]=t
cv2.imwrite(H+'/preview-all-8.jpg',S,[1,93])
