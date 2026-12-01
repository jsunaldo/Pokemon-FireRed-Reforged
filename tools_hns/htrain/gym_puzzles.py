"""Per-gym puzzle hooks for gen_gyms.py.
puzzle(map, mapjson) -> (map_script_lines, extra_script_blocks, extra_text_blocks); may mutate the map json.
on_badge(map) -> extra script lines (tab-indented, newline terminated) run when the leader is beaten, after the badge flag.
finish(root) -> writes generated C headers."""
import os, re, sys, json, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import el
import extend_tileset as XT

MT = collections.OrderedDict()      # label -> FR metatile id (all puzzle metatiles used by the C specials / scripts)

def mtile(frmap, labels):
    res = XT.extend(frmap, labels)
    MT.update(res)
    return res

def el_script(label, subs, ids=None):
    """EL script block text with substitutions and EL metatile labels -> FR numeric ids"""
    body = [l for l in el.labels()[label]]
    out = []
    for l in body:
        for a, b in subs:
            l = l.replace(a, b)
        l = re.sub(r"(METATILE_\w+)", lambda m: str((ids or {})[m.group(1)]) if m.group(1) in (ids or {}) else m.group(1), l)
        out.append(l)
    return "%s::\n%s\n" % (label, "\n".join(out).rstrip("\n"))

def add_trigger(d, x, y, script, var="VAR_TEMP_0", val="0", elev=3):
    d["coord_events"].append(collections.OrderedDict([("type", "trigger"), ("x", x), ("y", y), ("elevation", elev), ("var", var), ("var_value", val), ("script", script)]))

# ------------------------------------------------------------------ Mauville: laser barriers + 4 floor switches
MAUV_SUBS = [("VAR_MAUVILLE_GYM_STATE", "VAR_HGYM_STATE"), ("FLAG_MAUVILLE_GYM_BARRIERS_STATE", "FLAG_HGYM_MAUVILLE_ALT"),
             ("FLAG_DEFEATED_MAUVILLE_GYM", "FLAG_BADGE_HOENN_DYNAMO"), ("MauvilleCity_Gym_EventScript_SwitchDoNothing", "MauvilleCity_Gym_EventScript_SwitchDoNothing")]

def mauville(d):
    p = "MauvilleCity_Gym_EventScript_"
    labs = ["METATILE_MauvilleGym_" + x for x in (
        "FloorTile GreenBeamH1_Off GreenBeamH1_On GreenBeamH2_Off GreenBeamH2_On GreenBeamH3_Off GreenBeamH3_On GreenBeamH4_Off GreenBeamH4_On "
        "GreenBeamV1_On GreenBeamV2_On PoleBottom_Off PoleBottom_On PoleTop_Off PoleTop_On PressedSwitch RaisedSwitch RedBeamH1_Off RedBeamH1_On "
        "RedBeamH2_Off RedBeamH2_On RedBeamH3_Off RedBeamH3_On RedBeamH4_Off RedBeamH4_On RedBeamV1_On RedBeamV2_On").split()]
    ids = mtile("MauvilleCity_Gym", labs)
    blocks = []
    blocks.append("MauvilleCity_Gym_OnLoad:\n\tgoto_if_set FLAG_BADGE_HOENN_DYNAMO, %sDeactivatePuzzle\n\tgoto_if_eq VAR_HGYM_STATE, 1, %sSwitch1Pressed\n\tgoto_if_eq VAR_HGYM_STATE, 2, %sSwitch2Pressed\n"
                  "\tgoto_if_eq VAR_HGYM_STATE, 3, %sSwitch3Pressed\n\tgoto_if_eq VAR_HGYM_STATE, 4, %sSwitch4Pressed\n\tgoto %sUpdateBarriers\n\tend\n" % ((p,) * 6))
    for n in ("UpdateBarriers", "SetAltBarriers", "Switch1Pressed", "Switch2Pressed", "Switch3Pressed", "Switch4Pressed", "DeactivatePuzzle",
              "Switch1", "Switch2", "Switch3", "Switch4", "PressFloorSwitch", "SwitchDoNothing", "SetBarriersAltState", "ClearBarriersAltState"):
        blocks.append(el_script(p + n, MAUV_SUBS, ids))
    # no Hoenn story states: drop the FLAG/var plumbing EL-specific lines are already substituted
    for x, y, n in ((4, 12, 2), (3, 9, 3), (0, 15, 1), (8, 9, 4)):
        add_trigger(d, x, y, p + "Switch%d" % n)
    return ["map_script MAP_SCRIPT_ON_LOAD, MauvilleCity_Gym_OnLoad"], ["\n".join(blocks)], []

# ------------------------------------------------------------------ Petalburg: room doors open as the room guards are beaten
def hg_flag(trainer_const):
    """defeated-flag number of a Hoenn trainer (FR const TRAINER_HG_<NAME>)"""
    ids = {m.group(1): int(m.group(2)) for m in re.finditer(r"#define (TRAINER_\w+)\s+(\d+)", open(os.path.join(el.ROOT, "include/constants/opponents_hoenn.h")).read())}
    tid = ids["TRAINER_HG_" + trainer_const[len("TRAINER_"):]]
    return 0x1100 + tid - 768 if tid < 1792 else 0x1500 + tid - 1792

PET_ROOMS = [("RANDALL", "Speed"), ("MARY", "Accuracy"), ("PARKER", "Confusion"), ("ALEXIA", "Defense"), ("GEORGE", "Recovery"), ("JODY", "Strength"), ("BERKE", "OHKO")]
PET_DOORS = ["SpeedRoomDoor", "AccuracyRoomDoor", "ConfusionRoomDoor", "LeftDefenseRoomDoor", "RightDefenseRoomDoor", "RecoveryRoomDoor", "LeftStrengthRoomDoor",
             "RightStrengthRoomDoor", "LeftOHKORoomDoor", "RightOHKORoomDoor", "LeftGymLeadersRoomDoor", "RightGymLeadersRoomDoor"]

def petalburg(d):
    p = "PetalburgCity_Gym_EventScript_"
    ids = mtile("PetalburgCity_Gym", ["METATILE_PetalburgGym_RoomEntrance_Left", "METATILE_PetalburgGym_RoomEntrance_Right"])
    blocks, texts, edits = [], [], []
    for room in ["Entrance"] + [r for _, r in PET_ROOMS]:
        blocks.append(el_script(p + "Set%sRoomDoorMetatiles" % room, [], ids))
    on_load = ["PetalburgCity_Gym_OnLoad:", "\tcall %sSetEntranceRoomDoorMetatiles" % p]
    for t, room in PET_ROOMS:
        on_load.append("\tcall_if_set %d, %sSet%sRoomDoorMetatiles" % (hg_flag("TRAINER_" + t), p, room))
        blocks.append("%sOpen%sRoomDoors::\n\tcall %sSet%sRoomDoorMetatiles\n\tspecial DrawWholeMapView\n\tplayse SE_UNLOCK\n\trelease\n\tend\n" % (p, room, p, room))
        edits.append((r"(trainerbattle_single TRAINER_HG_%s, [^\n]*)\n" % t, r"\1, %sOpen%sRoomDoors\n" % (p, room)))
    on_load += ["\tend\n"]
    blocks.append("\n".join(on_load))
    # door interactions (EL bg events): locked until the guard of the room before it is beaten
    blocks.append("%sDoorLocked::\n\tmsgbox PetalburgCity_Gym_Text_DoorAppearsLocked, MSGBOX_DEFAULT\n\treleaseall\n\tend\n" % p)
    blocks.append("%sEnterRoom::\n\tclosemessage\n\tdelay 30\n\twarpdoor MAP_PETALBURG_CITY_GYM, VAR_0x8008, VAR_0x8009\n\twaitstate\n\treleaseall\n\tend\n" % p)
    blocks.append("%sDontEnterRoom::\n\treleaseall\n\tend\n" % p)
    texts.append(el.text_block("PetalburgCity_Gym_Text_DoorAppearsLocked"))
    for name in PET_DOORS:
        body = [l.strip() for l in el.labels()[p + name] if l.strip()]
        gate = [re.search(r"goto_if_not_defeated (\w+)", l) for l in body]
        gate = [g.group(1) for g in gate if g]
        x = [re.search(r"VAR_0x8008, (\d+)", l).group(1) for l in body if "VAR_0x8008" in l][0]
        y = [re.search(r"VAR_0x8009, (\d+)", l).group(1) for l in body if "VAR_0x8009" in l][0]
        txt = [re.search(r"msgbox (\w+), MSGBOX_YESNO", l).group(1) for l in body if "MSGBOX_YESNO" in l][0]
        lines = ["%s%s::" % (p, name), "\tlockall"]
        if gate:
            lines.append("\tgoto_if_unset %d, %sDoorLocked" % (hg_flag(gate[0]), p))
        lines += ["\tsetvar VAR_0x8008, %s" % x, "\tsetvar VAR_0x8009, %s" % y, "\tmsgbox %s, MSGBOX_YESNO" % txt,
                  "\tgoto_if_eq VAR_RESULT, YES, %sEnterRoom" % p, "\tgoto_if_eq VAR_RESULT, NO, %sDontEnterRoom" % p, "\tend\n"]
        blocks.append("\n".join(lines))
        t = el.text_block(txt)
        if t not in texts:
            texts.append(t)
    # bg events: EL door positions -> door scripts
    import json as _j
    elmap = _j.load(open(el.EL + "/data/maps/PetalburgCity_Gym/map.json"))
    door_at = {(b["x"], b["y"]): b["script"] for b in elmap["bg_events"] if b["script"].split("EventScript_")[-1] in PET_DOORS}
    for b in d["bg_events"]:
        s = door_at.get((b["x"], b["y"]))
        if s:
            b["script"] = s
    return ["map_script MAP_SCRIPT_ON_LOAD, PetalburgCity_Gym_OnLoad"], ["\n".join(blocks)], texts, edits

def on_badge(m):
    if m == "MauvilleCity_Gym":
        return "\tspecial MauvilleGymDeactivatePuzzle\n\tspecial DrawWholeMapView\n\tplayse SE_UNLOCK\n"
    return ""

def puzzle(m, d):
    if m == "MauvilleCity_Gym":
        return mauville(d)
    if m == "PetalburgCity_Gym":
        return petalburg(d)
    return [], [], []

def finish(root):
    # C header with every puzzle metatile id (used by src/hoenn_gym.c); accumulated across generator runs in puzzle_metatiles.json
    jp = os.path.join(HERE, "puzzle_metatiles.json")
    allm = json.load(open(jp)) if os.path.exists(jp) else {}
    allm.update(MT)
    json.dump(allm, open(jp, "w"), indent=1, sort_keys=True)
    lines = ["// GENERATED by tools_hns/htrain/gym_puzzles.py - do not edit", "#ifndef GUARD_HOENN_GYM_METATILES_H", "#define GUARD_HOENN_GYM_METATILES_H", ""]
    for k in sorted(allm):
        lines.append("#define %-48s %d" % (k, allm[k]))
    lines += ["", "#endif", ""]
    open(root + "/include/hoenn_gym_metatiles.h", "w").write("\n".join(lines))
