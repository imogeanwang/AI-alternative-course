#!/usr/bin/env python3
"""W2 文献检索 · arXiv 源客户端。

arXiv 官方文档：https://info.arxiv.org/help/api/user-manual.html
接口：http://export.arxiv.org/api/query
参数：search_query（检索式，字段前缀 ti: / au: / abs: / all:，可用 AND / OR / ANDNOT）
返回：Atom XML，每篇论文一个 <entry>

用法（在仓库根目录运行）：
    python deliverables/w02/scripts/arxiv_search.py --query 'all:"regulatory uncertainty" AND all:bank' --max-results 50

输出：默认写到 deliverables/w02/data/arxiv_results.csv，
     每行带 query（检索式）、source（arxiv）、retrieved_at（检索时间）三个留痕列。
"""

import argparse
import csv
import datetime
import sys
import time
from pathlib import Path
from urllib.parse import urlencode
from xml.etree import ElementTree

import requests

API = "http://export.arxiv.org/api/query"
NS = {
    "atom": "http://www.w3.org/2005/Atom",
    "arxiv": "http://arxiv.org/schemas/atom",
}
DEFAULT_OUT = Path(__file__).resolve().parent.parent / "data" / "arxiv_results.csv"
MAX_PER_REQUEST = 100  # arXiv 建议单次不超过 100 条


def fetch(query, max_results, timeout=30, retries=3):
    """调用 arXiv API，失败时带退避重试，返回原始 XML 文本。

    arXiv 的使用条款：单次请求间隔不少于 3 秒；403 通常是 IP 被临时限流，
    此时重试只会延长封禁，所以 403 直接给出提示、不再重试。
    """
    params = {
        "search_query": query,
        "start": 0,
        "max_results": min(max_results, MAX_PER_REQUEST),
    }
    # 带可识别的 UA：arXiv 会拦匿名/默认 UA 的高频请求
    headers = {"User-Agent": "ai4s-portfolio/1.0 (course project; contact: local)"}
    last_error = None
    for attempt in range(1, retries + 1):
        try:
            resp = requests.get(API, params=params, headers=headers, timeout=timeout)
            if resp.status_code == 403:
                raise SystemExit(
                    "arXiv 返回 403：这个出口 IP 被临时限流了。\n"
                    "  · 处理：换代理节点/直连、或等几小时到 1–2 天；期间别再请求该接口\n"
                    "  · 备选：OAI-PMH（export.arxiv.org/oai2，不受影响）或 OpenAlex / Semantic Scholar"
                )
            resp.raise_for_status()
            return resp.text
        except requests.RequestException as exc:  # 网络错误、超时、5xx 都走重试
            last_error = exc
            if attempt < retries:
                wait = 3 * attempt
                print(f"  第 {attempt} 次请求失败（{exc}），{wait} 秒后重试", file=sys.stderr)
                time.sleep(wait)
    raise SystemExit(f"arXiv 请求失败：{last_error}")


def parse(xml_text):
    """把 Atom XML 解析成字典列表。"""
    root = ElementTree.fromstring(xml_text)
    rows = []
    for entry in root.findall("atom:entry", NS):
        def text(tag):
            node = entry.find(tag, NS)
            return (node.text or "").strip() if node is not None else ""

        title = " ".join(text("atom:title").split())
        arxiv_id = text("atom:id").rsplit("/", 1)[-1]
        published = text("atom:published")[:10]
        authors = [
            (a.find("atom:name", NS).text or "").strip()
            for a in entry.findall("atom:author", NS)
            if a.find("atom:name", NS) is not None
        ]
        doi = text("arxiv:doi")
        primary = entry.find("arxiv:primary_category", NS)
        rows.append({
            "title": title,
            "authors": "; ".join(authors),
            "year": published[:4],
            "published": published,
            "arxiv_id": arxiv_id,
            "doi": doi,
            "primary_category": primary.get("term") if primary is not None else "",
            "url": f"https://arxiv.org/abs/{arxiv_id}",
            "abstract": " ".join(text("atom:summary").split()),
        })
    return rows


def main():
    ap = argparse.ArgumentParser(description="arXiv 文献检索")
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--query", help="arXiv 检索式，如 'all:\"regulatory uncertainty\" AND all:bank'")
    group.add_argument("--query-file", help="从文本文件读取检索式（推荐，避免不同终端吞掉引号）")
    ap.add_argument("--max-results", type=int, default=50, help="返回条数，单次最多 100")
    ap.add_argument("--out", default=str(DEFAULT_OUT), help="输出 CSV 路径")
    args = ap.parse_args()

    if args.query_file:
        query = Path(args.query_file).read_text(encoding="utf-8").strip()
    else:
        query = args.query.strip()

    print(f"检索式：{query}")
    print(f"请求 {args.max_results} 条……")
    xml_text = fetch(query, args.max_results)
    rows = parse(xml_text)
    if not rows:
        print("没有命中任何文献。检查检索式语法（引号是否配对、字段前缀是否正确）。")
        return

    retrieved_at = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["query", "source", "retrieved_at", "title", "authors", "year",
                  "published", "arxiv_id", "doi", "primary_category", "url", "abstract"]
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({**row, "query": query, "source": "arxiv", "retrieved_at": retrieved_at})

    print(f"命中 {len(rows)} 条，已写入 {out}")
    for row in rows[:5]:
        print(f"  [{row['year']}] {row['title'][:70]}")


if __name__ == "__main__":
    main()
