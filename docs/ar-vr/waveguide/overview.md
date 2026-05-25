# 波導技術分類

## 什麼是波導（Waveguide）？為什麼 AR 眼鏡需要它？

AR 眼鏡有個根本問題：光機（投影機）不能直接對著你的眼睛——那樣整副眼鏡就要像頭盔一樣大。

**波導的任務是當「光的管道」**：把光機射出的影像，從鏡腿端「收」進薄薄的玻璃片，讓光在玻璃內部透過全反射傳導到眼前，再從鏡片上的特殊結構「折射出來」進入眼睛。全程保持透明，讓你同時看到現實世界。

這就是為什麼 AR 眼鏡的鏡片摸起來有奇特的光柵紋路或夾層結構——那些都是讓光「進去又出來」的關鍵工程。不同廠商選擇不同的波導技術路線，在**鏡片厚度、光效率、視野角、製造良率**之間取捨。

> 這篇是 AR眼鏡技術體系圖 — 維度 E：光學導光的深度展開。遇到波導方案相關討論時，可用這張表快速定位。
> 注意 **Pancake 不是真正的波導**（它是折疊光路），但因為常跟波導一起比較，這裡一併收入。

---

## TL;DR

| 技術 | 原理簡述 | 厚度 | 光效率 | 良率 | 代表產品 |
|------|---------|------|-------|------|---------|
| **繞射波導**（Diffractive） | 奈米光柵折射進出 | < 2mm ✅ | 低（~1-5%）❌ | 中 | HoloLens 2, Magic Leap, Meta Orion |
| **幾何波導**（Geometric） | 半反射鏡陣列 | 中等 | 較高 ✅ | 中 | Lumus, Optinvent |
| **反射式波導**（Reflective） | 鏡面全反射 | 中等 | 高 ✅ | 中 | Lumus Maximus, Optinvent ORA |
| **BirdBath** | 半反射鏡分光 | 厚 ❌ | 中 | 高 ✅（簡單）| Xreal Air, Rokid Max |
| **Pancake 光路**（VR 用） | 偏振折疊多次反射 | 薄（VR 用）✅ | 中（~10-25%）| 中 | Apple Vision Pro, Quest 3 |

<!-- IMAGE_GEN
target: docs/assets/images/waveguide-5-types-cross-section.png
description: AR Waveguide 五大種類截面對比，插在 TL;DR 表格之後
style_base: Clean educational schematic illustration for a technical wiki. Light background (white or very light gray), flat 2D side-view cross-sections, clear black/dark labels, no decorative effects. Think textbook diagram. Readable labels.
prompt: |
  Five horizontal cross-section diagrams of AR waveguide types, stacked vertically or in a 2-column grid. Each diagram shows a thin transparent glass slab (~5:1 aspect ratio) viewed from the side, with light propagation drawn as thin arrowed lines.

  Common layout per panel:
    - Input coupler on left side (where light enters from a tiny projector, drawn as a small box labeled "Projector")
    - Light bounces inside glass via total internal reflection (TIR), shown as zigzag arrows
    - Output coupler on right side, exit light arrows pointing down toward a simple eye icon

  1. "Geometric Waveguide (Reflective Array)" — show 4-5 embedded slanted partial-mirror stripes inside the glass; light reflects off each mirror sequentially exiting downward. Tag: Lumus type.

  2. "Diffractive — Surface Relief Grating (SRG)" — show sawtooth nano-grating etched on top surface at input and output regions; tag: HoloLens / Magic Leap type.

  3. "Diffractive — Volume Holographic Grating (VHG)" — show photopolymer layer with internal diagonal fringe pattern inside the glass at coupler regions; tag: DigiLens / Sony type.

  4. "BirdBath" — show a thicker prism block with one large 45° semi-reflective mirror; light enters from projector below, reflects off mirror toward eye; tag: Xreal / Rokid type.

  5. "Pancake (VR fold optics)" — show two parallel lens elements with polarization film between them, light folds back and forth 3 times between them before exiting; tag: Apple Vision Pro / Quest 3 type.

  Each panel labeled with FOV / Efficiency / Thickness tags below.
  Style: flat 2D technical cross-section, textbook-clean, light rays in blue or red for clarity.
-->

![AR Waveguide 五大種類截面對比](../../assets/images/waveguide-5-types-cross-section.png)

---

## 1. 繞射光波導（Diffractive Waveguide）⭐ 目前最主流

### 原理
鏡片表面刻有**奈米級光柵結構**：
- **Waveguide_入耦合光柵**：把投影光「折射」進鏡片裡
- 光在鏡片裡靠**全反射**傳播（像光纖）
- **Waveguide_出耦合光柵**：把光「折射」出來射進眼睛

### 子類
- **Surface Relief Grating（SRG）**：表面浮雕光柵，奈米壓印（奈米壓印_NIL）製程
- **Volume Holographic Grating（VHG）**：體全像光柵，Digilens/Sony 路線
- **Meta-surface**：超穎表面，下一代技術

### 優點
- 可以做到**極薄（< 2mm）** → 最接近普通眼鏡外觀
- 大量生產可行（晶圓級製程）

### 缺點
- **光效率極低**（通常 1-5%）→ Light Engine 要打出 10 倍於畫面所需的亮度才行
- **彩虹效應（Rainbow effect）**：環境光進入光柵會產生彩色閃光
- **RGB 通常要分三層波導**疊合 → 見 多色_Dichromatic

### 代表產品
- **Meta Orion**（2024，綠光單色 + 繞射波導）
- Microsoft HoloLens 2（LCoS + 繞射）
- Magic Leap 2
- Snap Spectacles 2024

### 製程需求
- 出廠前需要影像品質測試（Waveguide IQT）
- 晶圓級瑕疵檢測（Scratch/Bubbles/Chipping/Particles）
- 雙眼波導到前框組裝（多層波導疊合）

---

## 2. 幾何光波導（Geometric Waveguide）

### 原理
一組**半反射鏡陣列**埋在玻璃/塑膠板裡——像百葉窗，每面鏡子反射一部分光到眼睛，整體形成連續影像。

### 優點
- **光效率高**（比繞射波導高 5-10 倍）
- 彩色一致性好（不像光柵有波長依賴性）
- 無彩虹效應

### 缺點
- 較厚（內部要塞鏡面陣列）
- 製程複雜，良率挑戰
- 不容易做薄

### 代表產品
- **Lumus**（以色列，幾何波導龍頭）
- Optinvent
- 2026 CES：Lumus 宣布首款 FOV > 70° 的幾何波導

### 製程需求
- 影像品質測試（Waveguide IQT）同樣適用
- 光引擎對前框組裝（LEA to Front Frame AA）

---

## 3. 反射式光波導（Reflective Waveguide）

### 原理
靠**表面鏡面全反射**導光，不用光柵也不用鏡陣列。概念最單純。

### 優點
- 光效率最高
- 製程簡單

### 缺點
- FOV 受限（難做大）
- 尺寸無法太薄

### 代表產品
- Lumus Maximus（部分產品線）
- 已大部分被幾何/繞射取代

### 備註
- 某些分類把「反射式」和「幾何」視為同一類，不必太糾結

---

## 4. BirdBath（半反射鏡分光）

### 原理
用一片**半反射鏡 + 凹面鏡**組合，投影光經過半反射鏡分出一路，凹面鏡反射回來再穿過半反射鏡進到眼睛。形狀像澡盆（Bird Bath）故得名。

### 優點
- **結構最簡單，成本最低**
- 良率高（光學件少）
- 光學品質不錯

### 缺點
- **較厚** → 眼鏡造型受限
- 外觀偏「觀劇眼鏡」
- 有鬼影（Ghost image）

### 代表產品
- **Xreal Air 系列**（最成功的 BirdBath 消費款）
- Rokid Max
- TCL RayNeo

### 製程需求
- 光學件較少，AA 對位複雜度相對較低

---

## 5. Pancake 光路（VR/MR 折疊光路）

### 原理
**不是真正的波導**——是 VR 鏡片用的「折疊光路」。
- 偏振光經過半反射鏡 → 四分之一波片（QWP）→ 反射鏡 → 再穿回半反射鏡
- 光路被「折疊」成 Z 字型，大幅縮短鏡片到顯示器的距離

### 優點
- VR 頭顯可以做**極薄**（比傳統菲涅爾透鏡薄 50-75%）
- 畫質、對比度好（沒有菲涅爾環）
- 重量輕

### 缺點
- 光效率僅 ~10-25%（每次偏振反射都損失）
- 對顯示亮度要求高（適合 Micro-OLED）
- 組裝精度要求極高（6DOF AA）

### 代表產品
- **Apple Vision Pro**
- Meta Quest 3 / Quest Pro
- PICO 4

### 製程需求
- 偏振元件 + 曲面透鏡的高精度組裝（VR AA）

---

## 選擇矩陣

| 應用情境 | 推薦方案 | 原因 |
|---------|---------|------|
| 輕薄透視 AR，品牌旗艦 | 繞射波導 | 最接近眼鏡外觀 |
| 戶外高亮度 AR | 幾何波導 + Micro-LED | 光效率高 + 亮度夠 |
| 消費級平價 AR | BirdBath | 成本低、良率高 |
| VR/MR 沉浸裝置 | Pancake + Micro-OLED | 輕薄 + 畫質 |
| 企業應用（訓練/醫療）| 繞射或幾何波導 + LCoS | 成熟方案 |

---

## 為什麼波導是 AR 眼鏡的核心

不同波導類型對應的製程難點差異很大：

| 波導類型 | 製程關鍵 | 製程複雜度 |
|---------|----------|-------|
| 繞射波導 | 晶圓級瑕疵檢測 + 多層疊合 AA | ⭐⭐⭐⭐⭐ |
| 幾何波導 | Light Engine 對 Front Frame 的組裝 | ⭐⭐⭐⭐ |
| BirdBath | 光學件少，AA 複雜度低 | ⭐⭐ |
| Pancake | VR 偏振透鏡高精度組裝 | ⭐⭐⭐⭐ |

---

## 延伸閱讀
- AR眼鏡技術體系圖 — 六大技術維度的母圖
- AR光學架構 — 從 Line Engine 到波導的完整光路
- 光引擎類型對比 — 光源 / Light Engine 的對比（姊妹篇）
- 術語卡：Waveguide_入耦合光柵、Waveguide_出耦合光柵、BirdBath、Pancake_光路、Dichroic_Mirror
