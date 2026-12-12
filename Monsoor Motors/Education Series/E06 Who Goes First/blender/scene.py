"""E06 "Who goes first?" - top-down 3D street scene (AutoDad style), Monsoor branding.

Run headless:
  blender -b --factory-startup --python-exit-code 1 -P scene.py -- --palette A --still out.png [--frame 1] [--save scene.blend]
Palettes:
  A = natural full colour (grass, terracotta roofs, coloured cars); brand lives on our car + overlays
  B = brand palette only (navy, orange, warm white and their tints)
Units are metres. Left-hand traffic. North = +Y.
"""
import bpy, bmesh, math, sys, os, argparse
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--palette", default="A")
ap.add_argument("--still", default="")
ap.add_argument("--frame", type=int, default=1)
ap.add_argument("--save", default="")
ap.add_argument("--samples", type=int, default=64)
ap.add_argument("--anim", default="")          # output folder for frame sequence
ap.add_argument("--start", type=int, default=1)
ap.add_argument("--end", type=int, default=0)
ap.add_argument("--hero_y", type=float, default=-11.5)
ap.add_argument("--other_x", type=float, default=11.5)
args = ap.parse_args(argv)
HERE = os.path.dirname(os.path.abspath(__file__))

def hexrgb(h, a=1.0):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [(x / 12.92) if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return (*lin, a)

NAVY, ORANGE, WHITE = "#0F2747", "#FF5F15", "#F7F5F2"
PAL = {
    "A": dict(grass="#6E8B3D", grass2="#58732F", asphalt="#3A3D42", path="#C9C3B8", kerb="#D9D4CB",
              roof=["#A9543A", "#8E4A36", "#5D6670", "#B86A4B", "#3F4954"], wall="#E8DFD0",
              tree="#3F6B2A", tree2="#557F33", driveway="#B7AFA2", fence="#8B7B66",
              hero=NAVY, other="#A31F24", parked=["#C8CCD2", "#5B6B7A", "#2E2E30", "#E8E6E1"], line=WHITE),
    "B": dict(grass="#1B3A63", grass2="#16335A", asphalt="#0B1C33", path="#E9E4DC", kerb="#F7F5F2",
              roof=["#FF5F15", "#C9541C", "#2A4C7D", "#F7F5F2", "#36598C"], wall="#F7F5F2",
              tree="#244B7D", tree2="#2F5A92", driveway="#D8D2C8", fence="#2A4C7D",
              hero=NAVY, other=WHITE, parked=["#F7F5F2", "#FF5F15", "#2A4C7D", "#C9C4BC"], line=WHITE),
}[args.palette]

# ---------------------------------------------------------------- reset
bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene
scn.render.engine = "BLENDER_EEVEE"
scn.render.resolution_x, scn.render.resolution_y = 1080, 1920
scn.render.fps = 30
scn.eevee.taa_render_samples = args.samples
try:
    scn.eevee.use_raytracing = True
    scn.eevee.ray_tracing_options.resolution_scale = "1"
except Exception:
    pass
try:
    scn.eevee.use_shadows = True
    scn.eevee.shadow_ray_count = 3
    scn.eevee.shadow_step_count = 12
except Exception:
    pass
scn.view_settings.view_transform = "AgX"
scn.view_settings.look = "AgX - Punchy"
scn.render.film_transparent = False

def link(o):
    scn.collection.objects.link(o)
    return o

# ---------------------------------------------------------------- materials
_mats = {}
def mat(name, color, rough=0.6, metal=0.0, coat=0.0, emit=None, emit_str=0.0, noise=0.0, noise_scale=8.0, tex=None):
    key = (name, color, rough, metal, coat, emit, noise, tex)
    if key in _mats:
        return _mats[key]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = hexrgb(color)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if coat:
        b.inputs["Coat Weight"].default_value = coat
        b.inputs["Coat Roughness"].default_value = 0.04
    if emit:
        b.inputs["Emission Color"].default_value = hexrgb(emit)
        b.inputs["Emission Strength"].default_value = emit_str
    if noise:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = noise_scale
        nz.inputs["Detail"].default_value = 8
        nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
        ramp = nt.nodes.new("ShaderNodeValToRGB")
        c = hexrgb(color)
        ramp.color_ramp.elements[0].color = tuple([v * (1 - noise) for v in c[:3]] + [1])
        ramp.color_ramp.elements[1].color = tuple([min(1, v * (1 + noise * 0.6)) for v in c[:3]] + [1])
        nt.links.new(nz.outputs["Fac"], ramp.inputs["Fac"])
        nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
        # fine grain into roughness
        nz2 = nt.nodes.new("ShaderNodeTexNoise")
        nz2.inputs["Scale"].default_value = noise_scale * 12
        nt.links.new(tc.outputs["Object"], nz2.inputs["Vector"])
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.inputs["To Min"].default_value = rough - 0.12
        mr.inputs["To Max"].default_value = min(1, rough + 0.1)
        nt.links.new(nz2.outputs["Fac"], mr.inputs["Value"])
        nt.links.new(mr.outputs["Result"], b.inputs["Roughness"])
    if tex:
        img = bpy.data.images.load(tex)
        ti = nt.nodes.new("ShaderNodeTexImage")
        ti.image = img
        ti.extension = "CLIP"
        nt.links.new(ti.outputs["Color"], b.inputs["Base Color"])
        nt.links.new(ti.outputs["Alpha"], b.inputs["Alpha"])
        try:
            m.surface_render_method = "BLENDED"
        except Exception:
            m.blend_method = "BLEND"
    _mats[key] = m
    return m

def box(name, size, loc, material, bevel=0.0, segs=3, rot_z=0.0, parent=None):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= size[0]; v.co.y *= size[1]; v.co.z *= size[2]
    bm.to_mesh(me); bm.free()
    o = link(bpy.data.objects.new(name, me))
    o.location = loc
    o.rotation_euler.z = rot_z
    if bevel:
        md = o.modifiers.new("bev", "BEVEL")
        md.width = bevel; md.segments = segs; md.limit_method = "NONE"
    o.data.materials.append(material)
    for p in o.data.polygons:
        p.use_smooth = True
    if parent:
        o.parent = parent
    return o

def plane(name, sx, sy, loc, material):
    return box(name, (sx, sy, 0.02), loc, material)

# ---------------------------------------------------------------- world + sun
world = bpy.data.worlds.new("W")
scn.world = world
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = hexrgb("#B9CCE6")
bg.inputs["Strength"].default_value = 1.6

sun = bpy.data.lights.new("Sun", "SUN")
sun.energy = 4.2
sun.angle = math.radians(2.5)
sun.color = (1.0, 0.96, 0.9)
so = link(bpy.data.objects.new("Sun", sun))
so.rotation_euler = (math.radians(38), math.radians(-14), math.radians(-35))

# ---------------------------------------------------------------- ground and roads
ROAD_W = 8.4            # two lanes
PATH_W = 1.8
VERGE = 1.6
L = 90
M = dict(
    grass=mat("grass", PAL["grass"], 0.95, noise=0.35, noise_scale=3),
    asphalt=mat("asphalt", PAL["asphalt"], 0.82, noise=0.18, noise_scale=1.6),
    path=mat("path", PAL["path"], 0.8, noise=0.12, noise_scale=2),
    kerb=mat("kerb", PAL["kerb"], 0.7),
    line=mat("line", PAL["line"], 0.55),
    drive=mat("drive", PAL["driveway"], 0.85, noise=0.12, noise_scale=2.5),
)
half = ROAD_W / 2
plane("Base", L, L, (0, 0, -0.012), M["asphalt"])
R = 3.2
def poly_prism(name, pts, z0, z1, material):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    vs = [bm.verts.new((x, y, z0)) for x, y in pts]
    f = bm.faces.new(vs)
    bmesh.ops.recalc_face_normals(bm, faces=[f])
    if f.normal.z < 0:
        f.normal_flip()
    ext = bmesh.ops.extrude_face_region(bm, geom=[f])
    for v in [e for e in ext["geom"] if isinstance(e, bmesh.types.BMVert)]:
        v.co.z = z1
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(me); bm.free()
    o = link(bpy.data.objects.new(name, me))
    o.data.materials.append(material)
    return o

def corner_pts(sx, sy, inset):
    F = L / 2
    e = half + inset
    c = half + R
    r = R - inset
    pts = [(e, F), (e, c)]
    for i in range(1, 16):
        ang = math.radians(180 + 90 * i / 16)
        pts.append((c + r * math.cos(ang), c + r * math.sin(ang)))
    pts += [(c, e), (F, e), (F, F)]
    pts = [(sx * x, sy * y) for x, y in pts]
    return pts

for sx in (-1, 1):
    for sy in (-1, 1):
        poly_prism("Kerb", corner_pts(sx, sy, 0.0), 0.0, 0.15, M["kerb"])
        poly_prism("Verge", corner_pts(sx, sy, 0.26), 0.0, 0.16, M["grass"])
        # footpaths: L-shaped pair hugging the corner
        x0 = half + VERGE; x1 = x0 + PATH_W
        plane("PathNS", PATH_W, L / 2 - x0, (sx * (x0 + PATH_W / 2), sy * (x0 + (L / 2 - x0) / 2), 0.17), M["path"])
        plane("PathEW", L / 2 - x0, PATH_W, (sx * (x0 + (L / 2 - x0) / 2), sy * (x0 + PATH_W / 2), 0.171), M["path"])

# lane markings (dashed centre lines) that stop short of the uncontrolled intersection
def dashes(axis, sign):
    start = half + 3.5
    d = start
    while d < L / 2:
        if axis == "NS":
            box("Dash", (0.14, 3.0, 0.005), (0, sign * (d + 1.5), 0.012), M["line"])
        else:
            box("Dash", (3.0, 0.14, 0.005), (sign * (d + 1.5), 0, 0.012), M["line"])
        d += 7.0
for s in (-1, 1):
    dashes("NS", s); dashes("EW", s)

# ---------------------------------------------------------------- houses, driveways, fences, trees
import random
random.seed(7)
roofmats = [mat(f"roof{i}", c, 0.7, noise=0.1, noise_scale=6) for i, c in enumerate(PAL["roof"])]
wallm = mat("wall", PAL["wall"], 0.8)
fencem = mat("fence", PAL["fence"], 0.8)
treem = [mat("tree", PAL["tree"], 0.9, noise=0.35, noise_scale=4), mat("tree2", PAL["tree2"], 0.9, noise=0.35, noise_scale=4)]
trunkm = mat("trunk", "#5A4632", 0.9)

def hip_roof(name, w, d, h, loc, m, rot=0.0):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    ridge = max(0.0, d / 2 - w / 2) if d > w else 0.0
    vs = [bm.verts.new(p) for p in [(-w / 2, -d / 2, 0), (w / 2, -d / 2, 0), (w / 2, d / 2, 0), (-w / 2, d / 2, 0),
                                     (0, -ridge, h), (0, ridge, h)]]
    bm.faces.new((vs[0], vs[1], vs[4]))
    bm.faces.new((vs[1], vs[2], vs[5], vs[4]))
    bm.faces.new((vs[2], vs[3], vs[5]))
    bm.faces.new((vs[3], vs[0], vs[4], vs[5]))
    bm.to_mesh(me); bm.free()
    o = link(bpy.data.objects.new(name, me))
    o.location = loc; o.rotation_euler.z = rot
    o.data.materials.append(m)
    return o

def house(cx, cy, w, d, rot):
    hb = box("House", (w, d, 2.8), (cx, cy, 1.4), wallm, bevel=0.05, rot_z=rot)
    hip_roof("Roof", w + 0.9, d + 0.9, 2.1, (cx, cy, 2.8), random.choice(roofmats), rot)

def tree(x, y, r):
    for k in range(random.randint(3, 5)):
        ox, oy = random.uniform(-r * 0.45, r * 0.45), random.uniform(-r * 0.45, r * 0.45)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=r * random.uniform(0.55, 0.8),
                                              location=(x + ox, y + oy, 4.5 + random.uniform(-0.4, 0.6)))
        t = bpy.context.active_object
        t.scale.z = 0.7
        dm = t.modifiers.new("d", "DISPLACE")
        tx = bpy.data.textures.new("tn", "CLOUDS"); tx.noise_scale = 0.55
        dm.texture = tx; dm.strength = 0.45
        t.data.materials.append(random.choice(treem))
        bpy.ops.object.shade_smooth()

# four corner blocks, houses facing both streets
for sx in (-1, 1):
    for sy in (-1, 1):
        base_x = sx * (half + VERGE + PATH_W + 1.0)
        base_y = sy * (half + VERGE + PATH_W + 1.0)
        # houses along N-S street
        for k in range(3):
            y = sy * (half + 14 + k * 14)
            house(base_x + sx * 5.6, y, 10, 9, 0)
            plane("Drive", 3.2, 3.0, (sx * (half + 0.8 + 1.0), y - sy * 2.5, 0.175), M["drive"])
            box("Fence", (0.15, 9.0, 1.0), (base_x + sx * 0.3, y + sy * 3.5, 0.5), fencem)
            tree(base_x + sx * 1.8, y + sy * 5.5, 2.0)
        # houses along E-W street
        for k in range(2):
            x = sx * (half + 15 + k * 14)
            house(x, base_y + sy * 5.6, 9, 10, 0)
            plane("Drive", 3.0, 3.2, (x - sx * 2.5, sy * (half + 0.8 + 1.0), 0.175), M["drive"])
        tree(base_x + sx * 2.5, base_y + sy * 2.5, 2.4)
        # verge street trees
        for k in range(2):
            tree(sx * (half + 1.1), sy * (half + 9 + k * 16), 1.7)
            tree(sx * (half + 9 + k * 16), sy * (half + 1.1), 1.7)

# ---------------------------------------------------------------- cars
glassm = mat("glass", "#080B10", 0.03, metal=0.0, coat=1.0)
tyrem = mat("tyre", "#111111", 0.9)
headm = mat("head", "#FFFFFF", 0.2, emit="#FFF6E0", emit_str=2.0)
tailm = mat("tail", "#B0101A", 0.3, emit="#FF1A1A", emit_str=0.0)
chromem = mat("chrome", "#BFC4CA", 0.2, metal=1.0)
decal_png = os.path.join(HERE, "decal.png")

def frustum(name, bw, bl, tw, tl, toff, h, z, material, parent):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bot = [bm.verts.new(p) for p in [(-bw/2, -bl/2, 0), (bw/2, -bl/2, 0), (bw/2, bl/2, 0), (-bw/2, bl/2, 0)]]
    top = [bm.verts.new(p) for p in [(-tw/2, toff - tl/2, h), (tw/2, toff - tl/2, h), (tw/2, toff + tl/2, h), (-tw/2, toff + tl/2, h)]]
    bm.faces.new(bot[::-1]); bm.faces.new(top)
    for i in range(4):
        j = (i + 1) % 4
        bm.faces.new((bot[i], bot[j], top[j], top[i]))
    bm.to_mesh(me); bm.free()
    o = link(bpy.data.objects.new(name, me))
    o.data.materials.append(material); o.parent = parent; o.location = (0, 0, z)
    md = o.modifiers.new("bev", "BEVEL"); md.width = 0.07; md.segments = 3; md.limit_method = "NONE"
    for p in o.data.polygons: p.use_smooth = True
    return o

def soap(name, w, l, h, z, material, parent, taper=0.16, drop=0.32):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=5, use_grid_fill=True)
    for v in bm.verts:
        x, y, zz = v.co.x * w, v.co.y * l, v.co.z * h
        t = abs(v.co.y) * 2
        x *= 1 - taper * t ** 3
        if v.co.z > 0:
            zz -= drop * h * (t ** 3) * (1.2 if v.co.y > 0 else 0.8)
        v.co = (x, y, zz)
    bm.to_mesh(me); bm.free()
    o = link(bpy.data.objects.new(name, me))
    o.location = (0, 0, z); o.parent = parent
    sd = o.modifiers.new("sub", "SUBSURF"); sd.levels = 2; sd.render_levels = 2
    o.data.materials.append(material)
    for p in o.data.polygons: p.use_smooth = True
    return o

def car(name, color, loc, heading_deg, logo=False):
    root = link(bpy.data.objects.new(name, None))
    root.location = loc
    root.rotation_euler.z = math.radians(heading_deg)
    paint = mat("paint_" + color, color, 0.28, coat=1.0)
    soap(name + "_body", 2.02, 4.78, 0.86, 0.62, paint, root)
    g = frustum(name + "_glass", 1.58, 2.45, 1.24, 1.25, -0.2, 0.5, 0.92, glassm, root); g.location.y = -0.35
    box(name + "_roof", (1.2, 1.18, 0.07), (0, -0.55, 1.44), paint, bevel=0.05, segs=3, parent=root)
    if logo:
        stripe = mat("stripe", ORANGE, 0.3, coat=1.0)
        box(name + "_stripe_r", (0.2, 1.18, 0.012), (0, -0.55, 1.48), stripe, parent=root)
        
        dec = mat("decal", color, 0.3, coat=1.0, tex=decal_png)
        me = bpy.data.meshes.new("decal")
        bm = bmesh.new()
        w, d = 1.12, 0.766
        vs = [bm.verts.new(p) for p in [(-w / 2, -d / 2, 0), (w / 2, -d / 2, 0), (w / 2, d / 2, 0), (-w / 2, d / 2, 0)]]
        f = bm.faces.new(vs)
        uv = bm.loops.layers.uv.new()
        for lp, (u, v) in zip(f.loops, [(0, 0), (1, 0), (1, 1), (0, 1)]):
            lp[uv].uv = (u, v)
        bm.to_mesh(me); bm.free()
        do = link(bpy.data.objects.new(name + "_decal", me))
        do.data.materials.append(dec)
        do.parent = root
        do.location = (0, 1.45, 1.0)
    for s in (-1, 1):
        box(name + "_mir", (0.24, 0.12, 0.1), (s * 1.02, 0.62, 0.98), paint, bevel=0.04, parent=root)
        box(name + "_hl", (0.44, 0.09, 0.1), (s * 0.58, 2.27, 0.8), headm, bevel=0.03, parent=root)
        box(name + "_tl", (0.44, 0.09, 0.1), (s * 0.58, -2.28, 0.84), mat("tail_" + name, "#B0101A", 0.3, emit="#FF1A1A", emit_str=0.0), bevel=0.03, parent=root)
    for sx_ in (-1, 1):
        for sy_ in (-1, 1):
            bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.34, depth=0.24,
                                                location=(sx_ * 0.86, sy_ * 1.42, 0.34), rotation=(0, math.radians(90), 0))
            w = bpy.context.active_object
            w.data.materials.append(tyrem); w.parent = root
    return root

hero = car("Hero", PAL["hero"], (-2.05, args.hero_y, 0), 0, logo=True)        # northbound, left lane
other = car("Other", PAL["other"], (args.other_x, -2.05, 0), 90)                # westbound, from hero's right
# parked cars in driveways / kerbside for life
pk = PAL["parked"]
car("P1", pk[0], (-(half + 0.0) - 1.4 + 0.3, 24, 0), 180)
car("P2", pk[1], (half + 1.4 - 0.3 - 0.0 + 0.0, -26, 0), 0)
car("P3", pk[2], (-24, half + 1.1, 0), 90)
car("P4", pk[3], (26, -(half + 1.1), 0), -90)
for o in bpy.data.objects:
    if o.name.startswith(("P1", "P2", "P3", "P4")) and o.type == "EMPTY":
        o.location.x = o.location.x  # placed above

# ---------------------------------------------------------------- camera
cam = bpy.data.cameras.new("Cam")
cam.lens = 100
cam.sensor_fit = "HORIZONTAL"
cam.sensor_width = 36
co = link(bpy.data.objects.new("Cam", cam))
co.location = (0.4, -3.0, 57)
co.rotation_euler = (math.radians(0), 0, 0)
scn.camera = co


# ---------------------------------------------------------------- animation
FPS, NF = 30, 600
def approach(f, start, stop, f_stop=150):
    t = min(1.0, max(0.0, f / f_stop))
    return start + (stop - start) * (1 - (1 - t) ** 2)
def launch(n, a=0.0045, vmax=0.27):
    if n <= 0: return 0.0
    n_acc = vmax / a
    if n <= n_acc: return 0.5 * a * n * n
    return 0.5 * a * n_acc * n_acc + vmax * (n - n_acc)
A_GO, B_GO = 395, 330
def hero_y(f):
    return approach(f, -26.0, -9.2) if f < A_GO else -9.2 + launch(f - A_GO)
def other_x(f):
    return approach(f, 27.0, 8.6) if f < B_GO else 8.6 - launch(f - B_GO)
def cam_z(f):
    t = min(1.0, f / 160); e = 1 - (1 - t) ** 3
    return 61.0 - 4.2 * e - 0.9 * max(0, (f - 160) / 440)
def brake(f, go):
    if f < 105: return 0.0
    if f < 125: return 3.5 * (f - 105) / 20
    if f < go: return 3.5
    return max(0.0, 3.5 * (1 - (f - go) / 6))

if args.anim:
    import json
    from bpy_extras.object_utils import world_to_camera_view
    scn.frame_start, scn.frame_end = 1, NF
    hb = bpy.data.materials.get("tail_Hero"); ob = bpy.data.materials.get("tail_Other")
    track = []
    for f in range(1, NF + 1):
        i = f - 1
        hero.location.y = hero_y(i); hero.keyframe_insert("location", index=1, frame=f)
        other.location.x = other_x(i); other.keyframe_insert("location", index=0, frame=f)
        co.location.z = cam_z(i); co.keyframe_insert("location", index=2, frame=f)
        co.location.x = 0.4 + 0.25 * math.sin(i / 140); co.keyframe_insert("location", index=0, frame=f)
        for m_, go in ((hb, A_GO), (ob, B_GO)):
            sock = m_.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
            sock.default_value = brake(i, go); sock.keyframe_insert("default_value", frame=f)
    for f in range(1, NF + 1):
        scn.frame_set(f)
        def px(o):
            v = world_to_camera_view(scn, co, o.matrix_world.translation + Vector((0, 0, 1.2)))
            return [round(v.x * 1080, 1), round((1 - v.y) * 1920, 1)]
        track.append({"f": f, "A": px(hero), "B": px(other)})
    os.makedirs(args.anim, exist_ok=True)
    json.dump(track, open(os.path.join(HERE, "..", "track.json"), "w"))
    scn.render.filepath = os.path.join(args.anim, "f_")
    scn.render.image_settings.file_format = "PNG"
    scn.frame_start = args.start
    scn.frame_end = args.end or NF
    bpy.ops.render.render(animation=True)
    print("RESULT anim", args.anim)

scn.frame_set(args.frame)
if args.save:
    bpy.ops.wm.save_as_mainfile(filepath=args.save)
if args.still:
    scn.render.filepath = args.still
    scn.render.image_settings.file_format = "PNG"
    bpy.ops.render.render(write_still=True)
    print("RESULT still", args.still)
