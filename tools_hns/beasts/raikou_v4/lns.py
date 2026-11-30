"""Large-neighbourhood repair: start from a valid tiling (soft solve) and pull it toward the design class map.
For each off-class cell, re-solve a square around it with every cell limited to its DESIGN class (stamps fixed,
outside the square frozen); widen the square (and free a 1-cell ring) until it solves. Accept only improvements.
Every intermediate tiling is a full exact 2x2-vanilla tiling."""
import sys, os, json, time, random; sys.path.insert(0, "."); sys.path.insert(0, "raikou_v4")
import ctxdom as C, csolve, tilesolve as T, rk
P = T.Pair(C.PAIR)
U = C.ROCK | C.SAND | C.GREEN
CLS = {"#": C.ROCK, ".": C.SAND | C.GREEN, ",": C.SAND | C.GREEN, "g": C.GRASS, "S": C.STAIR, "L": C.LEDGE,
       "d": C.DEADTREE, "D": C.CAVE, "s": C.SAND}
def on(rows, x, y, v):
    return v in CLS[rows[y][x]]
FIXED = {}
RADII = [tuple(map(int, p.split(':'))) for p in os.environ.get('RADII', '2:1,3:1,3:2,4:2,5:2,6:3').split(',')]
def offcells(rows, ids):
    return [(x, y) for (x, y), v in ids.items() if not on(rows, x, y, v) or ((x, y) in FIXED and FIXED[(x, y)] != v)]
def attempt(rows, ids, fixed, cx, cy, r, ring, base, own_w=300.0):
    H, W = len(rows), len(rows[0])
    dom = {}
    for (x, y), v in ids.items():
        d = max(abs(x - cx), abs(y - cy))
        if (x, y) in fixed and d <= r + ring:
            dom[(x, y)] = {fixed[(x, y)]}
        elif d <= r:
            dom[(x, y)] = set(CLS[rows[y][x]])
        elif d <= r + ring:
            if os.environ.get("STRICT") == "1":
                dom[(x, y)] = set(CLS[rows[y][x]]) | {v}
            else:
                dom[(x, y)] = (U | C.GRASS) if rows[y][x] in "#.,gs" else set(CLS[rows[y][x]]) | {v}
        else:
            dom[(x, y)] = {v}
    def wt(x, y, v):
        s = own_w if on(rows, x, y, v) else 0.0
        if v in base.get((x, y), ()): s += 30
        if v == ids[(x, y)]: s += 5
        k = rows[y][x]
        if k == "," and v in C.GREEN: s += 20
        if k == "." and v in C.SAND: s += 20
        return s
    try:
        return csolve.solve(P, W, H, dom, (0x71,) * 4, max_nodes=int(os.environ.get("LNODES", "300")), weight=wt, log=lambda *a: None)
    except csolve.Unsat:
        return None
def repair(rows, ids, fixed, rounds=3, log=print, seed=0):
    H, W = len(rows), len(rows[0])
    base, _ = C.domains([r.replace("s", ".") for r in rows], fixed=fixed, loose={(x, y) for x in range(W) for y in range(H)})
    rnd = random.Random(seed)
    for rd in range(rounds):
        off = offcells(rows, ids)
        log(f"round {rd}: {len(off)} off-class")
        if not off:
            break
        if os.environ.get("ORDER") == "raster":
            off.sort(key=lambda c: (c[1], c[0]))
        else:
            rnd.shuffle(off)
        for (cx, cy) in off:
            if on(rows, cx, cy, ids[(cx, cy)]) and not ((cx, cy) in FIXED and FIXED[(cx, cy)] != ids[(cx, cy)]):
                continue
            before = len(offcells(rows, ids))
            for r, ring in RADII:
                new = attempt(rows, ids, fixed, cx, cy, r, ring, base)
                if new is not None:
                    after = len(offcells(rows, new))
                    if after < before:
                        ids = new
                        break
        log(f"  -> {len(offcells(rows, ids))} off-class")
    return ids
if __name__ == "__main__":
    design, start, out = sys.argv[1], sys.argv[2], sys.argv[3]
    rows = open(design).read().split()
    H, W = len(rows), len(rows[0])
    fp = design.replace(".txt", ".fix.json")
    fixed = {tuple(map(int, k.split(","))): v for k, v in json.load(open(fp)).items()} if os.path.exists(fp) else {}
    if start == "rock":
        ids = {(x, y): 0x071 for x in range(W) for y in range(H)}
    else:
        ids = {tuple(map(int, k.split(","))): v for k, v in json.load(open(start)).items()}
    t = time.time()
    FIXED.update(fixed)
    ids = repair(rows, ids, fixed, rounds=int(os.environ.get("ROUNDS", "3")))
    print(f"repair {time.time()-t:.0f}s")
    json.dump({f"{x},{y}": v for (x, y), v in ids.items()}, open(out.replace(".png", ".json"), "w"))
    off = offcells(rows, ids)
    blocks = [ids[(x, y)] for y in range(H) for x in range(W)]
    rk.render_blocks(C.PAIR, W, H, blocks, out, scale=1)
    rk.render_blocks(C.PAIR, W, H, blocks, out.replace(".png", "_dbg.png"), scale=2, labels=True, marks=[(x, y, (255, 0, 0)) for x, y in off])
    print("off-class:", off)
