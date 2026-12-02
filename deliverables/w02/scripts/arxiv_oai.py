#!/usr/bin/env python3
"""W2 · 用 arXiv 的 OAI-PMH 通道取元数据（API 被网络过滤时的替代方案）。

背景：export.arxiv.org/api/query 在本机网络下被按路径拦截（403，无 Cloudflare 头），
但同一主机的 OAI-PMH 通道正常。OAI 不支持关键词检索，只能按集合（set）与日期拉，
所以策略是：拉 econ / q-fin 的近期记录，再在本地按关键词过滤。

用法：
    python deliverables/w02/scripts/arxiv_oai.py --from 2026-01-01 --sets econ q-fin --keywords macroprudential
输出：deliverables/w02/data/arxiv_oai.csv（与其它源同 schema，可进 merge_results.py）
"""

import argparse
import csv
import datetime
import re
import sys
import time
from pathlib import Path
from xml.etree import ElementTree

import requests

OAI = "https://export.arxiv.org/oai2"
NS = {"oai": "http://www.openarchives.org/OAI/2.0/",
      "arxiv": "http://arxiv.org/OAI/arXiv/"}
DEFAULT_OUT = Path(__file__).resolve().parent.parent / "data" / "arxiv_oai.csv"
TAG_RE = re.compile(r"<[^>]+>")


def text(node, path):
    n = node.find(path, NS)
    return (n.text or "").strip() if n is not None else ""


def harvest(sets, date_from, date_until, max_pages):
    """逐页拉 OAI 记录，返回 [(set, record_element)]。"""
    out = []
    for s in sets:
        token = None
        pages = 0
        while pages < max_pages:
            params = {"verb": "ListRecords", "metadataPrefix": "arXiv"}
            if token:
                params = {"verb": "ListRecords", "resumptionToken": token}
            else:
                params.update({"set": s, "from": date_from, "until": date_until})
            r = requests.get(OAI, params=params, timeout=60,
                             headers={"User-Agent": "ai4s-portfolio/1.0"})
            r.raise_for_status()
            root = ElementTree.fromstring(r.content)
            for rec in root.findall(".//oai:record", NS):
                out.append((s, rec))
            token_node = root.find(".//oai:resumptionToken", NS)
            token = token_node.text.strip() if token_node is not None and token_node.text else None
            pages += 1
            print(f"  set={s} page={pages} 累计 {len(out)} 条", file=sys.stderr)
            if not token:
                break
            time.sleep(3)  # OAI 也请放慢
    return out


def main():
    ap = argparse.ArgumentParser(description="arXiv OAI-PMH 收割")
    ap.add_argument("--from", dest="date_from", default="2026-01-01")
    ap.add_argument("--until", dest="date_until",
                    default=datetime.date.today().isoformat())
    ap.add_argument("--sets", nargs="+", default=["econ", "q-fin"])
    ap.add_argument("--max-pages", type=int, default=20, help="每个集合最多翻几页（每页约 100 条）")
    ap.add_argument("--keywords", nargs="+", default=["macroprudential", "macro-prudential"])
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    args = ap.parse_args()

    print(f"拉取 OAI 记录：sets={args.sets} {args.date_from}→{args.date_until}")
    records = harvest(args.sets, args.date_from, args.date_until, args.max_pages)

    rows = []
    for s, rec in records:
        meta = rec.find("oai:metadata/arxiv:arXiv", NS)
        if meta is None:
            continue
        title = " ".join(text(meta, "arxiv:title").split())
        abstract = " ".join(text(meta, "arxiv:abstract").split())
        blob = (title + " " + abstract).lower()
        if not any(k.lower() in blob for k in args.keywords):
            continue
        aid = text(meta, "arxiv:id")
        authors = "; ".join(
            " ".join(filter(None, [text(a, "arxiv:forenames"), text(a, "arxiv:keyname")]))
            for a in meta.findall("arxiv:authors/arxiv:author", NS)
        )
        cats = text(meta, "arxiv:categories")
        rows.append({
            "query": "OAI:" + s,
            "source": "arxiv",
            "retrieved_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
            "title": title,
            "authors": authors,
            "year": (text(meta, "arxiv:created")[:4] or ""),
            "venue": "arXiv",
            "cited_by": "",
            "doi": "",
            "arxiv_id": aid,
            "url": f"https://arxiv.org/abs/{aid}" if aid else "",
            "abstract": abstract,
            "snippet": cats,
        })

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    fields = ["query", "source", "retrieved_at", "title", "authors", "year", "venue",
              "cited_by", "doi", "arxiv_id", "url", "abstract", "snippet"]
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"\n共扫描 {len(records)} 条 OAI 记录，关键词命中 {len(rows)} 条 → {out}")
    for r in rows[:8]:
        print(f"  [{r['year']}] {r['title'][:80]}")


if __name__ == "__main__":
    main()
