"""bandsolve.py - the tilesolve acceptance rule (every 2x2 window, border padded, occurs in the vanilla corpus
of the tileset pair), searched region by region.

Global arc consistency over the whole map, then a scan-order DFS restricted to one region at a time (regions in
the order given); a region's result is committed before the next one starts. Nothing is relaxed: a returned
tiling satisfies every window, or Fail is raised naming the region and the first unresolved cell."""
import sys
import time
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tilesolve as T  # noqa: E402


def solve(P, W, H, domains, regions, border, bw=2, bh=2, pref=None, max_nodes=4000, log=print):
    S, idx = P.S, P.idx
    dom = {}
    for y in range(-2, H + 2):
        for x in range(-2, W + 2):
            if 0 <= x < W and 0 <= y < H:
                dom[(x, y)] = frozenset(domains[(x, y)])
            else:
                dom[(x, y)] = frozenset({border[(y % bh) * bw + (x % bw)]})
    wins, cellwins = [], defaultdict(list)
    for y in range(-2, H + 1):
        for x in range(-2, W + 1):
            cells = ((x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1))
            for c in cells:
                cellwins[c].append(len(wins))
            wins.append(cells)

    idx_edge = getattr(P, "idx_edge", idx)
    inside = lambda c: 0 <= c[0] < W and 0 <= c[1] < H
    edge_win = [not all(inside(c) for c in cells) for cells in wins]

    def revise(d, wi):
        cells = wins[wi]
        idx = idx_edge if edge_win[wi] else P.idx
        D = [d[c] for c in cells]
        k = min(range(4), key=lambda i: len(D[i]))
        keep = [set(), set(), set(), set()]
        for v in D[k]:
            for t in idx[k].get(v, ()):
                if t[0] in D[0] and t[1] in D[1] and t[2] in D[2] and t[3] in D[3]:
                    keep[0].add(t[0]); keep[1].add(t[1]); keep[2].add(t[2]); keep[3].add(t[3])
        ch = []
        for i in range(4):
            if len(keep[i]) != len(D[i]):
                if not keep[i]:
                    return None
                d[cells[i]] = frozenset(keep[i])
                ch.append(cells[i])
        return ch

    def propagate(d, queue):
        inq = set(queue)
        queue = list(queue)
        while queue:
            wi = queue.pop()
            inq.discard(wi)
            ch = revise(d, wi)
            if ch is None:
                return wins[wi]
            for c in ch:
                for w2 in cellwins[c]:
                    if w2 not in inq:
                        inq.add(w2)
                        queue.append(w2)
        return None

    bad = propagate(dom, range(len(wins)))
    if bad:
        e = T.Fail("initial propagation wiped window " + str(bad) + " " + str([sorted(f"{v:03X}" for v in domains.get(c, ())) for c in bad]))
        e.cells = bad
        raise e
    log("  AC ok")

    def order(c, vals):
        vals = list(vals)
        vals.sort(key=lambda v: (-(pref(c, v) if pref else 0), -P.use[v], v))
        return vals

    base = dict(dom)
    committed = {}
    for ri, reg in enumerate(regions):
        # reg = (search cells, commit cells): search a look-ahead window, keep only the commit part
        search, commit = reg if isinstance(reg, tuple) else (reg, reg)
        d0 = dict(base)
        for c, v in committed.items():
            d0[c] = frozenset((v,))
        bad = propagate(d0, [w for c in committed for w in cellwins[c]])
        if bad:
            raise T.Fail(f"region {ri}: committed cells inconsistent at {bad}")
        cells = [c for c in search if len(d0[c]) > 1]
        cells.sort(key=lambda c: (c[1], c[0]))
        nodes = [0]
        t0 = time.time()
        deepest = [0]

        def dfs(d, i):
            nodes[0] += 1
            if nodes[0] > max_nodes:
                e = T.Fail(f"region {ri}: node limit; hardest cell {cells[deepest[0]] if cells else None}")
                e.cells = (cells[deepest[0]],) if cells else ()
                raise e
            # most-constrained cell first (ties: scan order)
            best, bl = None, 10 ** 9
            for k, c in enumerate(cells):
                n = len(d[c])
                if 1 < n < bl:
                    best, bl = k, n
                    if n == 2:
                        break
            if best is None:
                return d
            c = cells[best]
            for v in order(c, d[c]):
                d2 = dict(d)
                d2[c] = frozenset((v,))
                if propagate(d2, cellwins[c]) is None:
                    r = dfs(d2, i + 1)
                    if r is not None:
                        return r
                else:
                    deepest[0] = best
            return None

        r = dfs(d0, 0)
        if r is None:
            e = T.Fail(f"region {ri}: exhausted")
            e.cells = (cells[deepest[0]],) if cells else ()
            raise e
        for c in commit:
            committed[c] = next(iter(r[c]))
        dom = r
        log(f"  region {ri}: {len(cells)} cells, {nodes[0]} nodes, {time.time() - t0:.1f}s")
    return {(x, y): committed.get((x, y), next(iter(dom[(x, y)]))) for y in range(H) for x in range(W)}
