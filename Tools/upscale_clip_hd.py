"""Free HD finish for a short AI draft clip: Real-ESRGAN on the moving frames, blended into the sharp 2K start/end stills it was made from.
/opt/miniconda3/bin/python -I Tools/upscale_clip_hd.py CLIP.mp4 START.png END.png OUTDIR T_IN T_OUT [W H]   (stills hold before T_IN and after T_OUT, 0.33 s blends)"""
import sys, subprocess, pathlib, time
import numpy as np, torch
from PIL import Image
from spandrel import ModelLoader
clip,st,en,out,t0,t1=sys.argv[1:7]; W,H=(int(x) for x in (sys.argv[7:9] or (1080,1440))); t0,t1=float(t0),float(t1)
w,h,fr=subprocess.run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=width,height,r_frame_rate","-of","csv=p=0",clip],capture_output=True,text=True).stdout.strip().split(",")[:3]
w,h=int(w),int(h); a,b=fr.split("/"); fps=int(a)/int(b)
raw=subprocess.run(["ffmpeg","-v","error","-i",clip,"-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout; V=np.frombuffer(raw,np.uint8).reshape(-1,h,w,3)
import os; net=ModelLoader(device="mps").load_from_file(os.path.expanduser("~/Models/realesrgan/RealESRGAN_x4plus.pth")).eval().half()
fit=lambda p: np.asarray(Image.open(p).convert("RGB").resize((W,H),Image.LANCZOS)).astype(np.float32)
A,Z=fit(st),fit(en); o=pathlib.Path(out); o.mkdir(parents=True,exist_ok=True)
def up(f):
    x=torch.from_numpy(f.astype(np.float32)/255).permute(2,0,1)[None]; ys=[]
    for y in range(0,h,376):
        p0,p1=max(0,y-16),min(h,y+376+16)
        with torch.no_grad(): r=net(x[:,:,p0:p1].half().to("mps")).float().cpu()
        ys.append(r[:,:,(y-p0)*4:(y-p0+min(376,h-y))*4])
    r=(torch.cat(ys,2)[0].clamp(0,1).permute(1,2,0).numpy()*255).astype(np.uint8); return np.asarray(Image.fromarray(r).resize((W,H),Image.LANCZOS)).astype(np.float32)
for i,f in enumerate(V):
    q=o/f"{i:04d}.png"
    if q.exists(): continue
    t=i/fps; s=time.time(); a=min(1,max(0,(t-t0)/.33)); z=min(1,max(0,(t-t1)/.33))
    y=A if a==0 else Z if z==1 else up(f)
    if 0<a<1: y=A*(1-a)+y*a
    if 0<z<1: y=y*(1-z)+Z*z
    Image.fromarray(np.clip(y,0,255).astype(np.uint8)).save(q); print("UP",i,round(time.time()-s,1),flush=True)
