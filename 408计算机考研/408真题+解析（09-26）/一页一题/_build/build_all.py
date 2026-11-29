# -*- coding: utf-8 -*-
"""批量生成 2009–2026 全部「一页一题」PDF + manifest。"""
import os, sys, json, glob, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
import build2026

SRC = "/Users/shaoyikai/Desktop/考研/408计算机考研/408真题+解析（09-26）/试题"
DST = "/Users/shaoyikai/Desktop/考研/408计算机考研/408真题+解析（09-26）/一页一题"
HERE = os.path.dirname(os.path.abspath(__file__))

# 2026 年文件的题号在原文里有两处笔误（28 误作 27、45 误作 44），按其真实顺序给出标签
L2026 = list(range(1, 28)) + [27] + list(range(29, 41)) + [41, 42, 43, 44, 44, 46, 47]

CFG = {
    2026: dict(
        labels=L2026,
        drops={4: [(562.4, 611.3)]},          # 第 36 题题干原文重复了一遍
        relabel={28: "28.", 45: "45."},
        cover_rows=[
            ("试 卷", "2026 年全国硕士研究生招生考试计算机学科专业基础综合（408）"),
            ("编 排", "一页一题 · 矢量裁切重排 · A4 单页打印"),
            ("结 构", "选择题 1–40（每题 2 分，共 80 分）／综合应用题 41–47（共 70 分）"),
            ("来 源", "2026年408考研真题-试题.pdf 逐题原样裁切，未重排、未改写")],
        cover_notes=[
            "本册不重排题面：每题均由原卷对应区域以矢量方式搬移，与所给 PDF 逐字逐线一致。",
            "每页一题，题下留白（浅点阵）用于书写；跨页题目自动接续，并以虚线及「接上页」标注。",
            "页眉给出题号与所属大题，页脚给出年份与页码；PDF 书签栏可按题号直接跳转。",
            "上一版原文件的两处题号笔误已按题序更正：第 28 题（原标 27）、第 45 题（原标 44）。",
            "特别提示：原文件第 1 题 B/C/D 选项为空白（原文即缺），第 36 题题干重复一遍（已去重）；"
            "其余文字以原文件为准，若有疑义请对照官方原卷。"],
    ),
}


def main(only=None):
    os.makedirs(DST, exist_ok=True)
    manifests = {}
    for src in sorted(glob.glob(os.path.join(SRC, "*.pdf"))):
        if not re.fullmatch(r"\d{4}\.pdf", os.path.basename(src)):
            continue          # 跳过「2026（导出版）.pdf」等旧文件
        m = re.search(r'(\d{4})', os.path.basename(src))
        year = int(m.group(1))
        if only and year not in only:
            continue
        out = os.path.join(DST, f"408-{year}-一页一题.pdf")
        if year == 2026:
            build2026.build(out)          # 2026 底稿是「题目与解析·重排校订版」，单独处理
        else:
            engine.build(src, out, year=year, **CFG.get(year, {}))
        manifests[year] = list(engine.MANIFEST)
        print(f"  ✓ {year}  {os.path.getsize(out)/1e6:.2f} MB  {len(engine.MANIFEST)} 题")
    p = os.path.join(HERE, "manifest.json")
    old = json.load(open(p)) if os.path.exists(p) else {}
    old.update({str(k): v for k, v in manifests.items()})
    json.dump(old, open(p, "w"), ensure_ascii=False)
    print("manifest ->", p)


if __name__ == "__main__":
    main([int(x) for x in sys.argv[1:]] or None)
