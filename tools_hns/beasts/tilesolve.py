"""tilesolve.py - exact seam solver for the beast-home maps.

Not an anneal and not "closest fit": every cell gets a metatile from a class
domain (wall, water, plateau rim, ...), and the solver keeps ONLY assignments
where every 2x2 window (border padded, same as map_lint) already occurs in a
vanilla / v3-baseline layout on the same tileset pair. If no assignment
exists it says so and the design (mask) is changed, never the rule.
"""
import sys
import random
from collections import defaultdict, Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "lint" / "crown_v2"))
import kit  # noqa: E402


class Pair:
    def __init__(self, pair):
        self.pair = pair
        C = kit.corpus(*pair)
        self.C = C
        S = set(C.win)
        S |= kit.primary_windows(pair[0])
        self.S = S
        self.idx = [defaultdict(list) for _ in range(4)]
        for t in S:
            for i in range(4):
                self.idx[i][t[i]].append(t)
        # most common (col, elev) per id, and per id usage
        self.attr = defaultdict(Counter)
        self.use = Counter()
        for l in kit.vanilla_layouts().values():
            same_p, same_s = l.primary == pair[0], l.secondary == pair[1]
            if not (same_p or same_s):
                continue
            for r in l.blocks:
                m = r & 0x3FF
                if (m < 640 and same_p) or (m >= 640 and same_s):
                    self.attr[m][((r >> 10) & 3, r >> 12)] += 1
                    self.use[m] += 1

    def block(self, mid, want_elev=None, want_col=None):
        opts = self.attr.get(mid)
        if not opts:
            return (mid, 0, 3)
        cand = list(opts.items())
        if want_col is not None:
            c2 = [(k, n) for k, n in cand if k[0] == want_col]
            cand = c2 or cand
        if want_elev is not None:
            c2 = [(k, n) for k, n in cand if k[1] == want_elev]
            cand = c2 or cand
        (col, el), _ = max(cand, key=lambda kn: kn[1])
        return (mid, col, el)


class Fail(Exception):
    cells = ()


def solve(pair, W, H, domains, border=(0x291,) * 4, bw=2, bh=2, pref=None, seed=0, max_nodes=20000, log=print, free_edges=None, scan=False, free_sides=None, raster=False, ylimit=None):
    """domains: {(x, y): iterable of ids} for EVERY map cell. Returns {(x,y): id}."""
    P = Pair(pair) if not isinstance(pair, Pair) else pair
    S, idx = P.S, P.idx
    rnd = random.Random(seed)
    dom = {}
    for y in range(-2, H + 2):
        for x in range(-2, W + 2):
            if 0 <= x < W and 0 <= y < H:
                dom[(x, y)] = set(domains[(x, y)])
            elif free_edges is not None and (free_sides is None or (free_sides.get('L') and x < 0) or (free_sides.get('R') and x >= W) or (free_sides.get('T') and y < 0) or (free_sides.get('B') and y >= H)):
                dom[(x, y)] = set(free_edges)
            else:
                dom[(x, y)] = {border[(y % bh) * bw + (x % bw)]}
    wins = []
    cellwins = defaultdict(list)
    for y in range(-2, H + 1):
        for x in range(-2, W + 1):
            cells = ((x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1))
            wi = len(wins)
            wins.append(cells)
            for c in cells:
                cellwins[c].append(wi)

    def revise(d, wi):
        cells = wins[wi]
        D = [d[c] for c in cells]
        k = min(range(4), key=lambda i: len(D[i]))
        keep = [set(), set(), set(), set()]
        for v in D[k]:
            for t in idx[k].get(v, ()):
                if t[0] in D[0] and t[1] in D[1] and t[2] in D[2] and t[3] in D[3]:
                    keep[0].add(t[0]); keep[1].add(t[1]); keep[2].add(t[2]); keep[3].add(t[3])
        changed = []
        for i in range(4):
            if keep[i] != D[i]:
                if not keep[i]:
                    return None
                trail.append((cells[i], D[i]))
                d[cells[i]] = keep[i]
                changed.append(cells[i])
        return changed

    fail_info = [None]
    trail = []

    def propagate(d, queue):
        inq = set(queue)
        queue = list(queue)
        while queue:
            wi = queue.pop()
            inq.discard(wi)
            ch = revise(d, wi)
            if ch is None:
                fail_info[0] = wi
                return False
            for c in ch:
                for w2 in cellwins[c]:
                    if w2 not in inq:
                        inq.add(w2)
                        queue.append(w2)
        return True

    if not propagate(dom, range(len(wins))):
        wi = fail_info[0]
        cells = wins[wi]
        e = Fail("no assignment satisfies the vanilla windows for this mask (initial propagation); wiped window at "
                 + str(cells) + " domains " + str([sorted(f"{v:03X}" for v in dom[c])[:12] for c in cells]))
        e.cells = cells
        raise e
    nodes = [0]
    keys_free = sorted((c for c in dom if 0 <= c[0] < W and 0 <= c[1] < H), key=lambda c: (c[1], c[0]))
    keys_all = keys_free
    if ylimit is not None:
        keys_free = [c for c in keys_free if c[1] <= ylimit]

    def order(c, vals):
        vals = list(vals)
        if pref:
            vals.sort(key=lambda v: (-pref(c, v), -(P.use[v] * (0.3 + 1.4 * rnd.random())) if seed else -P.use[v], v))
        else:
            vals.sort(key=lambda v: (-(P.use[v] * (0.3 + 1.4 * rnd.random())) if seed else -P.use[v], v))
        return vals

    def dfs(d):
        nodes[0] += 1
        if nodes[0] % 100 == 0:
            _u = [c for c in keys_free if len(d[c]) > 1]
            log(f'  node {nodes[0]} unresolved {len(_u)} first {_u[0] if _u else None} dom {sorted(d[_u[0]]) if _u else None}')
        if nodes[0] > max_nodes:
            raise Fail("node limit")
        best = None
        bl = 10 ** 9
        for c in keys_free:
            n = len(d[c])
            if scan or raster:
                if n > 1:
                    best = c
                    break
                continue
            if 1 < n < bl:
                best, bl = c, n
                if n == 2:
                    break
        if best is None:
            return True
        old = d[best]
        for v in order(best, old):
            mark = len(trail)
            trail.append((best, old))
            d[best] = {v}
            if propagate(d, cellwins[best]):
                if dfs(d):
                    return True
            while len(trail) > mark:
                c, o = trail.pop()
                d[c] = o
        return False

    ok = dfs(dom)
    res = dom
    if not ok:
        raise Fail("search exhausted: the mask has no valid tiling")
    log(f"solver: {nodes[0]} nodes")
    return {c: next(iter(res[c])) for c in keys_free}


def solve_banded(pair, W, H, domains, border, band=12, tries=8, log=print, seed=0, **kw):
    """Solve top-down in horizontal bands with restarts: each band is solved (several random value orderings if
    needed) and frozen before the next; if a later band cannot be solved, the previous band is re-drawn.
    Every accepted cell still satisfies the exact vanilla 2x2 window rule."""
    P = Pair(pair) if not isinstance(pair, Pair) else pair
    dom = {c: list(v) for c, v in domains.items()}
    bands = []
    y0 = 0
    while y0 < H:
        bands.append((y0, min(H - 1, y0 + band - 1)))
        y0 = bands[-1][1] + 1
    kw.pop("raster", None)
    mn = kw.pop("max_nodes", 1500)
    budget = [60 * len(bands) * tries]

    def rec(i, done):
        if i == len(bands):
            return done
        by0, by1 = bands[i]
        for t in range(tries):
            if budget[0] <= 0:
                raise Fail("band search budget exhausted at band %d" % i)
            budget[0] -= 1
            d2 = {c: ([done[c]] if c in done else dom[c]) for c in dom}
            try:
                res = solve(P, W, H, d2, border=border, ylimit=by1, seed=(seed * 1000 + i * 31 + t + (1 if (t or seed) else 0)) if (t or seed) else 0, max_nodes=mn, log=lambda *a: None, **kw)
            except Fail as e:
                continue
            nd = dict(done)
            for (x, y), v in res.items():
                if y <= by1:
                    nd[(x, y)] = v
            r = rec(i + 1, nd)
            if r is not None:
                return r
        return None

    r = rec(0, {})
    if r is None:
        raise Fail("banded search exhausted")
    return r
