"""reach.py - engine-rule BFS (collision, elevation, ledges, Surf, Ascender waterfall climb).

    python3 reach.py MAP x,y [x,y ...]        # start tile(s) = first arg after MAP; prints reachability of the targets
Targets are checked as 'tile reachable' (warps) or 'a neighbour is reachable' (object interaction)."""
import sys
from collections import deque
sys.path.insert(0, ".")
import lib
from lib import kit


def reach(lay, starts, can_surf=True, can_ascend=True):
    pair, W, H = lay.pair, lay.W, lay.H
    beh = lambda x, y: kit.behavior(pair, lay.mid(x, y)) or 0
    inside = lambda x, y: 0 <= x < W and 0 <= y < H
    seen, q = set(), deque()
    for (sx, sy) in starts:
        st = (sx, sy, lay.elev(sx, sy), False); seen.add(st); q.append(st)
    used = set()
    def push(st):
        if st not in seen:
            seen.add(st); q.append(st)
    while q:
        x, y, z, surfing = q.popleft()
        here_b = beh(x, y)
        for (dx, dy), dn in kit.DIR_NAME.items():
            if dn in kit._BLK.get(here_b, ""):
                continue
            nx, ny = x + dx, y + dy
            if not inside(nx, ny):
                continue
            tb = beh(nx, ny)
            if dn and kit.OPP[dn] in kit._BLK.get(tb, ""):
                continue
            # Ascender: a surfer pressing north into foam(137)/waterfall climbs to the first non-waterfall tile
            if surfing and can_ascend and (dx, dy) == (0, -1):
                k = ny
                while k >= 0 and (beh(nx, k) == 0x13 or lay.mid(nx, k) == 0x137):
                    k -= 1
                if k != ny and k >= 0 and (beh(nx, k) in kit.MB_SURFABLE) and beh(nx, k) != 0x13:
                    used.add((nx, ny))
                    push((nx, k, z, True))
                    continue
            if not surfing and kit.MB_JUMP.get(tb) == (dx, dy):
                lx, ly = nx + dx, ny + dy
                if inside(lx, ly) and not lay.col(lx, ly):
                    te = lay.elev(lx, ly); push((lx, ly, z if te == 15 else te, False))
                continue
            if lay.col(nx, ny):
                continue
            te = lay.elev(nx, ny)
            wet = (tb in kit.MB_SURFABLE and tb != 0x13) or lay.mid(nx, ny) == 0x137
            if surfing:
                if wet:
                    push((nx, ny, z, True))
                elif te == 3:
                    push((nx, ny, 3, False))
            elif wet:
                if not can_surf or z != 3:
                    continue
                push((nx, ny, te, True))
            else:
                if z != 0 and te not in (0, 15) and te != z:
                    continue
                nz = z if (te == 15 or lay.elev(x, y) == 15) else te
                push((nx, ny, nz, False))
    return {(x, y) for x, y, _, _ in seen}


def main(argv):
    name = argv[0]
    mj = kit.map_json(name)
    lay = kit.current_layout(mj["layout"])
    starts = [tuple(int(v) for v in a.split(",")) for a in argv[1:]] or [(mj["warp_events"][0]["x"], mj["warp_events"][0]["y"])]
    for label, kw in (("walk only", dict(can_surf=False, can_ascend=False)), ("walk+surf", dict(can_surf=True, can_ascend=False)), ("walk+surf+Ascender", {})):
        r = reach(lay, starts, **kw)
        print(f"== {name} {label}: {len(r)} tiles from {starts}")
        for i, w in enumerate(mj.get("warp_events", [])):
            print(f"   warp {i} ({w['x']},{w['y']}): {'REACHED' if (w['x'], w['y']) in r else '-'}")
        for o in mj.get("object_events", []):
            nb = [(o['x'] + dx, o['y'] + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
            print(f"   object {o['graphics_id']} ({o['x']},{o['y']}): adjacent tile reached: {[c for c in nb if c in r]}")


if __name__ == "__main__":
    main(sys.argv[1:])
