"""W5 ranker · Elo 锦标赛 第 2 轮（跨轮续赛，不清零）。
新入池（含演化版）初始 1200；在上轮 rating 基础上继续更新。
"""

K = 32
START = 1200

# 第 1 轮结束时的 rating
prev = {
    "H1.1": 1199.3, "H1.2": 1169.5, "H1.3": 1231.2,
    "H2.1": 1231.3, "H2.2": 1168.0, "H2.3": 1200.7,
    "H3.1": 1199.3, "H3.2": 1169.5, "H3.3": 1231.2,
}
prev_games = {h: 2 for h in prev}

# 第 2 轮：演化版 3 条 + 研究扩展新生成 3 条
new_entries = ["H1.3e", "H2.1e", "H3.3e", "H1.4", "H2.4", "H3.4"]
ratings = dict(prev)
games = dict(prev_games)
for h in new_entries:
    ratings[h] = START
    games[h] = 0

matches = [
    ("Q1", "H1.3e", "H1.3", "H1.3e"),
    ("Q1", "H1.4", "H1.3e", "H1.3e"),
    ("Q2", "H2.1e", "H2.1", "H2.1e"),
    ("Q2", "H2.4", "H2.1e", "H2.1e"),
    ("Q3", "H3.3e", "H3.3", "H3.3e"),
    ("Q3", "H3.4", "H3.3e", "H3.4"),
]

log = []
for group, a, b, winner in matches:
    ra, rb = ratings[a], ratings[b]
    ea = 1 / (1 + 10 ** ((rb - ra) / 400))
    eb = 1 - ea
    sa = 1.0 if winner == a else 0.0
    sb = 1.0 - sa
    new_a = ra + K * (sa - ea)
    new_b = rb + K * (sb - eb)
    ratings[a], ratings[b] = new_a, new_b
    games[a] += 1
    games[b] += 1
    log.append(
        f"{group} | {a} ({ra:.0f}) vs {b} ({rb:.0f}) | 胜者：{winner}\n"
        f"  计算：E_{a}={ea:.4f}，E_{b}={eb:.4f}；"
        f"{a}' = {new_a:.1f}；{b}' = {new_b:.1f}"
    )

print("=== 第 2 轮比赛日志 ===")
for line in log:
    print(line)
print()
print("=== 第 2 轮 rating 表 ===")
print(f"{'ID':7} {'Elo':>7} {'场次':>4}")
for h in sorted(ratings, key=lambda x: -ratings[x]):
    print(f"{h:7} {ratings[h]:7.1f} {games[h]:4d}")
print()
print("=== 轮末统计 ===")
print(f"第 2 轮最高 Elo：{max(ratings.values()):.1f}")
new_mean = sum(ratings[h] for h in new_entries) / len(new_entries)
print(f"第 2 轮新入池 cohort 平均 Elo：{new_mean:.1f}（3 演化版 + 3 新生成）")
print()
print("以上 Elo 为锦标赛自评（同模型裁决），非独立真值——最终取舍权在闸口②人工裁决。")
