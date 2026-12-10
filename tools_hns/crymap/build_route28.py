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
HOUSE_DOOR = (7, 3 + PAD); GATE_DOOR = (33, 5 + PAD); SIGN = (28, 6 + PAD); ITEM = (25, 2 + PAD)
PRIM = "gTileset_HnsJohtoNorthEast"; SEC = "gTileset_HnsViridianCity"

TREE = {18, 19, 20, 21, 26, 27, 28, 29, 30, 31, 34, 35, 36, 37, 5, 343, 554, 555, 723}
SAND = {208, 209, 210, 216, 217, 218, 224, 225, 226, 254, 262, 263}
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
    g, _ = C.cry_fine("Route28")
    g = [r[:] for r in g]
    for y in range(17):
        for x in range(40):
            if g[y][x] == "ledge" and g[y + 1][x] in ("tree", "rock"): g[y][x] = "grass"; g[y + 1][x] = "ledge2"
    P = [["rock"] * W for _ in range(H)]
    m = {"path": "sand", "grass": "grass", "tall": "tall", "water": "water", "tree": "tree", "rock": "rock", "ledge2": "ledge", "door": "grass",
         "ice": "sand", "ledge": "grass"}
    for y in range(18):
        for x in range(40): P[y + PAD][x] = m[g[y][x]]
    P[ITEM[1]][ITEM[0]] = "grass"
    for x in range(4, 10):          # the ledge under the house sits one row lower: the flower-bed row needs plain ground below it
        y = 5 + PAD
        if P[y][x] == "ledge" and P[y + 1][x] in ("tall", "grass"): P[y][x] = "grass"; P[y + 1][x] = "ledge"
    # small path bits -> grass
    seen = set()
    for y in range(H):
        for x in range(W):
            if P[y][x] == "sand" and (x, y) not in seen:
                comp, st = [], [(x, y)]; seen.add((x, y))
                while st:
                    a, b = st.pop(); comp.append((a, b))
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        n = (a + dx, b + dy)
                        if 0 <= n[0] < W and 0 <= n[1] < H and n not in seen and P[n[1]][n[0]] == "sand": seen.add(n); st.append(n)
                if len(comp) < 6:
                    for a, b in comp: P[b][a] = "grass"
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
_copy(49, 7, 9, 8, GATE_DOOR[0] - 4, GATE_DOOR[1] - 5)


ALT = {}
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
                if (x2 - x) % 2:
                    for ox in (x2, x - 1):
                        if 0 <= ox < W and P[y][ox] in ("rock", "grass", "tall") and (ox, y) not in T and (ox, y) != ITEM and (ox, y) not in BLD and (ox, y) != SIGN:
                            T.add((ox, y)); P[y][ox] = "tree"; break
                x = x2
            else: x += 1
    for x in range(W):
        y = 0
        while y < H:
            if (x, y) in T and (x, y - 1) not in T:
                y2 = y
                while (x, y2) in T: y2 += 1
                if (y2 - y) % 2:
                    opts = []
                    if y > 0: opts.append((x, y - 1, "rock"))
                    if y2 < H: opts.append((x, y2, "rock"))
                    if y2 < H: opts.append((x, y2, "open"))
                    if y > 0: opts.append((x, y - 1, "open"))
                    for ox, oy, kind in opts:
                        ok = P[oy][ox] == "rock" if kind == "rock" else P[oy][ox] in ("grass", "tall")
                        if not ok or (ox, oy) in T or (ox, oy) == ITEM: continue
                        T.add((ox, oy))
                        if run_len(ox, oy) % 2 == 0: P[oy][ox] = "tree"; break
                        T.discard((ox, oy))
                y = y2
            else: y += 1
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
                P[y][x] = "grass"; cov.add((x, y)); continue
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
    for x in range(W):                                   # the path sand outside the gate apron becomes grass (the apron carries its own sand block)
        for y in range(H):
            if P[y][x] == "sand": P[y][x] = "grass"
    for x in range(32, 36):                              # one clear row under the apron, trees 2 high under it
        for y in (12, 13): P[y][x] = "grass"
    for x in (18, 19):                                   # no tree stack hard against the pond's west rim
        for y in (16, 17): P[y][x] = "grass"
    # ---- round 2 hand edits to the plan (coordinates are padded-layout tiles)
    for x in range(0, 6):                                # crown band behind the west trees sits on the same row as the house's cliff band (row 3)
        P[6][x] = "grass"; P[4][x] = "tree"; P[5][x] = "tree"
    for y in (9, 10):                                    # the tree row under the cliff stops short of both cliff corners
        for x in (10, 11, 18, 19): P[y][x] = "grass"
    for y in (6, 7, 8, 9): P[y][28] = "grass"            # no one-wide filler column beside the gate
    for (x, y) in ((8, 12), (9, 12), (8, 13), (9, 13)): P[y][x] = "grass"   # small tree jammed under the ledge cap
    for x in (15, 16): P[11][x] = "grass"                # ledges never sit directly under a trunk
    for x in (27, 28, 29, 31): P[13][x] = "grass"
    for x in (28, 29, 30): P[13][x] = "ledge"
    for y in range(16, 20):                              # the pond becomes a plain rectangle: Crystal's L needs an inner rim corner the tileset does not have
        for x in range(20, 28): P[y][x] = "water"
    tid = trees(P)
    treecells = dict(tid)
    for (x, y), t in list(tid.items()):          # the crown fringe row above every tree top (14/15 over ground, 24/25 over rock, 11/12 over tall grass)
        if t in (26, 27) and (x, y - 1) not in tid and y > 0 and (x, y - 1) not in BLD:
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
                lc = P[y][x - 1] != "ledge"; rc = P[y][x + 1] != "ledge"
                fixed[(x, y)] = (176 if lc and not rc else 177 if rc and not lc else 135, (1, 0))
    for (x, y), t in HAND.items(): fixed[(x, y)] = (t, None)
    fixed[SIGN] = (2, (1, 0)); P[SIGN[1]][SIGN[0]] = "sign"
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
    out = [0] * (W * H)
    for y in range(H):
        for x in range(W):
            if (x, y) in fixed:
                t, ce = fixed[(x, y)]; out[y * W + x] = pack(t, ce)
            else:
                t = chosen[(x, y)]; out[y * W + x] = pack(t)
    (ROOT / "data/layouts/Route28/map.bin").write_bytes(struct.pack("<%dH" % (W * H), *out))
    lj = json.loads((ROOT / "data/layouts/layouts.json").read_text())
    for l in lj["layouts"]:
        if l.get("id") == "LAYOUT_ROUTE28": l["width"], l["height"] = W, H
    (ROOT / "data/layouts/layouts.json").write_text(json.dumps(lj, indent=2) + "\n")
    fl = V.flags("LAYOUT_ROUTE28", [v & 0x3FF for v in out])
    print("wrote %dx%d, ICM sweeps %d, unseen pairs %d" % (W, H, sweep + 1, len(fl)))
    for f in fl[:40]: print(" flag", f)


main()
