#!/usr/bin/env python3
"""W3 · 给「拟纳入」文献补摘要（OpenAlex，无需 key）。

为什么需要：W2 的四个源里，只有 arXiv 与 NBER 返回摘要；Google Scholar 只给片段，
WoS Starter 完全不返回摘要。综述不能凭标题写观点，所以先用 OpenAlex 按 DOI / 题名
补摘要，补不到的标「摘要不可得」，写作时只引用标题能支撑的部分。

用法：
    python deliverables/w03/scripts/fetch_abstracts.py
输出：deliverables/w03/data/abstracts.json
"""

import json
import re
import time
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
W03 = HERE.parent
CSV = W03.parent / "w02" / "data" / "screened.csv"  # 可用 --csv 覆盖
OUT = W03 / "data" / "abstracts.json"
API = "https://api.openalex.org/works"
MAILTO = "ai4s-course@example.com"  # 进 OpenAlex 的 polite pool


def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", (t or "").lower()).strip()


def reconstruct(inv):
    if not inv:
        return ""
    pairs = [(pos, word) for word, positions in inv.items() for pos in positions]
    return " ".join(w for _, w in sorted(pairs))


def get(url, params=None):
    r = requests.get(url, params={**(params or {}), "mailto": MAILTO}, timeout=30)
    if r.status_code != 200:
        return None
    return r.json()


def by_doi(doi):
    return get(f"{API}/https://doi.org/{doi}")


def by_title(title):
    data = get(API, {"search": title, "per-page": 5})
    if not data:
        return None
    target = norm(title)
    for w in data.get("results", []):
        cand = norm(w.get("title"))
        if cand and (cand == target or target in cand or cand in target):
            return w
    return None


S2 = "https://api.semanticscholar.org/graph/v1/paper"


def s2_abstract(title, doi):
    """Semantic Scholar 兜底：很多 Elsevier 论文只有这里有摘要。"""
    for url in ([f"{S2}/DOI:{doi}"] if doi else []) + [f"{S2}/search"]:
        params = {"fields": "title,abstract"}
        if url.endswith("search"):
            params.update({"query": title, "limit": 3})
        try:
            r = requests.get(url, params=params, timeout=30)
        except requests.RequestException:
            continue
        if r.status_code != 200:
            continue
        data = r.json()
        cands = data.get("data") if url.endswith("search") else [data]
        target = norm(title)
        for c in cands or []:
            if not c or not c.get("abstract"):
                continue
            cand = norm(c.get("title"))
            if cand and (cand == target or target in cand or cand in target):
                return c["abstract"]
        time.sleep(1.0)
    return ""


def main():
    import argparse
    import csv

    ap = argparse.ArgumentParser(description="给「拟纳入」文献补摘要")
    ap.add_argument("--csv", default=str(CSV))
    ap.add_argument("--out", default=str(OUT))
    args = ap.parse_args()

    rows = [r for r in csv.DictReader(open(args.csv, encoding="utf-8-sig"))
            if r.get("label") == "拟纳入"]
    out = {}
    for i, r in enumerate(rows, 1):
        title = (r.get("title") or "").strip()
        abstract = (r.get("abstract") or "").strip()
        doi = (r.get("doi") or "").strip()
        work = None
        if not abstract:
            if doi:
                work = by_doi(doi)
                time.sleep(0.3)
            if work is None:
                work = by_title(title)
                time.sleep(0.3)
            if work:
                abstract = reconstruct((work.get("abstract_inverted_index") or {}))
            if not abstract:
                abstract = s2_abstract(title, doi) or ""
                if abstract:
                    print("    ↳ 摘要来自 Semantic Scholar")

        out[r["key"]] = {
            "title": title,
            "year": r.get("year", ""),
            "sources": r.get("sources", ""),
            "doi": doi or (work or {}).get("doi", ""),
            "abstract": abstract,
            "abstract_from": "source" if (r.get("abstract") or "").strip() else ("openalex" if abstract else ""),
            "cited_by": (work or {}).get("cited_by_count", ""),
        }
        mark = "✓" if abstract else "✗"
        print(f"[{i}/{len(rows)}] {mark} {title[:70]}")

    Path(args.out).write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    have = sum(1 for v in out.values() if v["abstract"])
    print(f"\n{have}/{len(out)} 条有摘要 → {args.out}")


if __name__ == "__main__":
    main()
