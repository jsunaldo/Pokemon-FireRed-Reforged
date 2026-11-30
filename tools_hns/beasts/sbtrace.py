"""sbtrace.py x y : AC over the whole sb mask, logging every prune of cells near (x,y)."""
import sys
from collections import defaultdict
sys.path.insert(0, ".")
import sb
from sb import T
tx, ty = int(sys.argv[1]), int(sys.argv[2])
R = int(sys.argv[3]) if len(sys.argv) > 3 else 2
M, EV = sb.design()
P = T.Pair(sb.PAIR)
H, W = len(M), len(M[0])
full = sb.domains(M, EV)
border = sb.BORDER
S, idx = P.S, P.idx
dom = {}
for y in range(-2, H + 2):
    for x in range(-2, W + 2):
        dom[(x, y)] = set(full[(x, y)]) if (0 <= x < W and 0 <= y < H) else {border[(y % 2) * 2 + (x % 2)]}
wins, cellwins = [], defaultdict(list)
for y in range(-2, H + 1):
    for x in range(-2, W + 1):
        cells = ((x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1))
        cellwins[(x, y)]
        for c in cells: cellwins[c].append(len(wins))
        wins.append(cells)
h = lambda s: ",".join(f"{v:03X}" for v in sorted(s))
q = list(range(len(wins))); inq = set(q)
while q:
    wi = q.pop(); inq.discard(wi)
    cells = wins[wi]
    D = [dom[c] for c in cells]
    keep = [set(), set(), set(), set()]
    for t in S:
        if all(t[i] in D[i] for i in range(4)):
            for i in range(4): keep[i].add(t[i])
    for i in range(4):
        if keep[i] != D[i]:
            c = cells[i]
            if abs(c[0] - tx) <= R and abs(c[1] - ty) <= R:
                print(f"win@{cells[0]} prunes {c}: {h(D[i])} -> {h(keep[i])}   window doms {[h(d) for d in D]}")
            dom[c] = keep[i]
            if not keep[i]:
                print("WIPE", cells); sys.exit()
            for w2 in cellwins[c]:
                if w2 not in inq: inq.add(w2); q.append(w2)
print("AC ok")
