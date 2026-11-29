#!/usr/bin/env python3
"""v3 Johto core map/script generator: Pokemon Centers, Marts, Dept Store elevator, the 8 gyms.
Idempotent only against a clean tree: `git checkout -- data/maps data/layouts src/data/heal_locations.json` first.
Run from anywhere with python3 -B."""
import json, os, re, struct, sys, glob, collections
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
FRL = os.path.dirname(ROOT)                      # .../FireRed Legacy
HNS = FRL + "/pokemonHnS/data/maps"
DROPPED = json.load(open(FRL + "/hns_johto/dropped_scripts.json"))
sys.path.insert(0, HERE)
import jcore_reach as R

report = []

def mp(name, f="map.json"):
    return "%s/data/maps/%s/%s" % (ROOT, name, f)

def jload(p):
    return json.load(open(p))

def jsave(p, d):
    with open(p, "w") as f:
        json.dump(d, f, indent=2)
        f.write("\n")

def write(p, s):
    with open(p, "w") as f:
        f.write(s)

# --------------------------------------------------------------------------- texts from HnS
_text_cache = {}
def hns_text_blocks(mapname):
    if mapname in _text_cache:
        return _text_cache[mapname]
    out = {}
    cur = None
    for line in open("%s/%s/scripts.inc" % (HNS, mapname), encoding="utf-8"):
        l = line.rstrip("\n")
        m = re.match(r"^(\w+)::?\s*$", l)
        if m:
            cur = m.group(1); out[cur] = []; continue
        if cur is not None:
            if re.match(r"^\s*\.string\b", l):
                out[cur].append("\t" + l.strip())
            elif l.strip() == "" or l.lstrip().startswith("@"):
                continue
            else:
                cur = None
    _text_cache[mapname] = {k: v for k, v in out.items() if v}
    return _text_cache[mapname]

def text_def(label, sources):
    for s in sources:
        b = hns_text_blocks(s)
        if label in b:
            return "%s:\n%s\n" % (label, "\n".join(b[label]))
    raise SystemExit("HnS text %s not found in %s" % (label, sources))

# --------------------------------------------------------------------------- sprite maps
SPRITE = json.load(open(FRL + "/hns_johto/sprite_map.json"))["table"]
SPRITE_FIX = {
    "OBJ_EVENT_GFX_CHANNELER": "OBJ_EVENT_GFX_CHANNELER", "OBJ_EVENT_GFX_OLD_WOMAN": "OBJ_EVENT_GFX_OLD_WOMAN",
    "OBJ_EVENT_GFX_GIRL_1": "OBJ_EVENT_GFX_LASS", "OBJ_EVENT_GFX_ATTENDANT_M": "OBJ_EVENT_GFX_SCIENTIST",
    "OBJ_EVENT_GFX_FALKNER": "OBJ_EVENT_GFX_JOHTO_FALKNER", "OBJ_EVENT_GFX_BUGSY": "OBJ_EVENT_GFX_JOHTO_BUGSY",
    "OBJ_EVENT_GFX_WHITNEY": "OBJ_EVENT_GFX_JOHTO_WHITNEY", "OBJ_EVENT_GFX_MORTY": "OBJ_EVENT_GFX_JOHTO_MORTY",
    "OBJ_EVENT_GFX_CHUCK": "OBJ_EVENT_GFX_JOHTO_CHUCK", "OBJ_EVENT_GFX_JASMINE": "OBJ_EVENT_GFX_JOHTO_JASMINE",
    "OBJ_EVENT_GFX_PRYCE": "OBJ_EVENT_GFX_JOHTO_PRYCE", "OBJ_EVENT_GFX_CLAIR": "OBJ_EVENT_GFX_JOHTO_CLAIR",
    "OBJ_EVENT_GFX_NURSE": "OBJ_EVENT_GFX_NURSE", "OBJ_EVENT_GFX_CLERK": "OBJ_EVENT_GFX_CLERK",
}
def fr_gfx(g):
    return SPRITE_FIX.get(g) or SPRITE.get(g) or g

def obj(gfx, x, y, script, movement="MOVEMENT_TYPE_FACE_DOWN", rx=0, ry=0, trainer=False, sight=0, local_id=None):
    o = collections.OrderedDict()
    if local_id:
        o["local_id"] = local_id
    o["graphics_id"] = gfx
    o["x"] = x; o["y"] = y; o["elevation"] = 0
    o["movement_type"] = movement
    o["movement_range_x"] = rx; o["movement_range_y"] = ry
    o["trainer_type"] = "TRAINER_TYPE_NORMAL" if trainer else "TRAINER_TYPE_NONE"
    o["trainer_sight_or_berry_tree_id"] = str(sight)
    o["script"] = script
    o["flag"] = "0"
    return o

def add_objects(mapname, objs):
    p = mp(mapname); d = jload(p)
    d["object_events"] = d["object_events"] + objs
    jsave(p, d)

def plain_scripts(mapname):
    s = open(mp(mapname, "scripts.inc")).read()
    return s

# --------------------------------------------------------------------------- 1. Pokemon Centers
CENTERS = [
    ("CherrygroveCity_PokemonCenter", "CHERRYGROVE", "MAP_CHERRYGROVE_CITY", 47, 7),
    ("VioletCity_PokemonCenter", "VIOLET", "MAP_VIOLET_CITY", 39, 45),
    ("AzaleaTown_PokemonCenter", "AZALEA", "MAP_AZALEA_TOWN", 31, 15),
    ("GoldenrodCity_PokemonCenter", "GOLDENROD", "MAP_GOLDENROD_CITY", 28, 36),
    ("EcruteakCity_PokemonCenter", "ECRUTEAK", "MAP_ECRUTEAK_CITY", 39, 47),
    ("OlivineCity_PokemonCenter", "OLIVINE", "MAP_OLIVINE_CITY", 15, 43),
    ("CianwoodPokecenter", "CIANWOOD", "MAP_CIANWOOD_CITY", 31, 45),
    ("MahoganyTown_PokemonCenter", "MAHOGANY", "MAP_MAHOGANYTOWN", 21, 19),
    ("BlackthornCity_PokemonCenter", "BLACKTHORN", "MAP_BLACKTHORN_CITY", 27, 48),
    ("Route32_PokemonCenter", "ROUTE32", "MAP_ROUTE32", 25, 84),
    ("MtSilver_PokemonCenter", "MT_SILVER", "MAP_MT_SILVER_OUTSIDE", 25, 14),
]

def do_centers():
    heal = jload(ROOT + "/src/data/heal_locations.json")
    for (name, key, outdoor, wx, wy) in CENTERS:
        lid = "LOCALID_JOHTO_%s_NURSE" % key
        add_objects(name, [obj("OBJ_EVENT_GFX_NURSE", 7, 2, name + "_EventScript_Nurse", "MOVEMENT_TYPE_FACE_DOWN", local_id=lid)])
        s = plain_scripts(name)
        head = "%s_MapScripts::\n\t.byte 0\n" % name
        assert s.startswith(head), name
        new = ("%s_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, %s_OnTransition\n\t.byte 0\n\n"
               "%s_OnTransition::\n\tsetrespawn HEAL_LOCATION_JOHTO_%s\n\tend\n\n"
               "%s_EventScript_Nurse::\n\tlock\n\tfaceplayer\n\tcall EventScript_PkmnCenterNurse\n\trelease\n\tend\n") % (name, name, name, key, name)
        write(mp(name, "scripts.inc"), new + s[len(head):])
        heal["heal_locations"].append(collections.OrderedDict([
            ("id", "HEAL_LOCATION_JOHTO_" + key), ("map", outdoor), ("x", wx), ("y", wy + 1),
            ("respawn_map", jload(mp(name))["id"]), ("respawn_npc", lid)]))
    jsave(ROOT + "/src/data/heal_locations.json", heal)
    report.append("centers: %d nurses + heal locations" % len(CENTERS))

# --------------------------------------------------------------------------- 2. Marts
CL_MARTS = {}
def parse_cl_marts():
    cur = None
    for l in open(os.path.expanduser("~/Pokemon Legacy Sources/Pokemon_Crystal_Legacy/data/items/marts.asm")):
        l = l.split(";")[0].strip()
        m = re.match(r"(\w+):$", l)
        if m:
            cur = m.group(1); CL_MARTS[cur] = []; continue
        m = re.match(r"db (\w+)$", l)
        if cur and m and m.group(1) != "-1" and not re.match(r"^\d+$", m.group(1)):
            CL_MARTS[cur].append(m.group(1))

ITEM_FR = {
    "POTION": "POTION", "SUPER_POTION": "SUPER_POTION", "HYPER_POTION": "HYPER_POTION", "ANTIDOTE": "ANTIDOTE",
    "PARLYZ_HEAL": "PARALYZE_HEAL", "AWAKENING": "AWAKENING", "BURN_HEAL": "BURN_HEAL", "ICE_HEAL": "ICE_HEAL",
    "FULL_HEAL": "FULL_HEAL", "REVIVE": "REVIVE", "POKE_BALL": "POKE_BALL", "GREAT_BALL": "GREAT_BALL",
    "ULTRA_BALL": "ULTRA_BALL", "REPEL": "REPEL", "SUPER_REPEL": "SUPER_REPEL", "MAX_REPEL": "MAX_REPEL",
    "ESCAPE_ROPE": "ESCAPE_ROPE", "POKE_DOLL": "POKE_DOLL", "CHARCOAL": "CHARCOAL", "BERRY_JUICE": "BERRY_JUICE",
    "ETHER": "ETHER", "ENERGYPOWDER": "ENERGY_POWDER", "ENERGY_ROOT": "ENERGY_ROOT", "HEAL_POWDER": "HEAL_POWDER",
    "REVIVAL_HERB": "REVIVAL_HERB", "WATER_STONE": "WATER_STONE", "FIRE_STONE": "FIRE_STONE", "LEAF_STONE": "LEAF_STONE",
    "THUNDERSTONE": "THUNDER_STONE", "SUN_STONE": "SUN_STONE", "MOON_STONE": "MOON_STONE",
    "X_SPEED": "X_SPEED", "X_SPECIAL": "X_SPECIAL", "X_DEFEND": "X_DEFEND", "X_ATTACK": "X_ATTACK",
    "DIRE_HIT": "DIRE_HIT", "GUARD_SPEC": "GUARD_SPEC", "X_ACCURACY": "X_ACCURACY",
    "PROTEIN": "PROTEIN", "IRON": "IRON", "CARBOS": "CARBOS", "CALCIUM": "CALCIUM", "HP_UP": "HP_UP",
    "FLOWER_MAIL": "ORANGE_MAIL", "SURF_MAIL": "ORANGE_MAIL",
    # TMs: Gen 2 TMs that FR lacks -> nearest Gen 3 TM
    "TM_THUNDERPUNCH": "TM34", "TM_FIRE_PUNCH": "TM35", "TM_ICE_PUNCH": "TM13", "TM_HEADBUTT": "TM31",
    "TM_ROCK_SMASH": "TM39", "TM_SLUDGE_BOMB": "TM36", "TM_STEEL_WING": "TM47", "TM_THIEF": "TM46",
    "TM_PSYCH_UP": "TM04", "TM_RAIN_DANCE": "TM18", "TM_SUNNY_DAY": "TM11",
}
SUBST = {"PARLYZ_HEAL": "PARALYZE_HEAL", "ENERGYPOWDER": "ENERGY_POWDER", "THUNDERSTONE": "THUNDER_STONE",
         "FLOWER_MAIL": "ORANGE_MAIL (FR only has ORANGE MAIL)", "SURF_MAIL": "ORANGE_MAIL (FR only has ORANGE MAIL)",
         "TM_THUNDERPUNCH": "TM34 SHOCK WAVE", "TM_FIRE_PUNCH": "TM35 FLAMETHROWER", "TM_ICE_PUNCH": "TM13 ICE BEAM",
         "TM_HEADBUTT": "TM31 BRICK BREAK", "TM_ROCK_SMASH": "TM39 ROCK TOMB", "TM_SLUDGE_BOMB": "TM36 SLUDGE BOMB (same)",
         "TM_STEEL_WING": "TM47 STEEL WING (same)", "TM_THIEF": "TM46 THIEF (same)", "TM_PSYCH_UP": "TM04 CALM MIND",
         "TM_RAIN_DANCE": "TM18 RAIN DANCE (same)", "TM_SUNNY_DAY": "TM11 SUNNY DAY (same)"}
ITEMS_H = open(ROOT + "/include/constants/items.h").read()
mart_subst = []

def fr_items(cl_list, who):
    out = []
    for c in cl_list:
        if c not in ITEM_FR:
            raise SystemExit("no FR item for CL %s (%s)" % (c, who))
        fr = ITEM_FR[c]
        if not re.search(r"#define ITEM_%s\s" % fr, ITEMS_H):
            raise SystemExit("FR has no ITEM_%s (%s)" % (fr, who))
        if c in SUBST and "(same)" not in SUBST[c]:
            mart_subst.append("- %s: CL %s -> FR ITEM_%s [%s]" % (who, c, fr, SUBST[c]))
        if "ITEM_" + fr not in out:
            out.append("ITEM_" + fr)
    return out

CLERK_OBJ = lambda name: obj("OBJ_EVENT_GFX_CLERK", 2, 3, name + "_EventScript_Clerk", "MOVEMENT_TYPE_FACE_RIGHT")

def mart_script(name, label, items):
    body = "%s_MapScripts::\n\t.byte 0\n\n%s_EventScript_Clerk::\n\tgoto_if_questlog EventScript_ReleaseEnd\n\tlock\n\tfaceplayer\n\tmessage Text_MayIHelpYou\n\twaitmessage\n\tpokemart %s_Items\n\tmsgbox Text_PleaseComeAgain\n\trelease\n\tend\n\n\t.align 2\n%s_Items::\n" % (name, name, name, name)
    body += "".join("\t.2byte %s\n" % i for i in items) + "\t.2byte ITEM_NONE\n\trelease\n\tend\n"
    return body

def append_mart(name, items):
    s = plain_scripts(name)
    head = "%s_MapScripts::\n\t.byte 0\n" % name
    assert s.startswith(head), name
    body = mart_script(name, "", items).split("\n\n", 1)[1]
    write(mp(name, "scripts.inc"), s.rstrip("\n") + "\n\n" + body)

def do_marts():
    parse_cl_marts()
    marts = [
        ("CherrygroveCity_Mart", "MartCherrygroveDex"), ("VioletCity_Mart", "MartViolet"),
        ("AzaleaTown_Mart", "MartAzalea"), ("EcruteakCity_Mart", "MartEcruteak"),
        ("OlivineCity_Mart", "MartOlivine"), ("BlackthornCity_Mart", "MartBlackthorn"),
    ]
    for name, cl in marts:
        items = fr_items(CL_MARTS[cl], name)
        append_mart(name, items)
        add_objects(name, [CLERK_OBJ(name)])
    # Goldenrod Dept Store counters: HnS places one clerk per floor 2F..5F. CL has two stocks on 2F and four on 5F:
    # 2F = both CL 2F stocks merged; 5F = CL's final (all five TMs) stock.
    dept = [
        ("GoldenrodCity_DepartmentStore_2F", ("MartGoldenrod2F1", "MartGoldenrod2F2"), (14, 11)),
        ("GoldenrodCity_DepartmentStore_3F", ("MartGoldenrod3F",), (15, 5)),
        ("GoldenrodCity_DepartmentStore_4F", ("MartGoldenrod4F",), (24, 11)),
        ("GoldenrodCity_DepartmentStore_5F", ("MartGoldenrod5F4",), (17, 11)),
    ]
    for name, cls, (x, y) in dept:
        items = fr_items([i for c in cls for i in CL_MARTS[c]], name)
        raw = [o for o in DROPPED[name]["objects"] if o["gfx"].endswith("CLERK")][0]["raw"]
        add_objects(name, [obj("OBJ_EVENT_GFX_CLERK", x, y, name + "_EventScript_Clerk", raw["movement_type"])])
        base = plain_scripts(name)
        marts_inc = mart_script(name, "", items)
        # strip the MapScripts header (the elevator pass rewrites it)
        marts_inc = marts_inc.split("\n\n", 1)[1]
        write(mp(name, "scripts.inc"), base.rstrip("\n") + "\n\n" + marts_inc)
    # Cianwood Pharmacy
    items = fr_items(CL_MARTS["MartCianwood"], "CianwoodShop")  # LEFTOVERS moved to the Olivine Cafe clerk (hand-added; see V3 checklist)
    name = "CianwoodShop"
    append_mart(name, items)
    raw = DROPPED[name]["objects"][0]
    add_objects(name, [obj(fr_gfx(raw["gfx"]), raw["x"], raw["y"], name + "_EventScript_Clerk", raw["raw"]["movement_type"])])
    report.append("marts: 6 town marts, 4 dept store counters, Cianwood pharmacy (+LEFTOVERS)")

# --------------------------------------------------------------------------- 3. Dept store elevator
FLOORS = [  # (map, floor index into sFloorNamePointers, trigger tile)
    ("GoldenrodCity_DepartmentStoreBasement", 3, (10, 7), (10, 5)),
    ("GoldenrodCity_DepartmentStore_1F", 4, (9, 5), (9, 3)),
    ("GoldenrodCity_DepartmentStore_2F", 5, (9, 5), (9, 3)),
    ("GoldenrodCity_DepartmentStore_3F", 6, (9, 5), (9, 3)),
    ("GoldenrodCity_DepartmentStore_4F", 7, (9, 5), (9, 3)),
    ("GoldenrodCity_DepartmentStore_5F", 8, (9, 5), (9, 3)),
    ("GoldenrodCity_DepartmentStore_6F", 9, (9, 5), (9, 3)),
]
DEST = {  # menu row (top to bottom) -> (map const, x, y)
    0: ("MAP_GOLDENROD_CITY_DEPARTMENT_STORE_6F", 9, 3), 1: ("MAP_GOLDENROD_CITY_DEPARTMENT_STORE_5F", 9, 3),
    2: ("MAP_GOLDENROD_CITY_DEPARTMENT_STORE_4F", 9, 3), 3: ("MAP_GOLDENROD_CITY_DEPARTMENT_STORE_3F", 9, 3),
    4: ("MAP_GOLDENROD_CITY_DEPARTMENT_STORE_2F", 9, 3), 5: ("MAP_GOLDENROD_CITY_DEPARTMENT_STORE_1F", 9, 3),
    6: ("MAP_GOLDENROD_CITY_DEPARTMENT_STORE_BASEMENT", 10, 5),
}

def do_elevator():
    shared = ["GoldenrodDeptElevator_EventScript_Ride::",
              "\tlockall",
              "\tapplymovement OBJ_EVENT_ID_PLAYER, GoldenrodDeptElevator_Movement_WalkIn",
              "\twaitmovement 0",
              "\tspecial DrawElevatorCurrentFloorWindow",
              "\tmessage GoldenrodDeptElevator_Text_WhichFloor",
              "\twaitmessage",
              "\tswitch VAR_0x8004"]
    for i in range(7):
        shared.append("\tcase %d, GoldenrodDeptElevator_EventScript_Cursor%d" % (i, i))
    shared += ["\tend", ""]
    for i in range(7):
        shared += ["GoldenrodDeptElevator_EventScript_Cursor%d::" % i,
                   "\tmultichoicedefault 0, 0, MULTICHOICE_GOLDENROD_ELEVATOR, %d, FALSE" % i,
                   "\tgoto GoldenrodDeptElevator_EventScript_Choose", "\tend", ""]
    shared += ["GoldenrodDeptElevator_EventScript_Choose::", "\tswitch VAR_RESULT"]
    for i in range(7):
        shared.append("\tcase %d, GoldenrodDeptElevator_EventScript_To%d" % (i, i))
    shared += ["\tcase 7, GoldenrodDeptElevator_EventScript_Cancel",
               "\tcase SCR_MENU_CANCEL, GoldenrodDeptElevator_EventScript_Cancel",
               "\tgoto GoldenrodDeptElevator_EventScript_Cancel", "\tend", ""]
    for i in range(7):
        m, x, y = DEST[i]
        shared += ["GoldenrodDeptElevator_EventScript_To%d::" % i,
                   "\tcopyvar VAR_0x8006, VAR_0x8005",       # (kept for symmetry with FR's AnimateElevator args)
                   "\tspecial CloseElevatorCurrentFloorWindow",
                   "\tclosemessage",
                   "\tplayse SE_ELEVATOR",
                   "\tfadescreen FADE_TO_BLACK",
                   "\twaitse",
                   "\tsetvar VAR_JOHTO_ELEVATOR, 1",
                   "\twarp %s, 255, %d, %d" % (m, x, y),
                   "\twaitstate", "\tend", ""]
    shared += ["GoldenrodDeptElevator_EventScript_Cancel::",
               "\tspecial CloseElevatorCurrentFloorWindow",
               "\tclosemessage",
               "\tapplymovement OBJ_EVENT_ID_PLAYER, GoldenrodDeptElevator_Movement_WalkOut",
               "\twaitmovement 0",
               "\treleaseall", "\tend", "",
               "GoldenrodDeptElevator_EventScript_StepOut::",
               "\tlockall",
               "\tapplymovement OBJ_EVENT_ID_PLAYER, GoldenrodDeptElevator_Movement_WalkOut3",
               "\twaitmovement 0",
               "\tsetvar VAR_JOHTO_ELEVATOR, 0",
               "\treleaseall", "\tend", "",
               "\t.align 2",
               "GoldenrodDeptElevator_Movement_WalkIn:", "\twalk_up", "\twalk_up", "\tstep_end", "",
               "GoldenrodDeptElevator_Movement_WalkOut:", "\twalk_down", "\twalk_down", "\tstep_end", "",
               "GoldenrodDeptElevator_Movement_WalkOut3:", "\twalk_down", "\twalk_down", "\twalk_down", "\tstep_end", "",
               "GoldenrodDeptElevator_Text_WhichFloor:",
               "\t.string \"Which floor?$\"", ""]
    shared += ["JohtoCore_Text_NoRoomForTM:", "\t.string \"Your BAG is full.\\n\"", "\t.string \"Make room, then talk to me again\\l\"", "\t.string \"and I'll give you the TM.$\"", ""]
    write(ROOT + "/data/scripts/johto_dept_elevator.inc", "\n".join(shared))
    for (name, fidx, (tx, ty), _) in FLOORS:
        label = name + "_EventScript_Elevator"
        p = mp(name); d = jload(p)
        d["coord_events"].append(collections.OrderedDict([("type", "trigger"), ("x", tx), ("y", ty), ("elevation", 0),
                                 ("var", "VAR_TEMP_0"), ("var_value", "0"), ("script", label)]))
        jsave(p, d)
        s = plain_scripts(name)
        cur_row = 9 - fidx           # menu row of the current floor
        head = "%s_MapScripts::\n\t.byte 0\n" % name
        assert s.startswith(head), name
        new = ("%s_MapScripts::\n\tmap_script MAP_SCRIPT_ON_FRAME_TABLE, %s_OnFrame\n\t.byte 0\n\n"
               "%s_OnFrame::\n\tmap_script_2 VAR_JOHTO_ELEVATOR, 1, GoldenrodDeptElevator_EventScript_StepOut\n\t.2byte 0\n\n"
               "%s::\n\tsetvar VAR_0x8004, %d\n\tsetvar VAR_0x8005, %d\n\tgoto GoldenrodDeptElevator_EventScript_Ride\n\tend\n") % (
               name, name, name, label, cur_row, fidx)
        write(mp(name, "scripts.inc"), new + s[len(head):])
    report.append("elevator: 7 floors (B1F-6F), menu MULTICHOICE_GOLDENROD_ELEVATOR")

# --------------------------------------------------------------------------- 4. Gyms
BADGE_TM = {  # badge -> (TM item, flag suffix)
}
LEADERS = {
    "VioletCity_Gym": dict(key="FALKNER", badge="ZEPHYR", badgename="ZEPHYRBADGE", city="VIOLET", tm="ITEM_TM32",
        src=["VioletCity_Gym"], intro="VioletGym_Text_Falkner_Intro", loss="VioletGym_Text_Falkner_WinLoss",
        recv="VioletGym_Text_ReceivedZephyrBadge", tmtext="VioletGym_Text_Falkner_TMExplain", after="VioletGym_Text_Falkner_AfterFight"),
    "AzaleaTown_Gym": dict(key="BUGSY", badge="HIVE", badgename="HIVEBADGE", city="AZALEA", tm="ITEM_TM09",
        src=["AzaleaTown_Gym"], intro="AzaleaTown_Gym_Text_BugsyIntro", loss="AzaleaTown_Gym_Text_BugsyBeaten",
        recv="AzaleaTown_Gym_Text_ReceivedHiveBadge", tmtext="AzaleaTown_Gym_Text_FuryCutterSpeech", after="AzaleaTown_Gym_Text_BugsyAdvice"),
    "GoldenrodCity_Gym": dict(key="WHITNEY", badge="PLAIN", badgename="PLAINBADGE", city="GOLDENROD", tm="ITEM_TM45",
        src=["GoldenrodCity_Gym"], intro="GoldenrodCity_Gym_Text_WhitneyBefore", loss="GoldenrodCity_Gym_Text_WhitneyShouldntBeSoSerious",
        mid=["GoldenrodCity_Gym_Text_WhitneyYouMeanie"], recv="GoldenrodCity_Gym_Text_PlayerReceivedPlainBadge",
        tmtext="GoldenrodCity_Gym_Text_WhitneyAttract", after="GoldenrodCity_Gym_Text_WhitneyGoodCry"),
    "EcruteakCity_Gym": dict(key="MORTY", badge="FOG", badgename="FOGBADGE", city="ECRUTEAK", tm="ITEM_TM30",
        src=["EcruteakCity_Gym"], intro="MortyIntroText", loss="MortyWinLossText", recv="Text_ReceivedFogBadge",
        tmtext="MortyText_ShadowBallSpeech", after="MortyFightDoneText"),
    "CianwoodGym": dict(key="CHUCK", badge="STORM", badgename="STORMBADGE", city="CIANWOOD", tm="ITEM_TM01",
        src=["CianwoodGym"], intro=["CianwoodGym_Text_ChuckIntro1", "CianwoodGym_Text_ChuckIntro3"], loss="CianwoodGym_Text_ChuckLoss",
        recv="CianwoodGym_Text_GetStormBadge", tmtext="CianwoodGym_Text_ChuckTMSpeech", after="CianwoodGym_Text_ChuckAfter"),
    "OlivineCity_Gym": dict(key="JASMINE", badge="MINERAL", badgename="MINERALBADGE", city="OLIVINE", tm="ITEM_TM23",
        src=["OlivineCity_Gym"], intro="JohtoCore_Text_JasmineIntro", loss="OlivineCity_Gym_Text_JasmineBetterTrainer",
        recv="OlivineCity_Gym_Text_ReceivedMineralBadge", tmtext="OlivineCity_Gym_Text_JasmineIronTailSpeech", after="OlivineCity_Gym_Text_JasmineGoodLuck"),
    "MahoganyTown_Gym": dict(key="PRYCE", badge="GLACIER", badgename="GLACIERBADGE", city="MAHOGANY", tm="ITEM_TM07",
        src=["MahoganyTown_Gym"], intro="MahoganyTown_Gym_Text_PryceIntro", loss="MahoganyTown_Gym_Text_PryceImpressed",
        recv="MahoganyTown_Gym_Text_ReceivedBadge", tmtext="MahoganyTown_Gym_Text_HailSpeech", after="MahoganyTown_Gym_Text_CherishPokemon"),
    "BlackthornCity_Gym": dict(key="CLAIR", badge="RISING", badgename="RISINGBADGE", city="BLACKTHORN", tm="ITEM_TM02",
        src=["BlackthornCity_Gym", "DragonsDen_Shrine", "DragonsDen_Cavern"], intro="BlackthornGym_Text_ClairIntroText",
        loss="BlackthornGym_Text_ClairWinText", mid=["DragonsDen_Shrine_Text_HereRisingBadge"],
        recv="DragonsDen_Shrine_Text_PlayerReceivedRisingBadge", tmtext="DragonsDen_Cavern_Text_ClairDescribeDragonclaw",
        after="BlackthornGym_Text_ClairText_League"),
}
TM_NAMES = {"ITEM_TM32": "DOUBLE TEAM", "ITEM_TM09": "BULLET SEED", "ITEM_TM45": "ATTRACT", "ITEM_TM30": "SHADOW BALL",
            "ITEM_TM01": "FOCUS PUNCH", "ITEM_TM23": "IRON TAIL", "ITEM_TM07": "HAIL", "ITEM_TM02": "DRAGON CLAW"}
GYM_CITY_NAME = {"VIOLET": "VIOLET", "AZALEA": "AZALEA", "GOLDENROD": "GOLDENROD", "ECRUTEAK": "ECRUTEAK", "CIANWOOD": "CIANWOOD",
                 "OLIVINE": "OLIVINE", "MAHOGANY": "MAHOGANY", "BLACKTHORN": "BLACKTHORN"}
NEW_TEXTS = {
    "JohtoCore_Text_JasmineIntro": ("\t.string \"…Welcome to the OLIVINE GYM.\\p\"\n\t.string \"I am JASMINE, a GYM LEADER.\\n\"\n"
        "\t.string \"I use the STEEL type.\\p\"\n\t.string \"…Do you know about the STEEL type?\\p\"\n"
        "\t.string \"It's a type that was only recently\\n\"\n\t.string \"discovered.\\p\"\n\t.string \"…Um… May I begin?$\""),
    "JohtoCore_Text_NotEnoughMons": "\t.string \"You need two POKéMON to battle us!$\"",
}
SMALL_FIX_TRAINER_SIGHT = {}
# trainer objects that stay out (puzzle-only helpers / gym guides)
GYM_PATCH = {
    "AzaleaTown_Gym": dict(bbox=(4, 1, 20, 45)),
    "BlackthornCity_Gym": dict(bbox=(10, 5, 30, 58)),
}
twin_done = set()

def gym_trainer_objects(gym, sources):
    objs, scripts, texts = [], [], []
    for o in DROPPED[gym]["objects"]:
        tb = [c for c in o["commands"] if re.match(r"trainerbattle_(single|double)", c)]
        if not tb:
            continue
        cmd = tb[0]
        m = re.match(r"trainerbattle_(single|double)\s+TRAINER_(\w+)[ ,]+(\w+),\s*(\w+)(?:,\s*(\w+))?", cmd)
        kind, hn, seen, beaten, notenough = m.groups()
        key = hn
        after = [c for c in o["commands"] if c.startswith("msgbox")][0].split()[1].rstrip(",")
        raw = o["raw"]
        label = "%s_EventScript_%s" % (gym, key.title().replace("_", ""))
        if key == "AMY_AND_MAY":
            label += "A" if (o["x"], o["y"]) == (5, 26) else "B"
        objs.append(obj(fr_gfx(o["gfx"]), o["x"], o["y"], label, raw["movement_type"], raw["movement_range_x"], raw["movement_range_y"],
                        trainer=True, sight=raw["trainer_sight_or_berry_tree_id"]))
        if kind == "single":
            scripts.append("%s::\n\ttrainerbattle_single TRAINER_JGYM_%s, %s, %s\n\tmsgbox %s, MSGBOX_AUTOCLOSE\n\tend\n" % (label, key, seen, beaten, after))
        else:
            scripts.append("%s::\n\ttrainerbattle_double TRAINER_JGYM_%s, %s, %s, JohtoCore_Text_NotEnoughMons\n\tmsgbox %s, MSGBOX_AUTOCLOSE\n\tend\n" % (label, key, seen, beaten, after))
        for t in (seen, beaten, after):
            if t not in [x.split(":")[0] for x in texts]:
                texts.append(text_def(t, sources))
    return objs, scripts, texts

def do_gyms():
    for gym, L in LEADERS.items():
        key, badge = L["key"], L["badge"]
        lead = [o for o in DROPPED[gym]["objects"] if key in o["gfx"]][0]
        sources = L["src"]
        label = "%s_EventScript_%s" % (gym, key.title())
        tobjs, tscripts, ttexts = gym_trainer_objects(gym, sources)
        leader_obj = obj(fr_gfx(lead["gfx"]), lead["x"], lead["y"], label, "MOVEMENT_TYPE_FACE_DOWN")
        intro = L["intro"] if isinstance(L["intro"], list) else [L["intro"]]
        s = []
        s.append("%s_MapScripts::\n\t.byte 0\n" % gym)
        s.append("%s::\n" % label + "".join("\tmsgbox %s, MSGBOX_DEFAULT\n" % t for t in intro[:-1]) +
                 "\ttrainerbattle_single TRAINER_JOHTO_LEADER_%s, %s, %s, %s_EventScript_Defeated, NO_MUSIC\n" % (key, intro[-1], L["loss"], gym) +
                 "\tgoto_if_unset FLAG_JOHTO_GOT_TM_%s, %s_EventScript_GiveTM\n" % (badge, gym) +
                 "\tmsgbox %s\n\trelease\n\tend\n" % L["after"])
        defeated = "%s_EventScript_Defeated::\n" % gym
        for t in L.get("mid", []):
            defeated += "\tmsgbox %s\n" % t
        defeated += ("\tmessage %s\n\twaitmessage\n\tplayfanfare MUS_OBTAIN_BADGE\n\twaitfanfare\n"
                     "\tmsgbox JohtoCore_Text_%sBadgeSpeech\n\tsetflag FLAG_BADGE_JOHTO_%s\n"
                     "\tgoto %s_EventScript_GiveTM\n\tend\n") % (L["recv"], badge.title(), badge, gym)
        s.append(defeated)
        tmname = TM_NAMES[L["tm"]]
        s.append("%s_EventScript_GiveTM::\n\tcheckitemspace %s\n\tgoto_if_eq VAR_RESULT, FALSE, %s_EventScript_NoRoomForTM\n"
                 "\tgiveitem_msg JohtoCore_Text_ReceivedTM%s, %s\n\tsetflag FLAG_JOHTO_GOT_TM_%s\n\tmsgbox %s\n\trelease\n\tend\n" % (
                     gym, L["tm"], gym, badge.title(), L["tm"], badge, L["tmtext"]))
        s.append("%s_EventScript_NoRoomForTM::\n\tmsgbox JohtoCore_Text_NoRoomForTM\n\trelease\n\tend\n" % gym)
        s += tscripts
        # texts
        txt = []
        needed = list(intro) + [L["loss"], L["recv"], L["tmtext"], L["after"]] + L.get("mid", [])
        for t in needed:
            if t in NEW_TEXTS:
                continue
            txt.append(text_def(t, sources))
        for t in L["intro"] if isinstance(L["intro"], list) else [L["intro"]]:
            pass
        for name, body in NEW_TEXTS.items():
            if name in needed or (name == "JohtoCore_Text_NotEnoughMons" and gym == "AzaleaTown_Gym"):
                txt.append("%s:\n%s\n" % (name, body))
        txt.append("JohtoCore_Text_%sBadgeSpeech:\n\t.string \"That's the %s, proof that you\\n\"\n\t.string \"beat the %s GYM.\\p\"\n\t.string \"I also want you to have this.$\"\n" % (badge.title(), L["badgename"], GYM_CITY_NAME[L["city"]]))
        txt.append("JohtoCore_Text_ReceivedTM%s:\n\t.string \"{PLAYER} received %s!$\"\n" % (badge.title(), "TM" + L["tm"][-2:] + " " + tmname))
        txt += ttexts
        # Whitney's mid text 2 etc handled in mid
        body = "\n".join(s) + "\n" + "\n".join(txt)
        # duplicate text labels (same label requested twice) -> dedupe
        seen_lbl = set(); out_blocks = []
        for blk in body.split("\n\n"):
            m = re.match(r"^(\w+):\n\t\.string", blk)
            if m:
                if m.group(1) in seen_lbl:
                    continue
                seen_lbl.add(m.group(1))
            out_blocks.append(blk)
        write(mp(gym, "scripts.inc"), "\n\n".join(out_blocks))
        p = mp(gym); d = jload(p)
        d["object_events"] = d["object_events"] + [leader_obj] + tobjs
        # Ecruteak: invisible floor -> remove the 106 fall warps (floor is traversable)
        if gym == "EcruteakCity_Gym":
            n = len(d["warp_events"]) - 1
            d["warp_events"] = d["warp_events"][:1]
            report.append("Ecruteak: removed %d fall warps (invisible-floor puzzle)" % n)
        jsave(p, d)
        # layout patches for gates
        if gym in GYM_PATCH:
            patch_gates(gym, lead, d)

def patch_gates(gym, lead, d):
    start = (d["warp_events"][0]["x"], d["warp_events"][0]["y"])
    goal = {(lead["x"] + dx, lead["y"] + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))}
    walls, path, grid = R.min_wall_path(gym, start, goal, bbox=GYM_PATCH[gym]["bbox"])
    lay = [l for l in jload(ROOT + "/data/layouts/layouts.json")["layouts"] if l.get("id") == d["layout"]][0]
    binp = ROOT + "/" + lay["blockdata_filepath"]
    b = bytearray(open(binp, "rb").read()); w = lay["width"]
    prev = {path[i]: (path[i - 1] if i else start) for i in range(len(path))}
    for (x, y) in walls:
        src = prev[(x, y)]
        v = struct.unpack_from("<H", b, (src[1] * w + src[0]) * 2)[0]
        struct.pack_into("<H", b, (y * w + x) * 2, v)
    open(binp, "wb").write(b)
    report.append("%s: opened %d gate tiles %s" % (gym, len(walls), walls))

def main():
    do_centers(); do_marts(); do_elevator(); do_gyms()
    write(HERE + "/maps_report.md", "# Johto core map generation\n\n" + "\n".join("- " + r for r in report) + "\n\n## Mart substitutions\n\n" + "\n".join(mart_subst) + "\n")
    print("\n".join(report))

main()
