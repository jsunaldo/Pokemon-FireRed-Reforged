"""Soft-target solve: every rock/floor cell may take any rock/sand/green id, grass any grass/floor id; S/L/D/d keep
their vanilla-context ids. The design's context ids are a strong preference. 2x2 validity stays exact."""
import sys, time, json, os; sys.path.insert(0, ".")
RASTER = os.environ.get("RASTER") == "1"
FLOORU = os.environ.get("FLOORU", "1") == "1"
INTERIOR071 = os.environ.get("I071", "1") == "1"
import ctxdom as C, csolve, tilesolve as T, rk
def solve(rows, fixed=None, nodes=20000, log=print, seed=0, own_w=float(os.environ.get("OWNW", "300")), band=int(os.environ.get("BAND", "3"))):
    P = T.Pair(C.PAIR)
    H, W = len(rows), len(rows[0])
    fixed = fixed or {}
    base, fb = C.domains(rows, fixed=fixed, loose={(x, y) for x in range(W) for y in range(H)})
    U = C.ROCK | C.SAND | C.GREEN
    dom = {}
    for c in base:
        k = rows[c[1]][c[0]]
        if c in fixed:
            dom[c] = base[c]
        elif k in "#.,":
            x, y = c
            near = any(0 <= x + a < W and 0 <= y + b < H and rows[y + b][x + a] != k and not (k in ".," and rows[y + b][x + a] in ".,")
                       for a in range(-band, band + 1) for b in range(-band, band + 1))
            if near or (k in ".," and FLOORU):
                dom[c] = U
            elif k == "#" and INTERIOR071:
                dom[c] = {0x071}
            else:
                dom[c] = base[c] | C.fuzzy(rows, x, y, 2)
        elif k == "g":
            dom[c] = C.GRASS | C.SAND | C.GREEN
        elif k == "L":
            dom[c] = base[c] | C.LEDGE | C.SAND | C.GREEN
        else:
            dom[c] = base[c]
    fz = {c: (base[c] | C.fuzzy(rows, c[0], c[1], 1)) for c in base}
    def wt(x, y, v):
        c = (x, y)
        k = rows[y][x]
        s = 0.0
        if v in base[c]: s += own_w
        elif v in fz[c]: s += own_w * 0.6
        elif C.cls(v) == C.norm([k])[0]: s += own_w * 0.3
        if k == "," and v in C.GREEN: s += 3
        if k == "." and v in C.SAND: s += 3
        return s
    t = time.time()
    ids = csolve.solve(P, W, H, dom, (0x71,) * 4, max_nodes=nodes, weight=wt, log=log, seed=seed, raster=RASTER, noise=(3.0 if seed else 0.0))
    log(f"soft solve {time.time()-t:.1f}s")
    return ids
if __name__ == "__main__":
    rows = open(sys.argv[1]).read().split()
    H, W = len(rows), len(rows[0])
    fp = sys.argv[1].replace(".txt", ".fix.json")
    fixed = {tuple(map(int, k.split(","))): v for k, v in json.load(open(fp)).items()} if os.path.exists(fp) else {}
    ids = solve(rows, fixed=fixed, nodes=int(os.environ.get("NODES", "6000")), seed=int(os.environ.get("SEED", "0")))
    off = [(x, y) for (x, y), v in ids.items() if C.cls(v) != C.norm([rows[y][x]])[0]]
    print("cells off-class:", len(off), off[:40])
    blocks = [ids[(x, y)] for y in range(H) for x in range(W)]
    rk.render_blocks(C.PAIR, W, H, blocks, sys.argv[2], scale=1)
    rk.render_blocks(C.PAIR, W, H, blocks, sys.argv[2].replace(".png", "_dbg.png"), scale=2, labels=True, marks=[(x, y, (255, 0, 0)) for x, y in off])
    json.dump({f"{x},{y}": v for (x, y), v in ids.items()}, open(sys.argv[2].replace(".png", ".json"), "w"))
