import sys, pickle; sys.path.insert(0, ".")
import solve3 as S, build_suicune2 as B, lib, auto, localsolve
T = lib.T
rows = B.mask(); H, W = len(rows), len(rows[0])
P = T.Pair(B.PAIR)
dom, own = S.domains(rows, {B.DOOR, B.SUICUNE}, 1)
dom[B.DOOR] = {0x0A9}
A = auto.auto_ids(rows)
A.update({(x, y): 0x071 for y in range(H) for x in range(W) if rows[y][x] in "R"})
A[B.DOOR] = 0x0A9
for y in range(H):
    for x in range(W):
        c = rows[y][x]
        if c in "GtT~R" and all(0 <= x + dx < W and 0 <= y + dy < H and rows[y + dy][x + dx] == c for dx in (-2, -1, 0, 1, 2) for dy in (-2, -1, 0, 1, 2)):
            dom[(x, y)] = {A[(x, y)]}
for c in dom:
    if A.get(c) is not None: dom[c] = set(dom[c]) | {A[c]} if len(dom[c]) > 1 else dom[c]
d = {c: sorted(v) for c, v in dom.items()}
def pref(c, v): return 3 if A.get(c) == v else (1 if v in own[c] else 0)
for sd in range(int(sys.argv[1]), int(sys.argv[1]) + 12):
    try:
        r = localsolve.solve(P, W, H, d, border=B.BORDER, pref=pref, seed=sd, iters=int(sys.argv[2]), log=lambda *a: print(*a, flush=True), noise=0.02)
        pickle.dump(r, open("/tmp/basin_sol.pkl", "wb")); print("SOLVED seed", sd); break
    except RuntimeError as e:
        print("seed", sd, str(e)[:300], flush=True)
