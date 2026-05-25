# CPO / 矽光子製程環節詳解

> 從砂子到 AI 機房，一顆 CPO 模組要經過八個關鍵製程站。每一站做什麼、有什麼名詞、為什麼難——這篇是站對站的科普導覽。

## 一、30 秒地圖：從砂子到交換機的旅程

```
[矽晶圓]
    ↓  晶圓廠（TSMC / UMC / Tower / GlobalFoundries）
    │  光刻蝕刻波導、摻雜、金屬化
[PIC 晶圓]                        ← 站 1：光刻製造
    ↓  晶圓級測試（Teradyne Photon 100 / ficonTEC）
    │  光損耗、波長、良率 map
[Known Good Die（KGD）]           ← 站 2：晶圓級電光測試
    ↓  切割 dicing
[PIC 裸 die]                      ← 站 3：切割與 die-level AOI
    ↓  光引擎廠
    │  ① Laser die attach → 站 4：Laser → PIC
    │  ② EIC（電子晶片）bonding → 站 5：Hybrid Bonding
    │  ③ FAU 對 PIC → 站 6：FAU → PIC（AA 重戰場）
    │  ④ UV 膠固化 → Post-Weld Shift 補償
[光引擎（Optical Engine / CoC）]  ← 站 7：模組級測試
    ↓  模組封測（ASE / 日月光 / 封測廠）
    │  Optical Engine + ASIC / GPU 共封裝
[CPO 模組]                        ← 站 8：CPO 共封裝
    ↓  交換機 / 伺服器整機廠
[AI 資料中心上架]
```

## 二、產業角色分工

不同公司在不同站，先分清楚誰做什麼：

| 角色 | 在做什麼 | 為什麼存在 |
|------|-----------|-------------|
| **矽光子晶圓廠（SiPh Foundry）** | 製造 PIC 晶圓，做晶圓級測試 | 規模經濟，矽製程要 fab |
| **III-V 化合物半導體晶圓廠** | 做雷射、VCSEL、PD 晶片 | **矽做不出雷射**，必須外掛 |
| **PIC 設計公司** | 設計 PIC 電路，沒有自己的 fab | Fabless 模式 |
| **光引擎廠 / 光元件廠** | PIC + Laser + FAU 組裝成光引擎；光模組量產 | 整合多種異質元件 |
| **先進封裝廠（OSAT）** | CPO 把光引擎 + ASIC 共封裝成一顆 | 系統級封裝 |
| **交換機 / 系統廠** | CPO 模組插進 AI 交換機、GPU | 整機商 |
| **光纖陣列 / FAU 代工** | 把光從晶片導到光纖 | 連接器特化 |

## 三、八大製程站逐站詳解

### 站 1：矽晶圓光刻蝕刻（PIC 製造）

**做什麼**：

- 用 193 nm DUV 光刻機，在 **SOI（Silicon-on-Insulator）** 晶圓上蝕刻奈米波導
- 同時做 **Modulator（MZM / MRM）**、**Grating Coupler**、**PD（光偵測器）** 等被動元件
- **做不出雷射**——矽是間接能隙半導體，不會發光

**關鍵名詞**：

- **MZM（Mach-Zehnder Modulator）**：馬赫-曾德爾調變器，高速長距離主流
- **MRM（Micro-Ring Modulator）**：微環調變器，密度高 CPO 新寵但熱敏感
- **SOI**：矽基絕緣層晶圓，矽光子標準基材
- **DUV**：深紫外線光刻，193 nm 波長
- **Grating Coupler**：光柵耦合器，光從晶圓表面垂直入射 / 出射

**這一站需要 AA 嗎**：❌ Wafer 階段不對位

---

### 站 2：晶圓級測試（Wafer-Level Test）

**做什麼**：

- 晶圓切割前先測，把壞 die 標記出來（**KGD mapping**）
- 量光功率、插入損耗、波長、消光比、PDL
- 溫度循環測試

**為什麼關鍵**：下游光引擎廠拿到 die 已經是 KGD，省下游 yield loss。如果 wafer 階段沒抓出瑕疵，後段可能出現波導漂移、光損增加、熱光失衡、器件早衰。

**關鍵名詞**：

- **KGD（Known Good Die）**：已驗證合格的裸晶
- **光功率 map**：整片 wafer 每個 die 的光輸出分佈圖
- **PDL（Polarization Dependent Loss）**：偏振相關損耗
- **Probe Card**：測試針卡，wafer level 要做光 + 電雙探針

---

### 站 3：晶圓切割（Dicing / Singulation）

**做什麼**：雷射切割或刀切，把整片 wafer 切成幾百上千顆獨立 die。

**潛在問題**：切割碎屑、崩邊、切面粗糙度——這些都會影響後面 edge coupling 的效率。所以切割後通常要再做一輪 die-level AOI（裂紋、崩邊檢查）。

---

### 站 4：雷射 Die Attach（Laser to PIC）

**做什麼**：把 III-V 化合物雷射 die（DFB / EML / VCSEL）放到 PIC 或 submount 上。

**三種對位方式**：

| 方式 | 原理 | 精度 |
|------|------|---------|
| **共晶焊（Eutectic Bonding）** | 用 AuSn 焊料，雷射加熱 in-situ 對位 | µm 級 |
| **被動對位** | 靠 V-groove + 標記對位 | ±1-3 µm |
| **主動對位（AA）** | 通光測試同時調整位置 | sub-µm 至 <200 nm |

**關鍵名詞**：

- **DFB Laser**：Distributed Feedback 雷射，800G/1.6T 主流光源
- **EML**：Electro-absorption Modulated Laser，整合調變器的雷射
- **CW Laser**：連續波雷射，給 CPO 當光源（不自帶調變，靠下游 PIC 上的 MZM 調變）
- **ELSFP（External Laser Small Form-factor Pluggable）**：雷射模組和 CPO 分開放，OIF 標準化中
- **AuSn**：金錫焊料，280°C 熔點
- **KOH V-groove**：矽基材蝕刻出 V 型溝槽，光纖或 die 卡進去（被動對位用）

---

### 站 5：EIC-PIC 整合（Hybrid Bonding）

**做什麼**：

- 電子晶片（**EIC**，做 DSP / TIA / Driver）和 PIC 疊在一起
- **Hybrid Bonding**：銅對銅鍵合 + 介電層融合，間距 <10 µm，比傳統打線短 10 倍
- 背面開 **TSV**（Through-Silicon Via）把電訊號拉到封裝基板

**為什麼重要**：這一站決定 CPO 的頻寬密度，也是 TSMC COUPE 的核心技術。

**關鍵名詞**：

- **EIC（Electronic IC）**：電子晶片，做訊號處理 / 驅動電路
- **Hybrid Bonding**：混合鍵合，先進封裝最前沿技術
- **TSV**：Through-Silicon Via，穿矽通孔
- **2.5D / 3D 封裝**：2.5D 平面並排、3D 上下堆疊
- **COUPE**：台積電的 CPO 封裝平台

---

### 站 6：FAU 對 PIC（光纖陣列精密對位）

**做什麼**：

- 把 8/16/32 根光纖排列的 FAU，對準 PIC 邊緣的耦合器
- 每根光纖要對準到 sub-µm，而且要同時全部對準（多通道平行 AA）
- 鎖定耦光最大點 → UV 膠點膠 → 紫外光固化 → 確認位置沒偏（Post-Weld Shift 補償）

**兩種耦合方式**：

| 方式 | 原理 | 優缺 | 主流應用 |
|------|------|------|---------|
| **Edge Coupling** | 光纖對 PIC 側邊進光 | 插損低、波長不敏感 | CPO 主流，1.6T 高階 |
| **Grating Coupling** | 光纖垂直對 PIC 表面打光 | 對位容忍度高、但插損大、波長敏感 | 測試 / 部分 800G |

**關鍵名詞**：

- **FAU（Fiber Array Unit）**：光纖陣列單元，把 8/16/32 根光纖排成 V-groove
- **多通道 AA**：8-32 根光纖同時對位
- **插入損耗（Insertion Loss）**：光經過耦合點後損失多少 dB，越低越好
- **耦合效率**：通常要求 >70-80%

詳見 [光耦合與對位](coupling-alignment.md)。

---

### 站 7：光引擎封裝 + 模組級測試

**做什麼**：把 PIC + Laser + FAU + EIC + TEC + 散熱整合成一顆光引擎（**Optical Engine / CoC = Chip on Carrier**）。

**關鍵名詞**：

- **OSA（Optical Sub-Assembly）**：光學次模組，光引擎的舊稱
- **Optical Engine / CoC**：光引擎 / Chip on Carrier，CPO 時代稱呼
- **TEC（Thermoelectric Cooler）**：熱電冷卻器，穩定雷射溫度
- **BER（Bit Error Rate）**：位元錯誤率，光通訊核心測項
- **Eye Diagram**：眼圖，訊號品質視覺化
- **OSNR**：光訊噪比

**測項**：光功率、波長、消光比、BER、眼圖、溫度循環、老化測試（reliability burn-in）。

---

### 站 8：CPO 共封裝 + 交換機整合

**做什麼**：

- 把光引擎 + ASIC / GPU 放進同一個封裝載板（2.5D interposer 或 3D 堆疊）
- 銅柱 bumping、underfill、散熱模組、電源管理
- 最終系統組裝到交換機 line card

**關鍵名詞**：

- **Switch ASIC**：交換機核心晶片，Broadcom Tomahawk、Marvell Teralynx 類
- **Interposer**：中介層，2.5D 封裝的載板
- **102.4T**：下一代交換容量目標，需要 64 x 1.6T 端口

## 四、AA 與 AOI 出現在哪幾站

簡單記法：

- **AOI（光學檢測）= 檢查「有沒有瑕疵」**，從晶圓到模組每站都要
- **AA（主動對位）= 把光學元件「對到正確位置」**，集中在 die attach 與 FAU 組裝兩站

| 站點 | AA 需求 | AOI 需求 |
|------|---------|---------|
| 站 1 PIC 晶圓出爐 | ❌ | ✅ 表面缺陷、波導 CD、光柵週期 |
| 站 2 晶圓級電光測試 | ❌ | ✅ 光功率 map、KGD 標記 |
| 站 3 切割後 die | ❌ | ✅ 崩邊、裂紋 |
| 站 4 Laser die attach | ⭐ sub-µm | 部分 die-level 檢查 |
| 站 5 Hybrid Bonding | wafer-level <100 nm | bonding 前後 warpage、對齊 |
| 站 6 FAU → PIC | ⭐⭐⭐ sub-µm 多通道 | 封裝後膠量、對齊、表面污染 |
| 站 7 模組封裝 | 次要的模組內對位 | 模組級 AOI、焊點、外觀 |
| 站 8 CPO 共封裝 | 銅柱 flip-chip 對位 | X-ray、bumping inspection |

## 五、名詞速查

### 速率 / 世代
- **400G / 800G / 1.6T / 3.2T**：每秒傳多少 bit。1.6T = 1.6 兆 bit/秒
- **試產（Pilot Production）**：小批量驗證製程，量產前最後一關
- **量產（Mass Production）**：穩定出貨

### 光源類
- **CW Laser**：連續波雷射，給 CPO 當恆定光源
- **DFB**：Distributed Feedback Laser，單波長穩定
- **EML**：Electro-absorption Modulated Laser，自帶調變器
- **VCSEL**：垂直共振腔面射型雷射，3D sensing / LiDAR / 短距光通訊
- **PCSEL**：Photonic Crystal Surface-Emitting Laser，VCSEL 進階版
- **PD（Photodiode）**：光偵測器，接收端元件
- **ELSFP**：外部雷射模組（CPO 雷射獨立封裝標準）
- **ELS（External Light Source）**：外部光源

### 封裝 / 模組類
- **PIC**：Photonic Integrated Circuit，光子積體電路
- **EIC**：Electronic IC，電子晶片（配 PIC）
- **FAU**：Fiber Array Unit，光纖陣列單元
- **OSA**：Optical Sub-Assembly，光學次模組
- **Optical Engine / CoC**：光引擎 / Chip on Carrier
- **CPO**：Co-Packaged Optics，共同封裝光學
- **NPO**：Near-Packaged Optics，過渡方案
- **LPO**：Linear-drive Pluggable Optics，取消 DSP 的可插拔模組
- **AOC**：Active Optical Cable，有源光纜

### 製程術語
- **Hybrid Bonding**：混合鍵合（銅對銅 + 介電層）
- **Edge Coupling**：光纖對 PIC 側邊耦光（CPO 主流）
- **Grating Coupling**：光柵耦合（垂直耦光）
- **V-groove**：V 型溝槽，被動對位結構
- **AuSn**：金錫焊料
- **UV Curing**：紫外線固化
- **Passive Alignment**：被動對位，靠結構不通光
- **Active Alignment（AA）**：主動對位，通光邊測邊調
- **Post-Weld Shift（PWS）**：焊後位移（膠縮造成）

### 檢測術語
- **AOI**：Automated Optical Inspection，自動光學檢測
- **Wafer AOI**：晶圓級光學檢測
- **CD-SEM**：Critical Dimension SEM，線寬量測用掃描電鏡
- **X-ray Inspection**：X 光內部檢測
- **IQT**：Image Quality Test，影像品質測試
- **BER / Eye Diagram / OSNR**：通訊測項

### 產業角色類
- **Foundry**：晶圓代工廠
- **OSAT**：Outsourced Semiconductor Assembly and Test，委外封測廠
- **IDM**：Integrated Device Manufacturer，整合製造廠
- **Fabless**：無晶圓廠設計公司

## 延伸閱讀

- [矽光子 / CPO 最近在紅什麼](overview.md)——產業全景與時程
- [光耦合與對位](coupling-alignment.md)——AA 精度、五大環節、業界設備
- [供應鏈與分工](supply-chain.md)——全球七層玩家
- 術語卡：[PIC](../glossary/pic-光子積體電路.md)、[Fiber Array](../glossary/fiber-array.md)、[Hybrid Bonding](../glossary/hybrid-bonding.md)、[Grating Coupler](../glossary/grating-coupler.md)、[EML / DFB 雷射](../glossary/eml-dfb-雷射.md)、[TEC 熱電冷卻器](../glossary/tec-熱電冷卻器.md)
