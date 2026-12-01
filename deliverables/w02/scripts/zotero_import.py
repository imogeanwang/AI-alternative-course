#!/usr/bin/env python3
"""W2 · 把检索结果 CSV 导入 Zotero。

依赖 Zotero 桌面版正在运行，且已开启本地 API：
    Zotero → 设置 → 高级 → 允许其他应用程序与本机 Zotero 通信
本地 API 地址：http://127.0.0.1:23119/api/users/0/

用法（在仓库根目录运行）：
    python deliverables/w02/scripts/zotero_import.py --csv deliverables/w02/data/arxiv_results.csv
    python deliverables/w02/scripts/zotero_import.py --csv ... --limit 1 --dry-run

说明：
  - 重复检测用 DOI / arXiv ID，已存在的条目会跳过；
  - 导入的条目统一打上 W2 与来源标签，方便在 Zotero 里按周筛选。
"""

import argparse
import csv
import json
import re
import sys

import requests

API_BASE = "http://127.0.0.1:23119/api"
API = f"{API_BASE}/users/0"
TIMEOUT = 30


def split_authors(raw):
    """'Ada Lovelace; Alan Turing' -> Zotero creators 数组。"""
    creators = []
    for name in (raw or "").split(";"):
        name = name.strip()
        if not name:
            continue
        parts = name.split()
        if len(parts) == 1:
            creators.append({"creatorType": "author", "lastName": parts[0]})
        else:
            creators.append({
                "creatorType": "author",
                "firstName": " ".join(parts[:-1]),
                "lastName": parts[-1],
            })
    return creators


def build_item(row):
    """把 CSV 的一行转成 Zotero preprint 条目。"""
    aid = (row.get("arxiv_id") or "").strip()
    src = (row.get("source") or "").strip()
    repository = "arXiv" if aid else ("Google Scholar" if src == "scholar" else "Preprint")
    item = {
        "itemType": "preprint",
        "title": row.get("title", "").strip(),
        "creators": split_authors(row.get("authors", "")),
        "repository": repository,
        "archiveID": aid,
        "url": row.get("url", "").strip(),
        "abstractNote": row.get("abstract", "").strip(),
        "tags": [{"tag": "W2"}, {"tag": row.get("source", "arxiv")}],
    }
    year = (row.get("year") or "").strip()
    if year.isdigit():
        item["date"] = year
    doi = (row.get("doi") or "").strip()
    if doi:
        item["DOI"] = doi
    return item


def norm_title(title):
    return re.sub(r"[^a-z0-9]+", " ", (title or "").lower()).strip()


def existing_keys():
    """取库里已有条目的 DOI、archiveID 与规范化题名，用于去重。"""
    keys = set()
    try:
        start = 0
        while True:
            resp = requests.get(f"{API}/items", params={"limit": 100, "start": start}, timeout=TIMEOUT)
            resp.raise_for_status()
            batch = resp.json()
            if not batch:
                break
            for it in batch:
                data = it.get("data", {})
                if data.get("DOI"):
                    keys.add(("doi", data["DOI"].lower()))
                if data.get("archiveID"):
                    keys.add(("arxiv", data["archiveID"].lower()))
                if data.get("title"):
                    keys.add(("title", norm_title(data["title"])))
            start += 100
            if len(batch) < 100:
                break
    except requests.RequestException as exc:
        raise SystemExit(f"读不到 Zotero 库（{exc}）。确认 Zotero 已打开且本地 API 已启用。")
    return keys


def server_id():
    """Zotero 10 的本地 API 写入时必须带 Zotero-Server-ID，从响应头里取。"""
    try:
        resp = requests.get(f"{API_BASE}/", timeout=TIMEOUT)
        sid = resp.headers.get("zotero-server-id")
    except requests.RequestException as exc:
        raise SystemExit(f"连不上 Zotero 本地 API（{exc}）。确认 Zotero 已打开。")
    if not sid:
        raise SystemExit("Zotero 没有返回 server ID，确认本地 API 已启用。")
    return sid


def authorize(sid):
    """Zotero 10 写入前要先申请一个临时 API key。"""
    resp = requests.post(
        f"{API_BASE}/local/authorize",
        json={"appName": "ai4s-portfolio-w2"},
        headers={"Zotero-Server-ID": sid, "Content-Type": "application/json"},
        timeout=TIMEOUT,
    )
    if resp.status_code != 200:
        raise SystemExit(f"申请 Zotero 写入权限失败 {resp.status_code}：{resp.text[:200]}")
    return resp.json()["key"]


def main():
    ap = argparse.ArgumentParser(description="检索结果导入 Zotero")
    ap.add_argument("--csv", required=True, help="带 title/authors/year/doi/arxiv_id 等列的 CSV")
    ap.add_argument("--limit", type=int, default=0, help="只导入前 N 条，0 表示全部")
    ap.add_argument("--dry-run", action="store_true", help="只打印不写入")
    args = ap.parse_args()

    with open(args.csv, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if args.limit:
        rows = rows[: args.limit]
    print(f"待处理 {len(rows)} 条")

    keys = existing_keys()
    items, skipped = [], 0
    for row in rows:
        doi = (row.get("doi") or "").strip().lower()
        aid = (row.get("arxiv_id") or "").strip().lower()
        title = norm_title(row.get("title"))
        if ((doi and ("doi", doi) in keys) or (aid and ("arxiv", aid) in keys)
                or (title and ("title", title) in keys)):
            skipped += 1
            continue
        items.append(build_item(row))

    print(f"去重跳过 {skipped} 条，准备写入 {len(items)} 条")
    if args.dry_run:
        print(json.dumps(items[:1], ensure_ascii=False, indent=2))
        return

    ok = failed = 0
    sid = server_id()
    key = authorize(sid)
    headers = {
        "Content-Type": "application/json",
        "Zotero-Allowed-Request": "true",
        "Zotero-Server-ID": sid,
        "Authorization": f"Bearer {key}",
    }
    # 每批最多 50 条，避免单次请求过大
    for start in range(0, len(items), 50):
        batch = items[start:start + 50]
        resp = requests.post(f"{API}/items", json=batch, headers=headers, timeout=TIMEOUT)
        if resp.status_code >= 400:
            raise SystemExit(f"写入失败 {resp.status_code}：{resp.text[:300]}")
        result = resp.json()
        ok += len(result.get("successful", {}))
        failed += len(result.get("failed", {}))
        if result.get("failed"):
            print(f"  本批失败 {len(result['failed'])} 条：{list(result['failed'].values())[:1]}")

    print(f"完成：成功 {ok} 条，失败 {failed} 条")


if __name__ == "__main__":
    main()
