#!/usr/bin/env python3
"""Warp-graph check for the Hoenn outdoor + interior maps (data only).  Writes docs/hoenn_maps/warp_check_interiors.json."""
import json, sys
from pathlib import Path
FR = Path(__file__).resolve().parent.parent
G = json.loads((FR / "data/maps/map_groups.json").read_text())
names = [n for g in G["group_order"] if g in ("gMapGroup_Hoenn", "gMapGroup_HoennInterior1", "gMapGroup_HoennInterior2", "gMapGroup_HoennInterior3") for n in G[g]]
M = {n: json.loads((FR / "data/maps" / n / "map.json").read_text()) for n in names}
byid = {m["id"]: n for n, m in M.items()}
bad, nonrecip, stubs, dyn = [], [], [], []
for n, m in M.items():
    for i, w in enumerate(m["warp_events"]):
        d = w["dest_map"]
        if d == "MAP_HOENN_OUT_OF_REGION_STUB":
            stubs.append((n, i)); continue
        if d not in byid:
            if d == "MAP_LITTLEROOT_TOWN": pass
            bad.append((n, i, "dest map %s not in Hoenn set" % d)); continue
        dn = byid[d]; k = int(w["dest_warp_id"])
        if k >= len(M[dn]["warp_events"]):
            bad.append((n, i, "%s warp %d out of range (%d)" % (dn, k, len(M[dn]["warp_events"])))); continue
        back = M[dn]["warp_events"][k]
        if back["dest_map"] != m["id"]:
            nonrecip.append((n, i, dn, k, back["dest_map"]))
res = {"maps": len(M), "warps": sum(len(m["warp_events"]) for m in M.values()), "to_stub": len(stubs), "bad": bad, "non_reciprocal_count": len(nonrecip),
       "non_reciprocal": nonrecip}
(FR / "docs/hoenn_maps/warp_check_interiors.json").write_text(json.dumps(res, indent=1))
print({k: v for k, v in res.items() if k != "non_reciprocal"})
for x in nonrecip[:40]: print(x)
