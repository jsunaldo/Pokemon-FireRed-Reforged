"""solve.py DESIGN OUT.json : SpaceAsteroid v10 tiler.

Interior (every 2x2 window with no void cell, plus all-void windows): exact vanilla windows, as map_lint.
Outer rim (windows that mix void with rock/floor): owner-approved exception (2026-11-30), left out of the hard
set; the search still prefers vanilla rim pairings (coherence score) and a hill-climb then minimises the
number of non-vanilla rim windows. Prints the rim exceptions."""
import sys, json, os
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE.parent / 'lint' / 'crown_v2'))
import actx, kit, tilesolve as T
import csolve2 as CS
Hx = lambda s: {int(t, 16) for t in s.split()}
RIMV = Hx('276 26B 26D 26F 270 271 272 273 274 278 279 27D 27F')
RIMR = Hx('071 073 075 079 07B 07C 07D 27A 27B 27C 06C 06D 0B3 072 070 0B2 0BA 0BB 06B')
DEB = (0x244, 0x245, 0x24C, 0x24D)
VOID = 0x276

def load(path):
    rows = Path(path).read_text().rstrip('\n').split('\n')
    W = max(len(r) for r in rows)
    return [r.ljust(W) for r in rows]

_P = []
def pair():
    if not _P: _P.append(T.Pair(actx.PAIR))
    return _P[0]

def classes(rows):
    H, W = len(rows), len(rows[0])
    deb = {}
    for y in range(H):
        for x in range(W):
            if rows[y][x] == 'D':
                for i, (a, b) in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))): deb[(x + a, y + b)] = DEB[i]
    C = [[('r' if (x, y) in deb else {' ': '~', '#': '#', '.': '.', '=': '='}[rows[y][x]]) for x in range(W)] for y in range(H)]
    return C, deb

FLEX = int(os.environ.get('FLEX', '1'))
KEEPF = set()          # cells that must stay floor (objects, walk spots); set by the caller

def setup(rows):
    P = pair()
    C, deb = classes(rows)
    H, W = len(C), len(C[0])
    g = lambda x, y: C[y][x] if 0 <= x < W and 0 <= y < H else '~'
    known = set(P.idx[0].keys())
    colok = lambda m, col: col in {c for (c, e) in P.attr.get(m, {})}
    I = actx.index()
    ROCKS = {m for m in actx.ROCK if colok(m, 1) and m in known}
    FLOORS = {m for m in actx.DIRT if colok(m, 0) and m in known}
    ROCKS0 = {m for m in RIMR if colok(m, 1)}
    FAR = int(os.environ.get('FAR', '3'))
    def fdist(x, y):
        for d in range(1, FAR):
            for b in range(y - d, y + d + 1):
                for a in range(x - d, x + d + 1):
                    if g(a, b) in '.=': return d
        return FAR
    dom, rim, bad, pref = {}, set(), [], {}
    for y in range(H):
        for x in range(W):
            c = g(x, y)
            if (x, y) in deb: dom[(x, y)] = {deb[(x, y)]}; continue
            nb = {g(a, b) for a in range(x - 1, x + 2) for b in range(y - 1, y + 2)}
            isrim = '~' in nb and (nb - {'~', 'r'})
            k9 = set(I.k9.get(actx.key9(g, x, y), ()))
            if not k9 and not isrim: bad.append((x, y))
            pref[(x, y)] = k9
            if c == '~':
                d = {VOID} | (RIMV if isrim else set())
            elif c == '#':
                dist = fdist(x, y)
                d = set(ROCKS) if dist <= FAR - 1 else {0x71}
                if isrim: d = (RIMR & ROCKS0) | {0x71} | (d if dist <= 2 else set()); rim.add((x, y))
                elif FLEX == 1 and '.' in nb and '=' not in nb: d |= FLOORS
            elif c == '.':
                d = set(FLOORS)
                if FLEX and '#' in nb and (x, y) not in KEEPF and '=' not in nb and '~' not in {g(a, b) for a in range(x - 2, x + 3) for b in range(y - 2, y + 3)}:
                    d |= ROCKS
            elif c == '=':
                d = {m for m in k9 if actx.cls(m) == '='} or set(actx.STAIR)
            dom[(x, y)] = {m for m in d if m in known or m == VOID}
            if not dom[(x, y)]: bad.append((x, y))
    soft = set()
    for y in range(-2, H + 1):
        for x in range(-2, W + 1):
            k = {g(x, y), g(x + 1, y), g(x, y + 1), g(x + 1, y + 1)}
            if '~' in k and (k - {'~', 'r'}):
                soft.add((x, y))
    setup.pref = pref
    return C, dom, soft, bad

def style(C, x, y):
    """Birth Island rim grammar: preferred ids for a rim cell from where the void is."""
    H, W = len(C), len(C[0])
    g = lambda a, b: C[b][a] if 0 <= a < W and 0 <= b < H else '~'
    v = lambda a, b: g(a, b) in '~r'
    c = g(x, y)
    if c == '~':
        if not v(x, y - 1): return {0x26B}
        if not v(x + 1, y): return {0x274, 0x270}
        if not v(x - 1, y): return {0x272, 0x271}
        if not v(x + 1, y - 1): return {0x278}
        if not v(x - 1, y - 1): return {0x279}
        return {VOID}
    if c != '#': return set()
    n, s_, w, e = v(x, y - 1), v(x, y + 1), v(x - 1, y), v(x + 1, y)
    if n and w: return {0x27A}
    if n and e: return {0x27C}
    if n: return {0x27B}
    if s_ and w: return {0x07B}
    if s_ and e: return {0x07D}
    if s_: return {0x07C}
    if w: return {0x073}
    if e: return {0x075}
    if v(x, y + 2) and not v(x - 1, y + 1) and not v(x + 1, y + 1): return {0x07C}
    return set()

SW = float(os.environ.get('SW', '300'))

def wins_bad(P, ids, W, H, soft_only=None):
    get = lambda x, y: ids.get((x, y), VOID)
    out = []
    for y in range(-2, H + 1):
        for x in range(-2, W + 1):
            if soft_only is not None and (x, y) not in soft_only: continue
            t = (get(x, y), get(x + 1, y), get(x, y + 1), get(x + 1, y + 1))
            if t not in P.S: out.append((x, y, t))
    return out

def climb(P, ids, dom, soft, W, H, rounds=6, C=None):
    """Greedy: change one rim cell at a time when that lowers the count of non-vanilla windows around it
    without breaking any hard window."""
    get = lambda x, y: ids.get((x, y), VOID)
    def local(x, y):
        hard_bad = soft_bad = 0
        for (ax, ay) in ((x - 1, y - 1), (x, y - 1), (x - 1, y), (x, y)):
            t = (get(ax, ay), get(ax + 1, ay), get(ax, ay + 1), get(ax + 1, ay + 1))
            if t not in P.S:
                if (ax, ay) in soft: soft_bad += 1
                else: hard_bad += 1
        return hard_bad, soft_bad
    cells = sorted({(a, b) for (x, y) in soft for a in (x, x + 1) for b in (y, y + 1) if (a, b) in dom and len(dom[(a, b)]) > 1})
    for r in range(rounds):
        moved = 0
        for c in cells:
            cur = ids[c]; hb, sb = local(*c)
            st = style(C, *c) if C else set()
            pen = lambda v: (0 if (v in st or not st) else 3)
            best = (hb, sb + pen(cur), 0 if cur == VOID or cur == 0x71 else 1, cur)
            for v in dom[c]:
                if v == cur: continue
                ids[c] = v; h2, s2 = local(*c)
                key = (h2, s2 + pen(v), 0 if v == VOID or v == 0x71 else 1, v)
                if h2 <= hb and key < best: best = key
            ids[c] = best[3]
            if best[3] != cur: moved += 1
        if not moved: break
    return ids

def solve(rows, seed=0, maxn=400000):
    P = pair()
    C, dom, soft, bad = setup(rows)
    H, W = len(C), len(C[0])
    pref = setup.pref
    STY = {(x, y): style(C, x, y) for y in range(H) for x in range(W)}
    def wt(x, y, v):
        c = C[y][x]
        st = STY.get((x, y), ())
        if c == '~': return (SW if v in st else 0.0) + (float(os.environ.get('VW', '0')) if v == VOID else 0.0)
        s = SW if v in st else 0.0
        if actx.cls(v) == c: s += float(os.environ.get('CW', '1000'))
        if v in pref[(x, y)]: s += 8.0
        if c == '#' and v == 0x71: s += 3.0
        if c == '.' and v == 0x349: s += 2.0
        return s
    ids = CS.solve(P, W, H, dom, (VOID,) * 4, max_nodes=maxn, log=lambda *a: None, weight=wt, seed=seed, soft=soft)
    ids = climb(P, ids, dom, soft, W, H, C=C)
    return ids, soft

KEEP_DEFAULT = []
if __name__ == '__main__':
    rows = load(sys.argv[1])
    KEEPF.update(KEEP_DEFAULT)
    kf = Path(sys.argv[1] + '.keep')
    if kf.exists(): KEEPF.update(tuple(map(int, p.split(','))) for p in kf.read_text().split())
    try:
        ids, soft = solve(rows, seed=int(os.environ.get('SEED', '0')), maxn=int(os.environ.get('MAXN', '400000')))
    except CS.Unsat as e:
        print('UNSAT', e, getattr(e, 'cells', '')); sys.exit(2)
    P = pair(); H, W = len(rows), len(rows[0])
    hard = [w for w in wins_bad(P, ids, W, H) if (w[0], w[1]) not in soft]
    rimx = wins_bad(P, ids, W, H, soft)
    print('hard (interior) violations:', len(hard), hard[:10])
    print('rim exceptions:', len(rimx))
    json.dump({'%d,%d' % k: v for k, v in ids.items()}, open(sys.argv[2], 'w'))
    print('->', sys.argv[2])
