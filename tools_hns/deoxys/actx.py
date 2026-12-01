"""actx.py - texture-by-numbers domains for SpaceAsteroid (adapted from the Raikou ctxdom.py).

Every metatile gets a visual class; a design is an ASCII class map. A cell's candidate ids are the ids
vanilla places at a cell with the SAME 3x3 class neighbourhood (any vanilla layout on the General
primary; ids from a secondary other than SeviiIslands67 are dropped, so every candidate exists on our
pair). check2() lists design 2x2 class windows vanilla never has, so a bad design cell is reported
precisely and the design is changed, never the rule.

Classes: ~ void (open water)  r drifting rock (sea rock)  # rock  . dirt  , grass  G gravel
         T tree  = stairs  ? anything else
"""
import sys
from collections import defaultdict
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / "lint" / "crown_v2"))
import kit  # noqa: E402

PAIR = ("gTileset_General", "gTileset_SeviiIslands67")
H = lambda s: {int(t, 16) for t in s.split()}  # noqa: E731
DEBRIS = H("108 109 110 111 112 113 118 119 11A 11B 1CB 1CC 1D3 1D4 212 213 21A 21B 244 245 24C 24D 366 36E")
ROCK = H("068 069 06A 06B 06C 06D 070 071 072 073 075 078 079 07A 07B 07C 07D 080 081 082 084 086 088 08A "
         "090 092 0A1 0B2 0B3 0BA 0BB 30D 32F 330 338 27A 27B 27C 31D 31F 2DB 2DC 2DD")
DIRT = H("349 340 341 342 343 344 345 346 348 34A 350 351 352 207")
GRASS = H("001 008 009 010 011 132 133 134 0C2")
GRAVEL = H("329 32B 32C 32D 331 332 333 339 33A 33B 359 35A")
TREE = H("00E 00F 01E 01F 026 027 35B 35C 35D 360 361 362 363 364 365")
STAIR = H("089 091")
WATER_BEH = {0x10, 0x11, 0x12, 0x15, 0x16, 0x17, 0x18, 0x19, 0x1A, 0x1B}
BAD_WATER = H("1D2 1E0 1D8")   # never collision 1 in vanilla: would be surfable void


def cls(mid):
    if mid in DEBRIS: return "r"
    if mid in ROCK: return "#"
    if mid in DIRT: return "."
    if mid in GRASS: return ","
    if mid in GRAVEL: return "G"
    if mid in TREE: return "T"
    if mid in STAIR: return "="
    if mid < 0x280 and kit.behavior(PAIR, mid) in WATER_BEH:
        return "~"
    return "?"


CLASS_IDS = {"#": ROCK, ".": DIRT, ",": GRASS, "G": GRAVEL, "T": TREE, "=": STAIR, "r": DEBRIS}


def key9(g, x, y):
    return "".join(g(x + a, y + b) for b in (-1, 0, 1) for a in (-1, 0, 1))


def key5(g, x, y):
    return g(x, y - 1) + g(x - 1, y) + g(x, y) + g(x + 1, y) + g(x, y + 1)


class Index:
    def __init__(self):
        self.k9 = defaultdict(set)
        self.k5 = defaultdict(set)
        self.hits = defaultdict(lambda: defaultdict(int))
        self.cw = set()
        for lid, l in kit.vanilla_layouts().items():
            if l.primary != PAIR[0] or not l.W or not l.H or lid.startswith("el:"):
                continue
            own = l.secondary == PAIR[1]
            C = [[cls(l.blocks[y * l.W + x] & 0x3FF) for x in range(l.W)] for y in range(l.H)]
            bord = lambda x, y: cls(l.raw(x, y) & 0x3FF)  # noqa: E731
            g = lambda x, y: C[y][x] if 0 <= x < l.W and 0 <= y < l.H else bord(x, y)  # noqa: E731
            for y in range(-1, l.H):
                for x in range(-1, l.W):
                    k = g(x, y) + g(x + 1, y) + g(x, y + 1) + g(x + 1, y + 1)
                    if "?" not in k:
                        self.cw.add(k)
            for y in range(l.H):
                for x in range(l.W):
                    mid = l.blocks[y * l.W + x] & 0x3FF
                    if (mid >= 0x280 and not own) or mid in BAD_WATER or C[y][x] == "?":
                        continue
                    k = key9(g, x, y)
                    if "?" in k:
                        continue
                    self.k9[k].add(mid)
                    self.k5[key5(g, x, y)].add(mid)
                    self.hits[k][mid] += 1


_IDX = None


def index():
    global _IDX
    if _IDX is None:
        _IDX = Index()
    return _IDX


def domains(rows, fixed=None, edge="~"):
    I = index()
    Hh, W = len(rows), len(rows[0])
    g = lambda x, y: rows[y][x] if 0 <= x < W and 0 <= y < Hh else edge  # noqa: E731
    dom, bad = {}, []
    fixed = fixed or {}
    for y in range(Hh):
        for x in range(W):
            if (x, y) in fixed:
                dom[(x, y)] = {fixed[(x, y)]}
                continue
            d = I.k9.get(key9(g, x, y))
            if not d:
                bad.append((x, y))
                d = I.k5.get(key5(g, x, y)) or CLASS_IDS.get(rows[y][x], {0x12B})
            dom[(x, y)] = set(d)
    return dom, bad


def check2(rows, edge="~"):
    I = index()
    Hh, W = len(rows), len(rows[0])
    g = lambda x, y: rows[y][x] if 0 <= x < W and 0 <= y < Hh else edge  # noqa: E731
    out = []
    for y in range(-1, Hh):
        for x in range(-1, W):
            k = g(x, y) + g(x + 1, y) + g(x, y + 1) + g(x + 1, y + 1)
            if k not in I.cw:
                out.append((x, y, k))
    return out


def fuzzy(rows, x, y, dist, edge="~"):
    """ids vanilla places at a cell whose 3x3 class key differs from the design's in <= dist cells
    (the centre class must match)."""
    I = index()
    Hh, W = len(rows), len(rows[0])
    g = lambda a, b: rows[b][a] if 0 <= a < W and 0 <= b < Hh else edge  # noqa: E731
    k = key9(g, x, y)
    out = set()
    for kk, ids in I.k9.items():
        if kk[4] != k[4]:
            continue
        d = sum(1 for a, b in zip(kk, k) if a != b)
        if d <= dist:
            out |= ids
    return out
