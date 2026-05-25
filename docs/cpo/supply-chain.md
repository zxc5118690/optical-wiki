# 供應鏈與分工

> CPO 不是一家公司的事——從矽晶圓代工到最終 AI 機房，整條鏈牽涉十幾種角色、橫跨美歐台日韓的公司。這篇把全球玩家放在七層架構裡，讓你看名字時知道他在做什麼。

## 一、全球 CPO 供應鏈七層

```
第 1 層：ASIC / Switch IC         Broadcom Tomahawk、NVIDIA Spectrum-X / Quantum-X、Marvell Teralynx
   ↓
第 2 層：PIC 設計 + Fab           Intel Fotonix、TSMC COUPE、UMC（iSiPP300）、GlobalFoundries、Tower
   ↓
第 3 層：先進封裝 OSAT            TSMC CoWoS / SoIC、日月光 VIPack、Amkor
   ↓
第 4 層：光引擎組裝               台日韓的光引擎廠（PIC + Laser + FAU 組合）
   ↓
第 5 層：雷射源（EML / DFB / CW） Lumentum、Coherent、聯亞光電、VPEC、鴻海 FIT（ELSFP）
   ↓
第 6 層：光纖陣列 FAU / 連接器    Fiberdyne、SENKO、上詮、Browave
   ↓
第 7 層：整機組裝                 Quanta QCT、鴻海、緯穎、英業達
```

## 二、每一層在做什麼

### 第 1 層：交換機 ASIC / Switch IC

最上游的客戶，定義整個 CPO 的規格與時程。代表：

- **Broadcom**：Tomahawk 系列交換機晶片，Tomahawk 6（TH6）於 2025-06 發表 102.4T，明確支援 CPO
- **NVIDIA**：Quantum-X（InfiniBand）與 Spectrum-X（Ethernet）兩條 CPO 產品線，2025-2026 投放
- **Marvell**：Teralynx 系列 + 客製化 XPU
- **Cisco**：silicon-one G200

這些公司不自己做光，但他們的 SoC roadmap 決定下游所有人的節奏。

### 第 2 層：矽光子晶圓代工（SiPh Foundry）

製造 PIC 晶圓的人。代表：

- **TSMC COUPE**：台積電的 CPO 整合平台，2026 量產預期
- **Intel Fotonix**：Intel 自家矽光子製程
- **UMC iSiPP300**：聯電 12 吋 SiPh，2025-12 宣布，2026-2027 risk production
- **GlobalFoundries 9WG / 12WG**：通用矽光子製程
- **Tower Semiconductor**：以色列 SiPh 老牌
- **imec**：歐洲非營利 R&D，許多 SiPh 製程的源頭

### 第 3 層：先進封裝 OSAT

把 CPO 真的「封」起來的人。代表：

- **TSMC**：CoWoS / SoIC，COUPE 是其中專為 CPO 設計的平台
- **日月光 ASE**：VIPack 平台明確支援 CPO
- **Amkor**：美系 OSAT，CPO 早期布局

### 第 4 層：光引擎組裝（Optical Engine Assembly）

把 PIC、雷射、FAU、EIC 整合成一顆「光引擎」的人。這是 **CPO 製程中對位精度最關鍵的環節**。

全球分布：

- **美系**：Coherent、Lumentum 部分產線、Intel 自有
- **歐系**：Sicoya、SiPearl 等新創
- **日系**：Furukawa、住友
- **韓系**：三星部分布局
- **台系**：多家光通訊廠商（具體公司見台灣產業報告）

### 第 5 層：雷射源供應商

矽不會發光，所有 CPO 都需要外部雷射。雷射 die 的供應商：

- **Lumentum**：DFB / EML 大宗供應
- **Coherent**（前身 II-VI + Finisar）：另一大頭
- **聯亞光電（LandMark）**：台灣 EML / DFB / CW laser 磊晶廠
- **VPEC（全新光電）**：GaAs / InP 化合物半導體磊晶
- **鴻海 FIT（Hon Teng）**：ELSFP 外部雷射模組
- **Innolume**：歐系，特殊波長雷射

### 第 6 層：FAU / 光纖連接器

把光從晶片「導出去」進入光纖網路：

- **Fiberdyne Labs**：美系 FAU 老牌
- **SENKO**：日系連接器大廠
- **上詮 / Browave**：台系
- **PHIX Photonics**：歐系 SiPh-FAU 特化

### 第 7 層：整機組裝（ODM）

CPO 模組最終裝進交換機或 AI 機架的人：

- **Quanta QCT / 廣達**：白牌交換機與 AI 伺服器
- **鴻海 Foxconn**：AI 機架整合
- **緯穎 Wiwynn**：Rack-scale AI 系統，2026 與 Ayar Labs 合作展出 CPO
- **緯創 Wistron**：AI 伺服器
- **英業達 Inventec**：AI 機架

## 三、為什麼這條鏈這麼長

幾個 CPO 獨有的供應鏈特性：

### 跨材料整合

矽（PIC）、III-V 化合物半導體（雷射）、玻璃 / 石英（光纖）三種完全不同物理特性的材料要疊在一起。每種材料的廠商背景、製程能力、認證體系都不同，很難由單一公司垂直整合。

### Fab-OSAT 界線模糊

傳統半導體 fab 做晶圓、OSAT 做封裝。但 CPO 把 Hybrid Bonding 拉進 fab（TSMC COUPE）、又把光引擎組裝放在中間層——傳統分工的邊界正在被改寫。

### 設備供應商高度集中

CPO 對位精度（nm 級）、Hybrid Bonding 設備（EVG / SUSS 雙寡頭）、晶圓級光學測試（Teradyne / ficonTEC）這些關鍵設備都集中在少數幾家——歐德美 3-5 家壟斷全球出貨。台灣設備廠多在組裝 / 檢測段切入，AA 與 wafer bonding 主機仍以國際大廠為主。

## 四、業界規範與標準組織

CPO 的跨廠互通性靠這些組織制定的標準維持：

| 組織 | 涵蓋 |
|---------|------|
| **OIF（Optical Internetworking Forum）** | Co-Packaging Module IA（如 3.2T IA 2023-03）、ELSFP 等 |
| **IEEE 802.3** | 以太網路光學標準（cu / cd / db） |
| **CW-WDM MSA** | O-band 多波長 CW 雷射源規格 |
| **OFC / ECOC** | 業界最大技術會議，新發表常在這 |
| **Telcordia GR-468** | 光元件可靠度測試標準 |

## 延伸閱讀

- [矽光子 / CPO 最近在紅什麼](overview.md)
- [CPO 製程環節詳解](process.md)
- [光耦合與對位](coupling-alignment.md)
