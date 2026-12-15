"""Monsoor C-HR 3D concept reel. 1080x1920, 30 fps, 450 frames.
blender -b --factory-startup --python-exit-code 1 -P anim.py -- OUTDIR ENGINE(EEVEE|CYCLES) SCALE% [FRAME]"""
import bpy, sys, math
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
OUTD, ENGINE, PCT = argv[0], argv[1], int(argv[2])
ONE = int(argv[3]) if len(argv) > 3 else None
D = "/private/tmp/claude-501/s/847203475507/scratchpad/c3d/"
FPS, END = 30, 450

for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
sc = bpy.context.scene
sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = END


def srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)


def mat(name, base, rough=0.4, metal=0.0, coat=0.0, emis=None, estr=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*base, 1)
    b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = coat; b.inputs["Coat Roughness"].default_value = 0.04
    if emis:
        b.inputs["Emission Color"].default_value = (*emis, 1); b.inputs["Emission Strength"].default_value = estr
    return m


ORANGE = mat("orange", srgb("#FF5F15"), 0.32, 0, 0.6)
ORANGE_D = mat("orange_d", srgb("#B83F08"), 0.55)
PEARL = mat("pearl", srgb("#F3F1EC"), 0.16, 0, 1.0)
CHROME = mat("chrome", (0.9, 0.9, 0.92), 0.08, 1.0)
NAVY = mat("navy", srgb("#0F2747"), 0.3, 0.8)
LOCKM = mat("lock", srgb("#FF5F15"), 0.25, 0.3, 0.8, emis=srgb("#FF8A3D"), estr=0.0)
INNER = mat("inner", srgb("#2A1A10"), 0.7, emis=(1.0, 0.55, 0.25), estr=0.0)

fm = bpy.data.materials.new("floor"); fm.use_nodes = True
nt = fm.node_tree; b = nt.nodes["Principled BSDF"]
b.inputs["Base Color"].default_value = (*srgb("#071426"), 1)
nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 6
mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = 0.16; mr.inputs["To Max"].default_value = 0.34
nt.links.new(nz.outputs["Fac"], mr.inputs["Value"]); nt.links.new(mr.outputs["Result"], b.inputs["Roughness"])


def box(name, size, loc, m, bevel=0.0, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(m)
    if bevel:
        bv = o.modifiers.new("bv", "BEVEL"); bv.width = bevel; bv.segments = 3
    if parent:
        o.parent = parent; o.matrix_parent_inverse = parent.matrix_world.inverted()
    return o


def key(o, path, frame, val, idx=None, interp="BEZIER"):
    if idx is None:
        setattr(o, path, val) if not isinstance(getattr(o, path), (int, float)) or True else None
        o.keyframe_insert(path, frame=frame)
    else:
        getattr(o, path)[idx] = val; o.keyframe_insert(path, index=idx, frame=frame)


def kv(owner, path, frames_vals, idx=None):
    for f, v in frames_vals:
        if idx is None:
            if hasattr(getattr(owner, path), "__len__"):
                setattr(owner, path, v)
            else:
                setattr(owner, path, v)
            owner.keyframe_insert(path, frame=f)
        else:
            getattr(owner, path)[idx] = v; owner.keyframe_insert(path, index=idx, frame=f)


def sock(node_input, frames_vals):
    for f, v in frames_vals:
        node_input.default_value = v; node_input.keyframe_insert("default_value", frame=f)


bpy.ops.mesh.primitive_plane_add(size=400); bpy.context.object.data.materials.append(fm)

# ---------- container ----------
W, H, DEP, Y0, T = 14.0, 12.6, 46.0, 7.0, 0.35
cy = Y0 + DEP / 2
box("c_left", (T, DEP, H), (-W / 2, cy, H / 2), ORANGE)
box("c_right", (T, DEP, H), (W / 2, cy, H / 2), ORANGE)
box("c_roof", (W + T, DEP, T), (0, cy, H), ORANGE)
box("c_back", (W, T, H), (0, Y0 + DEP, H / 2), INNER)
for k in range(56):
    y = Y0 + 0.6 + k * 0.78
    box(f"rL{k}", (0.22, 0.32, H - 0.2), (-W / 2 + 0.3, y, H / 2), ORANGE_D)
    box(f"rR{k}", (0.22, 0.32, H - 0.2), (W / 2 - 0.3, y, H / 2), ORANGE_D)
for sx in (-1, 1):
    box(f"post{sx}", (0.7, 0.7, H + 0.4), (sx * W / 2, Y0, (H + 0.4) / 2), ORANGE, 0.04)
box("header", (W + 0.7, 0.7, 0.9), (0, Y0, H - 0.1), ORANGE, 0.04)
box("sill", (W + 0.7, 0.8, 0.35), (0, Y0, 0.17), ORANGE_D, 0.03)

hinges = {}
for sx in (-1, 1):
    dw = W / 2 - 0.2
    piv = Vector((sx * (W / 2 + 0.35), Y0 - 0.35, 0))
    bpy.ops.object.empty_add(location=piv); hg = bpy.context.object; hg.name = f"hinge{sx}"
    box(f"door{sx}", (dw, 0.22, H - 0.6), (piv.x - sx * dw / 2, piv.y, H / 2), ORANGE, 0.03, parent=hg)
    for k in range(7):
        box(f"dc{sx}{k}", (0.42, 0.12, H - 1.6), (piv.x - sx * (0.55 + k * dw / 7.4), piv.y - 0.15, H / 2), ORANGE, 0.02, parent=hg)
    for f in (0.22, 0.62):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.09, depth=H - 0.4, location=(piv.x - sx * dw * f, piv.y - 0.32, H / 2))
        r = bpy.context.object; r.data.materials.append(CHROME); r.parent = hg; r.matrix_parent_inverse = hg.matrix_world.inverted()
    hinges[sx] = hg
# doors: closed with a sliver (hook), swing open 60 -> 110 with a heavy ease
for sx, hg in hinges.items():
    kv(hg, "rotation_euler", [(1, 0), (58, sx * math.radians(1.2)), (112, sx * math.radians(176)), (126, sx * math.radians(176))], idx=2)

# ---------- fonts / text helpers ----------
fB = bpy.data.fonts.load(D + "Montserrat-Black.ttf")
fL = bpy.data.fonts.load(D + "Montserrat-Light.ttf")
fX = bpy.data.fonts.load(D + "Montserrat-ExtraBold.ttf")


def text(body, font, size, loc, m, extrude=0.0, bevel=0.0, rotz=0.0, name=None, align="CENTER"):
    cu = bpy.data.curves.new(name or body, "FONT")
    cu.body = body; cu.font = font; cu.size = size; cu.extrude = extrude
    cu.bevel_depth = bevel; cu.bevel_resolution = 3; cu.align_x = align; cu.align_y = "CENTER"
    o = bpy.data.objects.new(name or body, cu); sc.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (math.radians(90), 0, rotz); o.data.materials.append(m)
    return o


# ---------- C - H R letters, dropping in with a settle ----------
TY, TZ = 1.0, 8.6
xs = [-3.05, -1.05, 0.62, 3.0]
for i, (ch, x) in enumerate(zip("C-HR", xs)):
    o = text(ch, fB, 4.4, (x, TY, TZ), PEARL, 0.55, 0.06, name=f"L{ch}{i}")
    f0 = 140 + i * 5
    kv(o, "location", [(1, TZ + 40), (f0, TZ + 22), (f0 + 14, TZ - 0.32), (f0 + 20, TZ + 0.08), (f0 + 25, TZ)], idx=2)
    kv(o, "rotation_euler", [(f0, math.radians(90 - 18)), (f0 + 14, math.radians(92)), (f0 + 25, math.radians(90))], idx=0)
hyb = text("HYBRID", fL, 1.1, (0, TY - 0.4, TZ - 2.65), NAVY, 0.08, 0.01, name="HYB")
kv(hyb, "scale", [(1, (0.001, 1, 1)), (176, (0.001, 1, 1)), (196, (1, 1, 1))])
jan = text("ARRIVING  JANUARY", fX, 0.58, (0, TY - 0.6, TZ - 3.7), NAVY, 0.05, 0.01, name="JAN")
jan.data.body = "ARRIVING  JANUARY"
kv(jan, "scale", [(1, (0.001, 1, 1)), (280, (0.001, 1, 1)), (298, (1, 1, 1))])

# ---------- padlock: drops, swings, clicks on the R ----------
LX, LZ = 3.45, 5.15
bpy.ops.object.empty_add(location=(LX, TY - 0.9, LZ + 2.4)); piv = bpy.context.object; piv.name = "lockpiv"
box("lock_body", (2.5, 0.95, 2.2), (LX, TY - 0.9, LZ), LOCKM, 0.22, parent=piv)
bpy.ops.mesh.primitive_torus_add(major_radius=0.88, minor_radius=0.19, location=(LX, TY - 0.9, LZ + 1.55), rotation=(math.radians(90), 0, 0))
sh = bpy.context.object; sh.scale = (1, 1.25, 1); sh.data.materials.append(CHROME); sh.parent = piv; sh.matrix_parent_inverse = piv.matrix_world.inverted()
for body, size, dz, m, nm in (("$25,990", 0.6, 0.12, PEARL, "PRICE"), ("PRICE LOCKED", 0.2, -0.6, NAVY, "LAB")):
    t_ = text(body, fB, size, (LX + 0.02, TY - 1.39, LZ + dz), m, 0.03, name=nm)
    t_.parent = piv; t_.matrix_parent_inverse = piv.matrix_world.inverted()
DROP = 232
kv(piv, "location", [(1, LZ + 2.4 + 40), (DROP, LZ + 2.4 + 20), (DROP + 16, LZ + 2.4 - 0.25), (DROP + 22, LZ + 2.4 + 0.06), (DROP + 27, LZ + 2.4)], idx=2)
kv(piv, "rotation_euler", [(DROP + 16, math.radians(9)), (DROP + 24, math.radians(-6)), (DROP + 31, math.radians(3)), (DROP + 38, math.radians(-1)), (DROP + 44, 0)], idx=1)
lb = LOCKM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
sock(lb, [(DROP + 15, 0.0), (DROP + 17, 3.5), (DROP + 30, 0.0)])

# ---------- the real cars: card in front of the container ----------
img = bpy.data.images.load(D + "cars_rgba.png")
CW = 8.6; CH = CW * img.size[1] / img.size[0]
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -7.0, CH / 2 - 0.03 - CH * 0.154), rotation=(math.radians(90), 0, 0))
card = bpy.context.object; card.name = "cars"; card.scale = (CW, CH, 1)
cm = bpy.data.materials.new("cars"); cm.use_nodes = True; cm.surface_render_method = "BLENDED"
ct = cm.node_tree; ct.nodes.remove(ct.nodes["Principled BSDF"])
ti = ct.nodes.new("ShaderNodeTexImage"); ti.image = img; ti.interpolation = "Cubic"
tint = ct.nodes.new("ShaderNodeMixRGB"); tint.blend_type = "MULTIPLY"; tint.inputs["Fac"].default_value = 1
em = ct.nodes.new("ShaderNodeEmission"); tr = ct.nodes.new("ShaderNodeBsdfTransparent"); mx = ct.nodes.new("ShaderNodeMixShader")
ct.links.new(ti.outputs["Color"], tint.inputs["Color1"]); ct.links.new(tint.outputs["Color"], em.inputs["Color"])
ct.links.new(ti.outputs["Alpha"], mx.inputs["Fac"]); ct.links.new(tr.outputs["BSDF"], mx.inputs[1]); ct.links.new(em.outputs["Emission"], mx.inputs[2])
ct.links.new(mx.outputs["Shader"], ct.nodes["Material Output"].inputs["Surface"])
card.data.materials.append(cm)
c2 = tint.inputs["Color2"]
for f, v in [(1, 0.0), (96, 0.0), (104, 0.05), (118, 0.6), (132, 1.0)]:
    c2.default_value = (v, v, v, 1); c2.keyframe_insert("default_value", frame=f)
# soft contact shadow under the cars
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -6.8, 0.01)); sh2 = bpy.context.object; sh2.scale = (CW * 1.02, 1.6, 1)
sm = bpy.data.materials.new("shadow"); sm.use_nodes = True; st = sm.node_tree; st.nodes.remove(st.nodes["Principled BSDF"])
grad = st.nodes.new("ShaderNodeTexGradient"); grad.gradient_type = "SPHERICAL"
tc = st.nodes.new("ShaderNodeTexCoord"); mp = st.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (2.0, 2.0, 1)
mp.inputs["Location"].default_value = (-1.0, -1.0, 0)
st.links.new(tc.outputs["UV"], mp.inputs["Vector"]); st.links.new(mp.outputs["Vector"], grad.inputs["Vector"])
trs = st.nodes.new("ShaderNodeBsdfTransparent"); blk = st.nodes.new("ShaderNodeEmission"); blk.inputs["Color"].default_value = (0, 0, 0, 1)
mxs = st.nodes.new("ShaderNodeMixShader"); pw = st.nodes.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 1.6
st.links.new(grad.outputs["Fac"], pw.inputs[0]); st.links.new(pw.outputs["Value"], mxs.inputs["Fac"])
st.links.new(trs.outputs["BSDF"], mxs.inputs[1]); st.links.new(blk.outputs["Emission"], mxs.inputs[2])
st.links.new(mxs.outputs["Shader"], st.nodes["Material Output"].inputs["Surface"])
sh2.data.materials.append(sm)

# ---------- lights (choreographed) ----------
def area(name, loc, rot, size, energy, color=(1, 1, 1), sy=None):
    l = bpy.data.lights.new(name, "AREA"); l.energy = energy; l.color = color; l.shape = "RECTANGLE"; l.size = size; l.size_y = sy or size
    o = bpy.data.objects.new(name, l); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = rot
    return l


warm = (1.0, 0.62, 0.32)
g1 = area("inside_glow", (0, Y0 + 30, H * 0.55), (math.radians(90), 0, math.radians(180)), 12, 0, warm, 11)
g2 = area("inside_top", (0, Y0 + 6, H - 0.6), (0, 0, 0), 10, 0, (1, 0.8, 0.6), 8)
k1 = area("key_top", (0, -2, 16), (math.radians(-12), 0, 0), 14, 300, (0.85, 0.9, 1.0), 5)
area("rimL", (-14, 4, 6), (math.radians(90), 0, math.radians(-115)), 6, 1800, (0.55, 0.7, 1.0))
area("rimR", (14, 4, 6), (math.radians(90), 0, math.radians(115)), 6, 1800, (0.55, 0.7, 1.0))
tf = area("text_fill", (0, -10, 9), (math.radians(80), 0, 0), 8, 0, (1, 0.95, 0.9), 3)
tk = area("text_key", (-9, -6, 15), (math.radians(55), 0, math.radians(-40)), 4, 0, (1, 0.97, 0.94))
seam = area("seam", (0, Y0 - 0.2, H / 2), (math.radians(90), 0, 0), 0.25, 900, warm, H - 1)  # the hook: light leaking from the seam
for l, fv in [(g1, [(1, 300), (56, 600), (66, 4000), (110, 8000)]), (g2, [(1, 0), (60, 0), (100, 1600)]),
              (k1, [(1, 300), (100, 300), (124, 2600)]), (tf, [(1, 0), (130, 0), (150, 1300)]),
              (tk, [(1, 0), (130, 0), (150, 2400)]), (seam, [(1, 900), (30, 1400), (58, 1600), (70, 0)])]:
    for f, v in fv:
        l.energy = v; l.keyframe_insert("energy", frame=f)
ib = INNER.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
sock(ib, [(1, 0.0), (60, 0.0), (104, 2.4)])

w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (*srgb("#06101F"), 1)
w.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.3

bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 18, 9)); vb = bpy.context.object; vb.scale = (80, 90, 18)
vm = bpy.data.materials.new("haze"); vm.use_nodes = True; vt = vm.node_tree; vt.nodes.remove(vt.nodes["Principled BSDF"])
pv = vt.nodes.new("ShaderNodeVolumePrincipled"); pv.inputs["Density"].default_value = 0.004; pv.inputs["Color"].default_value = (0.42, 0.55, 0.95, 1); pv.inputs["Anisotropy"].default_value = 0.6
vt.links.new(pv.outputs["Volume"], vt.nodes["Material Output"].inputs["Volume"]); vb.data.materials.append(vm)

# ---------- camera: slow push, slight rise ----------
cd = bpy.data.cameras.new("cam"); cd.lens = 32; cd.sensor_width = 36; cd.shift_y = 0.16
cam = bpy.data.objects.new("cam", cd); sc.collection.objects.link(cam); sc.camera = cam
cam.rotation_euler = (math.radians(90), 0, 0)
kv(cam, "location", [(1, (0, -28, 1.2)), (450, (0, -21.5, 1.4))])
for fc in cam.animation_data.action.layers[0].strips[0].channelbag(cam.animation_data.action.slots[0]).fcurves if hasattr(cam.animation_data.action, "layers") else []:
    for kp in fc.keyframe_points:
        kp.interpolation = "LINEAR"

# ---------- render settings ----------
r = sc.render
r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, PCT
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
if ENGINE == "CYCLES":
    r.engine = "CYCLES"
    p = bpy.context.preferences.addons["cycles"].preferences
    p.compute_device_type = "METAL"; p.get_devices()
    for d in p.devices:
        d.use = True
    sc.cycles.device = "GPU"; sc.cycles.samples = 48; sc.cycles.use_denoising = True; sc.cycles.volume_step_rate = 4
else:
    r.engine = "BLENDER_EEVEE"
    e = sc.eevee
    e.taa_render_samples = 48
    for a, v in (("use_raytracing", True), ("volumetric_tile_size", "4"), ("use_shadows", True)):
        if hasattr(e, a):
            try:
                setattr(e, a, v)
            except Exception:
                pass
r.image_settings.file_format = "PNG"
if ONE:
    sc.frame_set(ONE); r.filepath = f"{OUTD}/f{ONE:04d}.png"; bpy.ops.render.render(write_still=True)
else:
    r.filepath = f"{OUTD}/f"; bpy.ops.render.render(animation=True)
print("RESULT ok")
