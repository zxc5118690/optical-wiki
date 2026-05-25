# 光引擎類型對比

## 什麼是光引擎（Light Engine）？它在 AR 眼鏡裡做什麼？

AR 眼鏡的虛擬畫面（導航、通知、3D 物件）從哪裡來？答案是**光引擎**——一個微型化的投影模組，尺寸只有幾立方公分，卻要產出夠亮、夠清晰的畫面。

光引擎的核心挑戰是**三個互相矛盾的需求**同時要滿足：
- **夠亮**：戶外陽光下（~10 萬 nits 環境光）還要看清楚，需要極高亮度
- **夠小**：要塞進鏡腿或鏡框，體積和重量嚴格受限
- **夠省電**：眼鏡電池小，功耗高就撐不了幾小時

不同技術路線（LCoS、DLP、Micro-LED、Micro-OLED）在亮度、彩色化能力、體積、功耗上各有取捨，沒有全能解。這就是為什麼各家 AR 眼鏡光學配方不同。

> 這篇是 AR眼鏡技術體系圖 — 維度 A：光源類型的深度展開。遇到「用什麼 Light Engine」時，可以用這張表先快速定位再深入細節。

---

## TL;DR

AR 眼鏡的 Light Engine 四大路線：

| 技術 | 自發光 | 彩色化 | 亮度 | 主流程度 | 代表產品 |
|------|-------|--------|------|---------|---------|
| **LCoS**（矽基液晶） | ❌ 需背光 | 需多片合光 | 中 | ⭐⭐⭐⭐ 目前主流 | HoloLens 2, Magic Leap 2 |
| **DLP**（TI 微鏡） | ❌ 需背光 | 需多片合光 | 高 | ⭐⭐ | 早期 HUD、投影機 |
| **Micro-LED**（自發光） | ✅ | 單色成熟/全彩困難 | 極高（戶外可用）| ⭐⭐⭐ 未來主流 | Meta Orion, Snap Spectacles |
| **Micro-OLED**（OLEDoS） | ✅ | 單片全彩 | 低（戶外不夠）| ⭐⭐⭐ VR/MR 主流 | Apple Vision Pro, Xreal Air |

<!-- IMAGE_GEN
target: docs/assets/images/light-engine-3-architectures.png
description: AR/VR Light Engine 三種光路對比（LCoS / DLP / LBS），插在 TL;DR 表格之後
style_base: Clean educational schematic illustration for a technical wiki. Light background (white or very light gray), flat 2D or simple isometric, clear black/dark labels, no cyberpunk glow, no decorative effects. Think textbook diagram or scientific paper figure. Readable Chinese/English labels.
prompt: |
  Side-by-side comparison of three AR/VR light engine optical architectures, drawn as clean schematic diagrams. Three panels arranged horizontally with titles.

  Panel 1 — "LCoS (Liquid Crystal on Silicon)":
    RGB LED source on left → polarizing beam splitter (PBS, drawn as a cube with diagonal line) → light reflects up to LCoS panel (small chip with pixel grid) → reflects back through PBS → exits through projection lens on right.
    Show light path with thin arrowed lines. Label each component.

  Panel 2 — "DLP (Digital Light Processing)":
    RGB LED → TIR prism (triangular glass block) → DMD micromirror chip below → light bounces off tilted micromirrors at angle → exits through projection lens.
    Label DMD as "Digital Micromirror Device".

  Panel 3 — "LBS (Laser Beam Scanning)":
    Three small laser diodes (R/G/B) → combining mirrors merge into single beam → 2-axis MEMS scanning mirror → raster scan pattern shown as zigzag lines forming image on right.
    Label "MEMS scanner".

  Bottom row of each panel: small comparison tags — Size / Efficiency / Maturity.
  Aspect ratio 16:9. Style: flat 2D technical schematic, textbook-clean.
-->

![AR/VR Light Engine 三種光路對比（LCoS / DLP / LBS）](../../assets/images/light-engine-3-architectures.png)

---

## 1. LCoS（Liquid Crystal on Silicon，矽基液晶）

### 原理
液晶層在矽基板上，像一面**會變黑白的小鏡子**——光照進來（需要外部背光），經液晶控制反射出影像。

### 優點
- 技術成熟，良率穩定
- 解析度高（2K+）
- 成本已攤提

### 缺點
- **需要背光模組** → 整顆 Light Engine 體積大
- **彩色化需要 R/G/B 三片 LCoS + 合光**（X-Cube）→ 體積、成本、AA 複雜度三倍
- 對比度不如 OLED

### 代表產品
- HoloLens 2（52° FOV）
- Magic Leap 2
- 早期 Google Glass

### 製程需求
- LCoS 面板需要與 PBS 精確對位（Panel AA）
- 背光模組需要 Overfill 與 Pupil 對位（Illumination AA）

---

## 2. DLP（Digital Light Processing，微鏡陣列）

### 原理
Texas Instruments 專利技術——數百萬顆**微鏡子**在矽晶片上，每顆鏡子快速切換角度反射光線，形成影像。

### 優點
- 反應速度極快
- 亮度高（適合戶外與高功率 HUD）
- 黑白對比好

### 缺點
- TI 專利 → 供應鏈受制
- 功耗大
- 需要色輪或多片做彩色
- 在 AR 眼鏡消費端已被 LCoS / Micro-LED 取代

### 代表產品
- 大部分投影機（BenQ、Optoma）
- 早期車用 HUD
- AR 端基本退出主流

### 製程需求
- 光路結構與 LCoS 相近，AA 對位方式可類比

---

## 3. Micro-LED（自發光微型 LED 陣列）

### 原理
幾百萬顆**超小 LED（< 10μm）**排列成陣列，每顆 = 一個像素，**自發光不需背光**。詳細原理見 Micro-LED技術。

### 優點
- **亮度最高**（百萬 nits 級，戶外強光下仍清晰）
- 自發光 → Light Engine 可做極薄極小（接近普通眼鏡）
- 功耗低（只有「需要亮」的像素才發光）
- 對比度極高（關掉 = 真正黑）

### 缺點
- **彩色化是最大難題**：
  - R/G/B 三色的 LED 材料不同（InGaN/AlInGaP）→ 良率/亮度無法統一
  - 單色（綠）→ 多色（R+G 或 R+G+B 分片）→ 全彩單片 是技術演進路徑
  - 詳見 單色_Monochrome / 多色_Dichromatic / 全彩_FullColor
- 巨量轉移_MassTransfer 良率挑戰：把百萬顆晶粒從晶圓搬到基板
- 製程成本高

### 代表產品
- Meta Orion（Micro-LED **單色**綠光 + 繞射波導）
- Snap Spectacles 2024（Micro-LED + 繞射波導）
- 未來 Apple AR 眼鏡目標方案

### 製程需求
- 多片方案的 R/G/B 同軸對位（Light Engine AA）是公認難度最高的環節
- 單片 Micro-LED 的 pupil / overfill 對位（Illumination AA）

---

## 4. Micro-OLED（OLED on Silicon，OLEDoS）

### 原理
**矽基板上的 OLED**——等於把一片微型高清 OLED 電視直接做在晶片上，**自發光且單片全彩**。

### 優點
- **單片出全彩** → 不需要 X-Cube 合光 → Light Engine 體積小
- 高對比度、廣色域（電視等級）
- 製程與半導體整合度高

### 缺點
- **亮度不足**（~5000 nits 等級）→ 戶外強光下看不清楚
- OLED 壽命衰減
- 主要用在 VR/MR 遮閉式場景，而非透視 AR
- 成本仍高（Sony/BOE/視涯為主要供應商）

### 代表產品
- Apple Vision Pro（Micro-OLED + Pancake 光路，Pancake_光路）
- Xreal Air 系列（Micro-OLED + BirdBath）
- Meta Quest Pro 部分版本

### 製程需求
- 單片全彩方案的 Light Engine AA 複雜度較低，是 Micro-OLED 的優點之一

---

## 方案選擇對比

| 應用情境 | 推薦路線 | 原因 |
|---------|---------|------|
| 戶外透視 AR，亮度第一 | Micro-LED 單色 | 只有 Micro-LED 打得出陽光下的亮度 |
| 室內 VR/MR，畫質第一 | Micro-OLED + Pancake | 全彩對比好，室內亮度夠 |
| 成本敏感，技術成熟 | LCoS + 繞射波導 | 有 HoloLens 這條成熟路徑 |
| 便宜消費款 AR | Micro-OLED + BirdBath | Xreal 路線 |

---

## AA 在各路線中的角色

AA（主動對位）是**與光引擎選擇無關的通用製程**——不管採用 LCoS、Micro-LED 還是 Micro-OLED，只要有光學元件需要精密對位，就會用到 AA。各路線的 AA 重點不同：

- **Micro-LED 多片（X-Cube）**：R/G/B 三路同軸 AA 是全產業難度最高的環節
- **LCoS + 繞射波導（HoloLens 類）**：技術成熟，需求相對穩定
- **Micro-OLED 單片**：單片全彩免合光，AA 複雜度相對最低

---

## 延伸閱讀
- AR眼鏡技術體系圖 — 把四種光源放回六大技術維度
- Micro-LED技術 — Micro-LED 深度文章
- AR光學架構 — 從 Line Engine 到波導的完整光路
- 術語卡：LCoS、DLP、Micro-LED、Micro-OLED、OLEDoS
