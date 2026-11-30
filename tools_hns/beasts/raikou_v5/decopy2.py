import sys, json, itertools
sys.path.insert(0, "."); sys.path.insert(0, "raikou_v4"); sys.path.insert(0, "raikou_v5")
import ev, ctxdom as C, fix
S = fix.P.S
ids = ev.load(sys.argv[1]); W = 50; H = 48
def g(x, y): return ids.get((x, y), 0x071)
def ok(cells):
    for (x, y) in cells:
        for a in (x - 1, x):
            for b in (y - 1, y):
                if (g(a, b), g(a + 1, b), g(a, b + 1), g(a + 1, b + 1)) not in S:
                    return False
    return True
ALT = sorted(C.SAND | C.GREEN | {0x0B7, 0x09F})
hits = ev.copyhits(ids, W, H); print("before", hits)
while hits:
    cells = sorted({(x, y) for hx, hy in hits for x in range(hx, hx + 6) for y in range(hy, hy + 6) if C.cls(ids[(x, y)]) == "."})
    best = None
    for (x, y) in cells:
        for d in ((1, 0), (0, 1)):
            c2 = (x + d[0], y + d[1])
            if c2 not in cells: continue
            v1, v2 = ids[(x, y)], ids[c2]
            for a1, a2 in itertools.product(ALT, ALT):
                if (a1, a2) == (v1, v2): continue
                ids[(x, y)], ids[c2] = a1, a2
                if ok([(x, y), c2]):
                    n = len(ev.copyhits(ids, W, H))
                    if best is None or n < best[0]: best = (n, (x, y), c2, a1, a2)
            ids[(x, y)], ids[c2] = v1, v2
    if not best or best[0] >= len(hits): print("stuck"); break
    ids[best[1]], ids[best[2]] = best[3], best[4]; hits = ev.copyhits(ids, W, H); print("swap", best)
json.dump({f"{x},{y}": v for (x, y), v in ids.items()}, open(sys.argv[2], "w")); print("after", hits)
