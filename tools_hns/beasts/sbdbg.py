"""sbdbg.py x0 y0 x1 y1 [--notall]: exact solve of a sub-rectangle of the sb mask with a free outer ring."""
import sys
sys.path.insert(0, ".")
import sb
from sb import T
x0, y0, x1, y1 = map(int, sys.argv[1:5])
M, EV = sb.design()
P = T.Pair(sb.PAIR)
full = sb.domains(M, EV, notall="--notall" in sys.argv)
free = sorted(set(sb.GRASS) | set(sb.TALL) | set(sb.WATER) | set(sb.TREE) | set(sb.ROCKX) | set(sb.SAND) | {0x0A9})
w, h = x1 - x0 + 1, y1 - y0 + 1
sub = {(x, y): full[(x + x0, y + y0)] for y in range(h) for x in range(w)}
try:
    r = T.solve(P, w, h, sub, free_edges=free, log=lambda *a: None, max_nodes=4000, scan=True)
    for y in range(h):
        print(f"{y+y0:2} " + " ".join(f"{r[(x, y)]:03X}" for x in range(w)))
except T.Fail as e:
    print("FAIL", e)
