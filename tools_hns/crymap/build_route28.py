#!/usr/bin/env python3
"""Rebuild Route 28 (LAYOUT_ROUTE28) in Crystal's shape (v2).  Crystal's 40x18 step grid (crylib.cry_fine) + 3 rows of mountain on top
(building border margin) -> 40x21 metatiles.  Pieces are chosen from the ORIGINAL HnS layouts' grammar:
  * trees   complete 2-wide / even-high tree groups (top 26/27, canopy 18-21/26-29, trunk row 34-37), single small tree (5) only for 1-wide gaps
  * ponds   421 422 423 / 416 417 418 / 616 432 617 exactly as the original Route 28 ponds (one light-water family)
  * ledges  176 135.. 177
  * rock, grass, sand, tall grass  per cell by an ICM over corpus statistics: candidate tiles of the right class, scored by how often the tile
    occurs for that 8-neighbour class signature in the original layouts, with any neighbour pair never seen in the originals heavily penalised
  * buildings (house + flower-bed row, Reception Gate + apron) copied verbatim from the pre-rebuild layout."""
import json, struct, sys, math
from collections import Counter, defaultdict
from pathlib import Path
import crylib as C, corpus as K, check_map_edges as CE
import validate_adjacency as V

ROOT = C.FR
C._AT = CE.Attrs()
OLD = [v for (v,) in struct.iter_unpack("<H", V.OLD28.read_bytes())]
OW = 67
PAD = 4
W, H = 40, 18 + PAD
HOUSE_DOOR = (7, 2 + PAD); GATE_DOOR = (33, 5 + PAD); SIGN = (34, 10 + PAD); ITEM = (25, 2 + PAD)   # v6: house one row up (door row y6, flower-bed row y7, plain grass y8 = Crystal's); sign on open grass so every neighbour pair is proven
PRIM = "gTileset_HnsJohtoNorthEast"; SEC = "gTileset_HnsViridianCity"

TREE = {18, 19, 20, 21, 26, 27, 28, 29, 30, 31, 34, 35, 36, 37, 5, 343, 554, 555, 723}
SAND = {208, 209, 210, 216, 217, 218, 224, 225, 226, 254, 262, 263, 211, 212, 213, 219, 220, 221, 227, 228, 229}
TALL = {11, 12, 13}


def corpus_layouts():
    out = []
    for l in K.layouts():
        if l["primary_tileset"] != PRIM or l["id"] == "LAYOUT_ROUTE28": continue
        raw = [v for (v,) in struct.iter_unpack("<H", (ROOT / l["blockdata_filepath"]).read_bytes())]
        out.append((l["width"], l["height"], raw, l["secondary_tileset"] == SEC))
    out.append((OW, 36, OLD, True))
    return out


LAYS = corpus_layouts()
ATTR_LAYOUT = {"primary_tileset": PRIM, "secondary_tileset": SEC}
# majority (collision, elevation) per id
CE_MAJ = defaultdict(Counter)
for Wl, Hl, raw, same in LAYS:
    if not same: continue
    for v in raw: CE_MAJ[v & 0x3FF][((v >> 10) & 3, v >> 12)] += 1
ce_of = lambda i: CE_MAJ[i].most_common(1)[0][0] if CE_MAJ[i] else (0, 3)
SOLID = lambda i: ce_of(i)[0] == 1


def cid(i):
    if i >= 640: return "BLD"
    a = C._AT.get(ATTR_LAYOUT, i); beh, terr = a & 0x1FF, (a >> 9) & 31
    if beh in C.SURF or terr in (2, 3): return "WATER"
    if beh in (0x38, 0x39, 0x3A, 0x3B): return "LEDGE"
    if i in TREE: return "TREE"
    if SOLID(i): return "ROCK" if (100 <= i <= 199 or i in (24, 25)) else "SOLID"
    if i in TALL: return "TALL"
    if i in SAND: return "SAND"
    return "OPEN"


# ---------------------------------------------------------------- corpus statistics
right, down = Counter(), Counter()
for Wl, Hl, raw, same in LAYS:
    ids = [v & 0x3FF for v in raw]
    for y in range(Hl):
        for x in range(Wl):
            a = ids[y * Wl + x]
            if x + 1 < Wl:
                b = ids[y * Wl + x + 1]
                if same or (a < 640 and b < 640): right[(a, b)] += 1
            if y + 1 < Hl:
                b = ids[(y + 1) * Wl + x]
                if same or (a < 640 and b < 640): down[(a, b)] += 1
NB8 = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]
NB4 = [(0, -1), (-1, 0), (1, 0), (0, 1)]
s8, s4, s0 = defaultdict(Counter), defaultdict(Counter), defaultdict(Counter)
tot = Counter()
for Wl, Hl, raw, same in LAYS:
    ids = [v & 0x3FF for v in raw]
    cls = [cid(i) for i in ids]
    for y in range(Hl):
        for x in range(Wl):
            i = ids[y * Wl + x]
            if i >= 640 and not same: continue
            c = cls[y * Wl + x]
            if c not in ("ROCK", "OPEN", "SAND", "TALL"): continue
            nb = lambda dx, dy: cls[(y + dy) * Wl + x + dx] if 0 <= x + dx < Wl and 0 <= y + dy < Hl else "OUT"
            s8[(c,) + tuple(nb(*d) for d in NB8)][i] += 1
            s4[(c,) + tuple(nb(*d) for d in NB4)][i] += 1
            s0[c][i] += 1
DOM = {c: [i for i, n in s0[c].items() if n >= (3 if c == "ROCK" else 25 if c == "OPEN" else 2) and i < 640] for c in s0}
DOM["OPEN"] = [0, 1, 8, 9]


def unary(c, sig8, sig4, t):
    n8 = s8.get((c,) + sig8)
    if n8 and sum(n8.values()) >= 2: return math.log((n8[t] + .05) / (sum(n8.values()) + 1))
    n4 = s4.get((c,) + sig4)
    if n4 and sum(n4.values()) >= 2: return math.log((n4[t] + .05) / (sum(n4.values()) + 1)) - 1.5
    n0 = s0[c]; return math.log((n0[t] + .05) / (sum(n0.values()) + 1)) - 4


def pack(i, ce=None):
    col, el = ce or ce_of(i)
    return i | (col << 10) | (el << 12)


# ---------------------------------------------------------------- plan grid
def plan():
    """v4: Crystal's visual-ledge-normalised class grid, cell for cell (crylib.cry_fine); ours has PAD extra mountain rows on top."""
    g, _ = C.cry_fine("Route28")
    P = [["rock"] * W for _ in range(H)]
    m = {"path": "sand", "grass": "grass", "tall": "tall", "water": "water", "tree": "tree", "rock": "rock", "door": "grass",
         "ice": "sand", "ledge": "ledge"}
    for y in range(18):
        for x in range(40): P[y + PAD][x] = m[g[y][x]]
    return P


BLD = {}
def _copy(ox0, oy0, ow, oh, nx0, ny0):
    for dy in range(oh):
        for dx in range(ow):
            v = OLD[(oy0 + dy) * OW + ox0 + dx]
            if (v & 0x3FF) == 2: v = 1 | (0 << 10) | (3 << 12)          # the old sign tile: ours is placed separately
            BLD[(nx0 + dx, ny0 + dy)] = v
# house: old (18..24, 5..10) = 5x4 house + flower-bed row + the original's own 1-cell ring; door index 1 of the 5 house columns
_copy(19, 6, 5, 5, HOUSE_DOOR[0] - 1, HOUSE_DOOR[1] - 3)
# gate: old (48..58, 6..14) = 9x7 building + sand apron row + ring; door index (4, 5)
_copy(49, 7, 9, 7, GATE_DOOR[0] - 4, GATE_DOOR[1] - 5)
for _k, _v in list(BLD.items()):          # v5: no shrubs drawn over the facade (715 = facade+shrub top, 723 = shrub bottom): plain facade 721 / 729 instead
    if (_v & 0x3FF) == 715: BLD[_k] = (_v & ~0x3FF) | 721
    elif (_v & 0x3FF) == 723: BLD[_k] = (_v & ~0x3FF) | 729
for _x in (29, 30, 31, 35, 36, 37): BLD.pop((_x, GATE_DOOR[1] + 1), None)   # 731 step slabs read green and the left bush is solid: Crystal has open gravel there   # building + door-step row only; the gravel apron comes from Crystal's grid


ALT = {}
# v5 hand-placed tiles (padded coordinates)
OVR = {
    (19, 5): 178, (19, 6): 114, (19, 7): 122,                       # flaw 1: the cliff block ends with a proper right edge + bottom-right corner at Crystal's wall end
    (29, 3): 124,
    (35, 10): 218, (35, 11): 226, (32, 11): 225, (33, 11): 225, (34, 11): 225,        # rough gravel right edge + bottom edge (one gravel family)
    (36, 10): 104, (37, 10): 105, (36, 11): 115, (37, 11): 113, (36, 12): 115, (36, 13): 115, (36, 14): 115, (36, 15): 115,     # east mass gets a real top edge under the facade
    (38, 3): 179, (38, 4): 115, (38, 5): 115, (38, 6): 115, (38, 7): 115, (38, 8): 115, (38, 9): 115,                       # clean cliff edge beside the facade
}
# hand-placed cliff pieces (padded coordinates): clean wall east of the house, proper bottom corners, gate side wall with end cap and inner corner
HAND = {(11, 3): 179, (11, 4): 112, (11, 5): 112, (11, 6): 112, (11, 7): 120, (18, 7): 122, (19, 7): 8,
        (38, 3): 179, (38, 4): 112, (38, 5): 112, (38, 6): 112, (38, 12): 186}


def trees(P):
    """tree cells -> complete trees.  Odd-high column runs grow into the mountain above (or below); then rectangle groups."""
    T = {(x, y) for y in range(H) for x in range(W) if P[y][x] == "tree"}

    def run_len(x, y):          # length of the vertical run through (x, y) if it were in T
        a = y
        while (x, a - 1) in T: a -= 1
        b = y
        while (x, b + 1) in T: b += 1
        return b - a + 1
    for y in range(H):
        x = 0
        while x < W:
            if (x, y) in T and (x - 1, y) not in T:
                x2 = x
                while (x2, y) in T: x2 += 1
                if (x2 - x) % 2 and any((xx, y + dy) in T for xx in range(x, x2) for dy in (-1, 1)):    # single-cell rows (5) never need to grow
                    for ox in (x2, x - 1):
                        if 0 <= ox < W and P[y][ox] == "rock" and (ox, y) not in T and (ox, y) != ITEM and (ox, y) not in BLD and (ox, y) != SIGN:
                            T.add((ox, y)); P[y][ox] = "tree"; break
                x = x2
            else: x += 1
    ids = {}
    cov = set()
    for y in range(H):
        for x in range(W):
            if (x, y) not in T or (x, y) in cov: continue
            run = 0
            while (x + run, y) in T and (x + run, y) not in cov: run += 1
            best = None
            for w in range(run - run % 2, 1, -2):
                h = 0
                while all((x + j, y + h) in T and (x + j, y + h) not in cov for j in range(w)) and True: h += 1
                h -= h % 2
                if h >= 2:
                    sc = w * h
                    if best is None or sc > best[0]: best = (sc, w, h)
            if not best:
                ids[(x, y)] = 5; cov.add((x, y)); continue          # 1-wide leftover: the small single-cell tree metatile
            _, w, h = best
            for i in range(h):
                for j in range(w):
                    e, L, R = j % 2 == 0, j == 0, j == w - 1
                    if i == 0: t = 26 if e else 27
                    elif i == h - 1: t = 34 if L else 35 if R else (36 if e else 37)
                    elif i % 2: t = 18 if L else 19 if R else (20 if e else 21)
                    else: t = 26 if L else 27 if R else (28 if e else 29)
                    ids[(x + j, y + i)] = t; cov.add((x + j, y + i))
                    if 0 < i < h - 1 and i % 2 == 0 and (L or R): ALT[(x + j, y + i)] = [t, 30 if L else 31]
                    elif not (L or R): ALT[(x + j, y + i)] = [t, t ^ 1 if t in (20, 21, 28, 29, 36, 37, 26, 27) else t]
    return ids


def main():
    P = plan()
    fixed = {}
    for (x, y) in BLD: P[y][x] = "bld"
    tid = trees(P)
    tid_singles = {c for c, t in tid.items() if t == 5}
    treecells = dict(tid)
    for (x, y), t in list(tid.items()):          # the crown fringe row above every tree top (14/15 over ground, 24/25 over rock, 11/12 over tall grass)
        if t in (26, 27) and (x, y - 1) not in tid and y > 0 and (x, y - 1) not in BLD and P[y - 1][x] in ("rock", "tall", "grass"):
            k = t - 26
            fixed[(x, y - 1)] = ((24 if P[y - 1][x] == "rock" else 11 if P[y - 1][x] == "tall" else 14) + k, None)
    for (x, y), v in BLD.items(): fixed[(x, y)] = (v & 0x3FF, ((v >> 10) & 3, v >> 12)); P[y][x] = "bld"
    for y in range(H):
        for x in range(W):
            if P[y][x] == "water":
                wt = lambda dx, dy: 0 <= x + dx < W and 0 <= y + dy < H and P[y + dy][x + dx] == "water"
                n, s, w_, e = not wt(0, -1), not wt(0, 1), not wt(-1, 0), not wt(1, 0)
                if n: t = 421 if w_ else 423 if e else 422
                elif s: t = 616 if w_ else 617 if e else 432
                else: t = 416 if w_ else 418 if e else 417
                fixed[(x, y)] = (t, (0, 1))
            elif P[y][x] == "ledge":
                L_ = lambda dx, dy: P[y + dy][x + dx] == "ledge"
                lc = not L_(-1, 0); rc = not L_(1, 0)
                if L_(0, -1) and L_(1, 0): t = 141                 # L corner: vertical run above, horizontal run to the right
                elif L_(0, 1) and not L_(0, -1): t = 131           # top of the vertical run
                elif lc and rc: t = 176
                else: t = 176 if lc else 177 if rc else 135
                fixed[(x, y)] = (t, (1, 0))
    fixed[SIGN] = (2, (1, 0)); P[SIGN[1]][SIGN[0]] = "sign"
    for (cx, cy), t in (((36, 10), 112), ((36, 11), 112), ((37, 10), 113), ((37, 11), 113)): fixed[(cx, cy)] = (t, None)   # clean east cliff wall beside the gate steps (the right bush flank would be a lone solid cell on rock)
    for (cx, cy), t in OVR.items(): fixed[(cx, cy)] = (t, None)
    fixed[(17, 11)] = (216, None)                         # Crystal's one-cell gravel gap between the two ledge runs of the north L ledge
    # class grid for signatures
    CL = {"rock": "ROCK", "grass": "OPEN", "sand": "SAND", "tall": "TALL", "water": "WATER", "tree": "TREE", "ledge": "LEDGE", "bld": "BLD", "sign": "SOLID"}
    cg = [[CL[P[y][x]] for x in range(W)] for y in range(H)]
    for (x, y), (t, ce) in fixed.items():
        if P[y][x] == "bld" and t < 640: cg[y][x] = cid(t)
    for (x, y) in tid: cg[y][x] = "TREE"
    cells = [(x, y) for y in range(H) for x in range(W) if (x, y) not in fixed]  # incl. tree cells (own candidate lists)
    chosen = {}
    cand = {}
    for (x, y) in cells:
        c = cg[y][x]
        if (x, y) in treecells:
            cand[(x, y)] = [(t, 0.0) for t in ALT.get((x, y), [treecells[(x, y)]])]; chosen[(x, y)] = cand[(x, y)][0][0]; continue
        nb = lambda dx, dy: cg[y + dy][x + dx] if 0 <= x + dx < W and 0 <= y + dy < H else "OUT"
        sig8 = tuple(nb(*d) for d in NB8); sig4 = tuple(nb(*d) for d in NB4)
        dom = DOM[c] if c != "ROCK" else sorted(i for i in s0["ROCK"] if i < 640 and cid(i) == "ROCK")
        if c == "ROCK" and all(v in ("ROCK", "OUT") for v in sig8):          # deep interior: only the common interior fills, no stray cliff edges
            n8 = s8[(c,) + sig8]; tot8 = sum(n8.values()) or 1
            dom = [t for t, n in n8.items() if n / tot8 >= 0.08] or [113]
        cand[(x, y)] = [(t, max(unary(c, sig8, sig4, t), -9.0) if c != "ROCK" else max(unary(c, sig8, sig4, t), -9.0)) for t in dom]
        chosen[(x, y)] = max(cand[(x, y)], key=lambda p: p[1])[0]
    get = lambda x, y: (fixed[(x, y)][0] if (x, y) in fixed else chosen[(x, y)]) if 0 <= x < W and 0 <= y < H else None
    PEN = 7.0
    import random
    rng = random.Random(28)

    def score(x, y, t, u):
        sc = u
        for dx, dy, tab, side in ((1, 0, right, 0), (-1, 0, right, 1), (0, 1, down, 0), (0, -1, down, 1)):
            n = get(x + dx, y + dy)
            if n is None: continue
            if ((t, n) if side == 0 else (n, t)) not in tab: sc -= PEN
        return sc
    NS = 400
    for sweep in range(NS):
        T = max(0.05, 2.5 * (1 - sweep / (NS * 0.8)))
        order = cells[:]; rng.shuffle(order)
        for (x, y) in order:
            cs = cand[(x, y)]
            if len(cs) < 2: continue
            cur = chosen[(x, y)]
            curu = next(u for t, u in cs if t == cur)
            sc0 = score(x, y, cur, curu)
            t, u = cs[rng.randrange(len(cs))]
            if t == cur: continue
            d = score(x, y, t, u) - sc0
            if d >= 0 or rng.random() < math.exp(d / T): chosen[(x, y)] = t
    # ---- repair pass: ground cells (rock/grass/sand/tall) that still sit in an unseen pair may switch to ANY ground tile of the corpus
    ground = sorted({i for i in set(s0["ROCK"]) | set(s0["OPEN"]) | set(s0["SAND"]) | set(s0["TALL"]) if i < 640})
    ground = [t for t in ground if cid(t) in ("ROCK", "OPEN", "SAND", "TALL")]
    cur = {}
    for y in range(H):
        for x in range(W):
            cur[(x, y)] = fixed[(x, y)][0] if (x, y) in fixed else chosen[(x, y)]
    def bad(x, y, t):
        n = 0
        for dx, dy, tab, side in ((1, 0, right, 0), (-1, 0, right, 1), (0, 1, down, 0), (0, -1, down, 1)):
            q = cur.get((x + dx, y + dy))
            if q is None: continue
            if ((t, q) if side == 0 else (q, t)) not in tab: n += 1
        return n
    for rnd in range(12):
        moved = 0
        for (x, y) in cells:
            if (x, y) in treecells: continue
            t0 = cur[(x, y)]
            if bad(x, y, t0) == 0: continue
            c0 = cg[y][x]
            best = (bad(x, y, t0) * 10, t0)
            for t in ground:
                sc = bad(x, y, t) * 10 + (0 if cid(t) == c0 else 4) + (0 if t in DOM.get(cid(t), ()) else 1)
                if sc < best[0]: best = (sc, t)
            if best[1] != t0: cur[(x, y)] = best[1]; chosen[(x, y)] = best[1]; moved += 1
        if not moved: break

    # ---------------------------------------------------------------- v6 hand composition {y: {x: metatile}} (layout coordinates, applied over the ICM result).
    # Every cliff / ledge / tree / gravel pair below was chosen from adjacencies that occur in the ORIGINAL layouts (validate_adjacency.py is the gate):
    #   house : the old Route 28 house walls, face band above it, 112/179/120 wall on its right, 178/117/125/114/122 stair + 4 flowers + 231 fence on its left
    #   gate  : east wall 124 / 113 / 179 / 112 exactly as the old gate's east side (x58 column), apron = 216 217 218 / 224 225 226 (old gravel family)
    #   ledge gaps: 177 | grass | 176 177 (end caps both sides); trees under the gate apron removed (user ruling); hedge row 4/5 + 554/555 crown rows
    V6 = {
        2: {2: 178, 3: 124, 4: 124, 5: 124, 6: 124, 11: 124, 12: 125},
        3: {2: 117, 3: 178, 4: 124, 5: 124, 12: 124, 13: 124, 14: 125, 27: 178, 28: 124, 38: 124, 39: 124},
        4: {0: 124, 1: 124, 2: 125, 3: 117, 4: 178, 5: 124, 27: 117, 28: 124, 38: 124, 39: 124},
        5: {0: 124, 1: 124, 2: 124, 3: 125, 4: 114, 5: 4, 38: 113},
        6: {0: 121, 1: 121, 2: 121, 3: 121, 4: 122, 5: 231, 23: 4, 25: 4, 38: 179},
        7: {4: 1, 38: 112},
        8: {11: 0, 12: 9, 15: 9, 16: 1, 17: 1, 20: 1, 21: 1, 26: 26, 27: 27, 38: 112},
        9: {14: 4, 20: 554, 21: 555, 24: 18, 25: 21, 38: 112},
        10: {0: 26, 16: 9, 18: 9, 20: 26, 21: 27, 23: 27, 24: 26, 25: 27, 26: 26, 28: 8, 29: 216, 36: 112, 37: 113},
        11: {17: 8, 20: 34, 21: 37, 22: 36, 28: 8, 29: 224, 30: 225, 31: 225, 36: 112},
        12: {0: 30, 6: 0, 10: 9, 29: 9, 30: 8, 31: 9, 32: 8, 33: 9, 34: 8, 35: 9, 36: 112},
        13: {24: 9, 30: 8, 32: 177, 33: 8, 34: 1, 35: 8, 36: 112},
        14: {3: 31, 14: 9, 30: 8, 31: 9, 32: 8, 33: 8, 35: 1, 36: 112},
        15: {30: 9, 31: 8, 32: 9, 33: 8, 34: 0, 35: 8, 36: 112},
        16: {17: 31},
        17: {2: 1},
        18: {14: 0},
        19: {15: 8, 16: 9},
    }
    out = [0] * (W * H)
    for y in range(H):
        for x in range(W):
            if (x, y) in fixed:
                t, ce = fixed[(x, y)]; out[y * W + x] = pack(t, ce)
            else:
                t = chosen[(x, y)]; out[y * W + x] = pack(t)
    for _y, _row in V6.items():
        for _x, _t in _row.items(): out[_y * W + _x] = pack(_t)
    # ---------------------------------------------------------------- v7 transplant composition (layout coordinates, applied over V6).  v6's invented cliff pieces around the house and the gate
    # were rejected; v7 uses only structures that exist in the pre-rebuild Route 28 (OLD28) / the original layouts, joined with metatile pairs that occur there:
    #   house (x0-14, y0-7): OLD28 alcove (x14-24, y3-10 -> here x1-11, y0-7): 124 face band above the roof (3 rows) and flanking the roof's left side, the right wall 179/112/112/120
    #     (OLD28 x24 y7-10 = here x11 y4-7), flower+fence garden beside the house; the band's bottom-right end is the OLD28 blob staircase 179/115 ("/" diagonal, OLD28 x24-26 y5-7 extended
    #     up to the map top); left of the house the face runs to the map edge and ends on the hedge row (flowers 4 only where the crown fringe 15 below needs a tile that can sit above it)
    #   gate  : OLD28 wall stub 178 / 117 / 122 beside the roof (OLD28 x46 y7-13 wall shape, shortened to the three blocked cells Crystal has), hedge below it; the plateau face under the
    #     plateau (x19-25, y5-6) ends in the 117/122 wall corner and the 125/178/122 end cap exactly as in Mt Silver Outside / Route 42; plateau 113 over the tree crown fringe (OLD28 x36-39 y5-6 idiom)
    #   sign  : (30,12) under the apron's left half (pair 225 -> 2 touches the gate apron tile only); old sign cell (34,14) becomes grass; (19,16) 31 = right half of the 26/31 tree top, the one
    #     tree half that may sit left of the pond corner 421
    V7 = {
        0: {0: 124, 1: 124, 2: 124, 3: 124, 4: 124, 5: 124, 6: 124, 7: 124, 8: 124, 9: 124, 10: 124, 11: 124, 12: 124, 13: 124, 14: 124, 15: 179, 16: 115},
        1: {0: 124, 1: 124, 2: 124, 3: 124, 4: 124, 5: 124, 6: 124, 7: 124, 8: 124, 9: 124, 10: 124, 11: 124, 12: 124, 13: 124, 14: 179, 15: 115},
        2: {0: 124, 1: 124, 2: 124, 12: 124, 13: 179, 14: 115},
        3: {0: 124, 1: 124, 2: 124, 3: 124, 12: 179, 13: 115, 14: 113, 27: 113, 28: 178},
        4: {2: 124, 3: 124, 4: 124, 12: 115, 27: 113, 28: 117},
        5: {0: 5, 1: 5, 2: 5, 3: 5, 4: 5, 20: 124, 21: 124, 22: 124, 23: 124, 24: 125, 25: 178, 28: 122},
        6: {0: 5, 1: 4, 2: 5, 3: 4, 4: 5, 19: 117, 20: 121, 21: 121, 22: 121, 23: 121, 24: 121, 25: 122},
        12: {29: 8, 30: 2, 31: 8},
        14: {34: 9},
        16: {19: 31},
    }
    for _y, _row in V7.items():
        for _x, _t in _row.items(): out[_y * W + _x] = pack(_t)
    # v8 user rulings: (1) sign one cell lower, at (30,13), in the grass gap between the two ledge runs on row 13 (pairs 177|2 and 2|176 are unseen by design; (30,12) back to grass);
    # (2) one cell of the ledge south of the house, (7,9), becomes grass so the house can be walked back up to; the shortened run is re-capped with 177 (6,9) and 176 (8,9), the same cap pair as the row 13 ledge gap
    # v8 user ruling (gate right): the band over (38-39,4) turns into the wall right at the roof's end: a two-cell 179 diagonal at (38,5)-(38,6) under the 124 band (pairs 124|179, 179|179, 706|179, 179|113, 179 over 112 all proven), wall 112 from (38,7) down; was a plain 113 cell and one 179
    V8 = {5: {38: 179}, 6: {38: 179}, 9: {6: 177, 7: 8, 8: 176}, 12: {30: 0}, 13: {30: 2}}
    for _y, _row in V8.items():
        for _x, _t in _row.items(): out[_y * W + _x] = pack(_t)
    # v9 user pick (circle B1, OLD28 solution): the east wall moves from x36 to x38 so it starts beside the building's right column (730) as in the old layout, and the freed strip x36-37 rows 10-15
    # is filled with two complete 2-wide pines, each with its crown tile above it as everywhere in the originals (14/15 crown over 26/27 over 34/35, twice: crowns at rows 10 and 13, trunks end at rows 12 and 15; v9's stack began at row 10 directly under the building with no crown tile = cut-off tree, rejected; check_art_vs_collision.py now has the TREE TOP CUT rule).  The 4 crown cells (36-37,10) and (36-37,13) are the walkable crown-fringe tiles 14/15.  Bottom edge row 16: 105 105 then the 186 corner.
    # unseen pairs: only the facade over crown pairs 729|14 and 730|15 (replace 729|112, 730|113); 226|26 at the apron edge is proven
    V9 = {10: {36: 14, 37: 15, 38: 112}, 11: {36: 26, 37: 27, 38: 112}, 12: {36: 34, 37: 35, 38: 112}, 13: {36: 14, 37: 15, 38: 112}, 14: {36: 26, 37: 27, 38: 112}, 15: {36: 34, 37: 35, 38: 112}, 16: {36: 105, 37: 105, 38: 186}}
    for _y, _row in V9.items():
        for _x, _t in _row.items(): out[_y * W + _x] = pack(_t)
    (ROOT / "data/layouts/Route28/map.bin").write_bytes(struct.pack("<%dH" % (W * H), *out))
    lj = json.loads((ROOT / "data/layouts/layouts.json").read_text())
    for l in lj["layouts"]:
        if l.get("id") == "LAYOUT_ROUTE28": l["width"], l["height"] = W, H
    (ROOT / "data/layouts/layouts.json").write_text(json.dumps(lj, indent=2) + "\n")
    fl = V.flags("LAYOUT_ROUTE28", [v & 0x3FF for v in out])
    print("wrote %dx%d, ICM sweeps %d, unseen pairs %d" % (W, H, sweep + 1, len(fl)))
    for f in fl[:40]: print(" flag", f)


main()
