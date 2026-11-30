"""Raikou's storm plateau v2: a terraced mountainside (HnsJohtoNorthEast + HnsBlackthorn, the Mt Silver
Mountain Side / Route 45 vocabulary): entry lawn under a cave mouth, jump-ledge tier, stairs between tiers, summit."""
import sys; sys.path.insert(0, ".")
import lib, design, tilesolve as T
from lib import kit
PAIR = ("gTileset_HnsJohtoNorthEast", "gTileset_HnsBlackthorn")
NAME = "Route43_StormPlateau"
W_, H_ = 36, 36
ROCK = [0x068, 0x069, 0x06A, 0x06B, 0x06C, 0x06D, 0x070, 0x071, 0x072, 0x073, 0x075, 0x078, 0x079, 0x07A, 0x07B, 0x07C, 0x07D,
        0x080, 0x081, 0x082, 0x083, 0x086, 0x088, 0x08A, 0x08C, 0x090, 0x092, 0x0B2, 0x0B3, 0x0BA, 0x0BB, 0x0A8, 0x0AA, 0x296]
SAND = [0x000, 0x001, 0x0D0, 0x0D1, 0x0D2, 0x0D8, 0x0D9, 0x0DA, 0x0E0, 0x0E1, 0x0E2, 0x0FE, 0x0FF, 0x106, 0x107]
CLASSES = {"W": dict(domain=ROCK, elev=0, col=1), "F": dict(domain=SAND, elev=3, col=0),
           "G": dict(domain=[0x00D], elev=3, col=0), "L": dict(domain=[0x0B8, 0x0B9, 0x08F], elev=0, col=1),
           "S": dict(domain=[0x089, 0x091], elev=0, col=0)}
LEG = {"#": "W", ".": "F", "G": "G", "L": "L", "S": "S"}
SPANS = {
    3: [(13, 23)], 4: [(11, 25)], 5: [(10, 26)], 6: [(9, 27)], 7: [(9, 27)], 8: [(9, 27)], 9: [(10, 26)], 10: [(12, 24)],
    13: [(8, 29)], 14: [(5, 31)], 15: [(4, 31)], 17: [(4, 31)], 18: [(3, 32)], 19: [(3, 32)], 20: [(4, 31)],
    23: [(4, 31)], 24: [(3, 32)], 25: [(3, 32)], 26: [(3, 32)], 27: [(3, 32)], 28: [(3, 32)], 29: [(3, 32)], 30: [(4, 31)], 31: [(7, 28)],
}
LEDGE = (7, 16, 18, 16)          # row of jump ledge; floor gap east of it at y16 x 21..31
GAP16 = (21, 16, 31, 16)
STAIRS = {"top": (17, 11), "mid": (6, 21)}      # left x of each 2-wide, 2-row stair flight
DOOR = (24, 22)
BAND = 2
FLEX = 2
RAIKOU = (18, 6)
PILLARS = [(9, 18, 11, 19), (26, 18, 28, 19), (8, 25, 10, 26), (27, 26, 29, 27), (12, 4, 13, 5)]
GRASS = [(22, 14, 29, 15), (13, 26, 21, 28), (21, 17, 25, 18)]
DECOR_ROCKS = [(14, 8), (22, 8), (12, 14), (20, 19), (15, 24), (30, 24), (5, 28), (14, 30), (25, 29)]


def mask():
    g = [["#"] * W_ for _ in range(H_)]
    for y, sp in SPANS.items():
        for a, b in sp:
            for x in range(a, b + 1):
                g[y][x] = "."
    for x in range(LEDGE[0], LEDGE[2] + 1):
        g[16][x] = "L"
    for x in range(GAP16[0], GAP16[2] + 1):
        g[16][x] = "."
    for (x0, y0, x1, y1) in PILLARS:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                g[y][x] = "#"
    for (x0, y0, x1, y1) in GRASS:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if g[y][x] == ".":
                    g[y][x] = "G"
    for name, (sx, sy) in STAIRS.items():
        for y in (sy, sy + 1):
            for x in (sx, sx + 1):
                g[y][x] = "S"
    return ["".join(r) for r in g]


def fixed_cells():
    fx = {}
    for name, (sx, sy) in STAIRS.items():
        fx[(sx, sy)] = (0x089, 0, 0); fx[(sx + 1, sy)] = (0x091, 0, 0)
        fx[(sx, sy + 1)] = (0x089, 0, 0); fx[(sx + 1, sy + 1)] = (0x091, 0, 0)
    x, y = DOOR
    for dx, mid in zip(range(-2, 3), (0x078, 0x079, 0x0A9, 0x079, 0x07A)):
        fx[(x + dx, y)] = (mid, 0 if mid == 0x0A9 else 1, 3 if mid == 0x0A9 else 0)
    for dx, mid in zip(range(-2, 3), (0x068, 0x069, 0x069, 0x069, 0x06A)):
        fx[(x + dx, y - 1)] = (mid, 1, 0)
    return fx


def build(log=print):
    rows = mask()
    fx = fixed_cells()
    hard = set(fx)
    for sx, sy in STAIRS.values():
        for dx in (0, 1):
            hard |= {(sx + dx, sy - 1), (sx + dx, sy + 2), (sx + dx, sy - 2), (sx + dx, sy + 3)}
    hard |= {(DOOR[0], DOOR[1] + 1), (DOOR[0], DOOR[1] + 2)}
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1, 2):
            hard.add((RAIKOU[0] + dx, RAIKOU[1] + dy))
    decor = {}
    for (x, y) in DECOR_ROCKS:
        if rows[y][x] == ".":
            decor[(x, y)] = 0x09F
    import fixmask
    P = T.Pair(PAIR)
    rows, n0, n1, left = fixmask.repair(rows, LEG, CLASSES, P, hard=hard, protect="S")
    log("class-window repair:", n0, "->", n1, left[:6])
    import adapt
    expand = set(ROCK) | set(SAND) | {0x00D, 0x0B8, 0x0B9, 0x08F, 0x0C1, 0x28F, 0x297, 0x00B, 0x00C, 0x008, 0x009}
    blocks, ids = adapt.build(PAIR, rows, LEG, CLASSES, expand, fixed=fx, hard=hard, decor=decor, border=(0x071,) * 4, log=log, band=BAND)
    return rows, blocks, ids


if __name__ == "__main__":
    rows, blocks, ids = build()
    print("\n".join(rows))
    sys.path.insert(0, "."); import render_maps

