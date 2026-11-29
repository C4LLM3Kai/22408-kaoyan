# -*- coding: utf-8 -*-
"""2026 年「一页一题」——源文件改为《2026-408真题-题目与解析·重排校订版.pdf》。

该文件是「题目 + 逐题解析」的连续文档：每题由「答题卡样式的题面框」+「解析与推导」组成。
本脚本只取题面框（不含题号行、不含「答案 X」角标、不含解析），拼成一页一题。
"""
import os, re, sys
import fitz
import engine as E

HERE = os.path.dirname(os.path.abspath(__file__))
CANDIDATES = [
    os.path.join(HERE, "..", "..", "试题", "2026-题目与解析（重排校订版）.pdf"),
    "/Users/shaoyikai/Downloads/2026-408真题-题目与解析·重排校订版.pdf",
]
P = next(p for p in CANDIDATES if os.path.exists(p))
CARD_FILL = (0.945, 0.953, 0.941)


def _is_card(dr):
    f = dr.get("fill")
    if not f:
        return False
    r = dr["rect"]
    return (r.width >= 490 and r.height > 15
            and all(abs(f[i] - CARD_FILL[i]) < 0.03 for i in range(3)))


def analyse(doc):
    cards = []
    for i in range(len(doc)):
        for dr in doc[i].get_drawings():
            if _is_card(dr):
                r = dr["rect"]
                cards.append((i, r.y0, r.y1, r.x0, r.x1))
    cards.sort()

    jx = []
    for i in range(len(doc)):
        for b in doc[i].get_text("dict")["blocks"]:
            if b["type"] != 0:
                continue
            for l in b["lines"]:
                t = "".join(s["text"] for s in l["spans"]).strip()
                if t == "解析与推导":
                    jx.append((i, l["bbox"][1]))
    jx.sort()

    regions, scores = [], []
    for (p, jy) in jx:
        cand = [c for c in cards if c[0] < p or (c[0] == p and c[1] <= jy + 2)]
        if not cand:
            raise RuntimeError("找不到题面框")
        j = len(cand) - 1
        first = cand[j]
        while j > 0:
            prev, cur = cand[j - 1], cand[j]
            same = prev[0] == cur[0] and prev[2] >= cur[1] - 3
            cross = (cur[0] == prev[0] + 1) and prev[2] > 780 and cur[1] < 60
            if same or cross:
                first = prev
                j -= 1
            else:
                break
        regions.append((first[0], first[1], p, jy))
        # 分值：题面框上方 40pt 内的 "N 分"
        sc = None
        for b in doc[first[0]].get_text("dict")["blocks"]:
            if b["type"] != 0:
                continue
            for l in b["lines"]:
                t = "".join(s["text"] for s in l["spans"]).strip()
                m = re.fullmatch(r'(\d{1,2})\s*分', t)
                if m and first[1] - 45 < l["bbox"][1] < first[1] - 2:
                    sc = int(m.group(1))
        scores.append(sc)
    return regions, scores, cards


def build(out_path):
    src = fitz.open(P)
    regions, scores, cards = analyse(src)
    assert len(regions) == 47, f"题目数 {len(regions)}"
    cx0 = min(c[3] for c in cards) - 0.5
    cx1 = max(c[4] for c in cards) + 0.5

    qs = []
    for n, (p0, y0, p1, y1) in enumerate(regions, 1):
        if p0 == p1:
            segs = [(p0, y0, y1)]
        else:
            segs = [(p0, y0, E.page_bounds(src[p0])["y1"] + 1)]
            for pp in range(p0 + 1, p1):
                b = E.page_bounds(src[pp])
                segs.append((pp, b["y0"] - 1, b["y1"] + 1))
            segs.append((p1, E.page_bounds(src[p1])["y0"] - 1, y1))
        parts = [(k, 0, sp, cx0, cx1, a, b, False) for k, (sp, a, b) in enumerate(segs)]
        qs.append(dict(num=n, sec=("一、单项选择题" if n <= 40 else "二、综合应用题"),
                       segs=segs, parts=parts, score=scores[n - 1]))

    E.MANIFEST.clear()
    out = fitz.open()
    E.cover_page(
        out, 2026,
        rows=[("试 卷", "2026 年全国硕士研究生招生考试计算机学科专业基础（408）"),
              ("编 排", "一页一题 · 仅收题面 · A4 单页打印"),
              ("结 构", "单项选择题 1–40（每题 2 分，共 80 分）／综合应用题 41–47（共 70 分）"),
              ("来 源", "《2026-408真题-题目与解析·重排校订版》的题面框，逐页原样裁切")],
        notes=[
            "本册只取该文件的「题面框」：题号行、答案角标、解析与推导均未收入，做纯题目册用。",
            "每页一题，题下留白（浅点阵）用于书写；跨页题目自动接续，并以虚线及「接上页」标注。",
            "页眉给出题号、所属大题与该题分值；PDF 书签栏可按题号直接跳转。",
            "底稿说明（据其阅读说明）：原卷缺印刷第 69 页，第 7–11 题的题面依公开回忆版整理，"
            "题旁有标注，使用时请注意；第 36、37、44、46、47 题配图为该文件重绘。",
            "打印建议：A4、单面、缩放 100%（不选「适应页面」）。"])

    for idx, q in enumerate(qs, 1):
        E.question_page(out, src, 2026, q, idx, 47, cx0, cx1,
                        sec_override=("一、单项选择题 · %d 分" % q["score"] if q["num"] <= 40
                                      else ("二、综合应用题 · %d 分" % q["score"] if q["score"] else None)))

    toc = [[1, "2026 年 408 真题（一页一题）", 1], [1, "一、单项选择题（1–40）", 2]]
    for q in qs[:40]:
        toc.append([2, f"第 {q['num']} 题", 1 + q["num"]])
    toc.append([1, "二、综合应用题（41–47）", 42])
    for q in qs[40:]:
        toc.append([2, f"第 {q['num']} 题", 1 + q["num"]])
    out.set_toc(toc)
    out.set_metadata({"title": "2026 年 408 计算机学科专业基础综合 · 一页一题",
                      "subject": "408 真题分题册", "keywords": "408,考研,真题,一页一题"})
    out.subset_fonts()
    out.save(out_path, deflate=True, garbage=4)
    out.close(); src.close()
    return out_path


if __name__ == "__main__":
    print(build(sys.argv[1]))
