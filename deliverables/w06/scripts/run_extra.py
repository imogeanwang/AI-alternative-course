#!/usr/bin/env python3
"""W6 · 第 5 节（换自己的数据）示例：detect_design + from_stata。

个人 iMaPP 事件表暂无文件，用 StatsPAI 内置面板数据 mpdta 演示流程。
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
W06 = HERE.parents[1]
sys.path.insert(0, str(HERE.parent))
from mcp_client import MCPClient, _payload  # noqa: E402

OUT = W06 / "data" / "mcp_transcript_extra.md"
lines = ["# W6 · 换自己的数据（示例数据演示）", "",
         "个人 iMaPP 事件表暂无本地文件，这里用内置面板数据 `mpdta` 演示 `load_data` → "
         "`detect_design` → `from_stata` 的流程。", ""]


def log(title, payload):
    lines.append(f"\n## {title}\n")
    lines.append("```json\n" + json.dumps(payload, ensure_ascii=False, indent=2)[:4000] + "\n```\n")


def main():
    cli = MCPClient()
    r1 = _payload(cli.call("load_data", {"dataset": "mpdta"}))
    log("① load_data(mpdta)", r1)
    data_id = r1.get("data_id")
    print("data_id", data_id)

    r2 = _payload(cli.call("detect_design", {"data_id": data_id}))
    log("② detect_design(mpdta)", r2)

    r3 = _payload(cli.call("from_stata", {
        "command": "reghdfe lemp first_treat, absorb(countyreal year) cluster(countyreal)"}))
    log("③ from_stata(\"reghdfe ...\")", r3)

    cli.close()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print("written", OUT)


if __name__ == "__main__":
    main()
