#!/usr/bin/env python3
"""v3 route-trainer "shift the whole route" scaling table.

Groups every scaled route/dungeon trainer (Kanto, Johto, Hoenn, Trick House) by LOCATION and records each group's
routePeak = the highest data level of any scaled trainer in the group after dropping outlier trainers.  The C side
(src/johto_core.c) computes  delta = target - routePeak  and sets every mon to  data level + delta.

Writes src/data/route_peak_table.h (sorted by trainer id, binary-searched) and tools_hns/rt/route_groups.md.
Run tools_hns/rt/rt_kanto.py first (it writes the Kanto scaled lists this script reads).
Usage: python3 tools_hns/rt/rt_peaks.py
"""
import re, os, sys, glob, json, collections
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
os.chdir(ROOT)

# ---- constants ---------------------------------------------------------------------------------------------
def load_defs():
    d = {}
    for f in glob.glob("include/constants/opponents*.h"):
        for m in re.finditer(r"#define (TRAINER_\w+)\s+(\d+)\s*(?://.*)?$", open(f).read(), re.M):
            d[m.group(1)] = int(m.group(2))
    return d
D = load_defs()
# Johto route/dungeon trainers (IsJohtoRouteScaledTrainer in src/johto_core.c) and Hoenn route + Trick House (IsHoennScaledTrainer)
JOHTO_RANGES = [(1000, 1151), (1152, 1163), (1500, 1500), (1520, 1524), (1550, 1559), (1560, 1561), (1562, 1562), (2539, 2549), (2550, 2557)]  # + rocket2 fled Rockets (Slowpoke Well + Goldenrod Underground), + Trainer Hill (Route 40)
HOENN_RANGES = [(1672, 2021), (2510, 2513), (2517, 2517)]  # + np1 ex-grunts, np2 secret-base owner ELI (route-style; admins 2514-2516 and contest stars 2518-2522 are not)
TRICK_RANGE = (2160, 2180)
KANTO_MAX = 999
OUTLIER_GAP = 5

# ---- trainer data ------------------------------------------------------------------------------------------
def load_levels():
    parties = {}
    for f in sorted(glob.glob("src/data/trainer_parties*.h")):
        for m in re.finditer(r"static const struct \w+ (sParty_\w+)\[\] = \{(.*?)\};", open(f).read(), re.S):
            parties[m.group(1)] = [int(x) for x in re.findall(r"\.lvl = (\d+)", m.group(2))]
    tr = {}
    for f in ["src/data/trainers.h"] + sorted(glob.glob("src/data/trainers_*.h")):
        for m in re.finditer(r"\[(TRAINER_\w+)\] = \{(.*?)\n    \},", open(f).read(), re.S):
            pa = re.search(r"\((sParty_\w+)\)", m.group(2))
            if pa and pa.group(1) in parties:
                tr[m.group(1)] = parties[pa.group(1)]
    return tr

# ---- locations ---------------------------------------------------------------------------------------------
def load_locations():
    mp = collections.defaultdict(set)
    for p in glob.glob("data/maps/*/scripts.inc"):
        mn = p.split("/")[2]
        for m in re.finditer(r"trainerbattle_\w+\s+(TRAINER_\w+)", open(p).read()):
            mp[m.group(1)].add(mn)
    lab = {}
    for f in ("data/scripts/trainers.inc", "data/scripts/rocket2.inc", "data/scripts/thill.inc"):
        for m in re.finditer(r"^(\w+)::\n\s*trainerbattle_\w+\s+(TRAINER_\w+)", open(f).read(), re.M):
            lab[m.group(1)] = m.group(2)
    for p in glob.glob("data/maps/*/map.json"):
        d = json.load(open(p))
        for o in d.get("object_events", []):
            if o.get("script") in lab:
                mp[lab[o["script"]]].add(d["name"])
    return mp

KANTO_SCALED_MAP = re.compile(r"^(Route(5|6|7|8|9|10|11|12|13|14|15|16|17|18|19|20|21_North|21_South)|SSAnne_.*|RockTunnel_.*|PokemonTower_[2-7]F|PokemonMansion_.*|VictoryRoad_.*|(VermilionCity|CeladonCity|FuchsiaCity|SaffronCity|CinnabarIsland|ViridianCity)_Gym|CeladonCity_GameCorner|RocketHideout_.*|SilphCo_.*|(One|Two|Three|Four|Five|Six|Seven)Island(_.*)?|MtEmber_.*)$")

# Grouping rules, first match wins.  Returns the group name for a map.
GROUP_RULES = [
    (r"^Route110_TrickHousePuzzle\d+$",        "TrickHouse"),            # Hoenn Trick House: all puzzle rooms are one group
    (r"^Route43_StormPlateau$",                "Route43_StormPlateau"),  # optional high plateau climb stays its own group
    (r"^Route119_WeatherInstitute_.*$",        "Route119_WeatherInstitute"),
    (r"^(Route\d+)(North|South|East|West)$",   r"\1"),                   # Route26North -> Route26
    (r"^(Route\d+)_(North|South|East|West)$",  r"\1"),                   # Route21_North/South -> Route21
    (r"^(Route\d+)_.*$",                       r"\1"),                   # interiors/annexes of a route (Route109_SeashoreHouse)
    (r"^(MtMortar|MtPyre|MtMoon|GraniteCave|MeteorFalls|MossdeepCity_SpaceCenter|UnionCave|SproutTower|PokemonMansion|"
     r"PokemonTower|SSAnne|RockTunnel|VictoryRoad|HoennVictoryRoad|BurnedTower|RuinsOfAlph|Lighthouse)_.*$", r"\1"),
    (r"^(.*)_(B?\d+F)(_\w+)?$",                r"\1"),                   # any other floor suffix: GoldenrodCity_RadioTower_3F
]
def group_of(region, mapname):
    for pat, rep in GROUP_RULES:
        if re.match(pat, mapname):
            g = re.sub(pat, rep, mapname)
            break
    else:
        g = mapname
    if g in ("VictoryRoad", "HoennVictoryRoad") and region == "hoenn":
        g = "HoennVictoryRoad"
    return "%s:%s" % (region[0].upper(), g)    # K:Route9, J:Route32, H:Route102

def build():
    tr = load_levels(); mp = load_locations()
    hdr = open("src/data/route_trainer_scaling.h").read()
    base = re.findall(r"^    (TRAINER_\w+),", hdr.split("sKantoRouteRematchRaiseOnly")[0], re.M)
    rem = re.findall(r"^    (TRAINER_\w+),", hdr.split("sKantoRouteRematchRaiseOnly")[1], re.M)
    vs = open("src/vs_seeker.c").read()
    rem_base = {}
    for m in re.finditer(r"\{\s*\{([^}]*)\},\s*MAP\((\w+)\)\s*\}", vs):
        ids = [x.strip() for x in m.group(1).split(",") if x.strip() and x.strip() != "SKIP"]
        if ids and ids[0] in base:
            for x in ids[1:]:
                if x in rem and x not in rem_base:
                    rem_base[x] = ids[0]
    info = {}   # trainer -> dict(region, kind, group, maps, levels)
    multi = []
    for t in base:
        ms = sorted(m for m in mp[t] if KANTO_SCALED_MAP.match(m))
        info[t] = dict(region="kanto", kind="scaled", maps=ms)
    for t in rem:
        b = rem_base.get(t)
        info[t] = dict(region="kanto", kind="rematch", maps=info[b]["maps"] if b else [], base=b)
    def add_range(region, rngs):
        for t, v in D.items():
            if any(a <= v <= b for a, b in rngs) and t in tr:
                info[t] = dict(region=region, kind="scaled", maps=sorted(mp[t]))
    add_range("johto", JOHTO_RANGES); add_range("hoenn", HOENN_RANGES); add_range("hoenn", [TRICK_RANGE])
    unmapped = []
    for t, i in info.items():
        i["levels"] = tr.get(t, [])
        if not i["maps"]:
            unmapped.append(t); i["group"] = "%s:UNMAPPED_%s" % (i["region"][0].upper(), t); continue
        if len(i["maps"]) > 1:
            multi.append((t, i["maps"]))
        i["group"] = group_of(i["region"], i["maps"][0])
        # Rocket: the Tower 7F grunts are their own group (not shifted by the Channelers' peak); Giovanni is his own
        # group (his top mon gets KANTO_ROCKET_BOSS_BONUS on the C side, so he must not set the grunts' peak).
        if t.startswith("TRAINER_ROCKET2_"):   # fled Rockets: one group per area (Slowpoke Well / Goldenrod Underground), the ADMIN's top mon is the peak
            i["group"] = "J:RocketFledWell" if i["maps"][0].startswith("SlowpokeWell") else "J:RocketFledUnderground"
        if t.startswith("TRAINER_THILL_"):      # Trainer Hill: all four floors are one group, the roof-floor ace's top mon is the peak
            i["group"] = "J:TrainerHill"
        if t.startswith("TRAINER_TEAM_ROCKET_GRUNT") and i["maps"][0] == "PokemonTower_7F":
            i["group"] = "K:PokemonTower_Rocket"
        if t in ("TRAINER_TEAM_ROCKET_ADMIN", "TRAINER_TEAM_ROCKET_ADMIN_2"):   # Warehouse admins: + boss bonus, own group
            i["group"] = "K:RocketAdmin_" + i["maps"][0]
        if i["region"] == "kanto" and i["maps"][0].endswith("_Gym"):   # gym trainers: each its own group, so every one's ace = target
            i["group"] = "K:%s_%s" % (i["maps"][0], t[8:])
        if t.startswith("TRAINER_BOSS_GIOVANNI"):
            i["group"] = "K:Giovanni_" + i["maps"][0]
    # Robust group peak: sort the trainers' peaks high to low; while the highest is more than OUTLIER_GAP above the next,
    # drop it as an outlier. routePeak = the highest remaining. (The C side caps every trainer's top mon at the target.)
    tp = collections.defaultdict(list)
    for t, i in info.items():
        if i["kind"] == "scaled" and i["levels"]:
            tp[i["group"]].append(max(i["levels"]))
    peak = {}; outliers = {}
    for g, v in tp.items():
        v = sorted(v, reverse=True); drop = []
        while True:   # tied trainers (Route 103: two at 29) go together, so compare against the next DISTINCT peak
            nxt = [x for x in v if x < v[0]]
            if not nxt or v[0] - nxt[0] <= OUTLIER_GAP:
                break
            drop += [x for x in v if x == v[0]]; v = nxt
        peak[g] = v[0]; outliers[g] = drop
    for t, i in info.items():
        own = max(i["levels"]) if i["levels"] else 0
        i["peak"] = peak.get(i["group"]) or own
        # Kanto + Sevii low outliers (Jason 2026-12-07: Victory Road Cooltrainers sat ~10 below the rest): a trainer more than
        # OUTLIER_GAP below its group's peak gets its own peak = own + 3, so its ace lands 3 under the target instead of ~10.
        if i["region"] == "kanto" and i["kind"] == "scaled" and own and own < i["peak"] - OUTLIER_GAP:
            i["peak"] = own + 3
    build.outliers = outliers
    return info, peak, multi, unmapped

def main():
    info, peak, multi, unmapped = build()
    rows = sorted(((D[t], t, i) for t, i in info.items() if t in D and i["levels"]), key=lambda r: r[0])
    out = ["// Generated by tools_hns/rt/rt_peaks.py. trainer id -> routePeak (the highest data level of any mon of any scaled trainer in",
           "// the trainer's location group). Sorted by trainer id; src/johto_core.c binary-searches it.",
           "// Route/dungeon scaling shifts the WHOLE group: every mon = data level + (target - routePeak).", "",
           "struct RoutePeak", "{", "    u16 trainerId;", "    u8 peak;", "};", "",
           "static const struct RoutePeak sRoutePeaks[] = {"]
    for v, t, i in rows:
        out.append("    {%s, %d}, // %s" % (t, i["peak"], i["group"]))
    out += ["};", ""]
    open("src/data/route_peak_table.h", "w").write("\n".join(out))
    md = ["# Route groups (generated by rt_peaks.py)", "", "%d trainers in %d groups. routePeak = highest data level of any scaled trainer in the group." % (len(rows), len(peak)), ""]
    by = collections.defaultdict(list)
    for v, t, i in rows:
        by[i["group"]].append("%s L%d%s" % (t[8:], max(i["levels"]), " (rematch)" if i["kind"] == "rematch" else ""))
    for g in sorted(by):
        md.append("- **%s** peak %d: %s" % (g, peak.get(g, 0), ", ".join(by[g])))
    md += ["", "Outlier peaks dropped from routePeak (more than %d above the next trainer): " % OUTLIER_GAP + (", ".join("%s %s" % (g, v) for g, v in sorted(build.outliers.items()) if v) or "none")]
    md += ["", "Trainers on several maps (grouped by the first map, alphabetically):"] + ["- %s: %s" % m for m in multi]
    md += ["", "Unmapped (fall back to own team peak): %s" % (", ".join(unmapped) or "none")]
    open(HERE + "/route_groups.md", "w").write("\n".join(md) + "\n")
    print(len(rows), "trainers", len(peak), "groups; multi-map:", multi, "unmapped:", unmapped)

if __name__ == "__main__":
    main()
