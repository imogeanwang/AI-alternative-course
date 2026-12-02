#!/usr/bin/env python3
"""W2 · 多源检索结果合并去重。

去重优先级：DOI → arXiv ID → 规范化题名。
同一篇文献出现在多个源时，保留首次出现的那行，并把来源合并进 sources 列。

用法：
    python deliverables/w02/scripts/merge_results.py \
        --out deliverables/w02/data/merged_results.csv \
        deliverables/w02/data/arxiv_results.csv deliverables/w02/data/scholar_results.csv
"""

import argparse
import csv
import re
from pathlib import Path

FIELDS = ["key", "sources", "source", "query", "retrieved_at", "title", "authors",
          "year", "doi", "arxiv_id", "url", "abstract", "venue", "cited_by", "snippet"]


def norm_title(title):
    return re.sub(r"[^a-z0-9]+", " ", (title or "").lower()).strip()


def make_key(row):
    doi = (row.get("doi") or "").strip().lower()
    aid = (row.get("arxiv_id") or "").strip().lower()
    if doi:
        return f"doi:{doi}"
    if aid:
        return f"arxiv:{aid}"
    return f"title:{norm_title(row.get('title'))}"


def main():
    ap = argparse.ArgumentParser(description="合并多源检索结果")
    ap.add_argument("--out", required=True)
    ap.add_argument("csvs", nargs="+")
    args = ap.parse_args()

    seen, rows, per_source = {}, [], {}
    for path in args.csvs:
        with open(path, encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                src = (row.get("source") or Path(path).stem).strip()
                per_source[src] = per_source.get(src, 0) + 1
                key = make_key(row)
                if key in seen:
                    seen[key]["sources"].add(src)
                    continue
                item = {k: (row.get(k) or "").strip() for k in FIELDS}
                item.update({"key": key, "source": src, "sources": {src}})
                seen[key] = item
                rows.append(item)

    for r in rows:
        if isinstance(r["sources"], set):
            r["sources"] = "、".join(sorted(r["sources"]))

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)

    print("各源读取：", "、".join(f"{k} {v} 条" for k, v in per_source.items()))
    print(f"去重后 {len(rows)} 条 → {out}")


if __name__ == "__main__":
    main()
