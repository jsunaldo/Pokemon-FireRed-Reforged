"""localsolve.py - exact min-conflict tiler. Same acceptance rule as tilesolve (every 2x2 window, border padded,
occurs in the vanilla/baseline corpus of the tileset pair); it only differs in HOW it finds a tiling: random-restart
min-conflict instead of arc-consistent DFS. It returns only a zero-violation tiling or raises."""
import random
from collections import defaultdict


def solve(P, W, H, domains, border=(0x291,) * 4, bw=2, bh=2, pref=None, seed=0, iters=400000, log=print, noise=0.03):
    S = P.S
    rnd = random.Random(seed)

    def bid(x, y):
        return border[(y % bh) * bw + (x % bw)]
    dom = {c: list(v) for c, v in domains.items()}
    cur = {}
    for c, v in dom.items():
        if pref:
            best = max(pref(c, x) for x in v)
            cand = [x for x in v if pref(c, x) == best]
        else:
            cand = v
        cur[c] = rnd.choice(cand)

    def g(x, y):
        if 0 <= x < W and 0 <= y < H:
            return cur[(x, y)]
        return bid(x, y)

    def wbad(x, y):
        return 0 if (g(x, y), g(x + 1, y), g(x, y + 1), g(x + 1, y + 1)) in S else 1

    bad = set()
    for y in range(-1, H):
        for x in range(-1, W):
            if wbad(x, y):
                bad.add((x, y))
    free = {c for c, v in dom.items() if len(v) > 1}
    log(f"local: start {len(bad)} bad windows, {len(free)} free cells")
    # support: for a cell, local cost for each candidate value
    def cost_at(c, v):
        x, y = c
        old = cur[c]
        cur[c] = v
        n = 0
        for wx in (x - 1, x):
            for wy in (y - 1, y):
                n += wbad(wx, wy)
        cur[c] = old
        return n
    stall = 0
    for it in range(iters):
        if not bad:
            log(f"local: solved in {it} moves")
            return dict(cur)
        wx, wy = rnd.choice(tuple(bad))
        cells = [c for c in ((wx, wy), (wx + 1, wy), (wx, wy + 1), (wx + 1, wy + 1)) if c in free]
        if not cells:
            stall += 1
            if stall > 50000:
                break
            continue
        c = rnd.choice(cells)
        if rnd.random() < noise:
            v = rnd.choice(dom[c])
        else:
            scores = []
            for v in dom[c]:
                s = cost_at(c, v) * 10 - (pref(c, v) if pref else 0) + rnd.random()
                scores.append((s, v))
            v = min(scores)[1]
        if v != cur[c]:
            cur[c] = v
            x, y = c
            for ax in (x - 1, x):
                for ay in (y - 1, y):
                    if wbad(ax, ay):
                        bad.add((ax, ay))
                    else:
                        bad.discard((ax, ay))
    log(f"local: gave up with {len(bad)} bad windows")
    e = RuntimeError(f"local solve failed, {len(bad)} bad windows left: {sorted(bad)[:60]}")
    e.cur, e.bad = dict(cur), sorted(bad)
    raise e
