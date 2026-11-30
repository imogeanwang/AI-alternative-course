#!/usr/bin/env python3
"""my-paper-search 统一入口。

按 --sources 依次调用各源客户端，输出带留痕列的 CSV。
没配置 key 的源会跳过并提示（降级），不中断其余源。

用法：
    python deliverables/w02/skill/my-paper-search/scripts/search_all.py \
        --query-file deliverables/w02/data/queries/arxiv.txt --sources arxiv --max-results 50
"""

import argparse
import csv
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W02 = HERE.parents[2]              # deliverables/w02
CLIENTS = W02 / "scripts"          # 各源客户端所在目录
DATA = W02 / "data"
SOURCES = {
    "arxiv": ("arxiv_search.py", "arxiv_results.csv", "无需 key"),
    "scholar": ("scholar_search.py", "scholar_results.csv", "需要 Serp_API_KEY"),
    "wos": ("wos_search.py", "wos_results.csv", "需要 WOS_API_KEY"),
}


def run_source(name, query, max_results, out_dir):
    """调用单个源客户端，返回 (是否成功, 输出 CSV 路径)。"""
    script, default_csv, note = SOURCES[name]
    client = CLIENTS / script
    if not client.exists():
        print(f"[{name}] 客户端还没写好（{note}），跳过")
        return False, None
    out = out_dir / default_csv
    args = [sys.executable, str(client), "--query-file", query,
            "--max-results", str(max_results), "--out", str(out)]
    print(f"[{name}] 运行中……")
    proc = subprocess.run(args, capture_output=True, text=True, encoding="utf-8")
    if proc.stdout:
        print(proc.stdout.rstrip())
    if proc.returncode != 0:
        print(f"[{name}] 失败（{note}）：{(proc.stderr or '').strip()[:200]}")
        return False, None
    return True, out


def merge(csv_paths, out_path):
    """把多个源的 CSV 按 DOi / arXiv ID / 题名去重合并。"""
    seen, rows, header = set(), [], None
    for path in csv_paths:
        with open(path, encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            header = reader.fieldnames
            for row in reader:
                doi = (row.get("doi") or "").strip().lower()
                aid = (row.get("arxiv_id") or "").strip().lower()
                title = " ".join((row.get("title") or "").lower().split())
                key = ("doi", doi) if doi else ("arxiv", aid) if aid else ("title", title)
                if key in seen:
                    continue
                seen.add(key)
                rows.append(row)
    if not rows:
        return 0
    with open(out_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=header)
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


def main():
    ap = argparse.ArgumentParser(description="多源文献检索统一入口")
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--query", help="检索式")
    group.add_argument("--query-file", help="检索式文件（推荐）")
    ap.add_argument("--sources", default="arxiv", help="逗号分隔：arxiv,scholar,wos")
    ap.add_argument("--max-results", type=int, default=50)
    ap.add_argument("--out-dir", default=str(DATA))
    args = ap.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    requested = [s.strip().lower() for s in args.sources.split(",") if s.strip()]
    unknown = [s for s in requested if s not in SOURCES]
    if unknown:
        raise SystemExit(f"未知数据源：{unknown}，可选：{list(SOURCES)}")

    # 统一用文件传检索式：子进程命令行在不同 shell 下都会吃掉引号
    if args.query:
        query = out_dir / "query.txt"
        query.write_text(args.query.strip(), encoding="utf-8")
    else:
        query = Path(args.query_file)

    done = []
    for name in requested:
        ok, out = run_source(name, str(query), args.max_results, out_dir)
        if ok:
            done.append(out)

    if not done:
        print("没有任何数据源成功，检查检索式或 key 配置。")
        return

    if len(done) == 1:
        print(f"完成，结果：{done[0]}")
        return
    merged = out_dir / "merged_results.csv"
    n = merge(done, merged)
    print(f"合并去重后 {n} 条 → {merged}")


if __name__ == "__main__":
    main()
