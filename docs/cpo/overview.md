# 矽光子 / CPO 最近在紅什麼

> 2024-2026 是矽光子（Silicon Photonics, SiPh）與 CPO（Co-Packaged Optics）從學術論文走進量產的關鍵節點。這篇用 10 分鐘解釋為什麼這幾年它突然變成科技新聞熱詞，以及它在 AI 資料中心扮演什麼角色。

## 30 秒摘要

- **矽光子**：用半導體製程把光學元件（波導、調變器、光偵測器）做在矽晶圓上。**便宜、可大量生產、可與電晶片整合**——這是它的本質賣點。
- **CPO（Co-Packaged Optics）**：把矽光子做的「光引擎」和交換機 ASIC / GPU **封裝在同一個基板上**，距離從原本 PCB 上跑 100 mm 縮到 <10 mm。
- **為什麼紅**：1.6T / 3.2T 以太網路時代，傳統可插拔光模組（QSFP-DD / OSFP）的功耗與訊號完整性撞牆，CPO 是業界公認的下一代解法。NVIDIA、Broadcom、TSMC 都壓寶在這條路。

## 為什麼這幾年突然爆紅

### 1. AI 流量逼出來的頻寬需求

GPT-4 級訓練需要數萬張 GPU 互連，單一 GPU 對外頻寬從 400G 跳到 800G，roadmap 直奔 1.6T / 3.2T。傳統光模組（QSFP-DD 800G）在面板上塞滿了，再往上加密度遇到物理極限——機殼面板就那麼大。

### 2. 可插拔模組撞到能效牆

在 800G 時代，光模組要把電訊號從 ASIC 經過 PCB 跑 100 mm 以上才到模組前端，沿途要 DSP 重定時補償衰減。整顆 DSP 吃掉模組功耗 30% 以上。到 1.6T 時功耗會炸——一台 51.2T 交換機光是光模組功耗就能逼近 1 kW。

### 3. CPO 的關鍵跨越

| 指標 | Pluggable | CPO | 改善 |
|------|-----------|-----|------|
| 每位元功耗 | 15-22 pJ/bit | <5-10 pJ/bit | 降 30-50% |
| 頻寬密度 | 40-70 Gbps/mm | >140 Gbps/mm | 2-3 倍 |
| 延遲 | ~100 ns（含 DSP） | <10 ns（無 DSP） | 10 倍以上 |
| 電訊號距離 | >100 mm PCB | <10 mm 封裝內 | 寄生效應消失 |

縮短電徑後，DSP 可以省掉，這是 CPO 省電的最大來源。

## 不只是 CPO——三種過渡方案

業界其實是漸進演化，不是一步跳到 CPO：

| 方案 | 距離 | 特徵 | 時間窗口 |
|------|------|------|---------|
| **LPO**（Linear-drive Pluggable Optics） | 100 mm+ | 拿掉 DSP 的傳統可插拔 | 2024-2025 |
| **NPO**（Near-Packaged Optics） | 1-5 cm | 光引擎獨立封裝但與 ASIC 在同一塊 PCB | 2024-2025 51.2T |
| **CPO**（Co-Packaged Optics） | <10 mm | 光引擎與 ASIC 在同一封裝載板 | 2025-2026 1.6T 起 |

LPO 是「便宜的妥協」，NPO 是「中繼站」，CPO 是「終極解法」。

## 世代演進時程

| 速率 | 單通道 | CPO 導入 | 代表產品 |
|------|-------|---------|---------|
| 400G | 50G/100G | 2021-2023 | 實驗室 + 早期 NPO |
| 800G | 100G | 2024-2025 | Broadcom Tomahawk 5 Bailly（Meta 100 萬小時驗證） |
| 1.6T | 200G | 2025-2026 | NVIDIA Quantum-X / Spectrum-X CPO、TSMC COUPE 量產預期 |
| 3.2T | 400G | 2027-2028 | 全面 CPO + 3D 堆疊 |

**兩個值得記的時間點**：
- **2025 下半 - 2026**：NVIDIA Quantum-X 出貨、Broadcom Tomahawk 6（102.4T 已於 2025-06 發表）、TSMC COUPE 量產預期
- **2027-2029**：CPO 大規模部署，業界研究機構（如 Yole）預估真正量產主要落在 2029 年

## 產業七層供應鏈

從砂子到 AI 機房，CPO 要經過七層：

```
第 1 層：ASIC / Switch IC      Broadcom Tomahawk、NVIDIA Spectrum-X / Quantum-X、Marvell
   ↓
第 2 層：PIC 設計 + Fab        Intel Fotonix、TSMC COUPE、UMC iSiPP300、GlobalFoundries
   ↓
第 3 層：先進封裝 OSAT         TSMC CoWoS / SoIC、日月光 VIPack、Amkor
   ↓
第 4 層：光引擎組裝            把 PIC + Laser + FAU 組合成 Optical Engine
   ↓
第 5 層：雷射源（EML/DFB/CW）  矽不會發光，雷射必須由 III-V 半導體外掛
   ↓
第 6 層：光纖陣列 FAU / 連接器 把光從晶片導到光纖
   ↓
第 7 層：整機組裝              交換機 / 伺服器 OEM
```

**關鍵冷知識**：矽是間接能隙半導體，**做不出雷射光源**。所以 CPO 的雷射必須由 GaAs / InP 等 III-V 化合物半導體晶片提供，再把雷射 die 黏到矽光子晶圓上（hybrid integration）。這就是為什麼產業鏈裡一定要有專做 III-V 磊晶的廠商。

## 兩個技術核心

矽光子 / CPO 的工程難點集中在兩件事：

1. **製程整合**：把矽（波導、調變器）、III-V（雷射）、光纖（FAU）三種完全不同材料整合到一個封裝內，每種介面都有挑戰。詳見 [CPO 製程環節詳解](process.md)。
2. **光耦合與對位**：光從雷射到 PIC、PIC 到光纖，每一段都會損耗。對位精度從 µm 級進到 nm 級，這是整個 CPO 製程最燒錢、良率最關鍵的環節。詳見 [光耦合與對位](coupling-alignment.md)。

## 一個正在來的變數：被動對位

目前 CPO 主要用 **主動對位（Active Alignment, AA）**——通光、邊看光功率邊調位置，精度高但慢、貴。

學術界與部分廠商已在實驗室展示 **被動對位（Passive Alignment）**：靠機械治具與凸塊定位，不通光直接黏，理論上可以更快更便宜。Yole 等機構預估 2027-2028 可能商業化。

對 CPO 產業意義很大：如果被動對位成熟，整條 AA 設備需求曲線會被重新洗牌。不過今天看到的所有量產線都還是 AA 為主，被動對位主要還在 R&D 階段。

## 延伸閱讀

- [CPO 製程環節詳解](process.md)——八大製程站 + 產業角色分工
- [光耦合與對位](coupling-alignment.md)——精度、術語、業界量產實況
- [供應鏈與分工](supply-chain.md)——全球七層玩家全景
- 術語速查：[PIC](../glossary/pic-光子積體電路.md)、[Fiber Array](../glossary/fiber-array.md)、[Hybrid Bonding](../glossary/hybrid-bonding.md)、[Grating Coupler](../glossary/grating-coupler.md)、[EML / DFB 雷射](../glossary/eml-dfb-雷射.md)
