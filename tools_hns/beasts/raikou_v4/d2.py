"""Design d2: storm summit climb. Writes d2.txt. Tier links are the vanilla Route 45 corridor-end stair
(4-wide walled corridor, step row 0B2 079 089 091 079 07D, walled lower side), used three times."""
from pathlib import Path
W, H = 36, 50
g = [["#"] * W for _ in range(H)]
STAMPS = []


def span(y, x0, x1, ch="."):
    for x in range(x0, x1 + 1):
        g[y][x] = ch


def rows(y0, spans, ch="."):
    for i, (a, b) in enumerate(spans):
        span(y0 + i, a, b, ch)


def box(x0, y0, w, h, ch):
    for y in range(y0, y0 + h):
        span(y, x0, x0 + w - 1, ch)


def stair(sx, y, corridor=2):
    """corridor rows y-corridor..y-1 (walls sx, sx+5, grass sx+1..sx+4), step row y, walled lower row y+1."""
    for yy in range(y - corridor, y):
        g[yy][sx] = "#"; g[yy][sx + 5] = "#"
        span(yy, sx + 1, sx + 4, "g" if yy == y - 1 else ".")
    span(y, sx, sx + 5, "#"); g[y][sx + 2] = g[y][sx + 3] = "S"
    g[y + 1][sx] = "#"
    span(y + 1, sx + 1, sx + 5, ".")
    STAMPS.append((sx, y))


# ---- summit (rows 2-8): a crag that widens downward, Raikou at the apex
rows(2, [(15, 18), (13, 20), (11, 22), (10, 23), (10, 24), (10, 24), (11, 23)])
box(12, 5, 2, 3, "d"); box(20, 5, 2, 3, "d")           # lightning-struck dead trees flanking the approach
# ---- tier 2 (rows 13-20)
rows(13, [(14, 18), (13, 21), (12, 23), (11, 25), (10, 26), (10, 27), (11, 28), (12, 28)])
box(14, 15, 3, 2, "g"); box(15, 17, 3, 1, "g")
box(21, 16, 2, 3, "d")
g[18][25] = "#"                                        # lone boulder
# ---- tier 1 (rows 25-34)
rows(25, [(23, 27), (11, 29), (9, 30), (8, 31), (8, 31), (9, 31), (10, 31), (10, 32), (9, 32), (9, 31)])
box(12, 27, 5, 2, "g"); box(13, 29, 3, 1, "g")
box(25, 26, 4, 3, ",")
span(31, 10, 13, "L"); span(31, 15, 28, "L")           # jump-down ledge with two gaps (one-way shortcut)
g[33][16] = "#"
# ---- tier 0 (rows 39-42) + cave hill (rows 43-45) with the arrival apron below and a west passage
rows(39, [(9, 21), (9, 29), (9, 29), (9, 29)])
#T0GRASS
g[41][23] = "#"
box(25, 40, 4, 2, ",")
box(9, 43, 3, 3, ".")
box(9, 46, 21, 2, ",")
g[45][19] = "D"
# ---- tier links: vanilla corridor-end stairs
stair(13, 12, 3)                                       # summit corridor x14-17 rows 9-11, stairs x15-16
stair(22, 24, 3)                                       # T2 -> T1 corridor x23-26, stairs x24-25
stair(8, 38, 3)                                        # T0 -> T1 corridor x9-12, stairs x10-11

Path(__file__).with_suffix(".txt").write_text("\n".join("".join(r) for r in g) + "\n")
print("\n".join(f"{i:2} " + "".join(r) for i, r in enumerate(g)))
print("stamps", STAMPS)
