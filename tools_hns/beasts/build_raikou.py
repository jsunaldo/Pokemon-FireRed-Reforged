"""Raikou's storm plateau: Route43_StormPlateau + the cave mouth added to Route 43 (fork A)."""
import sys; sys.path.insert(0, ".")
import lib, design, tilesolve as T
from lib import kit
R = lib.raw
PAIR = ("gTileset_HnsJohtoNorthEast", "gTileset_HnsMahoganyTown")
NAME = "Route43_StormPlateau"
W_, H_ = 40, 36
SOFT = 2
ROCK = [0x068, 0x069, 0x06A, 0x06B, 0x06C, 0x06D, 0x070, 0x071, 0x072, 0x073, 0x075, 0x078, 0x079, 0x07A, 0x07B, 0x07C, 0x07D, 0x0B2, 0x0B3]
GROUND = [0x000, 0x001, 0x008, 0x009]
PALE = [0x0D0, 0x0D1, 0x0D2, 0x0D3, 0x0D4, 0x0D5, 0x0D8, 0x0D9, 0x0DA, 0x0DB, 0x0DC, 0x0DD, 0x0E0, 0x0E1, 0x0E2, 0x0E3, 0x0E4, 0x0E5]
TREES = [0x012, 0x013, 0x014, 0x015, 0x018, 0x019, 0x01A, 0x01B, 0x01C, 0x01D]
CLASSES = {"R": dict(domain=ROCK, elev=0, col=1), "G": dict(domain=GROUND, elev=3, col=0),
           "S": dict(domain=PALE, elev=3, col=0), "T": dict(domain=TREES, elev=0, col=1)}
LEG = {"#": "R", ".": "G", "s": "S", "T": "T"}
SUMMIT = (21, 18, 28, 22)       # pale plaza around Raikou
TREE_CLUMPS = [(13, 7, 14, 8), (33, 22, 34, 23), (24, 25, 25, 26), (7, 20, 8, 21), (23, 13, 24, 14)]
SPANS = {
    5: [(3, 10)], 6: [(3, 10)], 7: [(3, 22)], 8: [(3, 22)], 9: [(8, 22)], 10: [(15, 24)],
    4: [(16, 21)], 6.5: [],
    11: [(18, 26)], 12: [(20, 27)], 13: [(22, 29)], 14: [(21, 29)], 15: [(22, 29)], 16: [(22, 30)],
    17: [(18, 33)], 18: [(13, 35)], 19: [(5, 11), (13, 35)], 20: [(5, 11), (13, 35)], 21: [(5, 35)], 22: [(5, 11), (13, 35)],
    23: [(5, 11), (13, 35)], 24: [(13, 35)], 25: [(14, 36)], 26: [(16, 36)], 27: [(20, 30)],
}
SPANS.pop(6.5)
PILLARS = [(18, 20, 20, 22), (27, 22, 29, 24), (30, 19, 32, 20), (15, 24, 17, 25), (28, 12, 29, 14), (8, 7, 9, 8)]
SOFT_PILLARS = [(18, 20, 19, 21), (27, 22, 29, 23), (30, 19, 31, 19), (15, 24, 16, 24)]   # shape the solver may erode
FEATURES = [(r, '#', False) for r in SOFT_PILLARS] + [((22, 19, 26, 21), 's', True), ((13, 7, 14, 8), 'T', True), ((25, 24, 26, 25), 'T', True), ((33, 21, 34, 22), 'T', True), ((8, 7, 9, 8), '#', True)]
DOOR = (5, 4)
RAIKOU = (24, 20)


def base_grid():
    g = [["#"] * W_ for _ in range(H_)]
    for y, spans in SPANS.items():
        for x0, x1 in spans:
            for x in range(x0, x1 + 1):
                g[y][x] = "."
    return g


def paint(g, rect, ch, only=".s"):
    x0, y0, x1, y1 = rect
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if g[y][x] in only:
                g[y][x] = ch


def mask(features):
    g = base_grid()
    for rect, ch in features:
        paint(g, rect, ch, only=".sT#" if ch == "#" else ".sT")
    return ["".join(r) for r in g]


def build_plateau(log=print):
    hard = {DOOR, (DOOR[0], DOOR[1] + 1)}
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            hard.add((RAIKOU[0] + dx, RAIKOU[1] + dy))
    fx = {DOOR: (0x0A9, 0, 3)}
    feats = []
    best = None
    for rect, ch, is_hard in FEATURES:
        rows = mask([(f[0], f[1]) for f in feats + [(rect, ch, is_hard)]])
        hard_f = set(hard)
        for (r0, _c, h0) in feats + [(rect, ch, is_hard)]:
            if not h0:
                continue
            for yy in range(r0[1], r0[3] + 1):
                for xx in range(r0[0], r0[2] + 1):
                    hard_f.add((xx, yy))
        try:
            res = solve_soft(rows, fx, hard_f, max_nodes=1500, log=lambda *a: None)
            feats.append((rect, ch, is_hard)); best = (rows, res)
            log("kept", ch, rect)
        except T.Fail as e:
            log("dropped", ch, rect, str(e)[:60])
    if best is None:
        rows = mask([])
        best = (rows, solve_soft(rows, fx, hard))
    rows, (blocks, ids) = best
    return rows, blocks, ids


def solve_soft(rows, fixed, hard, radius=SOFT, max_nodes=60000, log=print):
    H, W = len(rows), len(rows[0])
    P = T.Pair(PAIR)
    cls = {(x, y): LEG[rows[y][x]] for y in range(H) for x in range(W)}
    dom, own = {}, {}
    for (x, y), c in cls.items():
        d = set(CLASSES[c]["domain"])
        own[(x, y)] = set(d)
        if (x, y) not in hard and c in ("R", "G"):
            other = "G" if c == "R" else "R"
            for dx in range(-radius, radius + 1):
                for dy in range(-radius, radius + 1):
                    if cls.get((x + dx, y + dy)) in (other,):
                        d |= set(CLASSES[other]["domain"])
        if c == "S":
            d |= set(GROUND)

        dom[(x, y)] = sorted(d)
    for c, (mid, col, el) in fixed.items():
        dom[c] = [mid]
    ids = T.solve(P, W, H, dom, border=(0x071,) * 4, pref=lambda c, v: 1 if v in own[c] else 0, max_nodes=max_nodes, log=log)
    blocks = []
    for y in range(H):
        for x in range(W):
            mid = ids[(x, y)]
            if (x, y) in fixed:
                _, col, el = fixed[(x, y)]
            else:
                cl = CLASSES["R" if mid in ROCK or mid in TREES else "G"]
                _, col, el = P.block(mid, cl["elev"], cl["col"])
            blocks.append(lib.raw(mid, col, el))
    return blocks, ids


R43_DOOR = (8, 39)            # Route 43: cave mouth in the south face of the west mountain
MAP_ID = "MAP_ROUTE43_STORM_PLATEAU"


def edit_route43():
    l, base = lib.baseline_blocks("LAYOUT_ROUTE43")
    W = l["width"]
    out = list(base)
    out[R43_DOOR[1] * W + R43_DOOR[0]] = R(0x0A9, 0, 3)
    lib.write_blocks(l, out)
    import json
    mp = lib.ROOT / "data/maps/Route43/map.json"
    mj = json.loads(mp.read_text())
    warps = [w for w in mj["warp_events"] if w["dest_map"] != MAP_ID]
    warps.append({"x": R43_DOOR[0], "y": R43_DOOR[1], "elevation": 0, "dest_map": MAP_ID, "dest_warp_id": "0"})
    mj["warp_events"] = warps
    mp.write_text(json.dumps(mj, indent=2) + "\n")
    return len(warps) - 1


def write_stubs():
    d = lib.ROOT / "data/maps" / NAME
    (d / "scripts.inc").write_text(
        f"{NAME}_MapScripts::\n\t.byte 0\n\n"
        f"@ TODO (later job): Raikou battle + FLAG_HIDE_* release flag. The object's flag is 0 for now.\n"
        f"{NAME}_EventScript_Raikou::\n\tend\n")
    (d / "text.inc").write_text("@ no text yet\n")
    lib.add_includes([NAME])


if __name__ == "__main__":
    rows, blocks, ids = build_plateau()
    lid = lib.register_layout(NAME, W_, H_, *PAIR, blocks, (0x071,) * 4)
    r43_warp = edit_route43()
    objs = [{"local_id": "LOCALID_ROUTE43_STORM_PLATEAU_RAIKOU", "graphics_id": "OBJ_EVENT_GFX_RAIKOU", "x": RAIKOU[0], "y": RAIKOU[1],
             "elevation": 3, "movement_type": "MOVEMENT_TYPE_FACE_DOWN", "movement_range_x": 0, "movement_range_y": 0,
             "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0",
             "script": f"{NAME}_EventScript_Raikou", "flag": "0"}]
    warps = [{"x": DOOR[0], "y": DOOR[1], "elevation": 0, "dest_map": "MAP_ROUTE43", "dest_warp_id": str(r43_warp)}]
    lib.write_map_json(NAME, lid, "MUS_ROUTE1", "MAPSEC_ROUTE_43", weather="WEATHER_RAIN_THUNDERSTORM",
                       map_type="MAP_TYPE_ROUTE", objects=objs, warps=warps)
    lib.add_to_group(NAME)
    write_stubs()
    print("ok", lid, "route43 warp id", r43_warp)
