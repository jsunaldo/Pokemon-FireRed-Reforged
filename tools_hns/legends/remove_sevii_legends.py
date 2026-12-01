#!/usr/bin/env python3
"""Return the v2-added legendary spots in Kanto/Sevii to vanilla FireRed: remove the legendary object, its scripts and text.
Logged to docs/hoenn_maps/legend_sevii_removals.json.  Python 3.9.  Run from the worktree root."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent.parent
MAPS = ["FiveIsland_WaterLabyrinth", "MtEmber_RubyPath_B5F", "SevenIsland_SevaultCanyon", "SevenIsland_TanobyRuins_RixyChamber",
        "SevenIsland_TanobyRuins_ScufibChamber", "SevenIsland_TanobyRuins_DilfordChamber", "OneIsland_TreasureBeach"]
BLK = re.compile(r"^(\w+)::?[ \t]*\n((?:(?!^\w+::?).*\n?)*)", re.M)
LEG = re.compile(r"_(EventScript_(Legend|LegendDone|LegendGone|HideLegend|DoHideLegend)_|Text_Legend_)[A-Z]+$")
log = {}
for m in MAPS:
    d = ROOT / "data/maps" / m
    j = json.loads((d / "map.json").read_text())
    objs = j["object_events"]
    gone = [o for o in objs if str(o.get("local_id", "")).startswith("LOCALID_LEGEND_")]
    j["object_events"] = [o for o in objs if o not in gone]
    (d / "map.json").write_text(json.dumps(j, indent=2) + "\n")
    rec = {"objects_removed": [{"gfx": o["graphics_id"], "x": o["x"], "y": o["y"], "local_id": o["local_id"], "script": o["script"]} for o in gone], "labels_removed": []}
    for fn in ("scripts.inc", "text.inc"):
        p = d / fn
        if not p.exists():
            continue
        t = p.read_text()
        def drop(mm):
            if LEG.search(mm.group(1)):
                rec["labels_removed"].append(mm.group(1))
                return ""
            return mm.group(0)
        t = BLK.sub(drop, t)
        # OnTransition that only called HideLegend -> vanilla had none (or keep the remaining calls)
        ot = re.search(r"^(\w+_OnTransition)::\n((?:\t.*\n)*)", t, re.M)
        if ot:
            body = [l for l in ot.group(2).splitlines() if "HideLegend" not in l]
            if [l for l in body if l.strip() not in ("end",)]:
                t = t.replace(ot.group(0), ot.group(1) + "::\n" + "".join(l + "\n" for l in body) + "\n")
            else:
                t = t.replace(ot.group(0), "")
                t = re.sub(r"\tmap_script MAP_SCRIPT_ON_TRANSITION, %s\n" % ot.group(1), "", t)
                rec["labels_removed"].append(ot.group(1) + " (only hid the legend)")
        t = re.sub(r"\n{3,}", "\n\n", t).rstrip("\n") + "\n"
        p.write_text(t)
    log[m] = rec
(ROOT / "docs/hoenn_maps/legend_sevii_removals.json").write_text(json.dumps(log, indent=1) + "\n")
print(json.dumps({k: (len(v["objects_removed"]), len(v["labels_removed"])) for k, v in log.items()}))
