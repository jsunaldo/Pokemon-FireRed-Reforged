"""fixmask.py - class-level repair of a design mask.

Maps every vanilla 2x2 window of ids to a window of classes (class = the design class whose domain contains
the id), and keeps the set of class windows vanilla actually contains. A mask whose every 2x2 class window
(border padded) is in that set can nearly always be solved exactly; `repair` flips non-hard cells (greedy
min-conflict, deterministic) until it is, so the design changes to what the tileset can draw -- never the rule."""
import random
from collections import Counter


def class_windows(P, classes):
    inv = {}
    for c, d in classes.items():
        for i in d["domain"]:
            inv.setdefault(i, set()).add(c)
    out = set()
    for t in P.S:
        opts = [inv.get(i) for i in t]
        if any(o is None for o in opts):
            continue
        # ids may be in several classes: add all combinations (small)
        import itertools
        for combo in itertools.product(*[sorted(o) for o in opts]):
            out.add(combo)
    return out


def bad_windows(grid, W, H, ok, border_cls):
    def c(x, y):
        return grid[y][x] if 0 <= x < W and 0 <= y < H else border_cls
    bad = []
    for y in range(-1, H):
        for x in range(-1, W):
            w = (c(x, y), c(x + 1, y), c(x, y + 1), c(x + 1, y + 1))
            if w not in ok:
                bad.append((x, y))
    return bad


def repair(rows, leg, classes, P, hard=(), border_cls="W", flip_to=None, iters=4000, seed=1, protect=()):
    """rows: list[str] mask; returns new rows. flip_to: allowed class chars for flips (default: all in leg)."""
    H, W = len(rows), len(rows[0])
    ok = class_windows(P, classes)
    chars = flip_to or [ch for ch in leg if leg[ch] in classes and ch not in protect]
    g = [[leg[ch] for ch in r] for r in rows]
    inv = {leg[ch]: ch for ch in leg}
    hard = set(hard)
    rnd = random.Random(seed)
    cur = bad_windows(g, W, H, ok, border_cls)
    start = len(cur)
    for it in range(iters):
        if not cur:
            break
        x, y = rnd.choice(cur)
        cells = [(x + dx, y + dy) for dx in (0, 1) for dy in (0, 1) if 0 <= x + dx < W and 0 <= y + dy < H and (x + dx, y + dy) not in hard]
        best = None
        for (cx, cy) in cells:
            old = g[cy][cx]
            for cl in set(leg[ch] for ch in chars):
                if cl == old:
                    continue
                g[cy][cx] = cl
                n = len(bad_windows_local(g, W, H, ok, border_cls, cx, cy))
                base = len(bad_windows_local_with(g, W, H, ok, border_cls, cx, cy, old))
                score = n - base + rnd.random() * 0.1
                if best is None or score < best[0]:
                    best = (score, cx, cy, cl)
                g[cy][cx] = old
        if best and best[0] < 0.6:
            g[best[2]][best[1]] = best[3]
            cur = bad_windows(g, W, H, ok, border_cls)
    out = ["".join(inv[g[y][x]] for x in range(W)) for y in range(H)]
    return out, start, len(cur), cur


def bad_windows_local(g, W, H, ok, bc, cx, cy):
    def c(x, y):
        return g[y][x] if 0 <= x < W and 0 <= y < H else bc
    out = []
    for y in (cy - 1, cy):
        for x in (cx - 1, cx):
            w = (c(x, y), c(x + 1, y), c(x, y + 1), c(x + 1, y + 1))
            if w not in ok:
                out.append((x, y))
    return out


def bad_windows_local_with(g, W, H, ok, bc, cx, cy, old):
    cur = g[cy][cx]
    g[cy][cx] = old
    r = bad_windows_local(g, W, H, ok, bc, cx, cy)
    g[cy][cx] = cur
    return r
