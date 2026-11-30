"""design.py - text mask -> solved layout blocks.

A mask row is a string; each char maps through `legend` to a class name; each
class has a domain of metatile ids (the solver picks the ids so every 2x2 window
exists in vanilla) and an elevation. `fixed` overrides single cells with exact ids.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402
from lib import T, kit  # noqa: E402


def flexdom(rows, legend, classes, radius=2, hard=(), keep_water_wall=True):
    """Each cell's domain = its own class domain plus the domains of every class within
    `radius` cells (Chebyshev). Preference (value order) = own class first. hard cells keep
    only their own class. Returns (dom, cls_at, own) where own[(x,y)] is the set of ids of
    the own class."""
    H, W = len(rows), len(rows[0])
    cls = {(x, y): legend[rows[y][x]] for y in range(H) for x in range(W)}
    dom, own = {}, {}
    hard = set(hard)
    for (x, y), c in cls.items():
        s = set(classes[c]["domain"])
        own[(x, y)] = set(s)
        if (x, y) not in hard and radius:
            for dx in range(-radius, radius + 1):
                for dy in range(-radius, radius + 1):
                    n = cls.get((x + dx, y + dy))
                    if n and n != c:
                        s |= set(classes[n]["domain"])
        dom[(x, y)] = sorted(s)
    return dom, cls, own


def soften(rows, legend, classes, hard=(), floor_cls="F", wall_cls="W", water_cls="~"):
    """domains with a 1-cell soft band: wall cells touching floor/water may become floor,
    floor cells touching wall/water may become wall (unless in `hard`); water cells keep
    their water domain. Returns {(x,y): domain list}."""
    H, W = len(rows), len(rows[0])
    cls = {(x, y): legend[rows[y][x]] for y in range(H) for x in range(W)}
    out = {}
    hard = set(hard)
    for (x, y), c in cls.items():
        d = list(classes[c]["domain"])
        near = [cls.get((x + dx, y + dy)) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx or dy)]
        if (x, y) not in hard:
            if c == wall_cls and any(n in (floor_cls, water_cls) for n in near if n):
                d = d + classes[floor_cls]["domain"]
            elif c == floor_cls and any(n in (wall_cls, water_cls) for n in near if n):
                d = d + classes[wall_cls]["domain"]
        out[(x, y)] = sorted(set(d))
    return out, cls


def build(pair, rows, legend, classes, fixed=None, restrict=None, border=(0x291,) * 4, pref=None, seed=0, log=print, soft=True, hard=(), flex=0, decor=None, raster=False, max_nodes=20000, band=0):
    """rows: list[str]; legend: char->class; classes: class->dict(domain=[ids], elev=int, col=int|None)
    fixed: {(x,y): (mid, col, elev)} exact cells (also pinned for the solver).
    Returns (blocks(list raw u16), grid of ids)."""
    H, W = len(rows), len(rows[0])
    assert all(len(r) == W for r in rows), "ragged mask"
    P = T.Pair(pair)
    fixed = fixed or {}
    own = None
    if flex:
        dom, cls_at, own = flexdom(rows, legend, classes, radius=flex, hard=hard)
        if pref is None:
            pref = lambda c, v: 1 if v in own[c] else 0
    elif soft:
        dom, cls_at = soften(rows, legend, classes, hard=hard)
        own = {c: set(classes[cls_at[c]]["domain"]) for c in cls_at}
        if pref is None:
            decor_ = decor or {}
            pref = lambda c, v: 2 if decor_.get(c) == v else (1 if v in own[c] and v not in (0x282, 0x283) else 0)
    else:
        dom, cls_at = {}, {}
        for y, r in enumerate(rows):
            for x, ch in enumerate(r):
                c = legend[ch]
                cls_at[(x, y)] = c
                dom[(x, y)] = classes[c]["domain"]
    for c, allowed in (restrict or {}).items():
        dom[c] = [v for v in dom[c] if v in allowed] or dom[c]
    for (x, y), (mid, col, el) in fixed.items():
        dom[(x, y)] = [mid]
    if band:
        ids = T.solve_banded(P, W, H, dom, border=border, band=band, pref=pref, seed=seed, log=log, max_nodes=max_nodes)
    else:
        ids = T.solve(P, W, H, dom, border=border, pref=pref, seed=seed, log=log, raster=raster, max_nodes=max_nodes)
    blocks = []
    for y in range(H):
        for x in range(W):
            mid = ids[(x, y)]
            if (x, y) in fixed:
                _, col, el = fixed[(x, y)]
            else:
                c = classes[cls_at[(x, y)]]
                _, col, el = P.block(mid, c.get("elev"), c.get("col"))
                if c.get("elev") is not None and c["elev"] not in {k[1] for k in P.attr[mid]} and mid in P.attr:
                    pass
            blocks.append(lib.raw(mid, col, el))
    return blocks, ids
