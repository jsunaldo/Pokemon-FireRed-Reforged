"""Raikou's storm summit, round 2 (build_raikou4).

Design = an ASCII class map (raikou_v4/<design>.txt): # rock, . sand, , short grass, g tall grass, S stairs,
L jump ledge, d dead tree (2x3), D cave door. ctxdom turns each cell into the ids vanilla Route 45 /
MtSilver_MountainSide / Blackthorn City put at a cell with the same class neighbourhood; csolve then picks the
exact tiling (every 2x2 window vanilla) preferring vanilla continuations. Cells next to an undrawable spot are
widened to rock/sand/green (logged + marked on the debug render).

    python3 build_raikou4.py [design]       # writes layout + map.json, renders
"""
import json
import sys
import time
sys.path.insert(0, ".")
import lib
import csolve
import ctxdom as C
import rk
import tilesolve as T

NAME = "Route43_StormPlateau"
DESIGN = sys.argv[1] if len(sys.argv) > 1 else "d1"
RAIKOU = (16, 2)
DOOR = (19, 45)
BORDER = (0x071,) * 4
PREWIDEN = "--prewiden" in sys.argv


def load(design):
    rows = (lib.HERE / "raikou_v4" / f"{design}.txt").read_text().split()
    return rows


def door_stamp(x, y):
    """vanilla cave-mouth stamp (Route 45 / MtSilver): cap row + mouth row."""
    fx = {}
    for dx, mid in zip(range(-2, 3), (0x068, 0x069, 0x069, 0x069, 0x06A)):
        fx[(x + dx, y - 1)] = mid
    for dx, mid in zip(range(-2, 3), (0x078, 0x079, 0x0A9, 0x079, 0x07A)):
        fx[(x + dx, y)] = mid
    return fx


def solve(rows, fixed, log=print, cache=None):
    """levels per cell: 0 exact 3x3 class context, 1-3 fuzzy context (centre class kept), 4 any rock/sand/green id."""
    H, W = len(rows), len(rows[0])
    bad = C.check2(rows)
    if bad:
        raise SystemExit(f"design has 2x2 class windows vanilla never draws: {bad}")
    P = T.Pair(C.PAIR)
    U = C.ROCK | C.SAND | C.GREEN
    base, fb = C.domains(rows, fixed=fixed, loose={(x, y) for x in range(W) for y in range(H)})
    log(f"cells using class fallback: {len(fb)}")
    own = {c: set(d) for c, d in base.items()}
    level = {c: 0 for c in base}
    if cache and cache.exists():
        for k, v in json.loads(cache.read_text()).items():
            x, y = map(int, k.split(","))
            if (x, y) in level:
                level[(x, y)] = v
    memo = {}

    def dom_at(c):
        lv = level[c]
        x, y = c
        if c in fixed or lv == 0:
            return base[c]
        k = rows[y][x]
        if lv >= 4 and k in "#.,":
            return base[c] | U
        if lv >= 4 and k == "g":
            return base[c] | C.SAND | C.GREEN | C.GRASS
        key = (c, min(lv, 3))
        if key not in memo:
            memo[key] = base[c] | C.fuzzy(rows, x, y, min(lv, 3))
        return memo[key]

    def bump(cells, rad):
        n = 0
        for (cx, cy) in cells:
            for a in range(-rad, rad + 1):
                for b in range(-rad, rad + 1):
                    c = (cx + a, cy + b)
                    if c in level and c not in fixed and rows[c[1]][c[0]] not in "SLDd" and level[c] < 4:
                        level[c] += 1; n += 1
        return n

    wt = lambda x, y, v: 8 if v in own[(x, y)] else 0
    rep = {}
    for it in range(400):
        dom = {c: dom_at(c) for c in base}
        try:
            ids = None
            for seed in range(6):
                try:
                    ids = csolve.solve(P, W, H, dom, BORDER, max_nodes=250, weight=wt, log=log,
                                       seed=seed, noise=0.0 if seed == 0 else 1.5)
                    break
                except csolve.Unsat as e:
                    if e.cells:
                        raise
            if ids is None:
                raise csolve.Unsat("dfs restarts exhausted")
            break
        except csolve.Unsat as e:
            cells = list(e.cells)
            if not cells:
                bd = [c for c in base if c not in fixed and rows[c[1]][c[0]] in "#.,g" and any(
                    0 <= c[0] + a < W and 0 <= c[1] + b < H and rows[c[1] + b][c[0] + a] != rows[c[1]][c[0]]
                    for a in (-1, 0, 1) for b in (-1, 0, 1))]
                n = bump(bd, 0)
                log(f"  it {it}: {e}; bumped {n} boundary cells")
                if not n:
                    raise SystemExit("no tiling")
                continue
            r = rep[cells[0]] = rep.get(cells[0], 0) + 1
            n = 0
            rad = 0
            while not n and rad < 10:
                n = bump(cells, rad)
                rad += 1
            log(f"  it {it}: wipe {cells[0]} rep {r} bumped {n} (rad {rad - 1})")
            if not n:
                raise SystemExit("stuck")
    else:
        raise SystemExit("no tiling")
    if cache:
        cache.write_text(json.dumps({f"{x},{y}": v for (x, y), v in level.items() if v}))
    widened = {c for c, v in level.items() if v >= 4}
    log(f"levels: " + str({k: sum(1 for v in level.values() if v == k) for k in range(5)}))
    return ids, widened


def blocks_of(ids, W, H):
    out = []
    for y in range(H):
        for x in range(W):
            mid = ids[(x, y)]
            if mid == 0x0A9:
                col, el = 0, 3
            else:
                col, el = C.attr_for(mid)
            out.append(lib.raw(mid, col, el))
    return out


def write(W, H, blocks):
    lid = lib.register_layout(NAME, W, H, *C.PAIR, blocks, BORDER)
    p = lib.ROOT / "data/maps" / NAME / "map.json"
    mj = json.loads(p.read_text())
    mj["layout"] = lid
    mj["weather"] = "WEATHER_RAIN_THUNDERSTORM"
    o = mj["object_events"][0]
    o["x"], o["y"], o["elevation"] = RAIKOU[0], RAIKOU[1], 3
    w = mj["warp_events"][0]
    w["x"], w["y"], w["elevation"] = DOOR[0], DOOR[1], 0
    p.write_text(json.dumps(mj, indent=2) + "\n")


if __name__ == "__main__":
    t = time.time()
    rows = load(DESIGN)
    H, W = len(rows), len(rows[0])
    fixed = {}
    ids, widened = solve(rows, fixed, cache=lib.HERE / 'raikou_v4' / f'{DESIGN}.levels.json')
    blocks = blocks_of(ids, W, H)
    out = lib.HERE / "raikou_v4" / f"{DESIGN}_debug.png"
    rk.render_blocks(C.PAIR, W, H, blocks, out, scale=2, labels=True,
                     marks=[(x, y, (255, 0, 0)) for x, y in widened])
    rk.render_blocks(C.PAIR, W, H, blocks, lib.HERE / "raikou_v4" / f"{DESIGN}.png", scale=1)
    if "--write" in sys.argv:
        write(W, H, blocks)
    print(f"done {time.time() - t:.1f}s")
