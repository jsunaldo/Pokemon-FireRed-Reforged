"""Entei: MtMortar_EnteiChamber (Mt Ember tiles) + a ladder hole added to MtMortar_B1F's top-left room."""
import sys, json; sys.path.insert(0, ".")
import lib, design, tilesolve as T
from lib import kit
PAIR = ("gTileset_General", "gTileset_MtEmber")
NAME = "MtMortar_EnteiChamber"
SRC = "MtMortar_B1F"
SRC_LID = "LAYOUT_MT_MORTAR_B1F"
HOLE = (6, 6)                       # new ladder hole in B1F (warp 2)
W_, H_ = 40, 36
EXIT = (9, 31)
ENTEI = (31, 7)
_P = T.Pair(PAIR)
DECOR = {0x282, 0x283, 0x29F, 0x2A0, 0x2A2, 0x2A7, 0x2BC, 0x2C1, 0x2E9, 0x2EE, 0x28C, 0x28E, 0x293, 0x294, 0x295, 0x296, 0x297, 0x2C8, 0x2C9, 0x2CA, 0x2B9, 0x2B7, 0x285, 0x287, 0x2AF, 0x2EF, 0x28F, 0x2A8}
WALL = [0x291,0x299,0x2C7,0x2C6,0x289,0x29B,0x29C,0x292,0x2C5,0x290,0x2C3,0x31C,0x2CF,0x314,0x313,0x2C4,0x29A,0x336,0x337,0x317,0x32B,0x316,0x335,0x315,0x329,0x31B,0x31D,0x288,0x298,0x28A,0x34C,0x2D7,0x349]
CLASSES = {"W": dict(domain=WALL, elev=0, col=1), "F": dict(domain=[0x281], elev=3, col=0)}
LEG = {"#": "W", ".": "F"}
REGIONS = {   # feature -> {y: [(x0, x1)]}; floors are the union
    "lobby": {26: [(5, 15)], 27: [(5, 24)], 28: [(5, 24)], 29: [(5, 24)], 30: [(6, 14), (18, 31)], 31: [(7, 11), (18, 31)],
              26.5: []},
    "se": {26: [(18, 30)]},
    "corridor": {22: [(8, 11)], 23: [(8, 11)], 24: [(8, 11)], 25: [(8, 11)], 21: [(8, 11)]},
    "chamberA": {13: [(6, 20)], 14: [(5, 22)], 15: [(4, 23)], 16: [(4, 31)], 17: [(4, 31)], 18: [(4, 31)], 19: [(5, 22)], 20: [(6, 21)]},
    "hall": {4: [(27, 36)], 5: [(26, 37)], 6: [(25, 37)], 7: [(25, 37)], 8: [(25, 37)], 9: [(25, 37)], 10: [(26, 37)],
             11: [(26, 36)], 12: [(27, 35)], 13: [(28, 34)], 14: [(29, 33)], 15: [(29, 32)]},
    "nw": {5: [(8, 16)], 6: [(7, 17)], 7: [(7, 17)], 8: [(7, 17)], 9: [(8, 16)], 10: [(10, 14)], 11: [(10, 14)], 12: [(10, 14)]},
}
SPANS = {}
for _r in REGIONS.values():
    for _y, _sp in _r.items():
        if isinstance(_y, int):
            SPANS.setdefault(_y, []).extend(_sp)
PILLARS = [(8, 27, 10, 28), (12, 15, 14, 16), (17, 17, 19, 18), (28, 8, 30, 9), (33, 10, 35, 11), (11, 6, 13, 7), (24, 28, 26, 29), (27, 30, 29, 30)]


ROUTE = [(29, 12), (31, 17)]   # must stay walkable
ROUTE2 = [(9, 14), (9, 14)]                     # side pocket
ROUTE3 = [(21, 29), (21, 29)]


def route_cells(poly):
    out = set()
    for (x0, y0), (x1, y1) in zip(poly, poly[1:]):
        for x in range(min(x0, x1), max(x0, x1) + 1):
            for y in range(min(y0, y1), max(y0, y1) + 1):
                out.add((x, y))
    return out


def mask():
    g = [["#"] * W_ for _ in range(H_)]
    for y, spans in SPANS.items():
        for x0, x1 in spans:
            for x in range(x0, x1 + 1):
                g[y][x] = "."
    for (x0, y0, x1, y1) in PILLARS:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                g[y][x] = "#"
    return ["".join(r) for r in g]


def fixed_cells():
    x, y = EXIT
    return {(x, y): (0x287, 0, 3), (x - 1, y + 1): (0x2C8, 1, 0), (x, y + 1): (0x2C9, 1, 0), (x + 1, y + 1): (0x2CA, 1, 0)}


def build_chamber(log=print, seed=1):
    import random
    rows = mask()
    flo = set(CLASSES['F']['domain'])
    def pref(c, v):
        own = (v in flo) == (rows[c[1]][c[0]] == '.')
        return (2 if own else 0) + (1 if v == 0x291 else 0)

    hard = {c for p in PILLARS for c in [(x, y) for x in range(p[0], p[2] + 1) for y in range(p[1], p[3] + 1)]} | {EXIT, ENTEI, (ENTEI[0], ENTEI[1] + 1), (ENTEI[0], ENTEI[1] - 1), (EXIT[0], EXIT[1] - 1)}
    blocks, ids = design.build(PAIR, rows, LEG, CLASSES, fixed=fixed_cells(), hard=hard, pref=pref, border=(0x291,) * 4, log=log)
    return blocks, ids


def build_source_edit():
    l, b = lib.baseline_blocks(SRC_LID)
    W = l["width"]
    b[HOLE[1] * W + HOLE[0]] = lib.raw(0x285, 0, 3)
    lib.write_blocks(l, b)


def write_events():
    objs = [{"graphics_id": "OBJ_EVENT_GFX_ENTEI", "x": ENTEI[0], "y": ENTEI[1], "elevation": 3,
             "movement_type": "MOVEMENT_TYPE_FACE_DOWN", "movement_range_x": 0, "movement_range_y": 0,
             "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0",
             "script": f"{NAME}_EventScript_Entei", "flag": "0"}]
    warps = [{"x": EXIT[0], "y": EXIT[1], "elevation": 0, "dest_map": "MAP_MT_MORTAR_B1F", "dest_warp_id": "2"}]
    lid = "LAYOUT_" + lib.snake(NAME)
    lib.write_map_json(NAME, lid, "MUS_SEVII_CAVE", "MAPSEC_MT_MORTAR", objects=objs, warps=warps)
    d = lib.ROOT / "data/maps" / NAME
    (d / "scripts.inc").write_text(f"{NAME}_MapScripts::\n\t.byte 0\n\n"
        f"@ TODO(beasts job): Entei battle + release flag. flag \"0\" in map.json = always visible until then.\n"
        f"{NAME}_EventScript_Entei::\n\tend\n")
    (d / "text.inc").write_text("@ no text yet\n")
    lib.add_includes([NAME])
    # source map: third warp -> chamber
    p = lib.ROOT / "data/maps" / SRC / "map.json"
    mj = json.loads(p.read_text())
    mj["warp_events"] = [w for w in mj["warp_events"] if not (w["dest_map"] == lib.map_const(NAME))]
    mj["warp_events"].append({"x": HOLE[0], "y": HOLE[1], "elevation": 0, "dest_map": lib.map_const(NAME), "dest_warp_id": "0"})
    p.write_text(json.dumps(mj, indent=2) + "\n")


if __name__ == "__main__":
    blocks, ids = build_chamber()
    lid = lib.register_layout(NAME, W_, H_, *PAIR, blocks, (0x291,) * 4)
    write_events()
    lib.add_to_group(NAME)
    build_source_edit()
    print("ok", lid)
