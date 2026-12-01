#!/usr/bin/env python3
"""W2 文献检索 · Web of Science Starter API 客户端。

官方文档：https://developer.clarivate.com/apis/wos-starter
接口：https://api.clarivate.com/apis/wos-starter/v1/documents
认证：请求头 X-ApiKey（从环境变量 WOS_API_KEY 或仓库根目录 .env 读）
限制：免费 1 次/秒、50 次/天；limit ≤ 50 一页

检索式写法（WoS 的 TS= 是主题检索，PY= 限年份）：
    TS=("regulatory uncertainty" OR "supervisory uncertainty") AND TS=(bank* OR "banking sector") AND PY=2010-2026

用法（在仓库根目录运行）：
    python deliverables/w02/scripts/wos_search.py --query-file deliverables/w02/data/queries/wos.txt --max-results 50

没有配置 key 时打印提示并正常退出（降级）。
"""

import argparse
import csv
import datetime
import os
import sys
import time
from pathlib import Path

import requests

try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).resolve().parents[3] / ".env")
except Exception:  # pragma: no cover
    pass

API = "https://api.clarivate.com/apis/wos-starter/v1/documents"
DEFAULT_OUT = Path(__file__).resolve().parent.parent / "data" / "wos_results.csv"
PAGE = 50


def build_query(raw):
    """裸词自动包成 TS=("词") 并用 AND 连接；已含 TS=/PY= 的原样返回。"""
    raw = " ".join(raw.split())
    if "TS=" in raw.upper() or "PY=" in raw.upper():
        return raw
    words = [w for w in raw.split() if w]
    return " AND ".join(f'TS=("{w}")' for w in words)


def fetch_page(query, page, api_key, retries=3, timeout=30):
    params = {
        "q": query,
        "db": "WOS",
        "limit": PAGE,
        "page": page,
        "sortField": "RS+D",
    }
    headers = {"X-ApiKey": api_key, "Accept": "application/json"}
    last = None
    for attempt in range(1, retries + 1):
        try:
            r = requests.get(API, params=params, headers=headers, timeout=timeout)
            if r.status_code == 401:
                raise SystemExit("WoS 401：key 无效或未激活。检查 .env 里的 WOS_API_KEY。")
            if r.status_code == 400:
                raise SystemExit(f"WoS 400：检索式语法有误。服务端返回：{r.text[:300]}")
            if r.status_code == 429:
                time.sleep(2)
                continue
            r.raise_for_status()
            return r.json()
        except requests.RequestException as exc:
            last = exc
            if attempt < retries:
                time.sleep(3 * attempt)
    raise SystemExit(f"WoS 请求失败：{last}")


def parse_hit(hit):
    source = hit.get("source") or {}
    authors = [a.get("displayName", "").strip()
               for a in ((hit.get("names") or {}).get("authors") or []) if a.get("displayName")]
    cited = ""
    for c in hit.get("citations") or []:
        if str(c.get("db", "")).upper() == "WOS":
            cited = c.get("count", "")
            break
    return {
        "title": (hit.get("title") or "").strip(),
        "authors": "; ".join(authors),
        "year": str(source.get("publishYear") or ""),
        "venue": (source.get("sourceTitle") or "").strip(),
        "doi": ((hit.get("identifiers") or {}).get("doi") or "").lower(),
        "arxiv_id": "",
        "url": f"https://www.webofscience.com/wos/woscc/full-record/{hit.get('uid', '')}" if hit.get("uid") else "",
        "abstract": "",  # Starter 计划不返回摘要全文
        "cited_by": cited,
        "snippet": "",
    }


def main():
    ap = argparse.ArgumentParser(description="Web of Science Starter 检索")
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--query", help="WoS 检索式，或裸关键词（自动包成 TS=）")
    group.add_argument("--query-file", help="从文本文件读取检索式（推荐）")
    ap.add_argument("--max-results", type=int, default=50, help="返回条数，按 50 条一页")
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    args = ap.parse_args()

    api_key = os.environ.get("WOS_API_KEY", "").strip()
    if not api_key:
        print("没有配置 WOS_API_KEY，跳过 Web of Science（降级）。")
        print("把 key 写进仓库根目录的 .env：WOS_API_KEY=你的key")
        return

    raw = Path(args.query_file).read_text(encoding="utf-8").strip() if args.query_file else args.query
    query = build_query(raw)
    print(f"检索式：{query}")
    print(f"目标 {args.max_results} 条（每页 {PAGE} 条）……")

    rows, page, total = [], 1, None
    while len(rows) < args.max_results:
        data = fetch_page(query, page, api_key)
        total = (data.get("metadata") or {}).get("total", total)
        hits = data.get("hits") or []
        if not hits:
            break
        for h in hits:
            rows.append(parse_hit(h))
            if len(rows) >= args.max_results:
                break
        if len(hits) < PAGE:
            break
        page += 1
        time.sleep(1.1)  # 免费额度 1 次/秒

    if not rows:
        print("没有命中结果。检查检索式语法（TS= 子句之间要有 AND、括号配平、英文引号）。")
        return

    retrieved_at = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    fields = ["query", "source", "retrieved_at", "title", "authors", "year", "venue",
              "cited_by", "doi", "arxiv_id", "url", "abstract", "snippet"]
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for row in rows:
            w.writerow({**row, "query": query, "source": "wos", "retrieved_at": retrieved_at})
    print(f"命中 {len(rows)} 条（库内共 {total} 条），已写入 {out}")
    for row in rows[:5]:
        print(f"  [{row['year']}] 引用 {row['cited_by'] or '-'} · {row['title'][:70]}")


if __name__ == "__main__":
    sys.exit(main())
