"""Raikou storm summit, round 3 final assembly (build_raikou6): "too blank" fill.

Tiling: raikou_v5/v5.py incremental sculpt steps from the approved c10 (east arm + pocket widening, east terrace +
NE bulge, second stair corridor terrace -> arm, T1 cleanup, summit widened east with a lookout ledge over a T2 north
extension, Raikou alcove between rock spurs, extra dead tree / boulders, T2 bottom stubs closed), then try.py point
edits, smooth.py, decopy.py (one boulder) + terrace grass split in two (breaks a Route 11 6x6 copy). Every stage keeps every 2x2 window vanilla.
Events: Raikou, two trainers, two item balls, two hidden items (flags FLAG_EXT_GENERAL 992-995).

Previous round's docstring:

The tiling itself comes from the round-2 pipeline in raikou_v4/ (all on HnsJohtoNorthEast + HnsBlackthorn):
  ctxdom.py  vanilla class-context domains      csolve.py  exact 2x2 solver (coherence order, dom/wdeg, restarts)
  d4.py      design (summit -> T2 -> T1 -> T0)  soft.py    first exact tiling of the design
  lns.py / sculpt.py  local exact re-solves pulling the tiling to the design / local edits
  smooth.py  plain 071 fill for deep rock       stamps.py  Route 45 corridor-end stair stamp (exact ids)
Every stage keeps every 2x2 window vanilla. This script pads/crops the chosen tiling (raikou_v4/c8.json), sets
attributes, writes the layout + map.json events and renders.

    python3 build_raikou5.py [--write]
"""
import json, sys
sys.path.insert(0, ".")
sys.path.insert(0, "raikou_v4")
import lib, ev, rk
import ctxdom as C

NAME = "Route43_StormPlateau"
SRC = lib.HERE / "raikou_v5" / "s23b.json"
PAD_L, PAD_T = 2, 2


def assemble():
    ids = ev.load(SRC)
    W0 = max(x for x, y in ids) + 1
    H0 = max(y for x, y in ids) + 1
    g = {(x + PAD_L, y + PAD_T): v for (x, y), v in ids.items()}
    W, H = W0 + PAD_L + 1, H0 + PAD_T   # +1: no cliff face on the open right map edge
    for x in range(W):
        for y in range(H):
            g.setdefault((x, y), 0x071)
    # crop trailing all-071 columns/rows, keeping two plain rock rows/cols of margin
    def col_plain(x): return all(g[(x, y)] == 0x071 for y in range(H))
    def row_plain(y): return all(g[(x, y)] == 0x071 for x in range(W))
    while W > 3 and col_plain(W - 1) and col_plain(W - 2) and col_plain(W - 3):
        W -= 1
    while H > 3 and row_plain(H - 1) and row_plain(H - 2) and row_plain(H - 3):
        H -= 1
    g = {(x, y): v for (x, y), v in g.items() if x < W and y < H}
    return g, W, H


def events(g, W, H):
    door = [c for c, v in g.items() if v == 0x0A9]
    assert len(door) == 1, door
    raikou = (14 + PAD_L, 1 + PAD_T)
    assert C.cls(g[raikou]) == "." and C.cls(g[(raikou[0], raikou[1] + 1)]) == ".", "Raikou must stand on the summit floor"
    return door[0], raikou


def write(g, W, H, door, raikou):
    blocks = ev.blocks(g, W, H)
    lid = lib.register_layout(NAME, W, H, *C.PAIR, blocks, (0x071,) * 4)
    p = lib.ROOT / "data/maps" / NAME / "map.json"
    mj = json.loads(p.read_text())
    mj["layout"] = lid
    mj["weather"] = "WEATHER_RAIN_THUNDERSTORM"
    o = mj["object_events"][0]
    o["x"], o["y"], o["elevation"] = raikou[0], raikou[1], 3
    P = lambda x, y: (x + PAD_L, y + PAD_T)
    def obj(gfx, xy, script, flag="0", move="MOVEMENT_TYPE_FACE_DOWN", ttype="TRAINER_TYPE_NONE", sight="0"):
        return {"graphics_id": gfx, "x": xy[0], "y": xy[1], "elevation": 3, "movement_type": move,
                "movement_range_x": 0, "movement_range_y": 0, "trainer_type": ttype,
                "trainer_sight_or_berry_tree_id": sight, "script": script, "flag": flag}
    mj["object_events"] = [o] + [
        obj("OBJ_EVENT_GFX_HIKER", P(41, 12), "Route43_StormPlateau_EventScript_Dwight", move="MOVEMENT_TYPE_FACE_LEFT",
            ttype="TRAINER_TYPE_NORMAL", sight="4"),
        obj("OBJ_EVENT_GFX_ROCKER", P(25, 17), "Route43_StormPlateau_EventScript_Wren",
            ttype="TRAINER_TYPE_NORMAL", sight="3"),
        obj("OBJ_EVENT_GFX_ITEM_BALL", P(47, 28), "Route43_StormPlateau_EventScript_ThunderStone",
            flag="FLAG_JITEM_ROUTE43_STORM_PLATEAU_01"),
        obj("OBJ_EVENT_GFX_ITEM_BALL", P(45, 8), "JohtoItem_Find_Ether", flag="FLAG_JITEM_ROUTE43_STORM_PLATEAU_02"),
    ]
    def hid(xy, item, flag):
        return {"type": "hidden_item", "x": xy[0], "y": xy[1], "elevation": 3, "item": item, "flag": flag,
                "quantity": 1, "underfoot": False}
    mj["bg_events"] = [hid(P(24, 5), "ITEM_REVIVE", "FLAG_JHID_ROUTE43_STORM_PLATEAU_01"),
                       hid(P(46, 44), "ITEM_ZINC", "FLAG_JHID_ROUTE43_STORM_PLATEAU_02")]
    w = mj["warp_events"][0]
    w["x"], w["y"], w["elevation"] = door[0], door[1], 0
    p.write_text(json.dumps(mj, indent=2) + "\n")


if __name__ == "__main__":
    g, W, H = assemble()
    door, raikou = events(g, W, H)
    print(f"{W}x{H} door {door} raikou {raikou}")
    rk.render_blocks(C.PAIR, W, H, [g[(x, y)] for y in range(H) for x in range(W)],
                     lib.HERE / "raikou_v5" / "final_ids.png", scale=2, labels=True)
    if "--write" in sys.argv:
        write(g, W, H, door, raikou)
        print("written")
