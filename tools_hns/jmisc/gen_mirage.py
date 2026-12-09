#!/usr/bin/env python3
"""Generates the four original Mirage Tower floors (HoennIntCave tileset; floor plans are NEW, not Emerald's).
Ring/platform tile recipes follow the cave tileset's own edge pieces (see GraniteCave_B2F). Re-runnable.
   python3 tools_hns/jmisc/gen_mirage.py"""
import json, struct, shutil, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
SOL = 0x400
ELEV = 0x3000   # walkable cells carry elevation 3 like every other cave map
FLOOR, FILL = 0x28e | ELEV, 0x28e | SOL
LADDER_UP, LADDER_DOWN, STAIRS, DOOR = (v | ELEV for v in (0x2aa, 0x2ab, 0x283, 0x285))

def room(W, H):
    g = [[FILL] * W for _ in range(H)]
    for y in range(1, H - 1):
        for x in range(1, W - 1): g[y][x] = FLOOR
    g[0][0] = 0x298 | SOL; g[0][W - 1] = 0x299 | SOL
    for x in range(1, W - 1): g[0][x] = 0x296 | SOL
    for y in range(1, H - 1): g[y][0] = 0x28f | SOL; g[y][W - 1] = 0x28d | SOL
    for x in range(0, W): g[H - 1][x] = 0x287 | SOL
    return g

def platform(g, x0, y0, w, h, stair_x):
    """walkable raised platform: interior x0..x0+w-1, y0..y0+h-1; ridge ring around it; stairs in the bottom ridge at stair_x."""
    g[y0 - 1][x0 - 1] = 0x29b | SOL; g[y0 - 1][x0 + w] = 0x29d | SOL
    for x in range(x0, x0 + w): g[y0 - 1][x] = 0x287 | SOL
    for y in range(y0, y0 + h):
        g[y][x0 - 1] = 0x28d | SOL; g[y][x0 + w] = 0x28f | SOL
        for x in range(x0, x0 + w): g[y][x] = FLOOR
    yb = y0 + h
    g[yb][x0 - 1] = 0x295 | SOL; g[yb][x0 + w] = 0x297 | SOL
    for x in range(x0, x0 + w): g[yb][x] = 0x296 | SOL
    g[yb][stair_x] = STAIRS

FLOORS = {}
# 1F: 15x13. exit door bottom centre, platform with the ladder up.
g = room(15, 13); g[11][7] = DOOR; g[12][5] = 0x29f | SOL; g[12][9] = 0x29f | SOL
for _i, _t in enumerate((0x2bb, 0x2bc, 0x2bd)): g[12][6 + _i] = _t | SOL
platform(g, 3, 3, 9, 2, 7); g[3][11] = LADDER_UP
FLOORS["1F"] = (g, dict(warps=[(7, 11, "MAP_ROUTE111", "3"), (11, 3, "MAP_MIRAGE_TOWER_2F", "0")], objs=[]))
# 2F: 15x13. arrive on the down ladder (bottom left), platform far right holds the ladder up.
g = room(15, 13); g[10][2] = LADDER_DOWN; platform(g, 6, 3, 7, 2, 9); g[3][12] = LADDER_UP
FLOORS["2F"] = (g, dict(warps=[(2, 10, "MAP_MIRAGE_TOWER_1F", "1"), (12, 3, "MAP_MIRAGE_TOWER_3F", "0")], objs=[]))
# 3F: 15x13. down ladder bottom right, small platform top left with the ladder up.
g = room(15, 13); g[10][12] = LADDER_DOWN; platform(g, 2, 3, 5, 2, 4); g[3][2] = LADDER_UP
FLOORS["3F"] = (g, dict(warps=[(12, 10, "MAP_MIRAGE_TOWER_2F", "1"), (2, 3, "MAP_MIRAGE_TOWER_4F", "0")], objs=[]))
# 4F: 13x10. ladder down bottom centre, platform with the two fossils.
g = room(13, 10); g[7][6] = LADDER_DOWN; platform(g, 3, 2, 7, 2, 6)
FLOORS["4F"] = (g, dict(warps=[(6, 7, "MAP_MIRAGE_TOWER_3F", "1")], objs=[]))

L = json.load(open("data/layouts/layouts.json"))
MG = json.load(open("data/maps/map_groups.json"))
tmpl = json.load(open("data/maps/DesertUnderpass/map.json"))
for k, (g, meta) in FLOORS.items():
    name = "MirageTower_" + k
    H, W = len(g), len(g[0])
    os.makedirs("data/layouts/" + name, exist_ok=True)
    open("data/layouts/%s/map.bin" % name, "wb").write(b"".join(struct.pack("<H", v) for r in g for v in r))
    shutil.copy("data/layouts/GraniteCave_1F/border.bin", "data/layouts/%s/border.bin" % name)
    lid = "LAYOUT_MIRAGE_TOWER_" + k
    ent = dict(id=lid, name=name + "_Layout", width=W, height=H, border_width=2, border_height=2,
               primary_tileset="gTileset_HoennGeneral", secondary_tileset="gTileset_HoennIntCave",
               border_filepath="data/layouts/%s/border.bin" % name, blockdata_filepath="data/layouts/%s/map.bin" % name)
    L["layouts"] = [e for e in L["layouts"] if e.get("id") != lid] + [ent]
    os.makedirs("data/maps/" + name, exist_ok=True)
    mp = "data/maps/%s/map.json" % name
    old = json.load(open(mp)) if os.path.exists(mp) else {}
    m = dict(id="MAP_MIRAGE_TOWER_" + k, name=name, layout=lid, music=tmpl["music"], region_map_section="MAPSEC_ROUTE_111",
             requires_flash=False, map_type="MAP_TYPE_UNDERGROUND", allow_cycling=False, allow_escaping=False, allow_running=True,
             show_map_name=True, weather="WEATHER_NONE", floor_number=0, battle_scene="MAP_BATTLE_SCENE_NORMAL")
    m["object_events"] = old.get("object_events", [])
    m["warp_events"] = [dict(x=x, y=y, elevation=0, dest_map=dm, dest_warp_id=dw) for x, y, dm, dw in meta["warps"]]
    m["coord_events"] = old.get("coord_events", []); m["bg_events"] = old.get("bg_events", [])
    json.dump(m, open(mp, "w"), indent=2); open(mp, "a").write("\n")
    sp = "data/maps/%s/scripts.inc" % name
    if not os.path.exists(sp): open(sp, "w").write("%s_MapScripts::\n\t.byte 0\n" % name)
    grp = "gMapGroup_HoennInterior1"
    if name not in MG[grp]: MG[grp].append(name)
json.dump(L, open("data/layouts/layouts.json", "w"), indent=2); open("data/layouts/layouts.json", "a").write("\n")
json.dump(MG, open("data/maps/map_groups.json", "w"), indent=2); open("data/maps/map_groups.json", "a").write("\n")
print("ok")
