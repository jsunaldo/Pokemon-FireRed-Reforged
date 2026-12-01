#!/usr/bin/env python3
"""hoenn_wild.py - v3 Hoenn Safari wild tables (Gen 3 only) + the rare coverage slots elsewhere in Hoenn. Python 3.9.

Rule (REGIONS_PLAN): every Gen 3 species must be catchable WILD in Hoenn (a pre-evolution counts). The Hoenn Safari holds ONLY Gen 3
species (the EL port had Gen 1-2 mons there). Gap fills (no other wild home existed):
  starters   Treecko  Safari South (land 5%)      Torchic Safari North (land 5%)      Mudkip Safari Northwest (surf 5% / 4%)
  Feebas     Safari Northwest super rod (15% + 1%)  (Milotic comes from it)
  Lileep     Safari North rock smash (5%)         Anorith Safari Northeast rock smash (5%)
  Azurill    Route 104 land, rare 1% slot (Marill ponds; approved)
  Relicanth  Route 134 fishing slot 8 (4%), the deep sea
  Castform   Route 119 land, rare 1% slot (Weather Institute route)
Usage: python3 tools_hns/hoenn_side/hoenn_wild.py   (rewrites src/data/wild_encounters.json in place, idempotent)
"""
import json, os, sys

FR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = os.path.join(FR, "src/data/wild_encounters.json")

# slot = (SPECIES, min, max); land has 12 slots, water 5, rock smash 5, fishing 10 (old 0-1, good 2-4, super 5-9)
L = lambda *a: [(s, l, l) for s, l in a]
SAFARI = {
    "MAP_SAFARI_ZONE_SOUTH": {   # meadow, the start area
        "land_mons": L(("ZIGZAGOON", 25), ("SEEDOT", 25), ("LINOONE", 27), ("SHROOMISH", 26), ("ROSELIA", 27), ("GULPIN", 26),
                       ("TREECKO", 27), ("PLUSLE", 26), ("MINUN", 26), ("VOLBEAT", 27), ("ILLUMISE", 27), ("KECLEON", 28)),
    },
    "MAP_SAFARI_ZONE_SOUTHWEST": {   # marsh and pond beside the rest house
        "land_mons": L(("SURSKIT", 25), ("LOTAD", 25), ("SKITTY", 26), ("SURSKIT", 27), ("LOTAD", 27), ("SKITTY", 27),
                       ("WINGULL", 26), ("TAILLOW", 26), ("SPOINK", 27), ("SHUPPET", 27), ("CHIMECHO", 28), ("DUSKULL", 28)),
        "water_mons": [("LOTAD", 20, 30), ("LOTAD", 20, 30), ("LOMBRE", 30, 35), ("LOMBRE", 30, 35), ("LOMBRE", 30, 35)],
        "fishing_mons": [("BARBOACH", 5, 10), ("BARBOACH", 5, 10), ("BARBOACH", 10, 30), ("CORPHISH", 10, 25), ("BARBOACH", 10, 30),
                         ("CORPHISH", 25, 30), ("CORPHISH", 30, 35), ("WHISCASH", 30, 35), ("WHISCASH", 35, 40), ("WHISCASH", 25, 30)],
    },
    "MAP_SAFARI_ZONE_NORTHWEST": {   # forest and lake
        "land_mons": L(("SEEDOT", 27), ("SHROOMISH", 27), ("TAILLOW", 28), ("ROSELIA", 29), ("SHROOMISH", 29), ("SEEDOT", 29),
                       ("NINCADA", 29), ("TROPIUS", 30), ("SLAKOTH", 29), ("KECLEON", 30), ("TROPIUS", 31), ("ABSOL", 31)),
        "water_mons": [("LOTAD", 20, 30), ("LOTAD", 20, 30), ("MUDKIP", 25, 30), ("MUDKIP", 25, 30), ("LOMBRE", 35, 40)],
        "fishing_mons": [("BARBOACH", 5, 10), ("BARBOACH", 5, 10), ("BARBOACH", 10, 30), ("CORPHISH", 10, 25), ("BARBOACH", 10, 30),
                         ("CORPHISH", 25, 30), ("WHISCASH", 30, 35), ("FEEBAS", 25, 30), ("WHISCASH", 35, 40), ("FEEBAS", 30, 35)],
    },
    "MAP_HOENN_SAFARI_ZONE_NORTH": {   # rocky highland
        "land_mons": L(("MEDITITE", 27), ("NUMEL", 27), ("SPINDA", 27), ("MEDITITE", 28), ("NUMEL", 28), ("SWABLU", 28),
                       ("TORCHIC", 29), ("ZANGOOSE", 29), ("SOLROCK", 30), ("LUNATONE", 30), ("BAGON", 30), ("SHELGON", 32)),
        "rock_smash_mons": [("NOSEPASS", 20, 25), ("ARON", 20, 25), ("LILEEP", 25, 30), ("LILEEP", 25, 30), ("NOSEPASS", 30, 35)],
    },
    "MAP_SAFARI_ZONE_NORTHEAST": {   # windswept hills
        "land_mons": L(("SLAKOTH", 34), ("SPINDA", 34), ("SLAKOTH", 36), ("SPINDA", 36), ("TAILLOW", 33), ("SWABLU", 33),
                       ("SEVIPER", 36), ("KECLEON", 36), ("TROPIUS", 37), ("VIGOROTH", 38), ("SPINDA", 40), ("TROPIUS", 40)),
        "rock_smash_mons": [("ARON", 25, 30), ("NOSEPASS", 25, 30), ("ANORITH", 25, 30), ("ANORITH", 25, 30), ("ARON", 30, 35)],
    },
    "MAP_SAFARI_ZONE_SOUTHEAST": {   # dark woods and pond
        "land_mons": L(("SURSKIT", 33), ("SEEDOT", 33), ("NUZLEAF", 35), ("SHROOMISH", 34), ("LOMBRE", 35), ("ELECTRIKE", 34),
                       ("MANECTRIC", 36), ("ROSELIA", 35), ("VOLBEAT", 36), ("ILLUMISE", 36), ("MANECTRIC", 38), ("ROSELIA", 38)),
        "water_mons": [("LOMBRE", 25, 30), ("LOMBRE", 25, 30), ("SPHEAL", 25, 30), ("SPHEAL", 30, 35), ("SEALEO", 35, 40)],
        "fishing_mons": [("BARBOACH", 25, 30), ("BARBOACH", 25, 30), ("CORPHISH", 25, 30), ("BARBOACH", 25, 30), ("BARBOACH", 25, 30),
                         ("CORPHISH", 25, 30), ("CORPHISH", 30, 35), ("WHISCASH", 30, 35), ("WHISCASH", 30, 35), ("WHISCASH", 35, 40)],
    },
}
# (map, field, slot index) -> (species, min, max)
EXTRA = {
    ("MAP_ROUTE104", "land_mons", 11): ("AZURILL", 5, 5),
    ("MAP_ROUTE134", "fishing_mons", 8): ("RELICANTH", 30, 35),
    ("MAP_ROUTE119", "land_mons", 10): ("CASTFORM", 25, 25),
}


def main():
    s = open(P).read()
    d = json.loads(s)
    done = set()
    for g in d["wild_encounter_groups"]:
        for e in g["encounters"]:
            m = e["map"]
            if m in SAFARI:
                for field, slots in SAFARI[m].items():
                    mons = e[field]["mons"]
                    assert len(mons) == len(slots), (m, field)
                    for i, (sp, lo, hi) in enumerate(slots):
                        mons[i] = {"min_level": lo, "max_level": hi, "species": "SPECIES_" + sp}
                    done.add((m, field))
            for (xm, field, i), (sp, lo, hi) in EXTRA.items():
                if m == xm:
                    e[field]["mons"][i] = {"min_level": lo, "max_level": hi, "species": "SPECIES_" + sp}
                    done.add((xm, field, i))
    want = {(m, f) for m, v in SAFARI.items() for f in v} | set(EXTRA)
    missing = want - done
    if missing:
        sys.exit("not applied: %s" % sorted(missing))
    open(P, "w").write(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
    print("ok")


main()
