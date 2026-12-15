"""Monsoor C-HR concept backdrop: giant open orange container, floating 3D 'C-HR', padlock with the price.
Run: blender -b --factory-startup --python-exit-code 1 -P scene.py -- OUT.png RESX RESY SAMPLES"""
import bpy, bmesh, sys, math
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
OUT, RX, RY, SPP = argv[0], int(argv[1]), int(argv[2]), int(argv[3])
D = "/private/tmp/claude-501/s/847203475507/scratchpad/c3d/"

for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
sc = bpy.context.scene

# ---------- materials ----------
def mat(name, base, rough=0.4, metal=0.0, coat=0.0, emis=None, estr=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*base, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Coat Roughness"].default_value = 0.04
    if emis:
        b.inputs["Emission Color"].default_value = (*emis, 1)
        b.inputs["Emission Strength"].default_value = estr
    return m

def srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)

ORANGE = mat("orange_paint", srgb("#FF5F15"), 0.32, 0.0, 0.6)
ORANGE_D = mat("orange_dark", srgb("#B83F08"), 0.55)
PEARL = mat("pearl", srgb("#F3F1EC"), 0.18, 0.0, 1.0)
NAVY = mat("navy_metal", srgb("#0F2747"), 0.28, 0.85, 0.4)
CHROME = mat("chrome", (0.9, 0.9, 0.92), 0.08, 1.0)
INNER = mat("inner", srgb("#2A1A10"), 0.7, emis=(1.0, 0.55, 0.25), estr=3.5)

# glossy navy floor with subtle mottling
fm = bpy.data.materials.new("floor"); fm.use_nodes = True
nt = fm.node_tree; b = nt.nodes["Principled BSDF"]
b.inputs["Base Color"].default_value = (*srgb("#0A1B33"), 1)
b.inputs["Metallic"].default_value = 0.0
noise = nt.nodes.new("ShaderNodeTexNoise"); noise.inputs["Scale"].default_value = 6.0
ramp = nt.nodes.new("ShaderNodeMapRange")
ramp.inputs["To Min"].default_value = 0.06; ramp.inputs["To Max"].default_value = 0.22
nt.links.new(noise.outputs["Fac"], ramp.inputs["Value"])
nt.links.new(ramp.outputs["Result"], b.inputs["Roughness"])

def box(name, size, loc, m, bevel=0.0, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    o.data.materials.append(m)
    if bevel:
        bv = o.modifiers.new("bv", "BEVEL"); bv.width = bevel; bv.segments = 3
    return o

# ---------- floor ----------
bpy.ops.mesh.primitive_plane_add(size=400, location=(0, 0, 0))
bpy.context.object.data.materials.append(fm)

# ---------- giant container (door end facing camera) ----------
W, H, DEP, Y0, T = 14.0, 12.6, 46.0, 7.0, 0.35
cy = Y0 + DEP / 2
box("c_left", (T, DEP, H), (-W / 2, cy, H / 2), ORANGE)
box("c_right", (T, DEP, H), (W / 2, cy, H / 2), ORANGE)
box("c_roof", (W + T, DEP, T), (0, cy, H), ORANGE)
box("c_back", (W, T, H), (0, Y0 + DEP, H / 2), INNER)
# inner corrugation ribs (visible inside)
for k in range(0, 60):
    y = Y0 + 0.6 + k * 0.75
    if y > Y0 + DEP - 1:
        break
    box(f"ribL{k}", (0.22, 0.32, H - 0.2), (-W / 2 + T / 2 + 0.11, y, H / 2), ORANGE_D)
    box(f"ribR{k}", (0.22, 0.32, H - 0.2), (W / 2 - T / 2 - 0.11, y, H / 2), ORANGE_D)
# front frame: posts, header, sill, corner castings
for sx in (-1, 1):
    box(f"post{sx}", (0.7, 0.7, H + 0.4), (sx * (W / 2), Y0, (H + 0.4) / 2), ORANGE, 0.04)
    for z in (0.35, H + 0.05):
        box(f"cast{sx}{z}", (0.85, 0.85, 0.7), (sx * (W / 2), Y0 - 0.02, z), ORANGE_D, 0.05)
box("header", (W + 0.7, 0.7, 0.9), (0, Y0, H - 0.1), ORANGE, 0.04)
box("sill", (W + 0.7, 0.8, 0.35), (0, Y0, 0.17), ORANGE_D, 0.03)

# doors, open ~112 deg, hinged on the posts
def door(sx):
    dw = W / 2 - 0.2
    piv = Vector((sx * (W / 2 + 0.35), Y0 - 0.35, 0))
    bpy.ops.object.empty_add(location=piv); hinge = bpy.context.object; hinge.name = f"hinge{sx}"
    parts = []
    panel = box(f"door{sx}", (dw, 0.22, H - 0.6), (piv.x - sx * dw / 2, piv.y, H / 2), ORANGE, 0.03)
    parts.append(panel)
    # corrugation on the door face
    for k in range(7):
        x = piv.x - sx * (0.55 + k * dw / 7.4)
        parts.append(box(f"dc{sx}{k}", (0.42, 0.12, H - 1.6), (x, piv.y - 0.15, H / 2), ORANGE, 0.02))
    # chrome lock rods
    for k, f in enumerate((0.22, 0.62)):
        x = piv.x - sx * dw * f
        bpy.ops.mesh.primitive_cylinder_add(radius=0.09, depth=H - 0.4, location=(x, piv.y - 0.32, H / 2))
        r = bpy.context.object; r.data.materials.append(CHROME); parts.append(r)
    for p in parts:
        p.parent = hinge
        p.matrix_parent_inverse = hinge.matrix_world.inverted()
    hinge.rotation_euler[2] = math.radians(sx * 118)
door(-1); door(1)

# stencil text on the open doors
fontB = bpy.data.fonts.load(D + "Montserrat-Black.ttf")
fontL = bpy.data.fonts.load(D + "Montserrat-Light.ttf")

def text(body, font, size, loc, rot, m, extrude=0.0, bevel=0.0, align="CENTER", name=None):
    cu = bpy.data.curves.new(name or body, "FONT")
    cu.body = body; cu.font = font; cu.size = size
    cu.extrude = extrude; cu.bevel_depth = bevel; cu.bevel_resolution = 4
    cu.align_x = align; cu.align_y = "CENTER"
    o = bpy.data.objects.new(name or body, cu); sc.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot
    o.data.materials.append(m)
    return o

# ---------- hero 3D lettering, floating in front of the opening ----------
TXT_Y, TXT_Z = 1.0, 8.4
chr_t = text("C-HR", fontB, 4.4, (0, TXT_Y, TXT_Z), (math.radians(90), 0, 0), PEARL, extrude=0.55, bevel=0.06, name="CHR")
hyb = text("HYBRID", fontL, 1.1, (0, TXT_Y - 0.4, TXT_Z - 2.65), (math.radians(90), 0, 0), PEARL, extrude=0.08, bevel=0.01, name="HYB")

# ---------- padlock hanging from the R ----------
bpy.context.view_layer.update()
LX, LZ = 3.3, 4.2
lock = box("lock_body", (2.7, 1.0, 2.35), (LX, TXT_Y - 0.9, LZ), ORANGE, 0.22, rot=(0, 0, math.radians(-8)))
bpy.ops.mesh.primitive_torus_add(major_radius=0.95, minor_radius=0.2, location=(LX, TXT_Y - 0.9, LZ + 1.65),
                                 rotation=(math.radians(90), 0, math.radians(-8)))
sh = bpy.context.object; sh.data.materials.append(CHROME)
# cut the lower half of the shackle into the body: hide by scaling into body (simple: move down slightly)
sh.scale = (1, 1.25, 1)
price = text("$25,990", fontB, 0.62, (LX + 0.02, TXT_Y - 1.42, LZ + 0.12), (math.radians(90), 0, math.radians(-8)), PEARL,
             extrude=0.03, name="PRICE")
lab = text("PRICE LOCKED", fontB, 0.21, (LX + 0.02, TXT_Y - 1.42, LZ - 0.6), (math.radians(90), 0, math.radians(-8)), NAVY,
           extrude=0.01, name="LAB")
bpy.ops.mesh.primitive_cylinder_add(radius=0.16, depth=0.2, location=(LX - 0.1, TXT_Y - 1.42, LZ - 0.95),
                                    rotation=(math.radians(90), 0, 0))
bpy.context.object.data.materials.append(CHROME)

# ---------- lighting ----------
def area(name, loc, rot, size, energy, color=(1, 1, 1), shape="RECTANGLE", sy=None):
    l = bpy.data.lights.new(name, "AREA"); l.energy = energy; l.color = color
    l.shape = shape; l.size = size; l.size_y = sy or size
    o = bpy.data.objects.new(name, l); sc.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot
    return o

warm = (1.0, 0.62, 0.32)
area("inside_glow", (0, Y0 + 30, H * 0.55), (math.radians(90), 0, math.radians(180)), 12, 9000, warm, sy=11)
area("inside_top", (0, Y0 + 6, H - 0.6), (0, 0, 0), 10, 1800, (1, 0.8, 0.6), sy=8)
area("key_top", (0, -2, 16), (math.radians(-12), 0, 0), 14, 2600, (0.85, 0.9, 1.0), sy=5)
area("rimL", (-14, 4, 6), (math.radians(90), 0, math.radians(-115)), 6, 2200, (0.55, 0.7, 1.0))
area("rimR", (14, 4, 6), (math.radians(90), 0, math.radians(115)), 6, 2200, (0.55, 0.7, 1.0))
area("text_fill", (0, -10, 9), (math.radians(80), 0, 0), 8, 1400, (1, 0.95, 0.9), sy=3)
area("text_key", (-9, -6, 15), (math.radians(55), 0, math.radians(-40)), 4, 2600, (1, 0.97, 0.94))
sp = bpy.data.lights.new("shaft", "SPOT"); sp.energy = 60000; sp.spot_size = math.radians(70); sp.spot_blend = 0.6; sp.color = (1, 0.68, 0.4)
so = bpy.data.objects.new("shaft", sp); sc.collection.objects.link(so); so.location = (0, Y0 + 18, H * 0.7); so.rotation_euler = (math.radians(98), 0, math.radians(180))

# world: deep navy
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (*srgb("#06101F"), 1)
w.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.35

# volumetric haze box
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 18, 9)); vb = bpy.context.object; vb.name = "haze"
vb.scale = (80, 90, 18)
vm = bpy.data.materials.new("haze"); vm.use_nodes = True
vt = vm.node_tree; vt.nodes.remove(vt.nodes["Principled BSDF"])
pv = vt.nodes.new("ShaderNodeVolumePrincipled"); pv.inputs["Density"].default_value = 0.006
pv.inputs["Anisotropy"].default_value = 0.55
vt.links.new(pv.outputs["Volume"], vt.nodes["Material Output"].inputs["Volume"])
vb.data.materials.append(vm)

# ---------- camera ----------
cd = bpy.data.cameras.new("cam"); cd.lens = 35; cd.sensor_width = 36; cd.sensor_fit = "AUTO"
cd.shift_y = 0.12
cam = bpy.data.objects.new("cam", cd); sc.collection.objects.link(cam)
cam.location = (0, -21, 1.25); cam.rotation_euler = (math.radians(90), 0, 0)
sc.camera = cam

# ---------- render ----------
sc.render.engine = "CYCLES"
prefs = bpy.context.preferences.addons["cycles"].preferences
try:
    prefs.compute_device_type = "METAL"; prefs.get_devices()
    for d in prefs.devices:
        d.use = True
    sc.cycles.device = "GPU"
except Exception as e:
    print("GPU fallback", e)
sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.cycles.volume_step_rate = 4.0
sc.render.resolution_x, sc.render.resolution_y = RX, RY
sc.render.resolution_percentage = 100
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
sc.render.filepath = OUT
sc.render.image_settings.file_format = "PNG"
bpy.ops.render.render(write_still=True)
print("RESULT", OUT)
