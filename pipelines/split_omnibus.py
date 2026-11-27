# -*- coding: utf-8 -*-
"""Split the full Dragon Raja I-IV + Prequel omnibus into source/books/."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OMNIBUS_PATH = Path(r"c:\Users\Administrator\Desktop\龙族全本（龙族Ⅰ-龙族Ⅳ+龙族前传）江南.txt")
BOOKS_DIR = ROOT / "source" / "books"

BOOKS = [
    {
        "slug": "01-dragon-raja-1",
        "title": "龙族Ⅰ · 火之晨曦",
        "start_line": 21,
        "end_line": 10699,
        "desc": "正版修订全本，包含开篇、序章《白帝城》及第一至第十幕（含完整第三幕《恺撒/自由一日》与第七幕《弟弟》）与尾声。",
    },
    {
        "slug": "02-dragon-raja-2",
        "title": "龙族Ⅱ · 悼亡者之瞳",
        "start_line": 10700,
        "end_line": 24172,
        "desc": "序幕雨落狂流之暗、楚子航与大地与山之王双生子（夏弥/芬里厄）、北京地铁 000 号尼伯龙根与加图索家族暗流。",
    },
    {
        "slug": "03-dragon-raja-3a",
        "title": "龙族Ⅲ · 黑月之潮（上）",
        "start_line": 24173,
        "end_line": 33334,
        "desc": "含《前传·冰海王座》（黑天鹅港、零/雷娜塔、零号、赫尔佐格）与《正传·黑月之潮（上）》（东京极道、蛇岐八家、源稚生、绘梨衣初登场）。",
    },
    {
        "slug": "04-dragon-raja-3b",
        "title": "龙族Ⅲ · 黑月之潮（中）",
        "start_line": 33335,
        "end_line": 42148,
        "desc": "高天原牛郎店、源稚女（风间琉璃）、猛鬼众围剿、上杉绘梨衣出走与东京红井阴谋浮现。",
    },
    {
        "slug": "05-dragon-raja-3c",
        "title": "龙族Ⅲ · 黑月之潮（下）",
        "start_line": 42149,
        "end_line": 56860,
        "desc": "东京天空树、红井决战、源氏兄弟宿命、上杉越、橘政宗/王将/赫尔佐格真面目与白王觉醒终局。",
    },
    {
        "slug": "06-dragon-raja-4",
        "title": "龙族Ⅳ · 奥丁之渊",
        "start_line": 56861,
        "end_line": 67548,
        "desc": "楚子航存在被抹除、路明非任学生会主席与学院通缉、芬格尔炎之龙斩者真相、昆古尼尔与奥丁尼伯龙根。",
    },
    {
        "slug": "07-prequel-wings-of-mourning",
        "title": "龙族前传 · 哀悼之翼",
        "start_line": 67549,
        "end_line": 69321,
        "desc": "1900 年剑桥初代狮心会往事：梅涅克·卡塞尔、年轻昂热、路山彦、夏洛子爵、李雾月与“夏之哀悼”惨案。",
    },
]

BOOK1_CHAPTERS = [
    ("00-prologue-baidi-city.txt", "序章 · 白帝城", 126, 225),
    ("01-act01-gate-to-cassell.txt", "第一幕 · 卡塞尔之门", 226, 1733),
    ("02-act02-golden-eyes.txt", "第二幕 · 黄金瞳", 1734, 2677),
    ("03-act03-the-dictator.txt", "第三幕 · 恺撒（自由一日）", 2678, 3415),
    ("04-act04-bronze-city.txt", "第四幕 · 青铜城", 3416, 4295),
    ("05-act05-dragon-shadow.txt", "第五幕 · 龙影", 4296, 5045),
    ("06-act06-star-and-flower.txt", "第六幕 · 星与花", 5046, 6293),
    ("07-act07-little-brother.txt", "第七幕 · 弟弟", 6294, 7149),
    ("08-act08-big-brother.txt", "第八幕 · 哥哥", 7150, 8393),
    ("09-act09-dragon-tomb.txt", "第九幕 · 龙墓", 8394, 9391),
    ("10-act10-seven-deadly-sins.txt", "第十幕 · 七宗罪", 9392, 10285),
    ("11-epilogue.txt", "尾声", 10286, 10699),
]


def write_utf8(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    if not OMNIBUS_PATH.exists():
        raise FileNotFoundError(f"Omnibus source not found: {OMNIBUS_PATH}")

    all_lines = OMNIBUS_PATH.read_text(encoding="utf-8-sig").splitlines()
    BOOKS_DIR.mkdir(parents=True, exist_ok=True)

    index_rows = []
    for b in BOOKS:
        bdir = BOOKS_DIR / b["slug"]
        bdir.mkdir(parents=True, exist_ok=True)
        seg = all_lines[b["start_line"] - 1 : b["end_line"]]
        full_text = "\n".join(seg).strip() + "\n"
        write_utf8(bdir / "full.txt", full_text)

        char_cnt = len(full_text.replace("\n", ""))
        line_cnt = len(seg)
        extra_section = ""

        if b["slug"] == "01-dragon-raja-1":
            chap_dir = bdir / "chapters"
            chap_dir.mkdir(parents=True, exist_ok=True)
            chap_rows = []
            for fname, ctitle, s, e in BOOK1_CHAPTERS:
                cseg = all_lines[s - 1 : e]
                ctext = "\n".join(cseg).strip() + "\n"
                write_utf8(chap_dir / fname, ctext)
                cchars = len(ctext.replace("\n", ""))
                chap_rows.append(
                    f"| [{fname}](chapters/{fname}) | {ctitle} | L{s}–L{e} | {cchars:,} |"
                )
            extra_section = "\n## 分幕切分清单\n\n| 文件 | 幕次 | 原全本行号 | 字符数 |\n| :--- | :--- | :--- | :--- |\n" + "\n".join(chap_rows) + "\n"

        readme_txt = f"""# {b['title']}

> **原文文件**：[full.txt](full.txt)  
> **全本行号范围**：`L{b['start_line']}–L{b['end_line']}` ｜ **总行数**：`{line_cnt:,}` ｜ **字符数**：`{char_cnt:,}`

## 内容概要

{b['desc']}
{extra_section}"""
        write_utf8(bdir / "README.md", readme_txt)
        index_rows.append(
            f"| [{b['title']}]({b['slug']}/README.md) | `{b['slug']}/` | L{b['start_line']}–L{b['end_line']} | {line_cnt:,} | {char_cnt:,} | [full.txt]({b['slug']}/full.txt) |"
        )

    books_readme = f"""# 《龙族》全本分部原文索引（Books I–IV + 前传）

本目录由 [pipelines/split_omnibus.py](../../pipelines/split_omnibus.py) 从官方全本合集无损切分生成，共 **7 册独立目录**（`UTF-8` 编码），并已补齐此前缺失的《龙族Ⅰ》第三幕《恺撒（自由一日）》与第七幕《弟弟》。

## 分册总览

| 书名 | 目录 | 全本行号 | 行数 | 字符数 | 全文入口 |
| :--- | :--- | :--- | :--- | :--- | :--- |
{chr(10).join(index_rows)}
"""
    write_utf8(BOOKS_DIR / "README.md", books_readme)
    print(f"Split {len(BOOKS)} books and {len(BOOK1_CHAPTERS)} Book-1 chapters into {BOOKS_DIR}")


if __name__ == "__main__":
    main()
