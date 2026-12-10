"""Car Smarts Stories S01 "The Bargain": Blender blockout of the eight shots.

Run:  blender -b --python-exit-code 1 -P "Education Series/S01 The Bargain/blockout.py"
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


# 1  The jar: his hand drops tonight's tips in. Dad's label on the glass.
new()
box((0, 0.4, 0.72), (1.6, 0.8, 0.06), "#8A5A3A")
box((0, 0.4, 0.35), (1.5, 0.7, 0.7), "#6F4830")
box((0, 1.0, 1.5), (4, 0.1, 3), "#3B4A63")
box((0.55, 0.94, 1.6), (0.9, 0.05, 1.1), "#101826")                 # rainy window
cyl((-0.1, 0.35, 0.93), 0.13, 0.34, "#CFE3E6")                      # jar
cyl((-0.1, 0.35, 0.9), 0.118, 0.26, "#D8A93B")                      # full of coins
box((-0.1, 0.215, 0.93), (0.16, 0.01, 0.09), "#F4EFE3")             # label: Rafi's first car
box((0.1, 0.22, 1.42), (0.09, 0.1, 0.5), "#2E5FA8", rot=(0, R(38), 0))   # wet sleeve
ball((-0.07, 0.3, 1.24), 0.13, SKIN_R)                              # hand over the jar
cyl((-0.09, 0.33, 1.13), 0.03, 0.008, "#D8A93B")                    # a falling coin
ball((0.42, 0.5, 0.86), (0.3, 0.34, 0.24), "#D9482B")               # wet helmet
cyl((-0.62, 0.72, 0.95), 0.03, 0.42, "#222222")
ball((-0.62, 0.66, 1.2), (0.2, 0.2, 0.14), "#F2D27A")               # lamp
shot(1, (-0.3, -1.1, 1.12), (-0.02, 0.4, 1.0), 40, "#1D2433")

# 2  The listing: phone glow on his face, lying in bed
new()
box((0, 0, 0.25), (1.5, 2.2, 0.5), "#3A4660")
box((0, 0.8, 0.56), (0.9, 0.5, 0.14), "#E9E6DE")
box((0, -0.35, 0.56), (1.3, 1.5, 0.16), "#526A8E")
ball((0, 0.78, 0.72), (0.25, 0.29, 0.25), SKIN_R)
ball((0, 0.86, 0.71), (0.27, 0.24, 0.26), "#15110F")
box((0, 0.74, 0.86), (0.035, 0.06, 0.05), SKIN_R)
for sx in (-1, 1):
    box((sx * 0.2, 0.42, 0.78), (0.09, 0.1, 0.36), SKIN_R, rot=(R(10), R(sx * -18), 0))
box((0, 0.45, 1.02), (0.3, 0.02, 0.16), "#111111", rot=(R(78), 0, 0))
box((0, 0.452, 1.018), (0.27, 0.01, 0.14), "#DDF0FF", rot=(R(78), 0, 0))
box((0, 1.25, 0.9), (3, 0.1, 1.8), "#232B3D")
shot(2, (0.0, 0.15, 2.5), (0, 0.62, 0.75), 50, "#141926")

# 3  The driveway: the car shines, so does Dave. Rafi over the shoulder, right of frame.
new()
driveway()
car((0.3, 4.6, 0), face=-62)
person((-1.2, 3.1, 0), face=-14, shirt="#C8463A", pants="#B9A98A", skin=SKIN_D, hair="#B8B2A8",
       arm_l=(10, 78, 0), arm_r=(10, -78, 0), belly=0.12, scale=1.04)
person((1.42, 1.15, 0), face=168, shirt="#2E5FA8", scale=0.98)
shot(3, (1.5, -1.9, 1.25), (-0.2, 3.4, 1.1), 30, "#F0C98A")

# 4  The tells, seen through the open driver's door: sunk seat, shiny wheel, bare pedal
new()
box((0, 0, 0), (4, 4, 0.05), "#2B2B2E")
box((0.1, 0.25, 0.3), (0.52, 0.5, 0.14), "#6C6F78", rot=(R(-9), 0, 0))          # sagging cushion
box((0.1, 0.55, 0.72), (0.52, 0.14, 0.78), "#6C6F78", rot=(R(-16), 0, 0))
box((0.1, 0.66, 1.18), (0.26, 0.1, 0.2), "#6C6F78")
box((0.1, -0.85, 0.8), (1.4, 0.3, 0.34), "#3A3D45")                             # dash
ring((0.1, -0.48, 0.84), 0.19, 0.024, "#D9D2C2", rot=(R(66), 0, 0))             # worn-shiny wheel
cyl((0.1, -0.6, 0.79), 0.03, 0.3, "#2A2A2A", rot=(R(66), 0, 0))
box((0.1, -0.7, 0.22), (0.12, 0.03, 0.09), "#C9CDD2", rot=(R(-28), 0, 0))       # bare metal brake pedal
box((0.1, -0.8, 0.3), (0.03, 0.03, 0.3), "#222222", rot=(R(-20), 0, 0))
box((-0.5, 0, 0.75), (0.06, 2.4, 1.5), "#F2F2F0")                               # far side of the car
box((0.1, 0.1, 1.5), (1.3, 2.2, 0.06), "#F2F2F0")                               # roof
person((0.1, 0.33, -0.62), face=0, shirt="#2E5FA8", legs=False, arm_l=(62, 6, 0), arm_r=(62, -6, 0), lean=-10)
box((0.1, -0.08, 0.36), (0.3, 0.46, 0.14), "#2B2F3A")                           # his thighs
box((0.1, -0.42, 0.24), (0.26, 0.14, 0.42), "#2B2F3A", rot=(R(28), 0, 0))       # shins to the pedals
shot(4, (2.3, -0.55, 0.95), (0.1, -0.12, 0.72), 30, "#C99A62")

# 5  Mum on video call, stirring a pot, not looking up: "Logbook."
new()
for x, z, sx, sz in ((0, 2.02, 0.9, 0.08), (0, 0.38, 0.9, 0.08), (-0.43, 1.2, 0.06, 1.7), (0.43, 1.2, 0.06, 1.7)):
    box((x, 0, z), (sx, 0.06, sz), "#111111")                                   # phone frame
box((0, 0.75, 1.2), (0.9, 0.02, 1.7), "#EAD9B8")                                # her kitchen wall
box((0, 0.4, 0.62), (0.9, 0.5, 0.5), "#C7B08A")                                 # bench
cyl((-0.14, 0.3, 0.97), 0.13, 0.18, "#8A8F96")                                  # the pot
cyl((-0.12, 0.3, 1.2), 0.012, 0.36, "#8A5A3A", rot=(0, R(14), 0))               # spoon
person((0.12, 0.42, -0.2), face=58, shirt="#8E3B6B", skin=SKIN_M, hair="#2A1D18", legs=False,
       arm_l=(0, 10, 0), arm_r=(58, 16, 0), scale=0.95)
box((0.34, -0.1, 0.42), (0.1, 0.12, 0.5), SKIN_R, rot=(0, R(-14), 0))           # Rafi's hand
box((0.47, -0.12, 0.78), (0.07, 0.1, 0.3), SKIN_R, rot=(0, R(30), 0))
box((0, 3, 1.5), (16, 0.3, 4), "#C9B79A")
shot(5, (-0.1, -2.3, 1.22), (0, 0, 1.2), 55, "#F0C98A")

# 6  The logbook: last service 212,400 km. The dash says 68,000. Dave starts to sweat.
new()
box((0, 0, 0.62), (1.9, 0.5, 0.5), "#3A3D45")                                   # dash
box((-0.28, -0.22, 0.78), (0.52, 0.06, 0.22), "#15171B")                        # cluster
box((-0.28, -0.255, 0.75), (0.3, 0.01, 0.08), "#9FE0B0")                        # odometer: 68,000
box((-0.16, -0.62, 0.36), (0.3, 0.42, 0.02), "#F4EFE3", rot=(R(-38), 0, R(-5)))  # logbook
box((0.16, -0.62, 0.36), (0.3, 0.42, 0.02), "#F4EFE3", rot=(R(-38), 0, R(5)))
cyl((0.16, -0.62, 0.39), 0.085, 0.008, "#B5231B", rot=(R(-38), 0, 0))           # service stamp
box((0.0, -0.86, 0.3), (0.06, 0.26, 0.05), SKIN_R, rot=(R(-30), 0, R(-18)))     # Rafi's finger
box((0, 0.32, 1.25), (1.9, 0.04, 0.8), "#9CC4D8", rot=(R(-30), 0, 0))           # windscreen
person((0.62, 0.05, -0.42), face=20, shirt="#C8463A", skin=SKIN_D, hair="#B8B2A8", legs=False,
       arm_l=(30, 10, 0), arm_r=(150, -10, 0), belly=0.12, scale=0.9)           # Dave, hand to his collar
shot(6, (-0.05, -1.75, 0.95), (0.0, -0.3, 0.72), 34, "#D9A86C")

# 7  He walks, hugging the jar. Dave, far behind: "I can do nine thousand!"
new()
box((0, 10, -0.05), (60, 60, 0.1), "#7C8A5E")
box((0, 10, -0.03), (5, 60, 0.1), "#55565C")
box((-3.4, 10, -0.02), (1.6, 60, 0.12), "#BDB8AE")
for i in range(6):
    box((-5.2, 3 + i * 5, 0.5), (0.1, 4.4, 1.0), "#D8D2C4")
    ball((6, 4 + i * 6, 2.4), (2.4, 2.4, 3), "#58703F")
box((-8, 22, 1.6), (6, 5, 3.2), "#C9B79A")
car((-6.4, 17.5, 0), face=-90)
person((-4.6, 14.5, 0), face=10, shirt="#C8463A", pants="#B9A98A", skin=SKIN_D, hair="#B8B2A8",
       arm_l=(0, 30, 0), arm_r=(160, -10, 0), belly=0.12)
person((-3.45, 3.0, 0), face=0, shirt="#2E5FA8", arm_l=(58, -24, 0), arm_r=(58, 24, 0))
cyl((-3.45, 2.72, 1.2), 0.12, 0.3, "#CFE3E6")                                   # the jar, hugged
cyl((-3.45, 2.72, 1.17), 0.108, 0.22, "#D8A93B")
bike((-2.75, 3.0, 0), face=90)
shot(7, (-3.75, -1.3, 1.0), (-3.3, 3.2, 1.15), 32, "#F2B880")

# 8  The honest car, through the windscreen: Mum hangs Dad's tag on the mirror. "Slowly."
new()
box((0, 0.2, 0.55), (1.72, 3.2, 0.6), "#5E7C99")                                # body
box((0, -1.1, 0.87), (1.6, 1.3, 0.06), "#5E7C99", rot=(R(-4), 0, 0))            # bonnet
box((0, 0.75, 1.52), (1.5, 1.6, 0.06), "#5E7C99")                               # roof
for x in (-0.76, 0.76):
    box((x, -0.22, 1.2), (0.07, 0.07, 0.76), "#5E7C99", rot=(R(-32), 0, 0))     # pillars
box((0, -0.3, 0.92), (1.5, 0.3, 0.16), "#2C2F36")                               # dash top
box((0.15, -0.36, 1.02), (0.3, 0.22, 0.05), "#F4EFE3", rot=(0, 0, R(12)))       # the fat logbook
box((0, -0.12, 1.44), (0.26, 0.03, 0.08), "#1A1A1A")                            # mirror
box((0.02, -0.14, 1.3), (0.07, 0.01, 0.12), "#E8B13A")                          # Dad's tag
box((0.02, -0.14, 1.39), (0.008, 0.008, 0.08), "#222222")
ring((-0.38, -0.12, 1.0), 0.17, 0.02, "#222222", rot=(R(70), 0, 0))             # wheel, right-hand drive
for x in (-0.38, 0.38):
    box((x, 0.62, 1.0), (0.46, 0.12, 0.7), "#4A4E57")
    box((x, 0.66, 1.42), (0.24, 0.1, 0.18), "#4A4E57")
person((-0.38, 0.42, -0.42), face=0, shirt="#2E5FA8", legs=False, arm_l=(64, 4, 0), arm_r=(64, -4, 0))
person((0.38, 0.42, -0.42), face=-14, shirt="#8E3B6B", skin=SKIN_M, hair="#2A1D18", legs=False,
       arm_l=(118, -22, 0), arm_r=(10, -8, 0), scale=0.94)
box((0, 6, 1.6), (16, 0.3, 4), "#D5C6AA")
box((0, 3, -0.05), (30, 30, 0.1), "#8C8A84")
shot(8, (0.1, -2.9, 1.42), (0, 0.2, 1.14), 42, "#BFD8E8")
