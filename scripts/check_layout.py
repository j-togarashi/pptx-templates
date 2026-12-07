#!/usr/bin/env python3
"""生成したPPTXのレイアウトを機械検査する。

使い方: python3 check_layout.py deck.pptx [--forbid forbid.txt]
検査: スライド外へのはみ出し / 空のテキストボックス / 文字あふれの見積もり /
      伏せ字・プレースホルダーの残り / 禁止語（顧客名・社内語など）
終了コード: エラーがあれば1、警告のみなら0。
"""
import math
import re
import sys

from pptx import Presentation
from pptx.util import Emu

PLACEHOLDER = re.compile(r"(Text \d+|ラベル ?\d+|パーツ\d+|Lorem|TODO|XXX|◯◯|○○|画像挿入予定)")


def est_lines(text, width_in, size_pt):
    """全角換算で折り返し行数を見積もる"""
    if not text:
        return 0
    char_w = size_pt / 72  # 全角1文字の幅（inch）
    per_line = max(int(width_in / char_w), 1)
    lines = 0
    for para in text.split("\n"):
        w = sum(1.0 if ord(c) > 0x2E7F else 0.55 for c in para)
        lines += max(1, math.ceil(w / per_line))
    return lines


def check(path, forbid=()):
    prs = Presentation(path)
    W, H = prs.slide_width / 914400, prs.slide_height / 914400
    errors, warnings = [], []
    for idx, slide in enumerate(prs.slides, start=1):
        texts = []
        for shape in slide.shapes:
            x, y = shape.left / 914400, shape.top / 914400
            w, h = shape.width / 914400, shape.height / 914400
            if x < -0.05 or y < -0.05 or x + w > W + 0.05 or y + h > H + 0.05:
                warnings.append(f"p.{idx} 図形がスライド外にはみ出している"
                                f"（x={x:.1f} y={y:.1f} w={w:.1f} h={h:.1f}）")
            if not shape.has_text_frame:
                continue
            text = shape.text_frame.text.strip()
            if not text:
                # 塗りのある図形はデザイン要素なので対象外
                has_fill = shape.fill is not None and shape.fill.type is not None
                if not has_fill and w > 0.6 and h > 0.3:
                    warnings.append(f"p.{idx} 空のテキストボックスがある（{w:.1f}×{h:.1f}in）")
                continue
            texts.append(text)
            if PLACEHOLDER.search(text):
                errors.append(f"p.{idx} 伏せ字・仮置きが残っている「{text[:30]}」")
            for word in forbid:
                if word and word in text:
                    errors.append(f"p.{idx} 禁止語「{word}」が含まれている")
            # 文字あふれの見積もり（最大フォントサイズで計算）
            sizes = [r.font.size.pt for p in shape.text_frame.paragraphs
                     for r in p.runs if r.font.size]
            if sizes:
                size = max(sizes)
                need = est_lines(text, w - 0.15, size) * size * 1.25 / 72
                if need > h + 0.12:
                    warnings.append(f"p.{idx} 文字が枠からあふれる見込み"
                                    f"「{text[:24]}…」必要{need:.1f}in / 枠{h:.1f}in")
        if not texts:
            warnings.append(f"p.{idx} 文字のないスライド")
    return errors, warnings


def main():
    args = sys.argv[1:]
    if not args:
        raise SystemExit("使い方: python3 check_layout.py deck.pptx [--forbid forbid.txt]")
    forbid = []
    if "--forbid" in args:
        i = args.index("--forbid")
        forbid = [ln.strip() for ln in open(args[i + 1], encoding="utf-8")
                  if ln.strip() and not ln.startswith("#")]
        args = args[:i]
    errors, warnings = check(args[0], forbid)
    for e in errors:
        print(f"ERROR: {e}")
    for w in warnings:
        print(f"WARN: {w}")
    print(f"結果: エラー{len(errors)}件 / 警告{len(warnings)}件")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
