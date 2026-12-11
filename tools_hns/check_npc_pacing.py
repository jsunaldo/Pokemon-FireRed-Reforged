#!/usr/bin/env python3
"""Fail if a map added in this hack (not vanilla FRLG / Emerald) uses MOVEMENT_TYPE_WALK_UP_AND_DOWN or
WALK_LEFT_AND_RIGHT. In gen 3 those pace nonstop with no pause; Crystal's WALK_UP_DOWN / WALK_LEFT_RIGHT are
random wanders along one axis, which is MOVEMENT_TYPE_WANDER_UP_AND_DOWN / WANDER_LEFT_AND_RIGHT here.
Vanilla FRLG/Emerald maps keep their original pacers. Intentional pacers go in npc_pacing_ignore.json {"Map": "reason"}."""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
VAN = [ROOT.parent / "pokefirered" / "data" / "maps", ROOT.parent / "pokeemerald" / "data" / "maps"]
ign_p = Path(__file__).with_name("npc_pacing_ignore.json")
IGN = json.loads(ign_p.read_text()) if ign_p.exists() else {}
BAD = {"MOVEMENT_TYPE_WALK_UP_AND_DOWN", "MOVEMENT_TYPE_WALK_LEFT_AND_RIGHT"}
if not all(v.is_dir() for v in VAN):
    sys.exit("check_npc_pacing: vanilla map dirs not found next to the repo (pokefirered/, pokeemerald/)")
bad = []
for mj in sorted((ROOT / "data" / "maps").glob("*/map.json")):
    m = mj.parent.name
    if m in IGN or any((v / m).is_dir() for v in VAN):
        continue
    for o in json.loads(mj.read_text()).get("object_events", []):
        if o.get("movement_type") in BAD:
            bad.append(f"{m} ({o.get('x')},{o.get('y')}) {o.get('graphics_id')} {o['movement_type']}")
for b in bad:
    print("PACER", b)
print(f"check_npc_pacing: {len(bad)} nonstop pacers in non-vanilla maps")
sys.exit(1 if bad else 0)
