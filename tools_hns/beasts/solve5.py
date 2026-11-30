import sys, pickle; sys.path.insert(0, ".")
import solve3 as S, build_suicune2 as B, lib
T = lib.T
rows = B.mask(); H, W = len(rows), len(rows[0])
P = T.Pair(B.PAIR)
dom, own = S.domains(rows, {B.DOOR, B.SUICUNE}, 1)
dom[B.DOOR] = {0x0A9}
import auto
A = auto.auto_ids(rows)
A.update({(x, y): 0x071 for y in range(H) for x in range(W) if rows[y][x] == "R"})
frozen = 0
for y in range(H):
    for x in range(W):
        c = rows[y][x]
        if c in "GtT~R" and all(0 <= x + dx < W and 0 <= y + dy < H and rows[y + dy][x + dx] == c for dx in (-2, -1, 0, 1, 2) for dy in (-2, -1, 0, 1, 2)):
            dom[(x, y)] = {A[(x, y)]}; frozen += 1
print("frozen", frozen, "of", W * H, flush=True)
d = {c: sorted(v) for c, v in dom.items()}
def pref(c, v): return 3 if A.get(c) == v else (1 if v in own[c] else 0)
for sd in range(int(sys.argv[1]), int(sys.argv[1]) + 20):
    try:
        r = T.solve(P, W, H, d, border=(0x71,) * 4, pref=pref, seed=sd, max_nodes=int(sys.argv[2]), log=lambda *a: print(*a, flush=True), scan=True)
        pickle.dump(r, open("/tmp/basin_sol.pkl", "wb")); print("SOLVED seed", sd); break
    except T.Fail as e:
        print("seed", sd, str(e)[:200], flush=True)
