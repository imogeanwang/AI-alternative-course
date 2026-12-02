#!/usr/bin/env python3
"""W4 · 按 gap-analysis-lab 的要求，把 W3 综述资产重排成三层语料。

    corpus/10-pool.md      文献池（W3 纳入的 25 篇）
    corpus/30-notes/       逐篇笔记（单篇层，gap 密度最高）
    corpus/90-final.md     综述终稿（综述层）

语料来自 W2 宏观审慎库 + W3 二稿定稿。
用法：python deliverables/w04/scripts/build_corpus.py
"""

import csv
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
W04 = HERE.parent
ROOT = W04.parents[1]
REVIEW = ROOT / "deliverables" / "w03" / "review"
SCREENED = ROOT / "deliverables" / "w02" / "data" / "macro" / "screened.csv"
ABSTRACTS = ROOT / "deliverables" / "w03" / "data" / "abstracts_macro.json"
CORPUS = W04 / "corpus"


def slug(title, idx):
    s = re.sub(r"[^a-z0-9]+", "-", (title or "").lower()).strip("-")[:48]
    return f"{idx:02d}-{s}"


def main():
    notes_dir = CORPUS / "30-notes"
    if notes_dir.exists():
        for f in notes_dir.glob("*.md"):
            f.unlink()
    notes_dir.mkdir(parents=True, exist_ok=True)

    (CORPUS / "10-pool.md").write_text(
        (REVIEW / "01_pool.md").read_text(encoding="utf-8"), encoding="utf-8")
    (CORPUS / "90-final.md").write_text(
        (REVIEW / "final.md").read_text(encoding="utf-8"), encoding="utf-8")

    rows = [r for r in csv.DictReader(open(SCREENED, encoding="utf-8-sig"))
            if r["label"] == "拟纳入"]
    abstracts = json.loads(ABSTRACTS.read_text(encoding="utf-8"))

    for i, r in enumerate(rows, 1):
        ab = (abstracts.get(r["key"], {}).get("abstract") or r.get("abstract") or "").strip()
        body = f"""# {r['title']}

- 年份：{r.get('year', '')}
- 来源：{r.get('sources', '')}
- 作者：{r.get('authors', '')}
- DOI：{r.get('doi', '') or '（无）'}
- 链接：{r.get('url', '')}

## 摘要（原文）

{ab if ab else '（摘要不可得：该源只返回题名与片段，本文仅作「题名级证据」使用）'}

## 提取位（供 gap 抽取使用）

- 研究问题：
- 测量 / 方法：
- 数据与样本：
- 核心发现：
- **局限 / 未来工作**（gap 信号密度最高，逐字摘录并标位置）：
"""
        (notes_dir / f"{slug(r['title'], i)}.md").write_text(body, encoding="utf-8")

    have = sum(1 for r in rows
               if (abstracts.get(r["key"], {}).get("abstract") or r.get("abstract") or "").strip())
    print(f"三层语料已重建：{CORPUS}")
    print(f"  池 {len(rows)} 篇 / 笔记 {len(rows)} 个 / 有摘要 {have} 篇")


if __name__ == "__main__":
    main()
