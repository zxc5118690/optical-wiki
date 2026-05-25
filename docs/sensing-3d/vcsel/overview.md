# VCSEL 概論

> VCSEL = **V**ertical-**C**avity **S**urface-**E**mitting **L**aser，垂直腔面射型雷射。光從晶圓表面垂直射出，跟傳統側射型雷射（EEL）完全不同方向。FaceID、車用 LiDAR、AR 眼鏡 IR 投影、資料中心光通訊，背後幾乎都是 VCSEL。這篇講原理、優勢、應用版圖。

## 30 秒摘要

- **結構特徵**：光從晶圓**表面**垂直射出，DBR（分散式布拉格反射鏡）上下夾出垂直共振腔，量子井（Quantum Well）做增益層。
- **為什麼 3D Sensing 都用它**：易做大規模二維陣列、光束圓對稱、可圓晶圓級測試、波長穩定、製程與 CMOS 相容。
- **波長家族**：850 / 940 nm（消費電子、手機 3D Sensing）、905 nm（短中距 LiDAR）、1310 / 1550 nm（光通訊與長距 LiDAR）。
- **主要對手**：EEL（亮度更高但 beam quality 差）、DFB 雷射（光通訊用、單模性能優但成本高）。

## 結構：為什麼叫「垂直腔面射型」

傳統雷射二極體（EEL）結構：

```
[光從這裡側面射出 →]
─────────────────
   主動層（量子井）
─────────────────
        基板
```

- 光在晶圓內部水平來回振盪，從**切割面**射出
- 必須切晶後才能測試（破壞性、無法圓晶圓篩選）
- 光束橢圓且發散角不對稱，需要外加透鏡整形

VCSEL 結構：

<!-- IMAGE_GEN
target: docs/assets/images/vcsel-vs-eel-cross-section.png
description: VCSEL 垂直腔截面 vs EEL 側射型雷射對比
style_base: Clean educational schematic illustration for a technical wiki. Light background (white), flat 2D side-view cross-sections, clear black labels, no decorative effects. Textbook diagram style.
prompt: |
  Two side-by-side cross-section diagrams comparing EEL and VCSEL semiconductor laser structures.

  LEFT — "EEL (Edge-Emitting Laser)":
    Horizontal layered cake structure (left to right or top to bottom):
      - Top: P-type cladding layer
      - Middle: Active layer (Quantum Well) — labeled
      - Bottom: N-type cladding + Substrate
    Light beam shown as an elliptical red arrow exiting horizontally from the right cleaved facet edge.
    Annotation: "Light exits from cleaved facet (side)" / "Must dice wafer before testing".

  RIGHT — "VCSEL (Vertical-Cavity Surface-Emitting Laser)":
    Vertical layered cake structure (bottom to top):
      - Substrate (bottom)
      - Bottom DBR: 30+ alternating high/low refractive index layers, draw as stack of thin alternating dark/light stripes, labeled "Bottom DBR (~99.9% reflective)"
      - Active layer with Quantum Wells (thin red strip), labeled
      - Top DBR: another stack of alternating stripes, labeled "Top DBR (~99.5% reflective)"
      - Oxide aperture (small constriction layer near top), labeled
      - Top metal contact ring with hole in middle
    Light beam shown as circular red arrow exiting vertically upward from the top.
    Annotation: "Light exits from surface (vertical)" / "Wafer-level testable" / "Cavity < 1 μm".

  Both diagrams aspect ratio similar, side by side for comparison.
  Style: flat 2D technical cross-section, layered material stack clearly visible, labels in English (or Chinese if possible), light gray fill colors for different materials.
-->

![VCSEL 垂直腔截面結構](../../assets/images/vcsel-vs-eel-cross-section.png)

- DBR = 由幾十層交替的高/低折射率材料堆疊出的「布拉格反射鏡」，反射率 99.5%+
- 共振腔極短（< 1 μm），光在垂直方向高頻振盪
- 光從晶圓表面射出，**可以圓晶圓階段直接測試**（這是 VCSEL 量產經濟性的關鍵）

## VCSEL 的五大優勢（為什麼 3D Sensing 都選它）

### 1. 圓晶圓級可測試

EEL 必須切晶後一顆一顆量測，VCSEL 可在圓晶圓上同時對幾千顆做 LIV 測試與光譜量測。良率管控與成本壓縮的根本優勢。

### 2. 易做二維陣列

3D Sensing 常需要「面光源」（如 Flash LiDAR、結構光投射器）。VCSEL 可在同一晶圓上做出 100 × 100 顆排列的陣列，每顆獨立發光，整片照亮目標區。EEL 做不到這件事。

### 3. 光束圓對稱、發散角小

VCSEL 出射的光束接近圓形高斯分布，發散角 15–25°，加一片簡單透鏡就能整形。EEL 出來是橢圓光斑且 fast/slow axis 發散角差很多（30° × 8°），需要兩個方向各別整形。

### 4. 溫度穩定、波長漂移小

VCSEL 波長隨溫度漂移約 0.06 nm/°C，EEL 約 0.3 nm/°C。3D Sensing 用窄帶通濾光片濾掉環境光，波長穩定才能用窄帶濾。

### 5. 製程與 CMOS 相容

VCSEL 主流材料是 GaAs 基板上的 AlGaAs/InGaAs 多層結構，製程接近半導體 IC，可在 6 吋甚至 8 吋晶圓上量產。EEL 多用 InP 系統，多為 2-3 吋。

## 主要波長與應用版圖

| 波長 | 材料系統 | 主要應用 | 為什麼選這個波長 |
|------|---------|---------|----------------|
| **850 nm** | GaAs / AlGaAs | 資料中心短距光通訊（SR4 / SR8）、滑鼠感測 | 矽偵測器靈敏度高、成本低 |
| **940 nm** | GaAs / InGaAs | 手機 FaceID、結構光、ToF、IR LED 替代 | 太陽光譜在此波段有吸收谷（atmospheric water absorption），抗陽光干擾好 |
| **905 nm** | GaAs | 短中距 LiDAR、車內監測（DMS） | Si 偵測器仍可用、成本低、Eye Safety 在脈衝下可控 |
| **1310 / 1550 nm** | InGaAs / InP | 長距 LiDAR、光通訊長距（LR / ER） | 人眼安全（眼角膜吸收）、可高峰值功率、光纖低損 |

## 與其他光源的比較

| 光源 | 光束品質 | 陣列化 | 圓晶圓測試 | 波長範圍 | 典型應用 |
|------|---------|--------|----------|---------|---------|
| **VCSEL** | 圓對稱、發散中等 | ✅ 容易 | ✅ 可 | 850–1550 nm | 3D Sensing、短距光通訊 |
| **EEL（邊射型）** | 橢圓、發散不對稱 | ❌ 難 | ❌ 不可 | 全波段 | 長距 LiDAR、高功率 |
| **DFB（分布式回饋）** | 單模、極窄線寬 | ❌ 難 | ❌ 不可 | 1310/1550 主流 | 光通訊長距、FMCW LiDAR |
| **LED** | 不相干、寬譜 | ✅ 容易 | ✅ 可 | 全波段 | 照明、近接感測 |

## 元件級到模組級的價值鏈

```
VCSEL 晶圓（GaAs 基板，6/8 吋）
   ↓ 圓晶圓測試（LIV / 光譜 / Beam Profile）
   ↓ 切晶 + 封裝
單顆 VCSEL Die 或陣列
   ↓ 與 Lens、DOE、Diffuser 組合
3D Sensing 光源模組
   ↓ 對位（Projector AA）
完整 3D Sensing 系統
```

每一步的良率管控與檢測，詳見 [VCSEL 晶粒檢測](die-inspection.md)、[Projector AA](../projector-aa.md)。
功率管控與安全規範，見 [Eye Safety](eye-safety.md)。

## 為什麼這個元件值得單獨講

VCSEL 是 **3D Sensing 整條技術鏈的起點**。理解 VCSEL 之後：

- ToF / 結構光 / Active Stereo 在光源端是同一件事
- 車用 LiDAR 短距方案（Flash、SPAD-based）的光源選擇有了脈絡
- AR 眼鏡的 IR 投影 / Eye Tracking 為什麼用 VCSEL 也通了
- 為什麼 3D Sensing 模組的對位這麼難——光源是陣列、每顆都要精確對到投射光路
