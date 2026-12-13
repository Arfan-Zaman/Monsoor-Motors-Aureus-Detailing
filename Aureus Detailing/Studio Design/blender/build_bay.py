"""Aureus Neon Bay v2: measured grey-clay model of the 530 Albany Hwy wash bay.

Run headless:
  Blender -b -P build_bay.py -- <existing|proposed> <out_dir> [samples] [shots] [engine]
    shots:  comma list of camera names, or "all" (default), or "none"
    engine: cycles (default) | workbench (fast preview for camera matching)
  Also writes aureus_bay_<mode>.blend and aureus_bay_<mode>.glb (for the 3D viewer).

Measurements come from a camera solve on the 18 Nov 2026 photos (see MEASUREMENTS.md):
the Lexus RX350 (1.845 m wide, 4.73 m long) and standard WA bricks (86 mm per course)
are the rulers; the awning beams give the vanishing point. Accuracy about +/-10 %.
World axes: X across the bay (side wall face = 0, posts at +5.4), Y back into the bay
(building front = 0), Z up. Metres.
"""
import math
import os
import sys
import bpy

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
MODE = argv[0] if argv else "proposed"
OUT = argv[1] if len(argv) > 1 else "/tmp"
SAMPLES = int(argv[2]) if len(argv) > 2 else 128
SHOTS = argv[3] if len(argv) > 3 else "all"
ENGINE = argv[4] if len(argv) > 4 else "cycles"

# ---------------- measured site (metres) ----------------
WALL_H = 3.45            # side wall to the eave/gutter
AWN_Z_WALL = 3.55        # awning underside at the wall
AWN_Z_POST = 3.7         # awning underside at the posts (slight skillion)
BAY_W = 5.4              # wall face to post centreline
AWN_Y0, AWN_Y1 = -0.4, 14.0
POSTS_Y = (1.5, 4.9, 8.3, 13.2)
SIDE_WALL_LEN = 15.5
GAR_X0, GAR_X1 = -3.5, -0.47     # roller-door opening (3.0 m)
GAR_H = 2.1
GAR_D = 6.7
BLD_X0 = -13.0
CAR = dict(cx=2.3, y_rear=2.15, L=4.73, W=1.845, H=1.68, wb=2.715, track=1.58)

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene


def mat(name, color, rough=0.8, emit=None, strength=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = strength
    m.diffuse_color = (*color, 1)
    return m


def brick_mat(name, base):
    """Clay with a procedural brick bump (230 x 76 brick, 10 mm joints) so walls read at scale."""
    m = mat(name, base)
    nt = m.node_tree
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    br = nt.nodes.new("ShaderNodeTexBrick")
    bump = nt.nodes.new("ShaderNodeBump")
    br.offset = 0.5
    br.inputs["Scale"].default_value = 1.0
    br.inputs["Mortar Size"].default_value = 0.010
    br.inputs["Brick Width"].default_value = 0.240
    br.inputs["Row Height"].default_value = 0.086
    br.inputs["Color1"].default_value = (1, 1, 1, 1)
    br.inputs["Color2"].default_value = (1, 1, 1, 1)
    br.inputs["Mortar"].default_value = (0, 0, 0, 1)
    bump.inputs["Strength"].default_value = 0.35
    bump.inputs["Distance"].default_value = 0.01
    # brick texture is 2D in X/Y of its vector: map world (along-wall, Z) into it
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    com = nt.nodes.new("ShaderNodeCombineXYZ")
    add = nt.nodes.new("ShaderNodeMath")
    add.operation = "ADD"
    nt.links.new(tc.outputs["Object"], sep.inputs[0])
    nt.links.new(sep.outputs["X"], add.inputs[0])
    nt.links.new(sep.outputs["Y"], add.inputs[1])
    nt.links.new(add.outputs[0], com.inputs["X"])
    nt.links.new(sep.outputs["Z"], com.inputs["Y"])
    nt.links.new(com.outputs[0], br.inputs["Vector"])
    nt.links.new(br.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], nt.nodes["Principled BSDF"].inputs["Normal"])
    return m


CLAY = mat("clay", (0.72, 0.72, 0.72))
BRICK = brick_mat("brick_clay", (0.74, 0.73, 0.71))
METAL = mat("steel_clay", (0.8, 0.8, 0.8), rough=0.45)
GROUND = mat("concrete_clay", (0.55, 0.55, 0.55), rough=0.9)
WET = mat("wet_concrete", (0.42, 0.42, 0.42), rough=0.12)
CLOTH = mat("shade_cloth", (0.33, 0.33, 0.33), rough=1.0)
GLASS = mat("glass", (0.25, 0.25, 0.27), rough=0.05)
CARPAINT = mat("car_clay", (0.78, 0.78, 0.78), rough=0.25)
TYRE = mat("tyre", (0.18, 0.18, 0.18), rough=0.9)
LIGHT_W = mat("hex_light", (1, 1, 1), emit=(1, 1, 1), strength=14)
LIGHT_L = mat("light_line", (1, 1, 1), emit=(1, 1, 1), strength=9)
LIGHT_P = mat("accent_line", (1, 1, 1), emit=(1, 1, 1), strength=6)
LOGO = mat("logo_panel", (0.9, 0.9, 0.9), emit=(1, 1, 1), strength=0.8)

COLL = {}


def coll(name):
    if name not in COLL:
        c = bpy.data.collections.new(name)
        scene.collection.children.link(c)
        COLL[name] = c
    return COLL[name]


def place(o, group):
    for c in o.users_collection:
        c.objects.unlink(o)
    coll(group).objects.link(o)
    return o


def box(name, x0, y0, z0, x1, y1, z1, m=CLAY, group="site"):
    bpy.ops.mesh.primitive_cube_add(size=1, location=((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))
    o = bpy.context.object
    o.name = name
    o.scale = (abs(x1 - x0), abs(y1 - y0), abs(z1 - z0))
    bpy.ops.object.transform_apply(scale=True)
    o.data.materials.append(m)
    return place(o, group)


def pipe(name, p0, p1, r, m=CLAY, group="site"):
    import mathutils
    a, b = mathutils.Vector(p0), mathutils.Vector(p1)
    d = b - a
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d.length, location=(a + b) / 2, vertices=20)
    o = bpy.context.object
    o.name = name
    o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    o.data.materials.append(m)
    return place(o, group)


# ---------------- ground ----------------
box("ground", -40, -30, -0.05, 40, 40, 0, GROUND, "ground")
box("bay_slab", 0, -6, -0.03, BAY_W + 0.6, AWN_Y1 + 1.5, 0.0, WET if MODE == "proposed" else GROUND, "ground")
for i, y in enumerate(range(-6, 15, 3)):          # slab joints every 3 m
    box(f"joint_{i}", 0, y - 0.006, 0, BAY_W + 0.6, y + 0.006, 0.002, TYRE, "ground")
box("garden_kerb", BAY_W + 0.9, -6, 0, BAY_W + 1.15, 1.0, 0.18, CLAY, "ground")

# ---------------- building ----------------
# front wall (y 0..0.25) with the garage opening, office to the left
box("front_wall_office", BLD_X0, 0, 0, GAR_X0 - 0.47, 0.25, WALL_H, BRICK, "building")
box("garage_pier_left", GAR_X0 - 0.47, 0, 0, GAR_X0, 0.25, WALL_H, BRICK, "building")
box("garage_lintel", GAR_X0, 0, GAR_H, GAR_X1, 0.25, WALL_H, BRICK, "building")
box("roller_box", GAR_X0, 0.25, GAR_H, GAR_X1, 0.6, GAR_H + 0.35, METAL, "building")
# side wall of the bay (its face is x = 0); it is also the garage's right wall
box("side_wall", GAR_X1, 0, 0, 0, SIDE_WALL_LEN, WALL_H, BRICK, "building")
box("garage_left_wall", GAR_X0 - 0.25, 0.25, 0, GAR_X0, GAR_D, WALL_H, BRICK, "building")
box("garage_back_wall", GAR_X0 - 0.25, GAR_D, 0, GAR_X1, GAR_D + 0.25, WALL_H, BRICK, "building")
box("garage_ceiling", GAR_X0 - 0.25, 0.25, 2.7, GAR_X1, GAR_D, 2.75, CLAY, "building")
box("garage_shelf", GAR_X0 + 0.2, GAR_D - 0.45, 1.75, GAR_X1 - 0.2, GAR_D - 0.05, 1.8, CLAY, "building")
box("garage_cabinet", GAR_X0 + 0.02, 0.6, 1.05, GAR_X0 + 0.32, 1.45, 1.75, CLAY, "building")
box("garage_inner_door", GAR_X1 - 0.02, 1.8, 0, GAR_X1, 2.65, 2.05, GLASS, "building")
box("bottle_rail", GAR_X0 + 0.02, 1.6, 1.25, GAR_X0 + 0.06, 3.6, 1.28, METAL, "building")
# the rest of the building block behind the office front
box("building_mass", BLD_X0, 0.25, 0, GAR_X0 - 0.25, SIDE_WALL_LEN, WALL_H, BRICK, "building")
box("building_mass_back", GAR_X0 - 0.25, GAR_D + 0.25, 0, GAR_X1, SIDE_WALL_LEN, WALL_H, BRICK, "building")
box("eave_front", BLD_X0 - 0.4, -0.5, WALL_H, GAR_X1 + 0.1, 0.25, WALL_H + 0.18, CLAY, "building")
box("gutter_side", -0.25, 0, WALL_H - 0.05, 0.12, SIDE_WALL_LEN, WALL_H + 0.12, CLAY, "building")
# hip roof as a simple prism
bpy.ops.mesh.primitive_cube_add(size=1, location=((BLD_X0 + 0) / 2, SIDE_WALL_LEN / 2, WALL_H + 0.7))
roof = bpy.context.object
roof.name = "roof"
roof.scale = (abs(BLD_X0) + 0.4, SIDE_WALL_LEN + 0.4, 1.2)
bpy.ops.object.transform_apply(scale=True)
for v in roof.data.vertices:                      # pull the top edge in to make a hip
    if v.co.z > 0:
        v.co.x *= 0.55
        v.co.y *= 0.7
roof.data.materials.append(CLAY)
place(roof, "building")
# office front details
box("office_window", -8.6, -0.02, 0.5, -6.4, 0.02, 2.3, GLASS, "building")
box("office_door", -5.8, -0.02, 0, -4.9, 0.02, 2.05, GLASS, "building")
box("meter_box", -4.6, -0.12, 1.2, -4.1, 0.0, 1.9, CLAY, "building")
box("ac_unit", -10.2, -0.35, 2.4, -9.4, 0.0, 3.0, CLAY, "building")
# side-wall services
for i, y in enumerate((0.35, 0.75, 6.2, 14.9)):
    pipe(f"downpipe_{i}", (0.07, y, 0), (0.07, y, WALL_H), 0.045, CLAY, "building")
box("switch_box", 0, 7.0, 1.7, 0.14, 7.35, 2.1, CLAY, "building")
for i, y in enumerate((3.6, 7.6, 11.6)):
    box(f"wall_bracket_{i}", 0, y - 0.05, 2.6, 0.25, y + 0.05, 3.3, METAL, "building")

# ---------------- awning ----------------
import mathutils
bpy.ops.mesh.primitive_cube_add(size=1)
aw = bpy.context.object
aw.name = "awning_roof"
for v in aw.data.vertices:                          # skillion: low at the wall, high at the posts
    x = 0 if v.co.x < 0 else BAY_W + 0.25
    y = AWN_Y0 if v.co.y < 0 else AWN_Y1
    z0 = AWN_Z_WALL + (AWN_Z_POST - AWN_Z_WALL) * (x / (BAY_W + 0.25))
    v.co = mathutils.Vector((x, y, z0 + (0.08 if v.co.z > 0 else 0)))
aw.data.materials.append(METAL)
place(aw, "awning")


def awn_z(x):
    return AWN_Z_WALL + (AWN_Z_POST - AWN_Z_WALL) * (x / (BAY_W + 0.25))


for i, y in enumerate(POSTS_Y):
    box(f"post_{i}", BAY_W - 0.045, y - 0.045, 0, BAY_W + 0.045, y + 0.045, awn_z(BAY_W), METAL, "awning")
    box(f"cross_beam_{i}", 0, y - 0.05, awn_z(BAY_W) - 0.2, BAY_W + 0.1, y + 0.05, awn_z(BAY_W) - 0.02, METAL, "awning")
box("edge_beam", BAY_W - 0.06, AWN_Y0, awn_z(BAY_W) - 0.2, BAY_W + 0.06, AWN_Y1, awn_z(BAY_W) - 0.02, METAL, "awning")
box("mid_purlin", 2.65, AWN_Y0, awn_z(2.7) - 0.15, 2.75, AWN_Y1, awn_z(2.7), METAL, "awning")
for i, y in enumerate((3.2, 6.6, 10.6)):
    box(f"fluoro_{i}", 1.6, y - 0.06, awn_z(2) - 0.12, 3.4, y + 0.06, awn_z(2) - 0.05, CLAY, "awning")
# separate steel goalpost frames to the right of the awning
for i, y in enumerate((3.0, 7.5)):
    box(f"frame_post_a{i}", BAY_W + 1.4, y - 0.04, 0, BAY_W + 1.48, y + 0.04, 3.9, METAL, "site")
    box(f"frame_post_b{i}", BAY_W + 2.6, y - 0.04, 0, BAY_W + 2.68, y + 0.04, 3.9, METAL, "site")
    box(f"frame_top{i}", BAY_W + 1.4, y - 0.05, 3.82, BAY_W + 2.68, y + 0.05, 3.92, METAL, "site")
pipe("pvc_pipe_long", (BAY_W + 0.45, 2.0, 0.12), (BAY_W + 0.55, 13.5, 0.12), 0.08, CLAY, "site")

# ---------------- surroundings ----------------
box("back_fence", -0.47, SIDE_WALL_LEN, 0, BAY_W + 3, SIDE_WALL_LEN + 0.25, 1.0, BRICK, "surroundings")
box("neighbour_house", -2, SIDE_WALL_LEN + 7, 0, 16, SIDE_WALL_LEN + 14, 3.0, CLAY, "surroundings")
for i, (x, y, r, z) in enumerate(((-4, 26, 4, 6), (3, 24, 3.2, 5), (12, 22, 3.5, 5.5))):
    bpy.ops.mesh.primitive_ico_sphere_add(radius=r, location=(x, y, z), subdivisions=3)
    o = bpy.context.object
    o.name = f"tree_{i}"
    o.data.materials.append(CLAY)
    place(o, "surroundings")
    pipe(f"trunk_{i}", (x, y, 0), (x, y, z - r + 0.5), 0.25, CLAY, "surroundings")
for i, y in enumerate((3.0, 8.0)):                  # neighbour's parked cars, right side
    box(f"parked_car_{i}", BAY_W + 3.4, y - 2.3, 0.3, BAY_W + 5.2, y + 2.3, 1.45, CLAY, "surroundings")

# ---------------- car: 2nd-gen Lexus RX size SUV, nose into the bay ----------------
def prism(name, prof, x0, x1, m, y_off, group="car", bevel=0.08):
    import bmesh
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    left = [bm.verts.new((x0, y, z)) for y, z in prof]
    right = [bm.verts.new((x1, y, z)) for y, z in prof]
    bm.faces.new(left[::-1])
    bm.faces.new(right)
    n = len(prof)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((left[i], left[j], right[j], right[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    scene.collection.objects.link(o)
    o.location = (0, y_off, 0)
    o.data.materials.append(m)
    bev = o.modifiers.new("bevel", "BEVEL")
    bev.width, bev.segments, bev.limit_method = bevel, 4, "ANGLE"
    return place(o, group)


def build_car(c):
    """2nd-gen Lexus RX proportions: raked tailgate, long bonnet, narrower glasshouse."""
    L, W, H = c["L"], c["W"], c["H"]
    y0, cx = c["y_rear"], c["cx"]
    # lower body (y from the rear bumper, z up), full width
    body = [(0.0, 0.40), (0.0, 0.98), (0.10, 1.04), (L - 1.25, 1.06), (L - 0.35, 0.92),
            (L, 0.80), (L, 0.45), (L - 0.12, 0.30), (0.10, 0.30)]
    prism("car_body", body, cx - W / 2, cx + W / 2, CARPAINT, y0, bevel=0.1)
    # glasshouse: raked tailgate, flat roof, steep windscreen ending at the bonnet line
    cabin = [(0.12, 1.02), (0.42, H - 0.04), (0.62, H), (2.75, H), (3.55, 1.06), (0.12, 1.02)][:-1]
    prism("car_cabin", cabin, cx - W / 2 + 0.13, cx + W / 2 - 0.13, GLASS, y0, bevel=0.06)
    roof = [(0.5, H - 0.06), (0.62, H + 0.01), (2.7, H + 0.01), (2.85, H - 0.06)]
    prism("car_roof", roof, cx - W / 2 + 0.16, cx + W / 2 - 0.16, CARPAINT, y0, bevel=0.03)
    for sx in (-1, 1):  # roof rails
        box("roof_rail", cx + sx * (W / 2 - 0.2) - 0.03, y0 + 0.7, H, cx + sx * (W / 2 - 0.2) + 0.03, y0 + 2.6, H + 0.05, METAL, "car")
    rear_axle = y0 + 0.95
    for sx in (-1, 1):
        for ay in (rear_axle, rear_axle + c["wb"]):
            bpy.ops.mesh.primitive_cylinder_add(radius=0.365, depth=0.24, vertices=40,
                                                location=(cx + sx * (c["track"] / 2 + 0.02), ay, 0.365),
                                                rotation=(0, math.radians(90), 0))
            w = bpy.context.object
            w.name = "wheel"
            w.data.materials.append(TYRE)
            place(w, "car")
        box("mirror", cx + sx * (W / 2 + 0.08) - 0.07, y0 + 3.45, 1.05, cx + sx * (W / 2 + 0.08) + 0.07, y0 + 3.65, 1.2, CARPAINT, "car")


build_car(CAR)

# ---------------- proposed fit-out ----------------
if MODE == "proposed":
    G = "fitout"
    top = awn_z(BAY_W) - 0.22
    # shade-cloth drops: 1.83 m wide, hung from a pine rail on the post line and across the back
    y = 0.0
    i = 0
    while y < AWN_Y1 - 0.2:
        y1 = min(y + 1.83, AWN_Y1)
        box(f"drop_right_{i}", BAY_W + 0.08, y + 0.01, 0.12, BAY_W + 0.1, y1 - 0.01, top, CLOTH, G)
        y, i = y1, i + 1
    x, i = 0.0, 0
    while x < BAY_W - 0.05:
        x1 = min(x + 1.83, BAY_W + 0.1)
        box(f"drop_back_{i}", x + 0.01, AWN_Y1 - 0.12, 0.12, x1 - 0.01, AWN_Y1 - 0.1, top, CLOTH, G)
        x, i = x1, i + 1
    box("pine_rail_right", BAY_W + 0.06, 0, top, BAY_W + 0.13, AWN_Y1, top + 0.07, CLAY, G)
    box("pine_rail_back", 0, AWN_Y1 - 0.14, top, BAY_W + 0.13, AWN_Y1 - 0.07, top + 0.07, CLAY, G)
    # 15-cell hexagon grid, about 2.4 x 4.0 m, centred over the car
    R = 0.42
    cyc = CAR["y_rear"] + CAR["L"] / 2
    hz = awn_z(CAR["cx"]) - 0.45
    for row in range(5):
        for col in range(3):
            cx = CAR["cx"] - 1.0 + col * R * 1.732 + (R * 0.866 if row % 2 else 0)
            cy = cyc - 1.9 + row * R * 1.5 * 1.05
            for k in range(6):
                a0, a1 = math.radians(60 * k + 30), math.radians(60 * k + 90)
                p0 = (cx + R * math.cos(a0), cy + R * math.sin(a0), hz)
                p1 = (cx + R * math.cos(a1), cy + R * math.sin(a1), hz)
                bpy.ops.mesh.primitive_cube_add(size=1, location=((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, hz))
                o = bpy.context.object
                o.name = "hex_tube"
                o.scale = (math.dist(p0[:2], p1[:2]), 0.045, 0.03)
                o.rotation_euler = (0, 0, math.atan2(p1[1] - p0[1], p1[0] - p0[0]))
                o.data.materials.append(LIGHT_W)
                place(o, G)
    # aqua lines on the painted wall every 1.4 m, one pink diagonal near the logo end
    for i, y in enumerate([1.4 * k for k in range(1, 10)]):
        box(f"aqua_line_{i}", 0.0, y - 0.012, 0.35, 0.025, y + 0.012, 2.85, LIGHT_L, G)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0.015, 13.0, 1.7))
    o = bpy.context.object
    o.name = "pink_line"
    o.scale = (0.025, 0.025, 1.9)
    o.rotation_euler = (math.radians(32), 0, 0)
    o.data.materials.append(LIGHT_P)
    place(o, G)
    # backlit logo panel on a pine frame in front of the back drops, facing the open front
    box("logo_frame", CAR["cx"] - 0.7, AWN_Y1 - 0.45, 1.7, CAR["cx"] + 0.7, AWN_Y1 - 0.3, 2.45, CLAY, G)
    box("logo_panel", CAR["cx"] - 0.6, AWN_Y1 - 0.48, 1.78, CAR["cx"] + 0.6, AWN_Y1 - 0.45, 2.37, LOGO, G)
    box("garage_shelf_strip", GAR_X0 + 0.2, GAR_D - 0.45, 1.72, GAR_X1 - 0.2, GAR_D - 0.4, 1.74, LIGHT_L, G)

# ---------------- light and render ----------------
world = bpy.data.worlds.new("world")
scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.75, 0.8, 0.88, 1)
bg.inputs["Strength"].default_value = 0.9 if MODE == "existing" else 0.3
bpy.ops.object.light_add(type="SUN")
sun = bpy.context.object
sun.data.energy = 4.0 if MODE == "existing" else 2.0
sun.data.angle = math.radians(1.0)
# low sun from the back right (matches the long shadows in the photos)
sun.rotation_euler = (math.radians(76), 0, math.radians(140))

if ENGINE == "workbench":
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.display.shading.light = "STUDIO"
    scene.display.shading.color_type = "MATERIAL"
    scene.display.shading.show_cavity = True
else:
    scene.render.engine = "CYCLES"
    scene.cycles.samples = SAMPLES
    scene.cycles.use_denoising = True
    try:
        prefs = bpy.context.preferences.addons["cycles"].preferences
        prefs.compute_device_type = "METAL"
        prefs.get_devices()
        for d in prefs.devices:
            d.use = True
        scene.cycles.device = "GPU"
    except Exception as e:
        print("GPU not available:", e)
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Base Contrast"


def add_cam(name, loc, rot_deg=None, target=None, lens=24.0, sensor=36.0, w=1920, h=1080):
    bpy.ops.object.camera_add(location=loc)
    cam = bpy.context.object
    cam.name = name
    cam.data.lens = lens
    cam.data.sensor_width = sensor
    cam.data.sensor_fit = "HORIZONTAL"
    if rot_deg:
        cam.rotation_euler = tuple(math.radians(a) for a in rot_deg)
    else:
        d = mathutils.Vector(target) - mathutils.Vector(loc)
        cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    cam["res"] = (w, h)
    place(cam, "cameras")
    return cam


cyc = CAR["y_rear"] + CAR["L"] / 2
CAMS = [
    # camera matched to photo "8.33.54 PM" (rear of the Lexus): phone ~26 mm equiv, 4:3
    add_cam("match_rear_photo", (1.5, -3.4, 1.35), rot_deg=(83.9, 0, -1.6), lens=26, sensor=34.6, w=2040, h=1530),
    add_cam("01_wide", (2.8, -7.5, 1.6), target=(2.0, 6.5, 1.7), lens=20),
    add_cam("02_low_three_quarter", (BAY_W - 0.9, CAR["y_rear"] - 2.6, 0.5), target=(CAR["cx"] - 0.4, cyc + 1.0, 1.3), lens=16),
    add_cam("03_logo_axis", (CAR["cx"], -2.2, 1.5), target=(CAR["cx"], AWN_Y1, 1.8), lens=22),
    add_cam("04_vertical", (CAR["cx"] + 1.7, CAR["y_rear"] - 3.0, 1.25), target=(CAR["cx"] - 0.3, cyc + 1.5, 1.5), lens=18, w=1080, h=1920),
]

os.makedirs(OUT, exist_ok=True)
wanted = [c.name for c in CAMS] if SHOTS == "all" else ([] if SHOTS == "none" else SHOTS.split(","))
for cam in CAMS:
    if cam.name not in wanted:
        continue
    scene.camera = cam
    scene.render.resolution_x, scene.render.resolution_y = cam["res"]
    scene.render.resolution_percentage = 100
    scene.render.filepath = os.path.join(OUT, f"{MODE}_{cam.name}.png")
    bpy.ops.render.render(write_still=True)

scene.camera = CAMS[1]
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, f"aureus_bay_{MODE}.blend"))
try:
    bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, f"aureus_bay_{MODE}.glb"), export_format="GLB",
                              use_selection=False, export_apply=True, export_cameras=False, export_lights=False)
except Exception as e:
    print("GLB export failed:", e)
print("DONE", MODE)
