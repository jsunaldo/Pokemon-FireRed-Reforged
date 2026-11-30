#!/usr/bin/env python3
"""Patches the rematch posts: Fuchsia Gym (Janine), Viridian Gym (Blue), Lorelei's house, Pokemon Tower 7F (Agatha),
Mt. Silver summit (Red); Kanto gym tier-pip flags. Run once from the worktree root (guards against re-run)."""
import json, re, os
src = open("tools_hns/e4r2/gen_rooms.py").read()
ns = {}
exec("import re\n" + src[src.index("def fmt_text"):src.index("for (mp, npc,")], ns)
fmt = ns["fmt_text"]

def rd(p): return open(p).read()
def wr(p, s): open(p, "w").write(s)
def add_text(mp, items):
    p = "data/maps/%s/text.inc" % mp
    if not os.path.exists(p):
        p = "data/maps/%s/scripts.inc" % mp   # maps with no text.inc: text lives at the end of scripts.inc
    t = rd(p)
    for k, v in items:
        t += "\n%s_Text_%s::\n%s\n" % (mp, k, fmt(v))
    wr(p, t)
def jedit(mp, fn):
    p = "data/maps/%s/map.json" % mp
    j = json.load(open(p)); fn(j); wr(p, json.dumps(j, indent=2) + "\n")
def obj(**k):
    d = dict(type="object", elevation=3, movement_type="MOVEMENT_TYPE_FACE_DOWN", movement_range_x=1, movement_range_y=1,
             trainer_type="TRAINER_TYPE_NONE", trainer_sight_or_berry_tree_id="0", flag="0")
    d.update(k); return d

# ---------------- Fuchsia Gym: Janine is the leader after game clear ----------------
mp = "FuchsiaCity_Gym"
p = "data/maps/%s/scripts.inc" % mp
s = rd(p)
assert "JanineLeader" not in s
s = s.replace("FuchsiaCity_Gym_MapScripts::\n\t.byte 0\n", """FuchsiaCity_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, FuchsiaCity_Gym_OnTransition
	.byte 0

@ v3 E4 round 2: after the game is cleared Koga has left for the Indigo Plateau and JANINE holds the gym (Gen 1-2 rematch tier).
FuchsiaCity_Gym_OnTransition::
	goto_if_unset FLAG_SYS_GAME_CLEAR, FuchsiaCity_Gym_OnTransitionEnd
	setflag FLAG_HIDE_FUCHSIA_KOGA
	setobjectxyperm LOCALID_FUCHSIA_GYM_JANINE, 7, 13
	setobjectmovementtype LOCALID_FUCHSIA_GYM_JANINE, MOVEMENT_TYPE_FACE_DOWN
FuchsiaCity_Gym_OnTransitionEnd::
	end
""", 1)
s = s.replace("FuchsiaCity_Gym_EventScript_Janine::\n", "FuchsiaCity_Gym_EventScript_Janine::\n\tgoto_if_set FLAG_SYS_GAME_CLEAR, FuchsiaCity_Gym_EventScript_JanineLeaderCheck\nFuchsiaCity_Gym_EventScript_JanineTribute::\n", 1)
s += """
@ ---- v3: JANINE, Fuchsia Gym leader (rematch). Ace = the current level cap; Gen 1-2 team (Crystal Legacy), Gen 1-3 after E4 round 2. ----
FuchsiaCity_Gym_EventScript_JanineLeaderCheck::
	goto_if_defeated TRAINER_JANINE, FuchsiaCity_Gym_EventScript_JanineLeader
	goto FuchsiaCity_Gym_EventScript_JanineTribute

FuchsiaCity_Gym_EventScript_JanineLeader::
	lock
	faceplayer
	msgbox FuchsiaCity_Gym_Text_JanineRematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FuchsiaCity_Gym_EventScript_JanineRematchNo
	goto_if_set FLAG_E4_ROUND2_CLEARED, FuchsiaCity_Gym_EventScript_JanineRematch3
	cleartrainerflag TRAINER_JANINE_G12
	trainerbattle_no_intro TRAINER_JANINE_G12, FuchsiaCity_Gym_Text_JanineRematchDefeat
	setflag FLAG_KANTO_REMATCH_KOGA
	setflag FLAG_TIER_KANTO_5_G12
	msgbox FuchsiaCity_Gym_Text_JanineRematchPost
	release
	end

FuchsiaCity_Gym_EventScript_JanineRematch3::
	cleartrainerflag TRAINER_JANINE_R3
	trainerbattle_no_intro TRAINER_JANINE_R3, FuchsiaCity_Gym_Text_JanineRematchDefeat
	setflag FLAG_KANTO_REMATCH_KOGA
	setflag FLAG_TIER_KANTO_5_G123
	msgbox FuchsiaCity_Gym_Text_JanineRematchPost
	release
	end

FuchsiaCity_Gym_EventScript_JanineRematchNo::
	msgbox FuchsiaCity_Gym_Text_JanineRematchNo
	release
	end
"""
wr(p, s)
add_text(mp, [
 ("JanineRematchAsk", "JANINE: My father went back to the\nPOKéMON LEAGUE, so the GYM is mine.\\p"
   "I will not go easy on you.\nShall we battle?$"),
 ("JanineRematchDefeat", "I lost?\nYou really are tough!$"),
 ("JanineRematchPost", "JANINE: I'll train even harder.\nCome back any time!$"),
 ("JanineRematchNo", "JANINE: Whenever you are ready.$"),
])
def fj(j):
    for o in j["object_events"]:
        if o["graphics_id"] == "OBJ_EVENT_GFX_KOGA":
            o["flag"] = "FLAG_HIDE_FUCHSIA_KOGA"
        if o["graphics_id"] == "OBJ_EVENT_GFX_JANINE":
            o["local_id"] = "LOCALID_FUCHSIA_GYM_JANINE"
jedit(mp, fj)

# ---------------- Viridian Gym: Blue is the leader after game clear ----------------
mp = "ViridianCity_Gym"
p = "data/maps/%s/scripts.inc" % mp
s = rd(p)
s = s.replace("ViridianCity_Gym_MapScripts::\n\t.byte 0\n", """ViridianCity_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, ViridianCity_Gym_OnTransition
	.byte 0

@ v3 E4 round 2: once the game is cleared Giovanni has left for good and BLUE takes the gym (Gen 1-2 rematch tier).
ViridianCity_Gym_OnTransition::
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_GIOVANNI
	setvar VAR_OBJ_GFX_ID_1, OBJ_EVENT_GFX_RHYDON
	goto_if_unset FLAG_SYS_GAME_CLEAR, ViridianCity_Gym_OnTransitionEnd
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_BLUE
	setvar VAR_OBJ_GFX_ID_1, OBJ_EVENT_GFX_ALAKAZAM
ViridianCity_Gym_OnTransitionEnd::
	end
""", 1)
s = s.replace("ViridianCity_Gym_EventScript_Giovanni::\n", "ViridianCity_Gym_EventScript_Giovanni::\n\tgoto_if_set FLAG_SYS_GAME_CLEAR, ViridianCity_Gym_EventScript_BlueLeader\n", 1)
s += """
@ ---- v3: BLUE, Viridian Gym leader (rematch). Ace = the current level cap; Gen 1-2 team (Crystal Legacy), Gen 1-3 after E4 round 2. ----
ViridianCity_Gym_EventScript_BlueLeader::
	lock
	faceplayer
	msgbox ViridianCity_Gym_Text_BlueRematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, ViridianCity_Gym_EventScript_BlueRematchNo
	goto_if_set FLAG_E4_ROUND2_CLEARED, ViridianCity_Gym_EventScript_BlueRematch3
	cleartrainerflag TRAINER_BLUE_G12
	trainerbattle_no_intro TRAINER_BLUE_G12, ViridianCity_Gym_Text_BlueRematchDefeat
	setflag FLAG_KANTO_REMATCH_GIOVANNI
	setflag FLAG_TIER_KANTO_8_G12
	msgbox ViridianCity_Gym_Text_BlueRematchPost
	release
	end

ViridianCity_Gym_EventScript_BlueRematch3::
	cleartrainerflag TRAINER_BLUE_R3
	trainerbattle_no_intro TRAINER_BLUE_R3, ViridianCity_Gym_Text_BlueRematchDefeat
	setflag FLAG_KANTO_REMATCH_GIOVANNI
	setflag FLAG_TIER_KANTO_8_G123
	msgbox ViridianCity_Gym_Text_BlueRematchPost
	release
	end

ViridianCity_Gym_EventScript_BlueRematchNo::
	msgbox ViridianCity_Gym_Text_BlueRematchNo
	release
	end
"""
wr(p, s)
add_text(mp, [
 ("BlueRematchAsk", "BLUE: Gramps' favorite ended up with\nthis gym. Giovanni is gone, so I\nlook after it now.\\p"
   "Come on, give me a real battle!$"),
 ("BlueRematchDefeat", "What?! I lost again?$"),
 ("BlueRematchPost", "BLUE: Hmph. Next time I'm winning.\nCome back and try me!$"),
 ("BlueRematchNo", "BLUE: Scared? Fine. Come back when\nyou're ready.$"),
])
def vj(j):
    for o in j["object_events"]:
        if o["graphics_id"] == "OBJ_EVENT_GFX_GIOVANNI":
            o["graphics_id"] = "OBJ_EVENT_GFX_VAR_0"
        elif o["graphics_id"] == "OBJ_EVENT_GFX_RHYDON":
            o["graphics_id"] = "OBJ_EVENT_GFX_VAR_1"
jedit(mp, vj)

# ---------------- Lorelei's house ----------------
mp = "FourIsland_LoreleisHouse"
p = "data/maps/%s/scripts.inc" % mp
s = rd(p)
s = s.replace("FourIsland_LoreleisHouse_OnTransition::\n\tspecial UpdateLoreleiDollCollection\n", """FourIsland_LoreleisHouse_OnTransition::
	special UpdateLoreleiDollCollection
	@ v3 E4 round 2: Lorelei has left the League; from round 2 on she is home for rematches.
	special CheckE4Round2Era
	call_if_eq VAR_RESULT, TRUE, FourIsland_LoreleisHouse_EventScript_ShowLorelei
""", 1)
s = s.replace("FourIsland_LoreleisHouse_EventScript_Lorelei::\n\tlock\n\tfaceplayer\n", "FourIsland_LoreleisHouse_EventScript_Lorelei::\n\tlock\n\tfaceplayer\n\tspecial CheckE4Round2Era\n\tgoto_if_eq VAR_RESULT, TRUE, FourIsland_LoreleisHouse_EventScript_LoreleiRematch\n", 1)
s += """
FourIsland_LoreleisHouse_EventScript_ShowLorelei::
	clearflag FLAG_HIDE_LORELEI_IN_HER_HOUSE
	return

@ ---- v3: LORELEI rematch at home. Ace = the current level cap. ----
FourIsland_LoreleisHouse_EventScript_LoreleiRematch::
	msgbox FourIsland_LoreleisHouse_Text_RematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FourIsland_LoreleisHouse_EventScript_RematchNo
	goto_if_set FLAG_E4_ROUND2_CLEARED, FourIsland_LoreleisHouse_EventScript_Rematch3
	cleartrainerflag TRAINER_LORELEI_HOUSE
	trainerbattle_no_intro TRAINER_LORELEI_HOUSE, FourIsland_LoreleisHouse_Text_RematchDefeat
	msgbox FourIsland_LoreleisHouse_Text_RematchPost
	release
	end

FourIsland_LoreleisHouse_EventScript_Rematch3::
	cleartrainerflag TRAINER_LORELEI_HOUSE_R3
	trainerbattle_no_intro TRAINER_LORELEI_HOUSE_R3, FourIsland_LoreleisHouse_Text_RematchDefeat
	msgbox FourIsland_LoreleisHouse_Text_RematchPost
	release
	end

FourIsland_LoreleisHouse_EventScript_RematchNo::
	msgbox FourIsland_LoreleisHouse_Text_RematchNo
	release
	end
"""
wr(p, s)
add_text(mp, [
 ("RematchAsk", "LORELEI: The ELITE FOUR has new faces\nnow, so I came home to my dolls.\\p"
   "But a trainer like you makes my heart\nrace. Would you battle me?$"),
 ("RematchDefeat", "…You are as strong as ever!$"),
 ("RematchPost", "LORELEI: Wonderful.\nCome back and challenge me again.$"),
 ("RematchNo", "LORELEI: Another time, then.$"),
])

# ---------------- Pokemon Tower 7F: Agatha ----------------
mp = "PokemonTower_7F"
p = "data/maps/%s/scripts.inc" % mp
s = rd(p)
s = s.replace("PokemonTower_7F_MapScripts::\n\t.byte 0\n", """PokemonTower_7F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, PokemonTower_7F_OnTransition
	.byte 0

@ v3 E4 round 2: Agatha has left the League and visits the Tower summit (rematch), from round 2 on.
PokemonTower_7F_OnTransition::
	setflag FLAG_HIDE_TOWER_AGATHA
	special CheckE4Round2Era
	call_if_eq VAR_RESULT, TRUE, PokemonTower_7F_EventScript_ShowAgatha
	end

PokemonTower_7F_EventScript_ShowAgatha::
	clearflag FLAG_HIDE_TOWER_AGATHA
	return
""", 1)
s += """
@ ---- v3: AGATHA rematch at the Tower summit. Ace = the current level cap. ----
PokemonTower_7F_EventScript_Agatha::
	lock
	faceplayer
	msgbox PokemonTower_7F_Text_AgathaRematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, PokemonTower_7F_EventScript_AgathaRematchNo
	goto_if_set FLAG_E4_ROUND2_CLEARED, PokemonTower_7F_EventScript_AgathaRematch3
	cleartrainerflag TRAINER_AGATHA_TOWER
	trainerbattle_no_intro TRAINER_AGATHA_TOWER, PokemonTower_7F_Text_AgathaRematchDefeat
	msgbox PokemonTower_7F_Text_AgathaRematchPost
	release
	end

PokemonTower_7F_EventScript_AgathaRematch3::
	cleartrainerflag TRAINER_AGATHA_TOWER_R3
	trainerbattle_no_intro TRAINER_AGATHA_TOWER_R3, PokemonTower_7F_Text_AgathaRematchDefeat
	msgbox PokemonTower_7F_Text_AgathaRematchPost
	release
	end

PokemonTower_7F_EventScript_AgathaRematchNo::
	msgbox PokemonTower_7F_Text_AgathaRematchNo
	release
	end
"""
wr(p, s)
add_text(mp, [
 ("AgathaRematchAsk", "AGATHA: Heh heh heh.\nThe young ones run the League now.\\p"
   "I come here to sit with the spirits.\nBut an old woman can still battle.\\p"
   "Well, child? Do you want to try me?$"),
 ("AgathaRematchDefeat", "Oh, ho! You are a wild one!$"),
 ("AgathaRematchPost", "AGATHA: Heh heh heh.\nYou keep an old woman young.$"),
 ("AgathaRematchNo", "AGATHA: Hmph. Come back when you\nhave some spine, child.$"),
])
def tj(j):
    j["object_events"].append(obj(local_id="LOCALID_POKEMON_TOWER_AGATHA", graphics_id="OBJ_EVENT_GFX_AGATHA", x=12, y=9,
        script="PokemonTower_7F_EventScript_Agatha", flag="FLAG_HIDE_TOWER_AGATHA"))
jedit(mp, tj)

# ---------------- Mt. Silver summit: Red ----------------
mp = "MtSilver_SummitDay"
p = "data/maps/%s/scripts.inc" % mp
s = rd(p)
s = s.replace("MtSilver_SummitDay_MapScripts::\n\t.byte 0\n", """MtSilver_SummitDay_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, MtSilver_SummitDay_OnTransition
	.byte 0

@ v3 E4 round 2: RED waits at the summit once the player has beaten Elite Four round 2.
MtSilver_SummitDay_OnTransition::
	setflag FLAG_HIDE_SILVER_RED
	goto_if_unset FLAG_E4_ROUND2_CLEARED, MtSilver_SummitDay_OnTransitionEnd
	clearflag FLAG_HIDE_SILVER_RED
MtSilver_SummitDay_OnTransitionEnd::
	end

MtSilver_SummitDay_EventScript_Red::
	lock
	faceplayer
	goto_if_defeated TRAINER_RED_SILVER, MtSilver_SummitDay_EventScript_RedDone
	msgbox MtSilver_SummitDay_Text_RedIntro
	trainerbattle_no_intro TRAINER_RED_SILVER, MtSilver_SummitDay_Text_RedDefeat
	msgbox MtSilver_SummitDay_Text_RedPost
	release
	end

MtSilver_SummitDay_EventScript_RedDone::
	msgbox MtSilver_SummitDay_Text_RedPost
	release
	end
""", 1)
wr(p, s)
add_text(mp, [
 ("RedIntro", "…\\p"
   "RED stands at the summit, silent.\nHe tips his cap and pulls out a POKé BALL.$"),
 ("RedDefeat", "…!$"),
 ("RedPost", "…\\p"
   "RED gives a small nod, and says nothing.$"),
])
def sj(j):
    j["object_events"].append(obj(local_id="LOCALID_SILVER_RED", graphics_id="OBJ_EVENT_GFX_RED_NORMAL", x=10, y=7,
        script="MtSilver_SummitDay_EventScript_Red", flag="FLAG_HIDE_SILVER_RED"))
jedit(mp, sj)

# ---------------- Kanto gym tier pips for the existing rematch chain ----------------
GYMS = [("PewterCity_Gym", "BROCK", 1), ("CeruleanCity_Gym", "MISTY", 2), ("VermilionCity_Gym", "LT_SURGE", 3),
        ("CeladonCity_Gym", "ERIKA", 4), ("SaffronCity_Gym", "SABRINA", 6), ("CinnabarIsland_Gym", "BLAINE", 7)]
for mp, name, n in GYMS:
    p = "data/maps/%s/scripts.inc" % mp
    s = rd(p)
    line = "\tsetflag FLAG_KANTO_REMATCH_%s\n" % name
    out, label = [], ""
    for l in s.splitlines(True):
        m = re.match(r"(\w+)::", l)
        if m: label = m.group(1)
        out.append(l)
        if l == line and "Rematch" in label:
            tier = "G123" if label.endswith("Rematch3") else "G12"
            out.append("\tsetflag FLAG_TIER_KANTO_%d_%s\n" % (n, tier))
    wr(p, "".join(out))
print("ok")
