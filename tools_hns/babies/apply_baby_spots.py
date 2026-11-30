#!/usr/bin/env python3
"""Apply baby + coverage rare-slot spots to src/data/wild_encounters.json (Johto gHns* tables).
Each edit replaces a 1% land slot (index 10/11) whose species also fills another slot of the
same table, so no species loses its only home. Idempotent. Run from repo root."""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent.parent / "src/data/wild_encounters.json"
# (map, slot, species, min, max, why)
EDITS = [
    ("MAP_MT_MORTAR_1F_NORTH", 11, "TYROGUE", 20, 20, "baby, approved"),
    ("MAP_MT_MORTAR_1F_SOUTH", 11, "TYROGUE", 20, 20, "baby, approved"),
    ("MAP_BURNED_TOWER_B1F", 11, "MAGBY", 16, 16, "baby, approved"),
    ("MAP_ICE_PATH_B1F", 11, "SMOOCHUM", 30, 30, "baby, approved"),
    ("MAP_ROUTE43", 11, "ELEKID", 23, 23, "baby, approved"),
    ("MAP_ROUTE46", 11, "IGGLYBUFF", 3, 3, "baby, approved"),
    ("MAP_MT_SILVER_2F", 11, "CLEFFA", 62, 62, "baby, approved"),
    # Pichu: Route 31 already has it (CL spot), nothing to do.
    # Extra coverage (proposals beyond the approved baby list; CL locations):
    ("MAP_RUINS_OF_ALPH_OUTSIDE", 11, "TOGEPI", 5, 5, "baby, PROPOSAL (CL: gift egg only)"),
    ("MAP_ROUTE27", 11, "TOTODILE", 5, 5, "CL Route 27 night slot"),
    ("MAP_ROUTE45", 11, "MURKROW", 35, 35, "CL Route 45"),
    ("MAP_DARK_CAVE_NORTH_SIDE", 11, "WOBBUFFET", 30, 35, "CL Dark Cave (Blackthorn side)"),
    ("MAP_ICE_PATH_1F", 11, "DELIBIRD", 21, 23, "CL Ice Path"),
]
d = json.loads(P.read_text())
enc = d["wild_encounter_groups"][0]["encounters"]
for mp, slot, sp, lo, hi, why in EDITS:
    hits = [e for e in enc if e["map"] == mp and e["base_label"].startswith("gHns")]
    assert len(hits) == 1, mp
    mons = hits[0]["land_mons"]["mons"]
    want = "SPECIES_" + sp
    if mons[slot]["species"] == want:
        continue
    old = mons[slot]["species"]
    assert sum(1 for m in mons if m["species"] == old) > 1, (mp, old)
    mons[slot] = {"min_level": lo, "max_level": hi, "species": want}
    print(mp, slot, old, "->", sp, why)
P.write_text(json.dumps(d, indent=2) + "\n")
