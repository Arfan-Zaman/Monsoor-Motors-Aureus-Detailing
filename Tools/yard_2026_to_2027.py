"""Animated car yard: the 6 drives out, an orange 7 drives in. Renders only the moving part of the frame.
blender -b -P Tools/yard_2026_to_2027.py -- OUTDIR 1080 SPP plan|frames [f0 f1 | f,f,f]   (30 fps, 360 frames)"""
import sys, os, math
ARG=sys.argv[sys.argv.index("--")+1:]; OUT,W_,SPP_,MODE=ARG[0],int(ARG[1]),int(ARG[2]),ARG[3]
os.makedirs(OUT,exist_ok=True); sys.argv=sys.argv[:sys.argv.index("--")+1]+["x",str(W_),str(SPP_)]
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"yard_2027.py")).read()
src=src.replace('for i,d in enumerate("2027"): digit','for i,d in enumerate("202"): digit').replace("render(out,W,H,SPP)","")
exec(src)
FPS=30; NF=360; X0=-TW/2+3*(DW+gap); LX=X0+CL/2; RX=X0+DW-CL/2; rowx=[X0+(i+.5)*SP for i in range(N)]
UP,RT,DN,LF=0,-math.pi/2,math.pi,math.pi/2
def walk(x,y,h,segs,back=False):
    """dense path of (x,y,heading). segs: ('S',len) or ('A',radius,turn) with turn +1 = left"""
    P_=[(x,y,h)]; ds=.05; sg=-1 if back else 1
    for s in segs:
        n=int((s[1] if s[0]=="S" else abs(s[1])*math.pi/2)/ds)
        for _ in range(n):
            if s[0]=="A": h+=sg*s[2]*ds/s[1]
            x+=-math.sin(h)*ds*sg; y+=math.cos(h)*ds*sg; P_.append((x,y,h))
    return P_
cars=[]   # dict(path, t0, kind, spec)
def out_(x,y,h,segs,t0): cars.append(dict(p=walk(x,y,h,segs+[("S",45)]),t=t0,k="out"))
def in_(x,y,h,segs,t1): cars.append(dict(p=walk(x,y,h,segs+[("S",34)],True),t=t1,k="in"))
for i,y in enumerate((-3.75,-6.25,-8.75)): out_(RX,y,RT,[],1.2+.12*i)
for i,y in enumerate((8.75,6.25,3.75)): out_(LX,y,RT,[],1.3+.12*i)
for k,i in enumerate(range(4,-1,-1)):
    out_(rowx[i],12.5,UP,[("S",1.4),("A",5,-1)],1.4+.24*k)
    out_(rowx[i],-12.5,DN,[("S",1.4),("A",5,1)],1.75+.24*k)
    out_(rowx[i],0,UP,[("S",.7),("A",4.6,-1)],2.7+.24*k)
for i,y in enumerate((-3.75,-6.25,-8.75)): out_(LX,y,RT,[],2.45+.12*i)
for i in range(5): in_(rowx[i],12.5,DN,[("S",2.2),("A",5,1)],8.6+.2*i)
for i in range(10): in_(RX,8.75-2.5*i,LF,[],8.62+.11*i)
def pose(c,t):
    n=len(c["p"])-1; L=n*.05
    if c["k"]=="out": s=0 if t<c["t"] else .5*13*(t-c["t"])**2
    else:
        T=2.2; q=min(1,max(0,(c["t"]-t)/T)); s=L*q**2 if t>c["t"]-T else 1e9
    i=int(s/.05); vis=i<n
    j=min(i,n-1); f=min(1,s/.05-j) if vis else 0; a,b=c["p"][j],c["p"][j+1]
    return [a[m]+(b[m]-a[m])*f for m in range(3)]+[vis]
random.seed(99); 
for c in cars: c["s"]=random.choice(shapes)
def corners(x,y,h,s,m=-.05):
    l,w=s[0]/2+m,s[1]/2+m; fx,fy=-math.sin(h),math.cos(h); return [(x+fx*a*l+fy*b*w,y+fy*a*l-fx*b*w) for a,b in((1,1),(1,-1),(-1,-1),(-1,1))]
def hit(A,B):
    for P_ in(A,B):
        for i in range(2):
            ax=(P_[i+1][0]-P_[i][0],P_[i+1][1]-P_[i][1]); a=[p[0]*ax[0]+p[1]*ax[1] for p in A]; b=[p[0]*ax[0]+p[1]*ax[1] for p in B]
            if max(a)<min(b) or max(b)<min(a): return False
    return True
bad={}
for f in range(NF):
    q=[(i,corners(*pose(c,f/FPS)[:3],c["s"])) for i,c in enumerate(cars) if pose(c,f/FPS)[3]]
    for a in range(len(q)):
        for b in range(a): 
            if hit(q[a][1],q[b][1]): bad.setdefault((q[b][0],q[a][0]),[]).append(f)
print("PLAN cars",len(cars),"collisions",{k:(v[0],v[-1]) for k,v in bad.items()},"last out",max(f for f in range(NF) if any(c["k"]=="out" and pose(c,f/FPS)[3] and pose(c,f/FPS)[0]<TW*.56+3 for c in cars))/FPS)
if MODE=="plan": sys.exit()
# --- build moving cars
for c in cars:
    s=c["s"]; on=c["k"]=="in"; me=car(random.choice(org) if on else random.choice(whites),*s,True)
    e=link(bpy.data.objects.new("rig",None)); o=link(bpy.data.objects.new("mv",me)); o.parent=e; c["e"]=e; c["obs"]=[o]
    hm=headon.copy(); o.material_slots[3].link="OBJECT"; o.material_slots[3].material=hm; c["hm"]=hm; c["l"]=[]
    for sd in(-1,1):
        q=link(bpy.data.objects.new("m",mir)); q.parent=e; q.location=(sd*(s[1]/2+.05),s[0]*.13,s[2]+.05); q.scale=(.13,.09,.07); q.material_slots[0].link="OBJECT"; q.material_slots[0].material=me.materials[0]; c["obs"].append(q)
        l=bpy.data.lights.new("h","SPOT"); l.spot_size=math.radians(50); l.spot_blend=.9; l.color=lin("#FFD9B0")[:3]; l.shadow_soft_size=.05
        h=link(bpy.data.objects.new("h",l)); h.parent=e; h.location=(sd*.6,s[0]/2+.05,.62); h.rotation_euler=Vector((0,1,-.05)).to_track_quat("-Z","Y").to_euler(); c["l"].append(h)
nb=len(bpy.data.objects); before=set(bpy.data.objects)
def bays(): r=set(bpy.data.objects)-before; before.update(r); return list(r)
for i in range(6): bay(X0+i*SP,12.5,.09,CL*.98)
for i in range(5): bay(RX,-2.5-i*SP,CL*.98,.09)
bays()
for y in(0,-12.5):
    for i in range(6): bay(X0+i*SP,y,.09,CL*.98)
for i in range(4): bay(LX,10-i*SP,CL*.98,.09); bay(LX,-2.5-i*SP,CL*.98,.09)
b6=bays()
for i in range(5): bay(RX,10-i*SP,CL*.98,.09)
for i in range(2): bay(RX,-12.5-i*SP,CL*.98,.09)
b7=bays(); base={o:o.scale.copy() for o in b6+b7}
def setf(f):
    for c in cars:
        vis=pose(c,f/FPS)[3]
        for o in c["obs"]: o.hide_render=not vis
        t=f/FPS
        g=float(ss(c["t"]-.35,c["t"]-.2,t)) if c["k"]=="out" else 1.
        if c["k"]=="in":   # settle, then two quick flashes like a remote lock
            g=1-.45*float(ss(c["t"]+.1,c["t"]+.5,t))
            if 9.8<t<9.95 or 10.1<t<10.25: g=1.25
        c["hm"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=.6+30*g
        for h in c["l"]: h.data.energy=2600*g; h.hide_render=(not vis) or g<.01
    k=float(ss(5.6,7.0,f/FPS))
    for grp,v in((b6,1-k),(b7,k)):
        for o in grp:
            s=base[o]; thin=0 if s[0]<s[1] else 1; o.scale[thin]=s[thin]*max(v,1e-4); o.hide_render=v<.02
for c in cars:   # keyed so the renderer can blur fast cars
    for f in range(NF+1):
        x,y,h,_=pose(c,f/FPS); c["e"].location=(x,y,0); c["e"].rotation_euler=(0,0,h); c["e"].keyframe_insert("location",frame=f); c["e"].keyframe_insert("rotation_euler",frame=f)
import bpy
r=sc.render; r.engine="CYCLES"; r.fps=FPS; r.use_motion_blur=True; r.motion_blur_shutter=.5; r.use_persistent_data=True; sc.cycles.samples=SPP; sc.cycles.use_denoising=True; sc.cycles.seed=3
p=bpy.context.preferences.addons["cycles"].preferences; p.compute_device_type="METAL"; p.get_devices()
for d in p.devices: d.use=True
sc.cycles.device="GPU"; sc.view_settings.view_transform="Standard"; r.resolution_x=W; r.resolution_y=H; r.image_settings.file_format="PNG"
fr=[int(x) for x in ARG[4].split(",")] if len(ARG)==5 else range(int(ARG[4]),int(ARG[5]))
import time
for f in fr:
    fp=f"{OUT}/{f:04d}.png"
    if os.path.exists(fp): continue
    t0=time.time(); sc.frame_set(f); setf(f)
    if f==0: r.use_border=False
    else: r.use_border=True; r.use_crop_to_border=False; r.border_min_x=.5; r.border_max_x=1; r.border_min_y=.18; r.border_max_y=1
    r.filepath=fp; bpy.ops.render.render(write_still=True); print("FRAME",f,round(time.time()-t0,1),flush=True)
