#!/usr/bin/env python3
"""apply_fixes.py - the v3-johto-reach map/script fixes (idempotent).  Python 3.9.   python3 tools_hns/reach/apply_fixes.py"""
import json, sys, re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from reachlib import *

INC = ROOT / "data/scripts/johto_reach.inc"
scripts = []          # (label, text)
virtual = []          # virtual warps for the BFS

def warp_xy(mapname, idx):
    w = load_map(mapname)["warp_events"][idx]
    return w["x"], w["y"]

# ------------------------------------------------------------------ 1. dead warps (never targeted, tile can't be entered, HnS dev / facade leftovers)
def stage_dead_warps():
    dead = {"NewBarkTown": [4, 5], "NewBarkTown_Lab": [1], "EcruteakCity": [4, 5, 14], "TinTower_8F": [4], "Route26": [0]}
    for m, idxs in dead.items():
        mj = load_map(m)
        have = [(w["x"], w["y"], w["dest_map"]) for w in mj["warp_events"]]
        # idempotence: only remove if the expected warp is still at that index
        exp = {"NewBarkTown_Lab": {1: (25, 9)}, "NewBarkTown": {4: (15, 7), 5: (12, 7)}, "EcruteakCity": {4: (36, 16), 5: (37, 16), 14: (39, 46)},
               "TinTower_8F": {4: (-1, 10)}, "Route26": {0: (12, -24)}}[m]
        todo = [i for i in idxs if i < len(have) and (have[i][0], have[i][1]) == exp[i]]
        if todo:
            remove_warps(m, todo, force=(m in ('NewBarkTown', 'NewBarkTown_Lab')))
            print("removed", m, todo)

# ------------------------------------------------------------------ 2. door scripts (closed door tile: face it and press A, as the HnS bg_event script did)
def door(mapname, warp_idx, dest_map_name, dest_warp_idx, key=None):
    """add a facing-north sign on the warp's door tile that walks through to the destination warp tile"""
    mj = load_map(mapname)
    w = mj["warp_events"][warp_idx]
    x, y = w["x"], w["y"]
    label = "ReachDoor_%s_%d_%d" % (mapname, x, y)
    dx, dy = warp_xy(dest_map_name, dest_warp_idx)
    dc = load_map(dest_map_name)["id"]
    if not any(b.get("script") == label for b in mj["bg_events"]):
        mj["bg_events"].append({"type": "sign", "x": x, "y": y, "elevation": w["elevation"], "player_facing_dir": "BG_EVENT_PLAYER_FACING_NORTH", "script": label})
        save_map(mapname, mj)
    scripts.append((label, "%s::\n\tlockall\n\tplaysecmd\n" % label))
    scripts[-1] = (label, "%s::\n\tlockall\n\tplayse SE_DOOR\n\twaitse\n\twarp %s, 255, %d, %d\n\twaitstate\n\treleaseall\n\tend\n" % (label, dc, dx, dy))
    virtual.append({"name": label, "src_map": mapname, "src_x": x, "src_y": y + 1, "dst_map": dest_map_name, "dst_x": dx, "dst_y": dy,
                    "covers": [mapname, warp_idx]})

def stage_doors():
    door("GoldenrodCity_UndergroundTunnel", 2, "GoldenrodCity_UndergroundSwitches", 1)
    for wi, (dm, di) in {12: ("RuinsOfAlph_PuzzleAndRewardChambers", 13), 14: ("RuinsOfAlph_PuzzleAndRewardChambers", 15),
                         16: ("RuinsOfAlph_PuzzleAndRewardChambers", 17), 18: ("RuinsOfAlph_PuzzleAndRewardChambers", 19)}.items():
        door("RuinsOfAlph_PuzzleAndRewardChambers", wi, dm, di)

# ------------------------------------------------------------------ 3. Radio Tower 3F: the east-stairs card-key barrier rows are sealed (0x32/0x33 rails); open them
def stage_radio3f():
    l, b = read_blocks("GoldenrodCity_RadioTower_3F")
    W = l["width"]; ch = False
    for x in range(25, 32):
        for y in (8, 9):
            v = b[10 * W + x]
            if b[y * W + x] != v:
                b[y * W + x] = v; ch = True
    if ch:
        write_blocks(l, b); print("RadioTower_3F barrier opened")

# ------------------------------------------------------------------ 4. gyms: open the minimum number of wall tiles (jcore_maps.patch_gates style: copy the neighbouring floor block)
def open_walls(mapname):
    import heapq, region_reach as R
    for it in range(12):
        w = R.World(npcs="block", virtual=R.load_virtual()); res = w.run([R.START]); m = w.by_name[mapname]
        T = res.tiles.get(m.i, set())
        miss = [o for o in m.objs if not res.near(m, o["x"], o["y"])] + [b for b in m.bgs if b["type"] in ("hidden_item", "sign") and not res.near(m, b["x"], b["y"])]
        if not miss:
            return
        o = miss[0]
        goals = {(o["x"] + dx, o["y"] + dy) for (dx, dy), _ in R.DIRS}
        solid = {(q["x"], q["y"]) for q in m.objs}
        warps = set(m.warp_at)
        dist = {}; prev = {}; pq = []
        for t in T:
            dist[t] = 0; heapq.heappush(pq, (0, t))
        end = None
        while pq:
            d, cur = heapq.heappop(pq)
            if dist.get(cur, 1e9) < d: continue
            if cur in goals and cur not in solid: end = cur; break
            for (dx, dy), _ in R.DIRS:
                n = (cur[0] + dx, cur[1] + dy)
                if not (0 <= n[0] < m.W and 0 <= n[1] < m.H) or n in solid or n in warps: continue
                if m.beh[n[1]][n[0]] in R.kit.MB_SURFABLE: continue
                c = d + (1 if (m.col[n[1]][n[0]] or 0x30 <= m.beh[n[1]][n[0]] <= 0x37) else 0)
                if c < dist.get(n, 1e9):
                    dist[n] = c; prev[n] = cur; heapq.heappush(pq, (c, n))
        if end is None:
            print("  %s: no wall path to %s" % (mapname, o.get("script", o)))
            return
        path = []; c = end
        while c in prev: path.append(c); c = prev[c]
        path.reverse()
        l, b = read_blocks(mapname); W = l["width"]; opened = []
        for c in path:
            if m.col[c[1]][c[0]] or 0x30 <= m.beh[c[1]][c[0]] <= 0x37:
                src = prev[c]
                b[c[1] * W + c[0]] = b[src[1] * W + src[0]]
                m.col[c[1]][c[0]] = 0; m.beh[c[1]][c[0]] = m.beh[src[1]][src[0]]
                opened.append(c)
        write_blocks(l, b)
        print("  %s: opened %s for %s" % (mapname, opened, o.get("script", o.get("item", "?"))))

def stage_gyms():
    for g in ("AzaleaTown_Gym", "BlackthornCity_Gym"):
        open_walls(g)

# ------------------------------------------------------------------ 5. item balls / hidden items placed (scaled from Crystal coordinates) in pockets nothing reaches: move to the nearest reachable floor tile
def stage_relocate():
    import region_reach as R
    w = R.World(npcs="block", virtual=R.load_virtual()); res = w.run([R.START])
    changed = {}
    for m in w.maps:
        if not res.map_reached(m): continue
        T = res.tiles.get(m.i, set())
        occ = {(o["x"], o["y"]) for o in m.objs} | set(m.warp_at) | {(e["x"], e["y"]) for e in m.bgs + m.coords}
        def spot(x0, y0):
            for r in range(1, 25):
                best = None
                for dx in range(-r, r + 1):
                    for dy in range(-r, r + 1):
                        if max(abs(dx), abs(dy)) != r: continue
                        p = (x0 + dx, y0 + dy)
                        if p in T and p not in occ and 0 <= p[0] < m.W and 0 <= p[1] < m.H and m.beh[p[1]][p[0]] == 0 and not m.col[p[1]][p[0]] and m.elev[p[1]][p[0]] in (3, 4, 0):
                            # keep the tile a dead end-safe spot: at least 3 reachable 4-neighbours
                            if sum((p[0] + a, p[1] + b) in T for (a, b), _ in R.DIRS) >= 3:
                                best = best or p
                if best: return best
            return None
        mj = load_map(m.name); dirty = False
        for o in mj["object_events"]:
            if o["graphics_id"] == "OBJ_EVENT_GFX_ITEM_BALL" and o["script"].startswith("JohtoItem_") and not res.near(m, o["x"], o["y"]):
                p = spot(o["x"], o["y"])
                if p:
                    print("  %s ball %s (%d,%d) -> %s" % (m.name, o["script"][16:], o["x"], o["y"], p)); o["x"], o["y"] = p; o["elevation"] = m.elev[p[1]][p[0]]; dirty = True; occ.add(p)
        for b in mj["bg_events"]:
            if b["type"] == "hidden_item" and not res.near(m, b["x"], b["y"]):
                p = spot(b["x"], b["y"])
                if p:
                    print("  %s hidden %s (%d,%d) -> %s" % (m.name, b["item"], b["x"], b["y"], p)); b["x"], b["y"] = p; b["elevation"] = m.elev[p[1]][p[0]]; dirty = True; occ.add(p)
        if dirty: save_map(m.name, mj)

def stage_sign():
    mj = load_map("SproutTower_3F")
    for b in mj["bg_events"]:
        if b["script"] == "SproutTower_3F_EventScript_Painting" and (b["x"], b["y"]) == (11, 1):
            b["y"] = 2; save_map("SproutTower_3F", mj); print("SproutTower_3F painting sign (11,1) -> (11,2)")

# stage_gyms (wall openings in the Azalea/Blackthorn gyms) is retired by v3-johto-gyms: the real puzzles (virtual_warps.json /
# puzzle_patches.json) make those gyms reachable, so the walls stay as HnS drew them.
STAGES = [stage_sign, stage_dead_warps, stage_doors, stage_radio3f, stage_relocate]

def main():
    for s in STAGES: s()
    if scripts:
        INC.write_text("@ v3-johto-reach: scripts replacing dropped HnS warp-driving scripts (generated by tools_hns/reach/apply_fixes.py)\n\n" + "\n".join(t for _, t in scripts))
        es = (ROOT / "data/event_scripts.s").read_text()
        inc = '\t.include "data/scripts/johto_reach.inc"\n'
        if inc not in es:
            a = '\t.include "data/scripts/rocket_arc.inc"\n'
            es = es.replace(a, a + inc); (ROOT / "data/event_scripts.s").write_text(es)
    vp = Path(__file__).resolve().parent / "virtual_warps.json"
    old = json.loads(vp.read_text())["warps"] if vp.exists() else []
    names = {v["name"] for v in virtual}
    merged = [v for v in old if v["name"] not in names] + virtual
    vp.write_text(json.dumps({"_doc": "warp-driving scripts the BFS cannot read from map data; written by apply_fixes.py / hand-edited", "warps": merged}, indent=1))
main()
