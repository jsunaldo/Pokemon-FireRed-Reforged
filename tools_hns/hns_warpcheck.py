#!/usr/bin/env python3
"""Warp graph check for the Johto outdoor + interior maps, straight from the FR map.json files vs the HnS source.
Writes hns_johto/warp_graph_check.json and warp_graph_check.md"""
import json, os, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent.parent
os.environ.setdefault("HOENN_FR", str(ROOT / "wt-jint"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hns_batch as B
import hns_interiors as I
FR, HNS, OUT = B.FR, B.HNS, B.OUT
inn = json.loads((OUT / "interior_scope.json").read_text())["interiors"]
outdoor = list(B.SCOPE)
allm = outdoor + inn
J = {}
for n in allm:
    J[n] = json.loads((HNS / "data/maps" / n / "map.json").read_text())
hid = {J[n]["id"]: n for n in allm}
F = {I.FR_NAME(n): json.loads((FR / "data/maps" / I.FR_NAME(n) / "map.json").read_text()) for n in allm}
stubmap = json.loads((FR / "data/maps" / I.STUB / "map.json").read_text())
fid = {m["id"]: nm for nm, m in F.items()}
fid[I.STUB_ID] = I.STUB
F[I.STUB] = stubmap
errs, stats = [], {"warps": 0, "real": 0, "stub": 0, "dynamic_elevator": 0, "dev_dropped": 0}
# HnS filtered index (dev hub warps dropped), independent recomputation
filt = {}
for n in allm:
    k, d = 0, {}
    for i, w in enumerate(J[n].get("warp_events", [])):
        if w["dest_map"] != "MAP_WORLD_HUB":
            d[i] = k
            k += 1
    filt[n] = d
placeholders = ("MAP_VIRIDIAN_CITY_", "MAP_MT_MOON_", "MAP_PEWTER", "MAP_CERULEAN", "MAP_PALLET", "MAP_VERMILION")
stub_list, onew_hns, onew_fr, dev = [], [], [], []
for n in allm:
    fm = F[I.FR_NAME(n)]
    exp = []
    for i, w in enumerate(J[n].get("warp_events", [])):
        if w["dest_map"] == "MAP_WORLD_HUB":
            dev.append((n, i)); stats["dev_dropped"] += 1
            continue
        exp.append((i, w))
    if len(exp) != len(fm["warp_events"]):
        errs.append("%s warp count %d != %d" % (n, len(exp), len(fm["warp_events"])))
        continue
    for (i, w), fw in zip(exp, fm["warp_events"]):
        stats["warps"] += 1
        if (w["x"], w["y"], w["elevation"]) != (fw["x"], fw["y"], fw["elevation"]):
            errs.append("%s warp %d position differs" % (n, i))
        if fw["dest_map"].startswith(placeholders):
            errs.append("%s warp %d still a Kanto placeholder %s" % (n, i, fw["dest_map"]))
        if w["dest_map"] == "MAP_DYNAMIC":
            stats["dynamic_elevator"] += 1
            tgt = "GoldenrodCity_DepartmentStore_1F"
            ok = fid.get(fw["dest_map"]) == tgt
            if not ok: errs.append("%s elevator warp not to 1F" % n)
            onew_hns.append((n, i, "MAP_DYNAMIC (elevator exit; HnS picks the floor by script)"))
            continue
        if w["dest_map"] in hid:
            stats["real"] += 1
            dn = hid[w["dest_map"]]
            di = int(w["dest_warp_id"])
            if fw["dest_map"] != F[I.FR_NAME(dn)]["id"]:
                errs.append("%s warp %d dest %s != %s" % (n, i, fw["dest_map"], F[I.FR_NAME(dn)]["id"]))
                continue
            if di not in filt[dn]:
                errs.append("%s warp %d -> %s warp %d was dropped in FR" % (n, i, dn, di)); continue
            if int(fw["dest_warp_id"]) != filt[dn][di]:
                errs.append("%s warp %d dest idx %s != expected %d" % (n, i, fw["dest_warp_id"], filt[dn][di]))
            if int(fw["dest_warp_id"]) >= len(F[I.FR_NAME(dn)]["warp_events"]):
                errs.append("%s warp %d dest idx out of range" % (n, i))
        else:
            stats["stub"] += 1
            if fw["dest_map"] != I.STUB_ID or fw["dest_warp_id"] != "0":
                errs.append("%s warp %d should go to the stub: %s" % (n, i, fw["dest_map"]))
            stub_list.append({"map": I.FR_NAME(n), "warp_index_fr": filt[n][i], "x": w["x"], "y": w["y"], "hns_dest": hid.get(w["dest_map"]) or w["dest_map"]})
# stub's own warp
sw = stubmap["warp_events"][0]
if sw["dest_map"] != "MAP_NEW_BARK_TOWN": errs.append("stub exit")
# reciprocity, FR graph: A:i -> B:j, reciprocal iff B:j -> A:i
def recip_fr():
    bad = []
    for nm, m in F.items():
        if nm == I.STUB: continue
        for i, w in enumerate(m["warp_events"]):
            if w["dest_map"] in (I.STUB_ID,): continue
            dn = fid.get(w["dest_map"])
            if dn is None: bad.append((nm, i, "dest unknown")); continue
            dw = F[dn]["warp_events"][int(w["dest_warp_id"])]
            ok = fid.get(dw["dest_map"]) == nm and int(dw["dest_warp_id"]) == i
            onew_fr.append((nm, i, dn, int(w["dest_warp_id"]), ok))
    return bad
bad = recip_fr()
errs += ["unknown dest %s" % str(b) for b in bad]
# HnS's own reciprocity, for the same pairs (HnS idx space)
def recip_hns():
    d = {}
    for n in allm:
        for i, w in enumerate(J[n].get("warp_events", [])):
            if w["dest_map"] in hid and w["dest_map"] != "MAP_WORLD_HUB":
                dn = hid[w["dest_map"]]
                di = int(w["dest_warp_id"])
                dws = J[dn].get("warp_events", [])
                if di >= len(dws): d[(n, i)] = False; continue
                dw = dws[di]
                d[(n, i)] = dw["dest_map"] == J[n]["id"] and int(dw["dest_warp_id"]) == i
    return d
rh = recip_hns()
inv = {}
for n in allm:
    for i, k in filt[n].items(): inv[(n, k)] = i
mism, oneway = [], []
for nm, i, dn, j, ok in onew_fr:
    n_h = next(n for n in allm if I.FR_NAME(n) == nm); d_h = next(n for n in allm if I.FR_NAME(n) == dn)
    hi = inv[(n_h, i)]
    hr = rh.get((n_h, hi))
    if hr is None: continue
    if hr != ok and dn != 'GoldenrodCity_DepartmentStoreElevator': mism.append((nm, i, "HnS recip %s vs FR recip %s" % (hr, ok)))
    if not hr: oneway.append({"from": nm, "fr_idx": i, "hns_idx": hi, "to": dn, "to_fr_idx": j,
                               "hns_return_goes_to": J[d_h]["warp_events"][int(J[n_h]["warp_events"][hi]["dest_warp_id"])]["dest_map"]})
errs += ["reciprocity mismatch vs HnS: %s" % str(x) for x in mism]
res = {"maps_checked": len(F), "stats": stats, "errors": errs, "stub_warps": stub_list, "hns_one_way_warps": oneway,
       "elevator_dynamic_warps": [x for x in onew_hns], "dev_hub_warps_dropped": dev,
       "reciprocal_pairs_fr": sum(1 for x in onew_fr if x[4]), "one_way_fr": sum(1 for x in onew_fr if not x[4])}
(OUT / "warp_graph_check.json").write_text(json.dumps(res, indent=1))
print(json.dumps({k: v for k, v in res.items() if k not in ("hns_one_way_warps", "stub_warps", "dev_hub_warps_dropped")}, indent=1)[:2500])
print("stub warps", json.dumps(stub_list, indent=0))
print("hns one-way", len(oneway))
for o in oneway: print(o)
print("dev dropped", dev)
sys.exit(1 if errs else 0)
