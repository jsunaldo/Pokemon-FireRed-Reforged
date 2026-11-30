"""Rock smoothing: re-solve square windows of a valid tiling so deep rock (all 8 neighbours rock) prefers plain 071
and ridge combs disappear. Floors and their classes never change; only rock ids are re-picked. Exact windows kept."""
import sys, json; sys.path.insert(0, "."); sys.path.insert(0, "raikou_v4")
import ev, ctxdom as C, csolve, tilesolve as T
P = T.Pair(C.PAIR)
def deep(ids, W, H, x, y):
    return all(C.cls(ids.get((x + a, y + b), 0x071)) == "#" for a in (-1, 0, 1) for b in (-1, 0, 1))
def ugly(ids, W, H, cells=None):
    cells = cells or ids.keys()
    return sum(1 for (x, y) in cells if deep(ids, W, H, x, y) and ids[(x, y)] != 0x071)
def smooth(ids, W, H, r=3, stride=3, log=print):
    for cy in range(0, H, stride):
        for cx in range(0, W, stride):
            region = [(x, y) for x in range(cx - r, cx + r + 1) for y in range(cy - r, cy + r + 1) if (x, y) in ids]
            if not any(C.cls(ids[c]) == "#" for c in region):
                continue
            before = ugly(ids, W, H, region)
            if before == 0:
                continue
            dom = {}
            rs = set(region)
            for c, v in ids.items():
                if c in rs and C.cls(v) == "#":
                    dom[c] = set(C.ROCK)
                else:
                    dom[c] = {v}
            def wt(x, y, v):
                if deep(ids, W, H, x, y):
                    return 100 if v == 0x071 else 0
                return 10 if v == ids[(x, y)] else 0
            try:
                new = csolve.solve(P, W, H, dom, (0x71,) * 4, max_nodes=400, weight=wt, log=lambda *a: None)
            except csolve.Unsat:
                continue
            if ugly(new, W, H, region) < before and all(C.cls(new[c]) == C.cls(ids[c]) for c in region):
                ids = new
    return ids
if __name__ == "__main__":
    ids = ev.load(sys.argv[1]); W = max(x for x, y in ids) + 1; H = max(y for x, y in ids) + 1
    print("ugly before", ugly(ids, W, H))
    for p in range(2):
        ids = smooth(ids, W, H)
        print("ugly", ugly(ids, W, H))
    json.dump({f"{x},{y}": v for (x, y), v in ids.items()}, open(sys.argv[2], "w"))
    import rk
    rk.render_blocks(C.PAIR, W, H, [ids[(x, y)] for y in range(H) for x in range(W)], sys.argv[2].replace(".json", ".png"), scale=1)
