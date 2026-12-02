# -*- coding: utf-8 -*-
import bpy
import bmesh
import math
import random
from mathutils import Vector, Matrix

random.seed(88)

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

def make_col(name):
    c = bpy.data.collections.new(name)
    scene.collection.children.link(c)
    return c

# 分层大纲集合（支持地上/岩层剖切及深浅层切换）
col_bedrock  = make_col("01_Bedrock_Ceiling_Toggle")   # 隐藏此集合可俯瞰整个“三女神”蛛网与冰窖平面
col_urd      = make_col("02_Urd_Svartalfheim_West")    # 兀尔德区：瓦特阿尔海姆与入口竖井
col_verdandi = make_col("03_Verdandi_Ocean_Ark_Rail")  # 贝露丹迪区：海洋基因库、末日方舟、地下铁路
col_tunnel13 = make_col("04_Tunnel_13_OneWay")         # 13号单向通道
col_skuld    = make_col("05_Skuld_Norton_CryoLab")     # 诗蔻迪区：无菌更衣与纯玻璃诺顿低温舱
col_deep     = make_col("06_Reactor_And_OblivionWell") # 深层球形微型核反应堆 + 最底层“湮没之井”
col_cam_lgt  = make_col("07_Lights_and_Cameras")

# ==============================================================================
# 1. 语义色块材质库（基岩钢甲 + 碧蓝基因库 + 液氮纯白玻璃 + 青铜藤树）
# ==============================================================================
def create_mat(name, color, roughness=0.88, metallic=0.0, emit_strength=0.0, alpha=1.0):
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

mat_rock_cap = create_mat("M_MountainBedrock",   (0.11, 0.12, 0.15, 1.0), 0.96)
mat_armor    = create_mat("M_FortifiedTunnel",   (0.14, 0.16, 0.20, 1.0), 0.55, 0.70) # 地下甬道与掩体
mat_pipe_st  = create_mat("M_StainlessPipe",     (0.46, 0.50, 0.55, 1.0), 0.35, 0.85) # 2米循环水管与铁轨
mat_ocean    = create_mat("M_GeneBankWater",     (0.05, 0.38, 0.64, 1.0), 0.15, 0.0, emit_strength=0.45, alpha=0.42)
mat_fish     = create_mat("M_MarineSpecimens",   (0.68, 0.82, 0.92, 1.0), 0.35, 0.20) # 鲨鱼/海龟/鱼群样本
mat_glass_el = create_mat("M_GlassElevator",     (0.78, 0.94, 1.00, 1.0), 0.12, 0.0, emit_strength=0.60, alpha=0.38)
mat_ark_box  = create_mat("M_DoomsdayArkVault",  (0.24, 0.28, 0.22, 1.0), 0.78, 0.30) # 末日方舟封存库
mat_cryo_wht = create_mat("M_CryoPureGlass",     (0.92, 0.96, 1.00, 1.0), 0.15, 0.0, emit_strength=0.50, alpha=0.45)
mat_cryo_vap = create_mat("M_LiquidNitrogenFog", (0.95, 0.98, 1.00, 1.0), 0.95, 0.0, emit_strength=0.25, alpha=0.32)
mat_urn_brz  = create_mat("M_NortonBrassUrn",    (0.68, 0.46, 0.16, 1.0), 0.35, 0.75) # 犍陀罗花纹黄铜骨殖瓶
mat_valve_rd = create_mat("M_LockdownRed",       (0.95, 0.08, 0.08, 1.0), 0.30, 0.0, emit_strength=2.6)  # 12道密封阀/红色急停
mat_reactor  = create_mat("M_MicroReactorCore",  (0.15, 0.78, 1.00, 1.0), 0.20, 0.0, emit_strength=2.8)  # 500年微型核反应堆
mat_bronze_f = create_mat("M_OblivionBronzeFlr", (0.24, 0.19, 0.12, 1.0), 0.42, 0.65) # 湮没之井青铜地面
mat_vine_grn = create_mat("M_VerdigrisVine",     (0.08, 0.58, 0.44, 1.0), 0.30, 0.0, emit_strength=1.4)  # 青铜藤树生青水流
mat_lake_dk  = create_mat("M_SubterraneanLake",  (0.03, 0.10, 0.16, 1.0), 0.15, 0.10) # 湮没之井地下湖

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

def add_cyl(bm, cx, cy, cz, r1, r2, depth, segs=24, rot=(0.0, 0.0, 0.0)):
    rot_m = Matrix.Rotation(rot[2], 4, 'Z') @ Matrix.Rotation(rot[1], 4, 'Y') @ Matrix.Rotation(rot[0], 4, 'X')
    m = Matrix.Translation((cx, cy, cz)) @ rot_m
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs, radius1=r1, radius2=r2, depth=depth, matrix=m)

def add_corridor_segment(bm, p0, p1, width, height, z_floor, wall_t=0.5):
    """在两点 p0 -> p1 之间生成一段带底板与两侧围护墙的地下甬道"""
    v0 = Vector((p0[0], p0[1], 0.0))
    v1 = Vector((p1[0], p1[1], 0.0))
    d = v1 - v0
    length = d.length
    if length < 1e-4:
        return
    ang = math.atan2(d.y, d.x)
    mid = (v0 + v1) * 0.5
    # 底板
    m_flr = Matrix.Translation((mid.x, mid.y, z_floor - 0.15)) @ Matrix.Rotation(ang, 4, 'Z') @ Matrix.Diagonal((length + wall_t, width + wall_t * 2, 0.30, 1.0))
    bmesh.ops.create_cube(bm, size=1.0, matrix=m_flr)
    # 左右侧墙
    for side in (-1, 1):
        nx, ny = -math.sin(ang) * side * (width * 0.5 + wall_t * 0.5), math.cos(ang) * side * (width * 0.5 + wall_t * 0.5)
        m_w = Matrix.Translation((mid.x + nx, mid.y + ny, z_floor + height * 0.5)) @ Matrix.Rotation(ang, 4, 'Z') @ Matrix.Diagonal((length, wall_t, height, 1.0))
        bmesh.ops.create_cube(bm, size=1.0, matrix=m_w)

def add_corridor_roof(bm, p0, p1, width, height, z_floor, wall_t=0.5):
    """生成甬道可隐藏顶板"""
    v0 = Vector((p0[0], p0[1], 0.0))
    v1 = Vector((p1[0], p1[1], 0.0))
    d = v1 - v0
    length = d.length
    if length < 1e-4:
        return
    ang = math.atan2(d.y, d.x)
    mid = (v0 + v1) * 0.5
    m_r = Matrix.Translation((mid.x, mid.y, z_floor + height + 0.15)) @ Matrix.Rotation(ang, 4, 'Z') @ Matrix.Diagonal((length + wall_t, width + wall_t * 2, 0.30, 1.0))
    bmesh.ops.create_cube(bm, size=1.0, matrix=m_r)

# 主地下层标高（1 单位 = 1 米）
Z_MAIN = -12.0   # 三女神主层地坪（海洋基因库、瓦特阿尔海姆、诺顿低温舱、地下铁路月台）
Z_DEEP = -34.0   # 微型核反应堆层地坪
Z_ABYSS = -56.0  # 最底层“湮没之井”青铜藤树溶洞地坪

# ==============================================================================
# 3. 区域 U1：西侧“兀尔德（过去）”组团 — 瓦特阿尔海姆与三大入口竖井
# ==============================================================================
bm_u = bmesh.new()
bm_u_cap = bmesh.new()

# 瓦特阿尔海姆主掩体（X = -56 ~ -34, Y = -14 ~ +14, 高 7.5m）
add_box(bm_u, -45.0, 0.0, Z_MAIN - 0.2, 22.0, 28.0, 0.4)
add_box(bm_u_cap, -45.0, 0.0, Z_MAIN + 7.6, 22.0, 28.0, 0.4)
# 掩体围墙（东侧留出入甬道洞口 Y = -3 ~ +3）
add_box(bm_u, -56.0, 0.0, Z_MAIN + 3.75, 0.8, 28.0, 7.5)
add_box(bm_u, -45.0, 14.0, Z_MAIN + 3.75, 22.0, 0.8, 7.5)
add_box(bm_u, -45.0, -14.0, Z_MAIN + 3.75, 22.0, 0.8, 7.5)
add_box(bm_u, -34.0, 8.5, Z_MAIN + 3.75, 0.8, 11.0, 7.5)
add_box(bm_u, -34.0, -8.5, Z_MAIN + 3.75, 0.8, 11.0, 7.5)

# 瓦特阿尔海姆内部：重型装备实验台、SS 级绝密档案金库、院系主任实验室隔间
add_box(bm_u, -48.5, -6.5, Z_MAIN + 1.2, 5.5, 7.0, 2.4)  # SS 级纸质绝密档案库
add_box(bm_u, -48.5,  6.5, Z_MAIN + 1.0, 5.5, 7.0, 2.0)  # 炼金重型设备台
add_box(bm_u, -39.5, -7.5, Z_MAIN + 0.9, 4.2, 5.0, 1.8)  # 院系主任实验室 A
add_box(bm_u, -39.5,  7.5, Z_MAIN + 0.9, 4.2, 5.0, 1.8)  # 院系主任实验室 B

# 向上连接地上建筑的三条垂直入口竖井（图书馆诺玛井、英灵殿奠基/后门井、教堂井）
for jy in (-18.0, 0.0, 18.0):
    add_cyl(bm_u, -51.5, jy, 6.0, 2.1, 2.1, 36.0, segs=24)
    add_cyl(bm_u, -51.5, jy, 6.0, 1.7, 1.7, 36.0, segs=24)

# 蛛网状放射连接甬道（兀尔德 → 贝露丹迪枢纽，含多条编号通道与通风管）
URD_TO_VER = [
    ((-34.0,  0.0), (-16.0,  0.0), 4.2, 4.2), # 主干通道
    ((-34.0,  7.0), (-16.0,  7.5), 2.8, 3.4), # 北侧联络通道
    ((-34.0, -7.0), (-16.0, -7.5), 2.8, 3.4), # 南侧联络通道
    ((-34.0, 11.0), (-18.0, 15.0), 1.8, 2.2), # 蛛丝通风与检修管线 1
    ((-34.0,-11.0), (-18.0,-15.0), 1.8, 2.2), # 蛛丝通风与检修管线 2
]
for p0, p1, w, h in URD_TO_VER:
    add_corridor_segment(bm_u, p0, p1, w, h, Z_MAIN)
    add_corridor_roof(bm_u_cap, p0, p1, w, h, Z_MAIN)

finish_bm("Urd_Svartalfheim_Bunkers_And_Web", bm_u, col_urd, mat_armor)
finish_bm("Urd_Roof_Caps", bm_u_cap, col_bedrock, mat_rock_cap)

# ==============================================================================
# 4. 区域 U2 / U3 / U4：中央“贝露丹迪（现在）”组团
#    包含：海洋动物基因库 + 横向玻璃电梯、末日方舟储备库、出山地下铁路
# ==============================================================================
bm_v = bmesh.new()
bm_v_cap = bmesh.new()

# 贝露丹迪中央大厅围护底板（X = -16 ~ +16, Y = -22 ~ +22）
add_box(bm_v, 0.0, 0.0, Z_MAIN - 0.25, 32.0, 44.0, 0.4)
add_box(bm_v_cap, 0.0, 0.0, Z_MAIN + 8.5, 32.0, 44.0, 0.4)

# U3 海洋动物基因库巨型深水“鱼缸”（X = -11 ~ +11, Y = -6 ~ +14, 水深 11m，Z = -11.5 ~ -0.5）
bm_oc = bmesh.new()
add_box(bm_oc, 0.0, 4.0, Z_MAIN + 5.5, 22.0, 20.0, 11.0)
finish_bm("Ocean_Animal_GeneBank_Tank", bm_oc, col_verdandi, mat_ocean)

# 鱼缸内游弋的海洋生物样本占位（鲨鱼、海龟、蓝鳍金枪鱼与鱼群）
bm_fish = bmesh.new()
specimens = [
    (-5.5,  7.5, Z_MAIN + 6.2, 2.8, 0.65, 0.55, 0.2),   # 槌头鲨
    ( 4.8,  2.2, Z_MAIN + 4.8, 1.4, 1.10, 0.45, -0.5),  # 海龟
    ( 6.2,  9.0, Z_MAIN + 7.2, 2.2, 0.52, 0.50, 0.8),   # 蓝鳍金枪鱼
    (-3.2,  1.2, Z_MAIN + 6.8, 1.5, 0.42, 0.35, -0.3),  # 鲭鱼群样本
]
for fx, fy, fz, sx, sy, sz, rz in specimens:
    add_box(bm_fish, fx, fy, fz, sx, sy, sz, rot_z=rz)
finish_bm("GeneBank_Marine_Specimens", bm_fish, col_verdandi, mat_fish)

# 横向玻璃电梯轨道与透明电梯轿厢（贯通鱼缸 X = -14 ~ +14, Y = 4.0, Z = Z_MAIN + 4.5）
bm_gel = bmesh.new()
add_box(bm_gel, 0.0, 4.0, Z_MAIN + 4.5, 28.0, 0.35, 0.35) # 横向滑轨梁
add_box(bm_gel, -2.5, 4.0, Z_MAIN + 5.8, 3.2, 2.6, 2.5)  # 透明玻璃电梯舱
finish_bm("Horizontal_Glass_Elevator", bm_gel, col_verdandi, mat_glass_el)

# U4 末日方舟储备库（南翼 X = -12 ~ +12, Y = -19 ~ -9，封存胚胎/种子/典籍/成套机械）
for ax in (-7.2, 0.0, 7.2):
    add_box(bm_v, ax, -14.0, Z_MAIN + 1.8, 5.4, 7.2, 3.6)
finish_bm("Doomsday_Ark_Storage_Vaults", bm_v, col_verdandi, mat_ark_box)

# U4 地下铁路站台与直通山外的单线隧道（由贝露丹迪南端向东南蜿蜒出山）
bm_rr = bmesh.new()
add_box(bm_rr, 0.0, -21.5, Z_MAIN + 0.45, 18.0, 2.4, 0.9) # 地下月台
# 铁轨与长出山隧道
RAIL_PTS = [(0.0, -24.5), (14.0, -25.5), (28.0, -30.0), (44.0, -38.0), (62.0, -48.0)]
for i in range(len(RAIL_PTS) - 1):
    add_corridor_segment(bm_rr, RAIL_PTS[i], RAIL_PTS[i + 1], 3.4, 4.2, Z_MAIN - 0.2)
    add_corridor_roof(bm_v_cap, RAIL_PTS[i], RAIL_PTS[i + 1], 3.4, 4.2, Z_MAIN - 0.2)
    # 双轨钢轨
    p0, p1 = Vector((RAIL_PTS[i][0], RAIL_PTS[i][1], 0)), Vector((RAIL_PTS[i+1][0], RAIL_PTS[i+1][1], 0))
    ang = math.atan2(p1.y - p0.y, p1.x - p0.x)
    mid = (p0 + p1) * 0.5
    for off in (-0.72, 0.72):
        nx, ny = -math.sin(ang) * off, math.cos(ang) * off
        m_tk = Matrix.Translation((mid.x + nx, mid.y + ny, Z_MAIN - 0.12)) @ Matrix.Rotation(ang, 4, 'Z') @ Matrix.Diagonal(((p1 - p0).length, 0.10, 0.14, 1.0))
        bmesh.ops.create_cube(bm_rr, size=1.0, matrix=m_tk)
finish_bm("Underground_Railway_And_Tracks", bm_rr, col_verdandi, mat_pipe_st)
finish_bm("Verdandi_Roof_Caps", bm_v_cap, col_bedrock, mat_rock_cap)

# 直径 2 米循环水主管道（沿贝露丹迪贯穿至深层“湮没之井”）
bm_pip = bmesh.new()
add_cyl(bm_pip, 8.5, -16.0, -26.0, 1.0, 1.0, 32.0, segs=20)
finish_bm("TwoMeter_Water_Supply_Pipe", bm_pip, col_verdandi, mat_pipe_st)

# ==============================================================================
# 5. 区域 U5：13 号单向通道（细长无分岔直廊，贝露丹迪 → 诗蔻迪）
# ==============================================================================
bm_t13 = bmesh.new()
bm_t13_cap = bmesh.new()
add_corridor_segment(bm_t13, (16.0, 4.0), (42.0, 4.0), 2.6, 3.4, Z_MAIN)
add_corridor_roof(bm_t13_cap, (16.0, 4.0), (42.0, 4.0), 2.6, 3.4, Z_MAIN)
finish_bm("Tunnel_13_OneWay_Corridor", bm_t13, col_tunnel13, mat_armor)
finish_bm("Tunnel_13_Roof_Cap", bm_t13_cap, col_bedrock, mat_rock_cap)

# ==============================================================================
# 6. 区域 U6：东侧封闭终端“诗蔻迪（未来）”组团
#    包含：消毒淋浴与无菌更衣区、纯玻璃无金属诺顿低温舱（“龙穴”）+ 12 道密封阀
# ==============================================================================
bm_sk = bmesh.new()
bm_sk_cap = bmesh.new()

# 诗蔻迪前段：综合实验室 + 消毒淋浴与无菌更衣区（X = 42 ~ 56, Y = -6 ~ +14，无任何后向出口！）
add_box(bm_sk, 49.0, 4.0, Z_MAIN - 0.2, 14.0, 20.0, 0.4)
add_box(bm_sk_cap, 49.0, 4.0, Z_MAIN + 5.2, 14.0, 20.0, 0.4)
add_box(bm_sk, 49.0, 14.0, Z_MAIN + 2.5, 14.0, 0.6, 5.0)  # 北死胡同封墙
add_box(bm_sk, 49.0, -6.0, Z_MAIN + 2.5, 14.0, 0.6, 5.0)  # 南死胡同封墙
add_box(bm_sk, 56.0, 4.0, Z_MAIN + 2.5, 0.6, 20.0, 5.0)   # 东死胡同封墙
# 更衣柜与消毒淋浴隔断
add_box(bm_sk, 46.0, 9.5, Z_MAIN + 1.1, 3.2, 4.5, 2.2)

# 纯玻璃无金属低温舱大厅（X = 56 ~ 74, Y = -5 ~ +13，圆形/八边形低温舱室）
add_cyl(bm_sk, 65.0, 4.0, Z_MAIN - 0.2, 9.2, 9.2, 0.4, segs=32)
add_box(bm_sk_cap, 65.0, 4.0, Z_MAIN + 6.5, 18.5, 18.5, 0.4)

finish_bm("Skuld_Sterile_Lab_And_CryoFloor", bm_sk, col_skuld, mat_cryo_wht)
finish_bm("Skuld_Roof_Caps", bm_sk_cap, col_bedrock, mat_rock_cap)

# 低温舱纯玻璃围护与液氮白汽层
bm_gl = bmesh.new()
for deg in range(0, 360, 30):
    if 170 <= deg <= 190:
        continue # 西侧留低温舱滑门通道
    rad = math.radians(deg)
    gx, gy = 65.0 + 8.6 * math.cos(rad), 4.0 + 8.6 * math.sin(rad)
    add_box(bm_gl, gx, gy, Z_MAIN + 2.8, 0.45, 4.2, 5.6, rot_z=rad)
# 中央椭圆形石英玻璃腔（包裹黄铜骨殖瓶）
add_cyl(bm_gl, 65.0, 4.0, Z_MAIN + 2.6, 2.3, 2.3, 4.4, segs=32)
finish_bm("Norton_Cryogenic_Quartz_Chamber", bm_gl, col_skuld, mat_cryo_wht)

# 液氮低温白汽云层
bm_vap = bmesh.new()
add_cyl(bm_vap, 65.0, 4.0, Z_MAIN + 0.65, 8.2, 8.2, 1.3, segs=24)
finish_bm("Liquid_Nitrogen_Vapor_Layer", bm_vap, col_skuld, mat_cryo_vap)

# 悬浮于强磁力场中的黄铜炼金骨殖瓶（高 1.8m，直径 1.2m）
bm_urn = bmesh.new()
add_cyl(bm_urn, 65.0, 4.0, Z_MAIN + 2.5, 0.62, 0.52, 1.80, segs=24)
finish_bm("Norton_Brass_Alchemical_Urn", bm_urn, col_skuld, mat_urn_brz)

# 12 道联动密封阀环绕石英玻璃腔 + 观测台红色“龙穴封闭模式”按键
bm_vlv = bmesh.new()
for k in range(12):
    ang = math.radians(k * 30)
    vx, vy = 65.0 + 2.55 * math.cos(ang), 4.0 + 2.55 * math.sin(ang)
    add_box(bm_vlv, vx, vy, Z_MAIN + 2.5, 0.36, 0.36, 0.52, rot_z=ang)
# 红色急停封闭按钮
add_cyl(bm_vlv, 57.5, 1.2, Z_MAIN + 1.05, 0.14, 0.14, 0.12, segs=16)
finish_bm("Twelve_Cryo_Sealing_Valves", bm_vlv, col_skuld, mat_valve_rd)

# ==============================================================================
# 7. 区域 U7 & U8：深层微型核反应堆（500 年）与最底层“湮没之井”青铜藤树溶洞
# ==============================================================================
# U7 微型核反应堆球形屏蔽舱（X = 24.0, Y = -14.0, Z = Z_DEEP = -34.0）
bm_rc = bmesh.new()
add_cyl(bm_rc, 24.0, -14.0, Z_DEEP + 3.5, 6.5, 6.5, 7.0, segs=24)
add_cyl(bm_rc, 24.0, -14.0, Z_DEEP + 3.5, 2.2, 2.2, 4.5, segs=16)
finish_bm("Micro_Nuclear_Reactor_500Yr", bm_rc, col_deep, mat_reactor)

# U8 湮没之井：巨型地下溶洞青铜地面 + 圆形藤树生青水流 + 中央静谧地下湖（Z = Z_ABYSS = -56.0）
bm_ab = bmesh.new()
add_cyl(bm_ab, 8.5, -16.0, Z_ABYSS - 0.3, 28.0, 28.0, 0.6, segs=48)
finish_bm("Well_Of_Oblivion_Bronze_Floor", bm_ab, col_deep, mat_bronze_f)

bm_lk = bmesh.new()
add_cyl(bm_lk, 8.5, -16.0, Z_ABYSS + 0.04, 6.5, 6.5, 0.08, segs=32)
finish_bm("Oblivion_Subterranean_Lake", bm_lk, col_deep, mat_lake_dk)

# 圆形藤树图腾与分岔生青色水流槽
bm_vn = bmesh.new()
for b_i in range(12):
    ang = math.radians(b_i * 30)
    # 主干分岔流向中央湖泊与外环
    for r_step in range(5):
        rad = 7.2 + r_step * 3.6
        vx = 8.5 + rad * math.cos(ang + 0.08 * math.sin(r_step * 1.4))
        vy = -16.0 + rad * math.sin(ang + 0.08 * math.sin(r_step * 1.4))
        add_box(bm_vn, vx, vy, Z_ABYSS + 0.05, 3.8, 0.42, 0.10, rot_z=ang)
# 外围大圆环图腾
for s_i in range(36):
    a0, a1 = math.radians(s_i * 10), math.radians((s_i + 1) * 10)
    mx = 8.5 + 22.0 * math.cos((a0 + a1) * 0.5)
    my = -16.0 + 22.0 * math.sin((a0 + a1) * 0.5)
    add_box(bm_vn, mx, my, Z_ABYSS + 0.05, 4.0, 0.55, 0.10, rot_z=(a0 + a1) * 0.5 + math.pi * 0.5)
finish_bm("Bronze_Vine_Tree_Totem_Water", bm_vn, col_deep, mat_vine_grn)

# ==============================================================================
# 8. 灯光系统与 6 组预设电影机位
# ==============================================================================
def add_light(name, ltype, loc, energy, color=(1, 1, 1), rot=(0, 0, 0), size=3.0):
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

add_light("LGT_GeneBank_Cyan", 'AREA', (0.0, 4.0, Z_MAIN + 8.5), 3200, (0.20, 0.78, 1.0), size=14.0)
add_light("LGT_Tunnel13_Amber", 'POINT', (29.0, 4.0, Z_MAIN + 2.6), 450, (1.0, 0.72, 0.42))
add_light("LGT_Skuld_CryoCool", 'AREA', (65.0, 4.0, Z_MAIN + 5.2), 2400, (0.78, 0.92, 1.0), size=8.0)
add_light("LGT_Reactor_Core", 'POINT', (24.0, -14.0, Z_DEEP + 3.5), 2200, (0.20, 0.80, 1.0))
add_light("LGT_Oblivion_Vine", 'POINT', (8.5, -16.0, Z_ABYSS + 4.5), 1800, (0.14, 0.72, 0.55))

world = scene.world or bpy.data.worlds.new("ThreeNornsWorld")
scene.world = world
if hasattr(world, "use_nodes"):
    world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
if bg:
    bg.inputs[0].default_value = (0.04, 0.06, 0.10, 1.0)
    bg.inputs[1].default_value = 0.50

def add_tracked_cam(name, loc, target_loc, lens=24.0):
    tgt = bpy.data.objects.new(name + "_Target", None)
    tgt.location = target_loc
    col_cam_lgt.objects.link(tgt)
    cd = bpy.data.cameras.new(name)
    cd.lens = lens
    cd.clip_end = 600.0
    co = bpy.data.objects.new(name, cd)
    co.location = loc
    col_cam_lgt.objects.link(co)
    tr = co.constraints.new(type='TRACK_TO')
    tr.target = tgt
    tr.track_axis = 'TRACK_NEGATIVE_Z'
    tr.up_axis = 'UP_Y'
    return co

cam1 = add_tracked_cam("CAM_01_GeneBank_GlassEl",   (-11.0,  4.0, Z_MAIN + 6.0), ( 4.0,   4.0, Z_MAIN + 5.5), 24.0)
cam2 = add_tracked_cam("CAM_02_Tunnel13_OneWay",    ( 16.5,  4.0, Z_MAIN + 1.7), (42.0,   4.0, Z_MAIN + 1.7), 24.0)
cam3 = add_tracked_cam("CAM_03_Norton_CryoChamber", ( 57.2,  4.0, Z_MAIN + 2.2), (65.0,   4.0, Z_MAIN + 2.3), 24.0)
cam4 = add_tracked_cam("CAM_04_Subway_OutTunnel",   ( -2.0, -21.0, Z_MAIN + 2.2), (32.0, -32.0, Z_MAIN + 1.5), 24.0)
cam5 = add_tracked_cam("CAM_05_Oblivion_Well_Cavern",( 8.5,  -4.0, Z_ABYSS + 5.5),( 8.5, -18.0, Z_ABYSS + 0.2), 20.0)
cam6 = add_tracked_cam("CAM_06_Full_Subterranean_3D",( 18.0, -75.0, 26.0),        (12.0,  -4.0, -18.0),        28.0)

# 默认激活全地下蛛网 + 冰窖 3/4 轴测鸟瞰机位
scene.camera = cam6

for eng in ('BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE', 'CYCLES'):
    try:
        scene.render.engine = eng
        break
    except TypeError:
        pass
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080

for area in bpy.context.screen.areas:
    if area.type == 'VIEW_3D':
        for space in area.spaces:
            if space.type == 'VIEW_3D':
                space.region_3d.view_perspective = 'CAMERA'
