#!/usr/bin/env python3
"""Apply NPC specs to the tree.  usage: apply.py [specs/X.json ...]  (default all).  Idempotent per map (marker block)."""
import json, re, sys, glob
from common import *

BEGIN = "@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----"
END = "@ ---- v3-npc END ----"
FLAGS_H = WT / "include/constants/flags.h"
ALLOC = HERE / "flags_alloc.json"
FSTART, FEND = 256, 383
HDR_BEGIN = "// ---- v3-npc flags (FLAG_EXT_GENERAL 256..383) BEGIN ----"
HDR_END = "// ---- v3-npc flags END ----"

def included(mapname):
    needle = "data/maps/%s/scripts.inc" % mapname
    for p in [WT / "data/event_scripts.s", WT / "data/maps/hns_map_scripts.inc", WT / "data/maps/hns_interior_map_scripts.inc"]:
        if p.exists() and needle in p.read_text(): return True
    return False

def main():
    files = sys.argv[1:] or sorted(glob.glob(str(HERE / "specs/*.json")))
    alloc = json.loads(ALLOC.read_text()) if ALLOC.exists() else {}
    for f in files:
        sp = json.loads(Path(f).read_text()); mn = sp["map"]
        if not sp["objects"]: continue
        for name in sorted(set(re.findall(r"\b(FLAG_JNPC_\w+)", sp.get("asm", "")))):
            if name not in alloc:
                used = set(alloc.values()); n = next(i for i in range(FSTART, FEND + 1) if i not in used)
                alloc[name] = n
        sp_path = WT / "data/maps" / mn / "scripts.inc"
        text = sp_path.read_text()
        mjp = WT / "data/maps" / mn / "map.json"
        mj = json.loads(mjp.read_text())
        # strip previous block
        tail = ""
        if BEGIN in text:
            blk = text[text.index(BEGIN):text.index(END)]
            tail = text[text.index(END) + len(END):]  # keep anything after the block (blocks may sit mid-file)
            old = set(re.findall(r"^(\w+)::\s*$", blk, re.M))
            text = text[:text.index(BEGIN)].rstrip() + "\n"
            mj["object_events"] = [o for o in mj.get("object_events", []) if o["script"] not in old]
        text = text.rstrip() + "\n\n" + BEGIN + "\n" + sp["asm"].strip() + "\n" + END + "\n" + tail
        sp_path.write_text(text)
        for o in sp["objects"]:
            t = tile(mn, o["x"], o["y"])
            ev = {"graphics_id": o["gfx"], "x": o["x"], "y": o["y"],
                  "elevation": o.get("elevation", t[2] if t[2] not in (15,) else 0),
                  "movement_type": o.get("movement", "MOVEMENT_TYPE_FACE_DOWN"),
                  "movement_range_x": o.get("rx", 0), "movement_range_y": o.get("ry", 0),
                  "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0",
                  "script": o["script"], "flag": o.get("hide_flag", "0")}
            if o.get("local_id"): ev = dict([("local_id", o["local_id"])] + list(ev.items()))
            mj.setdefault("object_events", []).append(ev)
        mjp.write_text(json.dumps(mj, indent=2) + "\n")
        if not included(mn): print("WARN: %s scripts.inc not .included anywhere" % mn)
        print("applied %s: %d objects" % (mn, len(sp["objects"])))
    ALLOC.write_text(json.dumps(alloc, indent=1, sort_keys=True))
    h = FLAGS_H.read_text()
    if HDR_BEGIN in h:
        a = h.index(HDR_BEGIN); b = h.index(HDR_END) + len(HDR_END) + 1
        h = h[:a].rstrip() + "\n\n" + h[b:].lstrip("\n")
    blk = HDR_BEGIN + "\n" + "".join("#define %-44s FLAG_EXT_GENERAL(%d)\n" % (k, v) for k, v in sorted(alloc.items(), key=lambda x: x[1])) + HDR_END + "\n\n"
    tail = "#endif // GUARD_CONSTANTS_FLAGS_H"
    i = h.rindex(tail)
    h = h[:i] + blk + h[i:]
    FLAGS_H.write_text(h)

main()
