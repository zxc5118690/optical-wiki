# S-Cube（S 型合光稜鏡）

> **注意**：S-Cube 較常見於傳統投影機與早期 AR 設計。現行 AR 業界主流合光方案為 **X-Cube**，請優先參閱 [X-Cube](x-cube.md)。

由兩片二色分光鏡（Dichroic Mirror）組成的合光元件，把 R/G/B 三色光合併成一束彩色輸出。俯視看，兩片分光鏡排列呈 S 形，因此得名。

## 結構原理

```
R 光 ──→ [第一片 Dichroic：透射 G，反射 R] ──┐
G 光 ──────────────────────────────────────┼──→ 合光輸出
B 光 ──→ [第二片 Dichroic：透射合光，反射 B]──┘
```

## S-Cube vs X-Cube

| | S-Cube | X-Cube |
|---|---|---|
| **結構** | 2 片稜鏡貼合 | 4 片稜鏡膠合成十字 |
| **體積** | 較大 | 較緊湊 |
| **對位難度** | 中 | 高（無 Fiducial Mark，邊緣偵測定位）|
| **常見應用** | 傳統投影機、早期 AR | **現行 AR 業界主流** |

## 延伸閱讀

- [X-Cube](x-cube.md) — 現行 AR 主流方案
- [Dichroic Mirror](dichroic-mirror.md) — 核心光學元件
- [AR 光學架構](../ar-vr/landscape/optics-overview.md)
