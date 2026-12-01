"""lns_ast.py - large-neighbourhood repair for SpaceAsteroid (after raikou_v4/lns.py).

Starts from a valid tiling (all void) and pulls it toward the design class map: for each off-class
cell, re-solve a square around it with cells inside limited to their DESIGN class, a ring around it
free (any class), and everything else frozen; widen until it solves; accept only if the number of
off-class cells drops. Every intermediate tiling satisfies the exact vanilla 2x2-window rule.

    python3 lns_ast.py [rounds]      # reads asteroid_mask.txt (+ asteroid_fixed.json), writes asteroid_ids.json
"""
import json
import os
import random
import sys
import time
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import actx  # noqa: E402
import tilesolve as T  # noqa: E402

PAIR = actx.PAIR
BORDER = (0x276,) * 4
WATER = set()
for m in range(0x280):
    if actx.cls(m) == "~" and m not in actx.BAD_WATER:
        WATER.add(m)
CLS = {"~": WATER, "#": actx.ROCK, ".": actx.DIRT, ",": actx.GRASS, "G": actx.GRAVEL, "T": actx.TREE,
       "=": actx.STAIR, "r": actx.DEBRIS}
U = set().union(*CLS.values())
RADII = [(1, 1), (2, 1), (2, 2), (3, 2), (4, 2)]
P = T.Pair(PAIR)
# keep only ids the pair actually knows (collision-1 water, vanilla-placed ids)
U = {m for m in U if m in P.use or m in P.attr}
for k in CLS:
    CLS[k] = CLS[k] & U


def load_rows(path=HERE / "asteroid_mask.txt"):
    rows = Path(path).read_text().splitlines()
    W = max(len(r) for r in rows)
    return [r.ljust(W).replace(" ", "~") for r in rows]


def on(rows, x, y, v):
    return v in CLS[rows[y][x]]


def offcells(rows, ids, fixed):
    return [(x, y) for (x, y), v in ids.items() if not on(rows, x, y, v) or ((x, y) in fixed and fixed[(x, y)] != v)]


def attempt(rows, ids, fixed, cx, cy, r, ring, max_nodes):
    Hh, W = len(rows), len(rows[0])
    dom = {}
    for (x, y), v in ids.items():
        d = max(abs(x - cx), abs(y - cy))
        if (x, y) in fixed and d <= r + ring:
            dom[(x, y)] = {fixed[(x, y)]}
        elif d <= r:
            dom[(x, y)] = set(CLS[rows[y][x]])
        elif d <= r + ring:
            dom[(x, y)] = U
        else:
            dom[(x, y)] = {v}

    def pref(c, v):
        x, y = c
        s = 100 if on(rows, x, y, v) else 0
        if v == ids[c]:
            s += 5
        s += min(P.use[v], 400) / 100.0
        return s
    try:
        return T.solve(P, W, Hh, dom, border=BORDER, pref=pref, max_nodes=max_nodes, log=lambda *a: None)
    except T.Fail:
        return None


def repair(rows, ids, fixed, rounds=3, seed=0, log=print, max_nodes=300):
    rnd = random.Random(seed)
    for rd in range(rounds):
        off = offcells(rows, ids, fixed)
        log(f"round {rd}: {len(off)} off-class")
        if not off:
            break
        rnd.shuffle(off)
        for (cx, cy) in off:
            if on(rows, cx, cy, ids[(cx, cy)]) and not ((cx, cy) in fixed and fixed[(cx, cy)] != ids[(cx, cy)]):
                continue
            before = len(offcells(rows, ids, fixed))
            for r, ring in RADII:
                new = attempt(rows, ids, fixed, cx, cy, r, ring, max_nodes)
                if new is not None and len(offcells(rows, new, fixed)) < before:
                    ids = new
                    break
        log(f"  -> {len(offcells(rows, ids, fixed))} off-class")
    return ids


def main():
    rows = load_rows()
    Hh, W = len(rows), len(rows[0])
    fp = HERE / "asteroid_fixed.json"
    fixed = {tuple(map(int, k.split(","))): int(v, 16) for k, v in json.loads(fp.read_text()).items()} if fp.exists() else {}
    sp = HERE / "asteroid_ids.json"
    if os.environ.get("START") == "prev" and sp.exists():
        ids = {tuple(map(int, k.split(","))): v for k, v in json.loads(sp.read_text()).items()}
    else:
        ids = {(x, y): 0x12B for x in range(W) for y in range(Hh)}
    t = time.time()
    ids = repair(rows, ids, fixed, rounds=int(sys.argv[1]) if len(sys.argv) > 1 else 3)
    print(f"repair {time.time() - t:.0f}s")
    sp.write_text(json.dumps({f"{x},{y}": v for (x, y), v in ids.items()}))
    off = set(offcells(rows, ids, fixed))
    for y in range(Hh):
        print("".join(("*" if (x, y) in off else actx.cls(ids[(x, y)])) for x in range(W)).replace("~", " ") + "|")


if __name__ == "__main__":
    main()
