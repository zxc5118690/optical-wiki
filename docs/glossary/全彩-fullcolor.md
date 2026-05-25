# 全彩 Full Color（單片全彩 Micro-LED）

AR 眼鏡彩色化的終極目標：在**同一片晶片**上同時整合 R/G/B 三色 sub-pixel，不需要合光稜鏡，一片晶片輸出完整彩色影像。

## 原理

傳統多色方案需要三顆晶片 + 合光稜鏡；全彩方案在單片晶片上每個像素由 R/G/B 三個 sub-pixel 組成，直接發出彩色光。

## 技術挑戰

### 1. 材料不相容
- **藍色/綠色 Micro-LED**：InGaN 材料系，磊晶在藍寶石或 GaN 基板
- **紅色 Micro-LED**：AlGaInP 材料系，磊晶條件完全不同

要把兩種材料整合在同一基板，目前業界有幾個方向：
- Wafer bonding（晶圓鍵合）
- Quantum dot 色轉換層（把藍光轉成紅/綠）
- Monolithic III-nitride（全 GaN 系）

### 2. 效率下降（Efficiency Droop）
Micro-LED 越小，側壁缺陷的比例越高，發光效率越低。< 5 μm 的 sub-pixel 效率驟降。

### 3. 成本

現階段全彩 Micro-LED 晶片價格遠高於三片式方案，規模化前難以量產。

## 時間預估

| 時間 | 狀態 |
|------|------|
| 2024–2026 | 研究室展示 |
| 2026–2028 | 小規模試產 |
| 2028+ | 預期量產導入，取代多色方案 |

## 延伸閱讀

- [多色（Dichromatic）](多色-dichromatic.md) — 目前主流彩色方案
- [Micro-LED 技術](../ar-vr/light-engine/micro-led.md)
- [巨量轉移](巨量轉移-masstransfer.md)
