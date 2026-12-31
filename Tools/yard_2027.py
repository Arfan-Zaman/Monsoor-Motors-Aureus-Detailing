import bpy, math, random, sys
import numpy as np
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def lin(h):
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)]
    return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]+[1]
def mat(n,col,metal=0,rough=.5,coat=0,emit=0,ior=None,trans=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=lin(col); b.inputs["Metallic"].default_value=metal; b.inputs["Roughness"].default_value=rough
    b.inputs["Coat Weight"].default_value=coat; b.inputs["Coat Roughness"].default_value=.03; b.inputs["Transmission Weight"].default_value=trans
    if ior: b.inputs["IOR"].default_value=ior
    if emit: b.inputs["Emission Color"].default_value=lin(col); b.inputs["Emission Strength"].default_value=emit
    return m
def area(loc,to,sx,sy,e,col="#FFFFFF"):
    l=bpy.data.lights.new("a","AREA"); l.shape="RECTANGLE"; l.size=sx; l.size_y=sy; l.energy=e; l.color=lin(col)[:3]
    o=bpy.data.objects.new("a",l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); return o
def world(col,s):
    w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes["Background"]; b.inputs[0].default_value=lin(col); b.inputs[1].default_value=s
def render(out,W,H,spp):
    sc.render.engine="CYCLES"; sc.cycles.samples=spp; sc.cycles.use_denoising=True
    p=bpy.context.preferences.addons["cycles"].preferences; p.compute_device_type="METAL"; p.get_devices()
    for d in p.devices: d.use=True
    sc.cycles.device="GPU"; sc.view_settings.view_transform="Standard"
    sc.render.resolution_x=W; sc.render.resolution_y=H; sc.render.filepath=out; bpy.ops.render.render(write_still=True); print("DONE",out)
def ss(a,b,x):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def link(o): sc.collection.objects.link(o); return o
def grid(name,X,Y,Z,mi,mats):
    n,m=X.shape; me=bpy.data.meshes.new(name)
    v=np.stack([X,Y,Z],-1).reshape(-1,3); i=np.arange(n*m).reshape(n,m)
    f=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4)
    me.from_pydata(v.tolist(),[],f.tolist()); [me.materials.append(x) for x in mats]
    me.polygons.foreach_set("material_index",mi.reshape(-1).astype(np.int32)); me.polygons.foreach_set("use_smooth",np.ones(len(f),bool)); me.update(); return me
args=sys.argv[sys.argv.index("--")+1:]
out,W,SPP=args[0],int(args[1]),int(args[2]); H=int(W*1.25)
random.seed(27)
glass=mat("glass","#010204",0,.5,0,ior=1.08); trim=mat("trim","#0A0D12",0,.4); 
headon=mat("hl","#FFF1DC",0,.2,0,30); headoff=mat("ho","#C9D3DE",.6,.12,1); tail=mat("tl","#7A1208",0,.2,1)
def car(paint,L,Wd,belt,cab,v0,v1,rs,fs,on):
    """top-seen car as a height field. v0..v1 cabin span, rs/fs rear and front glass slope lengths"""
    n,m=190,84; v=np.linspace(-1,1,n)[:,None]*np.ones((1,m)); u=np.ones((n,1))*np.linspace(-1,1,m)[None,:]
    hw=Wd/2*(1-.13*np.abs(v)**5-.02*np.cos(v*6)); X=u*hw; Y=v*L/2-np.sign(v)*(.26*u**2*np.abs(v)**5+.10*np.abs(u)**7*np.abs(v)**9)
    g=np.minimum(ss(v0,v0+rs,v),1-ss(v1-fs,v1,v)); gh=1-ss(.68,.93,np.abs(u)); c=np.minimum(g,gh)
    sh=belt*(1-np.abs(u)**14*.55)*(1-ss(.93,1,np.abs(v))*.45)*(1-.13*ss(.3,1,v)-.03*ss(.5,1,-v))
    crease=.018*np.exp(-((np.abs(u)-(.52+.12*(1-v)))/.045)**2)*ss(v1-.06,v1+.06,v)
    Z=sh+cab*c+crease; Z[0]=Z[-1]=.25; Z[:,0]=Z[:,-1]=.22
    cm=lambda A:(A[:-1,:-1]+A[1:,1:])/2
    U,V,G,GH,C=map(cm,(u,v,g,gh,c)); mi=np.zeros(U.shape,int)
    gl=(C>.07)&(C<.93); mi[gl]=1
    mi[gl&(np.abs(G-GH)<.085)]=0                              # A and C pillars
    mi[gl&(GH<G)&(np.abs(V-(v0+v1)/2+.03)<.018)]=2             # B pillar
    mi[(np.abs(V-(v1+.03))<.008)&(np.abs(U)<.86)]=2            # bonnet shut line
    mi[(np.abs(np.abs(U)-.86)<.012)&(V>v1+.03)&(V<.93)]=2
    mi[(V>.86)&(V<.955)&(np.abs(U)>.56)&(np.abs(U)<.95)]=3; mi[(V<-.93)&(np.abs(U)>.55)]=4
    return grid("car",X,Y,Z,mi,[paint,glass,trim,headon if on else headoff,tail])
P=lambda n,c,mt=.0,r=.28: mat(n,c,mt,r,1)
whites=[P("w1","#F7F5F2"),P("w2","#ECEDEE",.1),P("w3","#F7F5F2")]
org=[P("o1","#FF5F15",.15),P("o2","#FF5F15",.15)]
shapes=[(4.55,1.82,.86,.52,-.80,.34,.30,.30),(4.35,1.80,.92,.60,-.93,.36,.18,.26),(4.75,1.88,1.0,.70,-.95,.38,.13,.24),(4.05,1.74,.90,.60,-.96,.40,.16,.27)]
mk=lambda ps,on:[(car(p,*s,on),s) for p in ps for s in shapes]
fl_w=mk(whites,False); fl_o=mk(org,True)
wheel=trim
def place(x,y,rot,fleet,on):
    me,s=random.choice(fleet); o=link(bpy.data.objects.new("c",me)); a=rot+math.radians(random.uniform(-1.1,1.1))
    o.location=(x+random.uniform(-.05,.05),y+random.uniform(-.09,.09),0); o.rotation_euler=(0,0,a)
    f=Vector((-math.sin(a),math.cos(a),0)); r=Vector((math.cos(a),math.sin(a),0)); c=Vector(o.location)
    for sd in(-1,1):   # mirrors
        q=link(bpy.data.objects.new("m",mir)); q.location=c+f*(s[0]*.13)+r*sd*(s[1]/2+.05)+Vector((0,0,s[2]+.05)); q.rotation_euler=o.rotation_euler; q.scale=(.13,.09,.07)
        q.material_slots[0].link="OBJECT"; q.material_slots[0].material=me.materials[0]
        if on:
            l=bpy.data.lights.new("h","SPOT"); l.energy=2600; l.spot_size=math.radians(50); l.spot_blend=.9; l.color=lin("#FFD9B0")[:3]; l.shadow_soft_size=.05
            h=link(bpy.data.objects.new("h",l)); h.location=c+f*(s[0]/2+.05)+r*sd*.6+Vector((0,0,.62)); h.rotation_euler=(f*1+Vector((0,0,-.05))).to_track_quat("-Z","Y").to_euler()
bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8); t=bpy.context.object; mir=t.data; mir.materials.append(trim); bpy.data.objects.remove(t)
SP=2.5; CL=5.0; N=5; DW=N*SP; gap=3.6; line=mat("line","#C8D0DA",0,.6)
def bay(x,y,sx,sy):
    bpy.ops.mesh.primitive_plane_add(size=1,location=(x,y,.006)); o=bpy.context.object; o.scale=(sx,sy,1); o.data.materials.append(line)
K=3; HT=3*CL+2*K*SP
def row(x0,y,fleet,on,flip=0):
    for i in range(N): place(x0+(i+.5)*SP,y,math.pi*flip,fleet,on)
    for i in range(N+1): bay(x0+i*SP,y,.09,CL*.98)
def col(xc,y0,face,fleet,on):   # cars lying across, nose to `face`
    for i in range(K): place(xc,y0-(i+.5)*SP,-math.pi/2*face,fleet,on)
    for i in range(K+1): bay(xc,y0-i*SP,CL*.98,.09)
def digit(d,x0,fleet,on):
    top=HT/2; L=x0+CL/2; R=x0+DW-CL/2; yt=top-CL/2; c1=top-CL; ym=0; c2=c1-K*SP-CL; yb=-yt
    row(x0,yt,fleet,on,0)
    if d=="2": col(R,c1,1,fleet,on); row(x0,ym,fleet,on,0); col(L,c2,-1,fleet,on); row(x0,yb,fleet,on,1)
    if d=="0":
        for X,f in((L,-1),(R,1)):
            col(X,c1,f,fleet,on); col(X,c2,f,fleet,on)
            for yy in(.62,-.62)[:0]: pass
            place(X,1.25,-math.pi/2*f,fleet,on); place(X,-1.25,-math.pi/2*f,fleet,on)
        row(x0,yb,fleet,on,1)
    if d=="7":
        col(R,c1,1,fleet,on); place(R,1.25,-math.pi/2,fleet,on); place(R,-1.25,-math.pi/2,fleet,on); col(R,c2,1,fleet,on)
        for i in range(2): place(R,c2-(K+i+.5)*SP,-math.pi/2,fleet,on)
        for i in range(5): bay(R,1.25+1.25-i*SP,CL*.98,.09)
TW=4*DW+3*gap
for i,d in enumerate("2027"): digit(d,-TW/2+i*(DW+gap),fl_o if i==3 else fl_w,i==3)
# wet asphalt
bpy.ops.mesh.primitive_plane_add(size=400); fl=bpy.context.object; a=mat("asph","#132F54",0,.55); nt=a.node_tree; b=nt.nodes["Principled BSDF"]
tc=nt.nodes.new("ShaderNodeTexCoord")
def noise(sc_,det): q=nt.nodes.new("ShaderNodeTexNoise"); q.inputs["Scale"].default_value=sc_; q.inputs["Detail"].default_value=det; nt.links.new(tc.outputs["Object"],q.inputs["Vector"]); return q
n1=noise(.09,5); mr=nt.nodes.new("ShaderNodeMapRange"); mr.inputs[1].default_value=.42; mr.inputs[2].default_value=.6; mr.inputs[3].default_value=.40; mr.inputs[4].default_value=.56
nt.links.new(n1.outputs["Fac"],mr.inputs[0]); nt.links.new(mr.outputs[0],b.inputs["Roughness"])
n2=noise(9,8); bp=nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=.6; bp.inputs["Distance"].default_value=.03; nt.links.new(n2.outputs["Fac"],bp.inputs["Height"]); nt.links.new(bp.outputs[0],b.inputs["Normal"])
fl.data.materials.append(a)
world("#16365F",.35)
for A in (area((-46,30,30),(0,0,0),8,24,21000,"#FFFFFF"), area((48,-30,26),(0,0,0),8,24,7000,"#9DB9DA")): A.visible_glossy=False
area((-20,20,60),(0,0,0),3,60,5000,"#FFFFFF")
cd=bpy.data.cameras.new("c"); cam=link(bpy.data.objects.new("c",cd)); sc.camera=cam; cd.lens=60
vw=TW*1.12; d=vw*60/(36*.8); tilt=math.radians(9); tgt=Vector((0,-1.5,0))   # sensor fits height (36 mm), so width covers 28.8 mm
cam.location=tgt+Vector((0,-math.sin(tilt)*d,math.cos(tilt)*d)); cam.rotation_euler=(tilt,0,0)
render(out,W,H,SPP)
