"""Suicune's basin (round 2): outdoor forest lake, pair HnsJohtoNorthEast + HnsMahoganyTown (Route 42 / Lake of Rage / Mt Silver Outside vocabulary)."""
import sys; sys.path.insert(0, ".")
import lib, adapt
from lib import T
from lib import kit
PAIR = ("gTileset_HnsJohtoNorthEast", "gTileset_HnsMahoganyTown")
NAME = "MtSilver_SuicuneGrotto"
W_, H_ = 40, 34
DOOR = (7, 6)
SUICUNE = (20, 9)
TREE = [0x012, 0x013, 0x014, 0x015, 0x01A, 0x01B, 0x01C, 0x01D, 0x022, 0x023, 0x024, 0x025]
GRASS = [0x000, 0x001, 0x008, 0x009, 0x00E, 0x00F]
TALL = [0x00D]
WATER = [0x122, 0x123, 0x124, 0x129, 0x12A, 0x12B, 0x12C, 0x130, 0x131, 0x224, 0x225, 0x226, 0x250, 0x258]
ROCKX = [0x068, 0x069, 0x06A, 0x070, 0x072, 0x073, 0x075, 0x078, 0x079, 0x07A, 0x07B, 0x07C, 0x07D, 0x0B0, 0x0B1, 0x0B2, 0x0B3, 0x0B4, 0x0B5]
CLASSES = {"R": dict(domain=[0x071], elev=0, col=1), "u": dict(domain=[0x07C], elev=0, col=1), "c": dict(domain=[0x079], elev=0, col=1),
           "T": dict(domain=TREE, elev=3, col=1), "G": dict(domain=GRASS, elev=3, col=0), "t": dict(domain=TALL, elev=3, col=0),
           "~": dict(domain=WATER, elev=1, col=0), "l": dict(domain=[0x072], elev=0, col=1), "r": dict(domain=[0x070], elev=0, col=1), "b": dict(domain=[0x069], elev=0, col=1),
           "S": dict(domain=[0x005, 0x22A, 0x22B], elev=3, col=0), "i": dict(domain=[0x308, 0x309, 0x310, 0x311, 0x316, 0x317, 0x314, 0x315], elev=1, col=1),
           "A": dict(domain=[0x0BB], elev=0, col=1), "B": dict(domain=[0x0BA], elev=0, col=1),
           "f": dict(domain=[0x004, 0x000, 0x001], elev=3, col=0)}
LEG = {k: k for k in CLASSES}
LAKE = {10: (15, 27), 11: (15, 27), 12: (12, 30), 13: (12, 30), 14: (11, 31), 15: (11, 31), 16: (11, 31), 17: (11, 31),
        18: (11, 31), 19: (11, 31), 20: (11, 31), 21: (11, 31)}
PEN = (0, -1, 0, -1)       # x0, x1, y0, y1 grass peninsula carved out of the lake (tip row 17)
ISLETS = [(16, 12), (26, 14), (23, 18)]          # 2x2 tree islets in the water (top-left cell)
TOP = {}                      # x -> first grass row (cliff face sits two rows above)
for x in range(0, 14): TOP[x] = 7
for x in range(14, 26): TOP[x] = 6
for x in range(26, 40): TOP[x] = 8
BOT = 33                      # last row of the map
TREES = [(0, 4, 10, 33), (35, 39, 10, 33), (0, 39, 25, 33), (5, 6, 12, 14), (33, 34, 12, 14), (9, 10, 19, 25), (32, 33, 14, 24),
         (5, 6, 22, 24), (33, 34, 22, 24)]
TALLP = [(5, 10, 10, 13), (7, 11, 18, 22), (27, 31, 23, 24), (7, 12, 15, 16), (22, 27, 21, 24)]
FLOW = [(9, 17), (23, 24), (29, 7), (8, 22), (16, 22), (33, 20), (6, 8), (24, 21)]


def mask():
    g = [["R"] * W_ for _ in range(H_)]
    for x, t in TOP.items():
        for y in range(t, BOT + 1):
            g[y][x] = "G"
        g[t - 1][x] = "c"
        g[t - 2][x] = "u"
    for y, (a, b) in LAKE.items():
        for x in range(a, b + 1):
            g[y][x] = "~"
    for (x0, x1, y0, y1) in TREES:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if g[y][x] == "G":
                    g[y][x] = "T"
    for (x0, x1, y0, y1) in TALLP:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if g[y][x] == "G":
                    g[y][x] = "t"
    for y in range(H_):
        for x in range(W_):
            if g[y][x] == "t" and any(g[y + dy][x + dx] in "T~" for dx in (-1, 0, 1) for dy in (-1, 0, 1) if 0 <= y + dy < H_ and 0 <= x + dx < W_):
                g[y][x] = "G"
    for (x, y) in ISLETS:
        for dy in (0, 1):
            for dx in (0, 1):
                g[y + dy][x + dx] = "i"
    under = {(x, y) for y in range(1, H_) for x in range(W_) if g[y][x] == "G" and g[y - 1][x] == "~"}
    for (x, y) in under:
        g[y][x] = "S"
    for y in range(H_):
        for x in range(W_):
            if g[y][x] == "t" and any(g[y + dy][x + dx] == "S" for dx in (-1, 0, 1) for dy in (-1, 0, 1) if 0 <= y + dy < H_ and 0 <= x + dx < W_):
                g[y][x] = "G"
    for (x, y) in FLOW:
        if g[y][x] == "G" and all(g[y + dy][x + dx] in "G" for dx in (-1, 0, 1) for dy in (-1, 0, 1)):
            g[y][x] = "f"
    return loosen(["".join(r) for r in g])


XDOM = [0x071, 0x072, 0x070, 0x073, 0x075, 0x078, 0x079, 0x07A, 0x07B, 0x07C, 0x07D, 0x0B0, 0x0B1, 0x0B2, 0x0B3, 0x0B4, 0x0B5, 0x068, 0x069, 0x06A, 0x06B, 0x06C, 0x06D, 0x0BA, 0x0BB]
CLASSES["x"] = dict(domain=XDOM, elev=0, col=1)
BORDER = (0x01C, 0x01D, 0x014, 0x015)


def loosen(rows, rounds=3):
    """rock cells sitting in a 2x2 window with no vanilla match become class x (any rock edge piece)."""
    P = T.Pair(PAIR)
    H, W = len(rows), len(rows[0])
    rows = [list(r) for r in rows]
    for _ in range(rounds):
        flag = set()
        def cl(x, y):
            if 0 <= x < W and 0 <= y < H:
                return rows[y][x]
            return None
        for y in range(-1, H):
            for x in range(-1, W):
                cs = [cl(x, y), cl(x + 1, y), cl(x, y + 1), cl(x + 1, y + 1)]
                doms = [set(CLASSES[c]["domain"]) if c else {BORDER[((y + (i // 2)) % 2) * 2 + ((x + (i % 2)) % 2)]} for i, c in enumerate(cs)]
                if not any(t[0] in doms[0] and t[1] in doms[1] and t[2] in doms[2] and t[3] in doms[3] for t in P.S):
                    for i, (dx, dy) in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))):
                        cx, cy = x + dx, y + dy
                        if 0 <= cx < W and 0 <= cy < H and cs[i] in "Rucx":
                            flag.add((cx, cy))
        if not flag:
            break
        for (x, y) in flag:
            rows[y][x] = "x"
    return ["".join(r) for r in rows]


def build(write=True, log=print):
    rows = mask()
    fixed = {DOOR: (0x0A9, 0, 3)}
    hard = {DOOR, SUICUNE}
    expand = set(ROCKX) | set(TREE) | set(GRASS) | set(TALL) | set(WATER) | {0x004, 0x071, 0x22A, 0x22B, 0x005}
    blocks, ids = adapt.build(PAIR, rows, LEG, CLASSES, expand, fixed=fixed, hard=hard, border=BORDER, band=1, log=log)
    if not write:
        return rows, blocks
    lid = lib.register_layout(NAME, W_, H_, *PAIR, blocks, BORDER)
    return rows, blocks


if __name__ == "__main__":
    rows, blocks = build()
    print("\n".join(rows))
