# -*- coding: utf-8 -*-
import bpy
import bmesh
import math
import random
from mathutils import Vector, Matrix

random.seed(42)

# ==============================================================================
# 0. 安全清空场景（不重置 UI 上下文，兼容 Blender 3.6 / 4.x / 5.0+）
# ==============================================================================
scene = bpy.context.scene
for obj in list(bpy.data.objects):
    bpy.data.objects.remove(obj, do_unlink=True)
for col in list(bpy.data.collections):
    bpy.data.collections.remove(col)
for mesh in list(bpy.data.meshes):
    bpy.data.meshes.remove(mesh)
for mat in list(bpy.data.materials):
    bpy.data.materials.remove(mat)
for light in list(bpy.data.lights):
    bpy.data.lights.remove(light)
for cam in list(bpy.data.cameras):
    bpy.data.cameras.remove(cam)

def make_col(name):
    c = bpy.data.collections.new(name)
    scene.collection.children.link(c)
    return c

# 分层集合（支持一键剖切屋顶，以及“日常下午茶 / 全体教授会议”双模式切换）
col_site    = make_col("01_Exterior_Site_Trees")
col_roof    = make_col("02_Roof_Skylight_Leaves_Toggle")  # 隐藏此集合即可俯瞰完整平面
col_shell   = make_col("03_Building_Shell_And_Pantry")
col_library = make_col("04_Bookshelves_Stairs_Birdcage")
col_office  = make_col("05_Executive_Desk_Tea_Mode")
col_meeting = make_col("06_Plenary_Conference_Toggle")    # 隐藏此集合即切回“日常下午茶模式”
col_cam_lgt = make_col("07_Lights_and_Cameras")

# ==============================================================================
# 1. 语义色块材质库（低反光、暖木质基调，便于 AI 识别材质与光影）
# ==============================================================================
def create_mat(name, color, roughness=0.90, metallic=0.0, emit_strength=0.0, alpha=1.0):
    mat = bpy.data.materials.new(name=name)
    if hasattr(mat, "use_nodes"):
        mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = color
        bsdf.inputs["Roughness"].default_value = roughness
        if "Metallic" in bsdf.inputs:
            bsdf.inputs["Metallic"].default_value = metallic
        if "Alpha" in bsdf.inputs and alpha < 1.0:
            bsdf.inputs["Alpha"].default_value = alpha
            if hasattr(mat, "blend_method"):
                mat.blend_method = 'BLEND'
        if emit_strength > 0.0:
            if "Emission Color" in bsdf.inputs:
                bsdf.inputs["Emission Color"].default_value = color
            elif "Emission" in bsdf.inputs:
                bsdf.inputs["Emission"].default_value = color
            if "Emission Strength" in bsdf.inputs:
                bsdf.inputs["Emission Strength"].default_value = emit_strength
    return mat

mat_ground   = create_mat("M_GardenGround",     (0.14, 0.16, 0.13, 1.0), 0.96)
mat_path     = create_mat("M_CobblePath",       (0.24, 0.21, 0.20, 1.0), 0.94)
mat_foliage  = create_mat("M_SurroundingTrees", (0.06, 0.13, 0.07, 1.0), 0.98)
mat_trunk    = create_mat("M_TreeTrunk",        (0.14, 0.09, 0.06, 1.0), 0.96)
mat_ext_wall = create_mat("M_GarageExterior",   (0.32, 0.30, 0.27, 1.0), 0.95) # 简陋车库素墙
mat_roof     = create_mat("M_PlainRoof",        (0.18, 0.17, 0.17, 1.0), 0.92) # 低调平庸屋面
mat_wood_flr = create_mat("M_AgedWoodFloor",    (0.17, 0.09, 0.04, 1.0), 0.45) # 油润老木地板
mat_shelf    = create_mat("M_OldWoodShelf",     (0.13, 0.065, 0.03, 1.0), 0.80)# 老木书架与错层
mat_stair    = create_mat("M_BirdcageTimber",   (0.19, 0.10, 0.045, 1.0), 0.78)# 曲折木楼梯与立柱
mat_books_a  = create_mat("M_BooksWarm",        (0.36, 0.14, 0.08, 1.0), 0.88) # 精装典籍（红褐/皮面）
mat_books_b  = create_mat("M_BooksAged",        (0.28, 0.24, 0.14, 1.0), 0.90) # 古籍拓印（羊皮/墨绿）
mat_gold     = create_mat("M_PaintingGold",     (0.62, 0.48, 0.20, 1.0), 0.48, 0.35) # 油画金框
mat_canvas   = create_mat("M_OilCanvas",        (0.18, 0.15, 0.12, 1.0), 0.85) # 油画画芯
mat_desk     = create_mat("M_VenetianDesk",     (0.22, 0.08, 0.04, 1.0), 0.45) # 十九世纪威尼斯古董桌
mat_leather  = create_mat("M_AgedLeatherChair", (0.14, 0.05, 0.03, 1.0), 0.68) # 古董皮椅
mat_rug      = create_mat("M_OfficeCarpet",     (0.35, 0.13, 0.10, 1.0), 0.96) # 办公区地毯
mat_china    = create_mat("M_BoneChinaTea",     (0.92, 0.90, 0.86, 1.0), 0.30) # 骨瓷茶具与白信封
mat_oak_tbl  = create_mat("M_PlenaryOakTable",  (0.20, 0.11, 0.05, 1.0), 0.55) # 教授全体会议橡木长桌
mat_holo     = create_mat("M_HoloProjection",   (0.38, 0.78, 1.00, 1.0), 0.20, 0.0, emit_strength=1.2, alpha=0.35)
mat_skylight = create_mat("M_FrostedSkylight",  (0.98, 0.92, 0.78, 1.0), 0.40, 0.0, emit_strength=0.65, alpha=0.55)
mat_leaves   = create_mat("M_AutumnLeaves",     (0.52, 0.24, 0.07, 1.0), 0.94) # 去年积落秋叶

# ==============================================================================
# 2. 底层 bmesh 通用建模工具
# ==============================================================================
def finish_bm(name, bm, col, mat=None):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    col.objects.link(obj)
    if mat:
        obj.data.materials.append(mat)
    return obj

def add_box(bm, cx, cy, cz, sx, sy, sz, rot_z=0.0):
    if sx <= 1e-4 or sy <= 1e-4 or sz <= 1e-4:
        return
    m = Matrix.Translation((cx, cy, cz)) @ Matrix.Rotation(rot_z, 4, 'Z') @ Matrix.Diagonal((sx, sy, sz, 1.0))
    bmesh.ops.create_cube(bm, size=1.0, matrix=m)

def add_cyl(bm, cx, cy, cz, r1, r2, depth, segs=16, rot=(0.0, 0.0, 0.0)):
    rot_m = Matrix.Rotation(rot[2], 4, 'Z') @ Matrix.Rotation(rot[1], 4, 'Y') @ Matrix.Rotation(rot[0], 4, 'X')
    m = Matrix.Translation((cx, cy, cz)) @ rot_m
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs, radius1=r1, radius2=r2, depth=depth, matrix=m)

def add_beam(bm, p0, p1, thick_y, thick_z):
    """在空间两点 p0 -> p1 之间生成一根斜向方木梁/扶手"""
    v0, v1 = Vector(p0), Vector(p1)
    d = v1 - v0
    length = d.length
    if length < 1e-4:
        return
    rot_m = d.to_track_quat('X', 'Z').to_matrix().to_4x4()
    m = Matrix.Translation((v0 + v1) * 0.5) @ rot_m @ Matrix.Diagonal((length, thick_y, thick_z, 1.0))
    bmesh.ops.create_cube(bm, size=1.0, matrix=m)

def add_wall_x(bm, x0, x1, y, thick, z0, z1, openings=None):
    openings = sorted(openings or [], key=lambda o: o[0])
    cur = x0
    for ox0, ox1, oz0, oz1 in openings:
        if ox0 > cur:
            add_box(bm, (cur + ox0) / 2.0, y, (z0 + z1) / 2.0, ox0 - cur, thick, z1 - z0)
        if oz0 > z0:
            add_box(bm, (ox0 + ox1) / 2.0, y, (z0 + oz0) / 2.0, ox1 - ox0, thick, oz0 - z0)
        if oz1 < z1:
            add_box(bm, (ox0 + ox1) / 2.0, y, (oz1 + z1) / 2.0, ox1 - ox0, thick, z1 - oz1)
        cur = ox1
    if x1 > cur:
        add_box(bm, (cur + x1) / 2.0, y, (z0 + z1) / 2.0, x1 - cur, thick, z1 - z0)

def add_wall_y(bm, x, y0, y1, thick, z0, z1, openings=None):
    openings = sorted(openings or [], key=lambda o: o[0])
    cur = y0
    for oy0, oy1, oz0, oz1 in openings:
        if oy0 > cur:
            add_box(bm, x, (cur + oy0) / 2.0, (z0 + z1) / 2.0, thick, oy0 - cur, z1 - z0)
        if oz0 > z0:
            add_box(bm, x, (oy0 + oy1) / 2.0, (z0 + oz0) / 2.0, thick, oy1 - oy0, oz0 - z0)
        if oz1 < z1:
            add_box(bm, x, (oy0 + oy1) / 2.0, (oz1 + z1) / 2.0, thick, oy1 - oy0, z1 - oz1)
        cur = oy1
    if y1 > cur:
        add_box(bm, x, (cur + y1) / 2.0, (z0 + z1) / 2.0, thick, y1 - cur, z1 - z0)

def add_stairs(bm, x0, y0, z0, x1, y1, z1, width, steps, rail_left=True, rail_right=True):
    """生成带两侧斜梁与木扶手的曲折木楼梯"""
    dx, dy, dz = x1 - x0, y1 - y0, z1 - z0
    horiz = math.hypot(dx, dy)
    if horiz < 1e-4:
        return
    ang = math.atan2(dy, dx)
    px, py = -dy / horiz, dx / horiz
    tread_d = horiz / steps + 0.03

    for k in range(steps):
        t = (k + 0.5) / steps
        cx = x0 + dx * t
        cy = y0 + dy * t
        sz = z0 + dz * ((k + 1) / steps)
        add_box(bm, cx, cy, sz - 0.035, tread_d, width, 0.07, rot_z=ang)
        # 扶手立柱（每两阶立一根，形成鸟笼栅格感）
        if k % 2 == 0 or k == steps - 1:
            for side, enabled in ((-1, rail_right), (1, rail_left)):
                if enabled:
                    rx = cx + side * px * (width * 0.46)
                    ry = cy + side * py * (width * 0.46)
                    add_box(bm, rx, ry, sz + 0.48, 0.055, 0.055, 0.96, rot_z=ang)

    # 两侧斜向梯梁与顶部木扶手
    for side, enabled in ((-1, rail_right), (1, rail_left)):
        ox = side * px * (width * 0.46)
        oy = side * py * (width * 0.46)
        add_beam(bm, (x0 + ox, y0 + oy, z0 - 0.08), (x1 + ox, y1 + oy, z1 - 0.08), 0.08, 0.22)
        if enabled:
            add_beam(bm, (x0 + ox, y0 + oy, z0 + 0.96), (x1 + ox, y1 + oy, z1 + 0.96), 0.07, 0.07)

def add_railing(bm, p0, p1, z_base, height=0.98, post_step=0.45):
    """在平台边缘生成木质竖向栏杆（强化鸟笼木格视觉）"""
    v0, v1 = Vector((p0[0], p0[1], 0.0)), Vector((p1[0], p1[1], 0.0))
    length = (v1 - v0).length
    if length < 0.1:
        return
    add_beam(bm, (p0[0], p0[1], z_base + height), (p1[0], p1[1], z_base + height), 0.08, 0.07)
    add_beam(bm, (p0[0], p0[1], z_base + 0.12), (p1[0], p1[1], z_base + 0.12), 0.06, 0.06)
    count = max(2, int(length / post_step) + 1)
    for i in range(count):
        t = i / (count - 1)
        bx = p0[0] + (p1[0] - p0[0]) * t
        by = p0[1] + (p1[1] - p0[1]) * t
        sz_w = 0.08 if (i == 0 or i == count - 1) else 0.04
        add_box(bm, bx, by, z_base + height * 0.5, sz_w, sz_w, height)

# 全局基准尺度：建筑主体 20m(X) × 15m(Y)，一层地坪 Z=0.3，檐口 Z=8.8
FLOOR_Z = 0.30
EAVE_Z  = 8.80

# ==============================================================================
# 3. 区域 P1 & 外围环境：林间空地、小径、密布树丛与红杉
# ==============================================================================
bm = bmesh.new()
add_box(bm, 0.0, 0.0, -0.25, 110.0, 110.0, 0.5)
finish_bm("Site_Forest_Ground", bm, col_site, mat_ground)

bm = bmesh.new()
add_box(bm, 0.0, -18.5, 0.02, 2.8, 18.0, 0.05)  # 南向林间入口小径
finish_bm("Entrance_Cobble_Path", bm, col_site, mat_path)

# 环绕建筑的密集树丛与高大红杉（凸显“掩映在树丛中不起眼的二层小楼”）
bm_trunk = bmesh.new()
bm_leaf  = bmesh.new()
tree_specs = [
    (-13.5, -9.5, 16.0, 3.6), (-15.0, -2.5, 22.0, 4.4), (-14.2, 5.5, 19.0, 4.0),
    (-11.0, 11.5, 24.0, 4.8), (-3.5, 12.8, 21.0, 4.5),  (4.5, 12.2, 23.0, 4.6),
    (12.5, 10.5, 18.0, 4.0),  (14.5, 3.0, 22.0, 4.5),   (14.0, -5.5, 17.0, 3.8),
    (12.8, -10.5, 15.0, 3.4), (-6.8, -12.0, 11.0, 2.8), (7.2, -11.8, 12.0, 3.0),
]
for tx, ty, th, tr in tree_specs:
    add_cyl(bm_trunk, tx, ty, th * 0.25, 0.42, 0.22, th * 0.5, segs=10)
    # 三层叠锥树冠
    add_cyl(bm_leaf, tx, ty, th * 0.48, tr, tr * 0.35, th * 0.34, segs=12)
    add_cyl(bm_leaf, tx, ty, th * 0.72, tr * 0.78, tr * 0.20, th * 0.30, segs=12)
    add_cyl(bm_leaf, tx, ty, th * 0.90, tr * 0.48, 0.05, th * 0.22, segs=12)

# 紧贴墙脚的灌木丛（P1 外围树丛）
bush_coords = [
    (-8.0, -8.8), (-5.2, -8.5), (-3.2, -9.8), (3.2, -9.8), (5.5, -8.5), (8.2, -8.8),
    (-11.2, -5.0), (-11.4, 0.5), (-11.2, 5.8), (11.2, -5.2), (11.4, 1.0), (11.2, 6.0),
    (-6.5, 8.8), (0.0, 9.0), (6.5, 8.8),
]
for bx, by in bush_coords:
    add_cyl(bm_leaf, bx, by, 1.05, 1.55, 1.15, 2.1, segs=10)

finish_bm("Surrounding_Tree_Trunks", bm_trunk, col_site, mat_trunk)
finish_bm("Surrounding_Redwoods_And_Shrubs", bm_leaf, col_site, mat_foliage)

# ==============================================================================
# 4. 区域 P1 & P6：简陋车库外观主壳、南向窄入口门厅、茶水与机密档案室
# ==============================================================================
bm_ext = bmesh.new()
# 建筑混凝土地基台座
add_box(bm_ext, 0.0, 0.0, FLOOR_Z * 0.5, 20.3, 15.3, FLOOR_Z)
add_box(bm_ext, 0.0, -8.8, FLOOR_Z * 0.5, 4.2, 2.8, FLOOR_Z)

# 四周承重外墙（厚 0.45m，X = ±9.775, Y = ±7.275，外部故意极简无繁复立面）
# 南墙：留出通往门厅的大门洞口（X = -1.1 ~ +1.1）
add_wall_x(bm_ext, -10.0, 10.0, -7.275, 0.45, FLOOR_Z, EAVE_Z, openings=[(-1.1, 1.1, FLOOR_Z, 3.05)])
# 北墙：纯素面高墙（顶部留两条细长透气假百叶窗槽，维持简陋车库观感）
add_wall_x(bm_ext, -10.0, 10.0,  7.275, 0.45, FLOOR_Z, EAVE_Z)
# 西墙与东墙
add_wall_y(bm_ext, -9.775, -7.05, 7.05, 0.45, FLOOR_Z, EAVE_Z)
add_wall_y(bm_ext,  9.775, -7.05, 7.05, 0.45, FLOOR_Z, EAVE_Z)

# P1 南向简陋小门厅（像车库边门，宽 3.8m × 进深 2.6m，高 3.9m）
add_wall_y(bm_ext, -1.8, -10.1, -7.5, 0.35, FLOOR_Z, 3.9)
add_wall_y(bm_ext,  1.8, -10.1, -7.5, 0.35, FLOOR_Z, 3.9)
add_wall_x(bm_ext, -1.975, 1.975, -9.95, 0.35, FLOOR_Z, 3.9, openings=[(-0.85, 0.85, FLOOR_Z, 2.75)])
add_box(bm_ext, 0.0, -8.8, 4.05, 4.4, 3.0, 0.30) # 门厅简陋平顶雨棚
# 门前台阶
add_box(bm_ext, 0.0, -10.45, 0.08, 2.4, 0.75, 0.16)

# 东侧附建一间低矮车库式侧棚（契合纵剖面图左/右侧极简车库轮廓）
add_wall_x(bm_ext, -13.6, -10.0, -6.5, 0.35, 0.0, 3.8, openings=[(-13.0, -10.6, 0.0, 2.8)])
add_wall_x(bm_ext, -13.6, -10.0, -1.5, 0.35, 0.0, 3.8)
add_wall_y(bm_ext, -13.45, -6.5, -1.5, 0.35, 0.0, 3.8)
add_box(bm_ext, -11.8, -4.0, 3.95, 4.0, 5.4, 0.30) # 侧棚顶板
# 模拟卷帘车库门条纹块（强化伪装感）
add_box(bm_ext, -11.8, -6.45, 1.4, 2.35, 0.12, 2.75)

finish_bm("Plain_Garage_Building_Shell", bm_ext, col_shell, mat_ext_wall)

# 一层油润老木地板 + 入口暗门扇
bm = bmesh.new()
add_box(bm, 0.0, 0.0, FLOOR_Z + 0.02, 19.1, 14.1, 0.04)
add_box(bm, 0.0, -8.8, FLOOR_Z + 0.02, 3.3, 2.6, 0.04)
# 南门略微虚掩的木门扇
add_box(bm, -0.45, -9.55, FLOOR_Z + 1.22, 1.55, 0.08, 2.42, rot_z=math.radians(32))
finish_bm("Interior_Aged_Wood_Floor", bm, col_shell, mat_wood_flr)

# P6 东南角茶水与机密档案室（X = +6.0 ~ +9.55, Y = -7.05 ~ -3.5, 顶板 Z = 3.30）
bm = bmesh.new()
add_wall_y(bm, 6.0, -7.05, -3.5, 0.28, FLOOR_Z, 3.30, openings=[(-5.85, -4.75, FLOOR_Z, 2.55)])
add_wall_x(bm, 6.0,  9.55, -3.5, 0.28, FLOOR_Z, 3.30)
# 顶板（同时充当东翼首层错层平台 E1！）
add_box(bm, 7.775, -5.275, 3.22, 3.70, 3.70, 0.18)
# 室内茶水操作台与档案架占位
add_box(bm, 8.95, -5.3, FLOOR_Z + 0.45, 0.75, 3.1, 0.90)
add_box(bm, 7.75, -6.6, FLOOR_Z + 1.25, 2.2, 0.45, 2.50)
finish_bm("Tea_Pantry_And_Secret_Archive", bm, col_shell, mat_shelf)

# ==============================================================================
# 5. 屋顶、巨型磨砂玻璃天窗与积落秋叶（02_Roof_Skylight_Leaves_Toggle，可一键隐藏）
# ==============================================================================
bm_roof = bmesh.new()
# 四坡低矮屋面围合中央 11m × 7m 矩形天窗洞口（纯 bmesh 四棱台围板，绝无穿插）
Z_OUT, Z_IN, R_THK = EAVE_Z, 10.15, 0.32
OUT_PTS = [(-10.35, -7.85), (10.35, -7.85), (10.35, 7.85), (-10.35, 7.85)]
IN_PTS  = [(-5.50,  -3.50), (5.50,  -3.50), (5.50,  3.50), (-5.50,  3.50)]

for idx in range(4):
    nxt = (idx + 1) % 4
    ox0, oy0 = OUT_PTS[idx]
    ox1, oy1 = OUT_PTS[nxt]
    ix0, iy0 = IN_PTS[idx]
    ix1, iy1 = IN_PTS[nxt]
    v = [
        bm_roof.verts.new((ox0, oy0, Z_OUT)),
        bm_roof.verts.new((ox1, oy1, Z_OUT)),
        bm_roof.verts.new((ix1, iy1, Z_IN)),
        bm_roof.verts.new((ix0, iy0, Z_IN)),
        bm_roof.verts.new((ox0, oy0, Z_OUT + R_THK)),
        bm_roof.verts.new((ox1, oy1, Z_OUT + R_THK)),
        bm_roof.verts.new((ix1, iy1, Z_IN + R_THK)),
        bm_roof.verts.new((ix0, iy0, Z_IN + R_THK)),
    ]
    for f in [(0,3,2,1), (4,5,6,7), (0,1,5,4), (2,3,7,6), (1,2,6,5), (3,0,4,7)]:
        bm_roof.faces.new([v[k] for k in f])

# 天窗木质井字窗棂（6 × 4 网格）
for sx in (-5.5, -3.66, -1.83, 0.0, 1.83, 3.66, 5.5):
    add_box(bm_roof, sx, 0.0, Z_IN + 0.16, 0.14, 7.1, 0.28)
for sy in (-3.5, -1.75, 0.0, 1.75, 3.5):
    add_box(bm_roof, 0.0, sy, Z_IN + 0.16, 11.1, 0.14, 0.28)
finish_bm("Pitched_Roof_With_Skylight_Frame", bm_roof, col_roof, mat_roof)

# 磨砂玻璃天窗玻璃面
bm = bmesh.new()
add_box(bm, 0.0, 0.0, Z_IN + 0.14, 10.95, 6.95, 0.05)
finish_bm("Frosted_Glass_Skylight_Pane", bm, col_roof, mat_skylight)

# 天窗表面常年未清扫的积落秋叶（95 片不规则枯叶，可投影出斑驳叶影）
bm_lv = bmesh.new()
for _ in range(95):
    lx = random.uniform(-5.2, 5.2)
    ly = random.uniform(-3.2, 3.2)
    # 边缘角落积叶更密集
    if random.random() < 0.45:
        lx = random.choice((-1, 1)) * random.uniform(2.8, 5.2)
    lsx = random.uniform(0.18, 0.42)
    lsy = random.uniform(0.12, 0.30)
    add_box(bm_lv, lx, ly, Z_IN + 0.19, lsx, lsy, 0.015, rot_z=random.uniform(0, math.pi))
finish_bm("Skylight_Fallen_Autumn_Leaves", bm_lv, col_roof, mat_leaves)

# ==============================================================================
# 6. 区域 P2：四壁 8.5 米通高顶天立地书架、成套古籍与对称油画展壁
# ==============================================================================
bm_shelf = bmesh.new()
bm_bk_a  = bmesh.new()
bm_bk_b  = bmesh.new()

def build_bookshelf_run(axis, fixed_coord, start_c, end_c, inward_dir, z_bot, z_top, skip_niches=None):
    """
    沿墙面生成顶天立地书架（含竖隔板、层板与成排精装书体块）
    axis='X': 书架沿 X 延展，背靠 Y=fixed_coord；inward_dir=+1 表示朝 +Y 伸出
    axis='Y': 书架沿 Y 延展，背靠 X=fixed_coord；inward_dir=+1 表示朝 +X 伸出
    skip_niches: [(c0, c1, nz0, nz1), ...] 油画展壁留空区
    """
    skip_niches = skip_niches or []
    depth = 0.58
    bay_w = 1.25
    n_bays = max(1, int(round((end_c - start_c) / bay_w)))
    step_c = (end_c - start_c) / n_bays
    n_tiers = int((z_top - z_bot) / 0.44)

    for b in range(n_bays + 1):
        pos = start_c + b * step_c
        # 竖隔板（避开油画凹壁内部）
        inside_niche = any(n0 + 0.05 < pos < n1 - 0.05 for n0, n1, _, _ in skip_niches)
        if not inside_niche:
            if axis == 'X':
                add_box(bm_shelf, pos, fixed_coord + inward_dir * depth * 0.5, (z_bot + z_top) * 0.5, 0.06, depth, z_top - z_bot)
            else:
                add_box(bm_shelf, fixed_coord + inward_dir * depth * 0.5, pos, (z_bot + z_top) * 0.5, depth, 0.06, z_top - z_bot)

    for b in range(n_bays):
        c0 = start_c + b * step_c
        c1 = c0 + step_c
        cmid = (c0 + c1) * 0.5
        for t in range(n_tiers + 1):
            tz = z_bot + t * 0.44
            in_n = any((c0 < n1 - 0.05 and c1 > n0 + 0.05 and nz0 < tz < nz1) for n0, n1, nz0, nz1 in skip_niches)
            if in_n:
                continue
            # 水平层板
            if axis == 'X':
                add_box(bm_shelf, cmid, fixed_coord + inward_dir * depth * 0.5, tz, step_c, depth, 0.045)
            else:
                add_box(bm_shelf, fixed_coord + inward_dir * depth * 0.5, cmid, tz, depth, step_c, 0.045)
            # 书籍成排体块（留最顶层不放书）
            if t < n_tiers:
                bh = random.uniform(0.24, 0.34)
                bd = random.uniform(0.28, 0.38)
                target_bm = bm_bk_a if ((b + t) % 2 == 0) else bm_bk_b
                if axis == 'X':
                    add_box(target_bm, cmid, fixed_coord + inward_dir * (0.12 + bd * 0.5), tz + 0.025 + bh * 0.5, step_c - 0.10, bd, bh)
                else:
                    add_box(target_bm, fixed_coord + inward_dir * (0.12 + bd * 0.5), cmid, tz + 0.025 + bh * 0.5, bd, step_c - 0.10, bh)

# 北墙整面书架（正中留 3.6m 宽主油画展壁）
build_bookshelf_run('X',  7.05, -8.90, 8.90, -1, FLOOR_Z, 8.55, skip_niches=[(-1.8, 1.8, 1.6, 5.2)])
# 西墙整面书架（中段留油画展壁）
build_bookshelf_run('Y', -9.55, -6.95, 6.95,  1, FLOOR_Z, 8.55, skip_niches=[(-1.4, 1.4, 1.4, 4.6)])
# 东墙书架（北段 Y = -3.35 ~ +6.95 通高，南段在茶水间上方 Z = 3.35 ~ 8.55 延展）
build_bookshelf_run('Y',  9.55, -3.35, 6.95, -1, FLOOR_Z, 8.55, skip_niches=[(0.4, 3.0, 1.4, 4.6)])
build_bookshelf_run('Y',  9.55, -6.95, -3.50, -1, 3.35,   8.55)
# 南墙东西两段书架（避开南入口门洞与东南茶水间）
build_bookshelf_run('X', -7.05, -8.90, -1.60, 1, FLOOR_Z, 8.55)
build_bookshelf_run('X', -7.05,  1.60,  5.85, 1, FLOOR_Z, 8.55)
build_bookshelf_run('X', -7.05,  6.05,  8.90, 1, 3.35,    8.55) # 茶水间上层南书架
build_bookshelf_run('X', -7.05, -1.60,  1.60, 1, 3.30,    8.55) # 入口门洞上方跨门书架

finish_bm("Floor_To_Ceiling_Bookshelves", bm_shelf, col_library, mat_shelf)
finish_bm("Books_Volumes_WarmLeather", bm_bk_a, col_library, mat_books_a)
finish_bm("Books_Volumes_AncientScrolls", bm_bk_b, col_library, mat_books_b)

# 嵌入书架凹壁的油画展壁（北/西/东三处主油画）
bm_g = bmesh.new()
bm_c = bmesh.new()
paintings = [
    # (cx, cy, cz, sx, sy, sz)
    ( 0.0,   6.82, 3.35, 2.75, 0.16, 2.65), # 北墙中轴巨幅古油画
    (-9.32,  0.0,  2.95, 0.16, 2.15, 2.35), # 西墙展壁油画
    ( 9.32,  1.70, 2.95, 0.16, 2.05, 2.35), # 东墙展壁油画
]
for px, py, pz, sx, sy, sz in paintings:
    add_box(bm_g, px, py, pz, sx, sy, sz)
    if sx > sy:
        add_box(bm_c, px, py - 0.04, pz, sx - 0.28, sy + 0.02, sz - 0.28)
    else:
        off = 0.04 if px < 0 else -0.04
        add_box(bm_c, px + off, py, pz, sx + 0.02, sy - 0.28, sz - 0.28)
finish_bm("Oil_Painting_Gilded_Frames", bm_g, col_library, mat_gold)
finish_bm("Oil_Painting_Canvases", bm_c, col_library, mat_canvas)

# ==============================================================================
# 7. 区域 P5：“鸟笼式”曲折木楼梯、高低错层平台与竖向木结构柱网
# ==============================================================================
bm_st = bmesh.new()

# --- 西翼错层与曲折楼梯 ---
# 楼梯 W1：从南侧地坪(Z=0.3)贴西书架爬升至平台 W1(Z=2.5)
add_stairs(bm_st, -8.30, -5.6, FLOOR_Z, -8.30, -2.2, 2.50, width=1.10, steps=11, rail_left=False, rail_right=True)
# 平台 W1（Z=2.50，避开西墙油画视野同时方便登高）
add_box(bm_st, -7.80, -1.0, 2.42, 2.30, 2.45, 0.16)
add_railing(bm_st, (-6.68, -2.20), (-6.68, 0.20), 2.50)

# 楼梯 W2：折向内侧爬升至西北主平台 W2(Z=4.60)
add_stairs(bm_st, -7.25, 0.20, 2.50, -7.25, 3.60, 4.60, width=1.05, steps=11, rail_left=True, rail_right=True)
# 平台 W2（Z=4.60，衔接北向环廊）
add_box(bm_st, -7.80, 5.05, 4.52, 2.30, 2.90, 0.16)
add_railing(bm_st, (-6.68, 3.60), (-6.68, 5.15), 4.60)

# 楼梯 W3：从平台 W2(Z=4.60)贴书架折返向南爬升至西高层栈道 W3(Z=6.00)
add_stairs(bm_st, -8.35, 3.60, 4.60, -8.35, 1.40, 6.00, width=0.95, steps=7, rail_left=True, rail_right=False)
# 西高层栈道 W3（Z=6.00，串联南侧上层悬挑木桥）
add_box(bm_st, -8.25, -2.50, 5.92, 1.40, 7.90, 0.16)
add_railing(bm_st, (-7.58, 1.40), (-7.58, -5.35), 6.00)

# --- 北翼悬挑木环廊（Z=4.60，俯瞰威尼斯古董桌与天井）---
add_box(bm_st, 0.0, 5.80, 4.52, 13.30, 1.35, 0.16)
add_railing(bm_st, (-6.65, 5.15), (4.20, 5.15), 4.60)
# 东北过渡小梯：从北环廊(Z=4.60)升至东高层平台 E2(Z=5.80)
add_stairs(bm_st, 4.20, 5.80, 4.60, 6.65, 5.80, 5.80, width=1.20, steps=6, rail_left=False, rail_right=True)

# --- 东翼错层与曲折楼梯 ---
# 楼梯 E1：从东侧地坪(Z=0.3)向南爬升至茶水间顶平台 E1(Z=3.30)
add_stairs(bm_st, 7.15, 0.60, FLOOR_Z, 7.15, -3.50, 3.30, width=1.10, steps=14, rail_left=True, rail_right=True)
# 茶水间顶平台 E1（Z=3.30）周边栏杆
add_railing(bm_st, (6.05, -7.00), (6.05, -3.55), 3.30)
add_railing(bm_st, (6.05, -3.55), (6.60, -3.55), 3.30)

# 楼梯 E2：从平台 E1(Z=3.30)贴东书架向北爬升至东北高层平台 E2(Z=5.80)
add_stairs(bm_st, 8.35, -3.50, 3.30, 8.35, 1.20, 5.80, width=1.05, steps=12, rail_left=True, rail_right=False)
# 东北高层平台 E2（Z=5.80）
add_box(bm_st, 7.80, 3.82, 5.72, 2.30, 5.30, 0.16)
add_railing(bm_st, (6.68, 1.20), (6.68, 5.18), 5.80)
add_railing(bm_st, (6.68, 1.20), (7.80, 1.20), 5.80)

# --- 南翼高层悬挑栈道（Z=6.00，横跨南入口上方，强化“鸟笼”闭环感）---
add_box(bm_st, -0.80, -5.90, 5.92, 13.50, 1.15, 0.16)
add_railing(bm_st, (-7.55, -5.35), (5.92, -5.35), 6.00)
add_railing(bm_st, (5.92, -5.35), (5.92, -6.45), 6.00)

# --- 鸟笼式竖向通高木立柱与顶部圈梁（支撑错层并分割空间光影）---
birdcage_posts = [
    (-6.68, -5.35), (-6.68, -2.20), (-6.68, 0.20), (-6.68, 3.60), (-6.68, 5.15),
    (-2.20,  5.15), ( 2.20,  5.15), ( 6.68, 5.15), ( 6.68, 1.20), ( 6.05, -3.55),
    ( 5.92, -5.35), (-2.20, -5.35), ( 2.20, -5.35),
]
for px, py in birdcage_posts:
    add_box(bm_st, px, py, (FLOOR_Z + EAVE_Z) * 0.5, 0.16, 0.16, EAVE_Z - FLOOR_Z)
# 天井四周顶圈横梁（衔接天窗边界，形成精致木格吊顶）
add_box(bm_st, 0.0,  5.15, EAVE_Z - 0.25, 13.5, 0.22, 0.35)
add_box(bm_st, 0.0, -5.35, EAVE_Z - 0.25, 13.5, 0.22, 0.35)
add_box(bm_st, -6.68, -0.10, EAVE_Z - 0.25, 0.22, 10.7, 0.35)
add_box(bm_st,  6.68, -0.10, EAVE_Z - 0.25, 0.22, 10.7, 0.35)

finish_bm("Birdcage_Stairs_Platforms_And_Posts", bm_st, col_library, mat_stair)

# ==============================================================================
# 8. 区域 P3：威尼斯古董办公桌、主客扶手椅、地毯与下午茶具（日常模式核心）
# ==============================================================================
bm = bmesh.new()
add_box(bm, 0.0, 2.65, FLOOR_Z + 0.03, 5.2, 4.4, 0.03)
finish_bm("Executive_Area_Carpet", bm, col_office, mat_rug)

# 十九世纪威尼斯工匠手雕宽大古董办公桌（Y = +3.10，正沐浴天窗午后暖光）
bm = bmesh.new()
add_box(bm, 0.0, 3.10, FLOOR_Z + 0.78, 2.85, 1.35, 0.12)      # 厚实雕花桌面
add_box(bm, -1.05, 3.10, FLOOR_Z + 0.37, 0.65, 1.15, 0.72)    # 左抽屉柜座
add_box(bm,  1.05, 3.10, FLOOR_Z + 0.37, 0.65, 1.15, 0.72)    # 右抽屉柜座
add_box(bm,  0.0,  2.55, FLOOR_Z + 0.42, 1.50, 0.10, 0.62)    # 前挡板
finish_bm("Venetian_Antique_Executive_Desk", bm, col_office, mat_desk)

# 昂热主位高背皮椅 + 两张访客扶手椅（路明非 / 恺撒下午茶座）
bm = bmesh.new()
# 校长主椅（北侧朝南）
add_box(bm, 0.0, 4.18, FLOOR_Z + 0.25, 0.76, 0.72, 0.50)
add_box(bm, 0.0, 4.50, FLOOR_Z + 0.78, 0.76, 0.14, 1.25)
add_box(bm, -0.36, 4.18, FLOOR_Z + 0.55, 0.10, 0.70, 0.22)
add_box(bm,  0.36, 4.18, FLOOR_Z + 0.55, 0.10, 0.70, 0.22)
# 两位访客扶手椅（略带微倾角度，自然对话感）
for gx, ang in ((-0.92, math.radians(-16)), (0.92, math.radians(16))):
    add_box(bm, gx, 1.72, FLOOR_Z + 0.24, 0.72, 0.70, 0.48, rot_z=ang)
    bx = gx - math.sin(ang) * 0.30
    by = 1.72 - math.cos(ang) * 0.30
    add_box(bm, bx, by, FLOOR_Z + 0.62, 0.72, 0.14, 0.85, rot_z=ang)
finish_bm("Principal_And_Guest_Armchairs", bm, col_office, mat_leather)

# 桌面英伦下午茶具（大吉岭红茶骨瓷壶、双杯、松饼碟与白色成绩单信封）
bm = bmesh.new()
DZ = FLOOR_Z + 0.84
add_cyl(bm,  0.55, 3.05, DZ + 0.11, 0.10, 0.06, 0.20, segs=12) # 骨瓷茶壶
add_cyl(bm,  0.22, 2.85, DZ + 0.05, 0.05, 0.04, 0.08, segs=10) # 客用茶杯
add_cyl(bm,  0.30, 3.35, DZ + 0.05, 0.05, 0.04, 0.08, segs=10) # 主用茶杯
add_cyl(bm, -0.20, 2.95, DZ + 0.02, 0.13, 0.11, 0.03, segs=12) # 玫瑰露松饼瓷碟
add_box(bm, -0.58, 2.82, DZ + 0.015, 0.34, 0.24, 0.02, rot_z=math.radians(12)) # 白色信封/档案夹
finish_bm("Afternoon_Tea_And_White_Envelope", bm, col_office, mat_china)

# ==============================================================================
# 9. 区域 P4：教授全体会议橡木长桌与半空投影（06_Plenary_Conference_Toggle，可一键开关）
# ==============================================================================
bm = bmesh.new()
add_box(bm, 0.0, -2.30, FLOOR_Z + 0.76, 1.90, 4.40, 0.10)  # 大型橡木会议桌
for ly in (-3.80, -2.30, -0.80):
    add_box(bm, 0.0, ly, FLOOR_Z + 0.36, 1.10, 0.32, 0.70)
finish_bm("Plenary_Oak_Conference_Table", bm, col_meeting, mat_oak_tbl)

bm = bmesh.new()
# 东西两侧各 5 把终身教授硬木椅 + 南北端各 1 把主位椅
for sx in (-1, 1):
    for k in range(5):
        cy = -3.90 + k * 0.80
        cx = sx * 1.28
        add_box(bm, cx, cy, FLOOR_Z + 0.24, 0.52, 0.52, 0.46)
        add_box(bm, cx + sx * 0.23, cy, FLOOR_Z + 0.68, 0.09, 0.52, 0.96)
for sy in (-1, 1):
    cy = -2.30 + sy * 2.58
    add_box(bm, 0.0, cy, FLOOR_Z + 0.24, 0.58, 0.54, 0.46)
    add_box(bm, 0.0, cy + sy * 0.24, FLOOR_Z + 0.72, 0.58, 0.10, 1.05)
finish_bm("Plenary_Professor_Chairs", bm, col_meeting, mat_leather)

# 会议桌上方半空全息投影占位（如“中庭之蛇”应力分析黑白照片双屏）
bm = bmesh.new()
add_box(bm, -0.75, -2.30, FLOOR_Z + 2.45, 0.04, 1.55, 1.05, rot_z=math.radians(15))
add_box(bm,  0.75, -2.30, FLOOR_Z + 2.45, 0.04, 1.55, 1.05, rot_z=math.radians(-15))
finish_bm("Hologram_Projection_Placeholder", bm, col_meeting, mat_holo)

# ==============================================================================
# 10. 灯光系统（午后暖阳透过落叶天窗）与 5 组预设电影机位
# ==============================================================================
def add_light(name, ltype, loc, energy, color=(1, 1, 1), rot=(0, 0, 0), size=2.0):
    ld = bpy.data.lights.new(name, type=ltype)
    ld.energy = energy
    ld.color = color
    if ltype == 'AREA':
        ld.size = size
    obj = bpy.data.objects.new(name, ld)
    obj.location = loc
    obj.rotation_euler = rot
    col_cam_lgt.objects.link(obj)
    return obj

# 室外午后暖阳（斜射穿过落叶天窗，在木地板与书架上投下树叶斑驳光影）
add_light("LGT_Afternoon_Sun", 'SUN', (18.0, -18.0, 32.0), 4.2, (1.0, 0.88, 0.68),
          (math.radians(48), math.radians(-18), math.radians(32)))
# 天窗下方柔光面灯（模拟磨砂玻璃漫射暖光）
add_light("LGT_Skylight_SoftWarm", 'AREA', (0.0, 0.2, 9.5), 2600, (1.0, 0.86, 0.64),
          (0.0, 0.0, 0.0), size=8.5)
# 办公桌与四壁书架暖色台灯补光
add_light("LGT_Desk_WarmFill", 'POINT', (0.0, 2.8, 3.2), 320, (1.0, 0.78, 0.45))
add_light("LGT_Birdcage_WestFill", 'POINT', (-6.0, -1.0, 4.8), 240, (1.0, 0.76, 0.44))
add_light("LGT_Birdcage_EastFill", 'POINT', ( 6.0,  1.5, 4.8), 240, (1.0, 0.76, 0.44))

# 世界环境光
world = scene.world or bpy.data.worlds.new("PrincipalOfficeWorld")
scene.world = world
if hasattr(world, "use_nodes"):
    world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
if bg:
    bg.inputs[0].default_value = (0.30, 0.34, 0.40, 1.0)
    bg.inputs[1].default_value = 0.70

def add_tracked_cam(name, loc, target_loc, lens=24.0):
    tgt = bpy.data.objects.new(name + "_Target", None)
    tgt.location = target_loc
    col_cam_lgt.objects.link(tgt)
    cd = bpy.data.cameras.new(name)
    cd.lens = lens
    cd.clip_end = 400.0
    co = bpy.data.objects.new(name, cd)
    co.location = loc
    col_cam_lgt.objects.link(co)
    tr = co.constraints.new(type='TRACK_TO')
    tr.target = tgt
    tr.track_axis = 'TRACK_NEGATIVE_Z'
    tr.up_axis = 'UP_Y'
    return co

cam1 = add_tracked_cam("CAM_01_Exterior_Garage",  (-8.5, -24.5, 2.2),  (-1.0, -4.0, 4.2), 28.0)
cam2 = add_tracked_cam("CAM_02_Entry_Reveal",     ( 0.0,  -6.3, 1.7),  ( 0.0,  3.5, 4.8), 19.0)
cam3 = add_tracked_cam("CAM_03_Tea_Time_Desk",    (-1.4,   0.7, 1.75), ( 0.2,  3.4, 1.55), 34.0)
cam4 = add_tracked_cam("CAM_04_Birdcage_Upper",   (-7.4,   4.9, 6.1),  ( 1.5, -0.8, 2.2), 22.0)
cam5 = add_tracked_cam("CAM_05_Cutaway_Overview", (24.0, -23.0, 22.5), ( 0.0,  0.0, 3.0), 32.0)

# 默认激活 3/4 鸟瞰机位（隐藏 02_Roof_Skylight_Leaves_Toggle 即可直观核对完整平面）
scene.camera = cam5

# 自动兼容 Blender 3.x / 4.2+ / 5.0+ 渲染引擎
for eng in ('BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE', 'CYCLES'):
    try:
        scene.render.engine = eng
        break
    except TypeError:
        pass
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080

# 自动切入摄像机视角
for area in bpy.context.screen.areas:
    if area.type == 'VIEW_3D':
        for space in area.spaces:
            if space.type == 'VIEW_3D':
                space.region_3d.view_perspective = 'CAMERA'
