#!/usr/bin/env python3
"""W2 · 把 screened.csv 渲染成网页版文献库（library.html）。

好处：读者不用下载 CSV，直接在网页上按判定筛选、展开摘要、点标题跳原文。
数据更新后重跑本脚本即可。

用法：
    python deliverables/w02/scripts/render_library.py \
        --csv deliverables/w02/data/screened.csv \
        --out deliverables/w02/library.html
"""

import argparse
import csv
import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]          # 网站根目录
DEFAULT_OUT = Path(__file__).resolve().parent.parent / "library.html"
BADGE = {"拟纳入": "done", "待定": "wip", "拟排除": "todo"}


def esc(text):
    return (str(text or "")
            .replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def short_authors(raw, limit=2):
    names = [n.strip() for n in (raw or "").split(";") if n.strip()]
    if not names:
        return ""
    if len(names) <= limit:
        return "、".join(names)
    return "、".join(names[:limit]) + " 等"


def row_html(i, r):
    label = r.get("label", "待定")
    badge = BADGE.get(label, "todo")
    title = esc(r.get("title", ""))
    url = r.get("url", "")
    link = f'<a href="{esc(url)}" target="_blank" rel="noopener">{title}</a>' if url else title
    abstract = esc(r.get("abstract", ""))
    details = f'<details class="lib-abs"><summary>摘要</summary><p>{abstract}</p></details>' if abstract else ""
    return f"""                <tr data-label="{esc(label)}">
                    <td class="lib-no">{i}</td>
                    <td class="lib-year">{esc(r.get('year', ''))}</td>
                    <td class="lib-title">{link}{details}</td>
                    <td class="lib-authors">{esc(short_authors(r.get('authors', '')))}</td>
                    <td class="lib-label"><span class="badge {badge}">{esc(label)}</span></td>
                    <td class="lib-reason">{esc(r.get('reason', ''))}</td>
                </tr>"""


def main():
    ap = argparse.ArgumentParser(description="渲染文献库页面")
    ap.add_argument("--csv", required=True)
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    args = ap.parse_args()

    with open(args.csv, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    counts = {k: sum(1 for r in rows if r.get("label") == k) for k in ("拟纳入", "待定", "拟排除")}
    source = rows[0].get("source", "") if rows else ""
    retrieved = rows[0].get("retrieved_at", "") if rows else ""
    today = datetime.date.today().isoformat()

    body = "\n".join(row_html(i, r) for i, r in enumerate(rows, 1))
    out = Path(args.out)
    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>原始文献库 — 人工智能大模型应用课程作业</title>
    <link rel="icon" type="image/png" sizes="32x32" href="../../favicon-32.png?v=2">
    <link rel="icon" type="image/svg+xml" href="../../favicon.svg?v=2">
    <link rel="apple-touch-icon" href="../../apple-touch-icon.png?v=2">
    <link rel="stylesheet" href="../../style.css">
    <style>
        .lib-bar {{ display: flex; flex-wrap: wrap; gap: 8px; margin: 18px 0 22px; }}
        .lib-bar button {{
            font: inherit; font-size: 0.86em; padding: 6px 14px; cursor: pointer;
            background: var(--bg-soft); color: var(--text-secondary);
            border: 1px solid var(--border); border-radius: 999px;
        }}
        .lib-bar button.on {{ background: var(--text); color: var(--bg); border-color: var(--text); }}
        .lib-table {{ width: 100%; border-collapse: collapse; font-size: 0.9em; }}
        .lib-table th {{
            text-align: left; font-size: 0.78em; letter-spacing: 0.08em; text-transform: uppercase;
            color: var(--text-muted); padding: 10px 12px; border-bottom: 2px solid var(--rule);
            white-space: nowrap;
        }}
        .lib-table td {{ padding: 14px 12px; border-bottom: 1px solid var(--border); vertical-align: top; }}
        .lib-table tr:hover td {{ background: var(--bg-soft); }}
        .lib-no {{ color: var(--text-muted); font-variant-numeric: tabular-nums; width: 2.5em; }}
        .lib-year {{ white-space: nowrap; font-variant-numeric: tabular-nums; }}
        .lib-title {{ max-width: 34em; line-height: 1.6; }}
        .lib-title a {{ text-decoration: none; font-weight: 600; }}
        .lib-title a:hover {{ text-decoration: underline; }}
        .lib-authors {{ color: var(--text-secondary); font-size: 0.9em; max-width: 12em; }}
        .lib-label {{ white-space: nowrap; }}
        .lib-reason {{ color: var(--text-secondary); font-size: 0.9em; line-height: 1.65; max-width: 22em; }}
        .lib-abs {{ margin-top: 6px; }}
        .lib-abs summary {{ cursor: pointer; font-size: 0.82em; color: var(--text-muted); }}
        .lib-abs p {{ margin: 8px 0 0; font-size: 0.86em; line-height: 1.75; color: var(--text-secondary); }}
        .lib-count {{ display: flex; flex-wrap: wrap; gap: 18px; margin: 4px 0 0; font-size: 0.9em; color: var(--text-secondary); }}
        .lib-count b {{ color: var(--text); font-size: 1.15em; }}
        @media (max-width: 860px) {{
            .lib-authors, .lib-reason {{ display: none; }}
        }}
    </style>
</head>
<body data-page="doc" data-root="../../">
    <main id="app">
        <header class="page-head bleed">
            <div class="eyebrow">W2 · 文献库</div>
            <h1 class="page-title">原始文献库</h1>
            <p class="page-subtitle">来源 {esc(source)} · 检索时间 {esc(retrieved)} · 共 {len(rows)} 条</p>
        </header>

        <article class="doc doc-wide">
            <a class="back" href="../../journey.html#w2">← 返回项目之旅</a>

            <div class="lib-count">
                <span><b>{len(rows)}</b> 条记录</span>
                <span><b>{counts['拟纳入']}</b> 拟纳入</span>
                <span><b>{counts['待定']}</b> 待定</span>
                <span><b>{counts['拟排除']}</b> 拟排除</span>
            </div>

            <div class="lib-bar">
                <button class="on" data-filter="all">全部</button>
                <button data-filter="拟纳入">拟纳入</button>
                <button data-filter="待定">待定</button>
                <button data-filter="拟排除">拟排除</button>
            </div>

            <div class="table-wrap"><table class="lib-table">
                <thead><tr><th>#</th><th>年份</th><th>标题 / 摘要</th><th>作者</th><th>判定</th><th>理由</th></tr></thead>
                <tbody>
{body}
                </tbody>
            </table></div>

            <blockquote>判定由 AI 按事先写好的纳入排除标准逐条给出，最终由本人抽查定稿；改判改 <code>screening_labels.json</code> 后重跑脚本。原始数据见页面底部的 CSV。</blockquote>

            <p style="font-size:.85em;color:var(--text-muted)">页面由 <code>render_library.py</code> 从 <code>screened.csv</code> 生成 · 最后更新 {today}</p>
        </article>
    </main>
    <script src="../../content.js"></script>
    <script src="../../site.js"></script>
    <script>
    (function () {{
        const rows = Array.from(document.querySelectorAll('.lib-table tbody tr'));
        const buttons = Array.from(document.querySelectorAll('.lib-bar button'));
        buttons.forEach(function (btn) {{
            btn.addEventListener('click', function () {{
                buttons.forEach(function (b) {{ b.classList.remove('on'); }});
                btn.classList.add('on');
                const f = btn.dataset.filter;
                rows.forEach(function (tr) {{
                    tr.style.display = (f === 'all' || tr.dataset.label === f) ? '' : 'none';
                }});
            }});
        }});
    }})();
    </script>
</body>
</html>
"""
    out.write_text(html, encoding="utf-8")
    print(f"已生成 {out}（{len(rows)} 条）")


if __name__ == "__main__":
    main()
