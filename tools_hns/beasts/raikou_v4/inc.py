"""Incremental real-solve probe: keep rows y0..y1 of the design, rock elsewhere; soft solve with a node cap."""
import sys, os, time; sys.path.insert(0, "."); sys.path.insert(0, "raikou_v4")
os.environ.setdefault("RASTER", "1")
import soft
rows = open(sys.argv[1]).read().split()
H, W = len(rows), len(rows[0])
y0, y1 = int(sys.argv[2]), int(sys.argv[3])
sub = [rows[y] if y0 <= y <= y1 else "#" * W for y in range(H)]
t = time.time()
try:
    soft.solve(sub, nodes=int(sys.argv[4]) if len(sys.argv) > 4 else 600, log=lambda *a: None)
    print("SOLVED", y0, y1, f"{time.time()-t:.0f}s")
except Exception as e:
    print("FAIL", y0, y1, str(e)[:70], f"{time.time()-t:.0f}s")
