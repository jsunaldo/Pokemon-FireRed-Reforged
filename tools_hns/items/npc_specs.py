#!/usr/bin/env python3
"""Writes specs/<Map>.json for the dungeon/tower/cave NPCs (spec format of tools_hns/npc). Python 3.9.
Text is written with literal backslash tokens: \\n line, \\l scroll line, \\p page. One .string per line."""
import json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
(HERE / "specs").mkdir(exist_ok=True)

def strings(text):
    parts = re.split(r"(\\[nlp])", text)
    lines, cur = [], ""
    for p in parts:
        cur += p
        if p in ("\\n", "\\l", "\\p"): lines.append(cur); cur = ""
    if cur: lines.append(cur)
    return "".join('\t.string "%s"\n' % l for l in lines[:-1]) + '\t.string "%s$"\n' % lines[-1]

def npc(label, text):
    t = label.replace("_EventScript_", "_Text_")
    return "%s::\n\tmsgbox %s, MSGBOX_NPC\n\tend\n\n%s:\n%s\n" % (label, t, t, strings(text))

def obj(gfx, x, y, mv, script, rx=0, ry=0):
    return {"gfx": "OBJ_EVENT_GFX_" + gfx, "x": x, "y": y, "movement": mv, "rx": rx, "ry": ry, "script": script}

specs = {}
def add(m, objs, asm, gifts=(), skips=()):
    specs[m] = {"map": m, "objects": objs, "asm": "\n" + asm, "gifts": list(gifts), "skips": list(skips)}

F = "MOVEMENT_TYPE_"
add("CliffEdgeCave", [obj("BALDING_MAN", 34, 8, F + "FACE_DOWN", "CliffEdgeCave_EventScript_BaldMan")],
    npc("CliffEdgeCave_EventScript_BaldMan",
        "If you see a fork in the road\\ninside a cave, most likely one\\lway is right and the other leads\\lto a dead end.\\pBut people can't help trying both."))

add("DarkCave_NorthSide", [obj("SCIENTIST", 8, 5, F + "LOOK_AROUND", "DarkCave_NorthSide_EventScript_Nerd")],
    """DarkCave_NorthSide_EventScript_Nerd::
	lock
	faceplayer
	goto_if_set FLAG_JGIFT_DARKCAVE_NERD, DarkCave_NorthSide_EventScript_Nerd_Done
	msgbox DarkCave_NorthSide_Text_Nerd_Intro, MSGBOX_DEFAULT
	checkitemspace ITEM_BLACK_GLASSES, 1
	goto_if_eq VAR_RESULT, FALSE, DarkCave_NorthSide_EventScript_Nerd_NoRoom
	giveitem ITEM_BLACK_GLASSES, 1
	setflag FLAG_JGIFT_DARKCAVE_NERD
	msgbox DarkCave_NorthSide_Text_Nerd_Done, MSGBOX_DEFAULT
	release
	end

DarkCave_NorthSide_EventScript_Nerd_NoRoom:
	msgbox DarkCave_NorthSide_Text_Nerd_NoRoom, MSGBOX_DEFAULT
	release
	end

DarkCave_NorthSide_EventScript_Nerd_Done:
	msgbox DarkCave_NorthSide_Text_Nerd_Done, MSGBOX_DEFAULT
	release
	end

DarkCave_NorthSide_Text_Nerd_Intro:
""" + strings("Whoa! You startled me there!\\pI had my BLACKGLASSES on, so I\\ndidn't notice you at all.\\pWhat am I doing here?\\pHey, don't you worry about it.\\pI'll give you a pair of\\nBLACKGLASSES, so forget you saw\\lme, OK?") + """
DarkCave_NorthSide_Text_Nerd_NoRoom:
""" + strings("Your BAG is full.\\nMake some room, then come back.") + """
DarkCave_NorthSide_Text_Nerd_Done:
""" + strings("BLACKGLASSES up the power of\\nDARK-type moves.") + "\n",
    gifts=[{"npc": "DarkCave_NorthSide_EventScript_Nerd", "item": "ITEM_BLACK_GLASSES", "qty": 1, "flag": "FLAG_JGIFT_DARKCAVE_NERD"}])

add("RuinsOfAlph_Lab", [obj("SCIENTIST", 8, 5, F + "FACE_UP", "RuinsOfAlph_Lab_EventScript_Scientist2"),
                        obj("SCIENTIST", 1, 3, F + "WANDER_AROUND", "RuinsOfAlph_Lab_EventScript_Scientist1", 1, 1)],
    npc("RuinsOfAlph_Lab_EventScript_Scientist2", "There are odd patterns drawn on\\nthe walls of the RUINS.\\pThey must be the keys for\\nunraveling the RUINS' mystery.")
    + npc("RuinsOfAlph_Lab_EventScript_Scientist1", "The RUINS are about 1500 years old.\\pBut it's not known why they were\\nbuilt, or by whom."),
    skips=[{"index": 2, "script": "RuinsOfAlph_Lab_EventScript_FossilScientist", "why": "mon-gift (fossil revival)"}])

add("RuinsOfAlph_PuzzleAndRewardChambers", [obj("CLERK", 24, 5, F + "FACE_DOWN", "RuinsOfAlph_PuzzleAndRewardChambers_EventScript_Receptionist")],
    npc("RuinsOfAlph_PuzzleAndRewardChambers_EventScript_Receptionist",
        "Welcome to the chambers.\\pThe ancients drew a POKéMON on\\neach of these walls.\\pScientists in the lab are examining\\nsome newly found patterns."))

add("SproutTower_1F", [obj("LASS", 15, 9, F + "LOOK_AROUND", "SproutTower_1F_EventScript_Teacher"),
                       obj("OLD_MAN_2", 10, 4, F + "WANDER_AROUND", "SproutTower_1F_EventScript_Sage2", 1, 1),
                       obj("OLD_MAN_2", 6, 8, F + "WANDER_AROUND", "SproutTower_1F_EventScript_Sage1", 1, 1),
                       obj("OLD_WOMAN", 16, 4, F + "LOOK_AROUND", "SproutTower_1F_EventScript_Granny")],
    npc("SproutTower_1F_EventScript_Teacher", "See the pillar shaking?\\pPeople are training upstairs.")
    + npc("SproutTower_1F_EventScript_Sage2", "SPROUT TOWER was built long ago\\nas a place for POKéMON training.")
    + npc("SproutTower_1F_EventScript_Sage1", "Climb to the top, and you will\\nmeet our elder.\\pHe is the final test.")
    + npc("SproutTower_1F_EventScript_Granny", "A BELLSPROUT over 100 feet\\ntall.\\pPeople say that it became the\\ncenter pillar here."))

add("TinTower_1F", [obj("OLD_MAN_2", 14, 5, F + "WANDER_AROUND", "TinTower_1F_EventScript_SageC", 1, 1)],
    npc("TinTower_1F_EventScript_SageC", "The two TOWERS are said to have\\nbeen built to foster friendship\\land hope between POKéMON and\\lpeople.\\pThat was 700 years ago, but the\\nideal still remains important\\ltoday."),
    skips=[{"index": 0, "script": "TinTower_1F_EventScript_SageB", "why": "excluded (burned-tower legend)"},
           {"index": 1, "script": "TinTower_1F_EventScript_SageA", "why": "excluded (legendary beasts)"}])

add("MtSilver_PokemonCenter", [obj("SCIENTIST", 12, 5, F + "FACE_DOWN", "MtSilver_PokemonCenter_EventScript_Meara")],
    npc("MtSilver_PokemonCenter_EventScript_Meara",
        "I'm a researcher from the PEWTER\\nCITY museum.\\pAn unusual amount of artifacts have\\nbeen discovered in this area, so\\lI've come here to investigate.\\pThere are no records of a\\ncivilization around the mountain,\\lbut the artifacts are almost\\lcertainly man-made.\\pIt is really quite mysterious."))

for m, s in specs.items():
    (HERE / "specs" / (m + ".json")).write_text(json.dumps(s, indent=1))
print(len(specs), "specs")
