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
    sc.cycles.device="GPU"; sc.view_settings.view_transform="AgX"; sc.view_settings.look="AgX - Medium High Contrast"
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
out,W,SPP,font=args[0],int(args[1]),int(args[2]),args[3]; H=int(W*1.25)
from mathutils.bvhtree import BVHTree
rng=np.random.default_rng(5)
paint=mat("paint","#0A2C57",.55,.24,1); black=mat("blk","#03060B",0,.35); drl=mat("drl","#E9FFFF",0,.2,0,14); glass=mat("gl","#03070D",0,.03,1); lens=mat("lens","#0A1420",.2,.05,1)
water=mat("water","#FFFFFF",0,0,0,0,1.33,1)
_n=water.node_tree; _b=_n.nodes["Principled BSDF"]; _l=_n.nodes.new("ShaderNodeLayerWeight"); _l.inputs[0].default_value=.35; _r=_n.nodes.new("ShaderNodeMapRange")
_r.inputs[1].default_value=.15; _r.inputs[2].default_value=.9; _r.inputs[3].default_value=.015; _r.inputs[4].default_value=.5
_n.links.new(_l.outputs["Facing"],_r.inputs[0]); _n.links.new(_r.outputs[0],_b.inputs["Emission Strength"]); _b.inputs["Emission Color"].default_value=lin("#BFF1F4")  # studio wrap light on each bead
# bonnet: x across, y from nose (0) to windscreen (1.2), units metres
def hgt(x,y):
    crown=-.16*x**2-.55*np.maximum(0,np.abs(x)-.62)**2; nose=-.30*np.maximum(0,.30-y)**1.6*2.2
    cx=.545+.10*y; cr=.016*np.tanh((np.abs(x)-cx)/.016)
    return .09*y+crown+nose+cr
def hg0(x,y): return .09*y-.16*x**2-.55*np.maximum(0,np.abs(x)-.62)**2-.66*np.maximum(0,.30-y)**1.6-.016
def edge(y): return .70+.10*ss(0,1.2,y)
n,m=420,420; yy=np.linspace(0,1.22,n)[:,None]*np.ones((1,m)); uu=np.ones((n,1))*np.linspace(-1,1,m)[None,:]
X=uu*edge(yy); Y=yy-.0+.10*(uu**2)*(1-ss(0,.5,yy)); Z=hgt(X,yy)
link(bpy.data.objects.new("bonnet",grid("b",X,Y,Z,np.zeros((n-1,m-1),int),[paint])))
for sd in(-1,1):   # wings either side of a shut line
    t=np.linspace(0,1,60)[None,:]*np.ones((n,1)); XX=edge(yy[:,:1])*1.008+t*.34; YY=yy[:,:1]+.10*(1-ss(0,.5,yy[:,:1]))+0*t; ZZ=hgt(edge(yy[:,:1]),yy[:,:1])+.004-.5*t**2*.34-.10*t
    mi=np.zeros((n-1,59),int); link(bpy.data.objects.new("wing",grid("w",sd*XX,YY,ZZ,mi,[paint])))
# windscreen + scuttle
g=np.linspace(0,1,40)[:,None]*np.ones((1,60)); q=np.ones((40,1))*np.linspace(-1,1,60)[None,:]
link(bpy.data.objects.new("ws",grid("ws",q*(.84-.1*g),1.30+g*.75-.06*q**2,.09+g*.42-.10*q**2,np.zeros((39,59),int),[glass])))
link(bpy.data.objects.new("sc",grid("sc",q*.78,1.19+g*.2,np.full(g.shape,-.10),np.zeros((39,59),int),[black])))
# headlights: dark lens with light signature, below the nose
for sd in(-1,1):
    t=np.linspace(0,1,80)[:,None]*np.ones((1,24)); k=np.ones((80,1))*np.linspace(0,1,24)[None,:]
    x=.40+t*.50; y0=.10*(x/.70)**2; YY=y0-.015-k*(.10+.05*t); ZZ=hg0(np.minimum(x,.70),0*x)-.012-k*.10-.25*np.maximum(0,x-.70)
    link(bpy.data.objects.new("lens",grid("ln",sd*x,YY,ZZ,np.zeros((79,23),int),[lens])))
    c=bpy.data.curves.new("d","CURVE"); c.dimensions="3D"; c.bevel_depth=.0065; sp=c.splines.new("POLY"); pts=[(sd*(.42+i*.0118),.10*((.42+i*.0118)/.70)**2-.045,float(hg0(np.array(min(.42+i*.0118,.70)),np.array(0.)))-.018-.25*max(0,.42+i*.0118-.70),1) for i in range(40)]
    sp.points.add(39); [setattr(p,"co",v) for p,v in zip(sp.points,pts)]; c.materials.append(drl); link(bpy.data.objects.new("drl",c))
link(bpy.data.objects.new("grille",grid("gr",q*.42,-.02-g*.5,hgt(q*.42,0*q)-.03-g*.35,np.zeros((39,59),int),[black])))
# digit mask in bonnet coordinates
cu=bpy.data.curves.new("t","FONT"); cu.body="2027"; cu.font=bpy.data.fonts.load(font); cu.align_x="CENTER"; cu.size=1; cu.space_character=1.04; o=link(bpy.data.objects.new("t",cu)); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o)
vs=np.array([v.co for v in me.vertices]); sx=1.02/np.ptp(vs[:,0]); sy=.56/np.ptp(vs[:,1]); vs[:,0]=(vs[:,0]-vs[:,0].mean()*0-(vs[:,0].max()+vs[:,0].min())/2)*sx; vs[:,1]=(vs[:,1]-vs[:,1].min())*sy+.36
bv=BVHTree.FromPolygons([(a,b,0) for a,b,_ in vs],[tuple(p.vertices) for p in me.polygons])
inside=lambda x,y: bv.ray_cast(Vector((x,y,1)),Vector((0,0,-1)))[0] is not None
def near(x,y,r): return all(inside(x+r*math.cos(t),y+r*math.sin(t)) for t in (0,1.57,3.14,4.71))
def away(x,y,r): return not any(inside(x+r*math.cos(t),y+r*math.sin(t)) for t in np.linspace(0,6.28,9)) 
cell=.03; G={}; drops=[]
def free(x,y,r,gapk):
    a,b=int(x//cell),int(y//cell)
    for i in range(a-1,a+2):
        for j in range(b-1,b+2):
            for (X_,Y_,R_) in G.get((i,j),()):
                if (x-X_)**2+(y-Y_)**2<((r+R_)*gapk)**2: return False
    return True
def add(x,y,r): G.setdefault((int(x//cell),int(y//cell)),[]).append((x,y,r)); drops.append((x,y,r))
for r0,tries in((.0125,1500),(.0095,5000),(.0068,12000),(.0044,26000),(.0028,40000)):
    for _ in range(tries):
        x=rng.uniform(-.64,.64); y=rng.uniform(.34,.98); r=r0*rng.uniform(.85,1.12)
        if near(x,y,r*.95) and free(x,y,r,1.04): add(x,y,r)
nd=len(drops)
for _ in range(1500):   # fine mist elsewhere, kept clear of the numbers
    x=rng.uniform(-.72,.72); y=rng.uniform(.06,1.16); r=.0011+.0022*rng.random()**4
    if abs(x)<edge(np.array(y))-.02 and away(x,y,.02) and free(x,y,r,1.5): add(x,y,r)
print("drops",nd,len(drops))
bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=16); s=bpy.context.object; dm=s.data; bpy.data.objects.remove(s)
for p in dm.polygons: p.use_smooth=True
dm.materials.append(water)
for x,y,r in drops:
    d=link(bpy.data.objects.new("d",dm)); e=.002; z=float(hgt(np.array(x),np.array(y)))
    nrm=Vector((-(float(hgt(np.array(x+e),np.array(y)))-z)/e,-(float(hgt(np.array(x),np.array(y+e)))-z)/e,1)).normalized()
    # the bonnet mesh bows forward near the nose; follow it
    yo=.10*((x/float(edge(np.array(y))))**2)*(1-float(ss(0,.5,np.array(y)))); k=rng.uniform(.92,1.1)
    d.location=Vector((x,y+yo,z))+nrm*r*.28; d.rotation_euler=nrm.to_track_quat("Z","Y").to_euler(); d.scale=(r*k,r/k,r*.74)
# studio: long aqua and white tubes that streak across the paint
def tube(x0,y0,z0,x1,y1,z1,rad,m):
    c=bpy.data.curves.new("tb","CURVE"); c.dimensions="3D"; c.bevel_depth=rad; p=c.splines.new("POLY"); p.points.add(1); p.points[0].co=(x0,y0,z0,1); p.points[1].co=(x1,y1,z1,1); c.materials.append(m); o=link(bpy.data.objects.new("tb",c)); o.visible_camera=False
aq=mat("aq","#00C8C8",0,.5,0,26); wh=mat("wh","#F2FBFF",0,.5,0,16)
tube(-3,3.1,1.9,3,3.1,1.9,.03,wh); tube(-3,3.6,2.9,3,3.6,2.9,.035,aq)
for sd in(-1,1): tube(sd*2.3,-.5,1.5,sd*2.1,4,1.7,.04,aq)
for A in (area((0,2.9,2.4),(0,.6,0),3.2,.25,70,"#E8FAFF"), area((-1.8,-.6,1.6),(0,.5,0),.5,1.6,14,"#FFFFFF"), area((1.8,-.6,1.6),(0,.5,0),.5,1.6,10,"#00C8C8")): A.visible_glossy=False; A.visible_camera=False
K_=area((-1.1,1.2,3.0),(0,.6,0),.12,.12,14,"#FFFFFF"); K_.visible_camera=False
wc=bpy.data.collections.new("beads"); [wc.objects.link(o) for o in bpy.data.objects if o.data==dm]; K_.light_linking.receiver_collection=wc; K_.data.energy=30; K_.data.size=K_.data.size_y=.3
world("#071A33",.5)
_t=sc.world.node_tree; _lp=_t.nodes.new("ShaderNodeLightPath"); _m=_t.nodes.new("ShaderNodeMapRange"); _m.inputs[3].default_value=.5; _m.inputs[4].default_value=0
_t.links.new(_lp.outputs["Is Camera Ray"],_m.inputs[0]); _t.links.new(_m.outputs[0],_t.nodes["Background"].inputs[1])
cd=bpy.data.cameras.new("c"); cam=link(bpy.data.objects.new("c",cd)); sc.camera=cam; cd.lens=62; tg=Vector((0,.60,0)); cam.location=(0,-1.55,3.05); cam.rotation_euler=(tg-cam.location).to_track_quat("-Z","Y").to_euler()
sc.cycles.max_bounces=14; sc.cycles.transmission_bounces=10
render(out,W,H,SPP)
