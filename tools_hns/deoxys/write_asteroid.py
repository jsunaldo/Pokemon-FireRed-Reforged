"""write_asteroid.py - writes SpaceAsteroid (layout, border, map.json, group, includes) from asteroid_ids.json.

Layout pair: gTileset_GeneralSpace (General with space-black water palettes) + gTileset_SeviiIslands67.
Every void cell is written with collision 1 (vanilla uses collision 1 for all of them), so there is no
surfing into space. Event coordinates live in EVENTS below."""
import json
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lib  # noqa: E402
from lib import T, kit  # noqa: E402
import actx  # noqa: E402

NAME = "SpaceAsteroid"
PAIR = actx.PAIR
REAL = ("gTileset_GeneralSpace", "gTileset_SeviiIslands67")
BORDER = (0x276, 0x276, 0x276, 0x276)
GROUP = "gMapGroup_HoennInterior3"

# Event positions (x, y). Kept here so the build and the reach check agree.
DEOXYS = (13, 9)            # summit between two boulders, facing the stairs (13-14, 12-13); talked to from (13,10)
STONE = (13, 7)             # the meteorite just behind it (visible above its head)
CAPSULE = (28, 36)          # the landing craft: Mossdeep Space Center rocket (Emerald art), body sprite 64x64
ROCKET_NOSE = (28, 32)      # its 32x32 nose sprite, exactly 4 tiles above the body so the two join into one rocket
CAPSULE_BLOCKERS = [(27, 36), (29, 36)]   # invisible, same script: the 32px-wide fins straddle x27-29
ARRIVAL = (28, 37)          # where the launch warp lands (SpaceCenter_EventScript_LaunchScientist), facing the capsule
ITEM = (26, 9)              # STAR PIECE, top of the dead-end alcove east of the summit
HIDDEN = (8, 32)            # hidden STARDUST, behind the mesa at the west end of the landing terrace


def attrs(P, mid):
    c = actx.cls(mid)
    if c in ("~", "r"):
        return (1, 0)
    if c == "#":
        return (1, 0)
    if c in (".", ",", "="):
        return (0, 3)
    return P.block(mid)[1:]


def obj(gfx, x, y, script, flag="0", lid=None, move="MOVEMENT_TYPE_FACE_DOWN"):
    o = {"graphics_id": gfx, "x": x, "y": y, "elevation": 3, "movement_type": move,
         "movement_range_x": 0, "movement_range_y": 0, "trainer_type": "TRAINER_TYPE_NONE",
         "trainer_sight_or_berry_tree_id": "0", "script": script, "flag": flag}
    if lid:
        o = {"local_id": lid, **o}
    return o


def main():
    ids = {tuple(map(int, k.split(","))): v for k, v in json.loads((HERE / (sys.argv[1] if len(sys.argv) > 1 else "asteroid_ids.json")).read_text()).items()}
    W = max(x for x, _ in ids) + 1
    H = max(y for _, y in ids) + 1
    P = T.Pair(PAIR)
    blocks = []
    for y in range(H):
        for x in range(W):
            m = ids[(x, y)]
            col, el = attrs(P, m)
            blocks.append(lib.raw(m, col, el))
    lid = lib.register_layout(NAME, W, H, REAL[0], REAL[1], blocks, BORDER)
    objects = [
        obj("OBJ_EVENT_GFX_DEOXYS_N", *DEOXYS, "SpaceAsteroid_EventScript_Deoxys", "FLAG_SPACE_HIDE_DEOXYS",
            "LOCALID_SPACE_ASTEROID_DEOXYS"),
        obj("OBJ_EVENT_GFX_METEORITE", *STONE, "SpaceAsteroid_EventScript_Stone", "0", "LOCALID_SPACE_ASTEROID_STONE"),
        obj("OBJ_EVENT_GFX_SPACE_ROCKET", *CAPSULE, "SpaceAsteroid_EventScript_Capsule", "0", "LOCALID_SPACE_ASTEROID_CAPSULE",
            "MOVEMENT_TYPE_FACE_DOWN"),
        obj("OBJ_EVENT_GFX_SPACE_ROCKET_NOSE", *ROCKET_NOSE, "SpaceAsteroid_EventScript_Capsule"),
        obj("OBJ_EVENT_GFX_ITEM_BALL", *ITEM, "SpaceAsteroid_EventScript_ItemStarPiece", "FLAG_JITEM_SPACE_ASTEROID_01"),
    ] + [obj("OBJ_EVENT_GFX_INVISIBLE", x, y, "SpaceAsteroid_EventScript_Capsule") for (x, y) in CAPSULE_BLOCKERS]
    bgs = [{"type": "hidden_item", "x": HIDDEN[0], "y": HIDDEN[1], "elevation": 3, "item": "ITEM_STARDUST",
            "flag": "FLAG_JHID_SPACE_ASTEROID_01", "quantity": 1, "underfoot": False}]
    lib.write_map_json(NAME, lid, "MUS_NONE", "MAPSEC_MOSSDEEP_CITY", objects=objects, bgs=bgs,
                       map_type="MAP_TYPE_UNDERGROUND", allow_cycling=False)
    mj = json.loads((lib.ROOT / "data/maps" / NAME / "map.json").read_text())
    mj["allow_escaping"] = False
    mj["show_map_name"] = False
    (lib.ROOT / "data/maps" / NAME / "map.json").write_text(json.dumps(mj, indent=2) + "\n")
    lib.add_to_group(NAME, GROUP)
    lib.add_includes([NAME])
    print("wrote", NAME, W, H)


if __name__ == "__main__":
    main()
