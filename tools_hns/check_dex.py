#!/usr/bin/env python3
"""Gate: all 386 species can be obtained in a normal (not randomized, no events-only) game.

Sources counted (from the source tree, no ROM needed):
  wild      src/data/wild_encounters.json (first FireRed table per map, the one the game uses)
  script    givemon / giveegg / setwildbattle / seteventmon with a SPECIES_, or with a VAR_
            that the same script file sets to a SPECIES_ (displays and cries do not count)
  C code    the Odd Egg pool
  trade     in-game trades used by a script, once the requested species is obtainable
  evolution src/data/pokemon/evolution.h
  breeding  a breedable evolved form gives its earlier stages

It also fails when an in-game trade or the Sealed Chamber puzzle needs a species that
cannot be obtained.

  check_dex.py [ROOT]     exit 0 when clean.  ROOT defaults to this repo.
"""
import glob, json, os, re, sys

ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else \
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def strip_c_comments(t):
    return re.sub(r"/\*.*?\*/", "", re.sub(r"//[^\n]*", "", t), flags=re.S)


def firered_only(t):
    """Drop LeafGreen branches of #if FIRERED / LEAFGREEN blocks."""
    out, stack = [], []
    for line in t.split("\n"):
        s = line.strip()
        m = re.match(r"#\s*(ifdef|ifndef|if|elif|else|endif)\b(.*)", s)
        if m:
            d, cond = m.group(1), m.group(2)
            if d in ("if", "ifdef", "ifndef"):
                if "FIRERED" in cond or "LEAFGREEN" in cond:
                    val = ("FIRERED" in cond) != (d == "ifndef" or "!" in cond)
                    stack.append([val, val])
                else:
                    stack.append([True, False])
            elif d == "elif":
                val = not stack[-1][1] and "FIRERED" in cond
                stack[-1] = [val, stack[-1][1] or val]
            elif d == "else":
                stack[-1][0] = not stack[-1][1]
            else:
                stack.pop()
            continue
        if all(x[0] for x in stack):
            out.append(line)
    return "\n".join(out)


def species_list():
    """The 386 species names (ids 1-251 and 277-411)."""
    out = []
    for name, num in re.findall(r"^#define\s+(SPECIES_\w+)\s+(\d+)\b", read("include/constants/species.h"), re.M):
        n = int(num)
        if 1 <= n <= 251 or 277 <= n <= 411:
            out.append(name)
    return out


def wild_sources():
    enc = json.loads(read("src/data/wild_encounters.json"))["wild_encounter_groups"][0]["encounters"]
    seen, out = set(), set()
    for e in enc:
        if "LeafGreen" in e["base_label"] or e["map"] in seen:
            continue
        seen.add(e["map"])
        for v in e.values():
            if isinstance(v, dict) and "mons" in v:
                out.update(x["species"] for x in v["mons"])
    return out


def script_texts():
    for f in sorted(glob.glob(os.path.join(ROOT, "data", "**", "*.inc"), recursive=True)):
        with open(f, encoding="utf-8") as fh:
            yield re.sub(r"@[^\n]*", "", fh.read())


def script_sources():
    out = set()
    for t in script_texts():
        for arg in re.findall(r"^\s*(?:givemon|giveegg|setwildbattle|seteventmon)\s+(\w+)", t, re.M):
            if arg.startswith("SPECIES_"):
                out.add(arg)
            else:
                out.update(re.findall(r"^\s*setvar\s+%s\s*,\s*(SPECIES_\w+)" % re.escape(arg), t, re.M))
    return out


def code_sources():
    t = strip_c_comments(read("src/script_pokemon_util.c"))
    m = re.search(r"sOddEggPool\[\]\s*=\s*\{(.*?)\}", t, re.S)
    return set(re.findall(r"SPECIES_\w+", m.group(1))) if m else set()


def trades():
    """[(name, given, requested)] for the in-game trades a script actually offers."""
    used = set()
    for t in script_texts():
        used.update(re.findall(r"\bINGAME_TRADE_\w+", t))
    table = firered_only(strip_c_comments(read("src/data/ingame_trades.h")))
    out = []
    for m in re.finditer(r"\[(INGAME_TRADE_\w+)\]\s*=\s*\{(.*?)\.requestedSpecies\s*=\s*(SPECIES_\w+)", table, re.S):
        given = re.search(r"\.species\s*=\s*(SPECIES_\w+)", m.group(2)).group(1)
        if m.group(1) in used:
            out.append((m.group(1), given, m.group(3)))
    return out


def evolutions():
    t = strip_c_comments(read("src/data/pokemon/evolution.h"))
    out = {}
    parts = re.split(r"\[(SPECIES_\w+)\]\s*=", t)
    for sp, body in zip(parts[1::2], parts[2::2]):
        out[sp] = re.findall(r"\{\s*EVO_\w+\s*,[^,{}]+,\s*(SPECIES_\w+)\s*\}", body)
    return out


def unbreedable():
    t = strip_c_comments(read("src/data/pokemon/species_info.h"))
    out = set()
    parts = re.split(r"\[(SPECIES_\w+)\]\s*=", t)
    for sp, body in zip(parts[1::2], parts[2::2]):
        if "EGG_GROUP_UNDISCOVERED" in body:
            out.add(sp)
    return out


# In-game lines that say where a species lives: (species, maps, who says it). Every map must still have it in the wild.
HINTS = [
    ("SPECIES_EEVEE", ["MAP_ROUTE21_NORTH", "MAP_ROUTE23"], "Bill in Goldenrod"),
    ("SPECIES_FEEBAS", ["MAP_SAFARI_ZONE_NORTHWEST"], "the man in Safari Zone Northwest"),
    ("SPECIES_SPOINK", ["MAP_ROUTE116"], "Rustboro school"),
    ("SPECIES_SEEDOT", ["MAP_ROUTE103"], "Rustboro school"),
    ("SPECIES_SHELLDER", ["MAP_OLIVINE_CITY_PORT_OUTSIDE"], "the Olivine port fisher"),
    ("SPECIES_WAILMER", ["MAP_MOSSDEEP_CITY"], "Mossdeep City"),
    ("SPECIES_LAPRAS", ["MAP_FOUR_ISLAND_ICEFALL_CAVE_BACK"], "the Fame Checker on Lorelei"),
]


def hint_errors():
    where = {}
    for g in json.loads(read("src/data/wild_encounters.json"))["wild_encounter_groups"]:
        for e in g["encounters"]:
            for v in e.values():
                if isinstance(v, dict) and "mons" in v:
                    for m in v["mons"]:
                        where.setdefault(m["species"], set()).add(e.get("map"))
    return ["%s says %s is on %s, but it is not in that wild table" % (who, sp, m)
            for sp, maps, who in HINTS for m in maps if m not in where.get(sp, set())]


def main():
    everything = species_list()
    evo, no_eggs, offers = evolutions(), unbreedable(), trades()
    have = wild_sources() | script_sources() | code_sources()
    while True:
        n = len(have)
        for name, given, wanted in offers:
            if wanted in have:
                have.add(given)
        for sp, targets in evo.items():
            for t in targets:
                if sp in have:
                    have.add(t)
                if t in have and t not in no_eggs:
                    have.add(sp)
        if len(have) == n:
            break

    errors = hint_errors()
    if len(everything) != 386:
        errors.append("expected 386 species in species.h, found %d" % len(everything))
    for sp in everything:
        if sp not in have:
            errors.append("no way to obtain %s" % sp)
    for name, given, wanted in offers:
        if wanted not in have:
            errors.append("%s asks for %s, which cannot be obtained" % (name, wanted))
    puzzle = set(re.findall(r"SPECIES_(?!NONE|EGG|OR_EGG)\w+", strip_c_comments(read("src/hoenn_legends.c"))))
    for sp in sorted(puzzle - have):
        errors.append("the Sealed Chamber puzzle needs %s, which cannot be obtained" % sp)

    for e in errors:
        print("FAIL", e)
    print("check_dex: %d of %d species obtainable, %d trades, %d error(s)"
          % (len([s for s in everything if s in have]), len(everything), len(offers), len(errors)))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
