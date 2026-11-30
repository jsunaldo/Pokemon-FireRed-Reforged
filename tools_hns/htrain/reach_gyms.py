#!/usr/bin/env python3
"""Static reachability of every Hoenn gym leader from the gym entrance (converted maps + warps).  Python 3.9.
Walkable = collision bits 0.  NPCs block their own tile.  Warp tiles teleport (the destination warp's tile).  Petalburg: room doors are
opened per gen_gyms (all trainers beaten); door signs act as edges to the EL door destinations.  Mauville's barriers are state-dependent
and are checked live in the emulator (tests)."""
import os, sys, json, re, struct, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import el
ROOT = el.ROOT

import os as _os
_os.environ["HOENN_FR"] = ROOT
sys.path.insert(0, ROOT + "/tools_hns")
import hoenn_int_render as IR
_BEH = {int(m.group(2), 0): m.group(1) for m in re.finditer(r"#define (MB_\w+)\s+(0x[0-9A-Fa-f]+|\d+)", open(ROOT + "/include/constants/metatile_behaviors.h").read())}
_ATTR = {}
def behavior(name, d, w, b, x, y):
    """FR metatile behaviour name at (x,y) of a converted interior map"""
    lid = d["layout"]
    L = {l["id"]: l for l in json.load(open(ROOT + "/data/layouts/layouts.json"))["layouts"] if l.get("id")}[lid]
    if lid not in _ATTR:
        out = {}
        for key in ("primary_tileset", "secondary_tileset"):
            pth = IR.fr_tileset_paths(L[key])[3] / "metatile_attributes.bin"
            out[key] = struct.unpack("<%dI" % (os.path.getsize(pth) // 4), open(pth, "rb").read())
        _ATTR[lid] = out
    mt = b[y * w + x] & 0x3FF
    a = _ATTR[lid]["primary_tileset"][mt] if mt < 640 else _ATTR[lid]["secondary_tileset"][mt - 640]
    return _BEH.get(a & 0xFF, "?")

def load(name):
    d = json.load(open("%s/data/maps/%s/map.json" % (ROOT, name)))
    w, h, b, l = el._layout(ROOT, name)
    return d, w, h, list(b)

def door_open_tiles(name):
    """setmetatile lines in Set*DoorMetatiles blocks -> {(x,y): impassable}"""
    s = open("%s/data/maps/%s/scripts.inc" % (ROOT, name)).read()
    out = {}
    for m in re.finditer(r"setmetatile (\d+), (\d+), (\d+), (FALSE|TRUE)", s):
        out[(int(m.group(1)), int(m.group(2)))] = m.group(4) == "TRUE"
    return out

def reach(maps, start_map, start, goal_map, goal_tiles, door_edges=None):
    data = {m: load(m) for m in maps}
    ov = {m: (door_open_tiles(m) if m == "PetalburgCity_Gym" else {}) for m in maps}
    def passable(m, x, y):
        d, w, h, b = data[m]
        if not (0 <= x < w and 0 <= y < h): return False
        if (x, y) in ov[m]: return not ov[m][(x, y)]
        return ((b[y * w + x] >> 10) & 3) == 0
    npc = {m: {(o["x"], o["y"]) for o in data[m][0]["object_events"] if o["graphics_id"] != "OBJ_EVENT_GFX_ITEM_BALL"} for m in maps}
    warps = {m: {(w["x"], w["y"]): w for w in data[m][0]["warp_events"]} for m in maps}
    def warp_dest(w):
        dm = re.sub(r"^MAP_", "", w["dest_map"])
        for mm in maps:
            if re.sub(r"[^A-Z0-9]", "", mm.upper()) == re.sub(r"[^A-Z0-9]", "", dm):
                return mm, data[mm][0]["warp_events"][int(w["dest_warp_id"])]
        return None
    start_state = (start_map, start[0], start[1])
    par = {start_state: None}; q = collections.deque([start_state]); goals = {(goal_map, g[0], g[1]) for g in goal_tiles}
    while q:
        c = q.popleft()
        if c in goals: return True, len(par)
        m, x, y = c
        cand = []
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            d_, w_, h_, b_ = data[m]
            if 0 <= nx < w_ and 0 <= ny < h_:
                bh = behavior(m, d_, w_, b_, nx, ny)
                jd = {"MB_JUMP_SOUTH": (0, 1), "MB_JUMP_NORTH": (0, -1), "MB_JUMP_EAST": (1, 0), "MB_JUMP_WEST": (-1, 0)}.get(bh)
                if jd == (dx, dy):          # ledge hop: lands one tile beyond the ledge tile
                    lx, ly = nx + dx, ny + dy
                    if passable(m, lx, ly) and (lx, ly) not in npc[m]: cand.append((m, lx, ly))
                    continue
            if (nx, ny) in npc[m] and (m, nx, ny) not in goals: continue
            if (nx, ny) in warps[m]:
                r = warp_dest(warps[m][(nx, ny)])
                if r:
                    dm, dw = r; cand.append((dm, dw["x"], dw["y"]))
                continue
            if passable(m, nx, ny): cand.append((m, nx, ny))
        if door_edges:
            for (dm, dx_, dy_), (tm, tx, ty) in door_edges.items():
                if m == dm and abs(x - dx_) + abs(y - dy_) == 1: cand.append((tm, tx, ty))
        for n in cand:
            if n not in par:
                par[n] = c; q.append(n)
    return False, len(par)

def petalburg_doors():
    p = "%s/data/maps/PetalburgCity_Gym/scripts.inc" % ROOT
    s = open(p).read()
    edges = {}
    for m in re.finditer(r"PetalburgCity_Gym_EventScript_(\w+RoomDoor)::\n(.*?)\n\tend", s, re.S):
        body = m.group(2)
        x = int(re.search(r"VAR_0x8008, (\d+)", body).group(1)); y = int(re.search(r"VAR_0x8009, (\d+)", body).group(1))
        edges[m.group(1)] = (x, y)
    d = json.load(open("%s/data/maps/PetalburgCity_Gym/map.json" % ROOT))
    out = {}
    for b in d["bg_events"]:
        n = b["script"].split("EventScript_")[-1]
        if n in edges: out[("PetalburgCity_Gym", b["x"], b["y"])] = ("PetalburgCity_Gym", edges[n][0], edges[n][1])
    return out

def adj(x, y): return [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]

CASES = [  # name, maps, start map, start, goal map, leader tile
    ("Rustboro", ["RustboroCity_Gym"], "RustboroCity_Gym", (5, 18), (5, 2)),
    ("Dewford", ["DewfordTown_Gym"], "DewfordTown_Gym", (5, 26), (4, 3)),
    ("Fortree", ["FortreeCity_Gym"], "FortreeCity_Gym", (15, 23), (15, 2)),
    ("Lavaridge", ["LavaridgeTown_Gym_1F", "LavaridgeTown_Gym_B1F"], "LavaridgeTown_Gym_1F", (13, 17), (13, 9)),
    ("Mossdeep", ["MossdeepCity_Gym"], "MossdeepCity_Gym", (6, 34), (23, 7)),
    ("Sootopolis", ["SootopolisCity_Gym_1F"], "SootopolisCity_Gym_1F", (8, 24), (8, 2)),
    ("Petalburg", ["PetalburgCity_Gym"], "PetalburgCity_Gym", (4, 110), (4, 2)),
]
if __name__ == "__main__":
    out = {}
    for name, maps, sm, st, leader in CASES:
        gm = maps[0]
        ok, n = reach(maps, sm, st, gm, adj(*leader), petalburg_doors() if name == "Petalburg" else None)
        out[name] = ok
        print("%-11s %s (%d states)" % (name, "REACHABLE" if ok else "UNREACHABLE", n))
    json.dump(out, open(HERE + "/reach_results.json", "w"), indent=1)
