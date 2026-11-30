"""WYR 金币 logo（64×64 像素）。在 assets 目录下运行：python3 make_logo.py
输出 assets/logo.svg 和 ../favicon.svg。"""
import math

S = 64
C = (S - 1) / 2  # 圆心 31.5
PAL = {
    "o": "#4a3818",  # 外轮廓 / 内轮廓
    "H": "#fff1c8",  # 最亮高光
    "L": "#e8d29e",
    "l": "#d9bb78",
    "G": "#c9a14f",
    "g": "#b8913f",
    "M": "#a8833f",
    "D": "#7d5f28",
    "N": "#0a2240",  # 币面藏青
    "n": "#061833",  # 币面内阴影
    "s": "#041026",  # 字母投影
    "W": "#fffaf0",  # 星芒中心
}

FONT = {
    "W": ["XXXXX...XXXXX",
          ".XXX.....XXX.",
          ".XXX.....XXX.",
          ".XXX..X..XXX.",
          ".XXX.XXX.XXX.",
          ".XXX.XXX.XXX.",
          ".XXX.XXX.XXX.",
          ".XXX.XXX.XXX.",
          ".XXXXXXXXXXX.",
          "..XXXX.XXXX..",
          "..XXX...XXX..",
          "..XXX...XXX..",
          "...XX...XX...",
          "...X.....X..."],
    "Y": ["XXXX...XXXX",
          ".XXX...XXX.",
          ".XXX...XXX.",
          "..XXX.XXX..",
          "..XXX.XXX..",
          "...XXXXX...",
          "....XXX....",
          "....XXX....",
          "....XXX....",
          "....XXX....",
          "....XXX....",
          "....XXX....",
          "....XXX....",
          "..XXXXXXX.."],
    "R": ["XXXXXXXX...",
          ".XXX...XXX.",
          ".XXX....XXX",
          ".XXX....XXX",
          ".XXX....XXX",
          ".XXX...XXX.",
          ".XXXXXXXX..",
          ".XXX..XXX..",
          ".XXX...XXX.",
          ".XXX...XXX.",
          ".XXX....XXX",
          ".XXX....XXX",
          ".XXX....XXX",
          "XXXXX...XXX"],
}

STAR = [".......LL.......",
        ".......LL.......",
        ".......WW.......",
        "......LWWL......",
        "GLLLLWWWWWWLLLLG",
        "GLLLLWWWWWWLLLLG",
        "......LWWL......",
        ".......WW.......",
        ".......LL.......",
        ".......LL......."]

RULE_GEM = ["..LL..",
            ".LWWL.",
            "LWWWWL",
            "MGGGGM",
            ".MGGM.",
            "..DD.."]

g = [[None] * S for _ in range(S)]


def put(x, y, c):
    if 0 <= x < S and 0 <= y < S:
        g[y][x] = c


def shade(t):
    """t ∈ [-1, 1]，越大越亮。"""
    for lim, c in [(0.8, "H"), (0.5, "L"), (0.2, "l"), (-0.2, "G"), (-0.5, "g"), (-0.8, "M")]:
        if t > lim:
            return c
    return "D"


# ---------- 币身：轮廓、外斜面、平面、内斜面 ----------
for y in range(S):
    for x in range(S):
        d = math.hypot(x - C, y - C)
        if d > 31.7:
            continue
        light = math.cos(math.atan2(y - C, x - C) + 3 * math.pi / 4)  # 左上受光
        if d > 30.7:
            c = "o"
        elif d > 28.7:
            c = shade(light)
        elif d > 27.7:
            c = shade(light * 0.45 + 0.1)
        elif d > 26.7:
            c = shade(-light * 0.8)
        elif d > 26.0:
            c = "o"
        elif d > 24.6 and light > 0.25:
            c = "n"
        else:
            c = "N"
        put(x, y, c)

# ---------- 珠点内圈 ----------
beads = [(C + 23.8 * math.cos(2 * math.pi * k / 40), C + 23.8 * math.sin(2 * math.pi * k / 40))
         for k in range(40)]
for y in range(S):
    for x in range(S):
        for bx, by in beads:
            if math.hypot(x - bx, y - by) <= 0.95:
                put(x, y, "L" if (x - bx) + (y - by) < -0.3 else "M" if (x - bx) + (y - by) > 0.6 else "G")

# ---------- 星芒 ----------
for dy, line in enumerate(STAR):
    for dx, c in enumerate(line):
        if c != ".":
            put(24 + dx, 12 + dy, c)

# ---------- WYR 浮雕字母 ----------
pts = set()
x0 = 12
for ch in "WYR":
    for dy, line in enumerate(FONT[ch]):
        for dx, c in enumerate(line):
            if c == "X":
                pts.add((x0 + dx, 25 + dy))
    x0 += len(FONT[ch][0]) + 2
for px, py in pts:
    for ox, oy in [(1, 1), (1, 0), (0, 1)]:
        q = (px + ox, py + oy)
        if q not in pts and g[q[1]][q[0]] in ("N", "n"):
            put(*q, "s")
for px, py in pts:
    top, left = (px, py - 1) not in pts, (px - 1, py) not in pts
    bottom, right = (px, py + 1) not in pts, (px + 1, py) not in pts
    if top and left:
        c = "H"
    elif top or left:
        c = "L"
    elif bottom or right:
        c = "M"
    else:
        c = "G"
    put(px, py, c)

# ---------- 底部装饰线 + 宝石 ----------
for x in range(18, 46):
    put(x, 44, "G"); put(x, 45, "M")
for x in (15, 16, 47, 48):
    put(x, 44, "L"); put(x, 45, "M")
for dy, line in enumerate(RULE_GEM):
    for dx, c in enumerate(line):
        if c != ".":
            put(29 + dx, 42 + dy, c)

# ---------- 输出 SVG ----------
rects = []
for y in range(S):
    x = 0
    while x < S:
        c = g[y][x]
        if c is None:
            x += 1
            continue
        w = 1
        while x + w < S and g[y][x + w] == c:
            w += 1
        rects.append(f'<rect x="{x}" y="{y}" width="{w}" height="1" fill="{PAL[c]}"/>')
        x += w
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" '
       f'shape-rendering="crispEdges">{"".join(rects)}</svg>\n')
for path in ("logo.svg", "../favicon.svg"):
    with open(path, "w") as f:
        f.write(svg)
print(len(rects), "rects")
