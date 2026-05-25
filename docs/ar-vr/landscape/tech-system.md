# AR 眼鏡技術體系圖

> 這份是快速建立 AR 產業全景的入門地圖。讀的時候搭配術語卡食用——遇到不熟的名詞就查一下，慢慢把整張圖的脈絡建起來。

---

## 光路總覽（一句話版本）

```
 光源（發出影像）→ 合光（多片才需要）→ 投射鏡頭 → 光波導（當鏡片用）→ 人眼
    ↑                    ↑                           ↑
  維度 A               維度 D                      維度 E
```

**整顆「Line Engine（光引擎）」** = 光源 + 合光 + 投射鏡頭 + Holder，是AA 設備的主要對位對象。

---

## 六大技術維度（AR 眼鏡光學配方的完整分類系統）

挑一副眼鏡（例如 Meta Orion），它的「光學配方」= 六個維度各選一個值的組合。

### 維度 A：光源類型

| 技術 | 原理 | 優點 | 缺點 | 代表產品 |
|------|------|------|------|---------|
| **Micro-LED** ⭐ 主流趨勢 | 每個 pixel 是獨立的微型 LED，自發光 | 亮度最高（> 10萬 nits）、功耗低、壽命長 | 彩色化最難、巨量轉移良率低 | Meta Orion、Snap Spectacles |
| **Micro-OLED（OLEDoS）** | OLED 製作在矽基板上 | 全彩已成熟、對比高 | 亮度不足（戶外看不清）、壽命較短 | Apple Vision Pro、Xreal Air |
| **LCoS**（液晶矽基） | 液晶調變反射光，需背光 | 技術成熟、解析度高 | 體積較大、需要 PBS、背光模組 | HoloLens 2、Magic Leap 2 |
| **DLP**（微鏡陣列） | TI 的 DMD 微鏡反射 | 對比高 | 功耗高、TI 專利綁定 | 已逐漸少見 |

**關鍵詞**：自發光 vs 調變型 —— Micro-LED/Micro-OLED 是自發光，LCoS/DLP 是調變型（需要背光）。

→ 術語卡：[Micro-LED](../../glossary/micro-led.md)、[Micro-OLED](../../glossary/micro-oled.md)、[OLEDoS](../../glossary/oledos.md)、[LCoS](../../glossary/lcos.md)、[DLP](../../glossary/dlp.md)

---

### 維度 B：色彩方案

| 方案 | 說明 | 現況 |
|------|------|------|
| **單色（Monochrome）** | 只有一個顏色，通常是**綠色**（人眼對綠色最敏感，同亮度下最省電） | ⭐ **目前 Micro-LED 唯一量產的方案**，Meta Orion 用的 |
| **多色（Dichromatic / RGB 分離）** | R/G/B 三顆獨立 LED 晶片 + 合光稜鏡 | 彩色的過渡方案，2026-2028 主流 |
| **全彩（Full Color）** | 單片晶片就能出 R/G/B 全彩 | 目標方案，2028+ 良率和成本還沒到位 |

**技術說明**：「支援單色還是全彩」背後關係到整條組裝產線的配置邏輯——從單片綠光到 RGB 三片再到未來單片全彩，產業共識是平台架構要可升級，避免技術路線轉換造成重複建置。

→ 術語卡：[單色](../../glossary/單色-monochrome.md)、[多色](../../glossary/多色-dichromatic.md)、[全彩](../../glossary/全彩-fullcolor.md)

---

### 維度 C：晶片配置

| 配置 | 原理 | 成本/複雜度 |
|------|------|------------|
| **單片方案（Single Panel）** | 一顆晶片出完整影像 | 1× AA 流程、1× 晶片、無需合光 |
| **多片方案（Multi Panel）** | R/G/B 三顆晶片各自發光 + 合光 | 3× AA 流程、3× 晶片、需要合光稜鏡（X-Cube）|

**技術說明**：多片方案的組裝複雜度是單片的三倍（三套晶片 + 三道對位 + 合光稜鏡），成本與良率壓力明顯。產業終極目標仍是單片全彩，因此現行平台設計多考慮向後相容路徑。

→ 術語卡：[單片方案](../../glossary/單片方案-singlepanel.md)、[多片方案](../../glossary/多片方案-multipanel.md)

---

### 維度 D：合光方式（只有多片方案才需要）

| 方式 | 結構 | 特點 |
|------|------|------|
| **X-Cube**（十字分色稜鏡） | 四片稜鏡膠合成十字形，每個接合面有二色鍍膜 | 結構緊湊、AR 業界主流、組裝精度要求極高 |
| **單片全彩** | 不需要合光 | 未來方案，Micro-LED 全彩化後可省去合光步驟 |

**X-Cube 命名由來**：四塊稜鏡膠合後從頂視看呈 **X 十字形**，每個接合面鍍有二色分光膜，R/G/B 從三個方向進入，合成一束彩色光從第四面射出。

**技術說明**：X-Cube 的無 Fiducial Mark 特性使對位難度高——接合面沒有參考標記，必須靠邊緣偵測定位，詳見 [X-Cube 與光機 AA](../light-engine/x-cube.md)。

→ 術語卡：[X-Cube](../../glossary/x-cube.md)、[Dichroic Mirror](../../glossary/dichroic-mirror.md)

---

### 維度 E：光學導光（= 眼鏡「鏡片」的技術）

| 技術 | 原理 | 優點 | 缺點 | 代表 |
|------|------|------|------|------|
| **繞射光波導**（Diffractive Waveguide）⭐ 主流 | 鏡片表面刻奈米光柵，光靠全反射在鏡片內傳播 | 可以很薄（< 2mm）、外觀接近普通眼鏡 | 光效率低（1-5%）、彩虹效應 | Meta Orion、HoloLens、Magic Leap |
| **幾何光波導**（Geometric / Reflective） | 內部鑲入半反射鏡陣列 | 光效率較高、色彩還原好 | 較厚、模具成本高 | Lumus |
| **BirdBath**（半反射鏡 + 曲面鏡） | 類似望遠鏡 BirdBath 光路 | 結構簡單、便宜 | 有鬼影、體積大 | Xreal Air |
| **Pancake** | 偏振折返光路 | 可以很薄、體積小 | 光效率極低（~10%）、主要用於 VR | Apple Vision Pro、Meta Quest 3 |
| **自由曲面稜鏡** | 塑膠非球面稜鏡直接成像 | 成本低 | 體積大、視野小 | 早期 Google Glass、已淘汰 |

→ 術語卡：[Waveguide 入耦合光柵](../../glossary/waveguide-入耦合光柵.md)、[Waveguide 出耦合光柵](../../glossary/waveguide-出耦合光柵.md)、[BirdBath](../../glossary/birdbath.md)、[Pancake 光路](../../glossary/pancake-光路.md)、[奈米壓印 NIL](../../glossary/nil-奈米壓印.md)

---

### 維度 F：代表產品映射

把維度 A~E 組合起來，就是市場上每一副眼鏡的「光學配方」：

| 產品 | 光源 | 色彩 | 晶片 | 合光 | 波導 |
|------|------|------|------|------|------|
| **Meta Orion** | Micro-LED | 單色（綠） | 單片 | — | 繞射 |
| **Snap Spectacles '24** | Micro-LED | 全彩 | 單片 | — | 繞射 |
| **HoloLens 2** | LCoS | 全彩 | 單片 | — | 繞射 |
| **Magic Leap 2** | LCoS | 全彩 | 單片 | — | 繞射 |
| **Xreal Air 2** | Micro-OLED | 全彩 | 單片 | — | BirdBath |
| **Apple Vision Pro** | Micro-OLED | 全彩 | 單片 | — | Pancake（VR/MR）|
| **Lumus Z-Lens** | LCoS | 全彩 | 單片 | — | 反射式（幾何）|
| **原型機用 RGB 多片** | Micro-LED | 多色 | 多片 | X-Cube | 繞射 |

**記憶訣竅**：
- **Meta + Snap** 走 Micro-LED 路線（賭未來亮度贏）
- **Apple + Xreal** 走 Micro-OLED 路線（賭現在全彩贏）
- **微軟 + Magic Leap + Lumus** 走 LCoS 路線（賭成熟技術贏）

---

## AR 產業鏈結構

```
光源廠 ──→ 光引擎組裝廠 ──→ 眼鏡整機廠 ──→ 品牌
  |            ↑                ↑
  |            |                |
  |     Light Engine 組裝   雙眼模組組裝
  |     Panel 對位組裝      Waveguide 對位組裝
  |     Illumination 組裝   Waveguide 檢測
  |
晶圓廠 ──→ Waveguide 壓印廠 ──→ 整機廠
```

每個環節的對位精度要求不同，驅動了不同類型的精密組裝設備需求。

---

## 技術詞對照

| 技術詞 | 背後的意涵 |
|--------|-----------|
| 單色 Micro-LED | Meta Orion 路線，單片晶片，最單純的光路 |
| RGB 三片 + X-Cube | 多片合光方案，組裝複雜度最高 |
| 雙眼 Waveguide 組裝良率 | IPD 對位精度問題，毫米級偏差即失效 |
| 波導 MTF 邊緣劣化 | 波導出耦合光柵均勻性不足 |
| 晶圓級波導刮痕氣泡 | wafer 級光學缺陷檢測需求 |
| Pancake 良率 | 偏振元件 + 曲面鏡堆疊的對位容差極小 |
