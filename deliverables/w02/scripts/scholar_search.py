#!/usr/bin/env python3
"""W2 文献检索 · Google Scholar 源客户端（经 SerpAPI）。

官方文档：https://serpapi.com/google-scholar-api
接口：https://serpapi.com/search.json?engine=google_scholar
认证：api_key（从环境变量 Serp_API_KEY 或仓库根目录 .env 读）
限制：num ≤ 20 一页；免费额度约 100 次/月

用法（在仓库根目录运行）：
    python deliverables/w02/scripts/scholar_search.py --query-file deliverables/w02/data/queries/scholar.txt --max-results 40

没有配置 key 时打印提示并正常退出（降级），不抛堆栈。
"""

import argparse
import csv
import datetime
import os
import re
import sys
import time
from pathlib import Path

import requests

try:  # key 放在 .env 里，读不到环境变量也不算错
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).resolve().parents[3] / ".env")
except Exception:  # pragma: no cover
    pass

API = "https://serpapi.com/search.json"
DEFAULT_OUT = Path(__file__).resolve().parent.parent / "data" / "scholar_results.csv"
PAGE = 20
YEAR_RE = re.compile(r"\b(19|20)\d{2}\b")


def year_from(summary):
    m = YEAR_RE.search(summary or "")
    return m.group(0) if m else ""


def authors_from(result):
    info = result.get("publication_info") or {}
    names = [a.get("name", "").strip() for a in (info.get("authors") or []) if a.get("name")]
    if names:
        return "; ".join(names)
    summary = info.get("summary") or ""
    return summary.split(" - ")[0].strip() if " - " in summary else ""


def venue_from(result):
    summary = (result.get("publication_info") or {}).get("summary") or ""
    parts = [p.strip() for p in summary.split(" - ")]
    return parts[1] if len(parts) >= 2 else ""


def cited_from(result):
    inline = result.get("inline_links") or {}
    cb = inline.get("cited_by") or {}
    return cb.get("total", "")


def fetch_page(query, start, api_key, retries=3, timeout=30):
    params = {
        "engine": "google_scholar",
        "q": query,
        "num": PAGE,
        "start": start,
        "api_key": api_key,
    }
    last = None
    for attempt in range(1, retries + 1):
        try:
            r = requests.get(API, params=params, timeout=timeout)
            if r.status_code == 401:
                raise SystemExit("SerpAPI 401：key 无效或未生效。检查 .env 里的 Serp_API_KEY。")
            r.raise_for_status()
            data = r.json()
            if data.get("error"):
                raise SystemExit(f"SerpAPI 返回错误：{data['error']}")
            return data.get("organic_results") or []
        except requests.RequestException as exc:
            last = exc
            if attempt < retries:
                time.sleep(3 * attempt)
    raise SystemExit(f"SerpAPI 请求失败：{last}")


def main():
    ap = argparse.ArgumentParser(description="Google Scholar 检索（SerpAPI）")
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--query", help="检索式")
    group.add_argument("--query-file", help="从文本文件读取检索式（推荐）")
    ap.add_argument("--max-results", type=int, default=20, help="返回条数，按 20 条一页翻")
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    args = ap.parse_args()

    api_key = os.environ.get("Serp_API_KEY", "").strip()
    if not api_key:
        print("没有配置 Serp_API_KEY，跳过 Google Scholar（降级）。")
        print("把 key 写进仓库根目录的 .env：Serp_API_KEY=你的key")
        return

    query = Path(args.query_file).read_text(encoding="utf-8").strip() if args.query_file else args.query.strip()
    print(f"检索式：{query}")
    print(f"目标 {args.max_results} 条（每页 {PAGE} 条）……")

    rows, start = [], 0
    while len(rows) < args.max_results:
        batch = fetch_page(query, start, api_key)
        if not batch:
            break
        for item in batch:
            rows.append({
                "title": (item.get("title") or "").strip(),
                "authors": authors_from(item),
                "year": year_from((item.get("publication_info") or {}).get("summary")),
                "venue": venue_from(item),
                "cited_by": cited_from(item),
                "doi": "",
                "arxiv_id": "",
                "url": item.get("link") or "",
                "abstract": "",  # Google Scholar 不给摘要
                "snippet": " ".join((item.get("snippet") or "").split()),
            })
            if len(rows) >= args.max_results:
                break
        start += PAGE
        if len(batch) < PAGE:
            break
        time.sleep(1.1)  # 免费额度有限，页间放慢

    if not rows:
        print("没有命中结果。")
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
            w.writerow({**row, "query": query, "source": "scholar", "retrieved_at": retrieved_at})
    print(f"命中 {len(rows)} 条，已写入 {out}")
    for row in rows[:5]:
        print(f"  [{row['year']}] 引用 {row['cited_by'] or '-'} · {row['title'][:70]}")


if __name__ == "__main__":
    sys.exit(main())
