#!/usr/bin/env python3
"""Trainer Hill warp check: every warp in the 8 TrainerHill_* maps, the Route 40 gate and Route 40 itself must resolve both ways.
For each warp: destination map exists, dest warp id in range, the destination warp points back at the source map, and the
warp tile lies inside the map's layout.  Exit 1 on any error.  Run from anywhere."""
import json, sys
from pathlib import Path
WT = Path(__file__).resolve().parent.parent.parent
M = {}
for p in (WT / "data/maps").glob("*/map.json"):
    d = json.loads(p.read_text()); M[d["id"]] = (p.parent.name, d)
L = {d["id"]: d for d in json.loads((WT / "data/layouts/layouts.json").read_text())["layouts"] if "id" in d}
NEW = ["TrainerHill_" + n for n in ("Courtyard", "Entrance", "1F", "2F", "3F", "4F", "Roof", "Elevator")]
CHECK = NEW + ["Gate_Route40_TrainerHill_Courtyard", "Route40"]
byname = {v[0]: (k, v[1]) for k, v in M.items()}
errs, n = [], 0
for name in CHECK:
    sid, sm = byname[name]
    lay = L[sm["layout"]]
    for i, w in enumerate(sm["warp_events"]):
        n += 1
        tag = "%s#%d (%d,%d)" % (name, i, w["x"], w["y"])
        if not (0 <= w["x"] < lay["width"] and 0 <= w["y"] < lay["height"]): errs.append(tag + " outside map %dx%d" % (lay["width"], lay["height"]))
        dm = w["dest_map"]
        if dm not in M: errs.append(tag + " dest map %s does not exist" % dm); continue
        dname, dd = M[dm]
        di = int(w["dest_warp_id"])
        if not 0 <= di < len(dd["warp_events"]): errs.append(tag + " dest warp id %d out of range for %s (%d warps)" % (di, dname, len(dd["warp_events"]))); continue
        back = dd["warp_events"][di]
        ok = back["dest_map"] == sid
        print("%-4s %-40s -> %s#%d (%d,%d)  back -> %s#%s" % ("ok" if ok else "BAD", tag, dname, di, back["x"], back["y"], M.get(back["dest_map"], (back["dest_map"],))[0], back["dest_warp_id"]))
        if not ok: errs.append(tag + " dest warp %s#%d points to %s, not back here" % (dname, di, back["dest_map"]))
    # connections must also be mutual
    for c in sm.get("connections") or []:
        opp = {"up": "down", "down": "up", "left": "right", "right": "left"}[c["direction"]]
        cm = M.get(c["map"])
        if not cm: errs.append("%s connection to missing %s" % (name, c["map"])); continue
        okc = any(x["map"] == sid and x["direction"] == opp for x in (cm[1].get("connections") or []))
        print("%-4s %s connection %s -> %s %s" % ("ok" if okc else "BAD", name, c["direction"], cm[0], "(mutual)" if okc else "(NOT mutual)"))
        if not okc: errs.append("%s connection %s to %s is not mutual" % (name, c["direction"], cm[0]))
print("%d warps checked, %d errors" % (n, len(errs)))
for e in errs: print("ERROR", e)
sys.exit(1 if errs else 0)
