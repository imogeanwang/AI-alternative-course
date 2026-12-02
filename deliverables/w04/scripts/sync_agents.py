#!/usr/bin/env python3
"""W4 · 把 .opencode/agents/ 下的角色文件同步到 deliverables/w04/agents/。

为什么同步：课程要求文件放在 `.opencode/agents/`（opencode 的发现路径），
但以点开头的目录不会被 GitHub Pages 发布，网站上就看不到。
这里生成一份只读副本供网站展示，`/README.md` 里注明哪份是源。

用法：python deliverables/w04/scripts/sync_agents.py
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
W04 = HERE.parent
ROOT = W04.parents[1]
SRC = ROOT / ".opencode" / "agents"
DST = W04 / "agents"


def main():
    count = 0
    for system in ("gap-analysis", "review-gen"):
        s = SRC / system
        if not s.is_dir():
            continue
        d = DST / system
        d.mkdir(parents=True, exist_ok=True)
        for f in sorted(s.glob("*.md")):
            shutil.copy2(f, d / f.name)
            count += 1
    print(f"已同步 {count} 个角色文件 → {DST}")


if __name__ == "__main__":
    main()
