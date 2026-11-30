import sys, pickle; sys.path.insert(0, ".")
exec(open("solve6.py").read().split("for sd in range")[0])
import solve3 as S3
ALLN = set(S3.EXPAND)
def repair(cur, bad, radius, max_nodes=4000):
    free = set()
    for (wx, wy) in bad:
        for dx in range(-radius, radius + 2):
            for dy in range(-radius, radius + 2):
                free.add((wx + dx, wy + dy))
    dd = {}
    for c in d:
        if c in free and c not in (B.DOOR,):
            dd[c] = sorted(set(d[c]) | ALLN)
        else:
            dd[c] = [cur[c]]
    return T.solve(P, W, H, dd, border=B.BORDER, pref=lambda c, v: 3 if cur[c] == v else (2 if A.get(c) == v else 0), seed=0, max_nodes=max_nodes, log=lambda *a: None, scan=True)
for sd in range(int(sys.argv[1]), int(sys.argv[1]) + 12):
    try:
        r = localsolve.solve(P, W, H, d, border=B.BORDER, pref=pref, seed=sd, iters=int(sys.argv[2]), log=lambda *a: None, noise=0.02)
        pickle.dump(r, open("/tmp/basin_sol.pkl", "wb")); print("SOLVED local seed", sd); break
    except RuntimeError as e:
        print("seed", sd, "bad", len(e.bad), flush=True)
        done = False
        for radius in (2, 3, 4, 6):
            try:
                r = repair(e.cur, e.bad, radius)
                pickle.dump(r, open("/tmp/basin_sol.pkl", "wb")); print("SOLVED repair radius", radius, "seed", sd); done = True; break
            except T.Fail as f:
                print("  repair radius", radius, "fail", str(f)[:700], flush=True)
        if done: break
