"""pre.py DESIGN : arc-consistency precheck (2x2 windows, class domains) -> prints the design with wiped cells '@'.
Runs AC only (no search), and reports every window that becomes empty (keeps going past the first)."""
import sys
import s10
from collections import defaultdict
rows = s10.load(sys.argv[1]); H = len(rows); W = len(rows[0])
dom, D = s10.domains(rows)
P = s10.pair(); S = P.S
idx = [defaultdict(set) for _ in range(4)]
for w in S:
    for i in range(4): idx[i][w[i]].add(w)
B = 0x12B
def gd(x, y): return dom[(x, y)] if 0 <= x < W and 0 <= y < H else {B}
dom2 = {(x, y): set(gd(x, y)) for y in range(-2, H + 2) for x in range(-2, W + 2)}
bad = set()
changed = True; it = 0
while changed and it < 30:
    changed = False; it += 1
    for y in range(-2, H + 1):
        for x in range(-2, W + 1):
            c = [(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)]
            if any(not dom2[k] for k in c): continue
            k = min(range(4), key=lambda i: len(dom2[c[i]]))
            ws = [w for v in dom2[c[k]] for w in idx[k][v] if all(w[i] in dom2[c[i]] for i in range(4))]
            for i in range(4):
                nv = {w[i] for w in ws}
                if nv != dom2[c[i]]:
                    dom2[c[i]] = nv; changed = True
                    if not nv: bad.add((x, y))
cells = {(a, b) for (x, y) in bad for a in (x, x + 1) for b in (y, y + 1)}
print('wiped windows:', sorted(bad)[:20])
for y in range(H): print('%2d|' % y + ''.join('@' if (x, y) in cells else rows[y][x] for x in range(W)) + '|')
