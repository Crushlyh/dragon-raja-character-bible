# -*- coding: utf-8 -*-
"""Clean source/dragon-raja-original.txt (read-only) and split it into source/chapters/."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE_FILE = ROOT / "source" / "dragon-raja-original.txt"
CHAPTERS_DIR = ROOT / "source" / "chapters"

# Deterministic OCR / encoding typo fixes observed in the raw text
TYPO_REPLACEMENTS = [
    ("什幺", "什么"),
    ("怎幺", "怎么"),
    ("那幺", "那么"),
    ("这幺", "这么"),
    ("多幺", "多么"),
    ("唿", "呼"),
    ("勐", "猛"),
    ("路飞明", "路明非"),
    ("陈文文", "陈雯雯"),
    ("苏晓蔷", "苏晓樯"),
    ("一不步", "一步"),
    ("至此的时候", "致辞的时候"),
    ("音乐问题也不打", "音乐问题也不大"),
    ("诺诺在交他", "诺诺再教他"),
    ("说主来", "说出来"),
    ("当场对他当场对他", "当场对他"),
]

# Exact 1-based inclusive line slices from source/dragon-raja-original.txt
CHAPTER_SPECS = [
    {
        "filename": "00-prologue-baidi-city.txt",
        "title": "序章 · 楔子 白帝城",
        "start_line": 6,
        "end_line": 85,
        "status": "已清洗",
        "note": "双生龙王白帝城初章",
    },
    {
        "filename": "01-act01-cassell-gate.txt",
        "title": "第一幕 · 卡塞尔之门",
        "start_line": 86,
        "end_line": 863,
        "status": "已清洗",
        "note": "路明非日常、丽晶面试与卡塞尔来信",
    },
    {
        "filename": "02-act02-mystic-academy.txt",
        "title": "第二幕 · 神秘的学院",
        "start_line": 864,
        "end_line": 1481,
        "status": "已清洗",
        "note": "含表白羞辱、天使降临（EP02 Pilot 底本）、芝加哥火车站与屠龙对话",
    },
    {
        "filename": "03-act03-free-day-PLACEHOLDER.md",
        "title": "第三幕 · 自由一日（占位）",
        "start_line": None,
        "end_line": None,
        "status": "待补充原文",
        "note": "原底本缺失第三幕正文，待后续补充",
    },
    {
        "filename": "04-act04-3e-and-intruders.txt",
        "title": "第四幕 · 考试之前 / 最后的赌注",
        "start_line": 1482,
        "end_line": 2653,
        "status": "已清洗",
        "note": "注：原底本 L2482 附近存在 OCR 缺段",
    },
    {
        "filename": "05-act05-three-gorges-bronze-city.txt",
        "title": "第五幕 · 三峡青铜城",
        "start_line": 2654,
        "end_line": 3555,
        "status": "已清洗",
        "note": "摩尼亚赫号、叶胜与亚纪深潜青铜城",
    },
    {
        "filename": "06-act06-reversal-and-banquet.txt",
        "title": "第六幕 · 逆转 / 屠龙 / 社交晚宴",
        "start_line": 3556,
        "end_line": 4325,
        "status": "已清洗",
        "note": "曼斯船长撞闸牺牲、昂热撑伞抱婴、晚宴与 EVA",
    },
    {
        "filename": "07-act07-PLACEHOLDER.md",
        "title": "第七幕 · （占位）",
        "start_line": None,
        "end_line": None,
        "status": "待补充原文",
        "note": "原底本缺失第七幕正文，待后续补充",
    },
    {
        "filename": "08-act08-brothers-constantine.txt",
        "title": "第八幕 · 兄弟",
        "start_line": 4326,
        "end_line": 5335,
        "status": "已清洗",
        "note": "13号老唐潜入地宫、康斯坦丁孵化与牺牲",
    },
    {
        "filename": "09-act09-three-gorges-final-battle.txt",
        "title": "第九幕 · 三峡终战",
        "start_line": 5336,
        "end_line": 7491,
        "status": "已清洗",
        "note": "诺顿觉醒、三峡水下决战与七宗罪弑龙",
    },
    {
        "filename": "10-act10-aftermath.txt",
        "title": "第十幕 · 终局余波",
        "start_line": 7492,
        "end_line": 8351,
        "status": "已清洗",
        "note": "战后收尾与人物余波",
    },
    {
        "filename": "11-epilogue-and-diary.txt",
        "title": "尾声与路明非日记",
        "start_line": 8352,
        "end_line": 8753,
        "status": "已清洗",
        "note": "乔薇尼家书、路鸣泽信件与路明非日记",
    },
    {
        "filename": "12-extra-matchmaking.txt",
        "title": "番外 · 卡塞尔班委会非诚勿扰",
        "start_line": 8768,
        "end_line": 8941,
        "status": "已清洗",
        "note": "已剔除 L8942–L9088 末尾目录推广广告",
    },
]

PLACEHOLDER_BODIES = {
    "03-act03-free-day-PLACEHOLDER.md": """# 第三幕 · 自由一日（待补充原文占位）

> **状态**：待补充原文

## 缺失说明

当前归档的原始底本 [dragon-raja-original.txt](../dragon-raja-original.txt) 在第二幕结尾（`L1478` 列车对话中说出“屠龙”）后直接跳转至第四幕（`L1482` 自由一日结束后的诺顿馆复盘），缺少**第三幕《自由一日》**正文。

## 对漫剧制作的影响

* 对应规划集数：**EP05（自由一日混战、路明非两枪终结恺撒与楚子航）**。
* 后续获得完整第三幕原文后，请将清洗后的正文替换至 `source/chapters/03-act03-free-day.txt` 并重新运行 `pipelines/clean_source.py` 更新索引。
""",
    "07-act07-PLACEHOLDER.md": """# 第七幕（待补充原文占位）

> **状态**：待补充原文

## 缺失说明

当前归档的原始底本 [dragon-raja-original.txt](../dragon-raja-original.txt) 在第六幕晚宴后（`L4322`）直接跳转至第八幕《兄弟》（`L4326`），缺少**第七幕**正文。

## 对漫剧制作的影响

* 对应规划位置：**Arc 3 尾声至 Arc 4（EP13）衔接过渡段落**。
* 后续获得完整第七幕原文后，请将清洗后的正文替换至 `source/chapters/07-act07.txt` 并重新运行 `pipelines/clean_source.py` 更新索引。
""",
}

HEADER_WATERMARK_RE = re.compile(
    r"(?:＃txt＄！小＠说天＾堂＆|t[\s,/\.＋～`]*x[\s,/\.＋～`]*t[^\n]{0,16}堂(?:\?mysticacademy)?)",
    flags=re.IGNORECASE,
)
INLINE_AD_RE = re.compile(r"『\s*txt小说天堂[^』]*』[^\n]*", flags=re.IGNORECASE)
URL_AD_RE = re.compile(r"https?://[^\s]*xiaoshuotxt[^\s]*", flags=re.IGNORECASE)
WWW_AD_RE = re.compile(r"www[。.]xiaoshuotxt[。.]c\s*o\s*m", flags=re.IGNORECASE)


def clean_lines(raw_lines: list[str]) -> str:
    cleaned: list[str] = []
    blank_streak = 0
    for line in raw_lines:
        # Drop full advertisement lines
        if "TXT小说天堂" in line or "txt小说天堂" in line.lower():
            # Strip inline ad block first; if non-ad story text remains, keep it
            stripped = INLINE_AD_RE.sub("", line)
            stripped = URL_AD_RE.sub("", stripped)
            if "TXT小说天堂" in stripped or "txt小说天堂" in stripped.lower():
                continue
            line = stripped

        line = URL_AD_RE.sub("", line)
        line = WWW_AD_RE.sub("", line)
        line = HEADER_WATERMARK_RE.sub("", line)

        for wrong, right in TYPO_REPLACEMENTS:
            line = line.replace(wrong, right)

        line = line.rstrip()
        if not line.strip():
            blank_streak += 1
            if blank_streak <= 1:
                cleaned.append("")
        else:
            blank_streak = 0
            cleaned.append(line.strip())

    # Trim leading and trailing blank lines
    while cleaned and not cleaned[0]:
        cleaned.pop(0)
    while cleaned and not cleaned[-1]:
        cleaned.pop()
    return "\n".join(cleaned) + "\n"


def main() -> None:
    if not SOURCE_FILE.exists():
        raise FileNotFoundError(f"Source file not found: {SOURCE_FILE}")

    all_lines = SOURCE_FILE.read_text(encoding="utf-8").splitlines()
    CHAPTERS_DIR.mkdir(parents=True, exist_ok=True)

    rows: list[str] = []
    for spec in CHAPTER_SPECS:
        out_path = CHAPTERS_DIR / spec["filename"]
        if spec["start_line"] is None:
            body = PLACEHOLDER_BODIES[spec["filename"]]
            out_path.write_text(body, encoding="utf-8")
            char_count = "-"
            line_range = "缺失（待补）"
        else:
            s = spec["start_line"]
            e = spec["end_line"]
            segment = all_lines[s - 1 : e]
            cleaned_text = clean_lines(segment)
            out_path.write_text(cleaned_text, encoding="utf-8")
            char_count = f"{len(cleaned_text.replace(chr(10), '')):,}"
            line_range = f"L{s}–L{e}"

        rows.append(
            f"| [{spec['filename']}]({spec['filename']}) | {spec['title']} | {line_range} | {char_count} | {spec['status']} | {spec['note']} |"
        )

    readme_content = f"""# 分幕清洗底本索引（Source Chapters）

本目录由 [pipelines/clean_source.py](../../pipelines/clean_source.py) 从 [dragon-raja-original.txt](../dragon-raja-original.txt) 只读切分并清洗生成（原文件保持只读不变）。

## 清洗规则

1. **移除盗版站水印与推广广告**：剔除 `xiaoshuotxt` 网址、站内弹窗宣传语及标题行干扰字符。
2. **修复高频 OCR 错字**：修正 `什幺/怎幺/那幺/这幺`、`唿/勐`、`路飞明`、`陈文文`、`苏晓蔷` 等明确错字。
3. **保留缺幕透明记录**：原底本缺失第三幕与第七幕，已建占位说明文档；第四幕 `L2482` 附近亦保留原底本 OCR 缺段注记。

## 章节清单

| 文件名 | 幕次标题 | 原文行号范围 | 清洗后字数 | 状态 | 备注 |
| :--- | :--- | :--- | :--- | :--- | :--- |
{chr(10).join(rows)}
"""
    (CHAPTERS_DIR / "README.md").write_text(readme_content, encoding="utf-8")
    print(f"Generated {len(CHAPTER_SPECS)} chapter entries and source/chapters/README.md")


if __name__ == "__main__":
    main()
