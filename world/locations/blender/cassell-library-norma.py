# -*- coding: utf-8 -*-
import bpy
import bmesh
import math
import random
from mathutils import Vector, Matrix

random.seed(13)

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

# 分层大纲集合（支持地上、地下分层剖切）
col_site     = make_col("01_Site_Ground_Toggle")           # 隐藏此集合可透视山体地下的九道门与诺玛主机层
col_roof     = make_col("02_Roofs_Skylight_Toggle")        # 隐藏此集合可俯瞰一层大堂、顶楼古籍区与巴洛克走廊
col_shell    = make_col("03_Library_Shell_And_Lobby")
col_hall     = make_col("04_Main_Hall_Interior")
col_upper    = make_col("05_Upper_AncientTexts_Control")
col_baroque  = make_col("06_Baroque_Corridor_IceShaft")
col_ug_cap   = make_col("07A_Underground_Ceiling_Toggle")  # 隐藏此集合可俯瞰九道门红外甬道与诺玛主机内部
col_ug_norma = make_col("07B_Underground_Norma_NineDoors")
col_cam_lgt  = make_col("08_Lights_and_Cameras")

# ==============================================================================
# 1. 语义色块材质库（古典暖石木 + 赛博冷钢红光强反差）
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

mat_ground   = create_mat("M_CampusLawn",       (0.14, 0.17, 0.14, 1.0), 0.96)
mat_ext_st   = create_mat("M_ClassicalStone",   (0.38, 0.35, 0.31, 1.0), 0.92) # 典雅仿古石砌外墙
mat_roof     = create_mat("M_SlateRoof",        (0.16, 0.18, 0.21, 1.0), 0.88)
mat_marble   = create_mat("M_MarbleColumn",     (0.80, 0.78, 0.74, 1.0), 0.38) # 大理石列柱与巴洛克地板
mat_granite  = create_mat("M_PolishedGranite",  (0.18, 0.19, 0.20, 1.0), 0.22) # 光可鉴人的水磨花岗岩地砖
mat_cherry   = create_mat("M_Cherrywood",       (0.26, 0.09, 0.05, 1.0), 0.55) # 雕花樱桃木书架/长桌/大门
mat_burmese  = create_mat("M_BurmeseHardwood",  (0.12, 0.09, 0.08, 1.0), 0.45, 0.20) # 泛铁光泽缅甸硬木古籍架
mat_books    = create_mat("M_ReferenceBooks",   (0.32, 0.21, 0.12, 1.0), 0.88)
mat_lamp_grn = create_mat("M_GreenBankerLamp",  (0.06, 0.65, 0.24, 1.0), 0.25, 0.0, emit_strength=1.8) # 绿罩台灯
mat_gold     = create_mat("M_BrassAndGold",     (0.66, 0.52, 0.22, 1.0), 0.42, 0.45) # 黄铜铭牌/吊灯/画框
mat_skyglass = create_mat("M_StarrySkylight",   (0.18, 0.34, 0.62, 1.0), 0.20, 0.0, emit_strength=0.65, alpha=0.60)
mat_curtain  = create_mat("M_WhiteSheerCurtain",(0.92, 0.94, 0.97, 1.0), 0.85, 0.0, alpha=0.65) # 巴洛克长白纱帘
mat_screen   = create_mat("M_ControlScreen",    (0.28, 0.68, 0.96, 1.0), 0.25, 0.0, emit_strength=1.1) # 100英寸投影幕/地图
mat_coke     = create_mat("M_ColaVending",      (0.65, 0.08, 0.08, 1.0), 0.45) # 可乐售卖机
mat_ug_steel = create_mat("M_ArmoredSteel",     (0.11, 0.13, 0.16, 1.0), 0.55, 0.72) # 高压全金属甬道/重甲墙
mat_door_blk = create_mat("M_BlastDoorAlloy",   (0.18, 0.20, 0.23, 1.0), 0.48, 0.80) # 20cm厚金属防护门与锁舌
mat_laser    = create_mat("M_InfraredLaser",    (1.00, 0.06, 0.06, 1.0), 0.15, 0.0, emit_strength=4.5) # 红外激光网与红警灯
mat_server   = create_mat("M_NormaBladeRack",   (0.05, 0.06, 0.08, 1.0), 0.40, 0.60) # 诺玛黑色刀锋主机柜
mat_led_cyan = create_mat("M_NormaCyanLED",     (0.12, 0.82, 1.00, 1.0), 0.15, 0.0, emit_strength=3.2) # 诺玛/EVA数据灯
mat_led_grn  = create_mat("M_GreenStatusLED",   (0.10, 0.92, 0.32, 1.0), 0.15, 0.0, emit_strength=2.4)
mat_ocean    = create_mat("M_OceanGeneBank",    (0.06, 0.36, 0.58, 1.0), 0.18, 0.0, emit_strength=0.45, alpha=0.45)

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

def add_cyl(bm, cx, cy, cz, r1, r2, depth, segs=20, rot=(0.0, 0.0, 0.0)):
    rot_m = Matrix.Rotation(rot[2], 4, 'Z') @ Matrix.Rotation(rot[1], 4, 'Y') @ Matrix.Rotation(rot[0], 4, 'X')
    m = Matrix.Translation((cx, cy, cz)) @ rot_m
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs, radius1=r1, radius2=r2, depth=depth, matrix=m)

def add_rod(bm, p0, p1, radius=0.015, segs=6):
    """在两点间生成一根圆柱细杆（用于红外激光网或扶手）"""
    v0, v1 = Vector(p0), Vector(p1)
    d = v1 - v0
    length = d.length
    if length < 1e-4:
        return
    rot_m = d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
    m = Matrix.Translation((v0 + v1) * 0.5) @ rot_m
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs, radius1=radius, radius2=radius, depth=length, matrix=m)

def add_wall_x(bm, x0, x1, y, thick, z0, z1, openings=None):
    openings = sorted(openings or [], key=lambda o: o[0])
    cur = x0
    for ox0, ox1, oz0, oz1 in openings:
        if ox0 > cur:
            add_box(bm, (cur + ox0) * 0.5, y, (z0 + z1) * 0.5, ox0 - cur, thick, z1 - z0)
        if oz0 > z0:
            add_box(bm, (ox0 + ox1) * 0.5, y, (z0 + oz0) * 0.5, ox1 - ox0, thick, oz0 - z0)
        if oz1 < z1:
            add_box(bm, (ox0 + ox1) * 0.5, y, (oz1 + z1) * 0.5, ox1 - ox0, thick, z1 - oz1)
        cur = ox1
    if x1 > cur:
        add_box(bm, (cur + x1) * 0.5, y, (z0 + z1) * 0.5, x1 - cur, thick, z1 - z0)

def add_wall_y(bm, x, y0, y1, thick, z0, z1, openings=None):
    openings = sorted(openings or [], key=lambda o: o[0])
    cur = y0
    for oy0, oy1, oz0, oz1 in openings:
        if oy0 > cur:
            add_box(bm, x, (cur + oy0) * 0.5, (z0 + z1) * 0.5, thick, oy0 - cur, z1 - z0)
        if oz0 > z0:
            add_box(bm, x, (oy0 + oy1) * 0.5, (z0 + oz0) * 0.5, thick, oy1 - oy0, oz0 - z0)
        if oz1 < z1:
            add_box(bm, x, (oy0 + oy1) * 0.5, (oz1 + z1) * 0.5, thick, oy1 - oy0, z1 - oz1)
        cur = oy1
    if y1 > cur:
        add_box(bm, x, (cur + y1) * 0.5, (z0 + z1) * 0.5, thick, y1 - cur, z1 - z0)

def add_barrel_vault(bm, cx, y0, y1, r_in, r_out, z_spring, segs=16, height_scale=0.65):
    """沿 Y 轴拉出一段镂空拱顶（用于星空拼花玻璃顶与巴洛克长廊穹顶）"""
    for i in range(segs):
        a0 = (i / segs) * math.pi
        a1 = ((i + 1) / segs) * math.pi
        c0, s0 = math.cos(a0), math.sin(a0)
        c1, s1 = math.cos(a1), math.sin(a1)
        v = [
            bm.verts.new((cx + r_in  * c0, y0, z_spring + r_in  * s0 * height_scale)),
            bm.verts.new((cx + r_out * c0, y0, z_spring + r_out * s0 * height_scale)),
            bm.verts.new((cx + r_out * c1, y0, z_spring + r_out * s1 * height_scale)),
            bm.verts.new((cx + r_in  * c1, y0, z_spring + r_in  * s1 * height_scale)),
            bm.verts.new((cx + r_in  * c0, y1, z_spring + r_in  * s0 * height_scale)),
            bm.verts.new((cx + r_out * c0, y1, z_spring + r_out * s0 * height_scale)),
            bm.verts.new((cx + r_out * c1, y1, z_spring + r_out * s1 * height_scale)),
            bm.verts.new((cx + r_in  * c1, y1, z_spring + r_in  * s1 * height_scale)),
        ]
        for f in [(0,1,2,3), (7,6,5,4), (1,5,6,2), (3,7,4,0), (0,4,5,1), (2,6,7,3)]:
            bm.faces.new([v[k] for k in f])

# 关键标高定义（1 单位 = 1 米）
F1_Z    = 0.60   # 地上室内地坪标高（高出草坪 0.6m 三级石阶）
HALL_H  = 10.00  # 十米挑高主大堂垂直墙高（顶标高 Z = 10.60）
F2_Z    = 6.00   # 北翼二层顶楼古籍区与控制室楼板标高
UG_Z    = -14.00 # 地下诺玛九道门主机层走道地坪标高

# ==============================================================================
# 3. 场地地面（放入 01_Site_Ground_Toggle，隐藏即可无遮挡俯视地下主机层）
# ==============================================================================
bm = bmesh.new()
add_box(bm, 4.0, 0.0, -0.25, 130.0, 130.0, 0.50)
finish_bm("Campus_Ground_Plane", bm, col_site, mat_ground)

# ==============================================================================
# 4. 区域 L1 / L2 / L4：古典外墙外壳、南向柱廊、壁炉烟道、北侧地图与电梯大厅
# ==============================================================================
bm_ext = bmesh.new()
# 全建筑地上基座台座（留出垂直电梯井贯通孔，不封死主电梯与冰窖电梯）
add_box(bm_ext,  0.0,   0.0, F1_Z * 0.5, 25.0, 36.8, F1_Z)      # 主大堂台座
add_box(bm_ext, -3.5,  22.0, F1_Z * 0.5, 18.0,  8.6, F1_Z)      # 北厅西半台座
add_box(bm_ext,  9.2,  22.0, F1_Z * 0.5,  6.8,  8.6, F1_Z)      # 北厅东楼梯台座
add_box(bm_ext,  0.0, -20.5, F1_Z * 0.5, 14.0,  5.2, F1_Z)      # 南柱廊台座
add_box(bm_ext, 15.6,   3.0, F1_Z * 0.5,  6.8, 43.2, F1_Z)      # 巴洛克走廊台座

# L1 南向主入口三阶石阶与古典柱廊（6 根爱奥尼克式大理石柱另建）
for st in range(3):
    add_box(bm_ext, 0.0, -23.3 - st * 0.55, 0.1 + (2 - st) * 0.2, 13.0 + st * 0.8, 0.60, 0.20)
add_box(bm_ext, 0.0, -20.5, 7.2, 14.4, 5.4, 0.90)               # 门廊檐口

# L2 主大堂外墙（X = ±12.0, Y = -18.0 ~ +18.0, Z = 0.6 ~ 10.6）
# 南墙：留出宽 4.2m 宏伟主入口大门洞
add_wall_x(bm_ext, -12.2, 12.2, -18.0, 0.70, F1_Z, F1_Z + HALL_H, openings=[(-2.1, 2.1, F1_Z, F1_Z + 5.2)])
# 西墙：开 5 扇高大古典窗，中段留壁炉实墙
west_wins = [(-14.5, -12.0, F1_Z + 1.8, 8.8), (-8.5, -6.0, F1_Z + 1.8, 8.8),
             (6.0, 8.5, F1_Z + 1.8, 8.8), (12.0, 14.5, F1_Z + 1.8, 8.8)]
add_wall_y(bm_ext, -12.0, -18.0, 26.0, 0.70, F1_Z, F1_Z + HALL_H, openings=west_wins)
# 东墙（主大堂与巴洛克走廊之间隔墙）：在北厅段(Y=20.0~23.0)留出通往巴洛克走廊的高大拱门
add_wall_y(bm_ext,  12.0, -18.0, 26.0, 0.70, F1_Z, F1_Z + HALL_H, openings=[(20.0, 23.0, F1_Z, F1_Z + 4.8)])
# 主大堂与北侧电梯地图厅隔墙（Y = +18.0）：正中留雕花樱桃木双开门洞(X=-2.0~+2.0)
add_wall_x(bm_ext, -12.0, 12.0, 18.0, 0.65, F1_Z, F1_Z + HALL_H, openings=[(-2.0, 2.0, F1_Z, F1_Z + 4.4)])
# 北端外墙（Y = +26.0）：二层古籍区与控制室高窗
north_wins = [(-9.5, -7.0, F2_Z + 1.4, 9.8), (-4.5, -2.0, F2_Z + 1.4, 9.8),
              (2.0, 4.5, F2_Z + 1.4, 9.8), (7.0, 9.5, F2_Z + 1.4, 9.8)]
add_wall_x(bm_ext, -12.2, 12.2, 26.0, 0.70, F1_Z, F1_Z + HALL_H, openings=north_wins)

# 西/东两侧古典壁炉与直通屋顶的烟道（13号曾由此钻出屋顶潜入图书馆！）
for side in (-1, 1):
    fx = side * 11.45
    add_box(bm_ext, fx, 0.0, F1_Z + 1.2, 1.1, 3.2, 2.4)          # 壁炉主体
    add_box(bm_ext, fx, 0.0, F1_Z + 6.8, 0.9, 1.8, 9.2)          # 烟道竖井直抵屋顶上方

# L4 北厅主电梯井（X = 2.6 ~ 5.8, Y = 22.4 ~ 25.6，贯通地下主机层至二层顶楼）
add_wall_y(bm_ext, 2.6, 22.4, 25.6, 0.35, UG_Z, F1_Z + HALL_H)
add_wall_y(bm_ext, 5.8, 22.4, 25.6, 0.35, UG_Z, F1_Z + HALL_H)
add_wall_x(bm_ext, 2.6, 5.8, 25.6, 0.35, UG_Z, F1_Z + HALL_H)
# 电梯前壁：在地下主机层、一层大堂、二层顶楼三处分别留出门洞
add_wall_x(bm_ext, 2.6, 5.8, 22.4, 0.35, UG_Z, F1_Z + HALL_H, openings=[
    (3.3, 5.1, UG_Z, UG_Z + 2.8),
    (3.3, 5.1, F1_Z, F1_Z + 2.8),
    (3.3, 5.1, F2_Z, F2_Z + 2.8),
])

# L4 北厅楼梯间（双跑石梯从一层 Z=0.6 升至二层古籍与控制层 Z=6.0）
for s in range(12):
    add_box(bm_ext, 7.6, 19.2 + s * 0.40, F1_Z + (s + 0.5) * 0.225, 1.55, 0.42, 0.24)
    add_box(bm_ext, 9.6, 23.6 - s * 0.40, 3.30 + (s + 0.5) * 0.225, 1.55, 0.42, 0.24)
add_box(bm_ext, 8.6, 24.7, 3.22, 3.6, 1.4, 0.20)                # 中间休息平台

finish_bm("Library_Main_Classical_Shell", bm_ext, col_shell, mat_ext_st)

# 水磨花岗岩正厅地面与北厅地面
bm = bmesh.new()
add_box(bm, 0.0,  0.0, F1_Z + 0.02, 23.4, 35.6, 0.04)
add_box(bm, -3.5, 22.0, F1_Z + 0.02, 17.0, 7.6, 0.04)
add_box(bm,  8.8, 22.0, F1_Z + 0.02,  6.2, 7.6, 0.04)
finish_bm("Polished_Granite_Floor", bm, col_shell, mat_granite)

# 屋顶体系（放入 02_Roofs_Skylight_Toggle，方便一键隐藏俯瞰内部）
bm_r = bmesh.new()
# 西/东侧翼屋面（夹持中央 10m 宽星空拼花玻璃拱顶）
add_box(bm_r, -8.8, 0.0, F1_Z + HALL_H + 0.35, 7.2, 36.8, 0.70)
add_box(bm_r,  8.8, 0.0, F1_Z + HALL_H + 0.35, 7.2, 36.8, 0.70)
# 北翼二层屋顶
add_box(bm_r,  0.0, 22.2, F1_Z + HALL_H + 0.35, 24.8, 8.8, 0.70)
# 南门廊三角山花顶
add_box(bm_r,  0.0, -20.5, 8.3, 13.6, 4.8, 1.3)
# 巴洛克走廊屋顶拱壳（X = 12.2 ~ 19.0）
add_barrel_vault(bm_r, 15.6, -18.2, 24.8, 3.1, 3.5, 7.6, segs=16, height_scale=0.60)
add_cyl(bm_r, 15.6, -21.2, 9.2, 3.8, 0.6, 2.4, segs=24) # 冰窖电梯圆塔尖顶
finish_bm("Library_Roofs_And_Baroque_Vault", bm_r, col_roof, mat_roof)

# 主大堂中央星空拼花玻璃拱顶（Z = 10.6 ~ 14.0）
bm_sky = bmesh.new()
add_barrel_vault(bm_sky, 0.0, -17.6, 17.6, 5.1, 5.25, F1_Z + HALL_H, segs=18, height_scale=0.65)
finish_bm("Starry_StainedGlass_Skylight", bm_sky, col_roof, mat_skyglass)

# ==============================================================================
# 5. 区域 L2 / L3 / L4 室内：大理石列柱、樱桃木书架、绿罩台灯、雕花樱桃木门、校园地图
# ==============================================================================
# 大理石列柱与券拱体系（南柱廊 6 根 + 主大堂两列各 7 根）
bm_col = bmesh.new()
for px in (-6.2, -3.8, -1.6, 1.6, 3.8, 6.2):
    add_cyl(bm_col, px, -22.6, F1_Z + 3.1, 0.42, 0.36, 6.2, segs=18)
for side in (-1, 1):
    cx = side * 5.2
    for ky in range(-15, 16, 5):
        add_box(bm_col, cx, ky, F1_Z + 0.35, 1.15, 1.15, 0.70)        # 方形柱础
        add_cyl(bm_col, cx, ky, F1_Z + 4.85, 0.44, 0.38, 8.30, segs=20) # 宏伟大理石柱身
        add_box(bm_col, cx, ky, F1_Z + 9.20, 1.25, 1.25, 0.45)        # 柱头
    # 沿柱列纵梁与横向跨拱肋（营造西斯廷教堂般券拱韵律）
    add_box(bm_col, cx, 0.0, F1_Z + 9.65, 0.75, 35.6, 0.70)
for ky in range(-15, 16, 5):
    add_box(bm_col, 0.0, ky, F1_Z + 9.75, 10.4, 0.45, 0.55)
finish_bm("Marble_Columns_And_Arches", bm_col, col_hall, mat_marble)

# 雕花樱桃木双开大门（Y = +18.0）+ 两翼樱桃木书架与阅览长桌
bm_ch = bmesh.new()
bm_bk = bmesh.new()
bm_lp = bmesh.new()
bm_gd = bmesh.new()

# 北端雕花樱桃木门（略留中缝与黄铜门环，契合古德里安与施耐德深夜开锁场景）
add_box(bm_ch, -0.98, 18.0, F1_Z + 2.15, 1.92, 0.16, 4.30)
add_box(bm_ch,  0.98, 18.0, F1_Z + 2.15, 1.92, 0.16, 4.30)
add_cyl(bm_gd, -0.22, 17.85, F1_Z + 1.25, 0.08, 0.08, 0.08, segs=12, rot=(math.pi / 2, 0, 0))
add_cyl(bm_gd,  0.22, 17.85, F1_Z + 1.25, 0.08, 0.08, 0.08, segs=12, rot=(math.pi / 2, 0, 0))

# 东西两翼对称樱桃木书架阵列（各 6 组双面书架 + 4 组长阅览桌配绿罩台灯）
SHELF_YS = [-15.2, -12.6, -5.0, -2.4, 5.2, 12.8]
TABLE_YS = [-9.0, 2.0, 9.0, 15.6]

for side in (-1, 1):
    sx = side * 8.6
    # 双面雕花樱桃木书架（高 3.6m，长 4.8m）
    for sy in SHELF_YS:
        add_box(bm_ch, sx, sy, F1_Z + 1.80, 4.8, 0.72, 3.60)
        # 端头黄铜分类铭牌
        add_box(bm_gd, side * 6.18, sy, F1_Z + 3.25, 0.06, 0.45, 0.22)
        # 书架层内参考书体块
        for tier in range(6):
            add_box(bm_bk, sx, sy, F1_Z + 0.42 + tier * 0.54, 4.5, 0.78, 0.34)

    # 宽阔樱桃木阅览长桌（每桌配 3 盏经典绿罩台灯 + 两侧木椅）
    for ty in TABLE_YS:
        add_box(bm_ch, sx, ty, F1_Z + 0.78, 4.4, 1.45, 0.09)
        for lx in (-1.8, 1.8):
            add_box(bm_ch, sx + lx, ty, F1_Z + 0.38, 0.14, 1.15, 0.74)
        # 两侧 4 把阅览椅
        for chair_side in (-1, 1):
            for kx in (-1.4, -0.45, 0.45, 1.4):
                add_box(bm_ch, sx + kx, ty + chair_side * 1.02, F1_Z + 0.24, 0.46, 0.46, 0.46)
                add_box(bm_ch, sx + kx, ty + chair_side * 1.24, F1_Z + 0.62, 0.46, 0.08, 0.72)
        # 清一色绿罩台灯（灯杆 + 发光翡翠绿灯罩）
        for lx in (-1.35, 0.0, 1.35):
            add_cyl(bm_gd, sx + lx, ty, F1_Z + 0.96, 0.06, 0.02, 0.32, segs=10)
            add_box(bm_lp, sx + lx, ty, F1_Z + 1.16, 0.32, 0.20, 0.14)

# 大厅中央上方 5 盏大型水晶吊灯 + 沿墙暖黄铁壁灯
for dy in (-12.5, -6.2, 0.0, 6.2, 12.5):
    add_cyl(bm_gd, 0.0, dy, 11.4, 0.05, 0.05, 4.2, segs=8)
    add_cyl(bm_gd, 0.0, dy, 9.1, 1.45, 0.35, 1.35, segs=16)

finish_bm("Cherrywood_Doors_Shelves_Tables", bm_ch, col_hall, mat_cherry)
finish_bm("Library_Reference_Books", bm_bk, col_hall, mat_books)
finish_bm("Green_Banker_Lamps", bm_lp, col_hall, mat_lamp_grn)
finish_bm("Brass_Plaques_And_Chandeliers", bm_gd, col_hall, mat_gold)

# L4 电梯厅彩蛋道具：完整校园与地下通道发光地图架 + 可乐自动售卖机（13号同款）
bm_map = bmesh.new()
add_box(bm_map, -5.2, 24.8, F1_Z + 1.55, 2.8, 0.14, 1.85)
finish_bm("Campus_Underground_Map_Board", bm_map, col_hall, mat_screen)

bm_ck = bmesh.new()
add_box(bm_ck, -8.5, 24.8, F1_Z + 1.05, 1.15, 0.85, 2.10)
finish_bm("Cola_Vending_Machine", bm_ck, col_hall, mat_coke)

# ==============================================================================
# 6. 区域 L5：顶楼古籍区（缅甸硬木通顶书架 + 《冰海残卷》）与图书馆控制室（Z = 6.0m）
# ==============================================================================
bm_u_flr = bmesh.new()
# 二层楼板（避开主电梯井 X=2.6~5.8, Y=22.4~25.6 与楼梯井 X=6.8~10.8）
add_box(bm_u_flr, -4.6, 22.0, F2_Z - 0.12, 14.4, 7.6, 0.24)     # 古籍区 + 控制室西楼板
add_box(bm_u_flr,  4.2, 20.2, F2_Z - 0.12,  3.6, 4.2, 0.24)     # 电梯前走廊
# 古籍区与控制室中隔墙（X = -1.2，留门洞）
add_wall_y(bm_u_flr, -1.2, 18.2, 25.6, 0.30, F2_Z, F1_Z + HALL_H, openings=[(19.5, 21.0, F2_Z, F2_Z + 2.6)])
finish_bm("Upper_Floor_Slab_And_Divider", bm_u_flr, col_upper, mat_ext_st)

# 古籍区（X = -11.5 ~ -1.5）：顶天立地缅甸硬木书架 + 滑动梯子
bm_bh = bmesh.new()
for kx in (-10.2, -7.8, -5.4, -3.0):
    add_box(bm_bh, kx, 22.8, F2_Z + 2.25, 0.65, 5.2, 4.50)      # 泛铁光泽通顶古籍架
# 古德里安站过的木梯（斜靠在书架上）
add_rod(bm_bh, (-7.1, 22.0, F2_Z), (-7.4, 22.0, F2_Z + 3.6), 0.035)
add_rod(bm_bh, (-7.1, 22.6, F2_Z), (-7.4, 22.6, F2_Z + 3.6), 0.035)
for step_i in range(10):
    t = (step_i + 0.5) / 10.0
    add_rod(bm_bh, (-7.1 - 0.3 * t, 22.0, F2_Z + 3.6 * t), (-7.1 - 0.3 * t, 22.6, F2_Z + 3.6 * t), 0.022)
# 控制室弧形指挥台 + 滑开的两侧柚木遮挡书架
add_box(bm_bh, 0.6, 20.6, F2_Z + 0.45, 2.8, 0.90, 0.90)
finish_bm("AncientTexts_BurmeseShelves_And_Ladder", bm_bh, col_upper, mat_burmese)

# 控制室 100 英寸巨型大屏幕（显示全校警戒光点）
bm_sc = bmesh.new()
add_box(bm_sc, 0.6, 25.4, F2_Z + 2.25, 2.6, 0.10, 1.50)
finish_bm("ControlRoom_100Inch_Screen", bm_sc, col_upper, mat_screen)

# ==============================================================================
# 7. 区域 L6：东翼巴洛克走廊（白纱帘、文艺复兴画作、冰窖直达深井与海洋基因库）
# ==============================================================================
bm_bar = bmesh.new()
# 走廊东外墙（X = 18.8，开 7 扇高大拱窗）
bar_wins = [(-15.5 + k * 5.8, -13.1 + k * 5.8, F1_Z + 0.8, 6.8) for k in range(7)]
add_wall_y(bm_bar, 18.8, -18.0, 24.5, 0.60, F1_Z, 7.8, openings=bar_wins)
add_wall_x(bm_bar, 12.0, 19.0,  24.5, 0.60, F1_Z, 7.8)          # 北封墙
# 南端通向冰窖电梯圆厅的拱门墙（Y = -18.0）
add_wall_x(bm_bar, 12.0, 19.0, -18.0, 0.60, F1_Z, 7.8, openings=[(14.2, 17.0, F1_Z, F1_Z + 4.2)])
finish_bm("Baroque_Corridor_OuterWall", bm_bar, col_baroque, mat_ext_st)

# 巴洛克镜面大理石地板与两侧精美立柱
bm_bm = bmesh.new()
add_box(bm_bm, 15.6, 3.2, F1_Z + 0.02, 6.2, 42.2, 0.04)
for side_x in (12.8, 18.1):
    for py in range(-16, 24, 5):
        add_cyl(bm_bm, side_x, py, F1_Z + 3.4, 0.30, 0.26, 6.8, segs=16)
finish_bm("Baroque_Marble_Floor_And_Columns", bm_bm, col_baroque, mat_marble)

# 随夜风飘荡的 7 组长白纱帘 + 西墙 7 幅文艺复兴大师金框油画
bm_cur = bmesh.new()
bm_art = bmesh.new()
for k in range(7):
    wy = -14.3 + k * 5.8
    # 每扇高窗两侧垂落长白纱帘（略带微风倾角）
    add_box(bm_cur, 18.35, wy - 0.95, F1_Z + 3.2, 0.14, 0.55, 6.1, rot_z=math.radians(8))
    add_box(bm_cur, 18.35, wy + 0.95, F1_Z + 3.2, 0.14, 0.55, 6.1, rot_z=math.radians(-10))
    # 西墙文艺复兴大师油画框
    add_box(bm_art, 12.48, wy, F1_Z + 2.8, 0.12, 1.85, 2.35)
finish_bm("Baroque_White_Sheer_Curtains", bm_cur, col_baroque, mat_curtain)
finish_bm("Baroque_Renaissance_Paintings", bm_art, col_baroque, mat_gold)

# 走廊尽头：冰窖直达深井圆塔（中心 15.6, -21.2，垂直下探至 Z = -26m 海洋动物基因库）
bm_ice = bmesh.new()
for s in range(24):
    a0, a1 = math.radians(s * 15), math.radians((s + 1) * 15)
    mid_deg = s * 15 + 7.5
    # 北侧留电梯门洞（70°~110°）
    z_start = F1_Z + 3.6 if (70 <= mid_deg <= 110) else -26.0
    c0, s0, c1, s1 = math.cos(a0), math.sin(a0), math.cos(a1), math.sin(a1)
    r_i, r_o = 2.6, 3.2
    cx, cy = 15.6, -21.2
    v = [
        bm_ice.verts.new((cx + r_i * c0, cy + r_i * s0, z_start)),
        bm_ice.verts.new((cx + r_o * c0, cy + r_o * s0, z_start)),
        bm_ice.verts.new((cx + r_o * c1, cy + r_o * s1, z_start)),
        bm_ice.verts.new((cx + r_i * c1, cy + r_i * s1, z_start)),
        bm_ice.verts.new((cx + r_i * c0, cy + r_i * s0, 8.2)),
        bm_ice.verts.new((cx + r_o * c0, cy + r_o * s0, 8.2)),
        bm_ice.verts.new((cx + r_o * c1, cy + r_o * s1, 8.2)),
        bm_ice.verts.new((cx + r_i * c1, cy + r_i * s1, 8.2)),
    ]
    for f in [(0,3,2,1), (4,5,6,7), (1,2,6,5), (3,0,4,7), (0,1,5,4), (2,3,7,6)]:
        bm_ice.faces.new([v[k] for k in f])
# 透明电梯轿厢（正悬停在一层）
add_box(bm_ice, 15.6, -21.2, F1_Z + 1.4, 2.2, 2.2, 2.8)
finish_bm("Ice_Cellar_Direct_Elevator_Shaft", bm_ice, col_baroque, mat_ug_steel)

# 电梯深井底端衔接的“海洋动物基因库”碧蓝海水横向玻璃滑道示意段（Z = -26m ~ -20m）
bm_oc = bmesh.new()
add_box(bm_oc, 24.5, -21.2, -23.0, 14.0, 7.5, 6.0)
finish_bm("Ocean_GeneBank_Aquarium_Stub", bm_oc, col_baroque, mat_ocean)

# ==============================================================================
# 8. 地下诺玛九道门主机层（Z = -14.0m，顶板单独放入 07A_Underground_Ceiling_Toggle）
# ==============================================================================
bm_ug = bmesh.new()
bm_ug_top = bmesh.new()

# 地下生物识别入口前厅（X = -2.8 ~ 6.4, Y = 19.0 ~ 25.8, Z = -14.0 ~ -9.6）
add_box(bm_ug,     1.8, 22.4, UG_Z - 0.15, 9.6, 7.2, 0.30)      # 前厅钢地板
add_box(bm_ug_top, 1.8, 22.4, UG_Z + 4.45, 9.6, 7.2, 0.30)      # 前厅顶板（可隐藏）
add_wall_x(bm_ug, -2.8, 6.4, 25.8, 0.50, UG_Z, UG_Z + 4.4)
add_wall_y(bm_ug, -2.8, 19.0, 25.8, 0.50, UG_Z, UG_Z + 4.4)
add_wall_y(bm_ug,  6.4, 19.0, 25.8, 0.50, UG_Z, UG_Z + 4.4)
add_wall_x(bm_ug, -2.8, 6.4, 19.0, 0.60, UG_Z, UG_Z + 4.4, openings=[(-1.8, 1.8, UG_Z, UG_Z + 3.4)])

# 九道门高压全金属甬道（X = -2.2 ~ +2.2, Y = -18.5 ~ +19.0，长 37.5m）
add_box(bm_ug,     0.0, 0.25, UG_Z - 0.15, 5.2, 38.0, 0.30)     # 全金属导电地板
add_box(bm_ug_top, 0.0, 0.25, UG_Z + 4.45, 5.2, 38.0, 0.30)     # 全金属导电顶板（可隐藏）
add_wall_y(bm_ug, -2.35, -18.5, 19.0, 0.50, UG_Z, UG_Z + 4.4)   # 西高压金属壁
add_wall_y(bm_ug,  2.35, -18.5, 19.0, 0.50, UG_Z, UG_Z + 4.4)   # 东高压金属壁

# 八边形多层诺玛中央主机室（中心 0, -28.0，半径 10.5m，从 Z=-22.0 直冲至 Z=-7.2，共 14.8m 巨型机房深井！）
OCT_R_IN, OCT_R_OUT = 9.8, 10.6
OCT_CX, OCT_CY = 0.0, -28.0
for k in range(8):
    a0 = math.radians(k * 45 + 22.5)
    a1 = math.radians((k + 1) * 45 + 22.5)
    # 第 1 段面向正北（接九道门甬道），第 5 段面向正南（接三女神 13 号通道）
    c0, s0, c1, s1 = math.cos(a0), math.sin(a0), math.cos(a1), math.sin(a1)
    # 下层深渊井壁（Z = -22.0 ~ -14.0）与上层井壁（Z = -10.5 ~ -7.2）始终封闭
    for zb, zt in [(-22.0, UG_Z), (UG_Z + 3.5, -7.2)]:
        v = [
            bm_ug.verts.new((OCT_CX + OCT_R_IN  * c0, OCT_CY + OCT_R_IN  * s0, zb)),
            bm_ug.verts.new((OCT_CX + OCT_R_OUT * c0, OCT_CY + OCT_R_OUT * s0, zb)),
            bm_ug.verts.new((OCT_CX + OCT_R_OUT * c1, OCT_CY + OCT_R_OUT * s1, zb)),
            bm_ug.verts.new((OCT_CX + OCT_R_IN  * c1, OCT_CY + OCT_R_IN  * s1, zb)),
            bm_ug.verts.new((OCT_CX + OCT_R_IN  * c0, OCT_CY + OCT_R_IN  * s0, zt)),
            bm_ug.verts.new((OCT_CX + OCT_R_OUT * c0, OCT_CY + OCT_R_OUT * s0, zt)),
            bm_ug.verts.new((OCT_CX + OCT_R_OUT * c1, OCT_CY + OCT_R_OUT * s1, zt)),
            bm_ug.verts.new((OCT_CX + OCT_R_IN  * c1, OCT_CY + OCT_R_IN  * s1, zt)),
        ]
        for f in [(0,3,2,1), (4,5,6,7), (1,2,6,5), (3,0,4,7), (0,1,5,4), (2,3,7,6)]:
            bm_ug.faces.new([v[j] for j in f])
    # 中层（Z = -14.0 ~ -10.5）：南北两面留通道洞口，其余 6 面封实
    if k not in (1, 5):
        v = [
            bm_ug.verts.new((OCT_CX + OCT_R_IN  * c0, OCT_CY + OCT_R_IN  * s0, UG_Z)),
            bm_ug.verts.new((OCT_CX + OCT_R_OUT * c0, OCT_CY + OCT_R_OUT * s0, UG_Z)),
            bm_ug.verts.new((OCT_CX + OCT_R_OUT * c1, OCT_CY + OCT_R_OUT * s1, UG_Z)),
            bm_ug.verts.new((OCT_CX + OCT_R_IN  * c1, OCT_CY + OCT_R_IN  * s1, UG_Z)),
            bm_ug.verts.new((OCT_CX + OCT_R_IN  * c0, OCT_CY + OCT_R_IN  * s0, UG_Z + 3.5)),
            bm_ug.verts.new((OCT_CX + OCT_R_OUT * c0, OCT_CY + OCT_R_OUT * s0, UG_Z + 3.5)),
            bm_ug.verts.new((OCT_CX + OCT_R_OUT * c1, OCT_CY + OCT_R_OUT * s1, UG_Z + 3.5)),
            bm_ug.verts.new((OCT_CX + OCT_R_IN  * c1, OCT_CY + OCT_R_IN  * s1, UG_Z + 3.5)),
        ]
        for f in [(0,3,2,1), (4,5,6,7), (1,2,6,5), (3,0,4,7), (0,1,5,4), (2,3,7,6)]:
            bm_ug.faces.new([v[j] for j in f])

# 主机室底层底板、中央钢格栅十字天桥与环形走道（Z = -14.0）、顶板（放入可隐藏集合）
add_cyl(bm_ug, OCT_CX, OCT_CY, -22.2, 10.6, 10.6, 0.4, segs=8, rot=(0, 0, math.radians(22.5)))
add_cyl(bm_ug_top, OCT_CX, OCT_CY, -7.0, 10.6, 10.6, 0.4, segs=8, rot=(0, 0, math.radians(22.5)))
add_box(bm_ug, 0.0, -28.0, UG_Z - 0.12, 3.0, 19.6, 0.24)        # 南北主检修天桥
add_box(bm_ug, 0.0, -28.0, UG_Z - 0.12, 18.8, 2.4, 0.24)        # 东西检修天桥
add_cyl(bm_ug, 0.0, -28.0, UG_Z - 0.12, 4.2, 4.2, 0.28, segs=24)# 中央核心平台

# 南端三女神 13 号通道接口示意段（Y = -37.2 ~ -45.0）
add_box(bm_ug,     0.0, -41.5, UG_Z - 0.15, 4.4, 9.0, 0.30)
add_box(bm_ug_top, 0.0, -41.5, UG_Z + 3.85, 4.4, 9.0, 0.30)
add_wall_y(bm_ug, -2.0, -46.0, -37.2, 0.40, UG_Z, UG_Z + 3.8)
add_wall_y(bm_ug,  2.0, -46.0, -37.2, 0.40, UG_Z, UG_Z + 3.8)

finish_bm("Underground_Armored_Shell_And_Bridges", bm_ug, col_ug_norma, mat_ug_steel)
finish_bm("Underground_Removable_Ceilings", bm_ug_top, col_ug_cap, mat_ug_steel)

# --- 九道 20cm 厚重金属防护门阵列（Y = +17.0 至 -15.0，每隔 4m 一道，共 9 道！）---
bm_doors = bmesh.new()
bm_laser = bmesh.new()
bm_grn   = bmesh.new()

# 生物识别终端柱（眼膜/声纹/指纹 + 黑卡槽）
add_box(bm_doors, -1.95, 19.55, UG_Z + 0.72, 0.38, 0.38, 1.44)
add_box(bm_grn,   -1.95, 19.75, UG_Z + 1.25, 0.22, 0.05, 0.28)

DOOR_YS = [17.0 - i * 4.0 for i in range(9)]  # 精确 9 道金属门！
for idx, dy in enumerate(DOOR_YS):
    # 重型装甲门框（顶梁 + 左右厚钢柱）
    add_box(bm_doors, -1.75, dy, UG_Z + 2.15, 0.72, 0.55, 4.30)
    add_box(bm_doors,  1.75, dy, UG_Z + 2.15, 0.72, 0.55, 4.30)
    add_box(bm_doors,  0.00, dy, UG_Z + 3.85, 4.20, 0.55, 0.90)
    # 20cm 厚对开合金防护门扇（呈微开/已解锁半退入状态，方便镜位纵深一眼望穿 9 道门！）
    add_box(bm_doors, -1.38, dy, UG_Z + 1.70, 0.70, 0.24, 3.40)
    add_box(bm_doors,  1.38, dy, UG_Z + 1.70, 0.70, 0.24, 3.40)
    # 门扇侧缘可见的粗大圆柱机械锁舌（每侧 6 枚，共 12 枚手腕粗锁舌！）
    for bolt_k in range(6):
        bz = UG_Z + 0.45 + bolt_k * 0.50
        add_cyl(bm_doors, -0.96, dy, bz, 0.042, 0.042, 0.22, segs=8, rot=(0, math.pi / 2, 0))
        add_cyl(bm_doors,  0.96, dy, bz, 0.042, 0.042, 0.22, segs=8, rot=(0, math.pi / 2, 0))
    # 门顶警示灯（红色警灯）
    add_box(bm_laser, 0.0, dy + 0.28, UG_Z + 3.55, 0.48, 0.08, 0.14)

    # 每两道门之间布设：高密度交叉红外激光扫描网 + 两侧监控摄像头
    if idx < 8:
        y_mid = dy - 2.0
        # 交叉红色红外激光束（营造“密如荆棘丛，耗子也钻不过去”的视觉冲击）
        for lz in (UG_Z + 0.55, UG_Z + 1.15, UG_Z + 1.75, UG_Z + 2.35, UG_Z + 2.95):
            add_rod(bm_laser, (-2.05, y_mid + 0.8, lz), (2.05, y_mid - 0.8, lz + 0.22), 0.014)
            add_rod(bm_laser, (-2.05, y_mid - 0.8, lz + 0.22), (2.05, y_mid + 0.8, lz), 0.014)
        # 通道两侧顶部俯视监控摄像头
        for side_c in (-1, 1):
            add_box(bm_doors, side_c * 1.92, y_mid, UG_Z + 3.92, 0.28, 0.42, 0.22, rot_z=side_c * math.radians(-22))
            add_box(bm_laser, side_c * 1.82, y_mid + 0.18, UG_Z + 3.88, 0.05, 0.05, 0.05)

finish_bm("Nine_Armored_Blast_Doors_And_Cams", bm_doors, col_ug_norma, mat_door_blk)
finish_bm("Infrared_Laser_Grid_And_RedLights", bm_laser, col_ug_norma, mat_laser)
finish_bm("Biometric_Green_Indicators", bm_grn, col_ug_norma, mat_led_grn)

# --- 诺玛巨型多层中央主机阵列（地下一层直抵地下六层，高 13.5m 刀锋机柜方阵）---
bm_srv = bmesh.new()
bm_led = bmesh.new()

# 环绕八边形机房四周的 12 座 13 米高黑色刀锋处理器巨塔
for deg in (25, 55, 125, 155, 205, 235, 305, 335):
    rad = math.radians(deg)
    rx = OCT_CX + 7.2 * math.cos(rad)
    ry = OCT_CY + 7.2 * math.sin(rad)
    add_box(bm_srv, rx, ry, -14.8, 2.2, 1.35, 13.6, rot_z=rad + math.pi / 2)
    # 每座巨塔面向中心的多层发光数据条（高速闪烁指示灯带）
    ix = OCT_CX + 6.45 * math.cos(rad)
    iy = OCT_CY + 6.45 * math.sin(rad)
    for tier_z in range(-20, -8, 1):
        add_box(bm_led, ix, iy, tier_z + 0.2, 1.75, 0.06, 0.14, rot_z=rad + math.pi / 2)

# 中央核心量子/超级主机塔柱（Norma / EVA 觉醒核心）
add_cyl(bm_srv, OCT_CX, OCT_CY, -14.6, 1.65, 1.65, 13.8, segs=8)
for ring_z in range(-20, -8, 2):
    add_cyl(bm_led, OCT_CX, OCT_CY, ring_z, 1.78, 1.78, 0.16, segs=16)

# 核心平台前的半弧操作台与黑影转椅（还原“进入EVA人格激活程序”名场面）
add_box(bm_srv, 0.0, -25.4, UG_Z + 0.55, 2.4, 0.75, 1.10)
add_box(bm_led, 0.0, -25.4, UG_Z + 1.45, 2.1, 0.06, 0.85)       # 中央弧形大屏
add_cyl(bm_srv, 0.0, -24.2, UG_Z + 0.45, 0.35, 0.35, 0.90, segs=12) # 转椅占位

finish_bm("Norma_Central_Mainframe_Towers", bm_srv, col_ug_norma, mat_server)
finish_bm("Norma_EVA_Glowing_Data_Arrays", bm_led, col_ug_norma, mat_led_cyan)

# ==============================================================================
# 9. 分区电影级灯光系统与 6 组预设摄像机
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

# 室外月夜/暮光主光
add_light("LGT_Exterior_MoonSun", 'SUN', (28, -22, 42), 2.4, (0.76, 0.86, 1.0),
          (math.radians(52), math.radians(15), math.radians(-35)))
# 一层大堂：星空天顶冷蓝光 + 吊灯暖金光 + 绿台灯区补光
add_light("LGT_Hall_SkylightCool", 'AREA', (0.0, 0.0, 12.2), 2200, (0.62, 0.78, 1.0), (0, 0, 0), size=12.0)
for dy in (-10.0, 0.0, 10.0):
    add_light(f"LGT_Hall_Chandelier_{dy}", 'POINT', (0.0, dy, 8.2), 950, (1.0, 0.82, 0.54))
# 顶楼古籍区暖光
add_light("LGT_Upper_AncientTexts", 'POINT', (-6.0, 22.0, 9.2), 450, (1.0, 0.80, 0.50))
# 巴洛克走廊：东窗斜射月光 + 尽头电梯冷白光
add_light("LGT_Baroque_WindowMoon", 'AREA', (17.8, 2.0, 4.5), 1100, (0.70, 0.84, 1.0),
          (0, math.radians(-70), 0), size=10.0)
add_light("LGT_Baroque_IceElevator", 'POINT', (15.6, -19.5, 4.2), 550, (0.68, 0.90, 1.0))
# 地下九道门甬道：全程血红警灯冷峻光
for ly in (14.0, 2.0, -10.0):
    add_light(f"LGT_NineDoors_Red_{ly}", 'POINT', (0.0, ly, UG_Z + 3.2), 380, (1.0, 0.14, 0.12))
# 诺玛主机室：冰蓝数据核心强光
add_light("LGT_Norma_CoreCyan_Mid", 'POINT', (0.0, -28.0, UG_Z + 2.5), 1800, (0.20, 0.78, 1.0))
add_light("LGT_Norma_CoreCyan_Deep", 'POINT', (0.0, -28.0, -19.5), 1400, (0.14, 0.65, 1.0))

# 世界环境光
world = scene.world or bpy.data.worlds.new("LibraryWorld")
scene.world = world
if hasattr(world, "use_nodes"):
    world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
if bg:
    bg.inputs[0].default_value = (0.12, 0.16, 0.24, 1.0)
    bg.inputs[1].default_value = 0.65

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

cam1 = add_tracked_cam("CAM_01_Main_Hall_Nave",      ( 0.0, -16.5,  2.4), ( 0.0,  16.0,  5.6), 21.0)
cam2 = add_tracked_cam("CAM_02_Baroque_Corridor",    (15.6,  22.0,  2.2), (15.6, -20.0,  3.2), 24.0)
cam3 = add_tracked_cam("CAM_03_Norma_NineDoors",     ( 0.0,  20.2, UG_Z + 1.8), (0.0, -24.0, UG_Z + 1.8), 20.0)
cam4 = add_tracked_cam("CAM_04_Norma_Mainframe",     ( 3.2, -20.2, UG_Z + 1.6), (0.0, -29.0, UG_Z - 1.5), 20.0)
cam5 = add_tracked_cam("CAM_05_Upper_AncientTexts",  (-10.8, 19.2, F2_Z + 1.7), (-4.0, 23.2, F2_Z + 2.2), 24.0)
cam6 = add_tracked_cam("CAM_06_Full_Section_3DView", (54.0, -48.0, 32.0), ( 4.0,  -4.0, -4.0), 30.0)

# 默认激活 3/4 全楼剖切鸟瞰机位（隐藏 01 与 02 即可同时透视地上大堂与地下九道门主机层）
scene.camera = cam6

# 渲染引擎兼容（Blender 3.x / 4.2+ / 5.0+）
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
