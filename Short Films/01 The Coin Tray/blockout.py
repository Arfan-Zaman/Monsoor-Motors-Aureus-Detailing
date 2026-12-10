""""The Coin Tray": Blender blockout of the eight shots.

Run:  blender -b --python-exit-code 1 -P "Short Films/01 The Coin Tray/blockout.py"
Writes blockout/shot01.png … shot08.png (1080x1920). These are layout references only:
they fix camera, staging and scale for the painted keyframes made in Higgsfield.
"""
import bpy, math, pathlib
from mathutils import Vector

OUT = pathlib.Path(__file__).resolve().parent / "blockout"
OUT.mkdir(exist_ok=True)
R = math.radians
MATS = {}


def col(h):
    h = h.lstrip("#")
    return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))


def mat(h):
    if h not in MATS:
        m = bpy.data.materials.new(h)
        m.diffuse_color = (*col(h), 1)
        MATS[h] = m
    return MATS[h]


def fin(o, c, parent, size=None):
    if size:
        o.scale = size
    o.data.materials.append(mat(c))
    if parent:
        o.parent = parent
    return o


def box(loc, size, c, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    return fin(bpy.context.object, c, parent, size)


def ball(loc, size, c, parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.5, location=loc, segments=24, ring_count=12)
    o = fin(bpy.context.object, c, parent, size if isinstance(size, tuple) else (size,) * 3)
    bpy.ops.object.shade_smooth()
    return o


def cyl(loc, r, d, c, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=loc, rotation=rot, vertices=28)
    return fin(bpy.context.object, c, parent)


def ring(loc, R_, r, c, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_, minor_radius=r, location=loc, rotation=rot)
    return fin(bpy.context.object, c, parent)


def group(loc=(0, 0, 0), rot=(0, 0, 0), scale=1.0):
    bpy.ops.object.empty_add(location=loc, rotation=rot)
    e = bpy.context.object
    e.scale = (scale,) * 3
    return e


SKIN_R, SKIN_D, SKIN_M = "#B9794F", "#E0A98A", "#B07A55"


def person(loc, face=0, shirt="#2E5FA8", pants="#2B2F3A", skin=SKIN_R, hair="#15110F", scale=1.0,
           arm_l=(0, 12, 0), arm_r=(0, -12, 0), lean=0, legs=True, pack=None, belly=0.0):
    """Mannequin facing -Y when face=0. arm_* = (pitch forward, roll out, yaw) in degrees."""
    g = group(loc, (R(lean), 0, R(face)), scale)
    if legs:
        box((-0.11, 0, 0.45), (0.17, 0.2, 0.9), pants, parent=g)
        box((0.11, 0, 0.45), (0.17, 0.2, 0.9), pants, parent=g)
        box((-0.11, -0.05, 0.04), (0.18, 0.32, 0.08), "#1A1A1A", parent=g)
        box((0.11, -0.05, 0.04), (0.18, 0.32, 0.08), "#1A1A1A", parent=g)
    box((0, 0, 1.2), (0.46, 0.26, 0.62), shirt, parent=g)
    if belly:
        ball((0, -0.1, 1.08), (0.5, 0.42 + belly, 0.5), shirt, parent=g)
    cyl((0, 0, 1.55), 0.06, 0.1, skin, parent=g)
    ball((0, 0, 1.7), (0.25, 0.27, 0.29), skin, parent=g)
    ball((0, 0.03, 1.76), (0.27, 0.28, 0.24), hair, parent=g)
    box((0, -0.14, 1.69), (0.035, 0.05, 0.06), skin, parent=g)  # nose marks the facing side
    for sx, a in ((-1, arm_l), (1, arm_r)):
        s = group((sx * 0.28, 0, 1.46), (R(-a[0]), R(a[1]), R(a[2])))
        s.parent = g
        box((0, 0, -0.16), (0.11, 0.12, 0.34), shirt, parent=s)
        box((0, 0, -0.45), (0.09, 0.1, 0.3), skin, parent=s)
        ball((0, 0, -0.64), 0.12, skin, parent=s)
    if pack:
        box((0, 0.22, 1.2), (0.36, 0.2, 0.48), pack, parent=g)
    return g


def car(loc, face=0, body="#F2F2F0", scale=1.0, bonnet_up=False):
    """Hatchback, nose toward -X when face=0."""
    g = group(loc, (0, 0, R(face)), scale)
    box((0, 0, 0.56), (4.1, 1.72, 0.58), body, parent=g)
    box((0.35, 0, 1.1), (2.35, 1.58, 0.56), body, parent=g)
    box((0.35, 0, 1.12), (2.0, 1.62, 0.4), "#1B2733", parent=g)      # side glass
    box((-0.86, 0, 1.1), (0.06, 1.4, 0.42), "#1B2733", rot=(0, R(-28), 0), parent=g)  # windscreen
    if bonnet_up:
        box((-1.25, 0, 1.25), (1.3, 1.6, 0.05), body, rot=(0, R(52), 0), parent=g)
        box((-1.45, 0, 0.8), (1.0, 1.4, 0.2), "#2A2A2A", parent=g)
    for x in (-1.32, 1.32):
        for y in (-0.86, 0.86):
            cyl((x, y, 0.33), 0.33, 0.22, "#151515", rot=(R(90), 0, 0), parent=g)
            cyl((x, y * 1.02, 0.33), 0.17, 0.24, "#B9BDC2", rot=(R(90), 0, 0), parent=g)
    for y in (-0.62, 0.62):
        box((-2.05, y, 0.68), (0.06, 0.36, 0.14), "#FFF3C4", parent=g)
        box((2.05, y, 0.72), (0.06, 0.3, 0.16), "#B5231B", parent=g)
    box((-2.06, 0, 0.42), (0.05, 0.5, 0.13), "#E9E9E9", parent=g)  # plate, left blank
    return g


def bike(loc, face=0):
    g = group(loc, (0, 0, R(face)))
    for x in (-0.52, 0.52):
        ring((x, 0, 0.34), 0.32, 0.025, "#151515", rot=(R(90), 0, 0), parent=g)
    box((0, 0, 0.62), (0.9, 0.04, 0.04), "#D9482B", rot=(0, R(12), 0), parent=g)
    box((-0.2, 0, 0.48), (0.6, 0.04, 0.04), "#D9482B", rot=(0, R(-38), 0), parent=g)
    box((0.3, 0, 0.5), (0.5, 0.04, 0.04), "#D9482B", rot=(0, R(48), 0), parent=g)
    box((-0.42, 0, 0.92), (0.04, 0.5, 0.04), "#222222", parent=g)
    box((0.28, 0, 0.84), (0.24, 0.12, 0.05), "#222222", parent=g)
    box((0.62, 0, 0.78), (0.42, 0.42, 0.42), "#E8B13A", parent=g)   # delivery box
    return g


def shot(n, cam, look, lens, bg):
    sc = bpy.context.scene
    bpy.ops.object.camera_add(location=cam)
    c = bpy.context.object
    c.rotation_euler = (Vector(look) - Vector(cam)).to_track_quat("-Z", "Y").to_euler()
    c.data.lens = lens
    sc.camera = c
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, 100
    sh = sc.display.shading
    sh.light, sh.color_type = "STUDIO", "MATERIAL"
    sh.show_shadows, sh.show_cavity, sh.show_object_outline = True, True, True
    sh.shadow_intensity = 0.35
    sh.object_outline_color = (0.02, 0.02, 0.04)
    sh.background_type, sh.background_color = "VIEWPORT", col(bg)
    sc.display.render_aa = "8"
    sc.view_settings.view_transform = "Standard"
    sc.render.filepath = str(OUT / f"shot{n:02d}.png")
    bpy.ops.render.render(write_still=True)
    print("rendered", n)


def new():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    MATS.clear()


def driveway(sky_wall="#C9B79A"):
    box((0, 6, -0.05), (40, 40, 0.1), "#8C8A84")                   # ground
    box((0, 3.2, -0.04), (7, 9, 0.1), "#B4AFA6")                   # concrete drive
    box((0, 8.2, 1.7), (14, 0.4, 3.4), sky_wall)                   # house
    box((0, 7.98, 1.2), (4.6, 0.1, 2.3), "#E7E2D8")                # garage door
    box((0, 8.3, 3.7), (15, 1.4, 0.5), "#7A3E2C")                  # roof line
    box((-5.2, 6.5, 0.5), (0.2, 6, 1.0), "#6E7B52")                # hedge
    ball((5.5, 6.8, 2.6), (2.6, 2.6, 3.2), "#58703F")              # tree
    cyl((5.5, 6.8, 0.8), 0.18, 1.6, "#5A4030")



WHITE = "#F2F2F0"
D1 = dict(shirt="#3E7A5A", pants="#2B2F3A", skin=SKIN_R)              # first dad
M1 = dict(shirt="#C8463A", pants="#3A4660", skin=SKIN_M, hair="#2A1D18", scale=0.92)
G1 = dict(shirt="#E8B13A", pants="#3A4660", skin=SKIN_M, hair="#2A1D18")   # daughter
D2 = dict(shirt="#7A4FA0", pants="#B9A98A", skin=SKIN_D, hair="#B5651D")   # second dad
M2 = dict(shirt="#2E8FA8", pants="#2B2F3A", skin=SKIN_D, hair="#D9B25A", scale=0.92)


def carpark(dad, mum, second=False):
    box((0, 6, -0.05), (40, 40, 0.1), "#6F7078")
    for x in (-3.2, -0.6, 2.0, 4.6):
        box((x, 4.2, 0.0), (0.1, 4.6, 0.02), "#E9E6DE")                # bay lines
    box((0, 11, 3.5), (18, 0.5, 7), "#D9D4C8")                         # hospital
    for i in range(5):
        for j in range(3):
            box((-6 + i * 3, 10.72, 1.6 + j * 1.8), (1.6, 0.05, 1.0), "#8FB3C9")
    box((0, 10.7, 6.2), (0.5, 0.06, 1.5), "#C8463A"); box((0, 10.7, 6.2), (1.5, 0.06, 0.5), "#C8463A")
    car((0.6, 4.4, 0), face=-18)
    box((0.95, 3.2, 0.95), (0.06, 0.9, 0.9), WHITE, rot=(0, 0, R(52)))  # rear door, open
    box((2.75, 1.7, 0.75), (0.34, 0.3, 1.5), "#E8B13A")                # parking machine
    box((2.75, 1.54, 1.15), (0.22, 0.02, 0.2), "#1B2733")
    if not second:
        person((1.5, 2.75, 0), face=160, arm_l=(70, 8, 0), arm_r=(70, -8, 0), lean=14, **dad)
        box((1.42, 3.22, 1.02), (0.36, 0.5, 0.3), "#3A4660")           # baby capsule
        person((2.55, 2.5, 0), face=150, **mum)
    else:
        person((2.8, 1.05, 0), face=180, arm_l=(40, 10, 0), arm_r=(75, -6, 0), **dad)   # at the machine, coin up
        cyl((2.55, 1.45, 1.32), 0.04, 0.008, "#D8A93B", rot=(R(90), 0, 0))
        person((1.5, 2.75, 0), face=160, arm_l=(70, 8, 0), arm_r=(70, -8, 0), lean=14, **mum)
        box((1.42, 3.22, 1.02), (0.36, 0.5, 0.3), "#3A4660")


def console(coins, hand_at):
    box((0, 0, 0.3), (0.34, 1.6, 0.6), "#3A3D45")                      # centre console
    box((0, 0.1, 0.61), (0.26, 0.3, 0.02), "#15171B")                  # the tray
    for x, y in ((-0.14, 0.1), (0.14, 0.1)):
        box((x, y, 0.64), (0.02, 0.32, 0.06), "#2C2F36")
    for y in (-0.06, 0.26):
        box((0, y, 0.64), (0.3, 0.02, 0.06), "#2C2F36")
    import random; random.seed(4)
    for i in range(coins):
        cyl((random.uniform(-0.09, 0.09), 0.1 + random.uniform(-0.11, 0.11), 0.63 + 0.012 * (i // 6)),
            0.028, 0.006, "#D8A93B" if i % 3 else "#B9BDC2", rot=(R(random.uniform(-14, 14)), 0, 0))
    cyl((0, -0.38, 0.72), 0.02, 0.24, "#222222"); ball((0, -0.38, 0.86), 0.07, "#222222")   # gear lever
    for x in (-0.48, 0.48):
        box((x, 0.2, 0.42), (0.5, 0.52, 0.16), "#5B5F69")              # seat cushions
    x, y, z = hand_at
    ball((x, y, z), 0.11, SKIN_R)
    box((x - 0.2, y + 0.06, z + 0.16), (0.42, 0.09, 0.09), SKIN_R, rot=(0, R(36), R(-14)))
    cyl((x + 0.02, y - 0.02, z - 0.08), 0.028, 0.006, "#D8A93B", rot=(R(70), 0, 0))


# 1  Dawn, hospital car park: the newborn goes in like a bomb
new(); carpark(D1, M1)
shot(1, (3.6, -2.4, 1.45), (0.6, 3.6, 1.0), 30, "#F3C9A8")

# 2  The first coin
new(); console(1, (-0.05, 0.12, 0.84))
box((0, -0.9, 0.8), (1.8, 0.3, 0.5), "#3A3D45")
shot(2, (0.0, 0.95, 1.5), (0, 0.02, 0.6), 36, "#D9B48C")

# 3  Rain at the school gate
new()
box((0, 6, -0.05), (40, 40, 0.1), "#5E636B")
box((0, 1.6, -0.02), (40, 2.2, 0.1), "#9A9C9E")                        # footpath
box((0, 12, 2.2), (16, 0.5, 4.4), "#B5654A")                           # school
for x in (-6, -4, -2, 2, 4, 6):
    box((x, 9.5, 0.7), (0.08, 0.08, 1.4), "#2B2F3A")
box((0, 9.5, 1.3), (12.5, 0.06, 0.06), "#2B2F3A")
car((-0.9, 4.6, 0), face=62)
box((-0.52, 3.55, 1.12), (0.5, 0.09, 0.09), SKIN_M, rot=(0, R(-30), R(60)))   # Mum's arm waving
person((1.25, 1.8, 0), face=200, scale=0.56, pack="#C8463A", arm_l=(50, 14, 0), arm_r=(-40, -10, 0), lean=8, **{k: v for k, v in G1.items()})
shot(3, (2.3, -1.9, 0.85), (0.2, 3.2, 0.95), 30, "#7F8FA3")

# 4  The beach road: board on the roof, dog out the window
new()
box((0, 6, -0.05), (60, 60, 0.1), "#E3CFA0")
box((0, 4.3, -0.03), (60, 3.6, 0.1), "#6B6C72")                        # road
box((0, 24, 0.02), (60, 22, 0.1), "#3F8FB5")                           # sea
for x, s in ((-6, 2.2), (5, 1.6), (9, 2.6)):
    ball((x, 9, 0.2), (s * 2, 2, s * 0.7), "#D8C08A")                  # dunes
car((0, 4.3, 0), face=28)
ball((0.2, 4.2, 1.47), (2.5, 0.5, 0.09), "#E8B13A")                    # surfboard
ball((0.35, 3.3, 1.16), (0.3, 0.3, 0.28), "#8A5A3A"); box((0.3, 3.1, 1.12), (0.12, 0.2, 0.1), "#6F4830")   # the dog
box((0.2, 3.34, 1.26), (0.1, 0.04, 0.16), "#6F4830", rot=(0, R(30), 0))
box((1.15, 3.2, 1.12), (0.46, 0.07, 0.07), SKIN_M, rot=(0, R(-20), R(70)))    # her arm in the wind
shot(4, (-3.4, -1.6, 1.0), (0.2, 4.0, 0.95), 30, "#BFE0EE")

# 5  L plates, through the windscreen: the kangaroo hop
new()
box((0, 0.2, 0.55), (1.72, 3.2, 0.6), WHITE)
box((0, -1.1, 0.87), (1.6, 1.3, 0.06), WHITE, rot=(R(-4), 0, 0))
box((0, 0.75, 1.52), (1.5, 1.6, 0.06), WHITE)
for x in (-0.76, 0.76):
    box((x, -0.22, 1.2), (0.07, 0.07, 0.76), WHITE, rot=(R(-32), 0, 0))
box((0, -0.3, 0.92), (1.5, 0.3, 0.16), "#2C2F36")
box((0.45, -1.72, 0.74), (0.3, 0.02, 0.3), "#F2D21B")                  # L plate
box((0.0, -1.74, 0.5), (0.5, 0.02, 0.13), "#E9E9E9")
for x in (-0.62, 0.62):
    box((x, -1.72, 0.66), (0.36, 0.04, 0.14), "#FFF3C4")
ring((-0.38, -0.12, 1.0), 0.17, 0.02, "#222222", rot=(R(70), 0, 0))
for x in (-0.38, 0.38):
    box((x, 0.62, 1.0), (0.46, 0.12, 0.7), "#4A4E57"); box((x, 0.66, 1.42), (0.24, 0.1, 0.18), "#4A4E57")
person((-0.38, 0.36, -0.34), face=0, legs=False, arm_l=(64, 4, 0), arm_r=(64, -4, 0), **G1)
person((0.38, 0.42, -0.42), face=0, legs=False, arm_l=(150, 14, 0), arm_r=(150, -6, 0), lean=10, **{**D1, "hair": "#3A3A3A"})
box((0, 6, 1.6), (16, 0.3, 4), "#C9B79A"); box((0, 3, -0.05), (30, 30, 0.1), "#8C8A84")
shot(5, (0.3, -3.1, 1.75), (0, 0.3, 1.12), 50, "#CFE3EE")

# 6  Dusk in the driveway: boxes on the roof, the hug
new(); driveway()
car((0.5, 4.8, 0), face=-62)
box((0.6, 4.8, 1.6), (1.0, 0.8, 0.42), "#B88A5A"); box((0.5, 4.7, 1.98), (0.6, 0.5, 0.34), "#A87A4A")
person((-1.35, 2.95, 0), face=180, arm_l=(70, 30, 0), arm_r=(70, -30, 0), pack="#3A4660", **G1)
person((-1.35, 2.5, 0), face=0, arm_l=(70, 30, 0), arm_r=(70, -30, 0), **M1)
person((0.95, 2.3, 0), face=150, arm_l=(60, 6, 0), arm_r=(60, -6, 0), **{**D1, "hair": "#8E8E8E"})
box((0.8, 2.6, 1.12), (0.5, 0.4, 0.36), "#B88A5A")
shot(6, (1.3, -2.1, 1.3), (-0.2, 3.3, 1.1), 30, "#E89A6A")

# 7  For sale. His hand stops over the full tray. A young couple walks up.
new(); console(40, (-0.16, 0.2, 0.9))
box((0, -0.95, 0.82), (1.8, 0.3, 0.5), "#3A3D45")                      # dash
box((0.42, -1.12, 1.28), (0.42, 0.02, 0.3), "#F4EFE3", rot=(R(28), 0, 0))   # FOR SALE sign
box((-0.42, -0.72, 1.02), (0.3, 0.04, 0.3), "#222222")                 # wheel, right-hand drive
person((-0.3, -4.2, 0.2), face=180, **D2)
person((0.3, -4.2, 0.2), face=180, belly=0.14, **M2)
box((0, -6, 0.15), (30, 12, 0.1), "#B4AFA6")
shot(7, (0.1, 1.15, 1.42), (0, -0.5, 0.82), 30, "#F0C98A")

# 8  Dawn, the same car park, the same frame: the coin pays for the next first trip home
new(); carpark(D2, M2, second=True)
shot(8, (3.6, -2.4, 1.45), (0.6, 3.6, 1.0), 30, "#F3C9A8")
