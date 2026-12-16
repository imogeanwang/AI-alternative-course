#!/usr/bin/env python3
"""W6 · 路径 A（Python 脚本）：fit + regtable 同一脚本内导出。
MCP 的 result_id 不能直接进 sp.regtable，所以导出走 Python 路径。
"""

from pathlib import Path

import statspai as sp

W06 = Path(__file__).resolve().parents[1]
DATA = W06 / "data"
DATA.mkdir(exist_ok=True)

df = sp.load_dataset("card_1995")
m = sp.ivreg("lwage ~ exper + expersq + black + south + smsa + (educ ~ nearc4)", data=df)
t = sp.regtable(m)

preview = t.to_markdown() if hasattr(t, "to_markdown") else str(t)
(DATA / "regtable_preview.md").write_text(preview, encoding="utf-8")
print(preview[:1200])

# 导出三种格式
for ext, fn in (("docx", t.to_word), ("xlsx", t.to_excel)):
    out = DATA / f"regtable_card1995.{ext}"
    try:
        fn(str(out))
        print("saved", out.name, out.stat().st_size, "bytes")
    except Exception as e:
        print("ERR", ext, repr(e)[:200])
try:
    (DATA / "regtable_card1995.tex").write_text(t.to_latex(), encoding="utf-8")
    print("saved regtable_card1995.tex")
except Exception as e:
    print("ERR tex", repr(e)[:200])
