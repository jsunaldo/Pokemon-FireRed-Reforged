"""csolve2.py (v10 copy of csolve.py: adds soft=set of window top-left (x,y) left out of the hard constraint
set -- used only for the SpaceAsteroid rock/void rim, an owner-approved exception) - exact 2x2-window tiler with COHERENCE ordering (Raikou summit, round 2).

Same acceptance rule as tilesolve/map_lint: every 2x2 window of the map (border padded by 2) must occur in a
vanilla / v3-baseline layout on the same tileset pair (or, all-primary windows, any layout on the primary).
Search: arc consistency over all windows (AC-3, trail undo) + DFS in raster order. Values are tried in order of
how often vanilla continues the already-placed NW / N / W neighbours with that value (texture-by-numbers), so the
fill reproduces real vanilla runs (cliff faces, rims, sand halos) instead of picking globally common ids.
"""
import random
from collections import defaultdict


class Unsat(Exception):
    def __init__(self, msg, cells=()):
        super().__init__(msg)
        self.cells = cells


def solve(P, W, H, domains, border, bw=2, bh=2, hint=None, seed=0, max_nodes=60000, log=print, noise=0.0,
          weight=None, raster=False, soft=frozenset()):
    """domains {(x,y): iterable ids} for every cell; hint {(x,y): id} soft preference.
    weight(x, y, v) -> extra additive score (optional). Returns {(x,y): id}."""
    S, idx, count = P.S, P.idx, P.C.count
    hint = hint or {}
    rnd = random.Random(seed)
    PW, PH = W + 4, H + 4

    def ci(x, y):
        return (y + 2) * PW + (x + 2)
    dom = [None] * (PW * PH)
    for y in range(-2, H + 2):
        for x in range(-2, W + 2):
            if 0 <= x < W and 0 <= y < H:
                dom[ci(x, y)] = set(domains[(x, y)])
            else:
                dom[ci(x, y)] = {border[(y % bh) * bw + (x % bw)]}
    wins = []
    cw = defaultdict(list)
    for y in range(-2, H + 1):
        for x in range(-2, W + 1):
            if (x, y) in soft:
                continue
            cells = (ci(x, y), ci(x + 1, y), ci(x, y + 1), ci(x + 1, y + 1))
            cw_i = len(wins)
            wins.append(cells)
            for c in cells:
                cw[c].append(cw_i)
    trail = []

    def setdom(c, new):
        trail.append((c, dom[c]))
        dom[c] = new

    def revise(wi):
        cells = wins[wi]
        d0, d1, d2, d3 = D = [dom[c] for c in cells]
        n0, n1, n2, n3 = len(d0), len(d1), len(d2), len(d3)
        k = min(range(4), key=lambda i: len(D[i]))
        k0, k1, k2, k3 = keep = (set(), set(), set(), set())
        full = False
        for v in D[k]:
            for t in idx[k].get(v, ()):
                a, b, c, d = t
                if a in d0 and b in d1 and c in d2 and d in d3:
                    if a not in k0: k0.add(a)
                    if b not in k1: k1.add(b)
                    if c not in k2: k2.add(c)
                    if d not in k3: k3.add(d)
            if len(k0) == n0 and len(k1) == n1 and len(k2) == n2 and len(k3) == n3:
                full = True
                break
        if full:
            return []
        ch = []
        for i in range(4):
            if len(keep[i]) != len(D[i]):
                if not keep[i]:
                    return None
                setdom(cells[i], keep[i])
                ch.append(cells[i])
        return ch

    fail = [None]

    def propagate(queue):
        inq = set(queue)
        queue = list(queue)
        while queue:
            wi = queue.pop()
            inq.discard(wi)
            ch = revise(wi)
            if ch is None:
                fail[0] = wi
                return False
            for c in ch:
                for w2 in cw[c]:
                    if w2 not in inq:
                        inq.add(w2)
                        queue.append(w2)
        return True

    if not propagate(range(len(wins))):
        cells = wins[fail[0]]
        xy = [((c % PW) - 2, (c // PW) - 2) for c in cells]
        raise Unsat("initial propagation wiped window at %s" % (xy,), xy)
    order_cells = [(x, y) for y in range(H) for x in range(W)]
    nodes = [0]

    import math

    def score(x, y, v):
        s = 0.0
        for (ox, oy, pos) in ((-1, -1, 3), (0, -1, 2), (-1, 0, 1), (0, 0, 0)):
            cells = (ci(x + ox, y + oy), ci(x + ox + 1, y + oy), ci(x + ox, y + oy + 1), ci(x + ox + 1, y + oy + 1))
            t = []
            ok = True
            for j, c in enumerate(cells):
                if j == pos:
                    t.append(v)
                elif len(dom[c]) == 1:
                    t.append(next(iter(dom[c])))
                else:
                    ok = False
                    break
            if ok:
                s += math.log(1 + count.get(tuple(t), 0))
        s += 0.05 * math.log(1 + P.use.get(v, 0))
        if hint.get((x, y)) == v:
            s += 1e6
        if weight:
            s += weight(x, y, v)
        if noise:
            s += noise * rnd.random()
        return s

    free = [ci(x, y) for (x, y) in order_cells]
    wwt = defaultdict(int)          # dom/wdeg: wipe counts per window

    def cellw(c):
        return 1 + sum(wwt[w] for w in cw[c])

    def pick():
        if raster:
            for c in free:
                if len(dom[c]) > 1:
                    return c
            return None
        best, bs = None, 1e18
        for c in free:
            n = len(dom[c])
            if n > 1:
                sc = n / cellw(c)
                if sc < bs:
                    best, bs = c, sc
        return best

    budget = [0]

    def dfs():
        c = pick()
        if c is None:
            return True
        nodes[0] += 1
        budget[0] -= 1
        if nodes[0] % 200 == 0:
            log(f"  dfs nodes {nodes[0]} free {sum(1 for cc in free if len(dom[cc]) > 1)} at {((c % PW) - 2, (c // PW) - 2)}")
        if nodes[0] > max_nodes:
            raise Unsat("node limit")
        if budget[0] < 0:
            raise _Restart()
        x, y = (c % PW) - 2, (c // PW) - 2
        vals = sorted(dom[c], key=lambda v: -score(x, y, v))
        for v in vals:
            mark = len(trail)
            setdom(c, {v})
            if propagate(cw[c]):
                if dfs():
                    return True
            else:
                wwt[fail[0]] += 1
            while len(trail) > mark:
                cc, old = trail.pop()
                dom[cc] = old
        return False

    class _Restart(Exception):
        pass

    def run_restarts():
        mark0 = len(trail)
        lim = 150
        while True:
            budget[0] = lim
            try:
                return dfs()
            except _Restart:
                while len(trail) > mark0:
                    cc, old = trail.pop()
                    dom[cc] = old
                lim = int(lim * 1.5)

    import sys
    sys.setrecursionlimit(100000)
    if not run_restarts():
        raise Unsat("search exhausted")
    log(f"csolve: {nodes[0]} nodes")
    return {(x, y): next(iter(dom[ci(x, y)])) for (x, y) in order_cells}
