#!/usr/bin/env python3
"""v3 Hoenn heal locations: enum + the three tables in src/data/heal_locations.h (idempotent), nurse local ids and
setrespawn in each Hoenn Pokemon Center (maps; re-run after the map reset in build_all.sh)."""
import os, re, json, collections
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# key, center map (1F), town map const, landing x, y (the same spots as sHoennFlyDestinations), nurse local id
CENTERS = [
    ("OLDALE", "OldaleTown_PokemonCenter_1F", "MAP_OLDALE_TOWN", 6, 17),
    ("PETALBURG", "PetalburgCity_PokemonCenter_1F", "MAP_PETALBURG_CITY", 20, 17),
    ("RUSTBORO", "RustboroCity_PokemonCenter_1F", "MAP_RUSTBORO_CITY", 16, 39),
    ("DEWFORD", "DewfordTown_PokemonCenter_1F", "MAP_DEWFORD_TOWN", 2, 11),
    ("SLATEPORT", "SlateportCity_PokemonCenter_1F", "MAP_SLATEPORT_CITY", 19, 20),
    ("MAUVILLE", "MauvilleCity_PokemonCenter_1F", "MAP_MAUVILLE_CITY", 22, 6),
    ("VERDANTURF", "VerdanturfTown_PokemonCenter_1F", "MAP_VERDANTURF_TOWN", 16, 4),
    ("FALLARBOR", "FallarborTown_PokemonCenter_1F", "MAP_FALLARBOR_TOWN", 14, 8),
    ("LAVARIDGE", "LavaridgeTown_PokemonCenter_1F", "MAP_LAVARIDGE_TOWN", 9, 7),
    ("FORTREE", "FortreeCity_PokemonCenter_1F", "MAP_FORTREE_CITY", 5, 7),
    ("LILYCOVE", "LilycoveCity_PokemonCenter_1F", "MAP_LILYCOVE_CITY", 24, 15),
    ("MOSSDEEP", "MossdeepCity_PokemonCenter_1F", "MAP_MOSSDEEP_CITY", 28, 17),
    ("SOOTOPOLIS", "SootopolisCity_PokemonCenter_1F", "MAP_SOOTOPOLIS_CITY", 43, 32),
    ("PACIFIDLOG", "PacifidlogTown_PokemonCenter_1F", "MAP_PACIFIDLOG_TOWN", 8, 16),
    ("EVER_GRANDE", "EverGrandeCity_PokemonCenter_1F", "MAP_EVER_GRANDE_CITY", 27, 49),
    ("EVER_GRANDE_LEAGUE", "EverGrandeCity_PokemonLeague_1F", "MAP_EVER_GRANDE_CITY_POKEMON_LEAGUE_1F", 9, 9),
]

def edit(path, fn):
    p = ROOT + "/" + path
    s = open(p).read()
    n = fn(s)
    if n != s:
        open(p, "w").write(n)

def mapmacro(m):
    return "MAP_" + re.sub(r"(?<![_0-9])(?<!^)([A-Z])", r"_\1", m).upper()

def enum_edit(s):
    if "HEAL_LOCATION_HOENN_OLDALE" in s:
        return s
    add = "".join("    HEAL_LOCATION_HOENN_%s,\n" % k for k, *_ in CENTERS)
    return s.replace("    NUM_HEAL_LOCATIONS", add + "    NUM_HEAL_LOCATIONS", 1)

def table_edit(s):
    if "HEAL_LOCATION_HOENN_OLDALE" in s:
        return s
    def add_to(arrname, lines, s):
        a = s.index(arrname)
        end = s.index("\n};", a)
        return s[:end] + "\n" + lines.rstrip("\n") + s[end:]
    loc = "".join("    [HEAL_LOCATION_HOENN_%s - 1] = {\n        .mapGroup = MAP_GROUP(%s),\n        .mapNum = MAP_NUM(%s),\n        .x = %d,\n        .y = %d,\n    },\n" % (k, t, t, x, y) for k, c, t, x, y in CENTERS)
    s = add_to("sHealLocations[", loc, s)
    cen = "".join("    [HEAL_LOCATION_HOENN_%s - 1] = { MAP_GROUP(%s), MAP_NUM(%s)},\n" % (k, mapmacro(c).replace("_1F", "_1F"), mapmacro(c)) for k, c, t, x, y in CENTERS)
    s = add_to("sWhiteoutRespawnHealCenterMapIdxs[", cen, s)
    npc = "".join("    [HEAL_LOCATION_HOENN_%s - 1] = LOCALID_HOENN_%s_NURSE,\n" % (k, k) for k, *_ in CENTERS)
    s = add_to("sWhiteoutRespawnHealerNpcIds[", npc, s)
    return s

edit("include/constants/heal_locations.h", enum_edit)
edit("src/data/heal_locations.h", table_edit)

for k, c, t, x, y in CENTERS:
    mp = ROOT + "/data/maps/%s/map.json" % c
    d = json.load(open(mp), object_pairs_hook=collections.OrderedDict)
    found = False
    for i, o in enumerate(d["object_events"]):
        if o["graphics_id"] == "OBJ_EVENT_GFX_NURSE" and ("Nurse" in o["script"]):
            d["object_events"][i] = collections.OrderedDict(sorted(dict(o, local_id="LOCALID_HOENN_%s_NURSE" % k).items(), key=lambda kv: kv[0] != "local_id"))
            found = True
            break
    assert found, c
    with open(mp, "w") as f:
        json.dump(d, f, indent=2); f.write("\n")
    sp = ROOT + "/data/maps/%s/scripts.inc" % c
    s = open(sp).read()
    if "setrespawn" not in s:
        if "MAP_SCRIPT_ON_TRANSITION" in s:
            raise SystemExit("transition already present in " + c)
        s = s.replace("%s_MapScripts::\n\t.byte 0\n" % c, "%s_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, %s_OnTransition\n\t.byte 0\n\n%s_OnTransition:\n\tsetrespawn HEAL_LOCATION_HOENN_%s\n\tend\n" % (c, c, c, k), 1)
        assert "setrespawn" in s, c
        open(sp, "w").write(s)
print("heal locations", len(CENTERS))
