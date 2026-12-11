#!/usr/bin/env python3
"""Shared engine for build_route38.py / build_route39.py (Crystal-shaped rebuilds of the two HnS farmland routes).

Same approach as build_route28.py: an ASCII class plan taken from Crystal's step grid (cryplan.py), pieces chosen from the ORIGINAL HnS layouts' grammar.
  T  tree        -> complete 2-wide / even-high pine groups (top 26/27, canopy 18-21/26-29, trunk row 34-37); crown tile (14/15) above every top row,
                    fence above a tree top = the 214/215 fence-over-crown pair
  F  fence       -> tile chosen from 4-neighbour connectivity, learned from the original layouts (231 run, 236/237 corners down, 252/253 corners up, 244/245 line)
  L  ledge       -> 176 135 177 horizontal, 131/133 (left) or 132/134 (right) vertical, 141/142 corners
  .  sand path   ,  plain ground   ^  tall grass   -> per cell ICM over corpus adjacency statistics (candidates of the right class scored by how often
                    the tile occurs for that 8-neighbour class signature, unseen neighbour pairs heavily penalised)
  B  building / pre-placed tiles   -> copied verbatim from the pre-rebuild layout (tools_hns/crymap/orig/*.bin)
The corpus = every layout with primary gTileset_HnsJohtoGeneral except Route 38 / 39, plus the PRE-rebuild Route 38 / 39 (the only users of the Farmland secondary)."""
import json, math, random, struct
from collections import Counter, defaultdict
from pathlib import Path
import crylib as C, corpus as K, check_map_edges as CE

ROOT = C.FR
C._AT = CE.Attrs()
HERE = Path(__file__).resolve().parent
PRIM = "gTileset_HnsJohtoGeneral"
SEC = "gTileset_HnsRoute38Farmland"
ORIG = {n: [v for (v,) in struct.iter_unpack("<H", (HERE / "orig" / ("route%d_orig_map.bin" % n)).read_bytes())] for n in (38, 39)}
ORIG_W = {38: 52, 39: 40}
ORIG_H = {38: 50, 39: 54}

TREE = {18, 19, 20, 21, 26, 27, 28, 29, 30, 31, 34, 35, 36, 37, 5, 343, 554, 555, 723, 38, 39, 479, 438, 439, 46}
FENCE = {231, 236, 237, 238, 239, 244, 245, 246, 247, 252, 253, 214, 215}
SAND = {208, 209, 210, 216, 217, 218, 224, 225, 226, 254, 255, 262, 263, 211, 212, 213, 219, 220, 221, 227, 228, 229}
TALL = {11, 12, 13}
LEDGE_T = {131, 132, 133, 134, 135, 141, 142, 176, 177}
ATTR_LAYOUT = {"primary_tileset": PRIM, "secondary_tileset": SEC}


def corpus_layouts():
    out = []
    for l in K.layouts():
        if l["primary_tileset"] != PRIM or l["id"] in ("LAYOUT_ROUTE38", "LAYOUT_ROUTE39"): continue
        raw = [v for (v,) in struct.iter_unpack("<H", (ROOT / l["blockdata_filepath"]).read_bytes())]
        out.append((l["width"], l["height"], raw, l["secondary_tileset"] == SEC))
    for n in (38, 39): out.append((ORIG_W[n], ORIG_H[n], ORIG[n], True))
    return out


LAYS = corpus_layouts()
CE_MAJ = defaultdict(Counter)
for _w, _h, _raw, _same in LAYS:
    if not _same and False: continue
    for v in _raw: CE_MAJ[v & 0x3FF][((v >> 10) & 3, v >> 12)] += 1
ce_of = lambda i: CE_MAJ[i].most_common(1)[0][0] if CE_MAJ[i] else (0, 3)
SOLID = lambda i: ce_of(i)[0] == 1


def cid(i):
    if i >= 640: return "BLD"
    a = C._AT.get(ATTR_LAYOUT, i); beh, terr = a & 0x1FF, (a >> 9) & 31
    if beh in C.SURF or terr in (2, 3): return "WATER"
    if beh in (0x38, 0x39, 0x3A, 0x3B) or i in LEDGE_T: return "LEDGE"
    if i in FENCE: return "FENCE"
    if i in TREE: return "TREE"
    if SOLID(i): return "SOLID"
    if i in TALL: return "TALL"
    if i in SAND: return "SAND"
    return "OPEN"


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
for Wl, Hl, raw, same in LAYS:
    ids = [v & 0x3FF for v in raw]
    cls = [cid(i) for i in ids]
    for y in range(Hl):
        for x in range(Wl):
            i = ids[y * Wl + x]
            if i >= 640 and not same: continue
            c = cls[y * Wl + x]
            if c not in ("OPEN", "SAND", "TALL"): continue
            nb = lambda dx, dy: cls[(y + dy) * Wl + x + dx] if 0 <= x + dx < Wl and 0 <= y + dy < Hl else "OUT"
            s8[(c,) + tuple(nb(*d) for d in NB8)][i] += 1
            s4[(c,) + tuple(nb(*d) for d in NB4)][i] += 1
            s0[c][i] += 1
DOM = {c: [i for i, n in s0[c].items() if n >= (25 if c == "OPEN" else 2) and i < 640] for c in s0}
DOM["OPEN"] = [0, 1, 8, 9]
DOM["TALL"] = [13]
DOM["SAND"] = [208, 209, 210, 216, 217, 218, 224, 225, 226]          # the tan dotted family only (the light 211-229 and spotted 262/263 sands read as blotches)


def unary(c, sig8, sig4, t):
    n8 = s8.get((c,) + sig8)
    if n8 and sum(n8.values()) >= 2: return math.log((n8[t] + .05) / (sum(n8.values()) + 1))
    n4 = s4.get((c,) + sig4)
    if n4 and sum(n4.values()) >= 2: return math.log((n4[t] + .05) / (sum(n4.values()) + 1)) - 1.5
    n0 = s0[c]; return math.log((n0[t] + .05) / (sum(n0.values()) + 1)) - 4


def pack(i, ce=None):
    col, el = ce or ce_of(i)
    return i | (col << 10) | (el << 12)


def old_copy(which, ox0, oy0, ow, oh, nx0, ny0, tiles):
    """copy a rectangle of the pre-rebuild layout into `tiles` {(x,y): raw u16}"""
    for dy in range(oh):
        for dx in range(ow):
            tiles[(nx0 + dx, ny0 + dy)] = ORIG[which][(oy0 + dy) * ORIG_W[which] + ox0 + dx]


def tree_groups(P, W, H, blocked=()):
    """tree cells of the plan -> complete groups.  Columns are cut into vertical runs; neighbouring columns with the identical run (y0,y1) form one
    group (so a forest is never split into stacked groups).  A group must be an even number of columns wide and an even number of rows high."""
    T = {(x, y) for y in range(H) for x in range(W) if P[y][x] == "T"}
    runs = {}
    for x in range(W):
        y = 0
        while y < H:
            if (x, y) in T:
                y0 = y
                while y < H and (x, y) in T: y += 1
                runs[(x, y0)] = y - 1
            else: y += 1
    ids, left, done = {}, [], set()
    for (x, y0) in sorted(runs, key=lambda k: (k[1], k[0])):
        if (x, y0) in done: continue
        y1 = runs[(x, y0)]
        w = 1
        while runs.get((x + w, y0)) == y1 and (x + w, y0) not in done: w += 1
        h = y1 - y0 + 1
        if h % 2: raise SystemExit("odd tree height %d at x%d y%d-%d" % (h, x, y0, y1))
        spans = [w] if w % 2 == 0 else [w - 1, 1]
        if w % 2: raise SystemExit("odd tree width %d at x%d y%d" % (w, x, y0))
        for j in range(w): done.add((x + j, y0))
        for i in range(h):
            for j in range(w):
                e, L, R = j % 2 == 0, j == 0, j == w - 1
                if i == 0: t = 26 if e else 27
                elif i == h - 1: t = 34 if L else 35 if R else (36 if e else 37)
                elif i % 2: t = 18 if L else 19 if R else (20 if e else 21)
                else: t = 26 if L else 27 if R else (28 if e else 29)
                ids[(x + j, y0 + i)] = t
    return ids, left


def fence_tile(P, tid, x, y, W, H):
    g = lambda dx, dy: 0 <= x + dx < W and 0 <= y + dy < H and P[y + dy][x + dx] == "F"
    N, E, S, Wd = g(0, -1), g(1, 0), g(0, 1), g(-1, 0)
    below = tid.get((x, y + 1))
    if below in (26, 27) and (E or Wd) and not S and not N:           # fence run lying on a tree top: the fence-over-crown pair
        return 214 if below == 26 else 215
    key = (N, E, S, Wd)
    if N and S or (N and not (E or Wd)) or (S and not (E or Wd)): return 244 if x % 2 == 0 else 245
    if E and S and not N and not Wd: return 236
    if Wd and S and not N and not E: return 237
    if N and E and not S and not Wd: return 252
    if N and Wd and not S and not E: return 253
    if (E or Wd) and not (N or S): return 231
    if E and Wd: return 231
    return 231


def ledge_tile(P, x, y, W, H):
    g = lambda dx, dy: 0 <= x + dx < W and 0 <= y + dy < H and P[y + dy][x + dx] == "L"
    N, E, S, Wd = g(0, -1), g(1, 0), g(0, 1), g(-1, 0)
    if N and E and not S and not Wd: return 141
    if N and Wd and not S and not E: return 142
    if (N or S) and not (E or Wd):
        # which family: a corner at the bottom decides the side; walk down to find it
        yy = y
        while 0 <= yy + 1 < H and P[yy + 1][x] == "L": yy += 1
        right_side = 0 <= x - 1 < W and P[yy][x - 1] == "L"
        if not N: return 132 if right_side else 131
        return 134 if right_side else 133
    if not Wd and E: return 176
    if not E and Wd: return 177
    if E and Wd: return 135
    return 135


def run(cfg):
    """cfg: name, lid, W, H, plan (list of str), fixed {(x,y): (tile, (col,el) or None)} (placed verbatim), raw {(x,y): u16 copied tiles},
    hand {(x,y): tile}, sign_cells, seed. Returns (out list, flags)."""
    P = [list(r) for r in cfg["plan"]]
    W, H = cfg["W"], cfg["H"]
    assert len(P) == H and all(len(r) == W for r in P), (len(P), [len(r) for r in P])
    RAW = dict(cfg.get("raw", {}))
    fixed = {}
    for (x, y), v in RAW.items(): fixed[(x, y)] = (v & 0x3FF, ((v >> 10) & 3, v >> 12)); P[y][x] = "B"
    for k, (t, ce) in cfg.get("fixed", {}).items(): fixed[k] = (t, ce); P[k[1]][k[0]] = "B"
    tid, left = tree_groups(P, W, H)
    treecells = dict(tid)
    for (x, y), t in list(tid.items()):                                    # crown tile above every tree top row
        if t in (26, 27) and y > 0 and (x, y - 1) not in tid:
            above = P[y - 1][x]
            if above == "F": continue                                      # fence-over-crown pair handled by the fence tile
            if above == "B": continue
            if above == "L": raise SystemExit("ledge directly above tree top at %d,%d" % (x, y - 1))
            k = t - 26
            fixed[(x, y - 1)] = ((11 if above == "^" else 14) + k, None)
            P[y - 1][x] = "^" if above == "^" else "C"
    for y in range(H):
        for x in range(W):
            if P[y][x] == "F": fixed[(x, y)] = (fence_tile(P, tid, x, y, W, H), None)
            elif P[y][x] == "L": fixed[(x, y)] = (ledge_tile(P, x, y, W, H), (1, 0))
    for (x, y), t in cfg.get("hand", {}).items(): fixed[(x, y)] = (t, None)
    CL = {".": "SAND", ",": "OPEN", "^": "TALL", "T": "TREE", "F": "FENCE", "L": "LEDGE", "B": "BLD", "C": "OPEN", "S": "SOLID", "D": "OPEN", "#": "SOLID", "~": "WATER"}
    cg = [[CL[P[y][x]] for x in range(W)] for y in range(H)]
    for (x, y), (t, ce) in fixed.items():
        if t < 640 or True: cg[y][x] = cid(t)
    for (x, y), t in tid.items(): cg[y][x] = "TREE"
    cells = [(x, y) for y in range(H) for x in range(W) if (x, y) not in fixed]
    chosen, cand = {}, {}
    for (x, y) in cells:
        c = cg[y][x]
        if (x, y) in treecells:
            cand[(x, y)] = [(t, 0.0) for t in [treecells[(x, y)]]]; chosen[(x, y)] = treecells[(x, y)]; continue
        nb = lambda dx, dy: cg[y + dy][x + dx] if 0 <= x + dx < W and 0 <= y + dy < H else "OUT"
        sig8 = tuple(nb(*d) for d in NB8); sig4 = tuple(nb(*d) for d in NB4)
        dom = DOM[c]
        cand[(x, y)] = [(t, max(unary(c, sig8, sig4, t), -9.0)) for t in dom]
        chosen[(x, y)] = max(cand[(x, y)], key=lambda p: p[1])[0]
    get = lambda x, y: (fixed[(x, y)][0] if (x, y) in fixed else chosen[(x, y)]) if 0 <= x < W and 0 <= y < H else None
    PEN = 7.0
    rng = random.Random(cfg.get("seed", 38))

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
    ground = sorted(set(DOM["OPEN"]) | set(DOM["SAND"]) | set(DOM["TALL"]) | set(cfg.get("extra_ground", ())))
    cur = {}
    for y in range(H):
        for x in range(W): cur[(x, y)] = fixed[(x, y)][0] if (x, y) in fixed else chosen[(x, y)]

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
            else: out[y * W + x] = pack(chosen[(x, y)])
    for (x, y), v in RAW.items(): out[y * W + x] = v                       # copied tiles keep their own collision/elevation bits
    for (x, y), v in cfg.get("final", {}).items(): out[y * W + x] = v
    return out, left


def write(cfg, out):
    lid, W, H = cfg["lid"], cfg["W"], cfg["H"]
    lj = json.loads((ROOT / "data/layouts/layouts.json").read_text())
    l = next(l for l in lj["layouts"] if l.get("id") == lid)
    (ROOT / l["blockdata_filepath"]).write_bytes(struct.pack("<%dH" % (W * H), *out))
    if (l["width"], l["height"]) != (W, H):
        l["width"], l["height"] = W, H
        (ROOT / "data/layouts/layouts.json").write_text(json.dumps(lj, indent=2) + "\n")
    return flags(W, H, [v & 0x3FF for v in out])


def flags(W, H, ids):
    out = []
    for y in range(H):
        for x in range(W):
            a = ids[y * W + x]
            if x + 1 < W and (a, ids[y * W + x + 1]) not in right: out.append((x, y, "R", a, ids[y * W + x + 1]))
            if y + 1 < H and (a, ids[(y + 1) * W + x]) not in down: out.append((x, y, "D", a, ids[(y + 1) * W + x]))
    return out


def dump(name, out, W, tag=""):
    import crylib as C2
    from PIL import Image
    return C2.our_render(name)
