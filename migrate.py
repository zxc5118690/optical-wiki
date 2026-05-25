#!/usr/bin/env python3
"""
M2 搬遷腳本：把 04_產品知識/ 的術語卡和直搬產業長文複製到 docs/
- Wikilink [[X]] → [X](../glossary/slug.md)
- 去除 Obsidian YAML frontmatter（mkdocs 用 markdown 標題就好）
- 術語卡：統一格式整理
"""

import re
import shutil
from pathlib import Path

SRC = Path(__file__).parent.parent / "04_產品知識"
DST = Path(__file__).parent / "docs"

# ── Slug 對照表（產業知識）──────────────────────────────────────────
INDUSTRY_MAP = {
    "AR眼鏡技術體系圖": "ar-vr/landscape/tech-system",
    "AR眼鏡零件體系圖": "ar-vr/landscape/components",
    "AR產業全景": "ar-vr/landscape/industry",  # 需去敏，先搬後標記
    "AR光學架構": "ar-vr/landscape/optics-overview",
    "AR光機技術演進": "ar-vr/landscape/evolution",
    "雷射掃描LBS技術": "ar-vr/landscape/lbs",
    "光引擎類型對比": "ar-vr/light-engine/overview",
    "Micro-LED技術": "ar-vr/light-engine/micro-led",
    "X-cube與光機組裝AA": "ar-vr/light-engine/x-cube",  # 需去敏
    "波導技術分類": "ar-vr/waveguide/overview",
    "AA主動對位": "ar-vr/assembly/aa-principle",
    "配相配穴": "ar-vr/assembly/mold-matching",  # 需去敏
    "鏡片形狀與人眼鏡頭": "ar-vr/assembly/lens-shape",
    "鏡片製造方式": "ar-vr/assembly/lens-manufacturing",
    "AR眼鏡長期配戴健康議題": "ar-vr/health/overview",
    "CPO_產業全景": "cpo/overview",  # 需去敏
    "CPO_矽光子_製程環節詳解": "cpo/process",  # 需去敏
    "CPO_AA精度標準": "cpo/precision",  # 需去敏
    "CPO_供應鏈與玩家": "cpo/supply-chain",  # 需去敏
    "AI視覺檢測與AOI": "process/ai-aoi",
    "AI鏡片配對與Binning": "process/ai-binning",  # 需去敏
    "光學檢測名詞": "process/optical-metrics",
    "光學鏡頭組裝產業": "process/lens-assembly-industry",  # 需去敏
}

# 需去敏的檔案（搬完後會加 WARNING banner）
NEEDS_DESENSITIZE = {
    "AR產業全景",
    "X-cube與光機組裝AA",
    "配相配穴",
    "CPO_產業全景",
    "CPO_矽光子_製程環節詳解",
    "CPO_AA精度標準",
    "CPO_供應鏈與玩家",
    "AI鏡片配對與Binning",
    "光學鏡頭組裝產業",
}

# 不上站的檔案
SKIP = {"CPO_給Titan的1pager"}


def slug_from_filename(name: str) -> str:
    """術語檔名 → glossary slug"""
    # 去 .md，全小寫，底線換連字號，去括號
    s = Path(name).stem
    s = re.sub(r'[（(].+?[)）]', '', s)  # 去括號內容
    s = s.replace('_', '-').lower()
    s = re.sub(r'[^\w\-]', '', s)  # 只留英數和連字號
    return s


def strip_frontmatter(text: str) -> str:
    """移除 YAML frontmatter（--- ... ---）"""
    if text.startswith('---'):
        end = text.find('\n---', 3)
        if end != -1:
            return text[end + 4:].lstrip('\n')
    return text


def convert_wikilinks(text: str, glossary_slugs: dict[str, str], current_depth: int) -> str:
    """[[X]] → [X](path)，無法解析的 wikilink 轉成純文字"""
    prefix = '../' * current_depth + 'glossary/'

    def replace(m):
        inner = m.group(1)
        # 去 alias：[[X|alias]] → X
        key = inner.split('|')[0].strip()
        display = inner.split('|')[-1].strip()

        if key in glossary_slugs:
            return f'[{display}]({prefix}{glossary_slugs[key]}.md)'
        # 找不到對應 → 純文字
        return display

    return re.sub(r'\[\[(.+?)\]\]', replace, text)


def add_desensitize_banner(text: str) -> str:
    return (
        '!!! warning "⚠️ 待去敏"\n'
        '    本文尚未完成去敏處理，部分內容可能含有需移除的公司名或內部資訊。\n\n'
        + text
    )


def migrate_glossary(glossary_slugs: dict[str, str]) -> None:
    src_dir = SRC / "術語卡片"
    dst_dir = DST / "glossary"
    count = 0

    for f in sorted(src_dir.glob("*.md")):
        slug = slug_from_filename(f.name)
        glossary_slugs[f.stem] = slug

        text = f.read_text(encoding='utf-8')
        text = strip_frontmatter(text)

        out = dst_dir / f"{slug}.md"
        out.write_text(text, encoding='utf-8')
        count += 1

    print(f"✅ 術語卡：搬移 {count} 份")


def migrate_industry(glossary_slugs: dict[str, str]) -> None:
    src_dir = SRC / "產業知識"
    count_ok = 0
    count_skip = 0
    count_warn = 0

    for stem, rel_path in INDUSTRY_MAP.items():
        src_file = src_dir / f"{stem}.md"
        if not src_file.exists():
            print(f"  ⚠️  找不到原檔：{stem}.md")
            continue

        if stem in SKIP:
            count_skip += 1
            continue

        text = src_file.read_text(encoding='utf-8')
        text = strip_frontmatter(text)

        # 計算目錄深度（for wikilink 相對路徑）
        # rel_path 如 "ar-vr/landscape/tech-system"，檔案在 docs/ar-vr/landscape/
        # 需要從該目錄回到 docs/，再進 glossary/
        # depth = 路徑中的斜線數（不含檔名部分）
        depth = len(Path(rel_path).parent.parts)
        text = convert_wikilinks(text, glossary_slugs, depth)

        if stem in NEEDS_DESENSITIZE:
            text = add_desensitize_banner(text)
            count_warn += 1
        else:
            count_ok += 1

        dst_file = DST / f"{rel_path}.md"
        dst_file.parent.mkdir(parents=True, exist_ok=True)
        dst_file.write_text(text, encoding='utf-8')

    print(f"✅ 產業長文：直搬 {count_ok} 份，標記待去敏 {count_warn} 份，跳過 {count_skip} 份")


def create_placeholder(path: str, title: str, note: str = "") -> None:
    f = DST / path
    f.parent.mkdir(parents=True, exist_ok=True)
    body = f"# {title}\n\n"
    if note:
        body += f'!!! note "建構中"\n    {note}\n'
    f.write_text(body, encoding='utf-8')


def create_placeholders() -> None:
    """建立尚未有內容的佔位頁"""
    placeholders = [
        ("ar-vr/index.md", "AR/VR 眼鏡", "本章涵蓋 AR/VR 眼鏡的全景、光引擎、波導、組裝製程及健康議題。"),
        ("automotive/index.md", "車用光學", "涵蓋 HUD、ADAS Camera、環視系統、DMS 等車用光學應用。內容建構中。"),
        ("sensing-3d/index.md", "3D Sensing", "涵蓋結構光、ToF、Active Stereo 等 3D 感測技術。內容建構中（M2.5）。"),
        ("glossary/index.md", "術語速查", "光學產業常用術語索引，依英文字母排列。"),
        ("about.md", "關於本站", "本站為個人整理的光學產業學習筆記，記錄 AR/VR、車用光學、矽光子等領域的知識體系。"),
    ]
    for path, title, note in placeholders:
        create_placeholder(path, title, note)
    print(f"✅ 佔位頁：建立 {len(placeholders)} 份")


def create_index() -> None:
    text = """# 光學產業知識庫

歡迎！這裡是個人整理的光學模組產業學習筆記。

## 學習路徑

=== "5 分鐘入門"
    從 [AR 眼鏡技術體系](ar-vr/landscape/tech-system.md) 快速掌握六大分類框架。

=== "30 分鐘基礎"
    1. [光引擎類型對比](ar-vr/light-engine/overview.md) — LCoS / DLP / Micro-LED / Micro-OLED
    2. [波導技術分類](ar-vr/waveguide/overview.md) — 五種方案對比
    3. [AA 主動對位原理](ar-vr/assembly/aa-principle.md) — 6 自由度對位

=== "2 小時深度"
    依章節順序閱讀：AR/VR → 通用製程 → CPO → 術語速查

## 章節導覽

| 章節 | 內容 | 篇數 |
|---|---|---|
| [AR/VR 眼鏡](ar-vr/index.md) | 全景、光引擎、波導、組裝、健康 | 15 篇 |
| [車用光學](automotive/index.md) | HUD、ADAS、車規認證 | 建構中 |
| [3D Sensing](sensing-3d/index.md) | 結構光、ToF、Active Stereo | 建構中 |
| [矽光子 CPO](cpo/overview.md) | 產業全景、製程、供應鏈 | 4 篇 |
| [通用製程](process/ai-aoi.md) | AA、AOI、Binning、CIM | 4 篇 |
| [術語速查](glossary/index.md) | 51 張術語卡 | 51 張 |
"""
    (DST / "index.md").write_text(text, encoding='utf-8')
    print("✅ 首頁：建立 index.md")


def build_glossary_index(glossary_slugs: dict[str, str]) -> None:
    """術語索引頁：按字母排列"""
    lines = ["# 術語速查\n\n光學產業常用術語，依英文字母排列。\n"]
    current_letter = ""
    for stem in sorted(glossary_slugs.keys(), key=lambda x: x.upper()):
        first = stem[0].upper()
        if first != current_letter:
            current_letter = first
            lines.append(f"\n## {first}\n")
        slug = glossary_slugs[stem]
        lines.append(f"- [{stem}]({slug}.md)")

    (DST / "glossary" / "index.md").write_text('\n'.join(lines), encoding='utf-8')
    print("✅ 術語索引頁：建立 glossary/index.md")


def main():
    print("── M2a 搬遷腳本 ──")
    glossary_slugs: dict[str, str] = {}

    migrate_glossary(glossary_slugs)
    migrate_industry(glossary_slugs)
    create_placeholders()
    create_index()
    build_glossary_index(glossary_slugs)

    print("\n── 完成 ──")
    print(f"輸出目錄：{DST}")
    print("下一步：cd ot-wiki && pip install mkdocs-material && mkdocs serve")


if __name__ == "__main__":
    main()
