#!/usr/bin/env python3
"""
M2b 去敏腳本：針對 9 份標記 WARNING banner 的檔案套用去敏規則
去敏後移除 WARNING banner
"""

import re
from pathlib import Path

DOCS = Path(__file__).parent / "docs"


def remove_banner(text: str) -> str:
    return re.sub(
        r'!!! warning "⚠️ 待去敏"\n    [^\n]+\n\n', '', text
    )


# ── 通用去敏替換規則 ───────────────────────────────────────────────

GLOBAL_RULES = [
    # 公司名 → 通用描述（順序很重要：長的先換）
    (r'揚明光學?', '台灣某光學鏡頭廠'),
    (r'玉晶光電?', '台灣某光學模組廠'),
    (r'亞光電子?', '台灣某光學模組廠'),
    (r'光寶科技?', '台灣某光學模組廠'),
    (r'中光電', '台灣某顯示設備廠'),
    (r'立訊精密?', '某光學模組廠'),
    (r'光環科技|LuxNet', '台灣某 CPO 雷射廠'),
    (r'上詮光纖|上詮（Browave）|上詮', '台灣某 FAU/CPO 廠'),
    (r'聯鈞光電|聯鈞', '台灣某 CPO 雷射封裝廠'),
    (r'華星光通|華星光', '台灣某光引擎廠'),
    (r'台積電[\w（）()\s]*COUPE', '主流 Foundry'),
    (r'日月光[\w（）()\s]*VIPack', '主流 OSAT'),
    (r'聯電[\w\s（）]*SiPh', '台灣某矽光子代工廠'),
    (r'聯亞光電（LandMark）|聯亞光電', '台灣某雷射磊晶廠'),
    (r'緯穎 Wiwynn|緯穎', '某 Rack-scale CPO 廠'),
    # 和亞 / OTBU → 刪
    (r'（?和亞\w{0,10}）?', ''),
    (r'和亞的?', ''),
    (r'\bOTBU\b', ''),
    # Titan 對話 / 人名
    (r'Titan 的?原話[^。\n]*[。\n]?', ''),
    (r'Titan[（(][^)）]+[)）]', ''),
    (r'Titan ?\w{0,20}', ''),
    (r'\bJet\b 和 Titan', '業界人士'),
    # 來源備註整行刪（*來源：...）
    (r'\*來源：[^\n]+\n?', ''),
    # 具體日期（2026-XX-XX 形式）
    (r'2026-\d{2}-\d{2}', ''),
    # 拜訪/會議出處說明
    (r'（?拜訪技術簡報[^\n）]*）?', ''),
    (r'客戶需求背景（[^）]*）：?', ''),
    # 「和亞」「我們」主詞殘留
    (r'我們的設備方案', '設備方案'),
    (r'（我們）', ''),
]


def apply_global(text: str) -> str:
    for pattern, repl in GLOBAL_RULES:
        text = re.sub(pattern, repl, text)
    # 清掉因刪除產生的多餘空行（3 行以上 → 2 行）
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text


# ── 每份檔案的額外處理 ────────────────────────────────────────────

def desensitize_cpo_overview(text: str) -> str:
    """刪：四、和亞的現實定位 / 五、切入點排序 / 六、反常識觀點"""
    # 刪從「## 四」到下一個 ## 或文末
    text = re.sub(r'## 四[^\n]*\n.*?(?=## [五六七八九十]|\Z)', '', text, flags=re.DOTALL)
    text = re.sub(r'## 五[^\n]*\n.*?(?=## [六七八九十]|\Z)', '', text, flags=re.DOTALL)
    text = re.sub(r'## 六[^\n]*\n.*?(?=## [七八九十]|\Z)', '', text, flags=re.DOTALL)
    return text


def desensitize_cpo_process(text: str) -> str:
    """刪：和亞設備切入點對照段落（通常是「和亞切入」小標下的段落）"""
    text = re.sub(r'[^\n]*和亞設備切入點[^\n]*\n.*?(?=\n##|\Z)', '', text, flags=re.DOTALL)
    text = re.sub(r'- \*\*和亞切入\*\*：[^\n]*\n', '', text)
    text = re.sub(r'- \*\*和亞[^*]+\*\*[^\n]*\n', '', text)
    # 刪開頭的定位說明 blockquote（含和亞切入點）
    text = re.sub(r'^>.*?(?=\n\n)', '', text, flags=re.DOTALL | re.MULTILINE)
    return text


def desensitize_cpo_precision(text: str) -> str:
    """刪：和亞話術建議 / 和亞測試段切入點 / 客戶拜訪引用速查表"""
    text = re.sub(r'### 和亞話術建議\n.*?(?=\n###|\n##|\Z)', '', text, flags=re.DOTALL)
    text = re.sub(r'### 和亞測試段切入點\n.*?(?=\n###|\n##|\Z)', '', text, flags=re.DOTALL)
    text = re.sub(r'## [^\n]*拜訪引用速查[^\n]*\n.*?(?=\n##|\Z)', '', text, flags=re.DOTALL)
    # 刪「業務拜訪前必須搞懂」說明
    text = re.sub(r'\*\*業務拜訪前[^*]+\*\*[^\n]*\n', '', text)
    # 刪含「和亞 Gap」的表格行
    text = re.sub(r'\|[^\n]*和亞 Gap[^\n]*\n', '', text)
    text = re.sub(r'\|[^\n]*\| 起跑點 \|[^\n]*\n', '', text)
    return text


def desensitize_cpo_supply_chain(text: str) -> str:
    """刪：第一波拜訪 Briefing 整節（含 Discovery Q、拜訪紅線）"""
    text = re.sub(r'## 四[^\n]*拜訪[^\n]*\n.*?\Z', '', text, flags=re.DOTALL)
    # 刪表格中的「和亞拜訪優先級」欄
    text = re.sub(r'\| 和亞拜訪優先級 \|', '|', text)
    text = re.sub(r'\| ⭐[⭐\s第一波#\d\s]+ \|', '|', text)
    text = re.sub(r'\| —\s+上游[^\|]*\|', '|', text)
    return text


def desensitize_ar_industry(text: str) -> str:
    """刪：和亞在產業鏈位置段、會議討論、銷售策略段"""
    # 刪 ## 和亞在產業鏈中的位置 整節
    text = re.sub(r'## 和亞在產業鏈[^\n]*\n.*?(?=\n## |\Z)', '', text, flags=re.DOTALL)
    # 刪 ## 和亞的設備產品線 整節
    text = re.sub(r'## 和亞的設備[^\n]*\n.*?(?=\n## |\Z)', '', text, flags=re.DOTALL)
    # 刪「## 和亞的銷售策略」段
    text = re.sub(r'## 和亞的銷售[^\n]*\n.*?(?=\n## |\Z)', '', text, flags=re.DOTALL)
    # 「會議中的共識」→「業界共識」
    text = text.replace('會議中的共識', '業界共識')
    text = text.replace('會議中 Jet 和 Titan 有直接討論這個話題：', '業界對此有兩種觀點：')
    return text


def desensitize_x_cube(text: str) -> str:
    """刪：blockquote 客戶需求背景、來源備註"""
    # 刪開頭 blockquote
    text = re.sub(r'^>.*?\n\n', '', text, flags=re.DOTALL)
    return text


def desensitize_mold_matching(text: str) -> str:
    """刪：開頭揚明會議 blockquote、來源備註、'這為什麼是和亞的商機' 段"""
    text = re.sub(r'^>.*?\n\n', '', text, flags=re.DOTALL)
    text = re.sub(r'## 這為什麼是[^\n]*\n.*?(?=\n##|\Z)', '', text, flags=re.DOTALL)
    return text


def desensitize_ai_binning(text: str) -> str:
    """刪：開頭揚明會議 blockquote、揚明目前的做法、對和亞的商業意義段"""
    text = re.sub(r'^>.*?\n\n', '', text, flags=re.DOTALL)
    # 刪「揚明目前的做法」
    text = re.sub(r'揚明目前的做法[^\n]*\n', '業界目前的常見做法\n', text)
    text = re.sub(r'揚明', '業界廠商', text)
    # 刪「對和亞的商業意義」段
    text = re.sub(r'## 對和亞的商業意義\n.*?(?=\n##|\Z)', '', text, flags=re.DOTALL)
    # 刪「## 業界現況（會議中的情報）」中的「和亞的機會」小標
    text = re.sub(r'#### 方向二：獨立 AI 層[^\n]*\n.*?(?=\n####|\n###|\n##|\Z)', '', text, flags=re.DOTALL)
    return text


def desensitize_lens_assembly(text: str) -> str:
    """刪：開頭 blockquote、和亞的檢測能力/定位段、揚明的需求段、時程預估（揚明案例）"""
    text = re.sub(r'^>.*?\n\n', '', text, flags=re.DOTALL)
    text = re.sub(r'### 和亞[^\n]*\n.*?(?=\n###|\n##|\Z)', '', text, flags=re.DOTALL)
    text = re.sub(r'### 揚明[^\n]*\n.*?(?=\n###|\n##|\Z)', '', text, flags=re.DOTALL)
    text = re.sub(r'### 時程預估（揚明案例）\n.*?(?=\n###|\n##|\Z)', '', text, flags=re.DOTALL)
    # 揚明 → 業界廠商
    text = re.sub(r'揚明[\w\s（）]*的?', '業界廠商的', text)
    text = re.sub(r'揚明', '業界廠商', text)
    # 金國（合作廠商名）
    text = re.sub(r'金國', '某車用光學廠', text)
    # 刪「和亞與 XX 合作」
    text = re.sub(r'和亞與[^\n]+合作的', '業界常見的', text)
    return text


FILE_PROCESSORS = {
    "cpo/overview.md": desensitize_cpo_overview,
    "cpo/process.md": desensitize_cpo_process,
    "cpo/precision.md": desensitize_cpo_precision,
    "cpo/supply-chain.md": desensitize_cpo_supply_chain,
    "ar-vr/landscape/industry.md": desensitize_ar_industry,
    "ar-vr/light-engine/x-cube.md": desensitize_x_cube,
    "ar-vr/assembly/mold-matching.md": desensitize_mold_matching,
    "process/ai-binning.md": desensitize_ai_binning,
    "process/lens-assembly-industry.md": desensitize_lens_assembly,
}


def main():
    print("── M2b 去敏腳本 ──")
    for rel, processor in FILE_PROCESSORS.items():
        path = DOCS / rel
        if not path.exists():
            print(f"  ⚠️  找不到：{rel}")
            continue

        text = path.read_text(encoding='utf-8')
        text = remove_banner(text)
        text = processor(text)
        text = apply_global(text)
        path.write_text(text, encoding='utf-8')
        print(f"  ✅ {rel}")

    print("\n── 完成，執行 grep audit ──")
    import subprocess
    keywords = ["和亞", "OTBU", "揚明", "光寶", "玉晶", "光環", "上詮", "聯鈞", "華星光",
                "Titan", "Pain", "2026-", "拜訪計畫", "切入點排序", "和亞的現實定位"]
    found = False
    for kw in keywords:
        result = subprocess.run(
            ["grep", "-rn", kw, str(DOCS)],
            capture_output=True, text=True
        )
        if result.stdout.strip():
            print(f"  🔴 仍含「{kw}」：")
            for line in result.stdout.strip().split('\n')[:5]:
                print(f"     {line}")
            found = True

    if not found:
        print("  ✅ Audit 通過：零敏感關鍵字殘留")
    else:
        print("\n  ⚠️  請手動確認上述殘留是否需要進一步清除")


if __name__ == "__main__":
    main()
