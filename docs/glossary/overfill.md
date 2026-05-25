# Overfill（光斑超瞳）

Overfill（超瞳，光斑超過瞳孔大小）指 AR 眼鏡投影光引擎的出射光斑**刻意設計成大於眼瞳直徑**，讓使用者眼睛在小範圍移動時仍能接收到完整影像。

設計邏輯：人眼瞳孔直徑約 2–8 mm（依光線條件變化），若投影光斑恰好等於瞳孔大小，眼睛稍微移動就會「跑出」光斑範圍，畫面消失。Overfill 以犧牲部分光效率為代價，換取更寬容的眼動空間（Eye Box）。

## 延伸
- **IPD 補償**：瞳孔距離（Interpupillary Distance）不同的使用者需要調整 Light Engine 位置，Overfill 提供調整的容度
- **vs Pupil Matching**：Overfill 是光斑設計策略，Pupil Matching 是製造過程中的精密對位目標

→ AR光學架構
