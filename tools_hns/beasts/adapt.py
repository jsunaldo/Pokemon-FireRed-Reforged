"""adapt.py - exact-seam solve with ADAPTIVE local freedom.

Start from the designed mask (each cell limited to its class's ids). When no vanilla-window tiling exists, widen the
domain of the cells around the wiped window to the whole `expand` id set and retry. The rule is never relaxed (every
2x2 window is still one vanilla contains); only the local picture is allowed to bend to what the tileset can draw.
Walk/collision attributes come from the class of the id finally chosen, so look and collision always agree."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import lib
from lib import T


def build(pair, rows, legend, classes, expand, fixed=None, hard=(), decor=None, border=(0x291,) * 4, log=print,
          rounds=80, prefer=None, band=0):
    H, W = len(rows), len(rows[0])
    P = T.Pair(pair)
    fixed = fixed or {}
    hard = set(hard) | set(fixed)
    cls_at = {(x, y): legend[rows[y][x]] for y in range(H) for x in range(W)}
    own = {c: set(classes[cls_at[c]]["domain"]) for c in cls_at}
    extra = {c: set() for c in cls_at}
    decor = decor or {}
    expand = set(expand)
    radius = 1
    if band:
        for (x, y), c in cls_at.items():
            if c in ("S",) or (x, y) in hard:
                continue
            for dx in range(-band, band + 1):
                for dy in range(-band, band + 1):
                    n = cls_at.get((x + dx, y + dy))
                    if n is not None and n != c:
                        extra[(x, y)] |= expand
    log_every = 0
    for rnd_i in range(rounds):
        dom = {}
        for c in cls_at:
            dom[c] = sorted(own[c] | extra[c])
        for c, (mid, col, el) in fixed.items():
            dom[c] = [mid]
        def pref(c, v):
            if decor.get(c) == v:
                return 3
            if prefer and (c, v) in prefer:
                return 2
            return 1 if v in own[c] else 0
        try:
            import localsolve
            ids = None
            for sd in range(8):
                try:
                    ids = localsolve.solve(P, W, H, dom, border=border, pref=pref, seed=sd, iters=150000, log=lambda *a: None)
                    break
                except RuntimeError as ee:
                    last = ee
            if ids is None:
                raise T.Fail(str(last))
            log(f"adaptive: solved after {rnd_i} widenings (radius {radius})")
            break
        except T.Fail as e:
            if not e.cells:
                raise
            log('  fail window', e.cells[0], 'round', rnd_i, 'radius', radius)
            grew = False
            for (cx, cy) in e.cells:
                for dx in range(-radius, radius + 1):
                    for dy in range(-radius, radius + 1):
                        c = (cx + dx, cy + dy)
                        if c in extra and c not in hard and not expand <= (own[c] | extra[c]):
                            extra[c] |= expand
                            grew = True
            if not grew:
                radius += 1
                if radius > 4:
                    raise
    else:
        raise T.Fail("adaptive: rounds exhausted")
    blocks = []
    cls_of = lambda mid, c: cls_at[c] if mid in own[c] else next(k for k, v in classes.items() if mid in v["domain"])
    for y in range(H):
        for x in range(W):
            mid = ids[(x, y)]
            if (x, y) in fixed:
                _, col, el = fixed[(x, y)]
            else:
                cl = classes[cls_of(mid, (x, y))]
                _, col, el = P.block(mid, cl.get("elev"), cl.get("col"))
            blocks.append(lib.raw(mid, col, el))
    widened = sum(1 for c in extra if extra[c])
    log(f"adaptive: {widened} cells widened")
    return blocks, ids
