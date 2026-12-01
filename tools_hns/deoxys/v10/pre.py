"""pre.py DESIGN : arc-consistency precheck with FLEX off; prints the design with cells of wiped windows '@'."""
import sys, os
os.environ['FLEX'] = '0'
import solve as S
rows = S.load(sys.argv[1]); S.KEEPF.update(S.KEEP_DEFAULT)
C, dom, soft, bad = S.setup(rows)
P = S.pair(); H, W = len(C), len(C[0])
idx = P.idx
dom2 = {(x, y): set(dom[(x, y)]) if (x, y) in dom else {S.VOID} for y in range(-2, H + 2) for x in range(-2, W + 2)}
badw = set(); changed = True; it = 0
while changed and it < 40:
    changed = False; it += 1
    for y in range(-2, H + 1):
        for x in range(-2, W + 1):
            if (x, y) in soft: continue
            c = [(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)]
            if any(not dom2[k] for k in c): continue
            k = min(range(4), key=lambda i: len(dom2[c[i]]))
            ws = [w for v in dom2[c[k]] for w in idx[k].get(v, ()) if all(w[i] in dom2[c[i]] for i in range(4))]
            for i in range(4):
                nv = {w[i] for w in ws}
                if nv != dom2[c[i]]:
                    dom2[c[i]] = nv; changed = True
                    if not nv: badw.add((x, y))
cells = {(a, b) for (x, y) in badw for a in (x, x + 1) for b in (y, y + 1)}
for y in range(H): print('%2d|' % y + ''.join('@' if (x, y) in cells else rows[y][x] for x in range(W)) + '|')
print('wiped windows', sorted(badw))
