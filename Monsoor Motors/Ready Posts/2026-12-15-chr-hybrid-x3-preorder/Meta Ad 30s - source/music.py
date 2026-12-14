import numpy as np, wave
sr=44100; T=30.0; n=int(sr*T); t=np.arange(n)/sr
out=np.zeros(n)
def note(f): return 440*2**((f-69)/12)
chords=[[45,57,60,64,71],[41,53,57,60,64],[48,55,60,64,67],[43,55,59,62,69]]  # Am9 Fmaj7 C G6/9
bar=2.4
def env(len_s,a,r):
    m=int(len_s*sr); e=np.ones(m); A=int(a*sr); R=int(r*sr)
    e[:A]=np.linspace(0,1,A)**2; e[-R:]=np.linspace(1,0,R)**2; return e
# pad
for b in range(int(T/bar)+1):
    s=int(b*bar*sr); 
    if s>=n: break
    L=min(n-s,int((bar+0.6)*sr)); tt=np.arange(L)/sr; e=env(L/sr,0.5,0.6)
    for m in chords[b%4]:
        f=note(m)
        w=sum(np.sin(2*np.pi*f*d*tt+ph)/(k) for d,ph,k in [(1,0,1),(1.003,1,1.2),(0.997,2,1.2),(2,0.5,5),(3,0.2,12)])
        out[s:s+L]+=0.035*w*e
# arp plucks from 4.8 to 27
seq=[0,2,3,4,3,2,4,3]
tq=4.8; i=0
while tq<27.0:
    b=int(tq/bar); m=chords[b%4][seq[i%8]]+12
    L=int(0.9*sr); s=int(tq*sr); L=min(L,n-s); tt=np.arange(L)/sr
    f=note(m); w=(np.sin(2*np.pi*f*tt)+0.3*np.sin(4*np.pi*f*tt))*np.exp(-tt*5.5)
    gain=0.06*(0.6+0.4*min(1,(tq-4.8)/6))
    out[s:s+L]+=gain*w; tq+=0.3; i+=1
# soft kick on beats 4.8..27, heavier on bar starts
tb=4.8
while tb<27.01:
    L=int(0.35*sr); s=int(tb*sr); L=min(L,n-s); tt=np.arange(L)/sr
    f=45+70*np.exp(-tt*28); ph=2*np.pi*np.cumsum(f)/sr
    strong=abs((tb/bar)-round(tb/bar))<1e-6
    out[s:s+L]+=(0.34 if strong else 0.16)*np.sin(ph)*np.exp(-tt*9)
    tb+=0.6
# bass root
for b in range(2,int(27/bar)):
    s=int(b*bar*sr); L=int(bar*sr); tt=np.arange(L)/sr
    f=note(chords[b%4][0]-12); out[s:s+L]+=0.10*np.sin(2*np.pi*f*tt)*env(bar,0.05,0.3)
# impact hits at 2.4 (reveal) and 27 (end card)
rng=np.random.default_rng(7)
for th,g in [(2.4,0.25),(27.0,0.4)]:
    L=int(2.2*sr); s=int(th*sr); L=min(L,n-s); tt=np.arange(L)/sr
    f=38+50*np.exp(-tt*10); out[s:s+L]+=g*np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-tt*2.2)
    nz=rng.standard_normal(L); k=np.ones(400)/400; nz=np.convolve(nz,k,'same')*14
    out[s:s+L]+=g*0.25*nz*np.exp(-tt*3)
# risers before 2.4 and 27
for th in [2.4,27.0]:
    L=int(1.2*sr); s=int((th-1.2)*sr); tt=np.arange(L)/sr
    nz=rng.standard_normal(L); k=np.ones(60)/60; nz=np.convolve(nz,k,'same')*4
    out[s:s+L]+=0.05*nz*(tt/1.2)**3
# simple lowpass for warmth
k=np.hanning(31); k/=k.sum(); out=np.convolve(out,k,'same')
fade=np.ones(n); F=int(1.6*sr); fade[-F:]=np.linspace(1,0,F)**1.5; fade[:int(0.3*sr)]=np.linspace(0,1,int(0.3*sr))
out*=fade; out/=np.abs(out).max()/0.8
st=np.stack([out,np.roll(out,90)],1)
w=wave.open('assets/music.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
