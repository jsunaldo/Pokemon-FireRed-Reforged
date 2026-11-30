#!/usr/bin/env python3
"""v3.0 Johto Safari Zone wild tables (branch v3-johto-safari).  Writes the six area headers into src/data/wild_encounters.json.

Source: REGIONS_PLAN "Johto Safari Zone (Jason 2026-11-29)": the six HnS safari tables (South, Southwest, North, Northwest,
Northeast, Southeast), each with its Day and Night version merged into one (FR has no day/night).  HnS keeps those six tables on its
Emerald-geometry safari; the ported map set is HnS's Johto-themed six-area safari (Top/Low x Left/Mid/Right), so each table is
assigned to the Johto area whose terrain matches it:

  South     (plains, no water)            -> Top_Left   (open meadow / grass forest)
  Southwest (lake)                        -> Top_Right  (wetland lake)
  North     (dry hills, Phanpy/Natu/Xatu) -> Low_Left   (desert plateau)
  Northwest (surf + rock, Rhyhorn)        -> Low_Right  (rocky lake shore)
  Northeast (forest, Aipom/Pineco/Miltank)-> Top_Mid    (deep forest)
  Southeast (ponds, hills, Sudowoodo)     -> Low_Mid    (mountain with two ponds; the hub next to the entrance)

Merge rule (hand-checked, documented per slot): a slot that differs between Day and Night keeps one species at that slot and
moves the other into the nearest slot of equal-or-lower rate; every species of either table stays catchable.
Gen 4 swaps (plan): Happiny->Chansey, Bonsly->Sudowoodo, Munchlax->Snorlax, Mantyke->Mantine, Tangrowth->Tangela.
Starter swaps (plan): South Bulbasaur->Chikorita, Southwest Charmander->Cyndaquil, Northwest Squirtle->Totodile.
Other FR-illegal species: Gliscor (Southeast Night) -> Gligar.
Rock-smash tables (North Geodude, Northeast Shuckle) are dropped: the Johto safari maps have no smashable rocks.
"""
import json
from pathlib import Path

WT = Path(__file__).resolve().parent.parent.parent
P = "SPECIES_"


def land(rate, rows):
    return {"encounter_rate": rate, "mons": [{"min_level": a, "max_level": b, "species": P + s} for s, a, b in rows]}


def water(rate, rows):
    return land(rate, rows)


FISH_SW = [("MAGIKARP", 5, 10), ("GOLDEEN", 5, 10), ("MAGIKARP", 10, 30), ("GOLDEEN", 10, 25), ("GOLDEEN", 10, 30),
           ("GOLDEEN", 25, 30), ("GOLDEEN", 30, 35), ("SEAKING", 30, 35), ("SEAKING", 35, 40), ("SEAKING", 25, 30)]

TABLES = {
    "JohtoSafari_Top_Left": {          # South (plains)
        "map": "MAP_JOHTO_SAFARI_TOP_LEFT",
        "land_mons": land(25, [("TAUROS", 25, 27), ("GIRAFARIG", 25, 27), ("GLOOM", 25, 27), ("NATU", 25, 25), ("DODUO", 25, 25),
                               ("BELLOSSOM", 27, 27), ("TOGEPI", 27, 27), ("CLEFFA", 27, 27), ("PIKACHU", 25, 25),
                               ("WOBBUFFET", 27, 27), ("PIKACHU", 27, 27), ("CHIKORITA", 29, 29)]),
    },
    "JohtoSafari_Top_Right": {         # Southwest (lake)
        "map": "MAP_JOHTO_SAFARI_TOP_RIGHT",
        "land_mons": land(25, [("TAUROS", 25, 25), ("GIRAFARIG", 25, 25), ("TAUROS", 27, 27), ("GIRAFARIG", 27, 27), ("NATU", 25, 25),
                               ("DODUO", 27, 27), ("TOGEPI", 25, 25), ("CLEFFA", 25, 25), ("PIKACHU", 25, 27), ("WOBBUFFET", 27, 27),
                               ("TOGETIC", 27, 27), ("CYNDAQUIL", 29, 29)]),
        "water_mons": water(9, [("PSYDUCK", 20, 30), ("PSYDUCK", 20, 30), ("PSYDUCK", 30, 35), ("PSYDUCK", 30, 35), ("PSYDUCK", 30, 35)]),
        "fishing_mons": water(35, FISH_SW),
    },
    "JohtoSafari_Low_Left": {          # North (dry hills)
        "map": "MAP_JOHTO_SAFARI_LOW_LEFT",
        "land_mons": land(25, [("PHANPY", 27, 27), ("ODDISH", 27, 27), ("PHANPY", 29, 29), ("ODDISH", 29, 29), ("NATU", 27, 27),
                               ("GLOOM", 29, 29), ("KANGASKHAN", 31, 31), ("NATU", 29, 29), ("SCYTHER", 29, 29), ("HERACROSS", 27, 27),
                               ("XATU", 31, 31), ("HERACROSS", 29, 29)]),
    },
    "JohtoSafari_Low_Right": {         # Northwest (surf + rock)
        "map": "MAP_JOHTO_SAFARI_LOW_RIGHT",
        "land_mons": land(25, [("RHYHORN", 27, 27), ("ODDISH", 27, 27), ("RHYHORN", 29, 29), ("ODDISH", 29, 29), ("DODUO", 27, 27),
                               ("CHANSEY", 29, 29), ("CHANSEY", 31, 31), ("CHANSEY", 29, 29), ("DODRIO", 29, 29), ("PINSIR", 27, 29),
                               ("DODRIO", 31, 31), ("BLISSEY", 29, 29)]),
        "water_mons": water(9, [("PSYDUCK", 20, 30), ("PSYDUCK", 20, 30), ("TOTODILE", 30, 35), ("GOLDUCK", 30, 35), ("GOLDUCK", 25, 40)]),
        "fishing_mons": water(35, [("MAGIKARP", 5, 10), ("GOLDEEN", 5, 10), ("MAGIKARP", 10, 30), ("GOLDEEN", 10, 25), ("GOLDEEN", 10, 30),
                                   ("GOLDEEN", 25, 30), ("GOLDEEN", 30, 35), ("SEAKING", 30, 35), ("TOTODILE", 35, 40), ("SEAKING", 25, 30)]),
    },
    "JohtoSafari_Top_Mid": {           # Northeast (forest)
        "map": "MAP_JOHTO_SAFARI_TOP_MID",
        "land_mons": land(25, [("AIPOM", 33, 33), ("SUNKERN", 34, 34), ("AIPOM", 35, 35), ("FARFETCHD", 36, 36), ("LEDYBA", 34, 34),
                               ("PINECO", 33, 33), ("HOOTHOOT", 35, 35), ("TEDDIURSA", 34, 34), ("SNORLAX", 36, 36), ("MILTANK", 37, 37),
                               ("SNORLAX", 39, 39), ("MILTANK", 40, 40)]),
    },
    "JohtoSafari_Low_Mid": {           # Southeast (ponds + hills)
        "map": "MAP_JOHTO_SAFARI_LOW_MID",
        "land_mons": land(25, [("SUNKERN", 33, 33), ("MAREEP", 34, 34), ("MURKROW", 33, 35), ("MAREEP", 36, 36), ("AIPOM", 34, 34),
                               ("SUDOWOODO", 33, 35), ("STANTLER", 34, 36), ("PORYGON", 34, 39), ("GLIGAR", 37, 37), ("TANGELA", 37, 37),
                               ("STANTLER", 39, 39), ("TANGELA", 40, 40)]),
        "water_mons": water(9, [("WOOPER", 25, 30), ("MANTINE", 25, 30), ("POLITOED", 25, 30), ("MANTINE", 30, 35), ("QUAGSIRE", 35, 40)]),
        "fishing_mons": water(35, [("MAGIKARP", 25, 30), ("GOLDEEN", 25, 30), ("MAGIKARP", 25, 30), ("GOLDEEN", 25, 30), ("REMORAID", 30, 35),
                                   ("GOLDEEN", 25, 30), ("REMORAID", 25, 30), ("REMORAID", 30, 35), ("REMORAID", 30, 35), ("OCTILLERY", 35, 40)]),
    },
}


def main():
    import re
    species = set(re.findall(r"#define (SPECIES_\w+) ", (WT / "include/constants/species.h").read_text()))
    wp = WT / "src/data/wild_encounters.json"
    W = json.loads(wp.read_text())
    ents = W["wild_encounter_groups"][0]["encounters"]
    mine = {t["map"] for t in TABLES.values()}
    ents[:] = [e for e in ents if e["map"] not in mine]
    for name, t in TABLES.items():
        e = {"map": t["map"], "base_label": "gHns" + name}
        for k in ("land_mons", "water_mons", "fishing_mons"):
            if k in t:
                e[k] = t[k]
                for m in t[k]["mons"]:
                    assert m["species"] in species, m["species"]
        n = {"land_mons": 12, "water_mons": 5, "fishing_mons": 10}
        for k, c in n.items():
            if k in e:
                assert len(e[k]["mons"]) == c, (name, k)
        ents.append(e)
    wp.write_text(json.dumps(W, indent=2) + "\n")
    print("wrote", len(TABLES), "tables")


if __name__ == "__main__":
    main()
