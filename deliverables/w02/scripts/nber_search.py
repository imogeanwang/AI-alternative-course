#!/usr/bin/env python3
"""W2 文献检索 · NBER 工作论文源客户端。

NBER 不签发 API key，也没有正式的公开 API 文档；这里用的是 NBER 官网自己在用的
公开 JSON 端点（非正式承诺，接口若变动需重写解析）：

    https://www.nber.org/api/v1/working_page_listing/contentType/working_paper/_/_/search
        ?page=1&perPage=50&sortBy=public_date&q=<检索词>

注意：q= 是 OR 语义——多写一个词只会让命中变多，不会变准。
所以这里支持「查询文件里每行一个短语」，逐条检索后再按题名去重合并，
用精确短语换检索质量（实测 "regulatory uncertainty" 全库仅 3 条）。

用法（在仓库根目录运行）：
    python deliverables/w02/scripts/nber_search.py --query-file deliverables/w02/data/queries/nber.txt --max-results 30

接口返回摘要（abstract），但没有 DOI 与被引数。
"""

import argparse
import csv
import datetime
import re
import sys
import time
from pathlib import Path

import requests

API = ("https://www.nber.org/api/v1/working_page_listing/contentType/working_paper"
       "/_/_/search")
DEFAULT_OUT = Path(__file__).resolve().parent.parent / "data" / "nber_results.csv"
PAGE = 50
TAG_RE = re.compile(r"<[^>]+>")
YEAR_RE = re.compile(r"\b(19|20)\d{2}\b")


def clean_authors(raw_list):
    names = []
    for a in raw_list or []:
        name = TAG_RE.sub("", a).strip()
        if name:
            names.append(name)
    return "; ".join(names)


def fetch_page(query, page, retries=3, timeout=30):
    params = {"page": page, "perPage": PAGE, "sortBy": "public_date", "q": query}
    headers = {"User-Agent": "Mozilla/5.0 (ai4s-portfolio academic search)"}
    last = None
    for attempt in range(1, retries + 1):
        try:
            r = requests.get(API, params=params, headers=headers, timeout=timeout)
            r.raise_for_status()
            return r.json()
        except ValueError:
            raise SystemExit("NBER 返回的不是 JSON——接口可能变了（返回了 HTML）。需要重写解析。")
        except requests.RequestException as exc:
            last = exc
            if attempt < retries:
                time.sleep(3 * attempt)
    raise SystemExit(f"NBER 请求失败：{last}")


def main():
    ap = argparse.ArgumentParser(description="NBER 工作论文检索")
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--query", help="单个检索短语")
    group.add_argument("--query-file", help="每行一个检索短语（推荐）")
    ap.add_argument("--max-results", type=int, default=30, help="每个短语最多取多少条")
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    args = ap.parse_args()

    if args.query_file:
        queries = [ln.strip() for ln in Path(args.query_file).read_text(encoding="utf-8").splitlines()
                   if ln.strip() and not ln.strip().startswith("#")]
    else:
        queries = [args.query.strip()]

    retrieved_at = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    seen, rows = set(), []
    for q in queries:
        print(f"检索：{q}")
        got, page = 0, 1
        while got < args.max_results:
            data = fetch_page(q, page)
            results = data.get("results") or []
            if not results:
                break
            for item in results:
                title = (item.get("title") or "").strip()
                key = re.sub(r"[^a-z0-9]+", " ", title.lower()).strip()
                if key in seen:
                    continue
                seen.add(key)
                date = (item.get("displaydate") or item.get("publisheddate") or "").strip()
                m = YEAR_RE.search(date)
                url = item.get("url") or ""
                rows.append({
                    "query": q,
                    "source": "nber",
                    "retrieved_at": retrieved_at,
                    "title": title,
                    "authors": clean_authors(item.get("authors")),
                    "year": m.group(0) if m else "",
                    "venue": "NBER Working Paper",
                    "cited_by": "",
                    "doi": "",
                    "arxiv_id": "",
                    "url": f"https://www.nber.org{url}" if url.startswith("/") else url,
                    "abstract": " ".join((item.get("abstract") or "").split()),
                    "snippet": "",
                })
                got += 1
                if got >= args.max_results:
                    break
            if len(results) < PAGE:
                break
            page += 1
            time.sleep(1.0)  # 对方的公开端点，放慢一点
        print(f"  取到 {got} 条")

    if not rows:
        print("没有命中结果。")
        return

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    fields = ["query", "source", "retrieved_at", "title", "authors", "year", "venue",
              "cited_by", "doi", "arxiv_id", "url", "abstract", "snippet"]
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"去重后共 {len(rows)} 条，已写入 {out}")
    for row in rows[:5]:
        print(f"  [{row['year']}] {row['title'][:70]}")


if __name__ == "__main__":
    sys.exit(main())
