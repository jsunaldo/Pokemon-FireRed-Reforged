#!/usr/bin/env python3
"""v3 Sevii wild revamp: restore FRLG's own Sevii species (drop v2 Gen 2-3 filler), keep levels at the
hack's existing Sevii band, add hard-to-get Gen 1 species in rare slots.

Vanilla source: git show 393a3898e^:src/data/wild_encounters.json (pret). Run from repo root:
  python3 tools_hns/sevii/apply_sevii.py <vanilla.json>
Idempotent: always rebuilds the listed maps from vanilla + floors + additions. Python 3.9.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
FILE = ROOT / "src/data/wild_encounters.json"

# Maps whose v2 tables were filler. Value: True = apply hack level floors; "vanilla" = exact vanilla.
RESTORE = {
    "FOUR_ISLAND_ICEFALL_CAVE_ENTRANCE": True, "FOUR_ISLAND_ICEFALL_CAVE_1F": True,
    "FOUR_ISLAND_ICEFALL_CAVE_B1F": True, "FOUR_ISLAND_ICEFALL_CAVE_BACK": True,
    "SIX_ISLAND_PATTERN_BUSH": True, "FIVE_ISLAND_LOST_CAVE_ROOM1": True, "FIVE_ISLAND_LOST_CAVE_ROOM7": True,
    "FIVE_ISLAND_RESORT_GORGEOUS": True, "FIVE_ISLAND_WATER_LABYRINTH": True, "FIVE_ISLAND_MEADOW": True,
    "FIVE_ISLAND_MEMORIAL_PILLAR": True, "SIX_ISLAND_OUTCAST_ISLAND": True, "SIX_ISLAND_GREEN_PATH": True,
    "SIX_ISLAND_WATER_PATH": True, "SIX_ISLAND_RUIN_VALLEY": True, "SEVEN_ISLAND_TRAINER_TOWER": True,
    "SEVEN_ISLAND_SEVAULT_CANYON_ENTRANCE": True, "SEVEN_ISLAND_SEVAULT_CANYON": True,
    "SEVEN_ISLAND_TANOBY_RUINS": True, "FOUR_ISLAND": True, "FIVE_ISLAND": True,
    # Altering Cave variants 1-3: sibling variants 4-9 are untouched vanilla (low levels), so match them.
    "SIX_ISLAND_ALTERING_CAVE": "vanilla",
}

# Additions: (map, field, slot index, species, min, max)
ADD = [
    ("FOUR_ISLAND_ICEFALL_CAVE_BACK", "water_mons", 2, "TENTACRUEL", 40, 45),
    ("FOUR_ISLAND_ICEFALL_CAVE_BACK", "water_mons", 3, "LAPRAS", 40, 45),
    ("FOUR_ISLAND_ICEFALL_CAVE_BACK", "water_mons", 4, "LAPRAS", 42, 47),
    ("FOUR_ISLAND_ICEFALL_CAVE_ENTRANCE", "water_mons", 4, "LAPRAS", 40, 45),
    ("SEVEN_ISLAND_SEVAULT_CANYON", "rock_smash_mons", 2, "KABUTO", 40, 45),
    ("SEVEN_ISLAND_SEVAULT_CANYON", "rock_smash_mons", 3, "OMANYTE", 40, 45),
    ("SEVEN_ISLAND_SEVAULT_CANYON", "land_mons", 11, "AERODACTYL", 45, 45),
    ("SEVEN_ISLAND_TANOBY_RUINS", "fishing_mons", 8, "OMANYTE", 40, 45),
    ("SEVEN_ISLAND_TANOBY_RUINS", "fishing_mons", 9, "KABUTO", 40, 45),
    ("THREE_ISLAND_BERRY_FOREST", "land_mons", 11, "SNORLAX", 40, 40),
    ("FIVE_ISLAND_MEADOW", "land_mons", 8, "CHANSEY", 44, 46),
    ("FIVE_ISLAND_MEADOW", "land_mons", 9, "TAUROS", 44, 46),
    ("FIVE_ISLAND_MEADOW", "land_mons", 10, "KANGASKHAN", 45, 47),
    ("FIVE_ISLAND_MEADOW", "land_mons", 11, "PORYGON", 40, 45),
    ("SIX_ISLAND_WATER_PATH", "land_mons", 8, "KANGASKHAN", 44, 46),
    ("SIX_ISLAND_WATER_PATH", "land_mons", 9, "TAUROS", 44, 46),
    ("SIX_ISLAND_WATER_PATH", "land_mons", 10, "CHANSEY", 45, 47),
    ("TWO_ISLAND_CAPE_BRINK", "land_mons", 10, "ELECTABUZZ", 38, 38),
]
FIELDS = ("land_mons", "water_mons", "rock_smash_mons", "fishing_mons")


def key(e):
    return (e["map"].replace("MAP_", ""), e["base_label"])


def main():
    van = json.loads(Path(sys.argv[1]).read_text())["wild_encounter_groups"][0]["encounters"]
    vm = {e["base_label"]: e for e in van}
    d = json.loads(FILE.read_text())
    encs = d["wild_encounter_groups"][0]["encounters"]
    for e in encs:
        m, lab = key(e)
        v = vm.get(lab)
        if m in RESTORE and v is not None:
            mode = RESTORE[m]
            if m == "SIX_ISLAND_ALTERING_CAVE" and not any(s in lab for s in ("AlteringCave_FireRed", "AlteringCave_2_", "AlteringCave_3_", "AlteringCave_LeafGreen")):
                continue
            for f in FIELDS:
                if f not in e:
                    continue
                cur, vv = e[f]["mons"], v[f]["mons"]
                new = []
                for i, vmn in enumerate(vv):
                    mn, mx = vmn["min_level"], vmn["max_level"]
                    if mode is True:
                        mn, mx = max(mn, cur[i]["min_level"]), max(mx, cur[i]["max_level"])
                    new.append({"min_level": mn, "max_level": mx, "species": vmn["species"]})
                e[f]["mons"] = new
        for (am, f, i, sp, mn, mx) in ADD:
            if am == m and f in e:
                e[f]["mons"][i] = {"min_level": mn, "max_level": mx, "species": "SPECIES_" + sp}
    FILE.write_text(json.dumps(d, indent=2) + "\n")


if __name__ == "__main__":
    main()
