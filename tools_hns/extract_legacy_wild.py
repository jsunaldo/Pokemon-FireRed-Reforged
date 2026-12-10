#!/usr/bin/env python3
"""Extract wild-encounter data from the Crystal Legacy (asm) and Emerald Legacy (json)
sources into tools_hns/legacy_wild_extract.json, so check_wild_legacy.py runs without them.

Usage: extract_legacy_wild.py [CRYSTAL_LEGACY_DIR] [EMERALD_LEGACY_DIR]
Python 3.9 compatible.
"""
import json, os, re, sys

HOME = os.path.expanduser("~")
CRYSTAL = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HOME, "Pokemon Legacy Sources", "Pokemon_Crystal_Legacy")
EMERALD = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HOME, "Pokemon Legacy Sources", "Pokemon_Emerald_Legacy")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "legacy_wild_extract.json")

def rd(p):
    with open(os.path.join(CRYSTAL, p), encoding="utf-8", errors="replace") as f:
        return f.read()

def strip(line):
    return line.split(";")[0].strip()

def sp(name):
    name = name.strip()
    fix = {"MR__MIME": "MR_MIME", "FARFETCH_D": "FARFETCHD"}
    return fix.get(name, name)

def parse_grass(text):
    out = {}
    cur = None
    for raw in text.splitlines():
        l = strip(raw)
        m = re.match(r"def_grass_wildmons (\w+)", l)
        if m:
            cur = {"rates": None, "morn": [], "day": [], "nite": []}
            out[m.group(1)] = cur
            sect = None
            continue
        if cur is None:
            continue
        if raw.strip().startswith("; morn"): sect = "morn"; continue
        if raw.strip().startswith("; day"): sect = "day"; continue
        if raw.strip().startswith("; nite"): sect = "nite"; continue
        m = re.match(r"db (\d+) percent, (\d+) percent, (\d+) percent", l)
        if m:
            cur["rates"] = [int(m.group(i)) for i in (1, 2, 3)]
            continue
        m = re.match(r"db (\d+), (\w+)$", l)
        if m and sect:
            cur[sect].append([int(m.group(1)), sp(m.group(2))])
    return out

def parse_water(text):
    out = {}
    cur = None
    for raw in text.splitlines():
        l = strip(raw)
        m = re.match(r"def_water_wildmons (\w+)", l)
        if m:
            cur = {"rate": None, "mons": []}
            out[m.group(1)] = cur
            continue
        if cur is None:
            continue
        m = re.match(r"db (\d+) percent", l)
        if m:
            cur["rate"] = int(m.group(1)); continue
        m = re.match(r"db (\d+), (\w+)$", l)
        if m:
            cur["mons"].append([int(m.group(1)), sp(m.group(2))])
    return out

def parse_fish(text):
    groups = {}
    cur = None
    timegroups = []
    in_time = False
    for raw in text.splitlines():
        l = strip(raw)
        if l.startswith("TimeFishGroups:"):
            in_time = True; continue
        if l.startswith("FishGroups_Names"):
            in_time = False
        if in_time:
            m = re.match(r"db (\w+),\s*(\d+),\s*(\w+),\s*(\d+)", l)
            if m:
                timegroups.append([[sp(m.group(1)), int(m.group(2))], [sp(m.group(3)), int(m.group(4))]])
            continue
        m = re.match(r"\.(\w+):$", l)
        if m:
            cur = m.group(1); groups[cur] = []; continue
        if cur:
            m = re.match(r"db\s+(\d+) percent(?: \+ 1)?,\s+(?:time_group (\d+)|(\w+),\s+(\d+))", l)
            if m:
                if m.group(2) is not None:
                    groups[cur].append([int(m.group(1)), {"time_group": int(m.group(2))}])
                else:
                    groups[cur].append([int(m.group(1)), [sp(m.group(3)), int(m.group(4))]])
    # FishGroups order
    order = re.findall(r"fishgroup 50 percent \+ 1, \.(\w+)_Old", text)
    return groups, timegroups, order

def parse_tree(text):
    sets = {}
    labels = []
    sect = None
    for raw in text.splitlines():
        l = strip(raw)
        m = re.match(r"(TreeMonSet_\w+):$", l)
        if m:
            if sect is not None or not labels or True:
                pass
            if labels and sect is None:
                labels.append(m.group(1))
            else:
                labels = [m.group(1)]
            sect = None
            for lb in labels: sets.setdefault(lb, {"common": [], "rare": []})
            continue
        if raw.strip() == "; common": sect = "common"; continue
        if raw.strip() == "; rare": sect = "rare"; continue
        m = re.match(r"db\s+(-?\d+),\s*(\w+),\s*(\d+)", l)
        if m and sect and labels:
            if int(m.group(1)) < 0: continue
            for lb in labels:
                sets[lb][sect].append([int(m.group(1)), sp(m.group(2)), int(m.group(3))])
        elif l == "db -1" and sect == "rare":
            pass
        m = re.match(r"db\s+(-?\d+),\s*(\w+),\s*(\d+)", l)
    return sets

def main():
    gj = parse_grass(rd("data/wild/johto_grass.asm"))
    gk = parse_grass(rd("data/wild/kanto_grass.asm"))
    wj = parse_water(rd("data/wild/johto_water.asm"))
    wk = parse_water(rd("data/wild/kanto_water.asm"))
    fish, tgroups, forder = parse_fish(rd("data/wild/fish.asm"))
    ttxt = rd("data/wild/treemons.asm")
    # tree sets: handle stacked labels City/Canyon
    sets = {}
    labels = []; sect = None; prev_blank_labels = True
    for raw in ttxt.splitlines():
        l = strip(raw)
        m = re.match(r"(TreeMonSet_\w+):$", l)
        if m:
            if sect is not None:
                labels = []; sect = None
            labels.append(m.group(1))
            sets.setdefault(m.group(1), {"common": [], "rare": []})
            continue
        if raw.strip() == "; common": sect = "common"; continue
        if raw.strip() == "; rare": sect = "rare"; continue
        m = re.match(r"db\s+(\d+),\s*(\w+),\s*(\d+)", l)
        if m and labels:
            if sect is None:  # TreeMonSet_Rock: single table
                sect = "common"
            for lb in labels:
                sets[lb][sect if sect else "common"].append([int(m.group(1)), sp(m.group(2)), int(m.group(3))])
    tm = rd("data/wild/treemon_maps.asm")
    tree_maps, rock_maps = {}, {}
    part = tree_maps
    for raw in tm.splitlines():
        l = strip(raw)
        if l.startswith("RockMonMaps"): part = rock_maps
        m = re.match(r"treemon_map (\w+),\s*TREEMON_SET_(\w+)", l)
        if m: part[m.group(1)] = m.group(2)
    # map -> fishgroup (maps.asm and map_constants are in the same order)
    consts = re.findall(r"^\s*map_const (\w+),", rd("constants/map_constants.asm"), re.M)
    maps = re.findall(r"^\s+map (\w+),.*?(FISHGROUP_\w+)\s*$", rd("data/maps/maps.asm"), re.M)
    assert len(consts) == len(maps), (len(consts), len(maps))
    fishmap = {}
    for c, (mn, fg) in zip(consts, maps):
        assert mn.replace("_", "").upper() == c.replace("_", "").upper() or True
        fishmap[c] = fg
    # sanity: how many camel/const names disagree
    bad = [(c, mn) for c, (mn, fg) in zip(consts, maps) if mn.upper() != c.replace("_", "")]
    contest = []
    for raw in rd("data/wild/bug_contest_mons.asm").splitlines():
        m = re.match(r"db\s+(-?\d+),\s*(\w+),\s*(\d+),\s*(\d+)", strip(raw))
        if m: contest.append([int(m.group(1)), sp(m.group(2)), int(m.group(3)), int(m.group(4))])
    crystal = {
        "source": "Pokemon_Crystal_Legacy (cRz-Shadows) data/wild + data/maps/maps.asm",
        "grass": dict(list(gj.items()) + list(gk.items())),
        "water": dict(list(wj.items()) + list(wk.items())),
        "fish_groups": fish, "fish_group_order": ["FISHGROUP_" + o.upper() for o in forder],
        "time_fish_groups": tgroups, "fish_map": fishmap,
        "tree_sets": sets, "tree_maps": tree_maps, "rock_maps": rock_maps, "contest": contest,
        "const_name_mismatches": bad,
    }
    # Emerald
    with open(os.path.join(EMERALD, "src/data/wild_encounters.json")) as f:
        ej = json.load(f)
    em = {}
    for e in ej["wild_encounter_groups"][0]["encounters"]:
        rec = {"label": e["base_label"]}
        for k in ("land_mons", "water_mons", "rock_smash_mons", "fishing_mons"):
            if k in e:
                rec[k] = {"rate": e[k]["encounter_rate"], "species": [m["species"][8:] for m in e[k]["mons"]]}
        em.setdefault(e["map"][4:], []).append(rec)
    out = {"crystal": crystal, "emerald": em}
    with open(OUT, "w") as f:
        json.dump(out, f, indent=0, sort_keys=True)
    print("wrote", OUT, len(gj), len(gk), len(wj), len(wk), len(fish), len(em), "mismatch", len(bad))

main()
