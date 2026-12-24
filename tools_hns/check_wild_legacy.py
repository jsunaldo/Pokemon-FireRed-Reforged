#!/usr/bin/env python3
"""Check (or apply) that Johto/Hoenn wild tables match Crystal Legacy / Emerald Legacy.

Rule set (owner): Johto wild encounters = Crystal Legacy, Hoenn = Emerald Legacy.
Species and relative rarity follow Legacy; slot structure, LEVELS and encounter rates
stay ours. Areas with no Legacy counterpart are exceptions (kept as they are).

  check_wild_legacy.py            check: exit 0 if applying would change nothing
  check_wild_legacy.py --apply    rewrite src/data/wild_encounters.json
  check_wild_legacy.py --doc F    also write the per-map markdown report to F
  check_wild_legacy.py --quiet    only print the summary

Runs from the committed tools_hns/legacy_wild_extract.json (made by
extract_legacy_wild.py from the Crystal/Emerald Legacy sources); no ROM needed.
Python 3.9 compatible.

Time of day: our FRLG engine has no morning/day/night tables. Crystal Legacy's DAY table
is the base; species that appear only in the morning/night tables are folded in at their
time-weighted rate (morn 6h, nite 10h of 24h), clamped to 1..10 percent, and the day
species are scaled down to make room. Emerald Legacy has no time of day.
"""
import json, os, sys, itertools
from functools import lru_cache

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ENC_JSON = os.path.join(ROOT, "src", "data", "wild_encounters.json")
EXTRACT = os.path.join(HERE, "legacy_wild_extract.json")

FIELDS = ("land_mons", "water_mons", "rock_smash_mons", "fishing_mons")
LAND_W = [20, 20, 10, 10, 10, 10, 5, 5, 4, 4, 1, 1]
WATER_W = [60, 30, 5, 4, 1]
FISH_GROUPS = {"old": ([0, 1], [70, 30]), "good": ([2, 3, 4], [60, 20, 20]),
               "super": ([5, 6, 7, 8, 9], [40, 40, 15, 4, 1])}
GRASS_PCT = [30, 30, 20, 10, 5, 4, 1]       # Crystal 7 grass slots
WATER_PCT = [60, 30, 10]                    # Crystal 3 water slots
TIME_FRAC = {"morn": 6 / 24.0, "day": 8 / 24.0, "nite": 10 / 24.0}
EXCL_MIN, EXCL_MAX = 1.0, 10.0              # clamp for time-exclusive species (percent)
TREE_RARE_SHARE = 0.10                      # share of headbutt-style rolls that use the "rare" table

# ----------------------------------------------------------------------------------------
# Map tables
# ----------------------------------------------------------------------------------------
# Johto: our map -> Crystal Legacy constant(s). Value may be a string (all fields) or a dict
# with keys land/water/fish/rock (a missing key = same as "base" or default name).
J = {}
def _j(ours, **kw): J[ours] = kw

_j("MAHOGANYTOWN", base="MAHOGANY_TOWN")
_j("DARK_CAVE_NORTH_SIDE", base="DARK_CAVE_BLACKTHORN_ENTRANCE")   # species match CL's Blackthorn entrance
_j("DARK_CAVE_SOUTH_SIDE", base="DARK_CAVE_VIOLET_ENTRANCE")       # species match CL's Violet entrance
_j("DRAGONS_DEN_CAVERN", base="DRAGONS_DEN_B1F")
_j("ICE_PATH_1F", base="ICE_PATH_1F")
_j("ICE_PATH_B1F", base="ICE_PATH_B1F")
_j("ICE_PATH_B2F", base="ICE_PATH_B2F_MAHOGANY_SIDE")
_j("ICE_PATH_B3F", base="ICE_PATH_B3F")
_j("ICE_PATH_B4F", base="ICE_PATH_B3F")
_j("MT_MORTAR_1F_NORTH", base="MOUNT_MORTAR_1F_OUTSIDE")
_j("MT_MORTAR_1F_SOUTH", land="MOUNT_MORTAR_1F_INSIDE", water="MOUNT_MORTAR_1F_OUTSIDE", fish="MOUNT_MORTAR_1F_OUTSIDE")
_j("MT_MORTAR_2F", base="MOUNT_MORTAR_2F_INSIDE")
_j("MT_MORTAR_B1F", base="MOUNT_MORTAR_B1F")
_j("MT_SILVER_OUTSIDE", base="SILVER_CAVE_OUTSIDE")
_j("MT_SILVER_1F_ITEM_ROOM", land="SILVER_CAVE_ITEM_ROOMS")
_j("MT_SILVER_1F_MOLTRES_ROOM", land="SILVER_CAVE_ROOM_1", water="SILVER_CAVE_ROOM_2", fish="SILVER_CAVE_ROOM_2")
_j("MT_SILVER_1F_WATERFALL_ROOM", base="SILVER_CAVE_ROOM_2")
_j("MT_SILVER_2F", land="SILVER_CAVE_ROOM_3", water="SILVER_CAVE_ROOM_2", fish="SILVER_CAVE_ROOM_2")
_j("MT_SILVER_3F", land="SILVER_CAVE_ROOM_3")
_j("NATIONAL_PARK_NORMAL", land="NATIONAL_PARK")
_j("NATIONAL_PARK_BUG_CONTEST", land="@CONTEST")
_j("OLIVINE_CITY_PORT_OUTSIDE", water="OLIVINE_PORT", fish="OLIVINE_PORT")
_j("RUINS_OF_ALPH_B1F", land="RUINS_OF_ALPH_INNER_CHAMBER")
_j("TOHJO_FALLS_CAVERN", base="TOHJO_FALLS")
_j("WHIRL_ISLANDS_1F", base="WHIRL_ISLAND_SW")
_j("WHIRL_ISLANDS_B1F", land="WHIRL_ISLAND_B1F", water="WHIRL_ISLAND_B2F", fish="WHIRL_ISLAND_B2F")
_j("WHIRL_ISLANDS_B1F_INNER", land="WHIRL_ISLAND_CAVE")
_j("WHIRL_ISLANDS_B2F", base="WHIRL_ISLAND_B2F")
_j("WHIRL_ISLANDS_B3F", base="WHIRL_ISLAND_LUGIA_CHAMBER")

# Johto maps with NO Legacy counterpart at all (HnS-only areas): everything kept.
J_NOLEGACY = {
    "ROUTE43_STORM_PLATEAU": "HnS-only plateau (no Crystal Legacy map)",
    "ROUTE43_STORM_CAVE_1F": "v3-only climb cave from Lake of Rage up to Raikou's plateau (no Crystal Legacy map; Johto cave species, Gen 1-2 only)",
    "ROUTE43_STORM_CAVE_2F": "v3-only climb cave from Lake of Rage up to Raikou's plateau (no Crystal Legacy map; Johto cave species, Gen 1-2 only)",
    "ROUTE47": "HGSS Route 47 (not in Crystal Legacy)",
    "ROUTE48": "HGSS Route 48 (not in Crystal Legacy)",
    "CLIFF_EDGE_CAVE": "HGSS Cliff Edge Cave (not in Crystal Legacy)",
    "CLIFF_EDGE_GATE": "HGSS Cliff Edge Gate (not in Crystal Legacy)",
    "MT_SILVER_MOUNTAIN_SIDE": "HnS Mt Silver mountainside (no Legacy map)",
    "MT_SILVER_SNOW": "HnS Mt Silver snowfield, day/night variants (no Legacy map)",
    "MAHOGANY_HIDEOUT_B1F": "Rocket hideout: Legacy has no wild table (scripted encounters only)",
    "WHIRL_ISLANDS_DESCENT": "HnS-only Whirl Islands descent to the Lugia chamber",
}
# Recorded exceptions: single slots that stay ours so the Dex can be completed (these were the
# only sources in the game; see check_dex.py).  (table label, field) -> {slot index: species}
KEEP_SLOTS = {
    ("gHoennRoute134", "fishing_mons"): {8: "RELICANTH"},                      # Regi puzzle, Bagon trade
    ("gHoennSafariZone_Northwest", "fishing_mons"): {7: "FEEBAS", 9: "FEEBAS"},  # NPC points to this lake
}
ROCK_ADD = ("ROUTE40", "DARK_CAVE_SOUTH_SIDE", "SLOWPOKE_WELL_B1F")   # CL RockMonMaps that lack our table
JOHTO_SAFARI = "JOHTO_SAFARI_"       # prefix: new area, kept

# Rock smash in our Johto tables is used as the headbutt-tree stand-in.  CL tree sets by map:
# maps in CL's RockMonMaps use CL's rock-smash table (Krabby/Shuckle) instead.

def cl_name(ours):
    if ours in J and "base" in J[ours]:
        return J[ours]["base"]
    if ours.startswith("ROUTE"):
        return "ROUTE_" + ours[5:]
    return ours

def cl_source(ours, field):
    """CL constant for (our map, field) or None.  field in land/water/fish/rock."""
    spec = J.get(ours, {})
    if field in spec:
        return spec[field]
    if "base" in spec:
        return spec["base"]
    return cl_name(ours)

# Hoenn: same names as Emerald Legacy (ours may carry HOENN_ prefix).
def em_name(ours):
    if ours.startswith("HOENN_"):
        return ours[6:]
    return ours

# ----------------------------------------------------------------------------------------
# Distribution helpers
# ----------------------------------------------------------------------------------------
def add(d, k, v):
    d[k] = d.get(k, 0.0) + v

def grass_targets(cl, const):
    g = cl["grass"][const]
    day = {}
    for (lvl, s), p in zip(g["day"], GRASS_PCT):
        add(day, s, p)
    excl = {}
    for t in ("morn", "nite"):
        tab = {}
        for (lvl, s), p in zip(g[t], GRASS_PCT):
            add(tab, s, p)
        for s, p in tab.items():
            if s not in day:
                add(excl, s, p * TIME_FRAC[t])
    return fold(day, excl)

def fold(base, excl):
    excl = dict((s, min(EXCL_MAX, max(EXCL_MIN, p))) for s, p in excl.items())
    e = sum(excl.values())
    out = dict((s, p * (100.0 - e) / 100.0) for s, p in base.items())
    out.update(excl)
    return out

def water_targets(cl, const):
    out = {}
    for (lvl, s), p in zip(cl["water"][const]["mons"], WATER_PCT):
        add(out, s, p)
    return out

def contest_targets(cl):
    out = {}
    for pct, s, lo, hi in cl["contest"]:
        if pct > 0:
            add(out, s, float(pct))
    return out

def tree_targets(cl, setname):
    s = cl["tree_sets"]["TreeMonSet_" + setname.title()]
    common, rare = {}, {}
    for pct, sp, lvl in s["common"]:
        add(common, sp, float(pct))
    for pct, sp, lvl in s["rare"]:
        add(rare, sp, float(pct))
    out = dict(common)
    excl = {}
    for sp, p in rare.items():
        if sp not in common:
            excl[sp] = p * TREE_RARE_SHARE
    return fold(out, excl)

def fish_targets(cl, const):
    """-> {'old': {sp: pct}, 'good': .., 'super': ..} or None."""
    fg = cl["fish_map"].get(const)
    if not fg or fg == "FISHGROUP_NONE":
        return None
    key = fg.replace("FISHGROUP_", "").replace("_", "").upper()
    label = None
    for lab in cl["fish_groups"]:
        if lab.endswith("_Old"):
            if lab[:-4].replace("_", "").upper() == key:
                label = lab[:-4]
    out = {}
    for rod, suffix in (("old", "_Old"), ("good", "_Good"), ("super", "_Super")):
        rows = cl["fish_groups"][label + suffix]
        day, excl = {}, {}
        prev = 0
        for cum, ent in rows:
            p = float(cum - prev); prev = cum
            if isinstance(ent, dict):
                dsp = cl["time_fish_groups"][ent["time_group"]]
                add(day, dsp[0][0], p)
                if dsp[1][0] != dsp[0][0]:
                    add(excl, dsp[1][0], p * TIME_FRAC["nite"])
            else:
                add(day, ent[0], p)
        out[rod] = fold(day, excl)
    return out

# ----------------------------------------------------------------------------------------
# Partition solver: split the slot weights between species so each species' weight sum is as
# close as possible to its target percent (every species gets >= 1 slot).
# ----------------------------------------------------------------------------------------
@lru_cache(maxsize=None)
def _solve(weights, targets):
    """weights: tuple of slot weights.  targets: tuple of floats (descending).
    -> tuple of tuples of slot weights per species (sorted-by-target order)."""
    ws = sorted(set(weights), reverse=True)
    counts0 = tuple(weights.count(w) for w in ws)
    n = len(targets)

    @lru_cache(maxsize=None)
    def f(i, counts):
        left = sum(counts)
        if i == n - 1:
            if left < 1:
                return (1e9, ())
            sw = sum(w * c for w, c in zip(ws, counts))
            return (abs(sw - targets[i]), (counts,))
        best = (1e18, ())
        ranges = [range(c + 1) for c in counts]
        for take in itertools.product(*ranges):
            k = sum(take)
            if k < 1 or left - k < n - 1 - i:
                continue
            sw = sum(w * c for w, c in zip(ws, take))
            err = abs(sw - targets[i])
            rest = tuple(c - t for c, t in zip(counts, take))
            sub = f(i + 1, rest)
            tot = err + sub[0]
            # tie-break: prefer giving the bigger targets fewer, bigger slots
            tot2 = tot + 1e-6 * k
            if tot2 < best[0]:
                best = (tot2, (take,) + sub[1])
        return best

    cost, sol = f(0, counts0)
    return ws, sol

def fit(weights, targets, ours_species):
    """Return new species list (len(weights)) for the given slot weights."""
    items = sorted(targets.items(), key=lambda kv: (-kv[1], kv[0]))
    items = items[:len(weights)]
    tgt = tuple(round(p, 4) for _, p in items)
    ws, sol = _solve(tuple(weights), tgt)
    # slot assignment: per weight value, give slots to species preferring unchanged slots
    out = [None] * len(weights)
    for wi, w in enumerate(ws):
        idxs = [i for i, x in enumerate(weights) if x == w]
        need = [(items[si][0], sol[si][wi]) for si in range(len(items))]
        need = [[s, c] for s, c in need if c > 0]
        # pass 1: keep slots whose current species is wanted
        for i in list(idxs):
            for nd in need:
                if nd[1] > 0 and ours_species[i] == nd[0]:
                    out[i] = nd[0]; nd[1] -= 1; idxs.remove(i); break
        for i in idxs:
            for nd in need:
                if nd[1] > 0:
                    out[i] = nd[0]; nd[1] -= 1; break
    return out

def dist(weights, species):
    d = {}
    for w, s in zip(weights, species):
        d[s] = d.get(s, 0) + w
    return d

# ----------------------------------------------------------------------------------------
def load():
    with open(EXTRACT) as f:
        ex = json.load(f)
    with open(ENC_JSON) as f:
        enc = json.load(f)
    return ex, enc

def regions(encs):
    """index -> 'johto'|'hoenn'|None by position in the file."""
    names = [e["map"][4:] for e in encs]
    j0 = names.index("NEW_BARK_TOWN")
    j1 = len(names) - 1 - names[::-1].index("WHIRL_ISLANDS_DESCENT")
    h0 = names.index("PETALBURG_CITY")
    h1 = max(i for i, n in enumerate(names) if n == "ROUTE101")  # shadowed duplicate at the end of the Hoenn block
    reg = {}
    for i in range(len(names)):
        if j0 <= i <= j1: reg[i] = "johto"
        elif h0 <= i <= h1: reg[i] = "hoenn"
        elif encs[i]["base_label"].startswith("gHnsJohtoSafari") or names[i].startswith("JOHTO_SAFARI"): reg[i] = "safari"
        else: reg[i] = None
    return reg

def species_ok(s, known):
    return s in known

def known_species():
    p = os.path.join(ROOT, "include", "constants", "species.h")
    out = set()
    for line in open(p):
        parts = line.split()
        if len(parts) >= 3 and parts[0] == "#define" and parts[1].startswith("SPECIES_"):
            try:
                n = int(parts[2])
            except ValueError:
                continue
            if 1 <= n <= 411:   # internal ids 1-411 = National Dex #1-386 (Gen 3 mons sit at 277-411)
                out.add(parts[1][8:])
    return out

def process(ex, encs, apply_=False):
    """Compute changes.  Returns (changes, exceptions, gaps, errors)."""
    cl, em = ex["crystal"], ex["emerald"]
    known = known_species()
    reg = regions(encs)
    changes, exceptions, gaps, errors = [], [], [], []
    seen_first = {}

    for i, e in enumerate(encs):
        r = reg[i]
        m = e["map"][4:]
        lab = e["base_label"]
        if r is None:
            continue
        if r == "safari":
            exceptions.append((m, lab, "all", "Johto Safari Zone: new area, no Legacy counterpart"))
            continue
        if r == "johto" and m in J_NOLEGACY:
            exceptions.append((m, lab, "all", J_NOLEGACY[m]))
            continue
        for field in FIELDS:
            if field not in e:
                continue
            mons = e[field]["mons"]
            slotw = LAND_W if field == "land_mons" else (WATER_W if field == "water_mons" else
                    WATER_W if field == "rock_smash_mons" else None)
            before = [x["species"][8:] for x in mons]
            result = None   # dict(species_list) or None
            why = None
            source = None
            if r == "johto":
                result, why, source = johto_field(cl, m, field, mons, before)
            else:
                result, why, source = hoenn_field(em, m, lab, field, mons, before)
            if result is None:
                exceptions.append((m, lab, field, why))
                continue
            for slot, sp in KEEP_SLOTS.get((lab, field), {}).items():
                result = list(result)
                result[slot] = sp
                exceptions.append((m, lab, field, "slot %d stays %s (only source in the game)" % (slot, sp.title())))
            bad = [s for s in result if s not in known]
            if bad:
                errors.append("%s %s: species not in #1-386: %s" % (m, field, bad))
                continue
            if result != before:
                changes.append((m, lab, field, before, result, source, r))
                if apply_:
                    for x, s in zip(mons, result):
                        x["species"] = "SPECIES_" + s
        if r == "johto":
            # Crystal Legacy rock-smash maps whose table we lack: add Krabby/Shuckle (CL level 15).
            if m in ROCK_ADD and "rock_smash_mons" not in e and m not in seen_first:
                seen_first[m] = True
                res = fit(WATER_W, {"KRABBY": 90.0, "SHUCKLE": 10.0}, [None] * 5)
                changes.append((m, lab, "rock_smash_mons", [], res, "CL rock smash (new table, rate 60, level 15)", r))
                if apply_:
                    e["rock_smash_mons"] = {"encounter_rate": 60, "mons": [
                        {"min_level": 15, "max_level": 15, "species": "SPECIES_" + s} for s in res]}
            # gaps: Legacy has a table, we have none (reported, not added)
            for field, key in (("land_mons", "land"), ("water_mons", "water"), ("fishing_mons", "fish")):
                if field in e:
                    continue
                c = cl_source(m, key)
                if (key == "land" and c in cl["grass"]) or (key == "water" and c in cl["water"]) or \
                   (key == "fish" and c in cl["water"] and fish_targets(cl, c) is not None):
                    gaps.append((m, lab, field, c))
    return changes, exceptions, gaps, errors

# ---- Johto ------------------------------------------------------------------------------
def johto_field(cl, m, field, mons, before):
    if field == "land_mons":
        c = cl_source(m, "land")
        if c == "@CONTEST":
            t = contest_targets(cl)
            return fit(LAND_W, t, before), None, "bug_contest_mons.asm"
        if c not in cl["grass"]:
            return None, "no Crystal Legacy grass table for this map (CL map %s)" % c, None
        return fit(LAND_W, grass_targets(cl, c), before), None, "CL grass %s (day + night/morning-only folded)" % c
    if field == "water_mons":
        c = cl_source(m, "water")
        if c not in cl["water"]:
            return None, "no Crystal Legacy water table for this map (CL map %s)" % c, None
        return fit(WATER_W, water_targets(cl, c), before), None, "CL water %s" % c
    if field == "rock_smash_mons":
        c = cl_source(m, "rock")
        if c in cl["rock_maps"]:
            return fit(WATER_W, dict([("KRABBY", 90.0), ("SHUCKLE", 10.0)]), before), None, "CL rock smash (Krabby 90 / Shuckle 10)"
        if c in cl["tree_maps"]:
            return fit(WATER_W, tree_targets(cl, cl["tree_maps"][c]), before), None, "CL headbutt tree set %s (%s)" % (cl["tree_maps"][c], c)
        return None, "our rock-smash/headbutt-style table; Crystal Legacy has none on this map (cave rocks etc.)", None
    if field == "fishing_mons":
        c = cl_source(m, "fish")
        ft = fish_targets(cl, c)
        if ft is None:
            return None, "no Crystal Legacy fishing group for this map (CL map %s)" % c, None
        out = list(before)
        for rod, (idxs, w) in FISH_GROUPS.items():
            cur = [before[i] for i in idxs]
            new = fit(w, ft[rod], cur)
            for i, s in zip(idxs, new):
                out[i] = s
        return out, None, "CL fishing group %s" % cl["fish_map"][c].replace("FISHGROUP_", "")
    return None, "unknown field", None

# ---- Hoenn ------------------------------------------------------------------------------
def hoenn_field(em, m, lab, field, mons, before):
    n = em_name(m)
    variants = em.get(n)
    if not variants:
        return None, "no Emerald Legacy table for this map", None
    # pick the variant whose label matches ours (gHoennFoo_2 <-> gFoo_2); else the last variant
    want = lab.replace("gHoenn", "g", 1)
    v = None
    for x in variants:
        if x["label"] == want:
            v = x
    if v is None:
        v = variants[-1]
    if field not in v:
        return None, "Emerald Legacy has no %s on this map (%s)" % (field.replace("_mons", ""), v["label"]), None
    sp = v[field]["species"]
    if len(sp) != len(mons):
        return None, "slot count differs from Emerald Legacy", None
    return list(sp), None, "Emerald Legacy %s" % v["label"]

# ----------------------------------------------------------------------------------------
HOENN_GROUP_MARKERS = ("Route101", "JaggedPass", "MtPyre_1F", "HoennVictoryRoad_1F")

def hoenn_missing(ex, encs):
    """Hoenn maps where Emerald Legacy has a land table and we have no table at all."""
    with open(os.path.join(ROOT, "data", "maps", "map_groups.json")) as f:
        groups = json.load(f)
    ids = {}
    for g in groups["group_order"]:
        if any(n in groups[g] for n in HOENN_GROUP_MARKERS):
            for n in groups[g]:
                with open(os.path.join(ROOT, "data", "maps", n, "map.json")) as f:
                    ids[json.load(f)["id"][4:]] = n
    have = set(e["map"][4:] for e in encs if "land_mons" in e)
    return sorted(m for m in ids if m not in have and "land_mons" in (ex["emerald"].get(em_name(m)) or [{}])[-1])

# ----------------------------------------------------------------------------------------
def write_doc(path, changes, exceptions, notes):
    lines = []
    lines.append("# Wild encounters vs Legacy (Johto = Crystal Legacy, Hoenn = Emerald Legacy)\n")
    lines.extend(notes)
    bym = {}
    for m, lab, field, b, a, src, r in changes:
        bym.setdefault((r, m, lab), []).append((field, b, a, src))
    for region, title in (("johto", "Johto (Crystal Legacy)"), ("hoenn", "Hoenn (Emerald Legacy)")):
        lines.append("\n## %s: %d map tables changed\n" % (title, len([k for k in bym if k[0] == region])))
        for (r, m, lab), fl in sorted(bym.items()):
            if r != region:
                continue
            lines.append("### %s (`%s`)" % (m, lab))
            for field, b, a, src in fl:
                lines.append("- **%s**, source: %s" % (field.replace("_mons", ""), src))
                lines.append("  - before: %s" % compress(b))
                lines.append("  - after: %s" % compress(a))
            lines.append("")
    lines.append("\n## Exceptions (kept as they are)\n")
    for m, lab, field, why in sorted(exceptions):
        lines.append("- %s (`%s`) %s: %s" % (m, lab, field if field != "all" else "all tables", why))
    with open(path, "w") as f:
        f.write("\n".join(lines) + "\n")

def compress(lst):
    from collections import Counter
    c = Counter(lst)
    order = []
    for s in lst:
        if s not in order:
            order.append(s)
    return ", ".join("%s%s" % (s.title(), "" if c[s] == 1 else " x%d" % c[s]) for s in order)

def main(argv):
    apply_ = "--apply" in argv
    quiet = "--quiet" in argv
    doc = None
    if "--doc" in argv:
        doc = argv[argv.index("--doc") + 1]
    ex, enc = load()
    encs = enc["wild_encounter_groups"][0]["encounters"]
    changes, exceptions, gaps, errors = process(ex, encs, apply_)
    for m in hoenn_missing(ex, encs):
        errors.append("%s: Emerald Legacy has wild Pokemon here, we have no table" % m)
    if apply_:
        with open(ENC_JSON, "w") as f:
            f.write(json.dumps(enc, indent=2, ensure_ascii=False) + "\n")
    maps = set((c[6], c[0]) for c in changes)
    if not quiet:
        for m, lab, field, b, a, src, r in changes:
            print("DIFF %-34s %-16s %s" % (m, field, src))
    for e in errors:
        print("ERROR", e)
    for g in gaps:
        print("GAP  %-34s %-16s Legacy has a table (%s), ours has none: left as is" % (g[0], g[2], g[3]))
    print("%s: %d table(s) in %d map(s) %s; %d exception entries; %d error(s)" % (
        "applied" if apply_ else "checked", len(changes), len(maps),
        "changed" if apply_ else "differ from Legacy", len(exceptions), len(errors)))
    if doc:
        write_doc(doc, changes, exceptions, [])
    if apply_:
        return 0 if not errors else 1
    return 0 if not changes and not errors else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
