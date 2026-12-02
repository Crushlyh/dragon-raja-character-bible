# -*- coding: utf-8 -*-
import bpy
import bmesh
import math
from mathutils import Vector, Matrix

# ==============================================================================
# 0. 安全清空旧场景（不重置 UI 上下文，兼容 Blender 3.6 / 4.x / 5.0+）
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

# 创建分层大纲集合（方便一键隐藏穹顶与屋顶查看完整平面剖视）
def make_col(name):
    c = bpy.data.collections.new(name)
    scene.collection.children.link(c)
    return c

col_site     = make_col("01_Exterior_Site_Plaza")
col_roofs    = make_col("02_Roofs_and_Dome_Toggle")   # 隐藏此集合即可俯瞰完整一层平面
col_shell    = make_col("03_Main_Building_Shell")
col_sanct    = make_col("04_Sanctuary_Interior")
col_council  = make_col("05_Rear_Council_Chamber")
col_persian  = make_col("06_Persian_Private_Chamber")
col_shaft    = make_col("07_Underground_Shaft")
col_cam_lgt  = make_col("08_Lights_and_Cameras")

# ==============================================================================
# 1. 语义色块材质库（哑光去塑料感，便于 Google Flow / ControlNet 精准转写实）
# ==============================================================================
def create_mat(name, color, roughness=0.92, metallic=0.0, emit_strength=0.0):
    mat = bpy.data.materials.new(name=name)
    if hasattr(mat, "use_nodes"):
        mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = color
        bsdf.inputs["Roughness"].default_value = roughness
        if "Metallic" in bsdf.inputs:
            bsdf.inputs["Metallic"].default_value = metallic
        if emit_strength > 0.0:
            if "Emission Color" in bsdf.inputs:
                bsdf.inputs["Emission Color"].default_value = color
            elif "Emission" in bsdf.inputs:
                bsdf.inputs["Emission"].default_value = color
            if "Emission Strength" in bsdf.inputs:
                bsdf.inputs["Emission Strength"].default_value = emit_strength
    return mat

mat_square   = create_mat("M_OdinSquare",      (0.18, 0.19, 0.21, 1.0), 0.95)
mat_granite  = create_mat("M_BloodGranite",    (0.28, 0.14, 0.14, 1.0), 0.94) # 印度血丝花岗岩外墙
mat_stone_in = create_mat("M_InteriorStone",   (0.22, 0.19, 0.18, 1.0), 0.92) # 内壁石墙与二层环廊
mat_dome     = create_mat("M_BronzeDome",      (0.22, 0.20, 0.16, 1.0), 0.78, 0.25) # 古铜穹顶与雄鸡
mat_well     = create_mat("M_WellStone",       (0.42, 0.42, 0.44, 1.0), 0.95) # 奠基之井
mat_teak     = create_mat("M_TeakFloor",       (0.13, 0.07, 0.04, 1.0), 0.42) # 柚木地板
mat_oak      = create_mat("M_OldOakBench",     (0.08, 0.04, 0.02, 1.0), 0.88) # 老橡木长椅
mat_glass    = create_mat("M_StainedGlass",    (0.45, 0.72, 0.96, 1.0), 0.25, 0.0, emit_strength=0.45)
mat_velvet   = create_mat("M_BlackVelvet",     (0.015, 0.015, 0.02, 1.0), 1.0) # 黑色天鹅绒帷幔
mat_odin     = create_mat("M_OdinBronze",      (0.42, 0.30, 0.15, 1.0), 0.50, 0.35) # 奥丁八足战马雕像
mat_gold     = create_mat("M_GildedFrame",     (0.65, 0.50, 0.22, 1.0), 0.45, 0.40) # 金框/烛台/吊灯
mat_mahogany = create_mat("M_VenetianMahogany",(0.24, 0.08, 0.05, 1.0), 0.50) # 威尼斯桃花芯木长桌
mat_steel    = create_mat("M_BlastSteel",      (0.15, 0.17, 0.20, 1.0), 0.60, 0.65) # 地下入口金属门/消防梯
mat_pers_grn = create_mat("M_PersianEmerald",  (0.06, 0.26, 0.19, 1.0), 0.75) # 波斯内室祖母绿
mat_pers_rug = create_mat("M_PersianCarpet",   (0.45, 0.14, 0.12, 1.0), 0.95) # 波斯地毯
mat_forest   = create_mat("M_RedwoodForest",   (0.06, 0.11, 0.08, 1.0), 0.98) # 远景红杉林

# ==============================================================================
# 2. 底层 bmesh 通用几何体工具（零 bpy.ops 依赖）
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

def add_cyl(bm, cx, cy, cz, r1, r2, depth, segs=24, rot=(0.0, 0.0, 0.0)):
    rot_m = Matrix.Rotation(rot[2], 4, 'Z') @ Matrix.Rotation(rot[1], 4, 'Y') @ Matrix.Rotation(rot[0], 4, 'X')
    m = Matrix.Translation((cx, cy, cz)) @ rot_m
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs, radius1=r1, radius2=r2, depth=depth, matrix=m)

def add_arc_prism(bm, r_in, r_out, a0_deg, a1_deg, z0, z1):
    """生成一段封闭的弧形石墙体块（精确控制门窗开洞）"""
    if z1 <= z0 + 1e-4:
        return
    a0, a1 = math.radians(a0_deg), math.radians(a1_deg)
    c0, s0 = math.cos(a0), math.sin(a0)
    c1, s1 = math.cos(a1), math.sin(a1)
    v = [
        bm.verts.new((r_in * c0,  r_in * s0,  z0)),
        bm.verts.new((r_out * c0, r_out * s0, z0)),
        bm.verts.new((r_out * c1, r_out * s1, z0)),
        bm.verts.new((r_in * c1,  r_in * s1,  z0)),
        bm.verts.new((r_in * c0,  r_in * s0,  z1)),
        bm.verts.new((r_out * c0, r_out * s0, z1)),
        bm.verts.new((r_out * c1, r_out * s1, z1)),
        bm.verts.new((r_in * c1,  r_in * s1,  z1)),
    ]
    for f in [(0,3,2,1), (4,5,6,7), (1,2,6,5), (3,0,4,7), (0,1,5,4), (2,3,7,6)]:
        bm.faces.new([v[i] for i in f])

def add_wall_x(bm, x0, x1, y, thick, z0, z1, openings=None):
    """沿 X 方向建造带门窗洞口的直墙（openings=[(ox0, ox1, oz0, oz1), ...]）"""
    openings = sorted(openings or [], key=lambda o: o[0])
    cur = x0
    for ox0, ox1, oz0, oz1 in openings:
        if ox0 > cur:
            add_box(bm, (cur + ox0) / 2, y, (z0 + z1) / 2, ox0 - cur, thick, z1 - z0)
        if oz0 > z0:
            add_box(bm, (ox0 + ox1) / 2, y, (z0 + oz0) / 2, ox1 - ox0, thick, oz0 - z0)
        if oz1 < z1:
            add_box(bm, (ox0 + ox1) / 2, y, (oz1 + z1) / 2, ox1 - ox0, thick, z1 - oz1)
        cur = ox1
    if x1 > cur:
        add_box(bm, (cur + x1) / 2, y, (z0 + z1) / 2, x1 - cur, thick, z1 - z0)

def add_wall_y(bm, x, y0, y1, thick, z0, z1, openings=None):
    """沿 Y 方向建造带门窗洞口的直墙（openings=[(oy0, oy1, oz0, oz1), ...]）"""
    openings = sorted(openings or [], key=lambda o: o[0])
    cur = y0
    for oy0, oy1, oz0, oz1 in openings:
        if oy0 > cur:
            add_box(bm, x, (cur + oy0) / 2, (z0 + z1) / 2, thick, oy0 - cur, z1 - z0)
        if oz0 > z0:
            add_box(bm, x, (oy0 + oy1) / 2, (z0 + oz0) / 2, thick, oy1 - oy0, oz0 - z0)
        if oz1 < z1:
            add_box(bm, x, (oy0 + oy1) / 2, (oz1 + z1) / 2, thick, oy1 - oy0, z1 - oz1)
        cur = oy1
    if y1 > cur:
        add_box(bm, x, (cur + y1) / 2, (z0 + z1) / 2, thick, y1 - cur, z1 - z0)

# 全局基准标高：广场 Z=0.0，全建筑一层室内地坪 Z=1.2
FLOOR_Z = 1.2
WALL_TOP_Z = 13.2
GALLERY_Z = 6.7  # 二层环廊标高（距室内地坪 +5.5m）

# ==============================================================================
# 3. 区域 A1 & 广场环境：奥丁广场、三层圆形基座、奠基之井、远景红杉林
# ==============================================================================
bm = bmesh.new()
add_box(bm, 5.0, 0.0, -0.25, 160.0, 160.0, 0.5)
finish_bm("Odin_Square_Ground", bm, col_site, mat_square)

# 三层圆形基座台阶（外径 32m，每阶 0.4m）
bm = bmesh.new()
for i in range(3):
    add_cyl(bm, 0.0, 0.0, 0.2 + i * 0.4, 16.0 - i * 0.8, 16.0 - i * 0.8, 0.4, segs=64)
# 附楼与楼梯间基座垫层
add_box(bm, 0.0, 17.5, 0.6, 8.2, 8.0, 1.2)      # 后门厅基座
add_box(bm, 9.3, 17.0, 0.6, 11.4, 3.8, 1.2)     # 东西连廊基座
add_box(bm, 23.0, 19.0, 0.6, 17.2, 11.2, 1.2)   # 深处会议厅基座
add_box(bm, 13.75, 11.8, 0.6, 3.3, 8.0, 1.2)    # 侧廊基座
add_box(bm, 19.0, 9.5, 0.6, 9.2, 9.2, 1.2)      # 波斯风内室基座
add_box(bm, 15.9, 0.0, 0.6, 5.4, 8.8, 1.2)      # 东楼梯间基座
add_box(bm, -15.9, 0.0, 0.6, 5.4, 8.8, 1.2)     # 西楼梯间基座
finish_bm("Valhalla_Stepped_Plinth", bm, col_site, mat_square)

# A1 奠基之井（位于南侧中轴 Y = -25.5，镂空石井圈 + 井口装饰）
bm = bmesh.new()
for s in range(32):
    add_arc_prism(bm, 1.1, 1.5, s * 11.25, (s + 1) * 11.25, 0.0, 1.1)
    add_arc_prism(bm, 1.05, 1.62, s * 11.25, (s + 1) * 11.25, 1.1, 1.28)
well_obj = finish_bm("Well_Of_Foundation", bm, col_site, mat_well)
well_obj.location = (0.0, -25.5, 0.0)

# 远景维达红杉林体块（环绕北、东、西三面）
bm = bmesh.new()
bg_blocks = [
    (-42, 48, 22, 24, 38), (0, 62, 48, 24, 34), (48, 46, 26, 24, 42),
    (-52, 10, 20, 42, 32), (56, 8, 20, 44, 35)
]
for bx, by, sx, sy, sz in bg_blocks:
    add_box(bm, bx, by, sz / 2.0, sx, sy, sz)
finish_bm("Veda_Redwood_Forest_Bg", bm, col_site, mat_forest)

# ==============================================================================
# 4. 区域 A2/A3/A4：主殿镂空圆柱石墙（含 8 扇拼花窗、四向大门、门廊、双楼梯间）
# ==============================================================================
bm_wall = bmesh.new()
bm_glass = bmesh.new()

# 定义 72 段（每段 5°）主殿外墙的精确开洞区间
# 0°=东(+X), 90°=北(+Y), 180°=西(-X), 270°=南(-Y)
WINDOWS = [
    (30, 40), (55, 65),     # 东北 2 扇
    (115, 125), (140, 150), # 西北 2 扇
    (210, 220), (235, 245), # 西南 2 扇
    (295, 305), (320, 330), # 东南 2 扇
]

R_IN, R_OUT = 13.0, 14.2
for i in range(72):
    a0, a1 = i * 5.0, (i + 1) * 5.0
    mid = a0 + 2.5

    # 南侧前门（260°-280°）
    if 260 <= mid <= 280:
        add_arc_prism(bm_wall, R_IN, R_OUT, a0, a1, 6.8, WALL_TOP_Z)
    # 北侧后门/地下入口通道（80°-100°）
    elif 80 <= mid <= 100:
        add_arc_prism(bm_wall, R_IN, R_OUT, a0, a1, 6.0, WALL_TOP_Z)
    # 东侧门（355°-360° & 0°-5°）与 西侧门（175°-185°）：含一层门洞 + 二层环廊连通口
    elif (mid >= 355 or mid <= 5) or (175 <= mid <= 185):
        add_arc_prism(bm_wall, R_IN, R_OUT, a0, a1, 4.8, GALLERY_Z)
        add_arc_prism(bm_wall, R_IN, R_OUT, a0, a1, 9.6, WALL_TOP_Z)
    # 8 扇高大拼花落地窗
    elif any(w0 <= mid <= w1 for w0, w1 in WINDOWS):
        add_arc_prism(bm_wall, R_IN, R_OUT, a0, a1, FLOOR_Z, 1.8)      # 低窗台
        add_arc_prism(bm_wall, R_IN, R_OUT, a0, a1, 10.6, WALL_TOP_Z) # 上过梁
        add_arc_prism(bm_glass, 13.52, 13.68, a0, a1, 1.8, 10.6)      # 拼花玻璃面
    else:
        add_arc_prism(bm_wall, R_IN, R_OUT, a0, a1, FLOOR_Z, WALL_TOP_Z)

# A2 南向突前门廊与台阶
add_wall_y(bm_wall, -4.0, -18.5, -13.4, 0.8, FLOOR_Z, 8.8)
add_wall_y(bm_wall,  4.0, -18.5, -13.4, 0.8, FLOOR_Z, 8.8)
add_box(bm_wall, 0.0, -16.0, 9.4, 9.2, 5.8, 1.2) # 门廊檐口
for cx in (-3.8, -1.9, 1.9, 3.8):
    add_cyl(bm_wall, cx, -18.3, FLOOR_Z + 3.8, 0.42, 0.36, 7.6, segs=16)
# 门廊前阶梯
for st in range(3):
    add_box(bm_wall, 0.0, -19.2 - st * 0.7, 0.2 + (2 - st) * 0.4, 8.8 + st * 0.8, 0.75, 0.4)

# A4 东/西对称侧门楼梯间（双跑石梯直通二层环廊）
for side in (-1, 1):
    x_in = side * 13.6
    x_out = side * 18.2
    x_mid = side * 15.9
    # 围护墙（外侧留侧门洞口）
    add_wall_x(bm_wall, min(x_in, x_out), max(x_in, x_out), -4.0, 0.6, FLOOR_Z, 11.2)
    add_wall_x(bm_wall, min(x_in, x_out), max(x_in, x_out),  4.0, 0.6, FLOOR_Z, 11.2)
    add_wall_y(bm_wall, x_out, -4.0, 4.0, 0.6, FLOOR_Z, 11.2, openings=[(-1.3, 1.3, FLOOR_Z, 4.6)])
    # 双跑楼梯：第一跑（南段上升至中平台 Z=3.95）+ 中平台 + 第二跑（北段上升至二层环廊 Z=6.7）
    steps_half = 10
    for s in range(steps_half):
        # 南侧第一跑
        sy = -1.6 - s * 0.22
        sz = FLOOR_Z + (s + 0.5) * (2.75 / steps_half)
        add_box(bm_wall, side * 15.0, sy, sz / 2.0 + FLOOR_Z / 2.0, 1.5, 0.24, sz - FLOOR_Z)
        # 北侧第二跑（折返至二层）
        sy2 = -1.6 + s * 0.22
        sz2 = 3.95 + (s + 0.5) * (2.75 / steps_half)
        add_box(bm_wall, side * 16.8, sy2, sz2 - 0.15, 1.5, 0.24, 0.30)
    # 休息平台与二层连桥
    add_box(bm_wall, x_mid, -3.5, 3.85, 3.8, 1.1, 0.25)
    add_box(bm_wall, x_mid,  0.0, GALLERY_Z - 0.15, 4.2, 2.6, 0.30)

finish_bm("Main_Sanctuary_Walls_And_Stairs", bm_wall, col_shell, mat_granite)
finish_bm("Main_Sanctuary_StainedGlass_8x", bm_glass, col_sanct, mat_glass)

# 西侧外墙消防扶梯（通向屋顶）
bm = bmesh.new()
for ly in (-3.6, -3.0):
    add_cyl(bm, -18.65, ly, 6.2, 0.04, 0.04, 10.2, segs=8)
for r in range(28):
    add_cyl(bm, -18.65, -3.3, 1.4 + r * 0.35, 0.025, 0.025, 0.6, segs=8, rot=(math.pi / 2, 0, 0))
finish_bm("Exterior_Fire_Ladder", bm, col_shell, mat_steel)

# ==============================================================================
# 5. 屋顶与拜占庭镂空主穹顶（放入 02_Roofs_and_Dome_Toggle，方便一键剖切隐藏）
# ==============================================================================
bm_dome = bmesh.new()
# 高窗鼓座（Z = 13.2 ~ 15.2，带小圆拱窗）
for i in range(48):
    a0, a1 = i * 7.5, (i + 1) * 7.5
    if i % 2 == 0:
        add_arc_prism(bm_dome, 12.7, 13.7, a0, a1, 13.2, 15.2)
    else:
        add_arc_prism(bm_dome, 12.7, 13.7, a0, a1, 13.2, 13.6)
        add_arc_prism(bm_dome, 12.7, 13.7, a0, a1, 14.8, 15.2)

# 镂空双面半圆拜占庭穹顶（内顶标高 ~21.5m，外顶 ~22.6m）
lat_steps, lon_steps = 12, 48
R_D_IN, R_D_OUT = 12.6, 13.5
Z_BASE, Z_SCALE = 15.2, 0.56
for j in range(lat_steps):
    p0 = (j / lat_steps) * (math.pi / 2 * 0.94)
    p1 = ((j + 1) / lat_steps) * (math.pi / 2 * 0.94)
    for i in range(lon_steps):
        t0 = (i / lon_steps) * 2 * math.pi
        t1 = ((i + 1) / lon_steps) * 2 * math.pi
        pts = []
        for rad in (R_D_IN, R_D_OUT):
            for phi in (p0, p1):
                for th in (t0, t1):
                    pts.append(bm_dome.verts.new((
                        rad * math.cos(phi) * math.cos(th),
                        rad * math.cos(phi) * math.sin(th),
                        Z_BASE + rad * math.sin(phi) * Z_SCALE
                    )))
        # 0:in-p0-t0, 1:in-p0-t1, 2:in-p1-t0, 3:in-p1-t1
        # 4:out-p0-t0,5:out-p0-t1,6:out-p1-t0,7:out-p1-t1
        for f in [(4,5,7,6), (1,0,2,3), (0,4,6,2), (5,1,3,7), (0,1,5,4), (6,7,3,2)]:
            try:
                bm_dome.faces.new([pts[k] for k in f])
            except ValueError:
                pass

# 穹顶收口底座 + 雄鸡塑像剪影块（顶部标高 ~25.5m）
add_cyl(bm_dome, 0.0, 0.0, 22.8, 1.3, 0.9, 0.8, segs=24)
add_cyl(bm_dome, 0.0, 0.0, 23.6, 0.45, 0.3, 1.0, segs=16)
add_box(bm_dome, 0.0, -0.1, 24.6, 0.45, 1.4, 1.1)     # 雄鸡躯干
add_cyl(bm_dome, 0.0, -0.75, 25.3, 0.25, 0.08, 0.8, segs=12, rot=(math.radians(-35), 0, 0)) # 昂首
add_box(bm_dome, 0.0, 0.65, 25.0, 0.22, 0.9, 0.7)     # 尾羽
finish_bm("Byzantine_Dome_And_Rooster", bm_dome, col_roofs, mat_dome)

# 附楼与楼梯间平屋顶盖板（可随本集合一键隐藏）
bm_r = bmesh.new()
add_box(bm_r,  15.9,  0.0, 11.4, 5.2, 8.6, 0.4)   # 东楼梯顶
add_box(bm_r, -15.9,  0.0, 11.4, 5.2, 8.6, 0.4)   # 西楼梯顶
add_box(bm_r,   0.0, 17.5,  7.4, 8.0, 7.6, 0.4)   # 后门厅顶
add_box(bm_r,   9.3, 17.0,  6.4, 11.6, 3.6, 0.4)  # 东西连廊顶
add_box(bm_r,  23.0, 19.0,  7.8, 17.2, 11.2, 0.5) # 会议厅屋顶
add_box(bm_r,  13.75, 11.8, 6.4, 3.1, 7.8, 0.4)   # 侧廊顶
add_box(bm_r,  19.0,  9.5,  6.4, 9.0, 9.0, 0.4)   # 波斯内室屋顶
finish_bm("Annex_Roofs_Cutaway_Cap", bm_r, col_roofs, mat_dome)

# ==============================================================================
# 6. 区域 A3/A5：圣堂大殿内景（柚木地板、二层环廊、橡木长椅、肖像墙、奥丁巨像与帷幔）
# ==============================================================================
# 深色柚木地板
bm = bmesh.new()
add_cyl(bm, 0.0, 0.0, FLOOR_Z - 0.05, 13.1, 13.1, 0.1, segs=64)
finish_bm("Sanctuary_Teak_Floor", bm, col_sanct, mat_teak)

# 二层环廊（标高 Z = 6.7m，宽 2.2m，绕大殿一周，北侧略让出帷幔立面）
bm = bmesh.new()
for i in range(72):
    a0, a1 = i * 5.0, (i + 1) * 5.0
    mid = a0 + 2.5
    if 72 <= mid <= 108:
        continue  # 北侧奥丁帷幔区挑空
    add_arc_prism(bm, 10.8, 13.0, a0, a1, GALLERY_Z - 0.35, GALLERY_Z)      # 楼板
    add_arc_prism(bm, 10.8, 11.05, a0, a1, GALLERY_Z, GALLERY_Z + 1.05)     # 栏杆墙
# 支撑环廊的室内立柱
for deg in range(0, 360, 20):
    if 70 <= deg <= 110 or 255 <= deg <= 285:
        continue
    rad = math.radians(deg)
    add_cyl(bm, 11.1 * math.cos(rad), 11.1 * math.sin(rad), FLOOR_Z + 2.6, 0.30, 0.28, 5.2, segs=12)
finish_bm("Second_Floor_Gallery", bm, col_sanct, mat_stone_in)

# 老橡木长椅阵列（留出 3.6m 中央柚木过道）
bm = bmesh.new()
for side in (-1, 1):
    for row in range(8):
        by = -9.2 + row * 1.85
        # 根据圆形大厅内径自动裁剪长椅长度，避免穿墙
        max_x = math.sqrt(max(0.0, 10.4**2 - by**2))
        inner_x = 1.9
        length = max_x - inner_x
        if length < 2.0:
            continue
        cx = side * (inner_x + length / 2.0)
        add_box(bm, cx, by, FLOOR_Z + 0.25, length, 0.58, 0.50)       # 椅座
        add_box(bm, cx, by - 0.25, FLOOR_Z + 0.62, length, 0.12, 0.72) # 椅背
finish_bm("Old_Oak_Benches", bm, col_sanct, mat_oak)

# 历代屠龙英雄肖像墙（挂于东西窗间墙柱，含叶胜、酒德亚纪毕业照位）
bm = bmesh.new()
PIER_ANGLES = [18, 47.5, 132.5, 162, 198, 227.5, 312.5, 342]
for deg in PIER_ANGLES:
    rad = math.radians(deg)
    px, py = 12.82 * math.cos(rad), 12.82 * math.sin(rad)
    add_box(bm, px, py, FLOOR_Z + 2.4, 0.14, 1.35, 1.75, rot_z=rad)
finish_bm("Hero_Portrait_Frames", bm, col_sanct, mat_gold)

# A5 北端三阶讲台 + 奥丁八足战马巨像 + 黑色天鹅绒帷幔
bm_pod = bmesh.new()
for st in range(3):
    add_box(bm_pod, 0.0, 8.8 + st * 0.35, FLOOR_Z + 0.2 + st * 0.4, 11.4 - st * 1.0, 4.8 - st * 0.6, 0.4)
finish_bm("Sanctuary_Podium", bm_pod, col_sanct, mat_teak)

# 黑色天鹅绒通顶帷幔（遮蔽后方金属门）
bm = bmesh.new()
add_box(bm, 0.0, 11.75, FLOOR_Z + 5.8, 8.8, 0.28, 11.6)
finish_bm("Black_Velvet_Curtain", bm, col_sanct, mat_velvet)

# 奥丁骑八足战马雕像体块（基座 + 八足 + 马身 + 骑士 + 长矛，总高 7.5m）
bm = bmesh.new()
PZ = FLOOR_Z + 1.2  # 讲台顶面 Z = 2.4
add_box(bm, 0.0, 9.2, PZ + 0.9, 3.2, 4.4, 1.8) # 石座
# 八足战马（左右各 4 条腿）
for sx in (-0.55, 0.55):
    for ly in (7.8, 8.5, 9.9, 10.6):
        add_cyl(bm, sx, ly, PZ + 2.55, 0.14, 0.12, 1.5, segs=10)
add_box(bm, 0.0, 9.2, PZ + 3.7, 1.35, 3.5, 1.35) # 马躯干
add_box(bm, 0.0, 7.2, PZ + 4.7, 0.75, 1.1, 1.4, rot_z=0.0) # 马首颈
add_cyl(bm, 0.0, 9.2, PZ + 5.6, 0.62, 0.45, 2.5, segs=16)  # 披甲奥丁身躯
add_cyl(bm, 0.0, 9.2, PZ + 7.1, 0.34, 0.28, 0.65, segs=16) # 头盔
# 昆古尼尔长矛
add_cyl(bm, 0.95, 8.6, PZ + 5.6, 0.07, 0.05, 6.4, segs=10, rot=(math.radians(-20), math.radians(10), 0))
finish_bm("Odin_Sleipnir_Statue", bm, col_sanct, mat_odin)

# 穹顶垂挂水晶吊灯（主灯 + 4 盏环绕辅灯）
bm = bmesh.new()
for cx, cy, z_top, rad in [(0, 0, 14.5, 1.8), (0, -6.5, 13.0, 1.1), (0, 6.0, 13.0, 1.1), (-6.0, 0, 13.0, 1.1), (6.0, 0, 13.0, 1.1)]:
    add_cyl(bm, cx, cy, z_top + 2.8, 0.05, 0.05, 5.6, segs=8)
    add_cyl(bm, cx, cy, z_top, rad, 0.25, 1.6, segs=16)
finish_bm("Crystal_Chandeliers", bm, col_sanct, mat_gold)

# ==============================================================================
# 7. 区域 A6 & 07 地下竖井：后门厅、地下入口金属防护门、冰窖垂井与奠基井筒
# ==============================================================================
bm = bmesh.new()
# 后门厅地面与围墙（X = -3.6 ~ 3.6, Y = 13.6 ~ 20.5）
add_box(bm, 0.0, 17.0, FLOOR_Z - 0.05, 7.6, 7.2, 0.1)
add_wall_y(bm, -3.6, 13.6, 20.5, 0.6, FLOOR_Z, 7.2)
add_wall_y(bm,  3.6, 13.6, 20.5, 0.6, FLOOR_Z, 7.2, openings=[(15.7, 18.3, FLOOR_Z, 4.6)]) # 东通连廊
add_wall_x(bm, -3.6,  3.6, 20.5, 0.8, FLOOR_Z, 7.2, openings=[(-1.6, 1.6, FLOOR_Z, 5.4)]) # 北通地下金属门
# 地下竖井地上缓冲井室（Y = 20.5 ~ 24.5）
add_wall_y(bm, -2.5, 20.5, 24.5, 0.6, FLOOR_Z, 6.2)
add_wall_y(bm,  2.5, 20.5, 24.5, 0.6, FLOOR_Z, 6.2)
add_wall_x(bm, -2.5,  2.5, 24.5, 0.6, FLOOR_Z, 6.2)
finish_bm("Rear_Vestibule_Shell", bm, col_shell, mat_granite)

# 厚重地下入口金属防护门（A6）
bm = bmesh.new()
add_box(bm, 0.0, 20.5, FLOOR_Z + 2.1, 3.1, 0.45, 4.2)
add_cyl(bm, 0.0, 20.2, FLOOR_Z + 2.1, 0.55, 0.55, 0.2, segs=16, rot=(math.pi / 2, 0, 0)) # 门锁转轮
finish_bm("Underground_Steel_Blast_Door", bm, col_shaft, mat_steel)

# 双重地下竖井（北：冰窖电梯垂井；南：奠基之井垂井直通装备部）
bm = bmesh.new()
for s in range(24):
    add_arc_prism(bm, 1.8, 2.2, s * 15, (s + 1) * 15, -12.0, FLOOR_Z)
ice_shaft = finish_bm("Ice_Cellar_Vertical_Shaft", bm, col_shaft, mat_steel)
ice_shaft.location = (0.0, 22.5, 0.0)

bm = bmesh.new()
for s in range(24):
    add_arc_prism(bm, 1.1, 1.45, s * 15, (s + 1) * 15, -12.0, 0.0)
well_shaft = finish_bm("Foundation_Well_Shaft", bm, col_shaft, mat_well)
well_shaft.location = (0.0, -25.5, 0.0)

# 地下三女神水平联络通道示意段
bm = bmesh.new()
add_box(bm, 0.0, 29.0, -10.2, 4.4, 12.0, 3.6)
finish_bm("Three_Norns_Tunnel_Stub", bm, col_shaft, mat_steel)

# ==============================================================================
# 8. 区域 A7：北翼连廊与深处秘党会议厅（16m × 10m，威尼斯桃花芯木长桌 + 领袖画像）
# ==============================================================================
bm_cor = bmesh.new()
# 东西向主连廊（X = 3.6 ~ 15.0, Y = 15.5 ~ 18.5）
add_box(bm_cor, 9.3, 17.0, FLOOR_Z - 0.05, 11.6, 3.2, 0.1)
add_wall_x(bm_cor, 3.6, 15.0, 18.5, 0.5, FLOOR_Z, 6.2)
add_wall_x(bm_cor, 3.6, 12.5, 15.5, 0.5, FLOOR_Z, 6.2) # X=12.5~15.0 敞口通南向波斯侧廊
finish_bm("North_East_Corridor", bm_cor, col_shell, mat_stone_in)

# 深处会议厅建筑外壳（X = 15.0 ~ 31.0, Y = 14.0 ~ 24.0）
bm_c = bmesh.new()
add_box(bm_c, 23.0, 19.0, FLOOR_Z - 0.05, 16.4, 10.4, 0.1)
add_wall_y(bm_c, 15.0, 14.0, 24.0, 0.7, FLOOR_Z, 7.6, openings=[(15.7, 18.3, FLOOR_Z, 4.6)]) # 西门入口
add_wall_y(bm_c, 31.0, 14.0, 24.0, 0.7, FLOOR_Z, 7.6)                                       # 东端主墙
add_wall_x(bm_c, 15.0, 31.0, 14.0, 0.7, FLOOR_Z, 7.6)                                       # 南隔墙
# 北墙高窗开洞（6 扇窄高窗）
c_wins = [(16.5 + k * 2.4, 17.5 + k * 2.4, FLOOR_Z + 2.8, FLOOR_Z + 5.6) for k in range(6)]
add_wall_x(bm_c, 15.0, 31.0, 24.0, 0.7, FLOOR_Z, 7.6, openings=c_wins)
# 井字木梁天花板
for bx in (17.5, 20.5, 23.5, 26.5, 29.0):
    add_box(bm_c, bx, 19.0, 7.3, 0.35, 9.6, 0.45)
finish_bm("Council_Chamber_Shell", bm_c, col_shell, mat_granite)

# 会议厅家具：十七世纪威尼斯桃花芯木长桌（9.6m × 2.4m）+ 14 张高背椅
bm_tbl = bmesh.new()
add_box(bm_tbl, 23.0, 19.0, FLOOR_Z + 0.80, 9.6, 2.4, 0.16) # 桌面
add_box(bm_tbl, 23.0, 19.0, FLOOR_Z + 0.66, 9.1, 1.9, 0.18) # 雕刻厚裙边
for lx in (19.2, 23.0, 26.8):
    add_box(bm_tbl, lx, 19.0, FLOOR_Z + 0.34, 0.55, 1.5, 0.68)
finish_bm("Venetian_Mahogany_Table", bm_tbl, col_council, mat_mahogany)

bm_ch = bmesh.new()
# 南北两侧各 6 张高背椅
for side_y in (-1, 1):
    for k in range(6):
        cx = 19.0 + k * 1.6
        cy = 19.0 + side_y * 1.65
        add_box(bm_ch, cx, cy, FLOOR_Z + 0.25, 0.62, 0.62, 0.50)
        add_box(bm_ch, cx, cy + side_y * 0.26, FLOOR_Z + 0.88, 0.62, 0.12, 1.25)
# 东西两端主位高背椅（东端为昂热/主席主座）
add_box(bm_ch, 28.6, 19.0, FLOOR_Z + 0.27, 0.72, 0.76, 0.54)
add_box(bm_ch, 28.92, 19.0, FLOOR_Z + 1.05, 0.14, 0.76, 1.65)
add_box(bm_ch, 17.4, 19.0, FLOOR_Z + 0.25, 0.65, 0.68, 0.50)
add_box(bm_ch, 17.08, 19.0, FLOOR_Z + 0.90, 0.12, 0.68, 1.30)
finish_bm("Council_HighBack_Chairs", bm_ch, col_council, mat_oak)

# 历代秘党领袖油画框（东墙正中最大画框为梅涅克·卡塞尔）+ 桌面烛台 + 铜吊灯
bm_art = bmesh.new()
# 东墙三联画（正中最大）
add_box(bm_art, 30.58, 19.0, FLOOR_Z + 3.2, 0.14, 2.2, 2.8) # 梅涅克·卡塞尔主画像
add_box(bm_art, 30.58, 16.0, FLOOR_Z + 3.0, 0.12, 1.4, 2.0)
add_box(bm_art, 30.58, 22.0, FLOOR_Z + 3.0, 0.12, 1.4, 2.0)
# 南北墙历代领袖画像
for kx in (18.5, 21.5, 24.5, 27.5):
    add_box(bm_art, kx, 14.42, FLOOR_Z + 3.0, 1.35, 0.12, 1.95)
    add_box(bm_art, kx, 23.58, FLOOR_Z + 1.6, 1.20, 0.12, 1.50)
# 桌面古董黄铜烛台 + 两盏悬垂吊灯
for tx in (20.2, 23.0, 25.8):
    add_cyl(bm_art, tx, 19.0, FLOOR_Z + 1.15, 0.12, 0.05, 0.55, segs=10)
for dx in (20.5, 25.5):
    add_cyl(bm_art, dx, 19.0, 6.2, 0.04, 0.04, 2.2, segs=8)
    add_cyl(bm_art, dx, 19.0, 5.0, 0.95, 0.35, 0.65, segs=16)
finish_bm("Council_Portraits_And_Chandeliers", bm_art, col_council, mat_gold)

# ==============================================================================
# 9. 区域 A8：南向侧廊、包金古意绿门与波斯风内室（8m × 8m）
# ==============================================================================
bm_p_shell = bmesh.new()
# 侧廊（X = 12.5 ~ 15.0, Y = 8.0 ~ 15.5）
add_box(bm_p_shell, 13.75, 11.75, FLOOR_Z - 0.05, 2.6, 7.6, 0.1)
add_wall_y(bm_p_shell, 12.5, 8.0, 15.5, 0.5, FLOOR_Z, 6.2)
add_wall_x(bm_p_shell, 12.5, 15.0, 8.0, 0.5, FLOOR_Z, 6.2)
# 波斯风内室外壳（X = 15.0 ~ 23.0, Y = 5.5 ~ 13.5）
add_box(bm_p_shell, 19.0, 9.5, FLOOR_Z - 0.05, 8.2, 8.2, 0.1)
add_wall_y(bm_p_shell, 15.0, 5.5, 13.5, 0.6, FLOOR_Z, 6.2, openings=[(8.5, 10.5, FLOOR_Z, 4.4)]) # 包金绿门洞口
add_wall_y(bm_p_shell, 23.0, 5.5, 13.5, 0.6, FLOOR_Z, 6.2, openings=[(8.3, 10.7, FLOOR_Z + 1.0, 5.0)]) # 东窗采光
add_wall_x(bm_p_shell, 15.0, 23.0, 5.5, 0.6, FLOOR_Z, 6.2)
add_wall_x(bm_p_shell, 15.0, 23.0, 13.5, 0.6, FLOOR_Z, 6.2)
finish_bm("Persian_Wing_Shell", bm_p_shell, col_shell, mat_granite)

# 包金边框古意绿门 + 祖母绿内壁装饰柱 + 马赛克几何地砖 + 波斯地毯
bm_pg = bmesh.new()
add_box(bm_pg, 15.0, 9.5, FLOOR_Z + 1.6, 0.16, 1.85, 3.1) # 古意绿门扇
for px in (15.5, 22.5):
    for py in (6.0, 13.0):
        add_cyl(bm_pg, px, py, FLOOR_Z + 2.4, 0.25, 0.25, 4.8, segs=12)
finish_bm("Persian_GreenDoor_And_Columns", bm_pg, col_persian, mat_pers_grn)

bm_pgold = bmesh.new()
add_box(bm_pgold, 14.95, 8.52, FLOOR_Z + 1.6, 0.26, 0.14, 3.25) # 包金左门框
add_box(bm_pgold, 14.95, 10.48, FLOOR_Z + 1.6, 0.26, 0.14, 3.25)# 包金右门框
add_box(bm_pgold, 14.95, 9.5, FLOOR_Z + 3.22, 0.26, 2.10, 0.16) # 包金门楣
add_box(bm_pgold, 19.0, 9.5, FLOOR_Z + 0.03, 5.8, 5.8, 0.04)    # 金边马赛克外框
add_cyl(bm_pgold, 19.0, 9.5, FLOOR_Z + 0.55, 0.75, 0.65, 0.55, segs=8) # 中央矮桌
finish_bm("Persian_Gold_Trim_And_Mosaic", bm_pgold, col_persian, mat_gold)

bm_rug = bmesh.new()
add_box(bm_rug, 19.0, 9.5, FLOOR_Z + 0.06, 4.6, 4.6, 0.04)      # 波斯手工地毯
finish_bm("Persian_Handmade_Carpet", bm_rug, col_persian, mat_pers_rug)

# ==============================================================================
# 10. 灯光系统与 5 组预设电影机位
# ==============================================================================
def add_light(name, ltype, loc, energy, color=(1,1,1), rot=(0,0,0), size=2.0):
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

# 室外阴天日光
add_light("LGT_Exterior_Sun", 'SUN', (25, -20, 40), 3.2, (0.90, 0.94, 1.0),
          (math.radians(52), math.radians(15), math.radians(-35)))
# 圣堂大殿内光（冷蓝窗光 + 暖琥珀穹顶光）
add_light("LGT_Sanctuary_WindowCool", 'AREA', (-11.5, 0.0, 6.2), 2400, (0.72, 0.86, 1.0),
          (0, math.radians(72), 0), size=10.0)
add_light("LGT_Sanctuary_DomeWarm", 'POINT', (0.0, 4.0, 12.0), 1200, (1.0, 0.80, 0.52))
add_light("LGT_Odin_KeyLight", 'POINT', (0.0, 6.5, 9.5), 900, (1.0, 0.85, 0.62))
# 深处会议厅低照度聚光
add_light("LGT_Council_Chandelier_1", 'POINT', (20.5, 19.0, 4.6), 420, (1.0, 0.72, 0.38))
add_light("LGT_Council_Chandelier_2", 'POINT', (25.5, 19.0, 4.6), 420, (1.0, 0.72, 0.38))
# 波斯风内室暖金折射光
add_light("LGT_Persian_Warm", 'POINT', (19.0, 9.5, 4.8), 550, (1.0, 0.84, 0.50))

# 世界环境背景
world = scene.world or bpy.data.worlds.new("ValhallaWorld")
scene.world = world
if hasattr(world, "use_nodes"):
    world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
if bg:
    bg.inputs[0].default_value = (0.20, 0.25, 0.32, 1.0)
    bg.inputs[1].default_value = 0.75

def add_tracked_cam(name, loc, target_loc, lens=24.0):
    tgt = bpy.data.objects.new(name + "_Target", None)
    tgt.location = target_loc
    col_cam_lgt.objects.link(tgt)
    cd = bpy.data.cameras.new(name)
    cd.lens = lens
    cd.clip_end = 500.0
    co = bpy.data.objects.new(name, cd)
    co.location = loc
    col_cam_lgt.objects.link(co)
    tr = co.constraints.new(type='TRACK_TO')
    tr.target = tgt
    tr.track_axis = 'TRACK_NEGATIVE_Z'
    tr.up_axis = 'UP_Y'
    return co

cam1 = add_tracked_cam("CAM_01_Exterior_Plaza",   (-4.0, -44.0, 2.6),  (0.0, 0.0, 10.5), 24.0)
cam2 = add_tracked_cam("CAM_02_Sanctuary_Hall",   (0.0, -11.8, 3.2),   (0.0, 9.2, 6.2),  22.0)
cam3 = add_tracked_cam("CAM_03_Council_Chamber",  (15.6, 19.0, 3.4),   (28.0, 19.0, 3.0), 26.0)
cam4 = add_tracked_cam("CAM_04_Persian_Chamber",  (13.2, 9.5, 3.0),    (21.0, 9.5, 2.8),  24.0)
cam5 = add_tracked_cam("CAM_05_Cutaway_Overview", (42.0, -36.0, 42.0), (8.0, 7.0, 4.0),   32.0)

# 默认激活圣堂大殿内景机位（可在大纲随时切换任意机位）
scene.camera = cam5

# 渲染器设置（自动兼容 Blender 3.x / 4.2+ / 5.0+）
for eng in ('BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE', 'CYCLES'):
    try:
        scene.render.engine = eng
        break
    except TypeError:
        pass
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080

# 自动切入摄像机视图
for area in bpy.context.screen.areas:
    if area.type == 'VIEW_3D':
        for space in area.spaces:
            if space.type == 'VIEW_3D':
                space.region_3d.view_perspective = 'CAMERA'
