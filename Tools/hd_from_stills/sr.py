import sys,time,os,torch,cv2,numpy as np
from spandrel import ModelLoader
D=__import__('os').environ['HD_WORK'].rstrip('/')+'/hd/'
m=ModelLoader().load_from_file(''+__import__('os').path.expanduser('~')+'/Models/realesrgan/RealESRGAN_x4plus.pth').eval().to('mps').half()
ids=eval(sys.argv[1])
t=time.time();n=0
for i in ids:
    o=f'{D}sr/{i:04d}.png'
    if os.path.exists(o): continue
    im=cv2.imread(f'{D}src/{i:04d}.png')[:,:,::-1].copy()
    x=torch.from_numpy(im).permute(2,0,1)[None].half().to('mps').div(255)
    with torch.inference_mode(): y=m(x)
    y=(y[0].float().clamp(0,1).permute(1,2,0).cpu().numpy()*255).round().astype('uint8')[:,:,::-1]
    y=cv2.resize(y,(1080,1922),interpolation=cv2.INTER_AREA)[1:1921]
    cv2.imwrite(o+'.tmp.png',y);os.rename(o+'.tmp.png',o);n+=1
    if n%25==0: print(n,round(time.time()-t),flush=True)
print('done',n,round((time.time()-t)/max(n,1),2),'s/frame')
