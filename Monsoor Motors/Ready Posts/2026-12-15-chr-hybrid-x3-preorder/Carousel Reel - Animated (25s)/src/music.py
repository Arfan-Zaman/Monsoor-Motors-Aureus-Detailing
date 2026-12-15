import numpy as np, wave
sr=44100; T=25.2; n=int(sr*T); out=np.zeros(n); rng=np.random.default_rng(9)
def add(t,sig,g=1.0):
    s=int(t*sr); L=min(len(sig),n-s)
    if L>0: out[s:s+L]+=g*sig[:L]
def env(L,a,r):
    e=np.ones(L); A=max(1,int(a*sr)); R=max(1,int(r*sr)); e[:A]=np.linspace(0,1,A)**2; e[-R:]=np.linspace(1,0,R)**2; return e
def note(m): return 440*2**((m-69)/12)
def lp(x,k): k=np.ones(k)/k; return np.convolve(x,k,'same')
bar=2.4; beat=0.6
chords=[[50,57,62,65,69],[46,53,58,62,65],[43,50,55,58,62],[45,52,57,61,64]]  # Dm9 Bb G-m A
for b in range(11):
    t0=b*bar; L=int((bar+0.5)*sr); tt=np.arange(L)/sr
    pad=sum(np.sin(2*np.pi*note(m)*d*tt+p)/k for m in chords[b%4] for d,p,k in ((1,0,1),(1.004,1,1.4),(2,.3,6)))
    add(t0,pad*env(L,0.3,0.5),0.022)
    L=int(bar*sr); tt=np.arange(L)/sr; add(t0,np.sin(2*np.pi*note(chords[b%4][0]-12)*tt)*env(L,0.03,0.3),0.09)
# kick on beats, hat on offbeats (start at bar 1)
t=bar
while t<T-1.2:
    L=int(0.3*sr); tt=np.arange(L)/sr; fr=48+80*np.exp(-tt*30)
    add(t,np.sin(2*np.pi*np.cumsum(fr)/sr)*np.exp(-tt*10),0.32 if abs((t/bar)-round(t/bar))<1e-6 else 0.18)
    L=int(0.05*sr); tt=np.arange(L)/sr; add(t+0.3,rng.standard_normal(L)*np.exp(-tt*120),0.03)
    t+=beat
# arp plucks
seq=[0,2,4,3,2,4,3,1]; t=bar; i=0
while t<T-1.5:
    b=int(t/bar); m=chords[b%4][seq[i%8]]+12; L=int(0.8*sr); tt=np.arange(L)/sr
    add(t,(np.sin(2*np.pi*note(m)*tt)+0.3*np.sin(4*np.pi*note(m)*tt))*np.exp(-tt*6),0.05); t+=0.3; i+=1
# swipe whoosh before each slide lands, tick as the price settles
for k in range(10):
    s=k*bar
    if k>0:
        L=int(0.55*sr); tt=np.arange(L)/sr
        add(s-0.15,lp(rng.standard_normal(L),14)*3.2*np.sin(np.pi*tt/tt[-1])**2,0.1)
    L=int(0.08*sr); tt=np.arange(L)/sr
    add(s+1.45,np.sin(2*np.pi*2300*tt)*np.exp(-tt*70)+0.4*rng.standard_normal(L)*np.exp(-tt*140),0.06)
# end hit and resolve
L=int(2.4*sr); tt=np.arange(L)/sr; fr=36+60*np.exp(-tt*12); add(9*bar,np.sin(2*np.pi*np.cumsum(fr)/sr)*np.exp(-tt*2.2),0.45)
L=int(3.6*sr); tt=np.arange(L)/sr
add(9*bar,sum(np.sin(2*np.pi*note(m)*tt)/k for m,k in ((50,1),(62,1.3),(66,1.6),(69,1.8),(74,2.5)))*env(L,0.2,2.4),0.05)
fade=np.ones(n); F=int(1.2*sr); fade[-F:]=np.linspace(1,0,F)**1.5; fade[:int(0.1*sr)]=np.linspace(0,1,int(0.1*sr)); out*=fade
out=np.tanh(out*1.4); out/=np.abs(out).max()/0.78
st=np.stack([out,np.roll(out,70)],1)
w=wave.open('assets/music.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
print('ok')
