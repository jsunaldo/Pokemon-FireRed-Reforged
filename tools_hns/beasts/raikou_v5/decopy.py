"""Break vanilla 6x6 copies by swapping single floor tiles for other ids of the same class that keep every 2x2
window vanilla (sand speckle variants etc.). Greedy."""
import sys, json
sys.path.insert(0, "."); sys.path.insert(0, "raikou_v4"); sys.path.insert(0, "raikou_v5")
import ev, ctxdom as C, fix
S = fix.P.S
ids = ev.load(sys.argv[1]); W = max(x for x, y in ids) + 1; H = max(y for x, y in ids) + 1
def g(x, y): return ids.get((x, y), 0x071)
def ok(x, y):
    for a in (x - 1, x):
        for b in (y - 1, y):
            if (g(a, b), g(a + 1, b), g(a, b + 1), g(a + 1, b + 1)) not in S:
                return False
    return True
hits = ev.copyhits(ids, W, H)
print("before", hits)
for it in range(40):
    if not hits: break
    best = None
    cells = sorted({(x, y) for hx, hy in hits for x in range(hx, hx + 6) for y in range(hy, hy + 6)})
    for (x, y) in cells:
        if True:
            v = ids[(x, y)]
            if C.cls(v) != ".": continue
            for alt in sorted(C.SAND | C.GREEN | {0x0B7}):
                if alt == v: continue
                ids[(x, y)] = alt
                if ok(x, y):
                    n = len(ev.copyhits(ids, W, H))
                    if best is None or n < best[0]: best = (n, x, y, alt)
                ids[(x, y)] = v
    if not best or best[0] >= len(hits): print("stuck", hits); break
    ids[(best[1], best[2])] = best[3]; hits = ev.copyhits(ids, W, H); print("swap", best)
json.dump({f"{x},{y}": v for (x, y), v in ids.items()}, open(sys.argv[2], "w"))
print("after", hits)
