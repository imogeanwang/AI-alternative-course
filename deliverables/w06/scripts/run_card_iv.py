#!/usr/bin/env python3
"""W6 · 锚点验证与审计链：通过 MCP 跑 Card (1995) 2SLS 全程。

产出：deliverables/w06/data/mcp_transcript.md（对话记录，含每步的请求与返回摘要）
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
W06 = HERE.parents[1]
sys.path.insert(0, str(HERE.parent))
from mcp_client import MCPClient, _payload  # noqa: E402

OUT = W06 / "data" / "mcp_transcript.md"
lines = []


def log(title, payload, note=""):
    lines.append(f"\n## {title}\n")
    if note:
        lines.append(f"> {note}\n")
    text = json.dumps(payload, ensure_ascii=False, indent=2) if not isinstance(payload, str) else payload
    lines.append("```json\n" + text[:6000] + "\n```\n")


def main():
    cli = MCPClient()
    lines.append("# W6 · MCP 对话记录（Card 1995 锚点验证 + 审计链）\n")
    lines.append(f"客户端：项目内 stdio MCP 客户端（`scripts/mcp_client.py`）\n")
    lines.append(f"服务器：{cli.server_info.get('name')} {cli.server_info.get('version')}，"
                 f"{len(cli.list_tools())} 个工具\n")

    # ---- 1. load_data ----
    r1 = _payload(cli.call("load_data", {"dataset": "card_1995"}))
    log("① load_data(dataset=\"card_1995\")", r1,
        "取 data_id 句柄；返回 shape / dtypes / missing / head")
    data_id = None
    for k in ("data_id", "id", "handle"):
        if isinstance(r1, dict) and k in r1:
            data_id = r1[k]
            break
    if not data_id and isinstance(r1, dict):
        # 可能嵌在 data 里
        inner = r1.get("data") or {}
        data_id = inner.get("data_id") if isinstance(inner, dict) else None
    print("data_id =", data_id)

    # ---- 2. describe_data ----
    r2 = _payload(cli.call("describe_data", {"data_id": data_id}))
    log("② describe_data(data_id)", r2, "先看数据再看模型：行列、类型、缺失、极值")

    # ---- 3. 分组：nearc4 两组的 educ 均值 ----
    r3 = _payload(cli.call("describe_data", {
        "data_id": data_id, "data_columns": ["educ", "lwage", "exper", "black"],
        "data_sample_n": 5}))
    log("③ describe_data(选定列 + 前 5 行)", r3, "只看与 IV 设计相关的列")

    # ---- 4. ivreg 2SLS ----
    r4 = _payload(cli.call("ivreg", {
        "data_id": data_id,
        "formula": "lwage ~ exper + expersq + black + south + smsa + (educ ~ nearc4)",
        "as_handle": True,
    }))
    log("④ ivreg（2SLS，nearc4 作 educ 的工具）", r4,
        "关注 estimate / se / ci / first-stage F / 基准值 0.1323")

    result_id = None
    if isinstance(r4, dict):
        for k in ("result_id", "id", "handle"):
            if k in r4:
                result_id = r4[k]
                break
        if not result_id and isinstance(r4.get("result"), dict):
            result_id = r4["result"].get("result_id")
    print("result_id =", result_id)

    # ---- 5. audit_result ----
    if result_id:
        r5 = _payload(cli.call("audit_result", {"result_id": result_id}))
        log("⑤ audit_result(result_id)", r5,
            "四态：passed / failed / missing / not_applicable；后者带 reason 且不进分母")

        # ---- 6. Anderson-Rubin ----
        r6 = _payload(cli.call("audit_result", {
            "result_id": result_id, "run": ["anderson_rubin"]}))
        log("⑥ audit_result(补跑 Anderson-Rubin)", r6, "弱工具稳健推断")

    # ---- 7. 稳健性：换 nearc2 作工具 ----
    r7 = _payload(cli.call("ivreg", {
        "data_id": data_id,
        "formula": "lwage ~ exper + expersq + black + south + smsa + (educ ~ nearc2)",
        "as_handle": True,
    }))
    log("⑦ ivreg（改用 nearc2 作工具，稳健性）", r7, "与基准值对照，检验工具选择敏感性")

    cli.close()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"\n记录已写入 {OUT}（{len(lines)} 段）")


if __name__ == "__main__":
    main()
