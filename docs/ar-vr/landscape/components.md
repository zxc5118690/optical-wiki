# AR 眼鏡零件體系圖

> **跟 AR眼鏡技術體系圖 的差別**:
> - 技術體系圖 = 光學維度（六大技術維度，選什麼技術）
> - **零件體系圖 = 物理維度**（實體有哪些零件、怎麼組起來、誰做哪一塊）

---

## 總覽:一副 AR 眼鏡長什麼樣

```
┌─────────────────────────────────────────────────────┐
│                  AR 眼鏡整機                          │
│  ┌───────────────────────────────────────────────┐  │
│  │           鏡框 / 機身(Frame)                 │  │
│  │  ┌──────────┐           ┌──────────┐         │  │
│  │  │ 左眼模組  │           │ 右眼模組  │         │  │
│  │  │          │           │          │         │  │
│  │  │ 光機     │ ═光路═►   │ 光機     │         │  │
│  │  │ Waveguide│           │ Waveguide│         │  │
│  │  └──────────┘           └──────────┘         │  │
│  │                                               │  │
│  │  電子模組:SoC、電池、相機、IMU、喇叭、麥克風   │  │
│  └───────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
```

**AR 眼鏡 = 光學系統(左右各一套) + 電子系統 + 結構件**

這份文件聚焦**光學系統**。

---

## 四層組裝體系(光學系統)

從最小的零件往上組,四個層級:

```
Layer 1: 原物料層(晶片、光學元件)
   ↓ 組裝
Layer 2: 次模組層(光引擎、合光模組、投射鏡頭)
   ↓ 組裝
Layer 3: 模組層(光機 Line Engine、Waveguide 模組)
Layer 4: 整機層(整副眼鏡)
```

---

## Layer 1:原物料層(Component)

### 1a. 光源晶片(Display)
| 零件 | 說明 | 主要供應商 |
|------|------|-----------|
| Micro-LED 面板 | 自發光晶片,目前主流 0.13 吋 800×600 | JBD、友達、Porotech |
| Micro-OLED(OLEDoS) | 矽基 OLED | Sony、京東方、視涯 |
| LCoS | 液晶矽基,需背光 | Himax、索尼、JVC |
| DLP | TI 微鏡陣列(獨家) | TI 德儀 |
| VCSEL | 垂直雷射,未來候選 | II-VI、Lumentum |

**單位**:面板尺寸以**對角線吋數**計(0.13"、0.08"),像素間距以 **μm** 計(4μm、2.5μm)。

詳見 Micro-LED技術、VCSEL

### 1b. 光學元件(Optics)
| 零件 | 功能 | 備註 |
|------|------|------|
| **X-Cube** | 四片十字合光稜鏡，R/G/B 三色從三個方向進入、合成一束彩色光輸出 | AR 業界主流合光方案 |
| **Dichroic Mirror**（二色鏡） | X-Cube 每個接合面的核心鍍膜，選擇性反射/透射特定波長 | 鍍膜技術 |
| **Freeform Prism** | 自由曲面稜鏡，一塊搞定折射+反射+放大 | 早期 AR 方案，現已少見 |

詳見 X-Cube、Dichroic_Mirror、Freeform_Prism

### 1c. Waveguide 原料(Waveguide Substrate + Grating)
| 零件 | 功能 | 說明 |
|------|------|------|
| Waveguide 基板 | 薄玻璃/塑膠板,光的高速公路 | 折射率高的特殊玻璃 |
| **入耦合光柵(In-Coupler)** | 把投影光「塞進」波導 | 繞射/反射/全息三種 |
| **出耦合光柵(Out-Coupler)** | 從波導「放出」光射向眼睛 | **良率瓶頸,顯示設備廠有技術** |
| 擴瞳光柵(EPE) | 擴大 Eyebox(瞳孔複製) | Diffractive 波導必備 |

**關鍵認知**:Waveguide 的良率難點在**光柵**(In/Out-Coupler),不在玻璃本身。詳見 Waveguide_入耦合光柵、Waveguide_出耦合光柵、波導技術分類

### 1d. 結構件 / 輔料
- **Holder(機構支架)**:固定光源/鏡頭/合光元件的載體
- **UV 膠 / 點膠材料**:組裝時固定位置(見 UV-Curing、Dispensing)
- **散熱片 / 導熱膠**:Micro-LED 高亮度發熱必要

---

## Layer 2:次模組層(Sub-module)

把 Layer 1 的零件組成功能模組:

### 2a. 光引擎(Light Engine / Line Engine)
**組成**:光源 + 合光元件 + Holder

```
Micro-LED(R) ─┐
Micro-LED(G) ─┼─► X-Cube ─► 全彩光
Micro-LED(B) ─┘
```

**對應術語**:X-Cube與光機組裝 AA

### 2b. 合光模組(Combiner Module)
X-Cube **自己就是一個次模組**，需要高精度組裝四片稜鏡（每個接合面有 Dichroic 鍍膜）貼合。

### 2c. 投射鏡頭組(Projection Lens)
多片透鏡(通常 5-8 片)疊起來,把光源影像放大並投射出去。
- 精密光學廠光、AR 光學廠、光學模組廠是這塊的強廠
- **3D Print 鏡片** = 新興快速打樣技術

---

## Layer 3:模組層(Module) — AA 製程的核心環節

### 3a. 光機(Light Engine 整顆 / Projector)
```
光引擎 (2a) + 合光模組 (2b) + 投射鏡頭 (2c) + Holder
   = 一整顆「光機」
```

**這個層級就是業界常講的「光機」「Projector」「Line Engine」**。市面上常見的光機方案，例如 DLP 系列（FOV 40-50°，歐洲廠商主推）與 Micro-LED 單綠系列（如 JBD 0.13" / 800×600，FOV 約 31°）。

AA 製程就是**把光源、合光、鏡頭在多軸平台上精準對齊 → 點 UV 膠固化**，產出一顆合格光機。

詳見 [AA 主動對位](../assembly/aa-principle.md)。

### 3b. Waveguide 模組
```
Waveguide 基板 + In-Coupler + Out-Coupler + EPE + 邊框/膠
   = 一片可以當眼鏡鏡片用的 Waveguide
```

### 3c. 「光機 + Waveguide」耦合(這是組裝關鍵)
光機產生的影像必須**精準對準 Waveguide 的 In-Coupler** → 這又是一次 AA。

**光機到 Waveguide 的耦合良率**是整條產線的最大痛點之一。

---

## Layer 4:整機層(Assembly)

```
左眼(光機 + Waveguide) + 右眼(光機 + Waveguide) + 鏡框 + 電子模組
   = 整副 AR 眼鏡
```

- **鏡框(Frame)**:塑膠/金屬機構件,塞光學模組進去
- **電子模組**:SoC(Snapdragon XR)、電池、IMU、相機、喇叭、麥克風
- **整機校調**:雙眼對齊(IPD)、影像色彩校正、整機光學驗證

---

## 供應鏈分工對照(零件誰做、誰組)

```
Layer 1 原物料:
 ├─ 面板:JBD(Micro-LED)、友達(Micro-LED)、Porotech、Sony(OLEDoS)
 ├─ 光學元件(X-Cube/Lens):AR 光學廠、顯示設備廠
 ├─ Waveguide 基板:康寧、Schott
 └─ 光柵:Lumus、Dispelix、WaveOptics、中光電(OOC 強項?)

Layer 2 次模組(光引擎/合光/鏡頭):
 ├─ 光引擎整合:中光電、JBD(自己垂直整合)
 ├─ 投射鏡頭組:AR 光學廠

Layer 3 模組(光機/Waveguide 模組):
 ├─ 光機:中光電 V3/V9、JBD、廣達 OE
 ├─ Waveguide 模組:Lumus、中光電、廣達 OE
 └─ 光機 ↔ Waveguide 耦合:需求方多,少數 ODM 可做

Layer 4 整機:
 └─ ODM:廣達、歌爾(AAC 接手的卓光)、立訊、鴻海
```

---

## 「向上/向下整合」是什麼意思

面板廠原本只做 **Layer 1a(面板)**,但近年產業趨勢出現整合動作:
- **向下整合**:往 Layer 2-3 走,自己做光引擎、Waveguide
- **向上整合**:往 Layer 4 走,直接做整機

業界觀察到的兩種整合路徑:
- 部分面板廠的整合動作偏被動,只在客戶指定下與光機廠合作,屬短期配合
- 部分 ODM(如廣達 OE 事業群)則明顯走全線整合:自製光機、Waveguide,再用其他 BU 做方案串接,這類整合對既有光機/模組廠的競爭壓力較大

---

## AA 製程(Active Alignment)在哪幾層發生

**AA 不是只發生一次,是整條產線多次發生**:

| AA 點 | 對位對象 | 精度需求 | 誰做 |
|-------|---------|---------|------|
| **AA-1** 光引擎內 | R/G/B 單色面板對 X-Cube | 亞微米級 | 光機廠 |
| **AA-2** 投射鏡頭對光源 | 鏡頭光軸對齊光源 | 微米級 | 光機廠 |
| **AA-3** 光機對 Waveguide | 光機出光 → In-Coupler | 微米級 | 模組廠 |
| **AA-4** 雙眼對齊 | 左右眼影像 IPD 對齊 | 整機層 | 整機廠 |

精密組裝設備主要應用於 **AA-1、AA-2、AA-3** — **Layer 2 到 Layer 3 的環節**。

詳見 AA主動對位

---

## 常見術語對照表（零件在哪一層）

| 常見講法 | 實際指的 | 在哪一層 |
|----------|---------|---------|
| Display、面板 | 光源晶片 | 1a |
| Panel | 通常指 Micro-LED/OLEDoS 面板 | 1a |
| X-Cube | 合光稜鏡 | 1b |
| Freeform、稜鏡 | Freeform Prism | 1b |
| Lens、鏡頭、投射鏡頭 | 投射鏡頭組 | 1b / 2c |
| Grating、光柵 | Waveguide 光柵(In/Out-Coupler) | 1c |
| WG、波導 | Waveguide 模組 | 1c / 3b |
| Light Engine、Line Engine(LE)、光引擎 | 光源+合光+Holder | 2a |
| **OE(Optical Engine)** | 同 Light Engine,CPO/JBD 圈常用講法(如「JBD OE」);亦可指廣達 OE 事業群(同名部門) | 2a / 3a |
| **光機、Projector、投影機** | **整顆光機(2a+2b+2c+Holder)** | **3a** |
| Combiner | 合光模組,或指 Waveguide(看上下文) | 2b / 3b |
| 光機貼合、Coupling | 光機對 Waveguide 的 AA | AA-3 |
| **框膠、貼合框膠** | **Waveguide 邊緣密封** | 1d / 3b |
| IPD 校正 | 雙眼對齊 | AA-4 |

---

## 技術層級判讀

AA 的本質是「把零件精準對齊 → 固化」，Layer 2-3 是整條光學產線良率的核心關卡。

名詞釐清：聽到下列詞彙時，先確認屬於哪一層，才能對應正確的供應鏈位置：
- 「光機」 → 是**光引擎(2a)還是整顆光機(3a)**
- 「Waveguide」 → 指**基板?光柵?整片模組?**
- 「貼合」 → 是**光機對 WG(AA-3)還是 WG 框膠(1d)**?

---

## 延伸
- AR眼鏡技術體系圖 — 光學維度（六大技術維度），本圖的姊妹篇
- AR光機技術演進 — Layer 3a 的歷史演進(碗公 → Freeform → Waveguide)
- AR光學架構 — 光路細節
- AA主動對位 — AA-1/2/3 的實際製程
- X-Cube、Dichroic_Mirror — Layer 1b/2b
- Waveguide_入耦合光柵、Waveguide_出耦合光柵 — Layer 1c
- Freeform_Prism、Off-Axis_Catadioptric — 光機架構
