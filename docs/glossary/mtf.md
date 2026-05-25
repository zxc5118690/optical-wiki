# MTF（調制轉移函數）

MTF（Modulation Transfer Function，調制轉移函數）量測光學系統的**空間解析能力**：輸入不同頻率的正弦條紋，MTF 值代表該頻率下對比度的保留程度（1.0 = 完美，0 = 無法解析）。

在 AA 製程中，MTF 是主要的對位品質指標——對位偏差越大，高頻 MTF 下降越快。通常以 lp/mm（線對/毫米）為橫軸，MTF 值為縱軸繪製 MTF 曲線。

## 與其他指標的關係
- **MTF vs Distortion**：MTF 高但有 Distortion = 清楚但變形
- **MTF vs Chromatic_Aberration**：邊緣 MTF 掉可能是色像差惡化
- **MTF vs Pupil_Swim**：眼睛轉動時 MTF 劇烈變化 = 瞳孔游移失真嚴重

## 延伸
- AR眼鏡技術體系圖
- Waveguide_IQT — 波導 IQT 對 MTF 的影響
