#!/usr/bin/env python3
"""W2 · 把 screened.csv 渲染成网页版文献库（library.html）。

版式：每篇文献一张卡片，标题独占一行，作者 / 年份 / 判定放在下面；
桌面端两篇一行，窄屏自动变一列。可按判定筛选、展开摘要、点标题跳原文。

数据更新后重跑本脚本即可：
    python deliverables/w02/scripts/render_library.py \
        --csv deliverables/w02/data/screened.csv \
        --out deliverables/w02/library.html
"""

import argparse
import csv
import datetime
from pathlib import Path

DEFAULT_OUT = Path(__file__).resolve().parent.parent / "library.html"
BADGE = {"拟纳入": "done", "待定": "wip", "拟排除": "todo"}


def esc(text):
    return (str(text or "")
            .replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def short_authors(raw, limit=3):
    names = [n.strip() for n in (raw or "").split(";") if n.strip()]
    if not names:
        return ""
    if len(names) <= limit:
        return "、".join(names)
    return "、".join(names[:limit]) + " 等"


def card_html(i, r):
    label = r.get("label", "待定")
    badge = BADGE.get(label, "todo")
    title = esc(r.get("title", ""))
    url = r.get("url", "")
    link = f'<a href="{esc(url)}" target="_blank" rel="noopener">{title}</a>' if url else title
    abstract = esc(r.get("abstract", ""))
    details = f'<details class="lib-abs"><summary>摘要</summary><p>{abstract}</p></details>' if abstract else ""
    return f"""            <article class="lib-card" data-label="{esc(label)}">
                <div class="lib-card-top">
                    <span class="lib-no">{i:02d}</span>
                    <span class="badge {badge}">{esc(label)}</span>
                </div>
                <h3 class="lib-card-title">{link}</h3>
                <p class="lib-card-meta">{esc(short_authors(r.get('authors', '')))} · {esc(r.get('year', ''))} · {esc(r.get('sources') or r.get('source', ''))}</p>
                <p class="lib-card-reason">{esc(r.get('reason', ''))}</p>
                {details}
            </article>"""


def main():
    ap = argparse.ArgumentParser(description="渲染文献库页面")
    ap.add_argument("--csv", required=True)
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    args = ap.parse_args()

    with open(args.csv, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    counts = {k: sum(1 for r in rows if r.get("label") == k) for k in ("拟纳入", "待定", "拟排除")}
    sources = sorted({s for r in rows for s in (r.get("sources") or r.get("source") or "").split("、") if s})
    retrieved = rows[0].get("retrieved_at", "") if rows else ""
    today = datetime.date.today().isoformat()

    body = "\n".join(card_html(i, r) for i, r in enumerate(rows, 1))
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
        .lib-bar {{ display: flex; flex-wrap: wrap; gap: 8px; margin: 18px 0 26px; }}
        .lib-bar button {{
            font: inherit; font-size: 0.86em; padding: 7px 16px; cursor: pointer;
            background: var(--bg-soft); color: var(--text-secondary);
            border: 1px solid var(--border); border-radius: 999px;
        }}
        .lib-bar button:hover {{ border-color: var(--text-muted); }}
        .lib-bar button.on {{ background: var(--text); color: var(--bg); border-color: var(--text); }}

        .lib-grid {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px; }}
        @media (max-width: 860px) {{ .lib-grid {{ grid-template-columns: 1fr; }} }}

        .lib-card {{
            display: flex; flex-direction: column; gap: 10px;
            padding: 20px 22px; border: 1px solid var(--border); background: var(--bg);
            transition: border-color .15s;
        }}
        .lib-card:hover {{ border-color: var(--text-muted); }}
        .lib-card-top {{ display: flex; align-items: center; justify-content: space-between; gap: 12px; }}
        .lib-no {{ font-size: 0.76em; color: var(--text-muted); font-variant-numeric: tabular-nums; letter-spacing: .08em; }}
        .lib-card-title {{ font-family: var(--serif); font-size: 1.02em; line-height: 1.65; margin: 0; font-weight: 600; }}
        .lib-card-title a {{ text-decoration: none; }}
        .lib-card-title a:hover {{ text-decoration: underline; }}
        .lib-card-meta {{ margin: 0; font-size: 0.82em; color: var(--text-muted); line-height: 1.6; }}
        .lib-card-reason {{ margin: 0; font-size: 0.88em; line-height: 1.7; color: var(--text-secondary); }}
        .lib-abs summary {{ cursor: pointer; font-size: 0.8em; color: var(--text-muted); }}
        .lib-abs p {{ margin: 8px 0 0; font-size: 0.86em; line-height: 1.8; color: var(--text-secondary); }}
        .lib-count {{ display: flex; flex-wrap: wrap; gap: 22px; margin: 6px 0 0; font-size: 0.9em; color: var(--text-secondary); }}
        .lib-count b {{ color: var(--text); font-size: 1.2em; margin-right: 2px; }}
    </style>
</head>
<body data-page="doc" data-root="../../">
    <main id="app">
        <header class="page-head bleed">
            <div class="eyebrow">W2 · 文献库</div>
            <h1 class="page-title">原始文献库</h1>
            <p class="page-subtitle">来源 {esc("、".join(sources))} · 检索时间 {esc(retrieved)} · 共 {len(rows)} 条</p>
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

            <div class="lib-grid">
{body}
            </div>

            <blockquote>判定由 AI 按事先写好的纳入排除标准逐条给出，最终由本人抽查定稿；改判改 <code>screening_labels.json</code> 后重跑脚本。原始数据见页面底部的 CSV。</blockquote>

            <p style="font-size:.85em;color:var(--text-muted)">页面由 <code>render_library.py</code> 从 <code>screened.csv</code> 生成 · 最后更新 {today}</p>
        </article>
    </main>
    <script src="../../content.js"></script>
    <script src="../../site.js"></script>
    <script>
    (function () {{
        const cards = Array.from(document.querySelectorAll('.lib-card'));
        const buttons = Array.from(document.querySelectorAll('.lib-bar button'));
        buttons.forEach(function (btn) {{
            btn.addEventListener('click', function () {{
                buttons.forEach(function (b) {{ b.classList.remove('on'); }});
                btn.classList.add('on');
                const f = btn.dataset.filter;
                cards.forEach(function (c) {{
                    c.style.display = (f === 'all' || c.dataset.label === f) ? '' : 'none';
                }});
            }});
        }});
    }})();
    </script>
</body>
</html>
"""
    out.write_text(html, encoding="utf-8")
    print(f"已生成 {out}（{len(rows)} 条，卡片式两列）")


if __name__ == "__main__":
    main()
