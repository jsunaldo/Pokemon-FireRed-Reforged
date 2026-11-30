#!/usr/bin/env python3
"""boulders.py MAP [MAP...]: exact Strength-boulder (Sokoban) reachability inside one map.  Python 3.9.
Starts = every warp tile of the map (arrivals) and every connected-edge tile; boulders are solid objects that the player pushes one tile
(destination must be collision-free, elevation-compatible, no object / other boulder, not a door).  Compares the union of tiles reachable
with the BFS's optimistic 'boulders are passable' result and lists what the boulders really cut off (warps / objects / hidden items)."""
import sys
from collections import deque
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import region_reach as R
kit = R.kit

def sokoban(w, m, starts, limit=400000):
    """macro-state search: state = (boulder set, player region); the region is flood-filled without pushing."""
    base = set(m.solid)
    bobjs = [o for o in m.objs if o["graphics_id"] == "OBJ_EVENT_GFX_PUSHABLE_BOULDER"]
    boulders0 = frozenset((o["x"], o["y"]) for o in bobjs)
    belev = {(o["x"], o["y"]): o["elevation"] for o in bobjs}
    pass_before = set(m.pass_objs)
    m.pass_objs -= boulders0
    tiles = set()

    def flood(bl, seeds):
        m.solid = base | bl
        seen = set(); q = deque()
        for (x, y, z, sf) in seeds:
            seen.add((x, y, z, sf)); q.append((x, y, z, sf))
        while q:
            x, y, z, sf = q.popleft()
            for dxy, dn in R.DIRS:
                for r in w.try_move(m, x, y, z, sf, dxy, dn):
                    m2, px, py, pz, ps = r
                    if m2 is not m:
                        continue
                    if (px, py) in m.warp_at:
                        tiles.add((px, py)); continue
                    t = (px, py, pz, ps)
                    if t not in seen:
                        seen.add(t); q.append(t)
        return seen

    done = set(); stack = []
    seeds0 = [(x, y, m.elev[y][x], False) for (x, y) in starts]
    stack.append((boulders0, seeds0))
    while stack:
        bl, seeds = stack.pop()
        reg = flood(bl, seeds)
        key = (bl, frozenset((x, y, z, sf) for x, y, z, sf in reg))
        if key in done:
            continue
        done.add(key)
        if len(done) > limit:
            raise SystemExit("state limit")
        for (x, y, z, sf) in reg:
            tiles.add((x, y))
        # pushes available from this region
        by_tile = {}
        for (x, y, z, sf) in reg:
            by_tile.setdefault((x, y), []).append((z, sf))
        for (x, y), zs in by_tile.items():
            for dxy, dn in R.DIRS:
                nx, ny = x + dxy[0], y + dxy[1]
                if (nx, ny) not in bl:
                    continue
                bx, by = nx + dxy[0], ny + dxy[1]
                if not (0 <= bx < m.W and 0 <= by < m.H) or m.col[by][bx] or (bx, by) in base or (bx, by) in bl:
                    continue
                tb = m.beh[by][bx]
                if tb in kit.MB_SURFABLE or m.mid[by][bx] == 0x137 or tb == 0x69 or kit.MB_JUMP.get(tb):
                    continue
                be = belev.get((nx, ny), 3)
                te = m.elev[by][bx]
                if be != 0 and te not in (0, 15) and te != be:
                    continue
                if (bx, by) in m.warp_at:
                    pass
                nb = frozenset((bx, by) if p == (nx, ny) else p for p in bl)
                for (z, sf) in zs[:1]:
                    belev[(bx, by)] = be
                    m.solid = base | bl
                    # player must be able to step into the boulder tile after the push; model as arriving there
                    ne = m.elev[ny][nx]
                    stack.append((nb, [(nx, ny, z if ne in (0, 15) else ne, False)]))
    m.solid = base; m.pass_objs = pass_before
    return tiles

def check(name, w=None, res=None):
    w = w or R.World(npcs="block", virtual=R.load_virtual())
    res = res or w.run([R.START])
    m = w.by_name[name]
    opt = res.tiles.get(m.i, set())
    # starts: tiles the BFS arrived on by warp/connection within this map = every warp tile and connected edge tiles that were reached
    starts = {(wp["x"], wp["y"]) for wp in m.warps}
    for (x, y) in opt:
        if x in (0, m.W - 1) or y in (0, m.H - 1):
            starts.add((x, y))
    starts = {s for s in starts if s in opt}
    exact = sokoban(w, m, starts)
    miss_w = [(i, wp["x"], wp["y"]) for i, wp in enumerate(m.warps) if (wp["x"], wp["y"]) in opt and (wp["x"], wp["y"]) not in exact]
    def near(x, y):
        return (x, y) in exact or any((x + dx, y + dy) in exact for (dx, dy), _ in R.DIRS)
    miss_o = [(o["script"][-26:], o["x"], o["y"]) for o in m.objs if res.near(m, o["x"], o["y"]) and not near(o["x"], o["y"]) and o["graphics_id"] != "OBJ_EVENT_GFX_PUSHABLE_BOULDER"]
    miss_h = [(b["x"], b["y"]) for b in m.bgs if b["type"] == "hidden_item" and res.near(m, b["x"], b["y"]) and not near(b["x"], b["y"])]
    print("%s: optimistic %d tiles, exact %d | warps cut off %s | objects cut off %s | hidden cut off %s" % (name, len(opt), len(exact), miss_w, miss_o, miss_h))
    return miss_w, miss_o, miss_h

if __name__ == "__main__":
    w = R.World(npcs="block", virtual=R.load_virtual()); res = w.run([R.START])
    for n in sys.argv[1:]:
        check(n, w, res)
