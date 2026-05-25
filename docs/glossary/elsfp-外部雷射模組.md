# ELSFP（外部雷射小封裝可插拔）

External Laser Small Form-factor Pluggable，一種把雷射光源封裝成可插拔模組的標準，讓 CPO 和高速光模組能用外部雷射而非在封裝內整合雷射。

## 為什麼需要 ELSFP？

傳統 CPO 設計把雷射直接封在載板內，但：
- 雷射是消耗品，壽命有限，壞了要換整塊基板
- 雷射需要精密溫控（TEC），封在一起散熱困難

ELSFP 的解法：把雷射獨立成可插拔模組，**壞了換模組，不換主板**。

## 規格特點

- 接口標準：類 QSFP 機械接口，但傳遞的是**光訊號**而非電訊號
- 工作原理：外部 CW 雷射 → 光纖 → ELSFP 接口 → CPO 內部 PIC 調變
- 代表廠商：鴻海 FIT Hon Teng（102.4T ELSFP，OFC 2026 展出）

## 延伸閱讀

- [EML/DFB 雷射](eml-dfb-雷射.md)
- [PIC 光子積體電路](pic-光子積體電路.md)
- [CPO 產業全景](../cpo/overview.md)
