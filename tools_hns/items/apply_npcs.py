#!/usr/bin/env python3
"""Apply specs/*.json (dungeon/tower/cave NPCs) to the tree. Idempotent per map (marker block). Python 3.9.
Gift flags (FLAG_JGIFT_*) are allocated by apply_items.py (FLAG_EXT_GENERAL 384..767) - run this first, then apply_items.py."""
import json, re, glob
from icommon import *

BEGIN = "@ ---- v3-johto-items NPCs (tools_hns/items/specs) BEGIN ----"
END = "@ ---- v3-johto-items NPCs END ----"

def included(mapname):
    needle = "data/maps/%s/scripts.inc" % mapname
    for p in [WT / "data/event_scripts.s", WT / "data/maps/hns_map_scripts.inc", WT / "data/maps/hns_interior_map_scripts.inc"]:
        if p.exists() and needle in p.read_text(): return True
    return False

for f in sorted(glob.glob(str(HERE / "specs/*.json"))):
    sp = json.loads(Path(f).read_text()); mn = sp["map"]
    sp_path = WT / "data/maps" / mn / "scripts.inc"; text = sp_path.read_text()
    mjp = WT / "data/maps" / mn / "map.json"; mj = json.loads(mjp.read_text())
    if BEGIN in text:
        blk = text[text.index(BEGIN):]
        old = set(re.findall(r"^(\w+)::\s*$", blk, re.M))
        text = text[:text.index(BEGIN)].rstrip() + "\n"
        mj["object_events"] = [o for o in mj.get("object_events", []) if o["script"] not in old]
    sp_path.write_text(text.rstrip() + "\n\n" + BEGIN + "\n" + sp["asm"].strip() + "\n" + END + "\n")
    for o in sp["objects"]:
        t = tile(mn, o["x"], o["y"])
        mj.setdefault("object_events", []).append({"graphics_id": o["gfx"], "x": o["x"], "y": o["y"], "elevation": t[2] if t[2] != 15 else 0,
            "movement_type": o.get("movement", "MOVEMENT_TYPE_FACE_DOWN"), "movement_range_x": o.get("rx", 0), "movement_range_y": o.get("ry", 0),
            "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0", "script": o["script"], "flag": "0"})
    mjp.write_text(json.dumps(mj, indent=2) + "\n")
    if not included(mn): print("WARN: %s scripts.inc not .included anywhere" % mn)
    print("applied %s: %d objects" % (mn, len(sp["objects"])))
