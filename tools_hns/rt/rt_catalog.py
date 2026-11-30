"""Build the list of Johto route/dungeon trainers to restore (objects + trainers + teams). Pure data; no writes."""
import json, os, re, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rt_common as C
norm = C.norm

# HnS class(+pic) -> (FR class, FR pic, CL groups to search, female?)
def class_map(hclass, hpic):
    f = hpic.endswith("_F") or hclass in ("LASS", "PICNICKER", "BEAUTY", "SWIMMER_F", "PARASOL_LADY") or hpic in ("TWINS",)
    M = {
        "BEAUTY": ("BEAUTY", "BEAUTY", ["BeautyGroup"]),
        "BIRD_KEEPER": ("BIRD_KEEPER", "BIRD_KEEPER", ["BirdKeeperGroup"]),
        "BLACK_BELT": ("BLACK_BELT", "BLACK_BELT", ["BlackbeltGroup"]),
        "BUG_CATCHER": ("BUG_CATCHER", "BUG_CATCHER", ["BugCatcherGroup"]),
        "BURGLAR": ("BURGLAR", "BURGLAR", ["BurglarGroup"]),
        "CAMPER": ("CAMPER", "CAMPER", ["CamperGroup"]),
        "COLLECTOR": ("COLLECTOR", "COLLECTOR", ["PokefanMGroup", "GentlemanGroup"]),
        "COOLTRAINER": ("COOLTRAINER", hpic, ["CooltrainerFGroup" if hpic.endswith("_F") else "CooltrainerMGroup"]),
        "DRAGON_TAMER": ("DRAGON_TAMER", "DRAGON_TAMER", ["CooltrainerMGroup"]),
        "EXPERT": ("EXPERT", hpic, ["BlackbeltGroup", "TeacherGroup", "PokefanFGroup"]),
        "FIREBREATHER": ("KINDLER", "KINDLER", ["FirebreatherGroup"]),
        "FISHERMAN": ("FISHERMAN", "FISHERMAN", ["FisherGroup"]),
        "GENTLEMAN": ("GENTLEMAN", "GENTLEMAN", ["GentlemanGroup"]),
        "HEX_MANIAC": ("HEX_MANIAC", "HEX_MANIAC", ["MediumGroup", "SageGroup"]),
        "HIKER": ("HIKER", "HIKER", ["HikerGroup"]),
        "JUGGLER": ("JUGGLER", "JUGGLER", ["JugglerGroup"]),
        "LASS": ("LASS", "LASS", ["LassGroup"]),
        "PARASOL_LADY": ("PARASOL_LADY", "PARASOL_LADY", ["BeautyGroup", "LassGroup", "PokefanFGroup"]),
        "PICNICKER": ("PICNICKER", "PICNICKER", ["PicnickerGroup"]),
        "POKEFAN": ("POKEFAN", hpic, ["PokefanFGroup" if hpic.endswith("_F") else "PokefanMGroup"]),
        "POKEMANIAC": ("POKEMANIAC", "POKEMANIAC", ["PokemaniacGroup"]),
        "POLICEMAN": ("OFFICER", "ENGINEER", ["OfficerGroup"]),
        "PSYCHIC_M": ("PSYCHIC", "PSYCHIC_M", ["PsychicGroup"]),
        "SAGE": ("PSYCHIC", "PSYCHIC_M", ["SageGroup"]),
        "SAILOR": ("SAILOR", "SAILOR", ["SailorGroup"]),
        "SCHOOL_KID": ("SCHOOL_KID", "SCHOOL_KID_M", ["SchoolboyGroup"]),
        "SUPER_NERD": ("SUPER_NERD", "SUPER_NERD", ["SuperNerdGroup"]),
        "SWIMMER_F": ("SWIMMER_F", "SWIMMER_F", ["SwimmerFGroup"]),
        "SWIMMER_M": ("SWIMMER_M", "SWIMMER_M", ["SwimmerMGroup"]),
        "TWINS": ("TWINS", "TWINS", ["TwinsGroup"]),
        "YOUNGSTER": ("YOUNGSTER", "YOUNGSTER", ["YoungsterGroup"]),
        "YOUNG_COUPLE": ("YOUNG_COUPLE", "YOUNG_COUPLE", ["PokefanMGroup"]),
    }
    return M.get(hclass), f

ROCKET_CLASSES = {"TEAM_ROCKET", "ROCKET_ADMIN", "TEAM_ROCKET_ADMIN"}
# whole maps that belong to the Rocket arc (handled by a later job) or are cut
SKIP_MAPS = {
    "GoldenrodCity_RadioTower_2F": "Rocket arc: Radio Tower takeover (later job)",
    "GoldenrodCity_RadioTower_3F": "Rocket arc: Radio Tower takeover (later job)",
    "GoldenrodCity_RadioTower_4F": "Rocket arc: Radio Tower takeover (later job)",
    "GoldenrodCity_RadioTower_5F": "Rocket arc: Radio Tower takeover (later job)",
    "GoldenrodCity_UndergroundStorage": "Rocket arc: Underground warehouse (later job; Card Key is now given at the Tower)",
    "GoldenrodCity_UndergroundSwitches": "Rocket arc: Underground switch rooms (later job)",
    "RocketHideout_B1F": "Skipped area: Mahogany Rocket hideout (blocked by an NPC)",
    "RocketHideout_B2F": "Skipped area: Mahogany Rocket hideout (blocked by an NPC)",
    "RocketHideout_B3F": "Skipped area: Mahogany Rocket hideout (blocked by an NPC)",
    "SlowpokeWell_B1F": "Rocket arc cut by Jason: Slowpoke Well has no Rockets",
    "SlowpokeWell_B2F": "Rocket arc cut by Jason: Slowpoke Well has no Rockets",
}

def map_size(name):
    d = json.load(open(C.ROOT + "/data/maps/%s/map.json" % name))
    lay = [l for l in json.load(open(C.ROOT + "/data/layouts/layouts.json"))["layouts"] if l.get("id") == d["layout"]][0]
    return lay["width"], lay["height"]

def collect():
    """returns (restored: list of dict, skipped: list of dict)"""
    HT = C.parse_hns_trainers()
    CL = C.JC["parse_cl"]()
    keep, skip = [], []
    for mapname in C.DROPPED:
        if not os.path.exists(C.ROOT + "/data/maps/%s/map.json" % mapname):
            continue
        hm = json.load(open(C.HNSMAPS + "/%s/map.json" % mapname))
        w = h = None
        for idx, o in enumerate(hm["object_events"]):
            if o["trainer_type"] == "TRAINER_TYPE_NONE":
                continue
            body = C.hns_labels().get(o["script"], [])
            tb = [l.strip() for l in body if l.strip().startswith("trainerbattle")]
            if not tb:
                skip.append({"map": mapname, "idx": idx, "script": o["script"], "reason": "no trainerbattle in script"}); continue
            m = re.match(r"trainerbattle_(single|double)\s+(TRAINER_\w+)[ ,]+(\w+),\s*(\w+)", tb[0])
            kind, tconst, seen, beaten = m.groups()
            after = next((re.match(r"msgbox\s+(\w+)", l.strip()).group(1) for l in body if l.strip().startswith("msgbox")), None)
            rec = {"map": mapname, "idx": idx, "obj": o, "kind": kind, "hns_trainer": tconst, "seen": seen, "beaten": beaten, "after": after}
            ht = HT.get(tconst)
            if mapname in SKIP_MAPS:
                rec["reason"] = SKIP_MAPS[mapname]; skip.append(rec); continue
            if "Gym" in mapname and mapname != "":
                rec["reason"] = "gym trainer (already done by Johto core)"; skip.append(rec); continue
            if ht is None:
                rec["reason"] = "HnS trainer table row missing"; skip.append(rec); continue
            if ht["class"] in ROCKET_CLASSES:
                rec["reason"] = "Rocket arc (grunt/executive): later job"; skip.append(rec); continue
            if w is None:
                w, h = map_size(mapname)
            if not (0 <= o["x"] < w and 0 <= o["y"] < h):
                rec["reason"] = "duplicate/out-of-bounds copy (HnS keeps the object at y=%d in the connected map instead)" % o["y"]
                skip.append(rec); continue
            rec["ht"] = ht
            keep.append(rec)
    return keep, skip, HT, CL

def find_cl(rec, CL):
    ht = rec["ht"]
    cm, fem = class_map(ht["class"], ht["pic"])
    if cm is None:
        return None, None, "no class map for " + ht["class"]
    key = norm(ht["name"])
    for g in cm[2]:
        for t in CL.get(g, []):
            if norm(t["name"]) == key:
                return g, t, None
    return None, None, "no CL match in %s" % ",".join(cm[2])

if __name__ == "__main__":
    keep, skip, HT, CL = collect()
    print("keep", len(keep), "skip", len(skip))
    c = collections.Counter(r["reason"] for r in skip); print(c)
    nomatch = []
    for r in keep:
        g, t, why = find_cl(r, CL)
        r["cl"] = (g, t)
        if t is None: nomatch.append((r["map"], r["hns_trainer"], r["ht"]["class"], why))
    print("no CL match:", len(nomatch))
    for x in nomatch: print(x)
