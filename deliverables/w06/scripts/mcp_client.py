#!/usr/bin/env python3
"""W6 · 最小 MCP 客户端（stdio / JSON-RPC 2.0）。

用途：在不安装 opencode 的条件下，真实走一遍 lab 第 2 节的 MCP 通道——
spawn statspai MCP server → initialize → tools/list → tools/call。

示例：
    python mcp_client.py list
    python mcp_client.py call load_data '{"dataset": "card_1995"}'
"""

import json
import subprocess
import sys
from pathlib import Path

PY = Path(__file__).resolve().parents[3] / ".venv" / "Scripts" / "python.exe"
SERVER = [str(PY), "-m", "statspai.agent.mcp_server"]


class MCPClient:
    """极简 MCP 客户端：一行一条 JSON-RPC 消息，按 id 匹配响应。"""

    def __init__(self, timeout=180):
        self.proc = subprocess.Popen(
            SERVER, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, text=True, encoding="utf-8", bufsize=1)
        self.timeout = timeout
        self._id = 0
        self.server_info = None
        self._initialize()

    def _send(self, obj):
        self.proc.stdin.write(json.dumps(obj) + "\n")
        self.proc.stdin.flush()

    def _read_result(self, want_id):
        while True:
            line = self.proc.stdout.readline()
            if not line:
                err = self.proc.stderr.read()[:800]
                raise RuntimeError(f"server closed. stderr={err}")
            line = line.strip()
            if not line:
                continue
            try:
                msg = json.loads(line)
            except json.JSONDecodeError:
                continue
            if msg.get("id") == want_id:
                if "error" in msg:
                    raise RuntimeError(json.dumps(msg["error"], ensure_ascii=False))
                return msg["result"]

    def _initialize(self):
        self._id += 1
        self._send({"jsonrpc": "2.0", "id": self._id, "method": "initialize",
                    "params": {"protocolVersion": "2024-11-05", "capabilities": {},
                               "clientInfo": {"name": "ai4s-w6-client", "version": "1.0"}}})
        res = self._read_result(self._id)
        self.server_info = res.get("serverInfo", {})
        self._send({"jsonrpc": "2.0", "method": "notifications/initialized"})

    def list_tools(self):
        self._id += 1
        self._send({"jsonrpc": "2.0", "id": self._id, "method": "tools/list", "params": {}})
        return self._read_result(self._id)["tools"]

    def call(self, name, args=None):
        self._id += 1
        self._send({"jsonrpc": "2.0", "id": self._id, "method": "tools/call",
                    "params": {"name": name, "arguments": args or {}}})
        return self._read_result(self._id)

    def close(self):
        try:
            self.proc.stdin.close()
        except Exception:
            pass
        try:
            self.proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            self.proc.kill()


def _payload(result):
    """MCP tools/call 返回 {content:[{type,text}], structuredContent?}；优先取结构化的。"""
    if isinstance(result, dict) and result.get("structuredContent"):
        return result["structuredContent"]
    for c in (result.get("content") or []):
        if c.get("type") == "text":
            try:
                return json.loads(c["text"])
            except json.JSONDecodeError:
                return c["text"]
    return result


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "list"
    cli = MCPClient()
    try:
        print(f"# server: {cli.server_info.get('name')} {cli.server_info.get('version')}")
        if cmd == "list":
            tools = cli.list_tools()
            print(f"# tools: {len(tools)}")
            for t in tools:
                print(f"  {t['name']:<22} {(t.get('description') or '')[:80]}")
        elif cmd == "call":
            name = sys.argv[2]
            args = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
            print(json.dumps(_payload(cli.call(name, args)), ensure_ascii=False, indent=2))
        else:
            raise SystemExit(f"unknown command: {cmd}")
    finally:
        cli.close()


if __name__ == "__main__":
    main()
