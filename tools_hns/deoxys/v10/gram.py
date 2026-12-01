"""gram.py : which floor-boundary shapes the pit grammar supports (AC precheck on tiny rock-world designs)."""
import os, sys, io, contextlib
os.environ['FLEX'] = '0'
import solve as S
P = S.pair(); idx = P.idx
def ok(rows):
    rows = [r.ljust(max(map(len, rows))) for r in rows]
    C, dom, soft, bad = S.setup(rows)
    H, W = len(C), len(C[0])
    dom2 = {(x, y): set(dom[(x, y)]) if (x, y) in dom else {S.VOID} for y in range(-2, H + 2) for x in range(-2, W + 2)}
    changed = True
    while changed:
        changed = False
        for y in range(-2, H + 1):
            for x in range(-2, W + 1):
                if (x, y) in soft: continue
                c = [(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)]
                k = min(range(4), key=lambda i: len(dom2[c[i]]))
                ws = [w for v in dom2[c[k]] for w in idx[k].get(v, ()) if all(w[i] in dom2[c[i]] for i in range(4))]
                for i in range(4):
                    nv = {w[i] for w in ws}
                    if nv != dom2[c[i]]:
                        dom2[c[i]] = nv; changed = True
                        if not nv: return False
    return True
def box(spec, W=16, H=12):
    g = [['#'] * W for _ in range(H)]
    for y, (a, b) in spec.items():
        for x in range(a, b + 1): g[y][x] = '.'
    return [''.join(r) for r in g]
base = {y: (4, 11) for y in range(3, 9)}
tests = {}
def T(name, **ch):
    sp = dict(base)
    for k, v in ch.items(): sp[int(k[1:])] = v
    tests[name] = sp
for k in (1, 2, 3):
    T('SW-step%d' % k, y7=(4 + k, 11), y8=(4 + k, 11))
    T('SE-step%d' % k, y7=(4, 11 - k), y8=(4, 11 - k))
    T('NW-step%d' % k, y3=(4 + k, 11), y4=(4 + k, 11))
    T('NE-step%d' % k, y3=(4, 11 - k), y4=(4, 11 - k))
    T('SW-1row-step%d' % k, y8=(4 + k, 11))
    T('NW-1row-step%d' % k, y3=(4 + k, 11))
    T('SE-1row-step%d' % k, y8=(4, 11 - k))
    T('NE-1row-step%d' % k, y3=(4, 11 - k))
T('SW-diag2', y7=(5, 11), y8=(6, 11))
T('SE-diag2', y7=(4, 10), y8=(4, 9))
T('NW-diag2', y4=(5, 11), y3=(6, 11))
T('NE-diag2', y4=(4, 10), y3=(4, 9))
if __name__ == "__main__":
  for name, sp in tests.items():
    print('%-16s %s' % (name, ok(box(sp))))
