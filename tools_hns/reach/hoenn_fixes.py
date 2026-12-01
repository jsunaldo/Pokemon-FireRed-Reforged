#!/usr/bin/env python3
"""hoenn_fixes.py - the v3-hoenn-reach map fixes (idempotent).  Python 3.9.   python3 tools_hns/reach/hoenn_fixes.py
Scripts live in data/scripts/hoenn_reach.inc (hand-written, included after johto_reach.inc); this file does the map.json edits."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from reachlib import *


def dead_warps():
    """warp tile outside the map (Emerald's harbor dock edge): nothing can reach it and its destination is just as dead"""
    plan = {"SlateportCity": {8: (40, 7)}, "SlateportCity_Harbor": {2: (19, 15), 3: (20, 15)}}
    for m, exp in plan.items():
        mj = load_map(m)
        have = [(w["x"], w["y"]) for w in mj["warp_events"]]
        todo = [i for i, xy in exp.items() if i < len(have) and have[i] == xy]
        if todo:
            remove_warps(m, todo, force=True)
            print("removed dead warps", m, todo)


def move_obj(mapname, script, old, new, why):
    mj = load_map(mapname)
    for o in mj["object_events"]:
        if o["script"].endswith(script) and (o["x"], o["y"]) == old:
            o["x"], o["y"] = new
            save_map(mapname, mj)
            print("moved %s %s %s -> %s (%s)" % (mapname, script, old, new, why))
            return


def objects():
    move_obj("SootopolisCity", "CaveOfOriginExpert", (31, 18), (30, 18), "stood in the one-tile corridor to the Cave of Origin door")
    move_obj("MossdeepCity_SpaceCenter_1F", "Grunt2", (13, 2), (14, 2), "stood on the only tile that leads to the 2F stairs")


def shoal_cave():
    """Low-tide Shoal Cave: the four pocket back-doors (Entrance 2,3 <-> Inner 6,7) join two pockets nothing reaches (the high-tide Surf
    route that opened them is gone: v3 has one tide), so the pairs are removed."""
    for m, exp in {"ShoalCave_LowTideEntranceRoom": {2: (6, 2), 3: (27, 2)}, "ShoalCave_LowTideInnerRoom": {6: (14, 33), 7: (40, 33)}}.items():
        mj = load_map(m)
        have = [(w["x"], w["y"]) for w in mj["warp_events"]]
        todo = [i for i, xy in exp.items() if i < len(have) and have[i] == xy]
        if todo:
            remove_warps(m, todo, force=True)
            print("removed pocket warps", m, todo)


def relocate():
    """item balls / hidden items whose tile no reachable tile touches -> nearest reachable plain floor tile (same rule as the Johto job)."""
    import region_reach as R
    R.set_region("hoenn")
    virt = R.load_virtual(True)
    w = R.World(npcs="block", virtual=virt)
    res = R.Union(w.run([R.START]), [R.World(npcs="block", virtual=virt, scenario=sc).run([R.START]) for sc in R.scenarios()])
    only = {"ShoalCave_LowTideEntranceRoom", "ShoalCave_LowTideInnerRoom"}     # Dive-only / Day Care yard pockets are left as they are (intentional)
    for m in w.maps:
        if m.name not in only or not res.map_reached(m):
            continue
        T = res.tiles.get(m.i, set())
        occ = {(o["x"], o["y"]) for o in m.objs} | set(m.warp_at) | {(e["x"], e["y"]) for e in m.bgs + m.coords}

        def spot(x0, y0):
            for r in range(1, 40):
                best = None
                for dx in range(-r, r + 1):
                    for dy in range(-r, r + 1):
                        if max(abs(dx), abs(dy)) != r:
                            continue
                        p = (x0 + dx, y0 + dy)
                        if (p in T and p not in occ and 0 <= p[0] < m.W and 0 <= p[1] < m.H and m.beh[p[1]][p[0]] in (0, 8)
                                and not m.col[p[1]][p[0]] and sum((p[0] + a, p[1] + b) in T for (a, b), _ in R.DIRS) >= 3):
                            best = best or p
                if best:
                    return best
            return None
        mj = load_map(m.name)
        dirty = False
        for o in mj["object_events"]:
            if o["graphics_id"] == "OBJ_EVENT_GFX_ITEM_BALL" and not res.near(m, o["x"], o["y"]):
                p = spot(o["x"], o["y"])
                if p:
                    print("moved %s ball %s (%d,%d) -> %s (pocket nothing reaches)" % (m.name, o["script"][-20:], o["x"], o["y"], p))
                    o["x"], o["y"] = p
                    o["elevation"] = m.elev[p[1]][p[0]]
                    occ.add(p)
                    dirty = True
        if dirty:
            save_map(m.name, mj)


STAGES = [dead_warps, objects, shoal_cave, relocate]


def main():
    for s in STAGES:
        s()


main()
