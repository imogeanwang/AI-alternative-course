#!/usr/bin/env python3
"""W4 · 把 W3 的综述资产重排成 gap-analysis 实验要求的语料结构。

lab 要求的三层语料：
    review/10-pool.md      文献池（≥20 篇）
    review/30-notes/       逐篇笔记（单篇一层，gap 密度最高）
    review/90-final.md     综述终稿（综述层）

我们 W3 的资产是 01_pool.md / 02_notes.md / final.md，命名与粒度都不同，
这里生成副本到 deliverables/w04/corpus/，不动 W3 已发布的页面。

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
SCREENED = ROOT / "deliverables" / "w02" / "data" / "screened.csv"
ABSTRACTS = ROOT / "deliverables" / "w03" / "data" / "abstracts.json"
CORPUS = W04 / "corpus"


def slug(title, idx):
    s = re.sub(r"[^a-z0-9]+", "-", (title or "").lower()).strip("-")[:48]
    return f"{idx:02d}-{s}"


def main():
    (CORPUS / "30-notes").mkdir(parents=True, exist_ok=True)

    # 1) 文献池
    pool = (REVIEW / "01_pool.md").read_text(encoding="utf-8")
    (CORPUS / "10-pool.md").write_text(pool, encoding="utf-8")

    # 2) 终稿
    final = (REVIEW / "final.md").read_text(encoding="utf-8")
    (CORPUS / "90-final.md").write_text(final, encoding="utf-8")

    # 3) 逐篇笔记：每篇一个文件，含题录 + 摘要原文 + 待填的提取位
    rows = [r for r in csv.DictReader(open(SCREENED, encoding="utf-8-sig")) if r["label"] == "拟纳入"]
    abstracts = json.loads(ABSTRACTS.read_text(encoding="utf-8"))

    for i, r in enumerate(rows, 1):
        key = r["key"]
        a = abstracts.get(key, {})
        ab = (a.get("abstract") or r.get("abstract") or "").strip()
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
- 理论框架：
- 数据与方法：
- 核心发现：
- **局限 / 未来工作**（gap 信号密度最高，注意逐字摘录并标位置）：
"""
        (CORPUS / "30-notes" / f"{slug(r['title'], i)}.md").write_text(body, encoding="utf-8")

    print(f"语料已生成：{CORPUS}")
    print(f"  10-pool.md、90-final.md、30-notes/ {len(rows)} 篇")
    have = sum(1 for r in rows if (abstracts.get(r['key'], {}).get('abstract') or r.get('abstract') or '').strip())
    print(f"  其中有摘要的 {have} 篇，题名级的 {len(rows) - have} 篇")


if __name__ == "__main__":
    main()
