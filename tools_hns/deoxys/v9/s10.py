"""s10.py DESIGN OUT.json : exact vanilla 2x2-window fill of a hand-drawn class design (SpaceAsteroid v9).
Classes: ' ' void (space = recoloured sea), 's' regolith shelf (Tanoby sand), '#' rock, '.' dirt floor, '=' stairs,
'a'/'b'/'c' debris rock 2x2 stamps (Tanoby sea rocks, top-left cell marked), 'o' rock forced plain 071.
Domains are the ids vanilla uses for that class; the solver only fills -- the layout is the design."""
import sys, json, os
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE.parent / 'lint' / 'crown_v2'))
import actx, csolve, kit, tilesolve as T
H_ = lambda s: {int(t, 16) for t in s.split()}
VOID = H_('12B 1D9 1D0 1D2 1E0 1E2 123 121 124 12A 12C 130 131 276')
SAND = H_('10C 10D 10E 114 115 116 11C 11D 11E 125 126 12D 12E')
SLOPE = H_('098 099 09A 0A0 0A2 0A8 0AA 0AF 0D9')
ROCK = (actx.ROCK | SLOPE | {0x207}) - H_('27A 27B 27C 31D 31F 2DB 2DC 2DD')
FLOOR = H_('349 207')
STAIR = H_('089 091')
DEBRIS = {'a': (0x110, 0x111, 0x118, 0x119), 'b': (0x1CB, 0x1CC, 0x1D3, 0x1D4), 'c': (0x212, 0x213, 0x21A, 0x21B)}
FORCE = int(os.environ.get('FORCE', '3'))
FLEX = int(os.environ.get('FLEX', '1'))
ROUND = H_('098 09A 0A8 0AA 125 126 12D 12E 10C 10E 11C 11E')
ROUNDW = float(os.environ.get('ROUNDW', '150'))
FLEXF = int(os.environ.get('FLEXF', '0'))
KEEP = {tuple(map(int, p.split(','))) for p in os.environ.get('KEEP', '').split(';') if p}

FIXED = {}
def load(path):
    rows = [r for r in Path(path).read_text().split('\n') if not r.startswith(';')]
    while rows and not rows[-1].strip(): rows.pop()
    W = max(len(r) for r in rows)
    fp = Path(str(path) + '.fix.json')
    FIXED.clear()
    if fp.exists():
        FIXED.update({tuple(map(int, k.split(','))): v for k, v in json.loads(fp.read_text()).items()})
    return [r.ljust(W) for r in rows]

_P = []
def pair():
    if not _P: _P.append(T.Pair(actx.PAIR))
    return _P[0]

def attrs_ok():
    C = kit.corpus('gTileset_GeneralSpace', 'gTileset_SeviiIslands67')
    ok = lambda m, ce: ce[0] in C.colls.get(m, ()) and ce[1] in C.elevs.get(m, ())
    return C, ok

def domains(rows):
    C, ok = attrs_ok()
    known = set(pair().idx[0].keys())
    H = len(rows); W = len(rows[0])
    def g(a, b): return rows[b][a] if 0 <= a < W and 0 <= b < H else ' '
    grp = lambda c: {'o': '#', 'a': 'r', 'b': 'r', 'c': 'r', 'A': 'r', 'z': 's', 'S': 's'}.get(c, c)
    def dist(x, y):
        me = grp(g(x, y))
        for d in range(1, 6):
            for b in range(y - d, y + d + 1):
                for a in range(x - d, x + d + 1):
                    if grp(g(a, b)) != me: return d
        return 9
    dom, D = {}, {}
    debris = {}
    for y in range(H):
        for x in range(W):
            if rows[y][x] in DEBRIS:
                t = DEBRIS[rows[y][x]]
                for i, (dx, dy) in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))): debris[(x + dx, y + dy)] = t[i]
    for y in range(H):
        for x in range(W):
            c = rows[y][x]; d = dist(x, y); D[(x, y)] = d
            if (x, y) in debris: dom[(x, y)] = {debris[(x, y)]}; continue
            if (x, y) in FIXED: dom[(x, y)] = {FIXED[(x, y)]}; continue
            if c == ' ':
                s = {m for m in VOID if ok(m, (1, 0))}
                near = any(grp(g(a, b)) not in ' r' for a in range(x - 1, x + 2) for b in range(y - 1, y + 2))
                if not near: s = {0x12B} if any(grp(g(a, b)) == 'r' for a in range(x - 1, x + 2) for b in range(y - 1, y + 2)) else {0x12B}
            elif c == 's': s = {m for m in SAND if ok(m, (0, 3))}
            elif c in 'zS': s = {m for m in SAND if ok(m, (0, 3))} | {m for m in VOID if ok(m, (1, 0))}
            elif c in '#o':
                s = {m for m in ROCK if ok(m, (1, 0))}
                if c == 'o' or d >= FORCE: s = {0x71}
            elif c == '.': s = {m for m in FLOOR if ok(m, (0, 3))}
            elif c == '=': s = set(STAIR)
            else: raise SystemExit('bad char %r at %d,%d' % (c, x, y))
            if FLEX and c in ' s#' and (x, y) not in debris:
                nbc = {g(a, b) for a in range(x - 1, x + 2) for b in range(y - 1, y + 2)} & set(' s#')
                nearfloor = any(g(a, b) in '.=' for a in range(x - 2, x + 3) for b in range(y - 2, y + 3))
                if len(nbc) > 1 and not (nearfloor and c == '#'):
                    for k in nbc - {c}:
                        if k == ' ': s = s | {m for m in VOID if ok(m, (1, 0))}
                        if k == 's': s = s | {m for m in SAND if ok(m, (0, 3))}
                        if k == '#' and not nearfloor: s = s | {m for m in ROCK if ok(m, (1, 0))}
            if FLEXF and c in '.#' and (x, y) not in KEEP:
                if any(g(a, b) == ('#' if c == '.' else '.') for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))):
                    s = s | ({m for m in ROCK if ok(m, (1, 0))} if c == '.' else {m for m in FLOOR if ok(m, (0, 3))})
            dom[(x, y)] = {m for m in s if m in known}
    return dom, D

PREF = {' ': {0x12B: 30}, 's': {0x115: 30}, 'z': {**{m: 40 for m in VOID}, 0x12B: 50}, 'S': {**{m: 40 for m in SAND}, 0x115: 50}, '#': {0x71: 30}, 'o': {}, '.': {0x349: 30}, '=': {}}
def solve(rows, seed=0, maxn=400000):
    dom, D = domains(rows)
    H = len(rows); W = len(rows[0])
    own = {' ': VOID, 's': SAND, '#': ROCK, 'o': {0x71}, '.': FLOOR, '=': STAIR}
    def wt(x, y, v):
        c = rows[y][x]
        s = PREF.get(c, {}).get(v, 0.0) + (100.0 if v in own.get(c, ()) else 0.0)
        if c == '#' and v == 0x71: s += 200.0 if D[(x, y)] >= 2 else 40.0
        if v in ROUND: s += ROUNDW
        return s
    return csolve.solve(pair(), W, H, dom, (0x12B,) * 4, max_nodes=maxn, log=lambda *a: None, weight=wt, seed=seed)

if __name__ == '__main__':
    rows = load(sys.argv[1])
    try:
        ids = solve(rows, maxn=int(os.environ.get('MAXN', '400000')), seed=int(os.environ.get('SEED', '0')))
    except csolve.Unsat as e:
        print('UNSAT', e); sys.exit(2)
    json.dump({'%d,%d' % k: v for k, v in ids.items()}, open(sys.argv[2], 'w'))
    print('solved ->', sys.argv[2])
