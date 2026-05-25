# AR 光機技術演進

> **一張圖看懂**:頭戴顯示光學從「碗公」壓縮到「眼鏡片」經歷了三代,每代縮小 5-10 倍體積。

## 三代演進表

```
  1990-2010         2010-2020            2020+
  ═══════════       ═══════════          ═══════════
  雙目大碗公          Freeform Prism       Waveguide
  (Catadioptric)     (自由曲面稜鏡)       (波導)
  
  像潛水鏡            像厚眼鏡             像普通眼鏡
  每眼 10cm+          每眼 1.5cm          每眼 2mm
  每眼 200g           每眼 10g            每眼 3g
  軍規/工業           工業/消費 AR         消費 AR
```

## 第一代:Off-axis Catadioptric(離軸折反射式)

**光路**:側邊顯示器 → 大曲面反射鏡 → 眼睛

**特徵**:
- 每眼一顆「碗公」凸在臉前,厚 8-15cm
- 代表:Sony HMZ、Oculus DK1、早期軍用夜視鏡
- **為什麼大**:光學放大需要焦距,鏡子不能做小

目前多數產品已升級到第二代，此架構主要存在於舊系統或特殊用途（見 Off-Axis_Catadioptric）。

## 第二代:Freeform Prism(自由曲面稜鏡)

**光路**:一塊實心稜鏡 → 三個自由曲面同時做折射/反射/放大

**特徵**:
- 厚 10-15mm、每眼 ~10g
- 體積比第一代小 5-10 倍
- 幾何光學,畫質好,但 **Eyebox 偏小**(8-10mm) → 適合受訓使用者

目前企業級 AR 頭戴的常見光學架構（見 Freeform_Prism）。

## 第三代:Waveguide(波導)

**光路**:薄玻璃板內,光在板內全反射傳遞,耦入 → 耦出

**三種耦合方式**:
| 類型 | 代表產品 |
|------|---------|
| Diffractive(繞射光柵) | HoloLens 2、Magic Leap 2 |
| Reflective(幾何反射陣列) | Lumus、Epson 新機 |
| Holographic | Sony、Digilens |

**特徵**:
- 厚 1-2mm、每眼 2-3g
- 幾乎像普通眼鏡
- **缺點**:光效率低(繞射型 <10%)、彩虹紋、eyebox 不均

## VR 平行線:Fresnel → Pancake

VR 和 AR 光學**完全不同**:
- VR 不需要透明 → 用透鏡直接放大螢幕
- AR 需要透明 → 用稜鏡/波導繞光路

### VR 三代
```
球面透鏡         Fresnel           Pancake
(DK1 2013)      (Quest 2 2020)    (Vision Pro/Quest 3 2022+)

厚透鏡 3-5cm    薄片 1-1.5cm       摺疊光路 1.5cm
很重            有彩虹紋           光效率僅 10-25%
```

**Pancake 原理**:偏振分光 + 1/4 波片讓光在兩片薄鏡之間反射 3 次,把長光路摺進薄空間。

**關鍵材料**：偏振反射膜、1/4 波片——這兩個元件的品質直接影響 Pancake 的光效率與色均勻性。

## Eyebox / FOV / 輕薄的三難

這三個屬性**不能同時拿滿**,物理定律(Étendue 守恆)限制:

```
   FOV 大
     ▲
     │
     │  三個都要 = 不可能
     │  (除非顯示器做更大 → 又胖又重)
     │
     └──► Eyebox 大
    ╱
   ╱
 輕薄
```

- **顯示器的 Étendue = 面積 × 立體角 是固定的**
- 到眼睛端:`Eyebox × FOV = 固定值`
- 要一個變大 → 另一個必須變小
- **Waveguide 用「瞳孔複製」技術作弊**(出光點複製多份) — 但代價是亮度均勻度差、彩虹紋

## 演進啟示

### 從技術名詞判讀產業位置
聽到下列名詞,可以推測產品的技術世代:
- 仍在講「雙目大機構」 → 認知停在 1990s
- 講 Freeform Prism → 2010s 主流水準
- 講 Waveguide(特別是繞射型)+ Out-Coupler(OOC) → 前沿水準
- 講 Varifocal、雷射光源 → 下一代儲備技術

### 產業整合方向
- Off-axis 碗公 → Freeform 是補足 2010s 主流的標準動作
- Waveguide(In/Out-Coupler 光柵、奈米壓印)是當前繞射型方案的核心競爭點
- Pancake 是 VR 端主流,但對 AR 廠商而言投入重點各異

### 評估產品時可以追問的角度
1. 走 Freeform 還是 Waveguide?
2. Waveguide 是繞射還是反射型?
3. Eyebox 目標多大?FOV 多少?
4. 是否評估 Varifocal?
5. VR 端是否導入 Pancake?

## 延伸
- Off-Axis_Catadioptric
- Freeform_Prism
- Waveguide_出耦合光柵、Waveguide_入耦合光柵
- Pancake_光路
- 雷射掃描LBS技術 — 第四條路
- AR眼鏡長期配戴健康議題 — VAC 為什麼是 Varifocal 的驅動力
