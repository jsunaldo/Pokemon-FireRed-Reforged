import sys, pickle; sys.path.insert(0, ".")
exec(open("solve6.py").read().split("for sd in range")[0])
try:
    r = localsolve.solve(P, W, H, d, border=B.BORDER, pref=pref, seed=0, iters=120000, log=lambda *a: None, noise=0.02)
    print("solved")
except RuntimeError as e:
    cur = e.cur
    def g(x, y):
        if 0 <= x < W and 0 <= y < H: return cur[(x, y)]
        return B.BORDER[(y % 2) * 2 + (x % 2)]
    def cl(x, y): return rows[y][x] if 0 <= x < W and 0 <= y < H else "."
    for (x, y) in e.bad:
        print((x, y), "cls", cl(x,y)+cl(x+1,y)+"/"+cl(x,y+1)+cl(x+1,y+1), "ids", " ".join(f"{g(x+dx,y+dy):03X}" for dy in (0,1) for dx in (0,1)))
    pickle.dump(cur, open("/tmp/basin_cur.pkl", "wb"))
