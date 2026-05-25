# ToF 概論（飛行時間深度感測）

> ToF = **T**ime **o**f **F**light。發射光出去，等它打到物體反射回來，量「時間」就能算距離。聽起來簡單，但「測時間」這件事在不同實作上分成兩派完全不同的技術：**dToF（直接）** 和 **iToF（間接）**。iPad LiDAR、車用 LiDAR、Meta Quest 房間掃描，背後都是 ToF。

## 30 秒摘要

- **dToF（Direct ToF）**：發脈衝，用 SPAD 直接量單光子到達時間。精度高、戶外穩、可拉長距離，但 SPAD 陣列貴。
- **iToF（Indirect ToF）**：發連續調變光，量回波相位差換算距離。便宜、解析度高，但戶外陽光與多路徑誤差大。
- **距離公式**：d = c × t / 2（光速 × 飛行時間 / 2，回程）。光速 3×10⁸ m/s，1 ns 對應 15 cm 距離——要做到 cm 級精度，計時器要 ps 級。
- **應用區分**：手機臉部解鎖 / AR 房間掃描 → iToF；iPad LiDAR、車用 LiDAR、長距 → dToF。

## ToF 物理原理

```
[光源 VCSEL]─── 發射 ─── ►
                            [物體]
[感測器 SPAD/CIS]◄── 反射 ───
       ▲
       │
   測量飛行時間 t
   距離 d = c × t / 2
```

`c` 是光速。問題在於：

- 距離 1 m → 來回時間 ≈ 6.67 ns
- 距離精度 1 cm → 時間精度 67 ps
- 距離精度 1 mm → 時間精度 6.7 ps

直接「量這麼短的時間」非常難，所以實作分兩派。

<!-- IMAGE_GEN
target: docs/assets/images/tof-dtof-vs-itof-signal.png
description: dToF 脈衝直方圖 vs iToF 相位四象限訊號對比圖
style_base: Clean educational schematic for a technical wiki. White background, flat 2D, clear axes, simple line plots, textbook style. Black labels.
prompt: |
  Two side-by-side signal diagrams comparing dToF and iToF measurement principles.

  LEFT — "dToF (Direct ToF) — Pulse + Histogram":
    Top half: timeline showing a sharp laser pulse emitted at t=0, then a returned pulse arriving at time Δt later. X-axis = time. Annotation: "distance = c × Δt / 2".
    Bottom half: a histogram bar chart with x-axis = time bins, y-axis = photon count. Most bins are low (random noise from ambient light), but one bin has a tall spike labeled "true echo peak". Annotation: "accumulated over thousands of pulses".

  RIGHT — "iToF (Indirect ToF) — Modulated Wave + Phase Shift":
    Top half: two sine waves overlaid — solid line "emitted (10-100 MHz modulation)", dashed line "received (phase-shifted by φ)". Mark the phase difference φ between them. X-axis = time. Annotation: "distance ∝ φ".
    Bottom half: four small bar charts in a row labeled "0°", "90°", "180°", "270°" representing the four integration windows in each pixel, with different heights showing how phase is computed from the four samples.

  Both panels labeled clearly. Aspect ratio roughly 16:9.
  Style: clean textbook figure, simple line plots and bar charts, no decoration.
-->

![dToF vs iToF 訊號對比](../../assets/images/tof-dtof-vs-itof-signal.png)

## dToF（Direct ToF）

### 原理

發射一道短雷射脈衝（脈衝寬 1–10 ns），啟動超精密計時器。脈衝打到物體、反射回來、被 **SPAD（Single-Photon Avalanche Diode，單光子雪崩二極體）** 偵測到的瞬間，計時器停止。讀出時間 → 算距離。

關鍵元件：

- **SPAD**：對單個光子敏感，反向偏壓在崩潰點以上，光子觸發雪崩 → 強電流脈衝，計時器抓得到精準時間點
- **TDC（Time-to-Digital Converter）**：把 ps 級時間轉成數位值
- **直方圖累積**：每個像素發千次以上脈衝，把回波時間累積成直方圖，**峰值就是真實距離**

### 為什麼戶外可以用

dToF 量的是「光子到達的時間」，環境光（陽光）也會觸發 SPAD，但**分布是隨機的（noise floor）**，而真實回波在直方圖上是尖峰。所以即使陽光下 SPAD 一直被觸發，只要累積足夠脈衝，仍然可以從直方圖找到真實距離峰。

### 優缺點

| 項目 | 表現 |
|------|------|
| **距離範圍** | 0.5 m – 300 m（消費 5 m、車用上百 m）|
| **精度** | mm 到 cm 級 |
| **戶外** | ✅ 強（直方圖抗環境光）|
| **解析度** | 較低（SPAD 像素大、陣列尺寸有限）|
| **成本** | 高（SPAD + TDC 製程複雜）|
| **代表產品** | iPad/iPhone Pro LiDAR、車用 Flash LiDAR、Sony IMX SPAD 系列 |

## iToF（Indirect ToF）

### 原理

不發脈衝，發連續調變光——通常是方波或正弦波調變（10–100 MHz）。回波相對發射訊號有相位延遲（φ），相位差對應飛行時間。

```
發射： sin(2πft)
回波： sin(2πft - φ)
φ = 2π × f × (2d/c)
→ d = c × φ / (4π × f)
```

感測器（一般 CMOS Image Sensor 改造）在每個像素內**同步開關**四個積分窗（0°、90°、180°、270°），收到的光在四個窗的能量比例 → 算出相位差 → 算距離。

### 優缺點

| 項目 | 表現 |
|------|------|
| **距離範圍** | 0.1 m – 5 m 主流 |
| **精度** | mm 級（近距），遠距 cm 級 |
| **戶外** | ❌ 陽光容易飽和感測器 |
| **解析度** | ✅ 高（用標準 CMOS 製程，可做 VGA 以上）|
| **成本** | 中等 |
| **代表產品** | Sony IMX556（Kinect 2 / Azure Kinect）、Apple iPhone TrueDepth（FaceID 是結構光，但 LiDAR Scanner 是 dToF）、AR/VR 手勢追蹤 |

### 多義性（Wrapping）問題

相位差是 0–2π 循環，超過一個週期會繞回。例如 20 MHz 調變：

- 一個週期對應距離 c / (2 × 20MHz) = 7.5 m
- 物體距離 9 m 會被「誤判」成 1.5 m

解法是 **多頻率調變**（dual frequency）：用兩個不同調變頻率交替發射，組合兩個結果消除歧義。

## dToF vs iToF 快速比較

| 維度 | dToF | iToF |
|------|------|------|
| 訊號形式 | 短脈衝 | 連續調變波 |
| 感測器 | SPAD 陣列 | 改造 CMOS Image Sensor |
| 距離範圍 | 廣（0.5 m – 300 m）| 中（0.1 – 5 m）|
| 戶外可用性 | ✅ 強 | ❌ 弱 |
| 解析度 | 較低 | 高 |
| 成本 | 高 | 中 |
| 典型應用 | LiDAR、長距 3D | 手勢、近距 AR、室內掃描 |

## ToF 的共同挑戰

### Multi-path 誤差

光不只走最短路徑，可能反射多次才回到感測器，造成距離高估。室內牆角、玻璃、鏡面是典型場景。dToF 在直方圖上可看到多個峰、可後處理；iToF 較難分辨。

### 光功率與 Eye Safety

距離越遠需要光越強，但消費級必須 Class 1。所以 dToF LiDAR 用「窄脈衝高峰值 + 低平均功率」突破 Eye Safety 限制（詳見 [Eye Safety](../vcsel/eye-safety.md)）。

### 環境溫度

VCSEL 與感測器都受溫度影響，需要校正模型補償。車用場景 -40 ~ +105°C 的工作範圍是設計大挑戰。

## 與其他章節的關聯

- **車用 LiDAR**：本質就是車規版的 dToF，[車用 LiDAR](../../automotive/lidar.md)
- **VCSEL 光源**：ToF 光源幾乎都是 VCSEL，[VCSEL 概論](../vcsel/overview.md)
- **模組組裝精度與校正**：[ToF 模組與精度](modules.md)
