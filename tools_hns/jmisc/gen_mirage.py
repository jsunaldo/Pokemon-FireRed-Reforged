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
    """Outer cave wall. The right side is a double wall (lit 28d + dark 28f) closed by the 299/298 corner pair, exactly like the
    inner double walls of GraniteCave_B2F, so the top-right corner is no longer a cut-off wedge. Walkable interior: x 1..W-3, y 1..H-2."""
    g = [[FILL] * W for _ in range(H)]
    for y in range(1, H - 1):
        for x in range(1, W - 2): g[y][x] = FLOOR
    g[0][0] = 0x298 | SOL; g[0][W - 2] = 0x299 | SOL; g[0][W - 1] = 0x298 | SOL
    for x in range(1, W - 2): g[0][x] = 0x296 | SOL
    for y in range(1, H - 1): g[y][0] = 0x28f | SOL; g[y][W - 2] = 0x28d | SOL; g[y][W - 1] = 0x28f | SOL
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

def block(g, x, y, w, h):
    """free-standing rounded rock mound (cap 29b/29e/29d, sides 28d/28f, front face 295/296/297), solid. w>=3, h>=2.
    Recipe read off DesertUnderpass."""
    for i in range(w):
        t = 0x29b if i == 0 else 0x29d if i == w - 1 else 0x29e
        g[y][x + i] = t | SOL
        f = 0x295 if i == 0 else 0x297 if i == w - 1 else 0x296
        g[y + h - 1][x + i] = f | SOL
    for j in range(1, h - 1):
        for i in range(w):
            g[y + j][x + i] = (0x28d if i == 0 else 0x28f if i == w - 1 else 0x28e) | SOL

def sand(g, cells):
    """sand pit with the tileset's own edge pieces (rule read off Shoal Cave / Desert Underpass); walkable."""
    cells = set(cells)
    for (x, y) in cells:
        n = lambda dx, dy: (x + dx, y + dy) in cells
        N, S_, Wn, E = n(0, -1), n(0, 1), n(-1, 0), n(1, 0)
        t = 0x2dc
        if not N and not Wn: t = 0x2d4
        elif not N and not E: t = 0x2d6
        elif not S_ and not Wn: t = 0x2e2
        elif not S_ and not E: t = 0x2e4
        elif not N: t = 0x2d5
        elif not S_: t = 0x2e3
        elif not Wn: t = 0x2db
        elif not E: t = 0x2dd
        g[y][x] = t | ELEV

def rect(x0, y0, x1, y1, chamfer=None):
    """sand rectangle; rounded corners only when big enough not to turn into a plus sign"""
    c = {(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)}
    if chamfer is None: chamfer = (x1 - x0 >= 5 and y1 - y0 >= 3)
    if chamfer:
        c -= {(x0, y0), (x1, y0), (x0, y1), (x1, y1)}
    return c

BOULDER = {"a": 0x281, "b": 0x282, "c": 0x2a0, "d": 0x29a}
def rocks(g, spec):
    for x, y, k in spec: g[y][x] = BOULDER[k] | SOL

FLOORS = {}
# 1F 18x15: door bottom centre; two long rock banks force a switchback (gap right, then gap left) up to the ladder in the top-left.
g = room(18, 15); g[13][8] = DOOR; g[14][6] = 0x29f | SOL; g[14][10] = 0x29f | SOL
for _i, _t in enumerate((0x2bb, 0x2bc, 0x2bd)): g[14][7 + _i] = _t | SOL
block(g, 1, 9, 10, 2); block(g, 6, 5, 10, 2); block(g, 8, 2, 5, 2)
sand(g, rect(11, 11, 14, 12)); sand(g, rect(2, 6, 4, 8)); sand(g, rect(13, 1, 15, 3))
rocks(g, [(3, 12, "a"), (5, 13, "c"), (14, 8, "b"), (12, 7, "d"), (4, 3, "b"), (6, 2, "a"), (14, 4, "a")])
g[2][2] = LADDER_UP
FLOORS["1F"] = (g, dict(warps=[(8, 13, "MAP_ROUTE111", "3"), (2, 2, "MAP_MIRAGE_TOWER_2F", "0")], objs=[]))
# 2F 20x15: arrive bottom-right, a long bank splits the room; go west under it, north up a sand gully, east along the top to a ridge platform.
g = room(20, 15)
block(g, 6, 8, 12, 2); block(g, 9, 11, 4, 2); block(g, 5, 5, 5, 2)
platform(g, 12, 2, 5, 2, 14)
sand(g, rect(1, 9, 4, 12)); sand(g, rect(12, 6, 16, 7)); sand(g, rect(14, 10, 17, 13))
rocks(g, [(7, 12, "a"), (3, 4, "c"), (7, 2, "b"), (2, 2, "d"), (10, 7, "a"), (12, 13, "b"), (3, 13, "b")])
g[12][16] = LADDER_DOWN; g[2][16] = LADDER_UP
FLOORS["2F"] = (g, dict(warps=[(16, 12, "MAP_MIRAGE_TOWER_1F", "1"), (16, 2, "MAP_MIRAGE_TOWER_3F", "0")], objs=[]))
# 3F 18x16: an S-bend of three long rock spurs: down the left lane, across the bottom, up the middle, over the top, down to the ladder bottom-right.
g = room(18, 16)
block(g, 4, 1, 3, 11); block(g, 9, 4, 3, 11)
sand(g, rect(12, 6, 15, 10)); sand(g, rect(1, 7, 3, 9)); sand(g, rect(7, 12, 8, 14, False))
rocks(g, [(2, 6, "a"), (3, 12, "b"), (8, 7, "c"), (7, 3, "a"), (14, 4, "b"), (13, 12, "d"), (1, 13, "c"), (12, 2, "a")])
g[3][2] = LADDER_DOWN; g[13][14] = LADDER_UP
FLOORS["3F"] = (g, dict(warps=[(2, 3, "MAP_MIRAGE_TOWER_2F", "1"), (14, 13, "MAP_MIRAGE_TOWER_4F", "0")], objs=[]))
# 4F 14x10: ladder bottom centre, raised platform holding the two fossils (objects at 5,3 and 7,3).
g = room(14, 10); platform(g, 2, 2, 7, 2, 6)
block(g, 1, 6, 3, 2); block(g, 9, 6, 3, 2); sand(g, rect(4, 6, 8, 8, False) - {(6, 5)})
rocks(g, [(1, 5, "a"), (11, 8, "c"), (11, 2, "b"), (10, 4, "a")])
g[7][6] = LADDER_DOWN
FLOORS["4F"] = (g, dict(warps=[(6, 7, "MAP_MIRAGE_TOWER_3F", "1")], objs=[]))

def check_reach():
    """every warp tile must be reachable from every other (4-neighbour BFS over non-solid cells); fossil objects block."""
    for k, (g, meta) in FLOORS.items():
        H, W = len(g), len(g[0]); blocked = {(5, 3), (7, 3)} if k == "4F" else set()
        ok = lambda x, y: 0 <= x < W and 0 <= y < H and not g[y][x] & SOL and (x, y) not in blocked
        # warp tiles: ladders/door are non-solid; step off the door/ladder is any free neighbour
        sx, sy = meta["warps"][0][:2]
        seen = {(sx, sy)}; q = [(sx, sy)]
        while q:
            x, y = q.pop()
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if ok(x + dx, y + dy) and (x + dx, y + dy) not in seen: seen.add((x + dx, y + dy)); q.append((x + dx, y + dy))
        for w in meta["warps"]:
            assert (w[0], w[1]) in seen, "%s: warp %s unreachable" % (k, w[:2])
        # fossils reachable (stand below)
        if k == "4F": assert (6, 3) in seen
        walk = sum(1 for y in range(H) for x in range(W) if ok(x, y)); print(k, "BFS ok; reachable", len(seen), "of", walk, "walkable")
        assert len(seen) == walk, "%s: %d walkable cells unreachable" % (k, walk - len(seen))
check_reach()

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
