#!/usr/bin/env python3
"""W2 · 初筛：把人工/AI 的标注合并进检索结果，生成 screened.csv。

流程约定（人定标准、AI 执行、人抽查）：
  1. 人先写纳入排除标准（见 search-tools.html）；
  2. AI 按标准逐条标注，结果存 screening_labels.json；
  3. 本脚本把标注合并进原始 CSV，输出可提交的 screened.csv；
  4. 人抽查 10 条，不同意的改 JSON 后重跑。

用法：
    python deliverables/w02/scripts/screen.py --csv deliverables/w02/data/arxiv_results.csv \
        --labels deliverables/w02/data/screening_labels.json
"""

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

DEFAULT_OUT = Path(__file__).resolve().parent.parent / "data" / "screened.csv"
KEEP = ["query", "source", "retrieved_at", "title", "authors", "year", "arxiv_id",
        "doi", "url", "abstract", "label", "reason"]


def main():
    ap = argparse.ArgumentParser(description="合并初筛标注")
    ap.add_argument("--csv", required=True, help="原始检索结果 CSV")
    ap.add_argument("--labels", required=True, help="标注 JSON（arxiv_id -> label/reason）")
    ap.add_argument("--out", default=str(DEFAULT_OUT), help="输出 screened.csv")
    args = ap.parse_args()

    labels = json.loads(Path(args.labels).read_text(encoding="utf-8"))
    with open(args.csv, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    out_rows = []
    for row in rows:
        key = (row.get("arxiv_id") or "").strip()
        mark = labels.get(key)
        if mark is None:
            mark = {"label": "待定", "reason": "未标注（请人工补判）"}
        out_rows.append({**row, **mark})

    counts = Counter(r["label"] for r in out_rows)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=KEEP, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(out_rows)

    print(f"共 {len(out_rows)} 条：", "、".join(f"{k} {v} 条" for k, v in sorted(counts.items())))
    print(f"已写入 {out}")


if __name__ == "__main__":
    main()
