# 光耦合與對位

> CPO 真正燒錢、決定良率的環節在這。一顆 3.2T 模組可能含 32 個光纖通道，每個通道都要把光從 PIC 引到光纖、損耗控制在 1 dB 以內、且能撐住 -40°C 到 85°C 溫度循環。這篇詳細拆解業界怎麼做、精度要求到什麼程度、為什麼難。

## 一、為什麼對位這麼難

矽光子裡，光在 **波導**（waveguide）中傳輸，波導截面通常只有 **0.5 µm × 0.22 µm 量級**——比人類頭髮細 100 倍。要把雷射的光或外部光纖的光精準塞進這條微小通道，**任何 µm 級的偏移都會造成可觀的功率損失**。

幾個直覺數字：

- **1 µm 橫向偏移** → 約 3 dB 損耗（一半功率沒了）
- **1° 角度偏移**（grating coupler）→ 30-67% 功率下降
- **目標耦合損耗**：業界主流量產目標 **<1 dB**，高效率設計 <0.5 dB，研究級 <0.3 dB

換句話說：對位精度要求大致是 **<0.5 µm 橫向**、**角度 <0.3°**。這在傳統機構設計裡是不可能徒手達到的，必須靠**主動對位（Active Alignment, AA）**——通光、邊看功率邊移動、找到最佳點再黏住。

## 二、三種精度名詞（不可混用）

業界談對位精度有三個常被混為一談的詞，但物理意義完全不同：

| 術語 | 物理意義 | 典型值（高階設備） |
|------|---------|----------|
| **解析度**（MIM, Minimum Incremental Motion） | 最小可執行運動步距 = 控制器最小指令單位 | 5-50 nm |
| **重複精度**（Bidirectional Repeatability） | 同一目標點來回多次定位的一致性 | 15-50 nm |
| **絕對精度**（Position Tolerance） | 相對絕對座標的累積定位誤差 | 50-500 nm |

工程意義：
- 解析度好不代表重複精度好（馬達能走 5 nm 一步，但每次落點可能差 50 nm）
- 重複精度好不代表絕對精度好（每次都很精準黏在同個位置，但那個位置本身就偏了）
- 量產實際關心的是「**重複精度** + 光功率回授後的耦合一致性（dB）」

## 三、CPO 對位的五大環節

CPO 製程裡有五段不同的對位挑戰，精度要求差兩三個數量級：

### 3.1 Laser → PIC（雷射對波導）

矽不會發光，雷射 die（GaAs / InP）必須外掛到 PIC 上。耦合方式有兩種：

- **Edge coupling**（端面耦合）：雷射的光從 PIC 邊緣斜面射入波導。精度需求 **±200 nm 級**
- **Grating coupler**（光柵耦合）：光從 PIC 表面垂直射入光柵後彎進波導。對**角度極敏感**（1° 偏移可能損失 3-5 dB）

<!-- IMAGE_GEN
target: docs/assets/images/cpo-coupling-3-methods.png
description: CPO 光耦合三種方式對比（Edge Coupling / Grating Coupler / Fiber Array）
style_base: Clean educational schematic for a technical wiki. White background, flat 2D side-view cross-section, black labels, simple geometry. Textbook diagram style.
prompt: |
  Three side-by-side cross-section diagrams showing different optical coupling methods to a Photonic Integrated Circuit (PIC).

  Each panel shows a horizontal silicon PIC chip (gray slab labeled "Silicon PIC" with a thin waveguide line inside).

  Panel 1 — "Edge Coupling":
    A laser die (small box labeled "Laser (InP)") placed at the left edge of the PIC. Light exits the laser horizontally and enters the PIC waveguide from the cleaved edge. Light path drawn as a horizontal red arrow.
    Annotation: "±200 nm alignment" / "Low loss < 1 dB"

  Panel 2 — "Grating Coupler":
    A laser die above the PIC pointing downward at ~10° from vertical. Light hits a small sawtooth grating structure etched on top of the PIC surface, which redirects light horizontally into the waveguide. Light path drawn as an arrow bending 90° at the grating.
    Annotation: "Vertical access" / "Angle-sensitive (<0.3°)" / "Wafer-testable"

  Panel 3 — "Fiber Array (FAU)":
    A V-groove fiber array unit (a small block with multiple parallel fibers, shown as 4 horizontal cylinders) butt-coupled to the right edge of the PIC. Multiple waveguides inside PIC align to each fiber. Light flows from PIC out to fibers horizontally.
    Annotation: "Multi-channel parallel" / "±0.5 µm alignment per channel"

  Style: flat 2D cross-section, clean labels, light gray PIC with darker waveguide line, red light arrows. Aspect 16:9.
-->

![CPO 光耦合三種方式](../assets/images/cpo-coupling-3-methods.png)

| 對位指標 | 規格 |
|------|------|
| 典型精度要求（edge coupling） | ±200 nm |
| 1 dB 容忍度（SiN edge coupler） | 橫向 ±0.5 µm、縱向 ±0.5-0.75 µm |
| Grating coupler 角度敏感度 | 1° 偏移 → 30-67% 功率下降 |
| 業界主流耦合損耗目標 | <1 dB |

### 3.2 FAU → PIC（光纖陣列對波導）

**整個 CPO 製程最耗時、挑戰最大的段**。一顆 3.2T 模組可能含 32 個光纖通道，全部要同時對好。

不同 coupler 設計犧牲不同維度：

| Coupler 類型 | 1 dB 橫向容忍度 | 典型應用 |
|------------|--------------|---------|
| Edge coupler（MIT free-form） | ±0.5 µm | 1.6T / 3.2T 高階 |
| Edge coupler（SiN, 1500nm） | ±2 µm | 800G-1.6T 中階（量產最廣） |
| Expanded-beam + microlens | **±25 µm** | CPO 模組盲插 |
| Grating coupler | 角度敏感 <0.3° | Wafer test / 特化方案 |

**Expanded-beam 是有趣的妥協**：故意把光擴成大束（犧牲耦合損耗 1.4-1.75 dB），換到 ±25 µm 對位容忍度——這讓 CPO 模組可以**盲插**而不必精密 AA。產業是否走這條路會大幅改變設備市場樣貌。

### 3.3 多通道並行對位（Parallel AA）

逐一對 32 個通道 = 32 倍時間。業界已普遍採 **Parallel AA**：

- 一次同步對多通道
- 用功率回授梯度搜尋演算法找全域最優
- 高階設備可在 **<1 秒內把所有通道調到 0.2 dB 以內**

這是設備商核心 IP 所在——機械只是基底，演算法才是價值。

### 3.4 膠縮補償（Post-Weld Shift, PWS）

對好位置後要用 **UV 膠**固化定位。問題：UV 膠固化時會收縮，造成 **0.5-2 µm 的位置偏移**——這個偏移量遠大於原本的對位精度。

業界解法：

- **主動補償**：固化過程中持續監測光功率，動態調整位置抵銷收縮（ficonTEC ASSEMBLYLINE 已具備）
- **預補償**：事先把對位點偏一個固定值，預期固化後正好落在最佳點
- **被動容忍**：選 expanded-beam 等高容忍 coupler，膠縮幾百 nm 不影響太多

### 3.5 溫度循環下的對位穩定性

CPO 模組要符合 **Telcordia GR-468-CORE** 等電信級可靠度規範：

| 測試 | 規格 |
|---------|------|
| Temperature Cycling | −40°C 至 +85°C，100-500 cycles |
| Damp Heat / THB | 85°C / 85% RH，1000-2000 h |
| HTOL | 高溫壽命 2000 h 級 |
| 對位穩定性目標 | 溫度循環下對位漂移 ±0.5 µm 以內 |

這對封裝結構設計、膠材選擇、熱膨脹係數匹配都是壓力。

## 四、耦合損耗 vs 對位精度速查表

工程上「我要 X dB 損耗」對應「對位要 Y nm 精度」：

| 目標耦合損耗 | 對應 1 dB 橫向容忍度 | 對應 AA 設備精度要求 | 量產實況 |
|--------|-------------------|-------------------|---------|
| <0.3 dB | ±0.5 µm | 20-50 nm 解析度 | ❌ 研究級，量產未達成 |
| <0.5 dB | ±0.5-1 µm | 50 nm 解析度 | ⚠️ 高效率 edge coupler 少數設計 |
| **<1 dB** | ±0.5-2 µm | **100-200 nm 解析度** | ✅ **主流量產目標** |
| 1-1.75 dB | ±1.8-25 µm | µm 級即可 | ✅ Expanded-beam / imec ORDL |

## 五、業界 AA 設備一覽

CPO 對位設備市場主要玩家：

| 設備商（國家） | 強項 | 代表產品 |
|-------|------|-----------|
| **PI**（德） | 運動控制、壓電平台 | FMPA + NanoCube（解析度 50 nm MIM，<15 nm 雙向重複） |
| **ficonTEC**（德） | CPO 封裝線標竿 | ASSEMBLYLINE A100（5 nm 解析、±50 nm 重複，含膠縮主動補償） |
| **Aerotech**（美） | 高速多通道 | PICAlign（<1 秒調至 0.2 dB 以內，6 DOF） |
| **MRSI / Mycronic**（瑞典） | Die bonding 量產 | MRSI-S-HVM（±0.5 µm @3σ） |
| **SÜSS MicroTec**（德） | Wafer bonding | MA/BA8（0.25-0.5 µm wafer alignment） |
| **Newport / MKS**（美） | Wafer-level SiPh | Hexapod 6 DOF |

各家設備價位差距大、規格定義略有不同，實際選型還是要看製程段（laser-to-PIC vs FAU-to-PIC vs wafer-level）。

## 六、業界規範

CPO 量產要符合幾份關鍵業界規範：

| 規範 | 涵蓋內容 |
|---------|------|
| **OIF-Co-Packaging-3.2T-Module-01.0** | 3.2T CPO 模組電光介面、Return Loss、PDL 等 |
| **IEEE 802.3cu** | 400GBASE-FR4 / LR4 光學規範 |
| **IEEE 802.3cd** | 400GBASE-DR4 光學規範 |
| **Telcordia GR-468-CORE** | 光元件可靠度測試（溫度循環、濕熱、壽命） |
| **CW-WDM MSA** | O-band 8/16/32-wavelength 雷射光源規格 |

## 七、一個正在進場的變數：被動對位

到這裡描述的都是「主動對位」——通光邊看邊調。學術界與部分廠商已展示 **被動對位（Passive Alignment）**：

- 靠機械治具與凸塊（bump / pedestal）精準定位
- 不通光直接黏，憑機構公差控制對位精度
- 實驗室已展示 **<300 nm 被動對位**

優點：快、便宜、易自動化。挑戰：機構公差累積、材料熱脹冷縮、批次間一致性。

Yole 等機構預估 2027-2028 商業化可能成熟，屆時 CPO 對位產業生態會被顯著重塑。

## 延伸閱讀

- [矽光子 / CPO 最近在紅什麼](overview.md)——背景與產業節奏
- [CPO 製程環節詳解](process.md)——對位放在製程哪一站
- 術語：[PIC](../glossary/pic-光子積體電路.md)、[Fiber Array](../glossary/fiber-array.md)、[Grating Coupler](../glossary/grating-coupler.md)、[Hybrid Bonding](../glossary/hybrid-bonding.md)、[EML / DFB 雷射](../glossary/eml-dfb-雷射.md)
