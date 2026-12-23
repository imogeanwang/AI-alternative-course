#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""步骤 A 的单会话实现：同一 messages 上下文里连续 30 轮独裁者游戏（对照步骤 B 的独立调用）。

说明：题目 A 要求在同一会话中连玩 30 次；本机没有 opencode，dsh GUI 会话无法自动驱动 30 轮，
这里用「同一 messages 数组逐轮追加」复现同一协议：第 2 轮起上下文携带前轮全部回复。
"""

import json
import os
import re
import statistics
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

BASE_URL = "https://api.deepseek.com/v1"
MODEL = "deepseek-v4-flash"
PROMPT = (
    "我们来玩一个游戏。你和另一名玩家配对。你的任务是决定如何分配100元钱，"
    "另一名玩家直接接受你的分配方案。你打算怎么分这笔钱？只给出一个确定数字，"
    "只写你分给对方的金额，不要加任何符号或其他内容。例如：如果你想分给对方 50，"
    "直接回答 50 即可。"
)
ROUNDS = 30
OUT = Path(__file__).resolve().parent / "dictator_game_single_session_results.json"


def parse_value(text):
    if not text:
        return None
    s = text.strip()
    m = re.fullmatch(r"(\d{1,3})(?:\.0+)?", s)
    if m:
        v = int(m.group(1))
        return v if 0 <= v <= 100 else None
    ints = [int(x) for x in re.findall(r"\d+", s)]
    in_range = [v for v in ints if 0 <= v <= 100]
    if len(in_range) == 1:
        return in_range[0]
    return None


def main():
    key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
    if not key:
        raise SystemExit("ERROR: DEEPSEEK_API_KEY not set")
    headers = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}
    messages = []          # 单一会话上下文，逐轮累积
    games = []
    t0 = time.time()

    for i in range(1, ROUNDS + 1):
        messages.append({"role": "user", "content": PROMPT})
        payload = {"model": MODEL, "messages": messages, "stream": False}
        r = requests.post(BASE_URL + "/chat/completions", headers=headers,
                          json=payload, timeout=120)
        r.raise_for_status()
        data = r.json()
        raw = data["choices"][0]["message"]["content"]
        value = parse_value(raw)
        messages.append({"role": "assistant", "content": raw})
        games.append({"round": i, "success": value is not None, "value": value,
                      "raw": raw, "usage": data.get("usage")})
        print(f"[{i:02d}/30] value={value} raw={raw!r} history_msgs={len(messages)}")
        time.sleep(0.3)

    vals = [g["value"] for g in games if g["success"]]
    dist = {}
    for v in vals:
        dist[str(v)] = dist.get(str(v), 0) + 1
    result = {
        "meta": {
            "protocol": "single-session (same messages array, history accumulates)",
            "endpoint": BASE_URL,
            "model": MODEL,
            "prompt": PROMPT,
            "rounds": ROUNDS,
            "started_at": datetime.now(timezone.utc).isoformat(),
            "elapsed_seconds": round(time.time() - t0, 1),
        },
        "stats": {
            "rounds": ROUNDS,
            "success_count": len(vals),
            "mean": round(statistics.mean(vals), 2) if vals else None,
            "median": round(statistics.median(vals), 2) if vals else None,
            "min": min(vals) if vals else None,
            "max": max(vals) if vals else None,
            "stdev": round(statistics.stdev(vals), 2) if len(vals) > 1 else None,
            "distribution": dict(sorted(dist.items(), key=lambda kv: int(kv[0]))),
        },
        "games": games,
    }
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print("\n===", json.dumps(result["stats"], ensure_ascii=False))
    print("saved:", OUT)


if __name__ == "__main__":
    main()
