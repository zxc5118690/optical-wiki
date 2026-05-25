#!/usr/bin/env python3
"""
rebuild.py — 從原始筆記重建 MkDocs wiki 文件
去敏規則：只刪 YAML frontmatter、公司名替換、主詞刪除、人名、日期、業務話術
"""

import re
import os
from pathlib import Path

BASE_SRC = Path("/Users/shenwenyu/vault/second-brain/10_Projects/和亞智慧/04_產品知識/產業知識")
BASE_DST = Path("/Users/shenwenyu/vault/second-brain/10_Projects/和亞智慧/ot-wiki/docs")

FILE_MAP = [
    ("AR眼鏡零件體系圖.md",         "ar-vr/landscape/components.md"),
    ("AR光機技術演進.md",            "ar-vr/landscape/evolution.md"),
    ("AR眼鏡長期配戴健康議題.md",   "ar-vr/health/overview.md"),
    ("光引擎類型對比.md",            "ar-vr/light-engine/overview.md"),
    ("波導技術分類.md",              "ar-vr/waveguide/overview.md"),
    ("鏡片形狀與人眼鏡頭.md",       "ar-vr/assembly/lens-shape.md"),
    ("鏡片製造方式.md",              "ar-vr/assembly/lens-manufacturing.md"),
    ("光學檢測名詞.md",              "process/optical-metrics.md"),
    ("CPO_矽光子_製程環節詳解.md",  "cpo/process.md"),
    ("CPO_AA精度標準.md",           "cpo/precision.md"),
    # 第二批補齊
    ("AR眼鏡技術體系圖.md",         "ar-vr/landscape/tech-system.md"),
    ("AR光學架構.md",               "ar-vr/landscape/optics-overview.md"),
    ("AR產業全景.md",               "ar-vr/landscape/industry.md"),
    ("AI視覺檢測與AOI.md",         "process/ai-aoi.md"),
    ("光學鏡頭組裝產業.md",         "process/lens-assembly-industry.md"),
    ("CPO_產業全景.md",             "cpo/overview.md"),
    ("CPO_供應鏈與玩家.md",         "cpo/supply-chain.md"),
    ("X-cube與光機組裝AA.md",       "ar-vr/light-engine/x-cube.md"),
]

# 公司名替換規則（長的放前面，避免被短的截斷）
COMPANY_REPLACEMENTS = [
    (r"揚明光學|揚明",      "精密光學廠"),
    (r"光寶科技|光寶",      "光學模組廠"),
    (r"玉晶光電|玉晶光",    "AR 光學廠"),
    (r"亞光電子|亞光",      "AR 光學廠"),
    (r"中光電",              "顯示設備廠"),
    (r"遠利科技|遠利",      "AA 設備廠"),
    (r"一瑞",                "AA 設備廠"),
    (r"光環科技|LuxNet|光環", "CPO 雷射廠"),
    (r"上詮光纖|上詮",      "FAU 廠商"),
    (r"聯鈞光電|聯鈞",      "CPO 封裝廠"),
    (r"華星光通|華星光",     "光引擎廠"),
]

# 業務段落關鍵字（整行/整句刪除）
SALES_KEYWORDS = re.compile(
    r"業務重點[：:]|切入點|拜訪|客戶說|賣點|商機"
)

# 具體日期（保留 2026-2028 年份範圍，只刪 YYYY-MM-DD 格式）
SPECIFIC_DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")

# 人名
PERSON_NAMES = re.compile(r"\b(Titan|Jet|Frank)\b")

# wikilink [[X]] → X（不碰 code block 內，用段落掃描在 process_content 處理）
WIKILINK = re.compile(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]")


def remove_frontmatter(text: str) -> str:
    """刪除 YAML frontmatter（--- 到 ---）"""
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[end + 4:].lstrip("\n")
    return text


def process_lines(lines: list[str]) -> list[str]:
    """行級處理"""
    result = []
    in_code_block = False

    for line in lines:
        # 追蹤 code block（不碰 code block 內的內容）
        if line.strip().startswith("```"):
            in_code_block = not in_code_block
            result.append(line)
            continue

        if in_code_block:
            result.append(line)
            continue

        # 刪整行：業務話術關鍵字
        if SALES_KEYWORDS.search(line):
            continue

        # 刪整行：人名出現的句子
        if PERSON_NAMES.search(line):
            continue

        # 刪整行：待確認類
        if re.search(r"待\s*(Titan\s*)?確認|待驗證", line):
            continue

        # 刪整行：來源備註
        if re.search(r"^\s*[*\-]?\s*(來源[：:]|持續更新中)", line):
            continue

        # 刪整行：和亞智慧（台灣）表格行（整行含公司名的表格行）
        if re.search(r"和亞智慧（?台灣）?", line) and "|" in line:
            continue

        # 替換具體日期（保留前後文，只去掉日期部分）
        line = SPECIFIC_DATE.sub("", line)

        # 替換公司名
        for pattern, replacement in COMPANY_REPLACEMENTS:
            line = re.sub(pattern, replacement, line)

        # 去掉「和亞」「OTBU」「我們」主詞，保留後面的技術描述
        # 「和亞的 AA 設備精度...」→「AA 設備精度...」
        line = re.sub(r"(和亞智慧科技|和亞智慧|和亞|OTBU)的?\s*", "", line)
        # 「我們的產品」→「產品」
        line = re.sub(r"我們的?\s*", "", line)

        # 轉換 wikilink（code block 外）
        line = WIKILINK.sub(r"\1", line)

        # 清理殘留空行（兩個連續空行壓成一個，在最後統一處理）
        result.append(line)

    return result


def collapse_blank_lines(lines: list[str]) -> list[str]:
    """連續空行壓成最多一行"""
    result = []
    prev_blank = False
    for line in lines:
        is_blank = line.strip() == ""
        if is_blank and prev_blank:
            continue
        result.append(line)
        prev_blank = is_blank
    return result


def process_file(src: Path, dst: Path) -> tuple[int, int]:
    """處理單一檔案，回傳 (原始行數, 處理後行數)"""
    text = src.read_text(encoding="utf-8")
    original_lines = text.splitlines(keepends=True)
    original_count = len(original_lines)

    # 1. 去 frontmatter
    text = remove_frontmatter(text)

    # 2. 行級處理
    lines = text.splitlines(keepends=True)
    lines = process_lines(lines)

    # 3. 清理殘留空行
    lines = collapse_blank_lines(lines)

    processed_count = len(lines)

    # 確保目標目錄存在
    dst.parent.mkdir(parents=True, exist_ok=True)

    dst.write_text("".join(lines), encoding="utf-8")
    return original_count, processed_count


def main():
    print(f"{'檔案':<35} {'原始行數':>8} {'處理後行數':>10} {'刪除率':>8}")
    print("-" * 65)

    total_orig = 0
    total_proc = 0

    for src_name, dst_rel in FILE_MAP:
        src = BASE_SRC / src_name
        dst = BASE_DST / dst_rel

        if not src.exists():
            print(f"  ⚠️  找不到原始檔：{src_name}")
            continue

        orig, proc = process_file(src, dst)
        pct = (orig - proc) / orig * 100 if orig > 0 else 0
        total_orig += orig
        total_proc += proc
        print(f"  {src_name:<33} {orig:>8} {proc:>10}   -{pct:.0f}%")

    total_pct = (total_orig - total_proc) / total_orig * 100 if total_orig > 0 else 0
    print("-" * 65)
    print(f"  {'合計':<33} {total_orig:>8} {total_proc:>10}   -{total_pct:.0f}%")
    print()
    print("✅ 所有檔案寫入完成")


if __name__ == "__main__":
    main()
