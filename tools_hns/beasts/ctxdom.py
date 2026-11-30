"""ctxdom.py - texture-by-numbers domains for the Raikou summit.

Every id of the mountain tileset gets a visual class (rock, sand floor, green floor, tall grass, stairs, ledge, tree,
dead tree, boulder, water, other). A design is an ASCII class map. A cell's candidate ids are the ids that vanilla
(Route 45, MtSilver_MountainSide, Blackthorn City) places at a cell with the SAME 3x3 class neighbourhood. So the
solver only ever draws a cliff corner where vanilla draws that corner for that shape, and a design cell whose
neighbourhood never occurs in vanilla is reported precisely (fix the design, not the rule).
"""
import sys
from collections import defaultdict
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / "lint" / "crown_v2"))
import kit

PAIR = ("gTileset_HnsJohtoNorthEast", "gTileset_HnsBlackthorn")
SOURCES = ["v3:LAYOUT_ROUTE45", "v3:LAYOUT_MT_SILVER_MOUNTAIN_SIDE", "v3:LAYOUT_BLACKTHORN_CITY"]

ROCK = {0x068, 0x069, 0x06A, 0x06B, 0x06C, 0x06D, 0x070, 0x071, 0x072, 0x073, 0x075, 0x078, 0x079, 0x07A, 0x07B,
        0x07C, 0x07D, 0x080, 0x081, 0x082, 0x088, 0x08A, 0x090, 0x092, 0x0A7, 0x0B2, 0x0B3, 0x0BA, 0x0BB, 0x15F,
        0x296, 0x297, 0x2AF, 0x0B7, 0x09F, 0x08D, 0x2A7, 0x29F, 0x22A, 0x22B, 0x003, 0x0C2}
SAND = {0x0D0, 0x0D1, 0x0D2, 0x0D8, 0x0D9, 0x0DA, 0x0E0, 0x0E1, 0x0E2, 0x0FE, 0x0FF, 0x106, 0x107, 0x28F,
        0x0BD, 0x0BE, 0x0BF, 0x0C5, 0x0C7, 0x0CD, 0x0CE, 0x0CF}
GREEN = {0x000, 0x001, 0x004, 0x008, 0x009, 0x00E, 0x00F, 0x016, 0x017}
GRASS = {0x00D, 0x00B, 0x00C}
STAIR = {0x089, 0x091}
LEDGE = {0x08F, 0x0B8, 0x0B9, 0x0B0, 0x0B1, 0x087, 0x083}
DEADTREE = {0x2A8, 0x2A9, 0x2B0, 0x2B1, 0x2B8, 0x2B9}
CAVE = {0x0A9}
TREE = set(range(0x012, 0x026)) | {0x005}


def cls(mid):
    if mid in ROCK: return "#"
    if mid in SAND: return "."
    if mid in GREEN: return "."
    if mid in GRASS: return "g"
    if mid in STAIR: return "S"
    if mid in LEDGE: return "L"
    if mid in DEADTREE: return "d"
    if mid in CAVE: return "D"
    if mid in TREE: return "T"
    return "?"


# collision / elevation written for each class
ATTR = {"#": (1, 0), ".": (0, 3), ",": (0, 3), "g": (0, 3), "S": (0, 3), "L": (1, 0), "d": None, "D": (0, 3),
        "T": (1, 0)}


def attr_for(mid):
    c = cls(mid)
    if c == "d":
        return (0, 3) if mid in (0x2A8, 0x2A9) else (1, 0)
    return ATTR[c]


class Index:
    def __init__(self, sources=SOURCES):
        self.k9 = defaultdict(set)
        self.k5 = defaultdict(set)
        self.hits = defaultdict(lambda: defaultdict(int))
        for lid in sources:
            l = kit.vanilla_layouts()[lid]
            C = [[cls(l.blocks[y * l.W + x] & 0x3FF) for x in range(l.W)] for y in range(l.H)]
            g = lambda x, y: C[y][x] if 0 <= x < l.W and 0 <= y < l.H else "#"
            for y in range(l.H):
                for x in range(l.W):
                    mid = l.blocks[y * l.W + x] & 0x3FF
                    self.k9[key9(g, x, y)].add(mid)
                    self.k5[key5(g, x, y)].add(mid)
                    self.hits[key9(g, x, y)][mid] += 1


def key9(g, x, y):
    return "".join(g(x + a, y + b) for b in (-1, 0, 1) for a in (-1, 0, 1))


def key5(g, x, y):
    return g(x, y - 1) + g(x - 1, y) + g(x, y) + g(x + 1, y) + g(x, y + 1)


CLASS_IDS = {"#": ROCK, ".": SAND | GREEN, ",": GREEN, "g": GRASS, "S": STAIR, "L": LEDGE, "d": DEADTREE, "D": CAVE, "T": TREE}
_IDX = None


def index():
    global _IDX
    if _IDX is None:
        _IDX = Index()
    return _IDX


def norm(rows):
    return [r.replace(",", ".") for r in rows]


def domains(rows, fixed=None, loose=()):
    """rows: list of strings (class chars). fixed {(x,y): id}. loose: cells allowed the 5-neighbour key.
    Returns (dom, bad) where bad lists cells whose neighbourhood vanilla never has."""
    I = index()
    rows = norm(rows)
    H, W = len(rows), len(rows[0])
    g = lambda x, y: rows[y][x] if 0 <= x < W and 0 <= y < H else "#"
    dom, bad = {}, []
    fixed = fixed or {}
    for y in range(H):
        for x in range(W):
            if (x, y) in fixed:
                dom[(x, y)] = {fixed[(x, y)]}
                continue
            d = I.k9.get(key9(g, x, y))
            if not d and (x, y) in loose:
                d = I.k5.get(key5(g, x, y))
            if not d:
                bad.append((x, y))
                d = CLASS_IDS[rows[y][x]]
            dom[(x, y)] = set(d)
    return dom, bad


_CW = None


def class_windows():
    """2x2 class windows vanilla contains (border padded with rock), across ALL layouts on the pair's primary
    whose ids are classifiable, plus the pair sources."""
    global _CW
    if _CW is None:
        s = set()
        for lid in SOURCES:
            l = kit.vanilla_layouts()[lid]
            g = lambda x, y: cls(l.blocks[y * l.W + x] & 0x3FF) if 0 <= x < l.W and 0 <= y < l.H else "#"
            for y in range(-1, l.H):
                for x in range(-1, l.W):
                    s.add(g(x, y) + g(x + 1, y) + g(x, y + 1) + g(x + 1, y + 1))
        _CW = s
    return _CW


def check2(rows):
    """design 2x2 class windows vanilla never has -> list of (x, y, window)."""
    rows = norm(rows)
    H, W = len(rows), len(rows[0])
    g = lambda x, y: rows[y][x] if 0 <= x < W and 0 <= y < H else "#"
    S = class_windows()
    out = []
    for y in range(-1, H):
        for x in range(-1, W):
            k = g(x, y) + g(x + 1, y) + g(x, y + 1) + g(x + 1, y + 1)
            if k not in S:
                out.append((x, y, k))
    return out


def fuzzy(rows, x, y, dist):
    """ids vanilla places at a cell whose 3x3 class key differs from the design's in at most `dist` cells
    (the centre class must match)."""
    I = index()
    rows = norm(rows)
    H, W = len(rows), len(rows[0])
    g = lambda a, b: rows[b][a] if 0 <= a < W and 0 <= b < H else "#"
    k = key9(g, x, y)
    if not hasattr(I, "keys9"):
        I.keys9 = list(I.k9.keys())
    out = set()
    for kk in I.keys9:
        if kk[4] != k[4]:
            continue
        d = 0
        for a, b in zip(kk, k):
            if a != b:
                d += 1
                if d > dist:
                    break
        if d <= dist:
            out |= I.k9[kk]
    return out
