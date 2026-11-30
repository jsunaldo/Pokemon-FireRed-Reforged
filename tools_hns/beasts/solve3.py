"""solve3.py - banded exact solve of the basin mask (rows in overlapping bands; each band is an exact tilesolve run)."""
import sys, time; sys.path.insert(0, ".")
import build_suicune2 as B, lib
T = lib.T
EXPAND = set(B.ROCKX) | set(B.TREE) | set(B.GRASS) | set(B.TALL) | set(B.WATER) | {0x004, 0x071, 0x22A, 0x22B, 0x005, 0x069, 0x0BA, 0x0BB, 0x072, 0x070}


ROCKC = set('RucAlrBbcx')
NATURE = set(B.TREE) | set(B.GRASS) | set(B.TALL) | set(B.WATER) | {0x004, 0x22A, 0x22B, 0x005}


def domains(rows, hard, band=1):
    H, W = len(rows), len(rows[0])
    cl = {(x, y): rows[y][x] for y in range(H) for x in range(W)}
    own = {c: set(B.CLASSES[v]["domain"]) for c, v in cl.items()}
    dom = {c: set(own[c]) for c in cl}
    for (x, y), c in cl.items():
        if (x, y) in hard:
            continue
        for dx in range(-band, band + 1):
            for dy in range(-band, band + 1):
                n = cl.get((x + dx, y + dy))
                if n is not None and n != c:
                    dom[(x, y)] |= (EXPAND if (c in ROCKC or n in ROCKC) else NATURE)
    return dom, own


def solve_banded(rows, fixed, hard, band=1, bh=6, seeds=6, log=print, base=0):
    H, W = len(rows), len(rows[0])
    P = T.Pair(B.PAIR)
    dom, own = domains(rows, hard, band)
    for c, (m, _, _) in fixed.items():
        dom[c] = {m}
    ALL = sorted(EXPAND)
    sol = {}
    r0 = 0
    while r0 < H:
        r1 = min(H, r0 + bh)
        top = 2 if r0 > 0 else 0
        bot = min(6, H - r1) if r1 < H else 0
        banded = bool(top or bot)
        y0, y1 = r0 - top, r1 + bot
        h = y1 - y0
        ok = False
        for sd in range(base + 1, base + 1 + seeds):
            d = {}
            for y in range(h):
                Y = y0 + y
                for x in range(W):
                    if Y < r0 and top:
                        d[(x, y)] = [sol[(x, Y)]]
                    elif Y >= r1 and bot:
                        d[(x, y)] = sorted(dom[(x, Y)])
                    else:
                        d[(x, y)] = sorted(dom[(x, Y)])
            def pref(c, v, y0=y0):
                return 1 if v in own[(c[0], c[1] + y0)] else 0
            # NB: the sub-map's own border is the real border at x edges; top/bottom ring rows are free
            try:
                if top == 0 and bot == 0:
                    r = T.solve(P, W, h, d, border=(0x71,) * 4, pref=pref, seed=sd, max_nodes=800, log=lambda *a: None, free_edges=(ALL if banded else None))
                else:
                    r = T.solve(P, W, h, d, border=(0x71,) * 4, pref=pref, seed=sd, max_nodes=800, log=lambda *a: None, free_edges=(ALL if banded else None))
                for y in range(h):
                    Y = y0 + y
                    if r0 <= Y < r1:
                        for x in range(W):
                            sol[(x, Y)] = r[(x, y)]
                ok = True
                log(f"band rows {r0}-{r1-1} solved (seed {sd})")
                break
            except T.Fail as e:
                log(f"band rows {r0}-{r1-1} seed {sd} fail: {str(e)[:900]}")
        if not ok:
            return None
        r0 = r1
    return sol


if __name__ == "__main__":
    rows = B.mask()
    sol = None
    for base in range(1, 2):
        print("pass", base)
        sol = solve_banded(rows, {B.DOOR: (0x0A9, 0, 3)}, {B.DOOR, B.SUICUNE}, band=1, base=base, log=lambda *a: print(*a))
        if sol:
            break
    import pickle
    pickle.dump(sol, open("/tmp/basin_sol.pkl", "wb"))
    print("done")
