#!/usr/bin/env python3
"""Dossier generator: for each Johto map, print the dropped non-trainer NPC candidates with their resolved HnS scripts+text.
usage: dump.py MapName [MapName...]   (or --all-index)"""
import json, re, sys
from common import *

SKIP_REASON = ("overworld Pokemon", "pickup/field", "no FR sprite", "sprite not in map")
EXT_SPRITE = {"GBA_KID": "GBA_KID", "GYM_GUY": "GYM_GUY", "OLD_WOMAN": "OLD_WOMAN", "SCIENTIST_F": "SCIENTIST",
              "SCIENTIST_M": "SCIENTIST", "ATTENDANT_M": "CLERK", "GIRL_1": "LASS", "NURSE": "NURSE",
              "MYSTERY_GIFT_MAN": "MG_DELIVERYMAN", "FOSSIL": "FOSSIL", "KIMONO_GIRL": "LASS", "SAGE": "OLD_MAN_2",
              "PROF_OAK": "PROF_OAK", "BILL": "BILL", "MOM": "MOM"}

_index = None
def hns_index():
    global _index
    if _index is None:
        _index = {}
        for p in list((HNS / "data").rglob("*.inc")):
            for k, v in parse_labels(p.read_text(errors="replace")).items():
                _index.setdefault(k, (p, v))
    return _index

def resolve(label, maplabels, seen, out, depth=0):
    if label in seen or depth > 6: return
    seen.add(label)
    ent = maplabels.get(label)
    src = "map"
    if ent is None:
        e = hns_index().get(label)
        if e is None: return
        ent, src = e[1], e[0].name
    out.append((label, ent, src))
    for ln in ent:
        if ln.startswith(".string"): continue
        for t in re.findall(r"\b([A-Z]\w+_(?:EventScript|Text|Movement|Common)\w*|Std_\w+|EventScript_\w+)\b", ln):
            resolve(t, maplabels, seen, out, depth + 1)

def dossier(mapname, d):
    mj = load_map(mapname)
    src = HNS / "data/maps" / mapname / "scripts.inc"
    maplabels = parse_labels(src.read_text()) if src.exists() else {}
    v = d[mapname]
    print("=" * 78)
    cur = mj.get("object_events", [])
    l = layout_of(mj)
    print("MAP %s  size %dx%d  FR objects now: %d" % (mapname, l["width"], l["height"], len(cur)))
    for o in cur:
        print("   existing: %-34s (%d,%d) %s" % (o["graphics_id"].replace("OBJ_EVENT_GFX_", ""), o["x"], o["y"], o["script"]))
    for o in v["objects"]:
        if o["trainer_type"] != "TRAINER_TYPE_NONE" or o["reason"].startswith(SKIP_REASON): continue
        g = o["gfx"].replace("OBJ_EVENT_GFX_", "")
        t = tile(mapname, o["x"], o["y"])
        print("-" * 78)
        print("CAND #%d gfx=%s (FR: %s) at (%d,%d) tile(meta,coll,elev)=%s  move=%s rng=%s,%s hideflag=%s" % (
            o["index"], g, EXT_SPRITE.get(g, g), o["x"], o["y"], t, o["raw"]["movement_type"], o["raw"]["movement_range_x"],
            o["raw"]["movement_range_y"], o["flag"]))
        print("  script=%s   dropped because: %s" % (o["script"], o["reason"][:60]))
        out = []; resolve(o["script"], maplabels, set(), out)
        for label, lines, s in out:
            if all(x.startswith(".string") for x in lines):
                print("  TEXT %s: %s" % (label, decode_text(lines)))
            elif not label.endswith(("_Movement",)) and "Movement" not in label:
                print("  [%s]%s" % (label, "" if s == "map" else " (from %s)" % s))
                for x in lines: print("      " + x)

if __name__ == "__main__":
    d = json.loads(DROPPED.read_text())
    for n in sys.argv[1:]:
        dossier(n, d)
