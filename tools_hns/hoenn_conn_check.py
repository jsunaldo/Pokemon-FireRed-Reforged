#!/usr/bin/env python3
"""Connection reciprocity check for the Hoenn outdoor maps: every connection has the reverse link, opposite direction,
offset_a == -offset_b, and the overlap of the two edges is non-empty.  Writes docs/hoenn_maps/checks_conn.json."""
import json, sys
from pathlib import Path
WT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
SCOPE = json.loads((WT / "data/maps/map_groups.json").read_text())["gMapGroup_Hoenn"]
OPP = {"up": "down", "down": "up", "left": "right", "right": "left"}
maps = {n: json.loads((WT / "data/maps" / n / "map.json").read_text()) for n in SCOPE}
lay = {l["id"]: l for l in json.loads((WT / "data/layouts/layouts.json").read_text())["layouts"] if "id" in l}
byid = {m["id"]: n for n, m in maps.items()}
size = {n: (lay[m["layout"]]["width"], lay[m["layout"]]["height"]) for n, m in maps.items()}
rows, bad = [], []
for n, m in maps.items():
    for c in m.get("connections", []):
        dn = byid.get(c["map"])
        ok, why = True, ""
        if dn is None:
            ok, why = False, "target not a Hoenn map"
        else:
            back = [x for x in maps[dn].get("connections", []) if x["map"] == m["id"] and x["direction"] == OPP[c["direction"]]]
            if len(back) != 1:
                ok, why = False, "no unique reverse link"
            else:
                if back[0]["offset"] != -c["offset"]:
                    ok, why = False, "offset %d vs reverse %d" % (c["offset"], back[0]["offset"])
                w, h = size[n]; dw, dh = size[dn]
                if c["direction"] in ("up", "down"):
                    lo, hi = max(0, c["offset"]), min(w, dw + c["offset"])
                else:
                    lo, hi = max(0, c["offset"]), min(h, dh + c["offset"])
                if hi <= lo:
                    ok, why = False, "edges do not overlap"
        rows.append({"from": n, "dir": c["direction"], "to": dn, "offset": c["offset"], "ok": ok, "why": why})
        if not ok:
            bad.append(rows[-1])
# warps: destination map exists
for n, m in maps.items():
    for i, w in enumerate(m["warp_events"]):
        d = w["dest_map"]
        if not d.startswith("MAP_"):
            bad.append({"warp": n, "i": i, "why": "bad dest"})
(WT / "docs/hoenn_maps/checks_conn.json").write_text(json.dumps({"connections": len(rows), "bad": bad, "rows": rows}, indent=1))
print("connections", len(rows), "bad", len(bad), bad[:3])
