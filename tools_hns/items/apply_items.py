#!/usr/bin/env python3
"""Apply plan.json to the tree (idempotent).  Python 3.9.
 - object events: item balls (ITEM_BALL gfx + shared JohtoItem_Find_* scripts), rocks (EventScript_RockSmash), boulders (EventScript_StrengthBoulder)
 - bg events: hidden items (flag = FLAG_EXT_GENERAL, packed by the widened hidden-item word), berry trees (sign-style one-time gift)
 - data/scripts/johto_items.inc (scripts + texts), flags block in include/constants/flags.h (FLAG_EXT_GENERAL 384..767)"""
import json, re, sys
from icommon import *

FLAGS_H = WT / "include/constants/flags.h"
ALLOC = HERE / "flags_alloc.json"
INC = WT / "data/scripts/johto_items.inc"
FSTART, FEND = 384, 767
HDR_BEGIN = "// ---- v3-johto-items flags (FLAG_EXT_GENERAL 384..767) BEGIN ----"
HDR_END = "// ---- v3-johto-items flags END ----"
OUR_GFX = {"OBJ_EVENT_GFX_ITEM_BALL", "OBJ_EVENT_GFX_ROCK_SMASH_ROCK", "OBJ_EVENT_GFX_PUSHABLE_BOULDER", "OBJ_EVENT_GFX_FOSSIL", "OBJ_EVENT_GFX_OLD_AMBER"}

def camel(item):
    return "".join(w.capitalize() for w in item.replace("ITEM_", "").split("_"))
def mapkey(m): return re.sub(r"[^A-Z0-9]+", "_", m.upper()).strip("_")
def berry_item(b):
    m = re.match(r"BERRY_TREE_(?:ROUTE_\d+_)?([A-Z]+?)(?:_\d+)?$", b)
    return "ITEM_%s_BERRY" % m.group(1) if m else None

def main():
    plan = json.load(open(HERE / "plan.json"))
    alloc = json.loads(ALLOC.read_text()) if ALLOC.exists() else {}
    def flag(name):
        if name not in alloc:
            used = set(alloc.values()); n = next(i for i in range(FSTART, FEND + 1) if i not in used); alloc[name] = n
        return name
    scripts = {}           # label -> body (item scripts, shared)
    texts, tree_scripts = [], []
    applied = []
    for m, P in plan.items():
        if "skipped_map" in P: continue
        if not (P["balls"] or P["hidden"] or P["rocks"] or P["boulders"] or P["trees"]): continue
        mp = WT / "data/maps" / m / "map.json"; mj = json.loads(mp.read_text())
        # strip previous application
        mj["object_events"] = [o for o in mj.get("object_events", []) if not (o["graphics_id"] in OUR_GFX and (o["script"].startswith("JohtoItem_") or o["script"] in ("EventScript_RockSmash", "EventScript_StrengthBoulder")))]
        mj["bg_events"] = [b for b in mj.get("bg_events", []) if not ((b["type"] == "hidden_item" and b.get("flag", "").startswith("FLAG_JHID_")) or (b["type"] == "sign" and "_EventScript_BerryTree" in b.get("script", "")))]
        key = mapkey(m)
        for i, b in enumerate(P["balls"], 1):
            it, q = b["item"], b.get("qty", 1)
            lab = "JohtoItem_Find_" + camel(it) + ("_x%d" % q if q != 1 else "")
            scripts[lab] = "\tfinditem %s%s\n\tend\n" % (it, ", %d" % q if q != 1 else "")
            t = tile(m, b["x"], b["y"])
            gfx = {"ITEM_DOME_FOSSIL": "OBJ_EVENT_GFX_FOSSIL", "ITEM_HELIX_FOSSIL": "OBJ_EVENT_GFX_FOSSIL", "ITEM_OLD_AMBER": "OBJ_EVENT_GFX_OLD_AMBER"}.get(it, "OBJ_EVENT_GFX_ITEM_BALL")
            mj["object_events"].append({"graphics_id": gfx, "x": b["x"], "y": b["y"], "elevation": t[2] if t[2] != 15 else 0,
                "movement_type": "MOVEMENT_TYPE_FACE_DOWN", "movement_range_x": 1, "movement_range_y": 1, "trainer_type": "TRAINER_TYPE_NONE",
                "trainer_sight_or_berry_tree_id": "0", "script": lab, "flag": flag("FLAG_JITEM_%s_%02d" % (key, i))})
        temps = list(range(0x1F, 0x10, -1))
        for kind, lst, gfx, scr, mv in (("rock", P["rocks"], "OBJ_EVENT_GFX_ROCK_SMASH_ROCK", "EventScript_RockSmash", "MOVEMENT_TYPE_LOOK_AROUND"),
                                        ("boulder", P["boulders"], "OBJ_EVENT_GFX_PUSHABLE_BOULDER", "EventScript_StrengthBoulder", "MOVEMENT_TYPE_FACE_DOWN")):
            for r in lst:
                t = tile(m, r["x"], r["y"])
                if kind == "rock": fl = "FLAG_TEMP_%X" % temps.pop(0)
                else: fl = "0"
                mj["object_events"].append({"graphics_id": gfx, "x": r["x"], "y": r["y"], "elevation": t[2] if t[2] != 15 else 0,
                    "movement_type": mv, "movement_range_x": 1 if kind == "rock" else 0, "movement_range_y": 1 if kind == "rock" else 0,
                    "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0", "script": scr, "flag": fl})
        for i, h in enumerate(P["hidden"], 1):
            t = tile(m, h["x"], h["y"])
            mj.setdefault("bg_events", []).append({"type": "hidden_item", "x": h["x"], "y": h["y"], "elevation": t[2] if t[2] != 15 else 0,
                "item": h["item"], "flag": flag("FLAG_JHID_%s_%02d" % (key, i)), "quantity": h.get("qty", 1), "underfoot": False})
        for i, tr in enumerate(P["trees"], 1):
            item = berry_item(tr["berry"]); assert item in FR_ITEMS, tr
            t = tile(m, tr["x"], tr["y"]); fl = flag("FLAG_JITEM_%s_T%d" % (key, i))
            lab = "%s_EventScript_BerryTree%d" % (m, i)
            mj.setdefault("bg_events", []).append({"type": "sign", "x": tr["x"], "y": tr["y"], "elevation": t[2] if t[2] != 15 else 0,
                "player_facing_dir": "BG_EVENT_PLAYER_FACING_ANY", "script": lab})
            berry = item.replace("ITEM_", "").replace("_", " ")
            tree_scripts.append("""%(lab)s::
	lockall
	goto_if_set %(fl)s, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace %(item)s, 1
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox JohtoItem_Text_BerryTreeFruit, MSGBOX_DEFAULT
	giveitem %(item)s, 1
	setflag %(fl)s
	releaseall
	end
""" % dict(lab=lab, fl=fl, item=item))
        mp.write_text(json.dumps(mj, indent=2) + "\n")
        applied.append(m)
    for f in sorted((HERE / "specs").glob("*.json")):
        for name in sorted(set(re.findall(r"\b(FLAG_JGIFT_\w+)", json.loads(f.read_text()).get("asm", "")))): flag(name)
    # shared scripts / texts
    body = "@ Generated by tools_hns/items/apply_items.py. Do not edit by hand.\n\n"
    for lab in sorted(scripts): body += lab + "::\n" + scripts[lab] + "\n"
    body += "\n".join(tree_scripts) + """
JohtoItem_EventScript_BerryTreeEmpty::
	msgbox JohtoItem_Text_BerryTreeEmpty, MSGBOX_DEFAULT
	releaseall
	end

JohtoItem_EventScript_BerryTreeBagFull::
	msgbox JohtoItem_Text_BerryTreeBagFull, MSGBOX_DEFAULT
	releaseall
	end

JohtoItem_Text_BerryTreeFruit:
	.string "A BERRY is hanging from the tree!$"

JohtoItem_Text_BerryTreeEmpty:
	.string "The tree has no more BERRIES.$"

JohtoItem_Text_BerryTreeBagFull:
	.string "There is a BERRY here, but your BAG\\n"
	.string "is full. Make room and come back.$"
"""
    INC.write_text(body)
    ev = (WT / "data/event_scripts.s").read_text()
    inc_line = '\t.include "data/scripts/johto_items.inc"\n'
    if inc_line not in ev:
        anchor = '\t.include "data/scripts/item_ball_scripts.inc"\n'
        assert anchor in ev
        ev = ev.replace(anchor, anchor + inc_line); (WT / "data/event_scripts.s").write_text(ev)
    ALLOC.write_text(json.dumps(alloc, indent=1, sort_keys=True))
    h = FLAGS_H.read_text()
    if HDR_BEGIN in h:
        a = h.index(HDR_BEGIN); b = h.index(HDR_END) + len(HDR_END) + 1
        h = h[:a].rstrip() + "\n\n" + h[b:].lstrip("\n")
    blk = HDR_BEGIN + "\n" + "".join("#define %-44s FLAG_EXT_GENERAL(%d)\n" % (k, v) for k, v in sorted(alloc.items(), key=lambda x: x[1])) + HDR_END + "\n\n"
    tail = "#endif // GUARD_CONSTANTS_FLAGS_H"
    i = h.rindex(tail); h = h[:i] + blk + h[i:]
    FLAGS_H.write_text(h)
    print("applied", len(applied), "maps;", len(alloc), "flags")
main()
