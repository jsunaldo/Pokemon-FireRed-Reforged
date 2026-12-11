#!/usr/bin/env python3
"""localreach.py - per-map reachability helpers on top of region_reach.World (Python 3.9).
seed_reach(world, map, seeds, abilities) floods ONE map from standing states and returns (tiles, warps_hit, edge_exits).
abilities: surf (bool).  Walk, ledges (one-way), Cut / Rock Smash / whirlpool objects (passable), Strength boulders (optimistic) and Waterfall
(Ascender) are always on; elevation changes follow the engine rule baked into World.try_move."""
import sys
from collections import deque
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import region_reach as R  # noqa: E402

kit = R.kit


def is_wet(m, x, y):
    return (m.beh[y][x] in kit.MB_SURFABLE and m.beh[y][x] != 0x13) or m.mid[y][x] == 0x137


def local_flood(w, m, seeds, surf=True, strict=None):
    """seeds: [(x, y, surfing)] standing states.  Returns (tiles set, warps hit set of warp idx)."""
    strict = R.STRICT_WARPS if strict is None else strict
    seen, q = set(), deque()
    tiles, hit = set(), set()
    for (x, y, s) in seeds:
        z = 3 if s else m.elev[y][x]
        st = (x, y, z, s)
        if st not in seen:
            seen.add(st); q.append(st); tiles.add((x, y))
    while q:
        x, y, z, s = q.popleft()
        if (x, y - 1) in m.warp_at and y - 1 >= 0 and m.beh[y - 1][x] == 0x69 and not s:
            hit.add(m.warp_at[(x, y - 1)])
        for dxy, dn in R.DIRS:
            for st in w.try_move(m, x, y, z, s, dxy, dn):
                m2, nx, ny, nz, ns = st
                if ns and not surf:
                    continue
                if m2 is not m:
                    continue                       # edge crossing: handled by the caller as an exit
                if (nx, ny) in m.warp_at and (not strict or m.beh[ny][nx] in R.WARP_BEH):
                    hit.add(m.warp_at[(nx, ny)])
                    continue
                if (nx, ny) in m.warp_at:
                    hit.add(m.warp_at[(nx, ny)])     # a warp tile without a firing behaviour (strict FRLG rule): reaching it counts
                key = (nx, ny, nz, ns)
                if key in seen:
                    continue
                seen.add(key); tiles.add((nx, ny)); q.append(key)
    return tiles, hit
