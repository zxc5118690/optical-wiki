# 結構光概論（Structured Light）

> 結構光 = 投射一張**已知的圖樣**到物體上，從相機看到的圖樣形變反算物體深度。iPhone FaceID 在你臉上打三萬個紅外點、Kinect 一代在房間打散斑，背後都是結構光。原理直觀、近距精度極高，但戶外與運動表現是天然弱點。

## 30 秒摘要

- **核心想法**：圖樣已知，相機觀察形變 → 三角測距算深度。
- **三種圖樣派系**：散斑（Speckle）、編碼條紋（Coded Stripes）、點陣（Dot Pattern）。
- **關鍵元件**：光源（VCSEL 940 nm）+ **DOE（繞射光學元件）** 把單一光束分成幾萬個點。
- **適用場景**：近距（< 1 m）、靜態場景、室內、需高精度（FaceID 必須亞 mm 級才能分辨人臉特徵）。
- **代表產品**：iPhone TrueDepth（FaceID）、Kinect v1、工業 3D 掃描儀。

## 為什麼能用「圖樣形變」算深度

最直觀的理解是三角測距：

<!-- IMAGE_GEN
target: docs/assets/images/structured-light-triangulation.png
description: 結構光三角測距幾何示意（投射器 + 相機 + baseline + 視差）
style_base: Clean educational geometric diagram for a technical wiki. White background, flat 2D, black labels, simple line drawing. Textbook geometry figure style.
prompt: |
  A 2D geometry diagram illustrating structured-light triangulation.

  Layout:
    - LEFT SIDE: Two devices stacked vertically on the left edge — top is a "Projector" (small box icon), bottom is a "Camera" (small camera icon). Distance between them labeled "baseline B" with a vertical bracket.
    - RIGHT SIDE: Two surface positions of a target object — one closer to the camera (labeled "Near object") drawn as a vertical line at distance Z1, another farther (labeled "Far object") at distance Z2.

  Light rays:
    - One solid arrow from Projector going right at a known angle θ_projector, hitting both near and far surface positions.
    - From each hit point, draw a dashed line back to the Camera, intersecting the camera's image plane at different pixel positions.
    - On the camera's image plane (small vertical rectangle next to camera), mark two dots at different heights — labeled "near → pixel p1" and "far → pixel p2". Show that p1 and p2 are separated by Δ, labeled "parallax / disparity".

  Annotations:
    - Formula at bottom: "depth Z = (B × f) / disparity"
    - Note: "closer object → larger disparity"

  Style: clean line drawing, dashed lines for return rays, solid for projected, labels in black, light gray construction lines. Aspect 4:3 or 16:9.
-->

![結構光三角測距幾何](../../assets/images/structured-light-triangulation.png)

- 投射器發出已知方向的光線（每個點對應一個發射角）
- 相機看到光點位於影像某個像素位置
- 「發射角度 + 接收像素位置 + baseline」三點構成三角形 → 算深度

物體越近，光點在相機影像上的位置移動越大（視差大）；越遠，視差越小。所以結構光本質上是「主動式立體視覺」——不靠物體紋理對應，而是靠投射的圖樣對應。

## 三種圖樣派系

### 1. 散斑（Random Speckle）

投射一片**雜亂無章但已知**的紅外光點分布（事先校正記錄）。每個小區塊的散斑分布是獨特的——相機看到某區塊散斑，比對校正資料就能知道它對應發射端哪個角度。

- **優點**：單張影像即可得深度（high frame rate）
- **缺點**：對 baseline 與圖樣精度敏感
- **代表**：iPhone TrueDepth、Kinect v1

### 2. 編碼條紋（Coded Structured Light）

投射多張不同圖樣的條紋（如 Gray code、相移條紋），相機拍多張影像疊起來反算每個像素位置。

- **優點**：精度極高（μm 級可達）
- **缺點**：需多張影像，物體不能動
- **代表**：工業 3D 掃描儀（藍光掃描、白光干涉）

### 3. 點陣投射（Dot Projection）

投射數萬個離散光點（如 30000 個）。每個點獨立分析、計算深度。

- **優點**：點密度可控、可整合 ToF（同一光源切換散斑/泛光）
- **代表**：iPhone TrueDepth Dot Projector（30000 個點）

## 關鍵元件

### VCSEL + DOE 組合

絕大多數消費級結構光都用同一套架構：

```
VCSEL 陣列 (~ 100 顆 940 nm)
     ↓
Collimating Lens（準直透鏡）
     ↓
DOE（繞射光學元件） ← 把單束變幾萬束
     ↓
投射出去
```

**DOE 是結構光的「圖樣產生器」**。一片幾平方 mm 的玻璃，上面有奈米級的相位結構，把入射光繞射成預設的圖樣（30000 個點、特定散斑分布等）。詳見 [DOE 與 Diffuser](doe-diffuser.md)。

### Sensor

- 通常是改造的 CMOS Image Sensor
- 加 940 nm 窄帶濾光片擋掉可見光與部分陽光
- 解析度與一般相機相當（VGA 到 1080p）

## 結構光 vs ToF：怎麼選

| 維度 | 結構光 | ToF |
|------|--------|-----|
| **近距精度** | ✅ 極高（亞 mm）| 中（cm 級）|
| **遠距能力** | ❌ 弱（> 2 m 急劇下降）| ✅ 強 |
| **戶外** | ❌ 陽光干擾嚴重 | △ dToF 較好 |
| **運動物體** | ❌ 弱（多張圖樣方案）/ 中（單張散斑）| ✅ 強 |
| **解析度** | ✅ 高（與相機解析度相當）| iToF 高、dToF 低 |
| **成本** | 中（DOE 是關鍵成本）| iToF 中、dToF 高 |
| **典型應用** | FaceID、室內 3D 掃描 | 房間掃描、AR 空間定位 |

**現在很多產品「兩個都用」**：iPhone TrueDepth 用結構光做 FaceID（近距高精度）、用 LiDAR Scanner（dToF）做 AR 空間定位。Apple Vision Pro 也是混合方案。

## 結構光的天然限制

### 1. 戶外陽光

陽光的紅外能量遠大於 VCSEL，散斑會被陽光蓋掉。窄帶濾光片只能擋部分。所以結構光幾乎只在室內用。

### 2. 物體反射率

黑色頭髮反射率 < 5%，散斑強度太弱可能讀不出。動態調整功率或多次曝光。

### 3. 遮蔽（Occlusion）

投射器與相機有 baseline，物體靠近相機時，投射器看得到、相機看不到（或反之）的區域算不出深度。所以**結構光 baseline 越大近距盲區越多**——iPhone TrueDepth baseline 只有 25 mm，就是為了壓縮盲區。

### 4. 多反射（Inter-reflection）

光打到光滑表面反射兩次再回到相機，會被誤解為較遠距離。透明物體與鏡面尤其嚴重。

## 量產與檢測

結構光模組的良率瓶頸幾乎都在**對位**：

- VCSEL 陣列每顆位置誤差 → 影響 DOE 繞射圖樣
- VCSEL × 準直透鏡 × DOE 三者的 6 軸對位誤差 → 投射出的圖樣模糊或圖樣畸變
- 模組與接收鏡頭的相對位置誤差 → 三角測距校正失敗

詳見 [Projector AA](../projector-aa.md)。

## 與其他章節的關聯

- 光源：[VCSEL 概論](../vcsel/overview.md)
- 圖樣產生：[DOE 與 Diffuser](doe-diffuser.md)
- 對位製程：[Projector AA](../projector-aa.md)
- 與 ToF 比較：[ToF 概論](../tof/overview.md)
