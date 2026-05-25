# 通用製程

光學模組製造的底層能力——AA 對位、AI 視覺檢測、鏡片配對——跨 AR/VR、車用、3D Sensing 等所有應用場景都會用到。這章把這些通用技術獨立成篇，方便跨章節參照。

---

## 光學材料與鏡片製造

鏡片是光學模組的核心原料，理解材料特性才能理解後續的配對、組裝、品質控制邏輯。

| 篇目 | 內容摘要 |
|------|---------|
| [鏡片形狀](lens-shape.md) | 球面 / 非球面 / 自由曲面的光學原理與加工差異——形狀決定光路品質 |
| [鏡片製造方式](lens-manufacturing.md) | 塑膠射出 / 玻璃研磨 / 模造玻璃三大製程的特性對比 |
| [配相配穴](mold-matching.md) | 塑膠鏡片先天缺陷的工廠對策：配相（雙折射）+ 配穴（收縮不均）|

---

## 組裝與品質控制

| 篇目 | 內容摘要 |
|------|---------|
| [AI 視覺檢測與 AOI](ai-aoi.md) | 傳統 AOI vs AI AOI、過殺與漏檢的取捨、瑕疵分類、模型訓練流程 |
| [AI 鏡片配對與 Binning](ai-binning.md) | 配相（雙折射）、配穴（收縮不均）的 AI 配對邏輯與良率影響 |
| [光學檢測名詞](optical-metrics.md) | MTF、Uniformity、Distortion、Boresight 等常見量測指標的白話解釋 |
| [鏡頭組裝產業](lens-assembly-industry.md) | HSAM 高速組裝機、OEM 代工模式、台灣 vs 大陸製造業競爭結構 |

---

## 與其他章節的關聯

- **AA 對位原理** ↔ [AR/VR AA 主動對位](../ar-vr/assembly/aa-principle.md)
- **AI AOI 在車用鏡頭的應用** ↔ [車用鏡頭 AOI](../automotive/camera-aoi.md)
- **VCSEL 晶粒檢測** ↔ [3D Sensing 晶粒檢測](../sensing-3d/vcsel/die-inspection.md)
