#!/usr/bin/env python3
"""Write Route119_SecretBase into the worktree: layout (map.bin/border.bin + layouts.json), map.json, stub scripts, map_groups, script include.
Run sbase_port.py first (tilesets + idmap).  Idempotent."""
import json, struct
from pathlib import Path
WT = Path(__file__).resolve().parent.parent
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sbase_design as SD

NAME, LID, MID = "Route119_SecretBase", "LAYOUT_ROUTE119_SECRET_BASE", "MAP_ROUTE119_SECRET_BASE"
PRIM, SEC = "gTileset_HoennIntSecretBase", "gTileset_HoennIntSecretBaseBlueCave"


def idmap():
    return {int(k): v for k, v in json.loads((Path(__file__).resolve().parent / "sbase/idmap.json").read_text())["emerald_to_fr"].items()}


def raw_blocks(d, im):
    out = []
    for y in range(d["H"]):
        for x in range(d["W"]):
            mid = d["ids"][y][x]
            out.append((im[mid] if mid >= 512 else mid) | (d["col"][y][x] << 10) | (d["elev"][y][x] << 12))
    return out


def obj(gfx, x, y, move, script, local=None):
    return {"graphics_id": gfx, "x": x, "y": y, "elevation": 3, "movement_type": move, "movement_range_x": 0, "movement_range_y": 0,
            "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0", "script": script, "flag": "0", "type": "object"}


def main():
    d, im = SD.design(), idmap()
    ld = WT / "data/layouts" / NAME
    ld.mkdir(exist_ok=True)
    (ld / "map.bin").write_bytes(b"".join(struct.pack("<H", v) for v in raw_blocks(d, im)))
    (ld / "border.bin").write_bytes(struct.pack("<4H", *([im[0x210]] * 4)))
    lj = WT / "data/layouts/layouts.json"
    j = json.loads(lj.read_text())
    ent = {"id": LID, "name": NAME + "_Layout", "width": d["W"], "height": d["H"], "border_width": 2, "border_height": 2,
           "primary_tileset": PRIM, "secondary_tileset": SEC, "border_filepath": "data/layouts/%s/border.bin" % NAME,
           "blockdata_filepath": "data/layouts/%s/map.bin" % NAME}
    j["layouts"] = [l for l in j["layouts"] if l.get("id") != LID] + [ent]
    lj.write_text(json.dumps(j, indent=2) + "\n")
    md = WT / "data/maps" / NAME
    md.mkdir(exist_ok=True)
    objs = [obj("OBJ_EVENT_GFX_YOUNGSTER", d["trainer"][0], d["trainer"][1], "MOVEMENT_TYPE_FACE_DOWN", NAME + "_EventScript_Trainer")]
    objs += [obj("OBJ_EVENT_GFX_ITEM_BALL", x, y, "MOVEMENT_TYPE_FACE_DOWN", NAME + "_EventScript_Doll") for x, y in d["dolls"]]
    mj = {"id": MID, "name": NAME, "layout": LID, "music": "MUS_HOENN_FORTREE", "region_map_section": "MAPSEC_ROUTE_119", "requires_flash": False,
          "map_type": "MAP_TYPE_INDOOR", "allow_cycling": False, "allow_escaping": False, "allow_running": True, "show_map_name": False,
          "weather": "WEATHER_NONE", "floor_number": 0, "battle_scene": "MAP_BATTLE_SCENE_NORMAL", "object_events": objs, "bg_events": [],
          "coord_events": [],
          "warp_events": [{"x": d["exit"][0], "y": d["exit"][1], "elevation": 0, "dest_map": "MAP_DYNAMIC", "dest_warp_id": "WARP_ID_DYNAMIC"}]}
    (md / "map.json").write_text(json.dumps(mj, indent=2) + "\n")
    (md / "scripts.inc").write_text(
        NAME + "_MapScripts::\n\t.byte 0\n\n"
        + NAME + "_EventScript_Trainer::\n\tmsgbox " + NAME + "_Text_Stub, MSGBOX_NPC\n\tend\n\n"
        + NAME + "_EventScript_Doll::\n\tmsgbox " + NAME + "_Text_Stub, MSGBOX_NPC\n\tend\n\n"
        + NAME + "_Text_Stub:\n\t.string \"(Secret base stub - scripts pending.)$\"\n")
    gp = WT / "data/maps/map_groups.json"
    g = json.loads(gp.read_text())
    if NAME not in g["gMapGroup_HoennInterior3"]:
        g["gMapGroup_HoennInterior3"].append(NAME)
        gp.write_text(json.dumps(g, indent=2) + "\n")
    ip = WT / "data/maps/hoenn_interior_map_scripts.inc"
    line = '\t.include "data/maps/%s/scripts.inc"\n' % NAME
    t = ip.read_text()
    if line not in t:
        anchor = '\t.include "data/maps/Route119_WeatherInstitute_2F/scripts.inc"\n'
        ip.write_text(t.replace(anchor, anchor + line))
    print("wrote", NAME, d["W"], "x", d["H"])


if __name__ == "__main__":
    main()
