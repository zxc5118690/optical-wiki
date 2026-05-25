---
hide:
  - toc
---

<div class="opt-hero">
  <span class="opt-hero__eyebrow">OPTICAL INDUSTRY · PERSONAL KNOWLEDGE BASE</span>
  <h1 class="opt-hero__title">光學產業知識庫</h1>
  <p class="opt-hero__subtitle">個人整理的光學模組產業學習筆記，從 AR/VR 眼鏡、車用光學、3D Sensing 到矽光子 CPO，把散落的技術知識重編成可順讀的科普架構。</p>
  <div class="opt-hero__cta">
    <a href="ar-vr/intro/" class="md-button md-button--primary">從 AR/VR 開始 →</a>
    <a href="about/" class="md-button">關於本站</a>
  </div>
</div>

<div class="opt-stats">
  <div class="opt-stat">
    <span class="opt-stat__num">6</span>
    <span class="opt-stat__label">產品線章節</span>
  </div>
  <div class="opt-stat">
    <span class="opt-stat__num">35<span class="opt-stat__unit">+</span></span>
    <span class="opt-stat__label">技術筆記</span>
  </div>
  <div class="opt-stat">
    <span class="opt-stat__num">51</span>
    <span class="opt-stat__label">術語速查卡</span>
  </div>
</div>

## 章節導覽

<div class="grid cards" markdown>

-   __AR/VR 眼鏡__

    ---

    全景、光引擎類型、波導五大架構、AA 對位組裝、長期配戴健康議題。

    `15 篇` · 主體完成

    [進入章節 →](ar-vr/intro.md)

-   __車用光學__

    ---

    LiDAR 四大技術路線、HUD 三代演進、鏡頭 AOI、AEC-Q / ISO 26262 車規體系。

    `4 篇` · 主體完成

    [進入章節 →](automotive/index.md)

-   __3D Sensing__

    ---

    VCSEL 晶粒與眼安全、ToF / 結構光取捨、Projector AA 6 軸對位誤差預算。

    `8 篇` · 主體完成

    [進入章節 →](sensing-3d/index.md)

-   __矽光子 CPO__

    ---

    AI 伺服器為什麼需要光互連、光耦合三種方式、製程八大站、供應鏈七層架構。

    `4 篇` · 主體完成

    [進入章節 →](cpo/overview.md)

-   __通用製程__

    ---

    AA 主動對位、AI 視覺檢測、鏡片 Binning 配對、量測指標、組裝產業全景。

    `4 篇` · 主體完成

    [進入章節 →](process/ai-aoi.md)

-   __術語速查__

    ---

    一頁式術語卡，按字母索引，內文出現時可直接點擊跳轉。

    `51 張` · 持續擴充

    [進入章節 →](glossary/index.md)

</div>

## 為什麼會有這個站

光學產業的入門痛點不是「找不到資料」，而是「資料太多但拼不起來」。同一個元件（例如 Pancake 光路）在不同來源有不同說法，新手很難分辨**業界共識** vs **廠商話術** vs **過時資訊**。

這份筆記嘗試把學習過程中拼湊出的知識地圖整理成可點擊瀏覽的 wiki，每篇從零開始講，互相連結，方便來回查。

## 學習路徑

=== "5 分鐘入門"

    只想快速建立全景：

    1. [AR/VR 眼鏡是什麼？](ar-vr/intro.md) — 從零開始：AR vs VR 差別、三個核心零件、光怎麼進眼睛
    2. [光引擎類型對比](ar-vr/light-engine/overview.md) — LCoS / DLP / Micro-LED / Micro-OLED 的本質差別
    3. [波導技術分類](ar-vr/waveguide/overview.md) — 為什麼 AR 眼鏡的鏡片那麼貴
    4. [3D Sensing 是什麼](sensing-3d/index.md) — 手機臉部解鎖到車用 LiDAR 的技術主幹
    5. [矽光子 CPO 最近在紅什麼](cpo/overview.md) — AI 伺服器為什麼需要光互連

=== "30 分鐘基礎"

    想了解組裝製程怎麼做：

    1. [AR 眼鏡全景](ar-vr/landscape/industry.md) — 產業鏈與廠商分布
    2. [光機演進史](ar-vr/landscape/evolution.md) — 從 Birdbath 到 Pancake 的脈絡
    3. [AA 主動對位原理](ar-vr/assembly/aa-principle.md) — 6 自由度光路對位
    4. [配相配穴](process/mold-matching.md) — 為什麼鏡片要兩兩配對
    5. [鏡片製造方式](process/lens-manufacturing.md) — 注塑 / 模造 / 玻璃 的取捨

=== "2 小時深度"

    想系統性讀完：

    依序讀 **AR/VR → 通用製程 → CPO → 術語速查**。AR/VR 是內容最完整的章節，建議從那裡開始建立思維模型，再延伸到其他領域。

=== "依痛點查"

    - **想知道 Vision Pro 為什麼這麼重** → [長期配戴健康議題](ar-vr/health/overview.md)
    - **想了解光引擎怎麼塞進鏡腿** → [X-Cube 與光機 AA](ar-vr/light-engine/x-cube.md)
    - **想知道 NVIDIA CPO 在做什麼** → [矽光子 CPO 最近在紅什麼](cpo/overview.md)
    - **想了解光纖怎麼對到晶片** → [光耦合與對位](cpo/coupling-alignment.md)
    - **想看 AI 怎麼改變光學檢測** → [AI 視覺檢測與 AOI](process/ai-aoi.md)
