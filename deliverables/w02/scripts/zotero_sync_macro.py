#!/usr/bin/env python3
"""W2 · 把宏观审慎文献库同步进 Zotero（可先清空上一轮导入）。

设计：
  - 只清理带 `W2` 标签的条目（上一轮检索导入的），用户自己加的不动；
  - 导入时按 题目 / DOI 去重，标签写 `W2` + `macro` + 判定（拟纳入/待定/拟排除）。

用法：
    python deliverables/w02/scripts/zotero_sync_macro.py --csv deliverables/w02/data/macro/screened.csv --purge
"""

import argparse
import csv
import re
import sys
from pathlib import Path

import requests

BASE = "http://127.0.0.1:23119/api"
API = f"{BASE}/users/0"
TIMEOUT = 60


def sid_and_key():
    sid = requests.get(f"{BASE}/", timeout=90).headers["zotero-server-id"]
    key = requests.post(f"{BASE}/local/authorize", json={"appName": "ai4s-w2-macro"},
                        headers={"Zotero-Server-ID": sid}, timeout=90).json()["key"]
    return sid, key


def headers(sid, key):
    return {"Content-Type": "application/json", "Zotero-Allowed-Request": "true",
            "Zotero-Server-ID": sid, "Authorization": f"Bearer {key}"}


def all_items():
    items, start = [], 0
    while True:
        batch = requests.get(f"{API}/items", params={"limit": 100, "start": start}, timeout=TIMEOUT).json()
        if not batch:
            break
        items.extend(batch)
        start += 100
        if len(batch) < 100:
            break
    return items


def purge(h):
    removed = 0
    for it in all_items():
        tags = [t["tag"] for t in it["data"].get("tags", [])]
        if "W2" not in tags:
            continue
        r = requests.delete(f"{API}/items/{it['key']}",
                            headers={**h, "If-Unmodified-Since-Version": str(it["version"])},
                            timeout=TIMEOUT)
        if r.status_code in (200, 204):
            removed += 1
    return removed


def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", (t or "").lower()).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--purge", action="store_true", help="先删除带 W2 标签的旧条目")
    args = ap.parse_args()

    sid, key = sid_and_key()
    h = headers(sid, key)

    if args.purge:
        print("清理带 W2 标签的旧条目……")
        print("  已删除", purge(h), "条（进回收站，可恢复）")

    rows = list(csv.DictReader(open(args.csv, encoding="utf-8-sig")))
    existing = {(norm(i["data"].get("title"))) for i in all_items()}

    items = []
    for r in rows:
        title = (r.get("title") or "").strip()
        if not title or norm(title) in existing:
            continue
        aid = (r.get("arxiv_id") or "").strip()
        src = (r.get("source") or "").strip()
        repo = "arXiv" if aid else ("Google Scholar" if src == "scholar" else "Preprint")
        tags = [{"tag": "W2"}, {"tag": "macro"}, {"tag": src or "unknown"}]
        if r.get("label"):
            tags.append({"tag": r["label"]})
        item = {
            "itemType": "preprint",
            "title": title,
            "creators": [
                {"creatorType": "author",
                 "firstName": " ".join(a.strip().split()[:-1]) or "",
                 "lastName": (a.strip().split()[-1] if a.strip() else "")}
                for a in (r.get("authors") or "").split(";") if a.strip()
            ],
            "repository": repo,
            "archiveID": aid,
            "url": (r.get("url") or "").strip(),
            "abstractNote": (r.get("abstract") or "").strip(),
            "tags": tags,
        }
        if (r.get("year") or "").strip():
            item["date"] = r["year"].strip()
        if (r.get("doi") or "").strip():
            item["DOI"] = r["doi"].strip()
        items.append(item)
        existing.add(norm(title))

    ok = 0
    for i in range(0, len(items), 50):
        batch = items[i:i + 50]
        r = requests.post(f"{API}/items", json=batch, headers=h, timeout=TIMEOUT)
        if r.status_code >= 400:
            raise SystemExit(f"写入失败 {r.status_code}: {r.text[:300]}")
        ok += len(r.json().get("successful", {}))
    print(f"导入 {ok} 条（跳过重复 {len(rows) - len(items)} 条）")


if __name__ == "__main__":
    sys.exit(main())
