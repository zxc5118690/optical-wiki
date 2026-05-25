# 3D Sensing（3D 感測）

## 什麼是 3D Sensing？為什麼需要它？

一般相機拍出來的照片是「2D 的」——你知道某個物體在畫面的哪個位置（X、Y），但不知道它離鏡頭多遠（Z）。

**3D Sensing 就是讓感測器同時獲得 X、Y、Z 三個維度的資訊**。有了深度（Z）之後：

- 手機能判斷眼前的臉是真人還是照片 → 臉部解鎖（iPhone FaceID）
- 機器手臂能知道零件確切在哪個位置 → 工業精準抓取
- 自駕車能知道前方行人和障礙物距離幾公尺 → LiDAR 感測
- AR 眼鏡能把虛擬物件「貼」在真實空間的正確位置

現在你解鎖 iPhone、Vision Pro 偵測你的手勢、工廠機器人抓零件，背後都用了 3D Sensing。這章拆解三大技術路線（ToF / 結構光 / Active Stereo）、核心光源元件（VCSEL）與製程。

> 3D Sensing = 讓相機/感測器不只看到平面影像，還能測出**每個像素的深度**。手機臉部解鎖、AR 互動、機器人避障、車用 LiDAR、工業 3D 量測，背後都是同一套技術鏈。這章拆解三大技術路線、光源元件（VCSEL）、對位製程與安全規範。

## 30 秒摘要

- **三大技術路線**：**ToF（飛行時間）** 算光來回時間 / **結構光（Structured Light）** 算投射圖樣形變 / **Active Stereo（主動立體）** 用雙鏡頭加投射器三角測距。
- **共同光源**：絕大多數 3D Sensing 模組都用 **VCSEL**（垂直腔面射型雷射）當光源——體積小、易做陣列、易與 DOE/Diffuser 整合。
- **共同挑戰**：對位（VCSEL × Lens × DOE 之間的六軸對齊）、人眼安全（Eye Safety / IEC 60825）、晶粒到模組的全鏈檢測。
- **應用版圖**：手機（FaceID、距離感測、AR）、車用（LiDAR、艙內監測）、消費電子（VR Hand Tracking、機器人）、工業（3D 掃描、缺陷檢測）。

## 三大技術路線速覽

| 技術 | 原理 | 優勢 | 限制 | 代表應用 |
|------|------|------|------|---------|
| **ToF** | 測光來回時間（dToF）或相位差（iToF） | 全域深度、戶外可用、距離可拉長 | 解析度受限於感測器、近距精度有限 | iPad LiDAR、車用 LiDAR、AR 眼鏡空間定位 |
| **結構光** | 投射已知圖樣，觀察形變 | 近距精度極高（mm 級）、靜態場景表現好 | 戶外陽光干擾、運動模糊、需校正 | iPhone FaceID、工業 3D 掃描 |
| **Active Stereo** | 兩鏡頭 + 投射散斑增強特徵 | 近中距通用、成本中等 | 計算量大、極遠/極近邊界差 | Intel RealSense、機器人視覺 |

詳細原理見 [ToF 概論](tof/overview.md) 與 [結構光概論](structured-light/overview.md)。

## 章節導覽

### 光源端：VCSEL

3D Sensing 幾乎都用 VCSEL 當光源。先理解光源，才能理解後面的對位、檢測、安全規範。

- [VCSEL 概論](vcsel/overview.md)：什麼是 VCSEL、為什麼是 3D Sensing 的標配
- [VCSEL 晶粒檢測](vcsel/die-inspection.md)：LIV / AOI / Beam Profile 三大檢測項
- [Eye Safety（IEC 60825）](vcsel/eye-safety.md)：人眼安全標準與光功率管控

### 深度感測：ToF

- [ToF 概論](tof/overview.md)：飛行時間原理、dToF vs iToF
- [ToF 模組與精度](tof/modules.md)：模組組裝、誤差來源、典型規格

### 圖樣投射：結構光

- [結構光概論](structured-light/overview.md)：圖樣投射 + 形變反算
- [DOE 與 Diffuser](structured-light/doe-diffuser.md)：兩個關鍵繞射元件

### 製程：Projector 模組對位

- [Projector AA（六軸對位）](projector-aa.md)：VCSEL × Lens × DOE 的六軸對位原理

## 為什麼三大技術可以放在一起講

雖然 ToF / 結構光 / Active Stereo 算法完全不同，但**從光學模組廠角度**，它們共用一整條檢測與對位鏈：

```
VCSEL 晶粒 → 晶粒檢測（LIV / Beam Profile）
   ↓
封裝成光源模組 → 加入 Diffuser 或 DOE
   ↓
與成像鏡頭/Lens 對齊（Projector AA，六軸對位）
   ↓
模組成品檢測（光功率、發散角、Eye Safety 驗證）
```

ToF 模組少了 DOE 那一步、結構光模組 DOE 必備、Active Stereo 有時用 Diffuser，但**主幹相同**。所以這章用「技術主幹」切，不用「應用領域」切。

## 與其他章節的關聯

- **車用 LiDAR**：本質就是「車規版的 ToF」，光源是 EEL 或 VCSEL。詳見 [車用 LiDAR](../automotive/lidar.md)
- **AR/VR**：Hand Tracking、空間定位常用 ToF 或 Active Stereo，AR 投影本身與 Projector AA 同一套對位邏輯
- **通用製程 AA**：Projector AA 是 AA（Active Alignment）的應用之一，原理見 [AA 對位概論](../process/optics-overview.md)
