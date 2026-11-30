import sys, os, time; sys.path.insert(0, "."); sys.path.insert(0, "raikou_v4")
os.environ.setdefault("RASTER", "1")
import soft, stamps, rk, ctxdom as C
W, H = 24, 20
def run(name, build, out=None):
    g = [["#"] * W for _ in range(H)]; fx = {}
    build(g, fx)
    rows = ["".join(r) for r in g]
    bad = C.check2(rows)
    t = time.time()
    try:
        ids = soft.solve(rows, fixed=fx, nodes=800, log=lambda *a: None)
        print(name, "SOLVED", f"{time.time()-t:.0f}s")
        if out:
            rk.render_blocks(C.PAIR, W, H, [ids[(x, y)] for y in range(H) for x in range(W)], out, scale=2, labels=True)
    except Exception as e:
        print(name, "FAIL", str(e)[:60], f"{time.time()-t:.0f}s", bad[:3])
    return rows
def box(g, x0, y0, w, h, ch):
    for y in range(y0, y0 + h):
        for x in range(x0, x0 + w): g[y][x] = ch
def A(g, fx):   # area above, grass corridor (x8-11), stamp at x6 y8, area below
    box(g, 3, 2, 9, 3, "."); box(g, 8, 5, 4, 3, "g")
    stamps.paint(g, fx, "r45_stair", 6, 8)
    box(g, 14, 11, 6, 1, "."); box(g, 8, 12, 12, 4, ".")
def B(g, fx):   # corridor runs to map top (like vanilla), stamp, area below
    box(g, 8, 1, 4, 7, "g")
    stamps.paint(g, fx, "r45_stair", 6, 8)
    box(g, 14, 11, 6, 1, "."); box(g, 8, 12, 12, 4, ".")
def Cc(g, fx):  # grass area above (right edge aligned with corridor right side)
    box(g, 3, 2, 9, 3, "g"); box(g, 8, 5, 4, 3, "g")
    stamps.paint(g, fx, "r45_stair", 6, 8)
    box(g, 14, 11, 6, 1, "."); box(g, 8, 12, 12, 4, ".")
def BA(g, fx):   # area above wide; 2-wide grass corridor x10-11; stamp B at x8 y8; lower corridor then widen left
    box(g, 4, 2, 14, 3, "."); box(g, 10, 5, 2, 3, "g")
    stamps.paint(g, fx, "r45_stair_b", 8, 8)
    box(g, 9, 11, 5, 2, "g"); box(g, 3, 13, 11, 3, ".")
def BB(g, fx):   # same, grass patch above the corridor
    box(g, 4, 2, 14, 3, "."); box(g, 8, 3, 6, 2, "g"); box(g, 10, 5, 2, 3, "g")
    stamps.paint(g, fx, "r45_stair_b", 8, 8)
    box(g, 9, 11, 5, 2, "g"); box(g, 3, 13, 11, 3, ".")
def BC(g, fx):   # lower widens right instead
    box(g, 4, 2, 14, 3, "."); box(g, 10, 5, 2, 3, "g")
    stamps.paint(g, fx, "r45_stair_b", 8, 8)
    box(g, 9, 11, 5, 2, "g"); box(g, 9, 13, 12, 3, ".")
for n, f in (("BA", BA), ("BB", BB), ("BC", BC)):
    rows = run(n, f, f"raikou_v4/t_{n}.png")
