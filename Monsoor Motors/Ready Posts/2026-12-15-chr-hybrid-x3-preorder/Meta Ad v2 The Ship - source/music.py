import numpy as np, wave
sr=44100; T=24.0; n=int(sr*T); t=np.arange(n)/sr; out=np.zeros(n)
rng=np.random.default_rng(11)
def f(m): return 440*2**((m-69)/12)
def add(s,sig,g=1.0):
    s=int(s*sr); L=min(len(sig),n-s)
    if L>0: out[s:s+L]+=g*sig[:L]
def env(L,a,r):
    e=np.ones(L); A=max(1,int(a*sr)); R=max(1,int(r*sr)); e[:A]=np.linspace(0,1,A)**2; e[-R:]=np.linspace(1,0,R)**2; return e
LOCK=13.4
# 1) tension drone D minor (0 -> LOCK)
L=int(LOCK*sr); tt=np.arange(L)/sr
dr=sum(np.sin(2*np.pi*f(m)*d*tt+p)/k for m in (38,45,50,53) for d,p,k in ((1,0,1),(1.004,1.3,1.3),(0.996,2.1,1.3)))
swell=0.5+0.5*np.clip(tt/LOCK,0,1)
add(0,dr*env(L,1.2,0.25)*swell,0.035)
# 2) ship horn at 0.15
L=int(2.0*sr); tt=np.arange(L)/sr
horn=sum(np.sin(2*np.pi*fr*tt)*a for fr,a in ((87.3,1),(130.8,0.8),(174.6,0.35),(261.6,0.15)))
add(0.15,horn*env(L,0.5,0.9),0.11)
# 3) water / air noise bed under the ship
L=int(2.4*sr); nz=rng.standard_normal(L); k=np.ones(300)/300; nz=np.convolve(nz,k,'same')*10
add(0,nz*env(L,0.4,0.8),0.05)
# 4) clock ticks from 3.6 to LOCK, getting slightly louder
tk=3.6; i=0
while tk<LOCK-0.05:
    L=int(0.06*sr); tt=np.arange(L)/sr
    hi=(np.sin(2*np.pi*(2100 if i%2==0 else 1650)*tt)+0.5*rng.standard_normal(L))*np.exp(-tt*110)
    add(tk,hi,0.10+0.08*(tk-3.6)/(LOCK-3.6)); tk+=0.4; i+=1
# 5) low pulse on car changes
for th in (2.2,3.6,6.2,8.8,11.4):
    L=int(0.7*sr); tt=np.arange(L)/sr; fr=40+60*np.exp(-tt*22)
    add(th,np.sin(2*np.pi*np.cumsum(fr)/sr)*np.exp(-tt*6),0.30)
# 6) LOCK: mechanical clack + deep boom, ticking stops
L=int(0.12*sr); tt=np.arange(L)/sr
add(LOCK,(rng.standard_normal(L)*np.exp(-tt*70)+np.sin(2*np.pi*900*tt)*np.exp(-tt*50)),0.45)
L=int(2.2*sr); tt=np.arange(L)/sr; fr=34+70*np.exp(-tt*12)
add(LOCK,np.sin(2*np.pi*np.cumsum(fr)/sr)*np.exp(-tt*2.0),0.55)
# 7) warm D major pad after the lock -> end
L=int((T-LOCK)*sr); tt=np.arange(L)/sr
pad=sum(np.sin(2*np.pi*f(m)*d*tt+p)/k for m in (38,50,57,62,66,69) for d,p,k in ((1,0,1),(1.003,0.7,1.4),(2,0.3,6)))
add(LOCK,pad*env(L,0.9,2.2),0.030)
# gentle plucks over the handover and end card
seq=[62,66,69,74,69,66,74,78]
tp=14.6; i=0
while tp<22.5:
    L=int(1.1*sr); tt=np.arange(L)/sr; fr=f(seq[i%8])
    add(tp,(np.sin(2*np.pi*fr*tt)+0.3*np.sin(4*np.pi*fr*tt))*np.exp(-tt*4.5),0.055); tp+=0.4; i+=1
# 8) key jingle at the handover (about 15.5)
for dt,fr in ((0,3100),(0.05,3900),(0.11,2700),(0.17,4300)):
    L=int(0.25*sr); tt=np.arange(L)/sr
    add(15.5+dt,np.sin(2*np.pi*fr*tt)*np.exp(-tt*26),0.035)
# 9) whoosh + hit into the orange flood (17.6) and the end card (19.4)
for th,g in ((17.6,0.42),(19.4,0.34)):
    L=int(0.5*sr); tt=np.arange(L)/sr; nz=rng.standard_normal(L); k=np.ones(40)/40; nz=np.convolve(nz,k,'same')*4
    add(th-0.5,nz*(tt/0.5)**3,0.07)
    L=int(1.8*sr); tt=np.arange(L)/sr; fr=36+60*np.exp(-tt*14)
    add(th,np.sin(2*np.pi*np.cumsum(fr)/sr)*np.exp(-tt*2.6),g)
k=np.hanning(15); k/=k.sum(); out=np.convolve(out,k,'same')
fade=np.ones(n); F=int(1.8*sr); fade[-F:]=np.linspace(1,0,F)**1.5; fade[:int(0.15*sr)]=np.linspace(0,1,int(0.15*sr))
out*=fade; out=np.tanh(out*1.6); out/=np.abs(out).max()/0.85
st=np.stack([out,np.roll(out,70)],1)
w=wave.open('assets/music.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
