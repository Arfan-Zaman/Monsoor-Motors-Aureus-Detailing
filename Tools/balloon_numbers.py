"""Inflated foil-balloon numbers, transparent PNG. Free, local.
blender -b -P Tools/balloon_numbers.py -- <text> <font.ttf> <monsoor|aureus> <out.png> [width] [samples]"""
import bpy, sys, math
from mathutils import Vector
a = sys.argv[sys.argv.index("--")+1:]
text, font, look, out = a[:4]
W = int(a[4]) if len(a) > 4 else 1080
SPP = int(a[5]) if len(a) > 5 else 64
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
fnt = bpy.data.fonts.load(font)

def lin(h):
    c = [int(h[i:i+2], 16)/255 for i in (1, 3, 5)]
    return [x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c]+[1]

def foil(name, col, metal, rough):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = lin(col)
    b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough
    b.inputs["Coat Weight"].default_value = .6
    b.inputs["Coat Roughness"].default_value = .05
    return m

if look == "monsoor":
    mats = [foil("orange", "#FF5F15", .55, .2)]*4
else:
    chrome = foil("chrome", "#E4EAF0", 1, .09); aqua = foil("aqua", "#00A8A8", .75, .15)
    mats = [chrome, chrome, chrome, aqua]

x = 0; objs = []
for i, ch in enumerate(text):
    cu = bpy.data.curves.new(ch, "FONT"); cu.body = ch; cu.font = fnt; cu.size = 3
    cu.extrude = .10; cu.resolution_u = 10
    o = bpy.data.objects.new(f"n{i}", cu); sc.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o; o.select_set(True)
    bpy.ops.object.convert(target="MESH")
    r = o.modifiers.new("r", "REMESH"); r.mode = "VOXEL"; r.voxel_size = .035
    bpy.ops.object.modifier_apply(modifier="r")
    for v in o.data.vertices: v.co.y *= 1.4  # taller digits suit portrait posts
    xs = [v.co.x for v in o.data.vertices]
    for v in o.data.vertices: v.co.x -= min(xs)
    w = max(xs)-min(xs)
    c = o.modifiers.new("c", "CLOTH"); s = c.settings
    s.quality = 8; s.mass = .3; s.use_pressure = True; s.uniform_pressure_force = 14
    s.tension_stiffness = 40; s.compression_stiffness = 40; s.shear_stiffness = 20
    s.bending_stiffness = .15; s.shrink_min = -.06
    s.effector_weights.gravity = 0; c.collision_settings.use_collision = False
    c.point_cache.frame_end = 40
    o.select_set(False)
    o["w"] = w; o.location.x = x; x += w*1.06+.10; objs.append(o)
    o.data.materials.append(mats[i])
sc.frame_end = 40
for f in range(1, 41): sc.frame_set(f)
dg = bpy.context.evaluated_depsgraph_get()
for i, o in enumerate(objs):
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    o.modifiers.clear(); o.data = me
    cx = sum((v.co for v in me.vertices), Vector())/len(me.vertices)
    for v in me.vertices: v.co -= cx
    o.location += cx
    for p in me.polygons: p.use_smooth = True
    sm = o.modifiers.new("s", "CORRECTIVE_SMOOTH"); sm.factor=.4; sm.iterations = 3; sm.use_only_smooth=True
    ss = o.modifiers.new("ss", "SUBSURF"); ss.render_levels = 1
    o.rotation_euler = (math.radians(90), math.radians([-5, 4, -3, 6][i % 4]), math.radians([6, -4, 5, -6][i % 4]))
    o.location = (o.location.x, [0, -.15, 0, -.1][i % 4], o.location.y+[0, .12, -.06, .1][i % 4])
bpy.context.view_layer.update()
pts = [o.matrix_world @ v.co for o in objs for v in o.data.vertices]
lo = Vector([min(p[k] for p in pts) for k in range(3)]); hi = Vector([max(p[k] for p in pts) for k in range(3)])
mid = (lo+hi)/2; bw = hi.x-lo.x; bh = hi.z-lo.z

def area(loc, size, e, col, sy=None):
    l = bpy.data.lights.new("a", "AREA"); l.energy = e; l.size = size; l.color = lin(col)[:3]
    if sy: l.shape = "RECTANGLE"; l.size_y = sy
    o = bpy.data.objects.new("a", l); sc.collection.objects.link(o)
    o.location = mid+Vector(loc); o.rotation_euler = (mid-o.location).to_track_quat("-Z", "Y").to_euler()
rim = "#FF9A66" if look == "monsoor" else "#00A8A8"
area((-5, -6, 5), 2.2, 900, "#FFFFFF", 5); area((6, -5, 2), 1.2, 350, "#FFFFFF", 6)
area((-7, 3, 1), 2, 900, rim, 6); area((7, 3, 3), 2, 900, rim, 6); area((0, -3, 7), 7, 350, "#FFFFFF", 1)
if look != "monsoor": area((2, -7, -4), 5, 60, "#FF4D8D", .5)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = lin("#1B3E6B"); w.node_tree.nodes["Background"].inputs[1].default_value = .6
if look != "monsoor":  # chrome needs a bright studio to reflect: soft bands from navy floor to white ceiling
    nt = w.node_tree; g = nt.nodes.new("ShaderNodeTexCoord"); sp = nt.nodes.new("ShaderNodeSeparateXYZ")
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs[1].default_value = -1; mr.inputs[2].default_value = 1
    r = nt.nodes.new("ShaderNodeValToRGB"); e = r.color_ramp.elements
    e[0].position = 0; e[0].color = lin("#0B2342"); e[1].position = 1; e[1].color = lin("#FFFFFF")
    for pos, c in ((.34, "#23456E"), (.44, "#8FA6BE"), (.52, "#F2F6FA"), (.60, "#C3D0DD"), (.72, "#5E7C9C"), (.84, "#E6EDF4")):
        n = e.new(pos); n.color = lin(c)
    nt.links.new(g.outputs["Generated"], sp.inputs[0]); nt.links.new(sp.outputs[2], mr.inputs[0])
    nt.links.new(mr.outputs[0], r.inputs[0]); nt.links.new(r.outputs[0], nt.nodes["Background"].inputs[0])
    nt.nodes["Background"].inputs[1].default_value = .95
cd = bpy.data.cameras.new("c"); cd.lens = 70; cam = bpy.data.objects.new("c", cd); sc.collection.objects.link(cam); sc.camera = cam
d = bw*1.06*70/36
cam.location = mid+Vector((0, -d-.6, -.5)); cam.rotation_euler = (mid-cam.location).to_track_quat("-Z", "Y").to_euler()
sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
try:
    p = bpy.context.preferences.addons["cycles"].preferences; p.compute_device_type = "METAL"; p.get_devices()
    for dv in p.devices: dv.use = True
    sc.cycles.device = "GPU"
except Exception as e: print("cpu", e)
sc.view_settings.view_transform = "Standard"
sc.render.film_transparent = True; sc.render.resolution_x = W; sc.render.resolution_y = int(W*bh/bw*1.1)
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", bw, bh)
