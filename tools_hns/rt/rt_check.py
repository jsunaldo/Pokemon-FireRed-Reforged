#!/usr/bin/env python3
"""Grep proof: every HnS trainer object in dropped_scripts.json is restored in the port or on the skip list with a reason."""
import json, os, re, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rt_common as C, rt_catalog as K
class G:
    @staticmethod
    def mapname_label(h, m):
        suf = h.split('_EventScript_', 1)[1] if '_EventScript_' in h else h
        return '%s_EventScript_%s' % (m, suf)
keep, skip, HT, CL = K.collect()
ids = open(C.ROOT + "/include/constants/opponents_johto_route.h").read()
trows = open(C.ROOT + "/src/data/trainers_johto_route.h").read()
total = sum(1 for v in C.DROPPED.values() for o in v.get("objects", []) if o["trainer_type"] != "TRAINER_TYPE_NONE")
bad, nrest = [], 0
for r in keep:
    label = G.mapname_label(r["obj"]["script"], r["map"])
    mj = open(C.ROOT + "/data/maps/%s/map.json" % r["map"]).read()
    sc = open(C.ROOT + "/data/maps/%s/scripts.inc" % r["map"]).read()
    const = "TRAINER_JR_" + r["hns_trainer"][8:]
    ok = ('"script": "%s"' % label in mj) and (label + "::" in sc) and ("define %s " % const in ids) and ("[%s] = {" % const in trows)
    if r["ht"]["double"] is False and r["kind"] != "single": ok = False
    if ok: nrest += 1
    else: bad.append((r["map"], label))
reasons = collections.Counter(r["reason"] for r in skip)
# trainer objects that exist in dropped_scripts but are not in keep or skip (would be a hole)
seen = {(r["map"], r["idx"]) for r in keep} | {(r["map"], r["idx"]) for r in skip}
holes = []
for m, v in C.DROPPED.items():
    for o in v.get("objects", []):
        if o["trainer_type"] != "TRAINER_TYPE_NONE" and (m, o["index"]) not in seen:
            holes.append((m, o["index"], o["script"]))
print("trainer objects in dropped_scripts.json:", total)
print("restored (object+script+id+table row all present):", nrest, "of", len(keep))
print("skipped with reason:", len(skip))
for k, v in reasons.most_common(): print("   %3d  %s" % (v, k))
print("holes (neither restored nor skipped):", len(holes), holes[:5])
print("restoration failures:", bad[:5])
print("TOTAL CHECK:", "OK" if (not bad and not holes and nrest + len(skip) == total) else "FAIL (%d + %d vs %d)" % (nrest, len(skip), total))
