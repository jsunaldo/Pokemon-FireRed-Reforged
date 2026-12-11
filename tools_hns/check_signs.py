#!/usr/bin/env python3
"""check_signs.py - flag Johto maps missing signs that Pokemon Crystal has (Python 3.9, read-only).

For every pokecrystal map with BGEVENT_READ events whose label contains "Sign", count the Crystal signs and
compare with the sign bg_events on the matching map of ours (berry-tree and hidden-item events are excluded:
they have no sign type / no script). Crystal map -> our map names come from "name_map" in signs_ignore.json
(identity otherwise). A Crystal sign is not required if it is listed in "ignore_signs" (Pokecenter/Mart art,
Battle Tower, a building or feature we do not have ...) and a whole Crystal map is skipped if it is listed in
"ignore_maps" (Kanto, indoor ...). Every skip carries a reason. Exit 1 on any unexplained missing sign, on a
Crystal map that has signs but no entry anywhere, or on a stale allowlist entry.
"""
import json, os, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
os.chdir(ROOT)
CRY = ROOT.parent / "pokecrystal" / "maps"
ign = json.load(open(ROOT / "tools_hns/signs_ignore.json"))
name_map, ign_maps = ign["name_map"], ign["ignore_maps"]
ign_signs = {}
for e in ign["ignore_signs"]:
    assert e.get("reason"), "ignore entry without reason: %r" % e
    ign_signs.setdefault(e["map"], {})[e["sign"]] = e["reason"]

bad, checked, skipped, used = [], 0, 0, set()
for f in sorted(os.listdir(CRY)):
    if not f.endswith(".asm"):
        continue
    cm = f[:-4]
    txt = open(CRY / f, encoding="utf-8", errors="replace").read()
    signs = [s for s in re.findall(r"bg_event\s+\d+,\s*\d+,\s*BGEVENT_READ,\s*(\w+)", txt) if "Sign" in s]
    if not signs:
        continue
    if cm in ign_maps:
        skipped += 1
        used.add(("map", cm))
        continue
    need = []
    for s in signs:
        if s in ign_signs.get(cm, {}):
            used.add(("sign", cm, s))
        else:
            need.append(s)
    ours, names = 0, []
    missing_map = False
    for om in name_map.get(cm, [cm]):
        p = "data/maps/%s/map.json" % om
        if not os.path.exists(p):
            missing_map = True
            continue
        for e in json.load(open(p)).get("bg_events", []):
            sc = e.get("script") or ""
            if e.get("type") == "sign" and sc and "Berry" not in sc:
                ours += 1
                names.append(sc.split("EventScript_")[-1])
    checked += 1
    if missing_map and not ours:
        bad.append("NO MAP   %s: Crystal has %d sign(s) %s but our map is missing - add it to name_map or ignore_maps" % (cm, len(signs), signs))
    elif ours < len(need):
        bad.append("MISSING  %s: Crystal needs %d sign(s) %s, ours has %d %s" % (cm, len(need), need, ours, names))
for kind, *rest in sorted(used ^ ({("map", m) for m in ign_maps} | {("sign", e["map"], e["sign"]) for e in ign["ignore_signs"]})):
    bad.append("STALE    allowlist entry %s no longer matches a Crystal sign - remove it from signs_ignore.json" % (rest,))
for b in bad:
    print(b)
print("check_signs: %d map(s) checked, %d skipped, %d finding(s)" % (checked, skipped, len(bad)))
if bad:
    print("Do this: add the sign in the matching spot (map.bin cell + map.json bg_event + scripts.inc text), or add it to tools_hns/signs_ignore.json with a reason.")
sys.exit(1 if bad else 0)
