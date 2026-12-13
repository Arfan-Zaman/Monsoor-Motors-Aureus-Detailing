"""E08 "Two-lane roundabout: which lane to turn right?" - top-down 3D scene (AutoDad style), Monsoor branding.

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
ap.add_argument("--pose", type=int, default=-1)
ap.add_argument("--track", action="store_true")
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


# ---------------------------------------------------------------- E08: two-lane roundabout (left-hand traffic, clockwise)
# Arms N/S/E/W: two lanes each way (3.5 m), 1.6 m raised median. Circle: island 6 m, apron to 7.5 m,
# inner lane 7.5-11.5, outer lane 11.5-15.5.
LANE = 3.5
MED = 0.8                    # median half width
ARM = MED + 2 * LANE         # 7.8 m: arm half width
R_IS, R_AP, R_MID, R_O = 6.0, 7.5, 11.5, 15.5
RF = 6.0                     # kerb fillet radius at the arm corners
L = 140
import random
random.seed(8)

M = dict(
    grass=mat("grass", PAL["grass"], 0.95, noise=0.35, noise_scale=3),
    asphalt=mat("asphalt", PAL["asphalt"], 0.82, noise=0.18, noise_scale=1.6),
    path=mat("path", PAL["path"], 0.8, noise=0.12, noise_scale=2),
    kerb=mat("kerb", PAL["kerb"], 0.7),
    line=mat("line", PAL["line"], 0.55),
    apron=mat("apron", "#B98B6E", 0.85, noise=0.2, noise_scale=6),
    drive=mat("drive", PAL["driveway"], 0.85, noise=0.12, noise_scale=2.5),
)

def prism(name, pts, z0, z1, m):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bot = [bm.verts.new((x, y, z0)) for x, y in pts]
    top = [bm.verts.new((x, y, z1)) for x, y in pts]
    bm.faces.new(bot[::-1]); bm.faces.new(top)
    n = len(pts)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((bot[i], bot[j], top[j], top[i]))
    bm.to_mesh(me); bm.free()
    o = link(bpy.data.objects.new(name, me)); o.data.materials.append(m)
    return o

def arcpts(cx, cy, r, a0, a1, n=24):
    return [(cx + r * math.cos(a0 + (a1 - a0) * k / n), cy + r * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]

def corner_block(off, z1, m, name):
    """Grass/kerb block in the SE quadrant, offset 'off' m away from the road; rotated copies fill the rest."""
    a, ro, rf = ARM + off, R_O + off, RF - off
    yc = -math.sqrt((ro + rf) ** 2 - (a + rf) ** 2)
    cx = a + rf
    # tangent points
    t_line = (a, yc)
    ang_c = math.atan2(yc, cx)                       # direction origin -> fillet centre
    t_circ = (ro * math.cos(ang_c), ro * math.sin(ang_c))
    # fillet arc around (cx, yc) from the line tangent (angle pi) to the circle tangent (angle ang_c + pi)
    f1 = arcpts(cx, yc, rf, math.pi, ang_c + math.pi, 12)
    # circle arc from ang_c to the mirror angle (mirror about y = -x)
    mir = -math.pi / 2 - ang_c
    c_arc = arcpts(0, 0, ro, ang_c, mir, 16)[1:-1]
    # mirrored fillet: reflect f1 about the line y = -x : (x, y) -> (-y, -x)
    f2 = [(-y, -x) for (x, y) in reversed(f1)]
    pts = [(a, -L)] + f1 + c_arc + f2 + [(L, -a), (L, -L)]
    objs = []
    for k in range(4):
        th = k * math.pi / 2
        c, s = math.cos(th), math.sin(th)
        objs.append(prism(f"{name}{k}", [(x * c - y * s, x * s + y * c) for x, y in pts], 0.0, z1, m))
    return objs

plane("Base", 2 * L, 2 * L, (0, 0, -0.012), M["asphalt"])
corner_block(0.0, 0.15, M["kerb"], "Kerb")
corner_block(0.26, 0.16, M["grass"], "Verge")

# footpaths inside the verge, along each arm
for k in range(4):
    th = k * math.pi / 2
    c, s = math.cos(th), math.sin(th)
    for sx in (-1, 1):
        x0, y0 = sx * (ARM + 2.6), -(R_O + 9 + 60)
        o = plane("Path", 1.8, 120, (0, 0, 0.17), M["path"])
        o.location = (x0 * c - y0 * s, x0 * s + y0 * c, 0.17); o.rotation_euler.z = th

# central island: kerb ring, apron, grass, one big tree and shrubs
bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=R_AP, depth=0.12, location=(0, 0, 0.06))
o = bpy.context.active_object; o.data.materials.append(M["apron"])
bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=R_IS + 0.25, depth=0.2, location=(0, 0, 0.1))
o = bpy.context.active_object; o.data.materials.append(M["kerb"])
bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=R_IS, depth=0.24, location=(0, 0, 0.12))
o = bpy.context.active_object; o.data.materials.append(M["grass"])

# medians (splitter islands) on each arm: rounded nose near the circle
for k in range(4):
    th = k * math.pi / 2
    c, s = math.cos(th), math.sin(th)
    y_n = -(R_O + 1.2)
    pts = [(-MED, -(R_O + 40))] + [(MED * math.cos(a), y_n + MED * math.sin(a)) for a in [math.pi - i * math.pi / 10 for i in range(11)]][::1] + [(MED, -(R_O + 40))]
    pts = [(-MED, -(R_O + 40)), (-MED, y_n)] + [(MED * math.cos(math.pi - i * math.pi / 10), y_n + MED * math.sin(math.pi - i * math.pi / 10)) for i in range(1, 10)] + [(MED, y_n), (MED, -(R_O + 40))]
    prism(f"Med{k}", [(x * c - y * s, x * s + y * c) for x, y in pts], 0.0, 0.15, M["kerb"])
    inner = [(x * 0.7, y + (0.25 if y > -(R_O + 39) else 0)) for x, y in pts]
    prism(f"MedG{k}", [(x * c - y * s, x * s + y * c) for x, y in inner], 0.0, 0.16, M["grass"])

# lane markings
def dash(x, y, rot, l=2.0, w=0.14):
    box("Dash", (w, l, 0.005), (x, y, 0.012), M["line"], rot_z=rot)

# circulating lane divider (dashed circle)
n = 30
for i in range(n):
    a = 2 * math.pi * i / n
    dash(R_MID * math.cos(a), R_MID * math.sin(a), a, l=1.4)
for k in range(4):
    th = k * math.pi / 2
    c, s = math.cos(th), math.sin(th)
    # lane dividers on both carriageways of each arm
    for sx in (-1, 1):
        x0 = sx * (MED + LANE)
        y = -(R_O + 3.5)
        while y > -(R_O + 60):
            dash(x0 * c - y * s, x0 * s + y * c, th, l=3.0); y -= 9.0
    # give-way line: dashed arc across the entry lanes (left half of each arm, x in [-ARM, -MED])
    rg = R_O + 0.35
    a0 = math.atan2(-math.sqrt(rg * rg - ARM * ARM), -ARM)
    a1 = math.atan2(-math.sqrt(rg * rg - MED * MED), -MED)
    for i in range(9):
        a = a0 + (a1 - a0) * (i + 0.5) / 9
        x, y = rg * math.cos(a), rg * math.sin(a)
        box("GiveWay", (0.55, 0.32, 0.005), (x * c - y * s, x * s + y * c, 0.013), M["line"], rot_z=a + th)

# houses and trees in the four corners
roofmats = [mat(f"roof{i}", cc, 0.7, noise=0.1, noise_scale=6) for i, cc in enumerate(PAL["roof"])]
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

def house(cx, cy, w, d, rot=0.0):
    box("House", (w, d, 2.8), (cx, cy, 1.4), wallm, bevel=0.05, rot_z=rot)
    hip_roof("Roof", w + 0.9, d + 0.9, 2.1, (cx, cy, 2.8), random.choice(roofmats), rot)

def tree(x, y, r):
    for k in range(random.randint(3, 5)):
        ox, oy = random.uniform(-r * 0.45, r * 0.45), random.uniform(-r * 0.45, r * 0.45)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=r * random.uniform(0.55, 0.8), location=(x + ox, y + oy, 4.5 + random.uniform(-0.4, 0.6)))
        t = bpy.context.active_object; t.scale.z = 0.7
        dm = t.modifiers.new("d", "DISPLACE"); tx = bpy.data.textures.new("tn", "CLOUDS"); tx.noise_scale = 0.55
        dm.texture = tx; dm.strength = 0.45
        t.data.materials.append(random.choice(treem)); bpy.ops.object.shade_smooth()

E = ARM + 4.6                      # first house line from the arm edge
for qx in (-1, 1):
    for qy in (-1, 1):
        for d in (0, 15, 30):
            house(qx * (E + 5.5), qy * (R_O + 13 + d), 10, 11)
            house(qx * (R_O + 13 + d), qy * (E + 5.5), 11, 10)
        tree(qx * (ARM + 1.3), qy * (R_O + 9), 1.6)
        tree(qx * (R_O + 9), qy * (ARM + 1.3), 1.6)
tree(0, 0, 3.0)
for a in range(0, 360, 60):
    tree(3.6 * math.cos(math.radians(a)), 3.6 * math.sin(math.radians(a)), 0.9)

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

# ---------------------------------------------------------------- E08 cars, paths, camera, animation
CAR_L = 4.78
FPS = 30
XB, XA = -(MED + LANE / 2), -(MED + LANE * 1.5)      # right (B) and left (A) entry lane centres: -2.55, -6.05
R_IN, R_OUT = 9.5, 13.5                              # circulating lane centres
rg = R_O + 0.35
YB = -math.sqrt(rg * rg - XB * XB) - 0.45 - CAR_L / 2   # stop with the front 45 cm behind the give-way line
YA = -math.sqrt(rg * rg - XA * XA) - 0.45 - CAR_L / 2

def bez(p0, p1, p2, p3, n=60):
    out = []
    for i in range(n + 1):
        t = i / n; u = 1 - t
        out.append((u**3*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t**3*p3[0],
                    u**3*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t**3*p3[1]))
    return out

def circ(r, phi_deg):
    p = math.radians(phi_deg); return (r * math.cos(p), r * math.sin(p))

def tang(phi_deg):            # clockwise travel direction at angle phi
    p = math.radians(phi_deg); return (math.sin(p), -math.cos(p))

def add(a, b, k=1.0): return (a[0] + b[0] * k, a[1] + b[1] * k)

def lane_path(x0, y0, r, phi_in, phi_out, exit_pt, exit_dir, k_in=5.0, k_out=5.0, tail=40):
    """Straight-ahead start -> Bezier into circle lane -> clockwise arc -> Bezier to exit lane -> straight."""
    pin, pout = circ(r, phi_in), circ(r, phi_out)
    pts = bez((x0, y0), (x0, y0 + k_in), add(pin, tang(phi_in), -k_in), pin)
    n = max(8, int(abs(phi_out - phi_in) / 3))
    pts += [circ(r, phi_in + (phi_out - phi_in) * i / n) for i in range(1, n + 1)]
    pts += bez(pout, add(pout, tang(phi_out), k_out), add(exit_pt, exit_dir, -k_out), exit_pt)[1:]
    pts += [add(exit_pt, exit_dir, tail * i / 20) for i in range(1, 21)]
    return pts

PATH_B = lane_path(XB, YB, R_IN, -140, -315, (18.0, MED + LANE / 2), (1, 0))                 # right turn, exit east, right lane
PATH_A = lane_path(XA, YA, R_OUT, -122, -238, (XA, 18.0), (0, 1), k_in=4.0, k_out=4.0)        # straight ahead, exit north, left lane
PATH_AX = lane_path(XA, YA, R_OUT, -122, -340, (18.0, MED + LANE * 1.5), (1, 0), k_in=4.0)    # the wrong move: right turn from the left lane

def resample(pts):
    s = [0.0]
    for i in range(1, len(pts)):
        s.append(s[-1] + math.dist(pts[i - 1], pts[i]))
    return s

def at(pts, s_arr, d):
    d = max(0.0, min(d, s_arr[-1] - 1e-6))
    i = max(1, next(k for k in range(1, len(s_arr)) if s_arr[k] >= d))
    t = (d - s_arr[i - 1]) / max(1e-9, s_arr[i] - s_arr[i - 1])
    x = pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * t
    y = pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * t
    j = min(len(pts) - 1, i + 1)
    dx, dy = pts[j][0] - pts[i - 1][0], pts[j][1] - pts[i - 1][1]
    return x, y, math.atan2(-dx, dy)      # heading: car forward is local +Y

def drive(pts, f_start, nf, vmax=8.0, acc=2.5):
    """Per-frame (x, y, heading, speed) from rest along pts starting at frame f_start."""
    s_arr = resample(pts); out = []; d = 0.0; v = 0.0
    for f in range(nf):
        if f > f_start:
            v = min(vmax, v + acc / FPS); d += v / FPS
        x, y, th = at(pts, s_arr, d)
        out.append((x, y, th, v if f > f_start else 0.0))
    return out

def approach(track, x, y_stop, f_end, dist=26.0):
    """Overwrite the first f_end frames: roll in from dist m back, decelerating to a stop."""
    for f in range(f_end + 1):
        e = 1 - (1 - f / f_end) ** 2
        v = (1 - f / f_end) * 2 * dist / (f_end / FPS)
        track[f] = (x, y_stop - dist * (1 - e), 0.0, v)

NF = 680
GO_B, GO_A = 300, 348                   # B goes after the reveal; A goes straight once B is clear of its lane
TB = drive(PATH_B, GO_B, NF); approach(TB, XB, YB, 75)
TA = drive(PATH_A, GO_A, NF); approach(TA, XA, YA, 88)

# clearance check between the two cars and from the island
def rect(x, y, th, w=2.02, l=4.78):
    c, s_ = math.cos(th), math.sin(th)
    return [(x + lx * c - ly * s_, y + lx * s_ + ly * c) for lx, ly in ((-w/2, -l/2), (w/2, -l/2), (w/2, l/2), (-w/2, l/2))]
def seg_dist(p, a, b):
    ax, ay = a; bx, by = b; px, py = p
    dx, dy = bx - ax, by - ay
    t = max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)
def poly_dist(P, Q):
    return min(seg_dist(p, B[i], B[(i + 1) % 4]) for A_, B in ((P, Q), (Q, P)) for p in A_ for i in range(4))
mind = min(poly_dist(rect(*TB[f][:3]), rect(*TA[f][:3])) for f in range(NF))
isl = min(min(math.hypot(px, py) for px, py in rect(*TB[f][:3])) for f in range(GO_B, NF))
print(f"PATHS B_len={resample(PATH_B)[-1]:.1f} m A_len={resample(PATH_A)[-1]:.1f} m min_gap_AB={mind:.2f} m B_min_r={isl:.2f} m (apron {R_AP})")

# ---------------------------------------------------------------- cars
hero = car("Hero", PAL["hero"], (XB, YB, 0), 0, logo=True)
other = car("Other", PAL["other"], (XA, YA, 0), 0)
pk = PAL["parked"]
car("P1", pk[1], (MED + LANE / 2, 30, 0), 180)
car("P2", pk[0], (-30, MED + LANE * 1.5, 0), -90)
car("P3", pk[2], (34, -(MED + LANE / 2), 0), 90)

def indicators(root, name):
    ms = {}
    for side, sx in (("L", -1), ("R", 1)):
        m = mat(f"ind{side}_{name}", "#C77A1A", 0.3, emit="#FFA41C", emit_str=0.0)
        ms[side] = m
        for yy in (2.22, -2.2):
            box(f"{name}_ind{side}", (0.18, 0.16, 0.08), (sx * 0.84, yy, 0.86), m, bevel=0.03, parent=root)
    return ms
IND = {"Hero": indicators(hero, "Hero"), "Other": indicators(other, "Other")}

# ---------------------------------------------------------------- camera
cam = bpy.data.cameras.new("Cam")
cam.lens = 100; cam.sensor_fit = "HORIZONTAL"; cam.sensor_width = 36
co = link(bpy.data.objects.new("Cam", cam))
co.location = (0.0, -1.2, 35.0 * 100 / 36)
scn.camera = co

def phi_deg(x, y):
    return math.degrees(math.atan2(y, x))

def ind_state(name, f, x, y):
    """Which indicator blinks: 'R', 'L' or ''. Hero: right on approach, left after passing the north exit.
    Other: right while waiting (the quiz), off at the reveal, left after passing the west exit."""
    if name == "Hero":
        if f < 20: return ""
        if x > 22: return ""
        if f > GO_B and y > -2 and x > -1.5: return "L"         # past the north exit, heading for east
        return "R"
    else:
        if 20 <= f < 280: return "R"
        if f > GO_A and y > -2 and y < 22: return "L"           # past the west exit, heading for north
        return ""

def pose_at(f):
    for name, root, T in (("Hero", hero, TB), ("Other", other, TA)):
        x, y, th, v = T[min(f, NF - 1)]
        root.location.x, root.location.y = x, y; root.rotation_euler.z = th

if args.pose >= 0:
    pose_at(args.pose)
    for name, T in (("Hero", TB), ("Other", TA)):
        x, y, th, v = T[args.pose]
        s = ind_state(name, args.pose, x, y)
        if s: IND[name][s].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 6.0
        if v < 0.3:
            bpy.data.materials[f"tail_{name}"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 3.0

def to_px(x, y, z=1.2):
    from bpy_extras.object_utils import world_to_camera_view
    v = world_to_camera_view(scn, co, Vector((x, y, z)))
    return round(v.x * 1080, 1), round((1 - v.y) * 1920, 1)

if args.anim or args.track:
    import json
    bpy.context.view_layer.update()
    scn.frame_start, scn.frame_end = 1, NF
    trk = []
    for f in range(1, NF + 1):
        i = f - 1
        for name, root, T in (("Hero", hero, TB), ("Other", other, TA)):
            x, y, th, v = T[i]
            root.location.x, root.location.y, root.rotation_euler.z = x, y, th
            root.keyframe_insert("location", frame=f); root.keyframe_insert("rotation_euler", index=2, frame=f)
            s = ind_state(name, i, x, y)
            for side in ("L", "R"):
                sock = IND[name][side].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
                sock.default_value = 6.0 if (s == side and (i // 12) % 2 == 0) else 0.0
                sock.keyframe_insert("default_value", frame=f)
            tsock = bpy.data.materials[f"tail_{name}"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
            tsock.default_value = 3.0 if (v < 0.3 and i > 40) else 0.0
            tsock.keyframe_insert("default_value", frame=f)
        bx, by = to_px(*TB[i][:2]); ax, ay = to_px(*TA[i][:2])
        trk.append({"f": f, "B": [bx, by, round(math.degrees(TB[i][2]), 1)], "A": [ax, ay, round(math.degrees(TA[i][2]), 1)],
                    "indB": ind_state("Hero", i, *TB[i][:2]), "indA": ind_state("Other", i, *TA[i][:2])})
    paths = {k: [to_px(x, y, 0.05) for x, y in P[::2]] for k, P in (("B", PATH_B[:-14]), ("A", PATH_A[:-14]), ("AX", PATH_AX[:-14]))}
    # where the wrong right turn from the left lane meets B's exit
    best = min(((math.dist(p, q), p, q) for p in PATH_AX for q in PATH_B[len(PATH_B) // 2:]), key=lambda t: t[0])
    cross = to_px((best[1][0] + best[2][0]) / 2, (best[1][1] + best[2][1]) / 2, 0.05)
    json.dump({"nf": NF, "goB": GO_B, "goA": GO_A, "track": trk, "paths": paths, "cross": cross,
               "stopB": to_px(XB, YB), "stopA": to_px(XA, YA)}, open(os.path.join(HERE, "..", "track.json"), "w"))
    print("TRACK written; cross gap", round(best[0], 2), "m at px", cross)

if args.anim:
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
