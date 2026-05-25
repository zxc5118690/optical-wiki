# AR/VR 眼鏡

**完全沒有光學背景？建議先讀 [AR/VR 零基礎入門](intro.md)，再回到這裡。**

AR 眼鏡的核心挑戰是把「投影機 + 鏡片」塞進一副眼鏡的重量與體積裡，同時讓影像夠亮、夠清晰。這個章節是 wiki 內容最完整的章節，也是理解其他章節（車用 HUD、3D Sensing）的基礎——HUD 投影原理和 AR 光機相同，3D Sensing 的空間定位也依賴 AR 的感知架構。

---

## 第一層：全景框架（先建立大圖）

從最高視角理解 AR 眼鏡是什麼、技術邊界在哪，再往下鑽。

| 篇目 | 內容摘要 |
|------|---------|
| [技術體系](landscape/tech-system.md) | AR 眼鏡光學配方的六大技術維度（光源 / 色彩 / 晶片 / 合光 / 波導 / 代表產品映射）——建立全景的第一篇 |
| [光機技術演進](landscape/evolution.md) | 三代演進：碗公 → Freeform → Waveguide，每代縮小 5–10 倍——理解為什麼現在長這樣 |
| [產業全景](landscape/industry.md) | 主要品牌技術路線、技術挑戰與市場走向 |

---

## 第二層：核心元件（光怎麼進眼睛）

AR 眼鏡的光學核心：光機產生影像，波導傳遞到眼前。

| 篇目 | 內容摘要 |
|------|---------|
| [光學架構](landscape/optics-overview.md) | 完整光路：Light Engine → 波導 → 人眼，元件如何串在一起 |
| [光引擎類型](light-engine/overview.md) | LCoS / DLP / Micro-LED / Micro-OLED 四大路線的原理、優缺點 |
| [Micro-LED 彩色化](light-engine/micro-led.md) | 彩色化的三條路線（單色 / 多色 / 全彩）與巨量轉移挑戰 |
| [波導技術分類](waveguide/overview.md) | 繞射 / 幾何 / 反射 / BirdBath / Pancake 五類對比，含製程複雜度 |

---

## 第三層：組裝製程（怎麼做出來）

元件做好了，怎麼精準對齊組在一起。

| 篇目 | 內容摘要 |
|------|---------|
| [元件體系](landscape/components.md) | 從晶片到整機的四層組裝架構，以及各層的 AA 製程位置 |
| [AA 主動對位](assembly/aa-principle.md) | 通電即時監測 + 六自由度微調的核心流程，UV 固化與 PWS 補償 |
| [X-Cube 與光機 AA](light-engine/x-cube.md) | 無 Fiducial Mark 的合光稜鏡定位問題與三件組 AA 流程 |

---

## 延伸：特定技術路線與議題

| 篇目 | 內容摘要 |
|------|---------|
| [雷射掃描 LBS](landscape/lbs.md) | 第四條路線：MEMS 掃描雷射直接成像，不需要波導 |
| [長期配戴健康](health/overview.md) | VAC 輻輳調節衝突、固定焦距疲勞、藍光節律——為什麼「戴一整天」還沒被醫學背書 |

---

> **鏡片材料與製造**（配相配穴、鏡片形狀、鏡片製造方式）已移至 [通用製程](../process/index.md)，這些知識跨 AR/VR、車用、一般光學皆適用。
