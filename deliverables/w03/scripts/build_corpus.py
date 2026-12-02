#!/usr/bin/env python3
"""W3 · 从 W2 的 screened.csv 生成 RAG 语料 corpus.json。

为什么不直接用课程那 5 段示例文本：课程「进阶 1」就是「换成真实文献」。
用自己 W2 检索到的 41 篇摘要当语料，检索结果才有研究意义。

用法：
    python deliverables/w03/scripts/build_corpus.py
"""

import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
W03 = HERE.parent
CSV = W03.parent / "w02" / "data" / "macro" / "screened.csv"
OUT = W03 / "data" / "corpus.json"


def main():
    with open(CSV, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    docs = []
    for i, r in enumerate(rows):
        abstract = (r.get("abstract") or "").strip()
        if not abstract:
            continue
        docs.append({
            "id": f"paper_{i:02d}",
            "title": (r.get("title") or "").strip(),
            "authors": (r.get("authors") or "").strip(),
            "year": (r.get("year") or "").strip(),
            "source": (r.get("source") or "").strip(),
            "url": (r.get("url") or "").strip(),
            "label": (r.get("label") or "").strip(),
            "text": abstract,
        })

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(docs, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"已生成 {OUT}：{len(docs)} 篇（含摘要）")


if __name__ == "__main__":
    main()
