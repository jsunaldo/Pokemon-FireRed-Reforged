"""autofix.py DESIGN OUT [KEEP x,y;x,y...] : while the exact fill wipes a window at initial propagation, try
flipping 1-2 cells around it (floor<->rock, sand<->void, rock<->sand), keeping protected cells, and accept a flip
that moves the first wipe strictly later in raster order (or solves). Prints every change."""
import sys, itertools, os
import s10, csolve
rows = [list(r) for r in s10.load(sys.argv[1])]
H = len(rows); W = len(rows[0])
KEEP = set()
if len(sys.argv) > 3:
    for p in sys.argv[3].split(';'):
        x, y = map(int, p.split(',')); KEEP.add((x, y))
FLIP = {'.': '#', '#': '.', 's': ' ', ' ': 's'} if os.environ.get('ALL') else {'.': '#', '#': '.'}
def first_wipe(rs):
    try:
        s10.solve([''.join(r) for r in rs], maxn=1); return None
    except csolve.Unsat as e:
        if 'wiped' in str(e):
            c = e.cells; return (min(y for x, y in c), min(x for x, y in c)), c
        return None
seen = []
for it in range(int(os.environ.get('ITER', '60'))):
    fw = first_wipe(rows)
    if fw is None: print('propagation OK'); break
    key, cells = fw
    print('wipe at', cells)
    cand = sorted({(x + dx, y + dy) for (x, y) in cells for dx in (-1, 0, 1) for dy in (-1, 0, 1)
                   if 0 <= x + dx < W and 0 <= y + dy < H})
    cand = [c for c in cand if c not in KEEP and rows[c[1]][c[0]] in FLIP]
    # rock->floor only when the cell touches floor already (no new islands), floor->rock always allowed
    cand = [c for c in cand if rows[c[1]][c[0]] != '#' or any(rows[c[1] + b][c[0] + a] == '.' for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    best = None
    for n in (1, 2):
        for combo in itertools.combinations(cand, n):
            rs = [r[:] for r in rows]
            alts = []
            for (x, y) in combo:
                c = rs[y][x]
                alts.append([FLIP[c]])
            for choice in itertools.product(*alts):
                for (x, y), v in zip(combo, choice): rs[y][x] = v
                f2 = first_wipe(rs)
                if f2 is None or f2[0] > key:
                    best = (combo, choice, rs); break
            if best: break
        if best: break
    if not best: print('  stuck'); break
    rows = best[2]; print('  flip', list(zip(best[0], best[1])))
open(sys.argv[2], 'w').write('\n'.join(''.join(r) for r in rows) + '\n')
for y, r in enumerate(rows): print('%2d|' % y + ''.join(r) + '|')
