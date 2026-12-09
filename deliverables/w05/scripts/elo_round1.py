"""W5 ranker · Elo 锦标赛计分（论文 Ranking agent 的落地：初始 1200、K=32）。
每场列出计算过程，供人工复核（ranker 纪律：只排不改、留痕可核）。
"""

K = 32
START = 1200

# 第 1 轮：组内循环（瑞士轮 2-3 的课程缩减：每组 3 条打满 3 场）
matches = [
    ("Q1", "H1.1", "H1.2", "H1.1"),
    ("Q1", "H1.1", "H1.3", "H1.3"),
    ("Q1", "H1.2", "H1.3", "H1.3"),
    ("Q2", "H2.1", "H2.2", "H2.1"),
    ("Q2", "H2.1", "H2.3", "H2.1"),
    ("Q2", "H2.2", "H2.3", "H2.3"),
    ("Q3", "H3.1", "H3.2", "H3.1"),
    ("Q3", "H3.1", "H3.3", "H3.3"),
    ("Q3", "H3.2", "H3.3", "H3.3"),
]

ratings = {}
games = {}
log = []

for group, a, b, winner in matches:
    for h in (a, b):
        ratings.setdefault(h, START)
        games.setdefault(h, 0)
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
        f"  对辩：{a} 与 {b} 的分歧在机制位点与预测区分度，{winner} 占优\n"
        f"  计算：E_{a}={ea:.4f}，E_{b}={eb:.4f}；"
        f"{a}' = {ra:.0f} + 32×({sa:.1f}−{ea:.4f}) = {new_a:.1f}；"
        f"{b}' = {rb:.0f} + 32×({sb:.1f}−{eb:.4f}) = {new_b:.1f}"
    )

print("=== 比赛日志 ===")
for line in log:
    print(line)
    print()

print("=== rating 表（第 1 轮） ===")
print(f"{'ID':6} {'Elo':>7} {'场次':>4}")
for h in sorted(ratings, key=lambda x: -ratings[x]):
    print(f"{h:6} {ratings[h]:7.1f} {games[h]:4d}")

print()
print("=== 轮末统计 ===")
print(f"本轮最高 Elo：{max(ratings.values()):.1f}")
print(f"本轮新入池 cohort 平均 Elo：{sum(ratings.values())/len(ratings):.1f}（9 条初版假设）")
print()
print("以上 Elo 为锦标赛自评（同模型裁决），非独立真值——最终取舍权在闸口②人工裁决。")
