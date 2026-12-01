"""two.py DESIGN OUT.json : SpaceAsteroid v10, two stages.
1. interior: the design solved in a solid-rock world (void read as rock, border 071), every window exact vanilla;
   then lnsclean turns stray far-rock cliff pieces back into plain 071.
2. rim: cut the silhouette; void cells may take the Birth Island rim lips, the outermost rock ring the Birth
   Island edge pieces (27A/27B/27C top, 073 west, 075 east, 07B/07C/07D bottom faces); everything else is frozen.
   Windows mixing void with rock are the owner-approved exception (left soft); all other windows stay exact."""
import sys, os, json, subprocess
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import solve as S
import csolve2 as CS
import actx
TMP = Path(os.environ.get('TMPD', '/tmp'))

def stage1(rows):
    P = S.pair()
    C, deb = S.classes(rows)
    H, W = len(C), len(C[0])
    R = [''.join('#' if c in '~r' else c for c in r) for r in C]
    g = lambda x, y: R[y][x] if 0 <= x < W and 0 <= y < H else '#'
    known = set(P.idx[0].keys())
    colok = lambda m, col: col in {c for (c, e) in P.attr.get(m, {})}
    ROCKS = {m for m in actx.ROCK if colok(m, 1) and m in known}
    FLOORS = {m for m in actx.DIRT if colok(m, 0) and m in known}
    I = actx.index()
    dom = {}
    def far(x, y, k):
        return all(g(a, b) == '#' for a in range(x - k, x + k + 1) for b in range(y - k, y + k + 1))
    for y in range(H):
        for x in range(W):
            c = g(x, y)
            if c == '#': dom[(x, y)] = {0x71} if far(x, y, int(os.environ.get('FAR1', '4'))) else set(ROCKS)
            elif c == '.': dom[(x, y)] = set(FLOORS)
            else: dom[(x, y)] = set(actx.STAIR)
    pref = {(x, y): set(I.k9.get(actx.key9(g, x, y), ())) for y in range(H) for x in range(W)}
    def wt(x, y, v):
        s = 0.0
        if v in pref[(x, y)]: s += 8.0
        if v == 0x71: s += 3.0
        if v == 0x349: s += 2.0
        return s
    return CS.solve(P, W, H, dom, (0x71,) * 4, max_nodes=int(os.environ.get('MAXN', '400000')), log=lambda *a: None, weight=wt,
                    seed=int(os.environ.get('SEED', '0')))

def stage2(rows, ids):
    P = S.pair()
    C, deb = S.classes(rows)
    H, W = len(C), len(C[0])
    g = lambda x, y: C[y][x] if 0 <= x < W and 0 <= y < H else '~'
    colok = lambda m, col: col in {c for (c, e) in P.attr.get(m, {})}
    RIMR = {m for m in S.RIMR if colok(m, 1)}
    dom, sty = {}, {}
    ring = set()
    for y in range(H):
        for x in range(W):
            c = g(x, y)
            nb = {g(a, b) for a in range(x - 1, x + 2) for b in range(y - 1, y + 2)}
            if (x, y) in deb: dom[(x, y)] = {deb[(x, y)]}; continue
            if c == '~':
                dom[(x, y)] = {S.VOID} | (S.RIMV if (nb - {'~', 'r'}) else set())
            elif c == '#' and '~' in nb:
                dom[(x, y)] = RIMR | {0x71, ids[(x, y)]}; ring.add((x, y))
            else:
                dom[(x, y)] = {ids[(x, y)]}
            sty[(x, y)] = S.style(C, x, y)
    # second ring may relax to plain rock / face so the edge pieces fit
    for (x, y) in list(ring):
        for (a, b) in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if (a, b) in dom and (a, b) not in ring and g(a, b) == '#' and actx.cls(ids[(a, b)]) == '#':
                dom[(a, b)] = dom[(a, b)] | {0x71, 0x7C, 0x73, 0x75}
    soft = set()
    for y in range(-2, H + 1):
        for x in range(-2, W + 1):
            k = {g(x, y), g(x + 1, y), g(x, y + 1), g(x + 1, y + 1)}
            if '~' in k and (k - {'~', 'r'}): soft.add((x, y))
    SW = float(os.environ.get('SW', '300'))
    def wt(x, y, v):
        s = SW if v in sty.get((x, y), ()) else 0.0
        if v == ids.get((x, y)): s += 5.0
        return s
    out = CS.solve(P, W, H, dom, (S.VOID,) * 4, max_nodes=int(os.environ.get('MAXN2', '200000')), log=lambda *a: None, weight=wt, soft=soft)
    out = S.climb(P, out, dom, soft, W, H, C=C)
    return out, soft

def auto_rim(rows, ids):
    """Deterministic Birth Island rim (no search): the ring of rock cells touching the void and the void lips."""
    C, deb = S.classes(rows)
    H, W = len(C), len(C[0])
    g = lambda x, y: C[y][x] if 0 <= x < W and 0 <= y < H else '~'
    V = lambda x, y: g(x, y) in '~r'
    out = dict(ids)
    ring, lips = set(), set()
    for y in range(H):
        for x in range(W):
            if (x, y) in deb: out[(x, y)] = deb[(x, y)]; continue
            c = g(x, y)
            if c == '~':
                out[(x, y)] = S.VOID
                continue
            if c != '#': continue
            n, s_, w, e = V(x, y - 1), V(x, y + 1), V(x - 1, y), V(x + 1, y)
            nw, ne, sw, se = V(x - 1, y - 1), V(x + 1, y - 1), V(x - 1, y + 1), V(x + 1, y + 1)
            if not (n or s_ or w or e or nw or ne or sw or se): continue
            ring.add((x, y))
            if n and w: t = 0x27A
            elif n and e: t = 0x27C
            elif n: t = 0x27B
            elif s_ and w: t = 0x7B
            elif s_ and e: t = 0x7D
            elif s_: t = 0x7C
            elif w: t = 0x73
            elif e: t = 0x75
            elif nw: t = 0x73
            elif ne: t = 0x75
            else: t = 0x7C
            out[(x, y)] = t
    T = lambda x, y: out.get((x, y)) if 0 <= x < W and 0 <= y < H and g(x, y) == '#' else None
    WEST, EAST, FACE = {0x73, 0x7B}, {0x75, 0x7D}, {0x7B, 0x7C, 0x7D}
    for y in range(H):
        for x in range(W):
            if g(x, y) != '~' or (x, y) in deb: continue
            t = S.VOID
            if T(x, y - 1) in FACE: t = 0x26B
            elif T(x + 1, y) in WEST: t = 0x274 if T(x + 1, y - 1) in WEST else 0x270
            elif T(x - 1, y) in EAST: t = 0x272 if T(x - 1, y - 1) in EAST else 0x271
            elif T(x + 1, y - 1) == 0x7B: t = 0x278
            elif T(x - 1, y - 1) == 0x7D: t = 0x279
            out[(x, y)] = t
            if t != S.VOID: lips.add((x, y))
    soft = set()
    for y in range(-2, H + 1):
        for x in range(-2, W + 1):
            cells = ((x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1))
            k = {g(*c) for c in cells}
            if ('~' in k and (k - {'~', 'r'})) or any(c in ring or c in lips for c in cells): soft.add((x, y))
    return out, soft, ring

if __name__ == '__main__':
    rows = S.load(sys.argv[1])
    H, W = len(rows), len(rows[0])
    try:
        ids1 = stage1(rows)
    except CS.Unsat as e:
        print('stage1 UNSAT', e); sys.exit(2)
    p1 = TMP / 'st1.json'; p1c = TMP / 'st1c.json'
    json.dump({'%d,%d' % k: v for k, v in ids1.items()}, open(p1, 'w'))
    if os.environ.get('CLEAN', '1') == '1':
        subprocess.run([sys.executable, str(HERE.parent / 'lnsclean.py'), str(p1), str(p1c), '1'], cwd=str(HERE.parent),
                       env=dict(os.environ, ROUNDS='3'), check=True, stdout=subprocess.DEVNULL)
        ids1 = {tuple(map(int, k.split(','))): v for k, v in json.load(open(p1c)).items()}
    ids, soft, ring = auto_rim(rows, ids1)
    P = S.pair()
    hard = [w for w in S.wins_bad(P, ids, W, H) if (w[0], w[1]) not in soft]
    rimx = S.wins_bad(P, ids, W, H, soft)
    print('hard (interior) violations:', len(hard), hard[:10])
    print('rim exceptions:', len(rimx))
    json.dump({'%d,%d' % k: v for k, v in ids.items()}, open(sys.argv[2], 'w'))
    print('->', sys.argv[2])
