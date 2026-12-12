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
ap.add_argument("--pose", type=int, default=-1)
ap.add_argument("--straight", type=float, default=0.6)
ap.add_argument("--pre", type=float, default=0.6)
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

# ---------------------------------------------------------------- street (north-south), parking lanes both sides
ROAD_W = 10.4
half = ROAD_W / 2
PATH_W = 1.8
VERGE = 1.7
L = 120
M = dict(
    grass=mat("grass", PAL["grass"], 0.95, noise=0.35, noise_scale=3),
    asphalt=mat("asphalt", PAL["asphalt"], 0.82, noise=0.18, noise_scale=1.6),
    path=mat("path", PAL["path"], 0.8, noise=0.12, noise_scale=2),
    kerb=mat("kerb", PAL["kerb"], 0.7),
    line=mat("line", PAL["line"], 0.55),
    drive=mat("drive", PAL["driveway"], 0.85, noise=0.12, noise_scale=2.5),
)
plane("Base", ROAD_W + 2, L, (0, 0, -0.012), M["asphalt"])
for sx in (-1, 1):
    box("Kerb", (0.26, L, 0.15), (sx * (half + 0.13), 0, 0.075), M["kerb"], bevel=0.04)
    box("Verge", (VERGE + PATH_W + 30, L, 0.16), (sx * (half + 0.26 + (VERGE + PATH_W + 30) / 2), 0, 0.08), M["grass"])
    plane("Path", PATH_W, L, (sx * (half + 0.26 + VERGE + PATH_W / 2), 0, 0.17), M["path"])
# centre dashes
d = -L / 2
while d < L / 2:
    box("Dash", (0.14, 3.0, 0.005), (0, d + 1.5, 0.012), M["line"]); d += 7.0
import random
random.seed(11)
roofmats = [mat(f"roof{i}", c, 0.7, noise=0.1, noise_scale=6) for i, c in enumerate(PAL["roof"])]
wallm = mat("wall", PAL["wall"], 0.8)
fencem = mat("fence", PAL["fence"], 0.8)
treem = [mat("tree", PAL["tree"], 0.9, noise=0.35, noise_scale=4), mat("tree2", PAL["tree2"], 0.9, noise=0.35, noise_scale=4)]

def hip_roof(name, w, d, h, loc, m, rot=0.0):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    ridge = max(0.0, d / 2 - w / 2) if d > w else 0.0
    vs = [bm.verts.new(p) for p in [(-w / 2, -d / 2, 0), (w / 2, -d / 2, 0), (w / 2, d / 2, 0), (-w / 2, d / 2, 0), (0, -ridge, h), (0, ridge, h)]]
    bm.faces.new((vs[0], vs[1], vs[4])); bm.faces.new((vs[1], vs[2], vs[5], vs[4]))
    bm.faces.new((vs[2], vs[3], vs[5])); bm.faces.new((vs[3], vs[0], vs[4], vs[5]))
    bm.to_mesh(me); bm.free()
    o = link(bpy.data.objects.new(name, me)); o.location = loc; o.rotation_euler.z = rot
    o.data.materials.append(m)
    return o

def house(cx, cy, w, d):
    box("House", (w, d, 2.8), (cx, cy, 1.4), wallm, bevel=0.05)
    hip_roof("Roof", w + 0.9, d + 0.9, 2.1, (cx, cy, 2.8), random.choice(roofmats))

def tree(x, y, r):
    for k in range(random.randint(3, 5)):
        ox, oy = random.uniform(-r * 0.45, r * 0.45), random.uniform(-r * 0.45, r * 0.45)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=r * random.uniform(0.55, 0.8), location=(x + ox, y + oy, 4.5 + random.uniform(-0.4, 0.6)))
        t = bpy.context.active_object; t.scale.z = 0.7
        dm = t.modifiers.new("d", "DISPLACE"); tx = bpy.data.textures.new("tn", "CLOUDS"); tx.noise_scale = 0.55
        dm.texture = tx; dm.strength = 0.45
        t.data.materials.append(random.choice(treem)); bpy.ops.object.shade_smooth()

edge = half + 0.26 + VERGE + PATH_W
for sx in (-1, 1):
    for k, y in enumerate(range(-36, 40, 15)):
        house(sx * (edge + 5.6), y, 10, 11)
        box("Fence", (0.15, 13.5, 1.0), (sx * (edge + 0.4), y + 0.5, 0.5), fencem)
        if k % 2 == 0:
            plane("Drive", 3.0, 3.2 + 0, (sx * (edge + 2.4), y - 4.0, 0.175), M["drive"])
    for y in ((-12.6, 13.8, 31, -33) if sx < 0 else (-17.5, 15.5, 31, -33)):
        tree(sx * (half + 1.2), y, 1.8)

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

CAR_L = 4.78
GAP = 7.2                      # bumper-to-bumper space length
YF = (GAP + CAR_L) / 2         # front parked car centre
XP = -(half - 1.2)             # parked car centre x (about 20 cm off the kerb)
pk = PAL["parked"]
front = car("Front", PAL["other"], (XP, YF, 0), 0)
back = car("Back", pk[0], (XP, -YF, 0), 0)
car("P3", pk[2], (XP, YF + CAR_L + 1.6, 0), 0)
car("P4", pk[3], (XP, -YF - CAR_L - 2.0, 0), 0)
car("P5", pk[1], (-XP, 9.0, 0), 180)
car("P6", "#3F5E8C", (-XP, -12.5, 0), 180)
hero = car("Hero", PAL["hero"], (XP + 2.84, YF, 0), 0, logo=True)
# indicators (amber) on the hero, keyed later
indm = mat("ind_Hero", "#C77A1A", 0.3, emit="#FFA41C", emit_str=0.0)
for yy in (2.2, -2.2):
    box("Hero_ind", (0.16, 0.16, 0.08), (-0.86, yy, 0.86), indm, bevel=0.03, parent=hero)

# ---------------------------------------------------------------- camera
cam = bpy.data.cameras.new("Cam")
cam.lens = 100
cam.sensor_fit = "HORIZONTAL"
cam.sensor_width = 36
co = link(bpy.data.objects.new("Cam", cam))
co.location = (-3.0, 4.56, 43)
co.rotation_euler = (math.radians(0), 0, 0)
scn.camera = co


# ---------------------------------------------------------------- parking path (kinematic bicycle model)
FPS = 30
WB = 2.7                     # wheelbase
REAR = -WB / 2               # rear axle offset from body centre (local y)
DELTA = math.radians(33)     # full lock
RAD = WB / math.tan(DELTA)   # rear-axle turning radius
X0 = XP + 2 * RAD * (1 - math.cos(math.radians(45))) + math.sin(math.radians(45)) * args.straight   # about 1 m beside the front car

def ease(t):
    t = min(1.0, max(0.0, t)); return t * t * (3 - 2 * t)

def centre(rx, ry, th):
    return rx - math.sin(th) * (-REAR), ry + math.cos(th) * (-REAR)

def build_path():
    """Per-frame (x, y, heading, gear, steer) with gear -1 reverse, 0 stop, 1 forward; steer -1 left, 1 right."""
    poses = []
    # rear axle start so the body centre ends level with the front car (rear bumpers aligned)
    th = 0.0
    rx, ry = X0, YF + REAR
    def hold(n, gear=0, steer=0):
        for _ in range(n): poses.append((*centre(rx, ry, th), th, gear, steer))
    # 0. drive in (f 0-95)
    start_y = ry - 22
    for i in range(96):
        e = 1 - (1 - min(1, i / 95)) ** 2
        poses.append((*centre(rx, start_y + 22 * e, th), th, 1 if i < 95 else 0, 0))
    hold(70)                                   # step 1: line up   f96-165
    # reverse straight until our rear bumper passes theirs
    n = 30; ry0 = ry
    for i in range(1, n + 1):
        ry = ry0 - args.pre * ease(i / n)
        poses.append((*centre(rx, ry, th), th, -1, 0))
    hold(15, 0, -1)                            # wheel to full left
    # 1. reverse on left lock to -45 deg
    n = 96; th0, rx0, ry0 = th, rx, ry
    cx, cy = rx0 - RAD * math.cos(th0), ry0 - RAD * math.sin(th0)   # turn centre to the car's left
    for i in range(1, n + 1):
        a = -math.radians(45) * ease(i / n)
        th = th0 + a
        rx, ry = cx + RAD * math.cos(th), cy + RAD * math.sin(th)
        poses.append((*centre(rx, ry, th), th, -1, -1))
    hold(15, 0, 0)                             # straighten
    # 2. straight back at 45 deg
    dstr = args.straight
    n = 36; rx0, ry0 = rx, ry
    for i in range(1, n + 1):
        k = dstr * ease(i / n)
        rx, ry = rx0 + math.sin(th) * k, ry0 - math.cos(th) * k
        poses.append((*centre(rx, ry, th), th, -1, 0))
    hold(15, 0, 1)                             # wheel to full right
    # 3. reverse on right lock back to 0 deg
    n = 96; th0, rx0, ry0 = th, rx, ry
    cx, cy = rx0 + RAD * math.cos(th0), ry0 + RAD * math.sin(th0)   # turn centre to the car's right
    for i in range(1, n + 1):
        th = th0 + math.radians(45) * ease(i / n)
        rx, ry = cx - RAD * math.cos(th), cy - RAD * math.sin(th)
        poses.append((*centre(rx, ry, th), th, -1, 1))
    hold(15, 0, 0)
    # 4. roll forward to centre the car in the space
    x, y, _, _, _ = poses[-1]
    fwd = -y
    n = 45; ry0 = ry
    for i in range(1, n + 1):
        ry = ry0 + fwd * ease(i / n)
        poses.append((*centre(rx, ry, th), th, 1, 0))
    return poses

POSES = build_path()

def rect(x, y, th, w=2.02, l=4.78):
    c, s_ = math.cos(th), math.sin(th)
    pts = []
    for lx, ly in ((-w/2, -l/2), (w/2, -l/2), (w/2, l/2), (-w/2, l/2)):
        pts.append((x + lx * c - ly * s_, y + lx * s_ + ly * c))
    return pts

def seg_dist(p, a, b):
    ax, ay = a; bx, by = b; px, py = p
    dx, dy = bx - ax, by - ay
    t = max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)

def poly_dist(P, Q):
    d = 1e9
    for A, B in ((P, Q), (Q, P)):
        for p in A:
            for i in range(4):
                d = min(d, seg_dist(p, B[i], B[(i + 1) % 4]))
    return d

mind = 1e9
for (x, y, th, g, st) in POSES:
    H = rect(x, y, th)
    mind = min(mind, poly_dist(H, rect(XP, YF, 0)), poly_dist(H, rect(XP, -YF, 0)))
fx, fy, fth, _, _ = POSES[-1]
kerb_gap = (fx - 1.01) - (-half)
print(f"PATH frames={len(POSES)} min_clearance={mind:.2f} m final x={fx:.2f} y={fy:.2f} heading={math.degrees(fth):.1f} kerb_gap={kerb_gap:.2f} m")

NF = len(POSES) + 135     # hold + end card time

def set_pose(f):
    x, y, th, g, st = POSES[min(f, len(POSES) - 1)]
    hero.location.x, hero.location.y = x, y
    hero.rotation_euler.z = th

if args.pose >= 0:
    set_pose(args.pose)

if args.anim:
    import json
    from bpy_extras.object_utils import world_to_camera_view
    scn.frame_start, scn.frame_end = 1, NF
    tb = bpy.data.materials.get("tail_Hero"); im = bpy.data.materials.get("ind_Hero")
    track = []
    for f in range(1, NF + 1):
        i = f - 1
        x, y, th, g, st = POSES[min(i, len(POSES) - 1)]
        hero.location.x, hero.location.y, hero.rotation_euler.z = x, y, th
        hero.keyframe_insert("location", frame=f); hero.keyframe_insert("rotation_euler", index=2, frame=f)
        tsock = tb.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
        tsock.default_value = 3.0 if (g <= 0 and 40 < i < len(POSES)) else 0.0
        tsock.keyframe_insert("default_value", frame=f)
        isock = im.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
        isock.default_value = 6.0 if (30 < i < len(POSES) - 20 and (i // 12) % 2 == 0) else 0.0
        isock.keyframe_insert("default_value", frame=f)
    for fc in (tb.node_tree.animation_data.action, im.node_tree.animation_data.action):
        pass
    for f in range(1, NF + 1):
        scn.frame_set(f)
        v = world_to_camera_view(scn, co, hero.matrix_world.translation + Vector((0, 0, 1.2)))
        x, y, th, g, st = POSES[min(f - 1, len(POSES) - 1)]
        track.append({"f": f, "x": round(v.x * 1080, 1), "y": round((1 - v.y) * 1920, 1), "deg": round(math.degrees(th), 1), "gear": g, "steer": st})
    json.dump({"poses": len(POSES), "nf": NF, "track": track}, open(os.path.join(HERE, "..", "track.json"), "w"))
    os.makedirs(args.anim, exist_ok=True)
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
