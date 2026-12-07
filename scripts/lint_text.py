#!/usr/bin/env python3
"""デッキJSONの文章を抜き出して yomiyasu lint（--doc-type slides）にかける。

使い方: python3 lint_text.py deck.json
yomiyasu は ~/workspace/custom-skills/yomiyasu/ にある前提。
見つからなければその旨を出して終了コード0（生成は止めない）。

注意: このスキルの見出しは「結論の言い切り文」が指定形式のため、
yomiyasu の「見出しは短い項目名に」という指摘は当てない
（yomiyasu の slides 種類でも、見出しの形を指定されている場合は直さない決まり）。
候補は手がかりであり、直す合図ではない。意味が変わる直しはしない。
"""
import json
import os
import subprocess
import sys

YOMIYASU = os.path.expanduser(
    "~/workspace/custom-skills/yomiyasu/scripts/yomiyasu_lint.py")

SKIP_KEYS = {"template", "section", "tag", "source", "note", "theme", "footer",
             "label", "letter", "position", "unit", "page", "name", "role"}


def collect(obj, out):
    if isinstance(obj, str):
        if obj.strip():
            out.append(obj.strip())
    elif isinstance(obj, list):
        for v in obj:
            collect(v, out)
    elif isinstance(obj, dict):
        for k, v in obj.items():
            if k in SKIP_KEYS:
                continue
            collect(v, out)


def main():
    if len(sys.argv) < 2:
        print("使い方: lint_text.py deck.json")
        return 2
    if not os.path.exists(YOMIYASU):
        print("yomiyasu が見つからないため文章点検を省略")
        return 0
    deck = json.load(open(sys.argv[1], encoding="utf-8"))
    lines = []
    for i, slide in enumerate(deck.get("slides", []), 1):
        texts = []
        collect(slide, texts)
        if texts:
            lines.append(f"## p.{i}")
            lines.extend(f"- {t}" for t in texts)
    r = subprocess.run(
        [sys.executable, YOMIYASU, "--doc-type", "slides", "-"],
        input="\n".join(lines), capture_output=True, text=True)
    print(r.stdout or r.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
