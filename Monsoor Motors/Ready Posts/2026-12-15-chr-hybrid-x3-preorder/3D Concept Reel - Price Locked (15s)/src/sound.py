import numpy as np, wave
sr=44100; T=15.0; n=int(sr*T); out=np.zeros(n); rng=np.random.default_rng(5)
F=lambda f: f/30.0
def add(t,sig,g=1.0):
    s=int(t*sr); L=min(len(sig),n-s)
    if L>0: out[s:s+L]+=g*sig[:L]
def env(L,a,r):
    e=np.ones(L); A=max(1,int(a*sr)); R=max(1,int(r*sr)); e[:A]=np.linspace(0,1,A)**2; e[-R:]=np.linspace(1,0,R)**2; return e
def lp(x,k): k=np.ones(k)/k; return np.convolve(x,k,'same')
def note(m): return 440*2**((m-69)/12)
# rumble + seam hum (0 - 2.2s)
L=int(2.4*sr); tt=np.arange(L)/sr
rum=lp(rng.standard_normal(L),900)*30*env(L,0.6,0.5)
hum=(np.sin(2*np.pi*55*tt)+0.4*np.sin(2*np.pi*110*tt))*env(L,0.8,0.4)
add(0,rum,0.5); add(0,hum,0.09)
# latch clunk f58
L=int(0.3*sr); tt=np.arange(L)/sr
add(F(58),(rng.standard_normal(L)*np.exp(-tt*40)+np.sin(2*np.pi*140*tt)*np.exp(-tt*18)),0.35)
# door swing creak f60-112 (metallic, descending)
L=int(F(52)*sr); tt=np.arange(L)/sr
fr=320-140*tt/tt[-1]; ph=2*np.pi*np.cumsum(fr)/sr
creak=(np.sin(ph)+0.5*np.sin(2.01*ph)+0.3*np.sin(3.03*ph))*(0.6+0.4*np.sin(2*np.pi*11*tt))*env(L,0.2,0.4)
add(F(60),creak,0.05)
wh=lp(rng.standard_normal(L),40)*4*np.sin(np.pi*tt/tt[-1])**2; add(F(60),wh,0.12)
# light flood boom f100
L=int(2.6*sr); tt=np.arange(L)/sr; fr=32+70*np.exp(-tt*9)
add(F(100),np.sin(2*np.pi*np.cumsum(fr)/sr)*np.exp(-tt*1.6),0.6)
L=int(1.0*sr); tt=np.arange(L)/sr; add(F(96),lp(rng.standard_normal(L),20)*3*(tt/1.0)**3,0.05)
# letters land f154,159,164,169
for k,f in enumerate((154,159,164,169)):
    L=int(0.5*sr); tt=np.arange(L)/sr; fr=60+90*np.exp(-tt*25)
    add(F(f),np.sin(2*np.pi*np.cumsum(fr)/sr)*np.exp(-tt*9)+0.3*rng.standard_normal(L)*np.exp(-tt*60),0.32)
# hybrid swish f178, january swish f282
for f in (178,282):
    L=int(0.45*sr); tt=np.arange(L)/sr; add(F(f),lp(rng.standard_normal(L),12)*np.sin(np.pi*tt/tt[-1])**2*3,0.06)
# lock drop whoosh f232-247, click f248, chime
L=int(F(16)*sr); tt=np.arange(L)/sr; add(F(232),lp(rng.standard_normal(L),25)*5*(tt/tt[-1])**2,0.08)
L=int(0.12*sr); tt=np.arange(L)/sr
add(F(248),rng.standard_normal(L)*np.exp(-tt*90)+np.sin(2*np.pi*2400*tt)*np.exp(-tt*60),0.42)
add(F(248)+0.05,(rng.standard_normal(L)*np.exp(-tt*120)),0.25)
L=int(2.0*sr); tt=np.arange(L)/sr
add(F(250),sum(np.sin(2*np.pi*note(m)*tt)*np.exp(-tt*2.2) for m in (86,90,93)),0.05)
L=int(1.6*sr); tt=np.arange(L)/sr; fr=40+50*np.exp(-tt*10); add(F(248),np.sin(2*np.pi*np.cumsum(fr)/sr)*np.exp(-tt*2.4),0.35)
# music: tension pulse until the lock, warm chord after
tb=F(100); i=0
while tb<F(248)-0.05:
    L=int(0.25*sr); tt=np.arange(L)/sr; fr=45+40*np.exp(-tt*30)
    add(tb,np.sin(2*np.pi*np.cumsum(fr)/sr)*np.exp(-tt*10),0.10+0.06*(tb-F(100))/(F(248)-F(100))); tb+=0.5; i+=1
L=int((T-F(100))*sr); tt=np.arange(L)/sr
padA=sum(np.sin(2*np.pi*note(m)*d*tt)/k for m in (38,45,50,53) for d,k in ((1,1),(1.004,1.4)))
cut=int((F(248)-F(100))*sr); e=env(L,1.2,0.4); e[cut:]*=np.linspace(1,0,L-cut)**8
add(F(100),padA*e,0.025)
L=int((T-F(248))*sr); tt=np.arange(L)/sr
padB=sum(np.sin(2*np.pi*note(m)*d*tt)/k for m in (38,50,54,57,62,66) for d,k in ((1,1),(1.003,1.4),(2,6)))
add(F(248),padB*env(L,0.6,2.0),0.028)
tp=F(250); seq=[62,66,69,74,69,66,74,78]; i=0
while tp<13.8:
    L=int(1.0*sr); tt=np.arange(L)/sr; fr=note(seq[i%8])
    add(tp,(np.sin(2*np.pi*fr*tt)+0.3*np.sin(4*np.pi*fr*tt))*np.exp(-tt*4.5),0.045); tp+=0.375; i+=1
# end-card hit 11.0
L=int(1.8*sr); tt=np.arange(L)/sr; fr=36+60*np.exp(-tt*14); add(11.0,np.sin(2*np.pi*np.cumsum(fr)/sr)*np.exp(-tt*2.6),0.35)
fade=np.ones(n); Fd=int(1.4*sr); fade[-Fd:]=np.linspace(1,0,Fd)**1.5; out*=fade
out=np.tanh(out*1.5); out/=np.abs(out).max()/0.88
st=np.stack([out,np.roll(out,60)],1)
w=wave.open('sound.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
print('ok')
