"""Entei's summit (MtMortar_EnteiChamber): outdoor volcanic peak, General + SeviiIslands123 (Mt Ember vocabulary).
    python3 build_entei_summit.py SEED"""
import sys, json
sys.path.insert(0, ".")
import lib, summit
NAME = summit.NAME
SRC = "MtMortar_B1F"


def write_events(W, H):
    ex, ey = summit.ENTEI
    mx, my = summit.MOUTH
    objs = [{"graphics_id": "OBJ_EVENT_GFX_ENTEI", "x": ex, "y": ey, "elevation": 3,
             "movement_type": "MOVEMENT_TYPE_FACE_DOWN", "movement_range_x": 0, "movement_range_y": 0,
             "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0",
             "script": f"{NAME}_EventScript_Entei", "flag": "0"}]
    warps = [{"x": mx, "y": my, "elevation": 0, "dest_map": "MAP_MT_MORTAR_B1F", "dest_warp_id": "2"}]
    lid = "LAYOUT_" + lib.snake(NAME)
    lib.write_map_json(NAME, lid, "MUS_SEVII_CAVE", "MAPSEC_MT_MORTAR", map_type="MAP_TYPE_ROUTE", objects=objs, warps=warps)
    p = lib.ROOT / "data/maps" / NAME / "map.json"
    mj = json.loads(p.read_text())
    mj["allow_escaping"] = False      # outdoor summit, like MtEmber_Exterior
    p.write_text(json.dumps(mj, indent=2) + "\n")


ARCH = (11, 1)     # cave-exit arch in Mortar B1F's north wall (vanilla Silver 2F / 1F South stamp: 28B 28C 28D / 294)


def build_source_edit():
    """B1F warp 2 -> a vanilla cave-exit arch (28B 28C 28D over 294, 2D9 floor), re-tiled with the exact seam solver."""
    x, y = ARCH
    base_l, base_b = lib.baseline_blocks("LAYOUT_MT_MORTAR_B1F")
    allids = sorted({v & 0x3FF for v in base_b})
    stamp = {(x - 1, 0): lib.raw(0x28B, 1, 0), (x, 0): lib.raw(0x28C, 1, 0), (x + 1, 0): lib.raw(0x28D, 1, 0),
             (x, 1): lib.raw(0x294, 0, 3), (x, 2): lib.raw(0x2D9, 0, 3)}
    for yy in range(1, 6):          # keep the existing NW ladder corner (warp 0) exactly as it is
        for xx in range(1, 5):
            stamp[(xx, yy)] = base_b[yy * base_l["width"] + xx]
    l, b = lib.edit_region("LAYOUT_MT_MORTAR_B1F", (x - 5, 0, x + 5, 6), stamp, extra_ids=allids, log=lambda *a: None)
    for (cx, cy) in ((9, 2),):   # two cave rocks that would wall the arch's carpet off from the room
        b[cy * l["width"] + cx] = lib.raw(0x281, 0, 3)
    lib.write_blocks(l, b)
    p = lib.ROOT / "data/maps" / SRC / "map.json"
    mj = json.loads(p.read_text())
    for w in mj["warp_events"]:
        if w["dest_map"] == lib.map_const(NAME):
            w["x"], w["y"], w["elevation"] = x, y, 0
    p.write_text(json.dumps(mj, indent=2) + "\n")


if __name__ == "__main__":
    seed = int(sys.argv[1])
    pads = eval(sys.argv[2]) if len(sys.argv) > 2 else (0, 0, 0, 0)
    blocks, ids, rows, (W, H) = summit.build(seed=seed, pads=pads, maxn=8000)
    lid = lib.register_layout(NAME, W, H, *summit.PAIR, blocks, summit.BORDER)
    write_events(W, H)
    build_source_edit()
    print("ok", lid, W, H)
