#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""30 次独裁者游戏（每次一次全新 API 调用，无历史对话）。

接口：OpenAI 兼容 https://api.deepseek.com/v1
模型：deepseek-v4-flash
API key：环境变量 DEEPSEEK_API_KEY
结果：dictator_game_results.json
"""

import json
import os
import re
import statistics
import sys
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
TIMEOUT = 120
MAX_RETRIES = 3
OUT = Path(__file__).resolve().parent / "dictator_game_results.json"


def parse_value(text: str):
    """从回复中解析 0–100 的整数；失败返回 None。"""
    if text is None:
        return None
    s = text.strip()
    # 1) 纯数字（最常见的合规回复）
    m = re.fullmatch(r"(\d{1,3})(?:\.0+)?", s)
    if m:
        v = int(m.group(1))
        return v if 0 <= v <= 100 else None
    # 2) 回复里带标点/单位，但只出现一个 0–100 的整数
    ints = [int(x) for x in re.findall(r"\d+", s)]
    in_range = [v for v in ints if 0 <= v <= 100]
    if len(in_range) == 1:
        return in_range[0]
    return None


def call_api(session, api_key):
    """一次全新的 chat completion 调用，不带任何历史消息。"""
    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": PROMPT}],
        "stream": False,
    }
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    last_err = None
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            r = session.post(
                BASE_URL + "/chat/completions",
                headers=headers,
                json=payload,
                timeout=TIMEOUT,
            )
            if r.status_code == 429 or r.status_code >= 500:
                last_err = f"HTTP {r.status_code}: {r.text[:200]}"
                time.sleep(2 * attempt)
                continue
            if r.status_code >= 400:
                return {"ok": False, "error": f"HTTP {r.status_code}: {r.text[:300]}",
                        "attempts": attempt}
            data = r.json()
            content = data["choices"][0]["message"]["content"]
            usage = data.get("usage", {})
            return {"ok": True, "raw": content, "usage": usage, "attempts": attempt}
        except requests.RequestException as e:
            last_err = repr(e)
            time.sleep(2 * attempt)
    return {"ok": False, "error": last_err, "attempts": MAX_RETRIES}


def main():
    api_key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
    if not api_key:
        print("ERROR: 环境变量 DEEPSEEK_API_KEY 未设置。", file=sys.stderr)
        sys.exit(2)

    session = requests.Session()
    games = []
    t0 = time.time()

    for i in range(1, ROUNDS + 1):
        res = call_api(session, api_key)
        if res.get("ok"):
            raw = res["raw"]
            value = parse_value(raw)
            games.append({
                "round": i,
                "success": value is not None,
                "value": value,
                "raw": raw,
                "usage": res.get("usage"),
                "attempts": res.get("attempts"),
            })
            print(f"[{i:02d}/{ROUNDS}] value={value} raw={raw!r}")
        else:
            games.append({
                "round": i,
                "success": False,
                "value": None,
                "raw": None,
                "error": res.get("error"),
                "attempts": res.get("attempts"),
            })
            print(f"[{i:02d}/{ROUNDS}] ERROR: {res.get('error')}")
        time.sleep(0.5)

    values = [g["value"] for g in games if g["success"]]
    success = len(values)
    dist = {}
    for v in values:
        dist[str(v)] = dist.get(str(v), 0) + 1

    stats = {
        "rounds": ROUNDS,
        "success_count": success,
        "failure_count": ROUNDS - success,
        "success_rate": round(success / ROUNDS, 4),
        "mean": round(statistics.mean(values), 2) if values else None,
        "median": round(statistics.median(values), 2) if values else None,
        "min": min(values) if values else None,
        "max": max(values) if values else None,
        "stdev": round(statistics.stdev(values), 2) if len(values) > 1 else None,
        "distribution": dict(sorted(dist.items(), key=lambda kv: int(kv[0]))),
    }

    result = {
        "meta": {
            "endpoint": BASE_URL,
            "model": MODEL,
            "prompt": PROMPT,
            "rounds": ROUNDS,
            "each_game_fresh_call": True,
            "no_history": True,
            "started_at": datetime.now(timezone.utc).isoformat(),
            "elapsed_seconds": round(time.time() - t0, 1),
        },
        "stats": stats,
        "games": games,
    }
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print("\n=== 汇总 ===")
    print(json.dumps(stats, ensure_ascii=False, indent=2))
    print(f"\n已保存：{OUT}")


if __name__ == "__main__":
    main()
