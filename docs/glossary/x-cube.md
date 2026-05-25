# X-Cube（十字合光稜鏡）

四塊三角稜鏡膠合成立方體，內部兩層交叉的**二向色鍍膜（Dichroic coating）**，把 R/G/B 三色光合併成彩色輸出。俯視看，膠合面呈 X 十字形，因此得名。

## 結構原理

```
       G 光
       ↓
R 光 → [X-Cube] → 合色輸出
       ↑
       B 光
```

- 一層膜：透射 G，反射 R
- 另一層膜（垂直交叉）：透射合光，反射 B
- 四面入光，一面出彩色

## 定位難題

X-Cube 表面**沒有 Fiducial Mark**，視覺定位必須靠邊緣偵測：
1. 偵測 X-Cube 邊緣輪廓
2. 幾何擬合（矩形 fitting）
3. 計算幾何中心作為 AA 起點

技術上屬於 **sub-pixel edge detection + geometric fitting**，常用 Hough Transform 或直線擬合。

## 延伸閱讀

- [Dichroic Mirror](dichroic-mirror.md) — X-Cube 每個接合面的核心鍍膜
- [X-Cube 與光機組裝 AA](../ar-vr/light-engine/x-cube.md) — 無 Fiducial Mark 的定位挑戰與三件組 AA 流程
