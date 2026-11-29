# -*- coding: utf-8 -*-
"""质检：结构 / 文字 / 像素三重比对。"""
import os, sys, json, re
import fitz
from PIL import Image, ImageFilter
import numpy as np

SRC = "/Users/shaoyikai/Desktop/考研/408计算机考研/408真题+解析（09-26）/试题"
DST = "/Users/shaoyikai/Desktop/考研/408计算机考研/408真题+解析（09-26）/一页一题"
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine as L

Z = 1.6


def norm(s):
    return re.sub(r'\s+', '', s)


def compare(part, src, out):
    try:
        sp = src[part["src_page"]].get_pixmap(clip=fitz.Rect(part["clip"]),
                                             matrix=fitz.Matrix(Z, Z), colorspace=fitz.csGRAY)
        dp = out.get_pixmap(clip=fitz.Rect(part["dst"]),
                            matrix=fitz.Matrix(Z, Z), colorspace=fitz.csGRAY)
    except Exception as e:
        return None, f"render fail {e}"
    a = Image.frombytes("L", (sp.width, sp.height), sp.samples)
    b = Image.frombytes("L", (dp.width, dp.height), dp.samples)
    if a.size != b.size:
        a = a.resize(b.size, Image.LANCZOS)
    a = a.filter(ImageFilter.GaussianBlur(2.0))
    b = b.filter(ImageFilter.GaussianBlur(2.0))
    A, B = np.asarray(a, dtype=np.float32), np.asarray(b, dtype=np.float32)
    mask = (A < 250) | (B < 250)
    if mask.sum() == 0:
        return 0.0, (a.size, b.size)
    return float(np.abs(A - B)[mask].mean()), (a.size, b.size)


SRC_OVERRIDE = {2026: os.path.join(SRC, "2026-题目与解析（重排校订版）.pdf")}


def check(year, man):
    src = fitz.open(SRC_OVERRIDE.get(year, os.path.join(SRC, f"{year}.pdf")))
    out = fitz.open(os.path.join(DST, f"408-{year}-一页一题.pdf"))
    errs, worst = [], []
    if len(out) != 48:
        errs.append(f"页数 {len(out)} != 48")
    if len(man) != 47:
        errs.append(f"manifest 题数 {len(man)}")

    for rec in man:
        pg = out[rec["page_index"]]
        for p in rec["parts"]:
            d = fitz.Rect(p["dst"])
            if d.x0 < L.ML - 1.2 or d.x1 > L.PW - L.MR + 1.2:
                errs.append(f"第{rec['num']}题 横向越界 {d}")
            if d.y0 < L.BODY_TOP - 1.2 or d.y1 > L.BODY_BOT + 1.2:
                errs.append(f"第{rec['num']}题 纵向越界 {d}")
            if d.height < 3:
                continue
            m, info = compare(p, src, pg)
            if m is not None:
                worst.append((m, rec["num"]))
                if m > 14.0:
                    errs.append(f"第{rec['num']}题 像素差 {m:.1f} {info}")

        # 文字：源裁切区内 ≥60% 落在区内的行，按片断顺序拼接，应与新页逐字一致
        exp, seen = [], set()
        for pi, p in enumerate(rec["parts"]):
            area = fitz.Rect(p["clip"])
            for l in L.lines_of(src[p["src_page"]]):
                r = fitz.Rect(l["bbox"])
                if not r.intersects(area):
                    continue
                if (r & area).get_area() < 0.6 * max(r.get_area(), 1):
                    continue
                key = (p["src_page"], round(r.y0, 1), round(r.x0, 1))
                if key in seen:
                    continue
                seen.add(key)
                exp.append((pi, round(r.y0, 1), round(r.x0, 1), norm(l["text"])))
        exp.sort()
        got = []
        for l in L.lines_of(pg):
            r = fitz.Rect(l["bbox"])
            if r.y1 < 76 or r.y0 > 795:
                continue
            got.append((0, round(r.y0, 1), round(r.x0, 1), norm(l["text"])))
        got.sort()
        etxt = "".join(t for *_, t in exp)
        gtxt = "".join(t for *_, t in got if t != "（接上页）")
        if etxt != gtxt:
            i = 0
            while i < min(len(etxt), len(gtxt)) and etxt[i] == gtxt[i]:
                i += 1
            errs.append(f"第{rec['num']}题 文字差异@{i}: 期望…{etxt[max(0,i-12):i+18]!r} "
                        f"实际…{gtxt[max(0,i-12):i+18]!r}")
    worst.sort(reverse=True)
    return errs, worst[:5]


def main(years=None):
    man = json.load(open(os.path.join(HERE, "manifest.json")))
    years = years or sorted(int(k) for k in man)
    bad = 0
    for y in years:
        errs, worst = check(y, man[str(y)])
        tag = "OK " if not errs else "BAD"
        tail = f"最大像素差 {worst[0][0]:.2f} (第{worst[0][1]}题)" if worst else ""
        print(f"[{tag}] {y}  {tail}")
        for e in errs[:12]:
            print("     -", e)
        bad += len(errs)
    print("总问题数", bad)


if __name__ == "__main__":
    main([int(x) for x in sys.argv[1:]] or None)
