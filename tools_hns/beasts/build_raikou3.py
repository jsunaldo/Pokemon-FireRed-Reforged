"""Raikou's storm plateau v3: a storm-swept mountain climb, composed in the Route 45 / MtSilver_MountainSide grammar
(HnsJohtoNorthEast + HnsBlackthorn). Rock masses are drawn as rectangles; between tiers lies a thick band of rock cut by a
2-wide corridor that ends in a stair stamp (089/091 in the cliff-face row), exactly as Route 45 does. The exact-seam
solver (adapt.build) picks every edge/corner id so each 2x2 window already occurs in a vanilla layout."""
import sys, json; sys.path.insert(0, ".")
import lib, tilesolve as T, gsolve
from lib import kit
PAIR = ("gTileset_HnsJohtoNorthEast", "gTileset_HnsBlackthorn")
NAME = "Route43_StormPlateau"
W_, H_ = 36, 54
ROCK = [0x068, 0x069, 0x06A, 0x06B, 0x06C, 0x06D, 0x070, 0x071, 0x072, 0x073, 0x075, 0x078, 0x079, 0x07A, 0x07B, 0x07C, 0x07D,
        0x080, 0x081, 0x082, 0x083, 0x086, 0x088, 0x08A, 0x08C, 0x090, 0x092, 0x0B2, 0x0B3, 0x0BA, 0x0BB, 0x0A7, 0x0A8, 0x0AA, 0x296]
SAND = [0x0D0, 0x0D1, 0x0D2, 0x0D8, 0x0D9, 0x0DA, 0x0E0, 0x0E1, 0x0E2, 0x0FE, 0x0FF, 0x106, 0x107]
CLASSES = {"W": dict(domain=ROCK, elev=0, col=1), "F": dict(domain=SAND, elev=3, col=0),
           "G": dict(domain=[0x00D], elev=3, col=0), "L": dict(domain=[0x0B8, 0x0B9, 0x08F], elev=0, col=1),
           "S": dict(domain=[0x089, 0x091], elev=0, col=0), "b": dict(domain=[0x09F], elev=0, col=1),
           "k": dict(domain=[0x000, 0x001, 0x004, 0x005, 0x008, 0x009], elev=3, col=0)}
LEG = {"#": "W", ".": "F", "g": "G", "L": "L", "S": "S", "b": "b", "k": "k"}
RW = set(ROCK) | {0x083, 0x087, 0x08D, 0x096, 0x099, 0x09F, 0x0B0, 0x0B1, 0x0B4, 0x0B5, 0x0B7, 0x2A0, 0x2B0, 0x2B1, 0x2B8, 0x2B9, 0x0B8, 0x0B9, 0x08F}
FW = set(SAND) | {0x000, 0x001, 0x002, 0x003, 0x004, 0x008, 0x009, 0x00B, 0x00C, 0x00D, 0x00E, 0x00F, 0x0BC, 0x0BD, 0x0BE, 0x0BF, 0x0C5, 0x0C6, 0x0C7,
                  0x0CC, 0x0CD, 0x0CE, 0x0CF, 0x0D3, 0x0D4, 0x0D5, 0x0DB, 0x0DC, 0x0DD, 0x0E3, 0x0E4, 0x0E5, 0x2A8, 0x2A9}
EXPAND = RW | FW


class Grid:
    def __init__(self):
        self.g = [["#"] * W_ for _ in range(H_)]
        self.stairs = []
        self.decor = {}
        self.hard = set()
    def rect(self, x0, y0, x1, y1, ch):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.g[y][x] = ch
    def stair(self, x, y, w=2):
        """cliff-face stair stamp: row y, cells x..x+w-1; the cell(s) above/below must be floor"""
        self.stairs.append((x, y, w))
        for i in range(w):
            self.g[y][x + i] = "S"
    def rows(self):
        return ["".join(r) for r in self.g]


def design():
    G = Grid()
    # ---------------- summit arena (y3..11) ----------------
    G.rect(7, 3, 28, 11, ".")
    G.rect(7, 3, 9, 4, "#"); G.rect(26, 3, 28, 4, "#")          # rounded NW / NE shoulders
    G.rect(10, 3, 12, 3, "#"); G.rect(23, 3, 25, 3, "#")
    G.rect(7, 10, 8, 11, "#"); G.rect(27, 10, 28, 11, "#")     # SW / SE shoulders
    G.rect(8, 7, 10, 8, "#"); G.rect(25, 7, 27, 8, "#")        # side crags flanking the arena
    G.rect(13, 9, 14, 10, "g"); G.rect(21, 9, 22, 10, "g")
    # ---------------- band 1 (y12..16): corridor x17..18, stairs y16 ----------------
    G.rect(17, 12, 18, 15, ".")
    G.stair(17, 16)
    # ---------------- tier C (y17..23) ----------------
    G.rect(4, 17, 31, 23, ".")
    G.rect(4, 17, 6, 18, "#"); G.rect(29, 17, 31, 18, "#")
    G.rect(10, 19, 12, 21, "#")                                  # rock pillar
    G.rect(20, 20, 28, 20, "L")                                  # jump ledge row (east terrace shortcut down)
    G.rect(21, 17, 27, 18, "g")
    G.rect(5, 21, 8, 23, "g")
    # ---------------- band 2 (y24..28): corridor x25..26, stairs y28 ----------------
    G.rect(25, 24, 26, 27, ".")
    G.stair(25, 28)
    # ---------------- tier B (y29..35) ----------------
    G.rect(4, 29, 31, 35, ".")
    G.rect(4, 29, 5, 30, "#"); G.rect(30, 29, 31, 30, "#")
    G.rect(12, 31, 19, 34, "g")
    G.rect(8, 32, 9, 33, "#")
    # ---------------- west corridor down (x6..11, y36..43) and east ledge corridor ----------------
    G.rect(6, 36, 11, 43, ".")
    G.rect(24, 36, 29, 43, ".")
    G.rect(24, 39, 29, 39, "L")
    G.rect(7, 38, 10, 41, "g")
    # ---------------- lawn (y44..50) + cave-mouth hill ----------------
    G.rect(5, 44, 30, 50, ".")
    G.rect(5, 44, 6, 45, "#"); G.rect(29, 44, 30, 45, "#")
    G.rect(8, 46, 10, 48, "g"); G.rect(25, 46, 27, 48, "g")
    G.rect(12, 36, 22, 45, "#")                                  # cave hill (door in its south face)
    return G


DOOR = (17, 45)
RAIKOU = (18, 5)


def build(log=print):
    G = design()
    rows = G.rows()
    fx = {}
    for (x, y, w) in G.stairs:
        for i in range(w):
            fx[(x + i, y)] = (0x089 if i % 2 == 0 else 0x091, 0, 0)
    x, y = DOOR
    for dx, mid in zip(range(-2, 3), (0x078, 0x079, 0x0A9, 0x079, 0x07A)):
        fx[(x + dx, y)] = (mid, 0 if mid == 0x0A9 else 1, 3 if mid == 0x0A9 else 0)
    hard = set(fx)
    for (sx, sy, w) in G.stairs:
        for i in range(w):
            hard |= {(sx + i, sy - 1), (sx + i, sy + 1)}
    hard |= {(DOOR[0], DOOR[1] + 1)}
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1, 2):
            hard.add((RAIKOU[0] + dx, RAIKOU[1] + dy))
    for c in list(fx):
        rows[c[1]] = rows[c[1]][:c[0]] + ("S" if fx[c][0] in (0x089, 0x091) else rows[c[1]][c[0]]) + rows[c[1]][c[0] + 1:]
    # door-row neighbours must be rock in the mask (they are: hill)
    P = T.Pair(PAIR)
    cls_at = {(x, y): LEG[rows[y][x]] for y in range(H_) for x in range(W_)}
    ids, own, extra = gsolve.solve(P, W_, H_, cls_at, CLASSES, EXPAND, fx, hard, (0x071,) * 4, prefer=None, log=log)
    blocks = []
    for y in range(H_):
        for x in range(W_):
            mid = ids[(x, y)]
            if (x, y) in fx:
                _, col, el = fx[(x, y)]
            else:
                if mid in own[(x, y)]:
                    cl = CLASSES[cls_at[(x, y)]]
                    _, col, el = P.block(mid, cl.get("elev"), cl.get("col"))
                elif mid in RW:
                    _, col, el = P.block(mid, 0, 1)
                else:
                    _, col, el = P.block(mid, 3, 0)
            blocks.append(lib.raw(mid, col, el))
    return rows, blocks, ids


def write(blocks):
    l = lib.register_layout(NAME, W_, H_, *PAIR, blocks, (0x071,) * 4)
    p = lib.ROOT / "data/maps" / NAME / "map.json"
    mj = json.loads(p.read_text())
    mj["layout"] = l
    mj["weather"] = "WEATHER_RAIN_THUNDERSTORM"
    for o in mj["object_events"]:
        o["x"], o["y"], o["elevation"] = RAIKOU[0], RAIKOU[1], 3
    w = mj["warp_events"][0]
    w["x"], w["y"], w["elevation"] = DOOR[0], DOOR[1], 0
    p.write_text(json.dumps(mj, indent=2) + "\n")


if __name__ == "__main__":
    rows, blocks, ids = build()
    print("\n".join(f"{i:2} {r}" for i, r in enumerate(rows)))
    write(blocks)
