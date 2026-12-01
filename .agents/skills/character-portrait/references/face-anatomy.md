# 脸部词库与可直接改用的提示词

## 一、骨相（决定"像不像一张具体的脸"）

- 脸型：鹅蛋脸 oval / 瓜子脸 heart-shaped / 方圆脸 square-round / 菱形脸 diamond / 长脸 oblong
- 颧骨：平缓 flat cheekbones / 微立体 softly defined / 高颧骨 high cheekbones
- 下颌：线条清晰利落 defined jawline / 圆润 soft jaw / 微方 slightly square jaw
- 额头：饱满 full forehead / 微凸 / 平直
- 眉骨：平缓 / 微凸 prominent brow ridge
- 下巴：微翘 slightly upturned chin / 圆钝 rounded / 尖 narrow

**写法要点**：一个角色只选 3–4 个骨相特征并固定，写太多反而平均化。

## 二、五官

**眼睛**（信息量最大，值得多写）
- 眼型：杏眼 almond / 桃花眼 peach-blossom / 丹凤眼 phoenix / 圆眼 round
- 眼角：内眼角尖锐 sharp inner corner / 圆钝 / 外眼角微微上扬 slight upturn
- 双眼皮：窄双 narrow double eyelid / 宽双 / 内双 / 单眼皮 monolid / 隐约的褶皱 subtle crease
- 卧蚕：明显的卧蚕 visible aegyo-sal
- 睫毛：根根分明 individual eyelashes / 自然卷翘
- 虹膜：深棕 / 灰蓝 / 琥珀；加 `crisp catchlight in the upper-left of the iris`（眼神光的唯一有效写法）
- 瞳孔：`round pupils, both looking at camera`

**鼻子**：鼻梁挺直 straight bridge / 微驼峰 slight bump / 小翘鼻 slightly upturned tip / 鼻翼窄 narrow alae / 鼻头圆润

**嘴**：唇峰清晰 defined cupid's bow / 唇部偏薄 thin lips / 饱满 full lips / 下唇略厚 / 人中短 short philtrum / 嘴角平直

**耳**：只在不被头发遮住时写；否则用构图避开（耳朵是最容易崩的部位之一）

## 三、皮肤与质感（治"塑料感"的关键段）

```
matte skin with visible pores, fine vellus hair on the cheek and jaw,
subtle subsurface scattering at the ear and nose, slight natural oil sheen on the nose bridge,
soft blush transitioning across the cheekbone, faint skin texture variation
```

对应负面词：`plastic skin, waxy skin, airbrushed, over-smoothed, poreless`

## 四、光线（决定五官有没有立体感）

| 光型 | 效果 | 写法 |
|---|---|---|
| 柔光箱 45° | 最稳、最像棚拍 | `single softbox key light 45° camera-left, 1:3 ratio` |
| 伦勃朗光 | 硬朗、男性/戏剧 | `Rembrandt lighting, triangle of light on the shadow-side cheek` |
| 侧逆光 | 氛围、发丝光 | `backlit rim light on hair, soft fill from the front` |
| 环形光 | 时尚、眼神光圆 | `ring light, round catchlight in both eyes` |
| 窗光 | 自然、柔和 | `large north-facing window as key, soft falloff` |

## 五、镜头（决定"照片感"）

```
85mm lens, f/2.0, focus on the eyes, shallow depth of field, eye-level angle
```
特写用 `135mm, f/2.8`；全身用 `50mm, f/4`（但全身别指望脸清楚，见 SKILL.md §2）。

## 六、画质段（放最后，别指望它救场）

```
film grain, subsurface scattering, RAW photo, natural color grading
```

## 七、三套可直接改用的完整提示词

### A. 中式写实女性（胸像母版）
```
bust portrait of a 24-year-old East Asian woman, head and shoulders filling 70% of the frame,
oval face, softly defined jawline, gently rounded cheekbones, full forehead,
straight nose with a slight bridge, short philtrum, defined cupid's bow,
narrow double eyelids, visible aegyo-sal, dark brown irises with a crisp catchlight in the upper-left,
individual eyelashes, matte skin with visible pores and fine vellus hair,
black hair tied back with a few loose strands,
plain grey studio backdrop,
single softbox key light 45° camera-left, 1:3 ratio, subtle rim light,
85mm lens, f/2.0, focus on the eyes, eye-level,
film grain, subsurface scattering, RAW photo
```

### B. 硬朗男性（半身）
```
half-body portrait of a 32-year-old man, waist-up, hands out of frame,
square jaw with a defined jawline, high cheekbones, prominent brow ridge, slightly square chin,
deep-set eyes, hooded eyelids, dark irises, straight nose with a slight bump,
thin lips, short stubble with visible individual hairs,
weathered skin with visible pores and fine lines around the eyes,
short dark hair, black turtleneck,
Rembrandt lighting with a triangle of light on the shadow-side cheek, dark background,
85mm lens, f/2.8, focus on the eyes,
film grain, subsurface scattering, RAW photo
```

### C. 二次元立绘（全身也成立，但脸要单独修）
```
full-body anime illustration of a young woman, standing, facing viewer,
oval face, large almond eyes with detailed iris highlights, narrow double eyelids,
small straight nose, small mouth with defined cupid's bow,
pale skin with soft blush, silver hair with individual strand separation,
white and navy school uniform with crisp fabric folds,
soft ambient light from the upper left, cool shadow tones,
clean line art, cel shading with subtle gradients, high resolution
```
二次元全身图的脸同样吃像素：要么画头顶到胸的"半身立绘"，要么出图后按 §5 单独重绘脸部。

## 八、通用负面词（复制即用）

```
plastic skin, waxy skin, airbrushed, over-smoothed, poreless, doll-like face, cgi render, 3d render,
blurry face, lowres, jpeg artifacts, deformed eyes, mismatched pupils, crossed eyes, asymmetric eyes,
fused eyelashes, extra teeth, deformed ears, extra fingers, bad hands, watermark, text, signature
```
