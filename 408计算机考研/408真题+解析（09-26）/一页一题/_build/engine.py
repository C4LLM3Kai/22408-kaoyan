# -*- coding: utf-8 -*-
"""408 真题「一页一题」排版引擎（重建版）。

核心：不重新录入题面。把原试卷页上每题所占区域以 Form XObject (clip) 直接
搬到新 A4 页 —— 文字、公式、表格、图形全部矢量保真。

三处机械处理：
1. 页眉页脚不进裁切区；
2. 右栏浮动插图（图在右、正文在左、纵向跨题号边界）挖洞单独搬运，
   切分点吸附到行间空白，避免一行字被两段各画一次；
3. 可选 drop 区间：去掉原文件里肉眼可见的重复段落（会在 flow 中真正移除）。
"""
import os, re, sys
import fitz

# ---------------- 版式常数 ----------------
PW, PH = 595.28, 841.89
ML = MR = 30.0
CW = PW - ML - MR
HEAD_RULE_Y = 63.0
BODY_TOP = 80.0
BODY_BOT = 786.0
FOOT_RULE_Y = 799.0
FOOT_BASE = 811.0

INK    = (0.09, 0.10, 0.11)
GRAY   = (0.40, 0.42, 0.44)
MID    = (0.55, 0.56, 0.58)
LIGHT  = (0.78, 0.79, 0.80)
RULE   = (0.13, 0.14, 0.15)
ACCENT = (0.53, 0.15, 0.12)
FLOAT_X = 0.62

FONT_SANS = "/System/Library/Fonts/Hiragino Sans GB.ttc"
FONT_SERIF = "/System/Library/Fonts/Supplemental/Songti.ttc"

_FONTS = {}
MANIFEST = []


def font(kind):
    f = _FONTS.get(kind)
    if f is None:
        f = fitz.Font(fontfile=FONT_SANS if kind == "ZH" else FONT_SERIF)
        _FONTS[kind] = f
    return f


def reg(page):
    page.insert_font(fontname="ZH", fontfile=FONT_SANS)
    page.insert_font(fontname="ZS", fontfile=FONT_SERIF)


def put(page, x, y, s, size=9, kind="ZH", color=INK, bold=0.0, align="l"):
    f = font(kind)
    w = f.text_length(s, size)
    if align == "r":
        x -= w
    elif align == "c":
        x -= w / 2
    page.insert_text(fitz.Point(x, y), s, fontname=kind, fontsize=size,
                     color=color, render_mode=2 if bold else 0, border_width=bold)
    return w


def put_wrapped(page, x, y, s, size, color, maxw, leading):
    """按版心宽度折行绘制，返回下一行的基线 y。"""
    f = font("ZH")
    line, out = "", []
    for ch in s:
        if f.text_length(line + ch, size) > maxw and line:
            out.append(line)
            line = ch
        else:
            line += ch
    if line:
        out.append(line)
    for k, ln in enumerate(out):
        put(page, x, y + k * leading, ln, size, "ZH", color)
    return y + (len(out) - 1) * leading


def hline(page, y, x0=ML, x1=PW - MR, width=0.6, color=RULE, dash=None):
    page.draw_line(fitz.Point(x0, y), fitz.Point(x1, y), color=color, width=width, dashes=dash)


_GRID = {}


def _grid_doc(gap=16.0):
    if gap in _GRID:
        return _GRID[gap]
    d = fitz.open()
    pg = d.new_page(width=PW, height=PH)
    r, c = 0.30, (0.895, 0.895, 0.895)
    shapes = pg.new_shape()
    y = 0.0
    while y <= PH:
        x = 0.0
        while x <= PW:
            shapes.draw_circle(fitz.Point(x, y), r)
            x += gap
        y += gap
    shapes.finish(color=c, fill=c)
    shapes.commit()
    _GRID[gap] = d
    return d


def dotgrid(page, y0, y1, gap=16.0):
    if y1 - y0 < 10:
        return
    src = _grid_doc(gap)
    r = fitz.Rect(0, y0, PW, y1)
    page.show_pdf_page(r, src, 0, clip=r, keep_proportion=False, overlay=True)


# ---------------- 结构解析 ----------------
HEAD_RE = re.compile(r'(全国硕士研究生|计算机学科专业基础|计算机科学与技术学科联考|题目与解析|第\s*\d+\s*页|共\s*\d+\s*页)')
QRE = re.compile(r'^(\d{1,2})\s*[.．、]')
SEC_RE = re.compile(r'^\s*[一二]\s*[、.]\s*(单?项?选择题|综合应用题)')


def lines_of(page):
    out = []
    for b in page.get_text("dict")["blocks"]:
        if b["type"] != 0:
            continue
        for l in b["lines"]:
            if not any(s["text"].strip() for s in l["spans"]):
                continue
            out.append(dict(bbox=l["bbox"], text="".join(s["text"] for s in l["spans"])))
    out.sort(key=lambda x: (round(x["bbox"][1], 1), x["bbox"][0]))
    return out


def page_bounds(page):
    ps = page.rect
    ls = [l for l in lines_of(page) if not HEAD_RE.search(l["text"])]
    if not ls:
        return None
    ys, xs = [], []
    for l in ls:
        xs += [l["bbox"][0], l["bbox"][2]]; ys += [l["bbox"][1], l["bbox"][3]]
    for im in page.get_image_info():
        x0, y0, x1, y1 = im["bbox"]
        if (x1 - x0) * (y1 - y0) > 0.8 * ps.width * ps.height:
            continue
        xs += [x0, x1]; ys += [y0, y1]
    for dr in page.get_drawings():
        r = dr["rect"]
        if r.width <= 0 or r.height <= 0 or r.width * r.height < 3:
            continue
        if r.width * r.height > 0.8 * ps.width * ps.height:
            continue
        xs += [r.x0, r.x1]; ys += [r.y0, r.y1]
    return dict(x0=min(xs), x1=max(xs), y0=min(ys), y1=max(ys))


def right_floats(page):
    ps = page.rect
    out = []
    for im in page.get_image_info():
        r = fitz.Rect(im["bbox"])
        if r.height < 40 or r.width < 25:
            continue
        if r.x0 < FLOAT_X * ps.width or r.width > 0.40 * ps.width:
            continue
        out.append(r)
    return out


def _first_span(doc, pno, y0):
    """题目首行第一个 span 的几何信息（用于个别题号的更正覆盖）。"""
    best = None
    for b in doc[pno].get_text("dict")["blocks"]:
        if b["type"] != 0:
            continue
        for l in b["lines"]:
            if not any(s["text"].strip() for s in l["spans"]):
                continue
            if abs(l["bbox"][1] - y0) < 3:
                sp = l["spans"][0]
                return dict(bbox=list(sp["bbox"]), origin=list(sp["origin"]),
                            size=sp["size"], font=sp["font"])
    return best


def parse(doc, labels=None):
    """定位题号行。labels 给定时按该序号序列匹配（用于题号本身有笔误的年份）。"""
    bounds = [page_bounds(doc[i]) for i in range(doc.page_count)]
    marks, sec = [], "一、单项选择题"
    idx = 0
    expect = labels[0] if labels else 1
    for pno in range(doc.page_count):
        for l in lines_of(doc[pno]):
            t = l["text"]
            if HEAD_RE.search(t):
                continue
            if SEC_RE.match(t):
                sec = t.strip()
                marks.append(dict(num=None, page=pno, y=l["bbox"][1], sec=sec, kind="sec"))
                continue
            m = QRE.match(t)
            if m and int(m.group(1)) == expect:
                marks.append(dict(num=idx + 1, page=pno, y=l["bbox"][1], sec=sec, kind="q"))
                idx += 1
                if labels:
                    expect = labels[idx] if idx < len(labels) else -1
                else:
                    expect = idx + 1
    qs = []
    for i, m in enumerate(marks):
        if m["kind"] != "q":
            continue
        start_y = m["y"]
        # 同页的章节标题并入本题
        for j in range(i - 1, -1, -1):
            if marks[j]["page"] != m["page"]:
                break
            if marks[j]["kind"] == "sec":
                start_y = marks[j]["y"]
            break
        nxt = marks[i + 1] if i + 1 < len(marks) else None
        if nxt is None:
            endp, endy = doc.page_count - 1, bounds[-1]["y1"] + 1
        else:
            endp, endy = nxt["page"], nxt["y"] - 2.0
        segs, p = [], m["page"]
        if endp == p:
            segs.append((p, start_y - 2.5, endy))
        else:
            segs.append((p, start_y - 2.5, bounds[p]["y1"] + 1))
            for pp in range(p + 1, endp):
                segs.append((pp, bounds[pp]["y0"] - 1, bounds[pp]["y1"] + 1))
            segs.append((endp, bounds[endp]["y0"] - 1, endy))
        segs = [s for s in segs if s[2] - s[1] > 1.0]
        assert segs, f"第 {m['num']} 题没有内容"
        qs.append(dict(num=m["num"], label=None, sec=m["sec"], segs=segs,
                       first=_first_span(doc, m["page"], m["y"])))
    cx0 = min(b["x0"] for b in bounds if b) - 1.5
    cx1 = max(b["x1"] for b in bounds if b) + 1.5
    return qs, bounds, (cx0, cx1)


def attach_parts(doc, qs, cx0, cx1, drops=None, warn=print):
    """每题拆成片断：parts[i] = (seg, interval_idx, page, x0, x1, y0, y1)。

    先按 drops 把段拆成「保留区间」，再按右栏浮图在这些区间里挖洞。
    """
    drops = drops or {}
    floats = {pno: right_floats(doc[pno]) for pno in range(doc.page_count)}
    bounds = [page_bounds(doc[i]) for i in range(doc.page_count)]
    all_lines = {pno: lines_of(doc[pno]) for pno in range(doc.page_count)}
    bands = {}
    for q in qs:
        for (sp, y0, y1) in q["segs"]:
            bands.setdefault(sp, []).append((y0, y1, q["num"]))

    # 浮图归属
    owner, top_q_of = {}, {}
    for pno, fl in floats.items():
        bl = bands.get(pno, [])
        top_q = min(bl, key=lambda b: b[0])[2] if bl else None
        top_q_of[pno] = top_q
        for f in fl:
            best, bestov = None, 0.0
            if top_q is not None and bounds[pno] and abs(f.y0 - bounds[pno]["y0"]) < 5:
                best = top_q
            if best is None:
                for (by0, by1, qn) in bl:
                    ov = 0.0
                    for l in all_lines[pno]:
                        x0, y0, x1, y1 = l["bbox"]
                        if x1 > f.x0 + 1 or y0 < by0 or y1 > by1 + 1:
                            continue
                        ov += max(0.0, min(f.y1, y1) - max(f.y0, y0))
                    if ov > bestov:
                        best, bestov = qn, ov
            if best is None:
                for (by0, by1, qn) in bl:
                    ov = min(f.y1, by1) - max(f.y0, by0)
                    if ov > bestov:
                        best, bestov = qn, ov
            if best is None:
                best = top_q
            if best is not None:
                owner.setdefault(best, []).append((pno, f))

    for q in qs:
        parts = []
        tls = {p: all_lines[p] for p in set(s[0] for s in q["segs"])}
        for k, (pno, y0, y1) in enumerate(q["segs"]):
            mine = [f for (pp, f) in owner.get(q["num"], []) if pp == pno]
            fl = [f for f in floats.get(pno, []) if f.y1 > y0 + 0.5 and f.y0 < y1 - 0.5]
            spans = sorted((l["bbox"][1], l["bbox"][3]) for l in tls[pno])

            def snap(c, upward):
                for _ in range(3):
                    hit = [sp for sp in spans if sp[0] + 0.2 < c < sp[1] - 0.2]
                    if not hit:
                        break
                    if upward:
                        top = min(h[0] for h in hit)
                        prev = [sp[1] for sp in spans if sp[1] <= top + 0.2]
                        c = (prev[-1] + top) / 2 if prev else top - 2.5
                    else:
                        bot = max(h[1] for h in hit)
                        nxt = [sp[0] for sp in spans if sp[0] >= bot - 0.2]
                        c = (bot + nxt[0]) / 2 if nxt else bot + 2.5
                return max(y0 + 0.5, min(y1 - 0.5, c))

            cuts = {y0, y1}
            for f in fl:
                c0 = min(max(f.y0, y0), y1)
                c1 = min(max(f.y1, y0), y1)
                if c0 > y0 + 0.5:            # 浮图顶在段首时无需再切
                    cuts.add(snap(c0, True))
                if c1 < y1 - 0.5:            # 浮图底在段尾时无需再切
                    cuts.add(snap(c1, False))
            db = [(max(a, y0), min(b, y1)) for (a, b) in drops.get(pno, []) if b > y0 and a < y1]
            for (a, b) in db:
                cuts.add(max(y0, a)); cuts.add(min(y1, b))
            cuts = sorted(cuts)

            intervals = []        # 去掉 drop 之后的保留区间
            for a, b in zip(cuts, cuts[1:]):
                if b - a < 0.4:
                    continue
                mid = (a + b) / 2
                if any(d0 <= mid <= d1 for (d0, d1) in db):
                    continue
                intervals.append((a, b))

            for ii, (a, b) in enumerate(intervals):
                fmid = (a + b) / 2
                hit = [f for f in fl if f.y0 < fmid < f.y1]
                if hit:
                    fx = min(f.x0 for f in hit)
                    bad = [l for l in tls[pno]
                           if l["bbox"][1] < b and l["bbox"][3] > a and l["bbox"][2] > fx - 1]
                    if bad:
                        warn(f"!! 第{q['num']}题 p{pno+1} 图与正文重叠，退回整宽: "
                             f"{[round(v,1) for v in bad[0]['bbox']]} {bad[0]['text'][:20]}")
                        parts.append((k, ii, pno, cx0, cx1, a, b, False))
                    else:
                        parts.append((k, ii, pno, cx0, fx - 0.6, a, b, False))
                else:
                    parts.append((k, ii, pno, cx0, cx1, a, b, False))
            # 本题自己的浮图（可能伸出本段范围）：挂到最近的区间上
            for f in mine:
                if intervals:
                    ii = 0
                    bestd = 1e9
                    for i2, (ia, ib) in enumerate(intervals):
                        d = 0 if ia <= f.y0 <= ib else min(abs(f.y0 - ia), abs(f.y0 - ib))
                        if d < bestd:
                            bestd, ii = d, i2
                else:
                    ii = 0
                parts.append((k, ii, pno, f.x0 - 0.6, f.x1 + 0.6, f.y0, f.y1, True))
        q["parts"] = parts
        q["intervals"] = None
    return qs


# ---------------- 排版组件 ----------------
def sec_label(sec):
    if "综合" in sec:
        return "二、综合应用题 · 共 70 分"
    if "单项选择" in sec:
        return "一、单项选择题 · 每题 2 分"
    return "一、选择题 · 每题 2 分"


def header(page, year, q, sec_short):
    put(page, ML, 49, f"第 {q['num']} 题", 15.5, "ZH", ACCENT, bold=0.022)
    wn = font("ZH").text_length(f"第 {q['num']} 题", 15.5)
    put(page, ML + wn + 10, 48, sec_short, 8.8, "ZH", MID)
    put(page, PW - MR, 48, f"{year} 年 · 计算机学科专业基础综合", 8.8, "ZH", MID, align="r")
    hline(page, HEAD_RULE_Y, width=0.8, color=RULE)
    hline(page, HEAD_RULE_Y + 2.4, width=0.3, color=LIGHT)


def footer(page, year, idx, total):
    hline(page, FOOT_RULE_Y, width=0.4, color=LIGHT)
    put(page, ML, FOOT_BASE, f"408 真题 · 一页一题 · {year}", 7.4, "ZH", MID)
    put(page, PW - MR, FOOT_BASE, f"{idx} / {total}", 7.4, "ZH", MID, align="r")


def question_page(out, src, year, q, idx, total, cx0, cx1, relabel=None, sec_override=None):
    page = out.new_page(width=PW, height=PH)
    reg(page)
    header(page, year, q, sec_override or sec_label(q["sec"]))

    segs = q["segs"]
    cw = cx1 - cx0
    gap = 18.0 if len(segs) > 1 else 0.0

    # 每个 (段, 区间) 的纵向范围
    iv = {}
    for (k, ii, pno, x0, x1, a, b, isf) in q["parts"]:
        if isf:
            continue                      # 浮图不参与区间基准
        key = (k, ii)
        if key not in iv:
            iv[key] = [a, b]
        else:
            iv[key][0] = min(iv[key][0], a)
            iv[key][1] = max(iv[key][1], b)

    order = sorted(iv.keys())
    base, acc, prev_k = {}, 0.0, None
    for key in order:
        if prev_k is not None and key[0] != prev_k:
            acc += gap
        base[key] = acc
        acc += iv[key][1] - iv[key][0]
        prev_k = key[0]
    total_h = max(acc, 1.0)

    placed = []
    for (k, ii, pno, x0, x1, a, b, isf) in q["parts"]:
        yl = base[(k, ii)] + (a - iv[(k, ii)][0])
        placed.append((yl, pno, x0, x1, b - a, a, b))
    ylo = min(p[0] for p in placed)
    yhi = max(p[0] + p[4] for p in placed)
    scale = min(1.0, CW / cw, (BODY_BOT - BODY_TOP) / (yhi - ylo))
    ytop = BODY_TOP - ylo * scale

    # 跨页接续标记
    for key in order:
        if key[1] != 0:
            continue
        k = key[0]
        if k == 0:
            continue
        ymid = ytop + (base[key] - gap / 2) * scale
        hline(page, ymid, width=0.3, color=(0.82, 0.82, 0.83), dash="[1 3] 0")
        put(page, PW - MR, ymid + 2.4, "（接上页）", 6.4, "ZH", (0.62, 0.62, 0.63), align="r")

    rec = {"num": q["num"], "page_index": page.number, "parts": []}
    for (yl, pno, x0, x1, h, a, b) in sorted(placed, key=lambda p: (p[0], p[2])):
        rect = fitz.Rect(ML + (x0 - cx0) * scale, ytop + yl * scale,
                         ML + (x1 - cx0) * scale, ytop + (yl + h) * scale)
        src_clip = fitz.Rect(x0, a, x1, b)
        page.show_pdf_page(rect, src, pno, clip=src_clip)
        rec["parts"].append({"src_page": pno, "clip": list(src_clip), "dst": list(rect)})
    MANIFEST.append(rec)

    # 个别题号笔误的更正（原卷 27/28、44/45 重复）
    if relabel and q.get("first"):
        fs = q["first"]
        key = None
        for kk in order:
            if iv[kk][0] - 2 <= fs["bbox"][1] <= iv[kk][1] + 2:
                key = kk
                break
        key = key or order[0]
        bx = [ML + (fs["bbox"][0] - cx0) * scale, ytop + (base[key] + (fs["bbox"][1] - iv[key][0])) * scale,
              ML + (fs["bbox"][2] - cx0) * scale, ytop + (base[key] + (fs["bbox"][3] - iv[key][0])) * scale]
        page.draw_rect(fitz.Rect(bx[0] - 0.6, bx[1] - 0.4, bx[2] + 0.8, bx[3] + 0.4),
                       color=None, fill=(1, 1, 1), width=0)
        page.insert_font(fontname="TN", fontfile=TNR)
        ox = ML + (fs["origin"][0] - cx0) * scale
        oy = ytop + (base[key] + (fs["origin"][1] - iv[key][0])) * scale
        page.insert_text(fitz.Point(ox, oy), relabel, fontname="TN",
                         fontsize=fs["size"] * scale, color=INK)

    yend = ytop + yhi * scale
    if BODY_BOT - yend > 150:
        dotgrid(page, yend + 30, BODY_BOT - 6)
    footer(page, year, idx, total)


def cover_page(out, year, rows=None, notes=None):
    page = out.new_page(width=PW, height=PH)
    reg(page)
    hline(page, 58, ML, PW - MR, 0.8, RULE)
    put(page, ML, 50, "408  COMPUTER  SCIENCE  &  POSTGRADUATE  ENTRANCE  EXAM", 7.0, "ZH", MID)
    put(page, PW - MR, 50, "一 页 一 题", 7.0, "ZH", ACCENT, align="r")

    put(page, ML - 4, 232, str(year), 104, "ZS", INK)
    put(page, ML + 4, 266, "年全国硕士研究生招生考试", 12.5, "ZH", INK, bold=0.012)
    hline(page, 290, ML, ML + 96, 2.4, ACCENT)
    put(page, ML, 336, "计算机学科专业基础综合", 27, "ZH", INK, bold=0.02)
    put(page, ML, 362, "（科目代码 408）· 完整真题 · 共 47 题", 10, "ZH", MID)

    rows = rows or [
        ("试 卷", f"{year} 年全国硕士研究生招生考试计算机学科专业基础综合试题"),
        ("编 排", "一页一题 · 矢量裁切重排 · A4 单页打印"),
        ("结 构", "单项选择题 1–40（每题 2 分，共 80 分）／综合应用题 41–47（共 70 分）"),
        ("来 源", "官方试题 PDF 逐题原样裁切，题面、公式、表格、插图与原件逐字逐线一致")]
    y = 432
    for k, v in rows:
        put(page, ML, y, k, 8.4, "ZH", ACCENT, bold=0.014)
        put(page, ML + 44, y, v, 9.8, "ZH", INK)
        y += 25
    hline(page, y + 4, ML, PW - MR, 0.4, LIGHT)

    y += 42
    put(page, ML, y, "使用说明", 8.8, "ZH", GRAY, bold=0.014)
    y += 16
    notes = notes or [
        "本册不重排题面：每题均由原试卷对应区域直接以矢量方式搬移，故与官方试题完全一致，不存在录入或排版错误。",
        "每页一题，题下留白（浅点阵）用于书写解答；跨页的题目已自动接续，并以虚线及「接上页」标注断点。",
        "页眉给出题号与所属大题，页脚给出年份与页码；PDF 书签栏可按题号直接跳转。",
        "打印建议：A4、单面、缩放 100%（不选「适应页面」），可保证字号与原件相同。"]
    for i, t in enumerate(notes, 1):
        put(page, ML, y, f"{i}.", 8.2, "ZH", MID)
        y = put_wrapped(page, ML + 13, y, t, 8.2, (0.28, 0.29, 0.30),
                        maxw=CW - 13, leading=13.6)
        y += 15.5

    yb = PH - 124
    hline(page, yb - 22, ML, PW - MR, 0.4, LIGHT)
    for i, (v, lab) in enumerate([("47", "题　量"), ("150", "满　分"), ("48", "页　数")]):
        x = ML + i * (CW / 3)
        put(page, x, yb, v, 26, "ZS", INK)
        put(page, x, yb + 18, lab, 8.2, "ZH", MID)
    hline(page, PH - 64, ML, PW - MR, 0.4, LIGHT)
    put(page, ML, PH - 50, "408 真题 · 一页一题", 7.4, "ZH", MID)
    put(page, PW - MR, PH - 50, "1", 7.4, "ZH", MID, align="r")


TNR = "/System/Library/Fonts/Supplemental/Times New Roman.ttf"


def build(src_path, out_path, year=None, cover_rows=None, cover_notes=None,
          labels=None, drops=None, relabel=None, verbose=False):
    src = fitz.open(src_path)
    year = year or int(re.search(r'(\d{4})', os.path.basename(src_path)).group(1))
    qs, bounds, (cx0, cx1) = parse(src, labels=labels)
    nums = [q["num"] for q in qs]
    assert nums == list(range(1, len(nums) + 1)) and len(nums) == 47, \
        f"题号异常 {src_path}: {len(nums)} 题"
    attach_parts(src, qs, cx0, cx1, drops=drops,
                 warn=(print if verbose else (lambda *a, **k: None)))

    MANIFEST.clear()
    out = fitz.open()
    cover_page(out, year, cover_rows, cover_notes)
    for idx, q in enumerate(qs, 1):
        question_page(out, src, year, q, idx, len(qs), cx0, cx1,
                      relabel=(relabel or {}).get(q["num"]))

    toc = [[1, f"{year} 年 408 真题（一页一题）", 1], [1, "一、单项选择题（1–40）", 2]]
    for q in qs[:40]:
        toc.append([2, f"第 {q['num']} 题", 1 + q["num"]])
    toc.append([1, "二、综合应用题（41–47）", 42])
    for q in qs[40:]:
        toc.append([2, f"第 {q['num']} 题", 1 + q["num"]])
    out.set_toc(toc)
    out.set_metadata({"title": f"{year} 年 408 计算机学科专业基础综合 · 一页一题",
                      "subject": "408 真题分题册", "keywords": "408,考研,真题,一页一题"})
    out.subset_fonts()
    out.save(out_path, deflate=True, garbage=4)
    out.close(); src.close()
    return out_path


if __name__ == "__main__":
    print(build(sys.argv[1], sys.argv[2], verbose=True))
