#!/usr/bin/env python3
"""v3 Hoenn Trick House: port Emerald Legacy's puzzle rooms 2-8 (+ the Trick Master's progression, prizes, scroll doors).
  python3 -B tools_hns/htrick/port_puzzles.py 2 [3 ...]     # one puzzle room each (map, layout, scripts, flags/trainers wiring), then:
  python3 -B tools_hns/htrick/port_puzzles.py master        # Entrance / End scripts (only the ported puzzles are wired), Puzzle 1 refresh
Run order from a v3 tree: tileset_step.py, gen_trainers_trick.py, [gen_quiz.py for puzzle 5], port_puzzles.py N ..., port_puzzles.py master.
Idempotent: re-running a step rewrites exactly the same files.  Run from the worktree root.

Progression (v3-trick-house):
 * VAR_TRICK_HOUSE_LEVEL = puzzles completed.  The Entrance door sign (5,1), read from (5,2), warps to puzzle LEVEL+1 once the Hoenn badge count allows it
   (Emerald Legacy: P2 needs 3 badges ... P7 needs 8; P8 needs the game clear = FLAG_HOENN_LEAGUE_CLEARED).  Otherwise the sign says what is missing.
 * every puzzle: its scroll sign writes the secret code and opens the exit stairs (13,1) (VAR_TRICK_HOUSE_SCROLL, kept until the prize is taken).
 * the End room's Trick Master gives the prize (bag full: he waits and the level does not advance), then leaves; VAR_TRICK_HOUSE_LEVEL increments.
 * prizes (Emerald Legacy's, all Gen 1-3): Rare Candy, Timer Ball, Hard Stone, Smoke Ball, TM12 Taunt (FR's TM12), Magnet, PP Max; after puzzle 8 an
   (SUPERSEDED in data: Mr. Mime Lv 50 with TRICK, per Jason 2026-12-01) Eevee (Lv 25) and a Star Piece (stands in for Emerald's RED/BLUE TENT decorations: FR has no Secret Bases).

Logged differences from Emerald (the simplest faithful approach; none can leave a puzzle unsolvable, see tools_hns/htrick/model.py):
 1. Hide-and-seek with the Trick Master in the Entrance (his hiding spots, "You're being watched", the sparkle) is dropped: FR's door warp on a plain tile
    never fires (the v3-hoenn-reach finding), so the door is a sign and the master only appears in the End room.
 2. Scroll + door are one interaction: reading the scroll writes the code and opens the stairs (Emerald: find the scroll, then write the code on the door).
 3. Badge gating is by Hoenn badge COUNT (Hoenn gym order is free in v3), not by a specific badge.
 4. Puzzle 5 quizzes: the 15 Mechadoll multichoice lists are src/script_menu.c lists (MULTICHOICE_TRICK_QUIZ*, gen_quiz.py); a wrong answer warps to the start.
 5. Puzzle 6: rotating_gate.c now holds both gate tables (Fortree gym, Trick House puzzle 6; VAR_TEMP_0..5 hold the 11 orientations).
 6. Puzzle 7: Emerald's rotating tile puzzle engine is ported (src/rotating_tile_puzzle.c, script commands 0xd5-0xd8, the statue sprite
    OBJ_EVENT_GFX_TRICK_HOUSE_STATUE); the R/S Mossdeep-gym switch leftovers Emerald keeps in that room (flags FR lacks, never called) are dropped.
    The warp pads are plain warps in FR (Emerald: MB_MOSSDEEP_GYM_WARP + DoMossdeepGymWarp, which skips the object reload), so overworld.c
    LoadMapFromWarp keeps the object templates on a warp from puzzle 7 to puzzle 7: the moved statues and trainers stay where the buttons put them.
 7. Puzzle 8's ice is MB_TRICK_HOUSE_PUZZLE_8_FLOOR (already in the v3 engine); puzzles 1-4: Cut tree / Rock Smash rock / Strength boulder objects use
    v3's key-item field tools (EventScript_CutTree / _RockSmash / _StrengthBoulder: Machete, Pickaxe, Push Brace) with temp flags, so they reset on re-entry.
 8. The tileset is rebuilt unpruned (all 189 Emerald metatiles, FR id = EL id + 128; tileset_step.py), the 21 puzzle trainers are TRAINER_HTRICK_* 2160..2180
    (Hoenn route scaling), puzzle item balls use FLAG_ITEM_TRICK_HOUSE_PUZZLE_* 1763..1770.
"""
import os, re, sys, json, struct
from trick_common import *
import hoenn_interiors as I

SPRITE = I.SPRITE_MAP
STAIRS_ID = STAIRS
BADGES_FOR = {1: 3, 2: 4, 3: 5, 4: 6, 5: 7, 6: 8}     # level -> Hoenn badges needed to start puzzle level+1 (7: Hoenn League cleared)
FR_GFX = I.B.fr_enum(WT / "include/constants/event_objects.h", "OBJ_EVENT_GFX_")
FR_MOV = I.B.fr_enum(WT / "include/constants/event_object_movement.h", "MOVEMENT_TYPE_")
MAP_CONST = lambda n: "MAP_ROUTE110_TRICK_HOUSE_PUZZLE%d" % n


def jload(p):
    return json.loads(Path(p).read_text())


def jsave(p, d):
    Path(p).write_text(json.dumps(d, indent=2) + "\n")


def blocks(p):
    b = Path(p).read_bytes()
    return list(struct.unpack("<%dH" % (len(b) // 2), b))


# ---------------------------------------------------------------------------------------------------------------- master scripts
def master():
    # ---------------- Entrance
    P = "Route110_TrickHouseEntrance"
    texts = el_text_blocks(EL / "data/maps/Route110_TrickHouseEntrance/scripts.inc")
    scr = r"""%(P)s_MapScripts::
	.byte 0

@ v3 Trick House (v3-trick-house): the door sign (5,1), read from (5,2) (the warp event on (5,2) never fires on a plain tile).
@ VAR_TRICK_HOUSE_LEVEL = puzzles completed.  Puzzle LEVEL+1 opens at Emerald Legacy's badge counts (Hoenn badges 3,4,5,6,7,8; the last one
@ needs the Hoenn League).  Emerald's hide-and-seek with the Trick Master is dropped: the prize is handed over in the End room.
%(P)s_EventScript_Door::
	lockall
	goto_if_ge VAR_TRICK_HOUSE_LEVEL, 8, %(P)s_EventScript_LeftOnJourney
	call %(P)s_EventScript_CheckReady
	goto_if_eq VAR_RESULT, FALSE, %(P)s_EventScript_NotReady
	msgbox %(P)s_Text_GoInHoleBehindScroll, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, %(P)s_EventScript_EnterPuzzleRoom
	releaseall
	end

%(P)s_EventScript_LeftOnJourney::
	msgbox %(P)s_Text_LeavingOnJourneyNote, MSGBOX_DEFAULT
	releaseall
	end

%(P)s_EventScript_NotReady::
	copyvar VAR_0x8004, VAR_0x8005
	buffernumberstring STR_VAR_1, VAR_0x8004
	goto_if_eq VAR_TRICK_HOUSE_LEVEL, 7, %(P)s_EventScript_NotReadyLeague
	msgbox %(P)s_Text_NotReadyBadges, MSGBOX_DEFAULT
	releaseall
	end

%(P)s_EventScript_NotReadyLeague::
	msgbox %(P)s_Text_NotReadyLeague, MSGBOX_DEFAULT
	releaseall
	end

@ VAR_RESULT = TRUE when the next puzzle may start; VAR_0x8005 = Hoenn badges it needs (for the note)
%(P)s_EventScript_CheckReady::
	goto_if_eq VAR_TRICK_HOUSE_LEVEL, 7, %(P)s_EventScript_CheckLeague
	switch VAR_TRICK_HOUSE_LEVEL
	case 0, %(P)s_EventScript_Ready
	case 1, %(P)s_EventScript_CheckBadges3
	case 2, %(P)s_EventScript_CheckBadges4
	case 3, %(P)s_EventScript_CheckBadges5
	case 4, %(P)s_EventScript_CheckBadges6
	case 5, %(P)s_EventScript_CheckBadges7
	case 6, %(P)s_EventScript_CheckBadges8
	goto %(P)s_EventScript_Ready

%(P)s_EventScript_Ready::
	setvar VAR_RESULT, TRUE
	return

%(P)s_EventScript_CheckLeague::
	goto_if_set FLAG_HOENN_LEAGUE_CLEARED, %(P)s_EventScript_Ready
	setvar VAR_RESULT, FALSE
	return

""" % {"P": P}
    for n in (3, 4, 5, 6, 7, 8):
        scr += """%(P)s_EventScript_CheckBadges%(n)d::
	setvar VAR_0x8005, %(n)d
	specialvar VAR_RESULT, HoennBadgeCountSpecial
	goto_if_ge VAR_RESULT, %(n)d, %(P)s_EventScript_Ready
	setvar VAR_RESULT, FALSE
	return

""" % {"P": P, "n": n}
    scr += """%(P)s_EventScript_EnterPuzzleRoom::
	closemessage
	playse SE_DOOR
	waitse
""" % {"P": P}
    ported = [n for n in range(1, 9) if (WT / "data/maps" / mapname(n) / "map.json").exists()]
    for n in ported:
        scr += "	goto_if_eq VAR_TRICK_HOUSE_LEVEL, %d, %s_EventScript_EnterPuzzleRoom%d\n" % (n - 1, P, n)
    scr += "	releaseall\n	end\n\n"
    for n in ported:
        scr += """%s_EventScript_EnterPuzzleRoom%d::
	warp %s, 0
	waitstate
	releaseall
	end

""" % (P, n, MAP_CONST(n))
    scr += "".join(text_def("%s_Text_%s" % (P, k), texts["%s_Text_%s" % (P, k)]) + "\n" for k in ("GoInHoleBehindScroll", "LeavingOnJourneyNote"))
    scr += text_def(P + "_Text_NotReadyBadges", "There is a note affixed to the scroll…\\p“Mufufufu… I am still making the next trick.\\nCome back with {STR_VAR_1} HOENN badges. TRICK MASTER”$"[:-1] + "$")
    scr += "\n" + text_def(P + "_Text_NotReadyLeague", "There is a note affixed to the scroll…\\p“Mufufufu… My final trick is not ready.\\nCome back as the HOENN League's champion. TRICK MASTER”$"[:-1] + "$")
    (WT / "data/maps" / P / "scripts.inc").write_text(scr)
    mj = jload(WT / "data/maps" / P / "map.json")
    for b in mj["bg_events"]:
        if b.get("script", "").endswith("SignStub0"):
            b["script"] = P + "_EventScript_Door"
    jsave(WT / "data/maps" / P / "map.json", mj)

    # ---------------- End
    P = "Route110_TrickHouseEnd"
    texts = el_text_blocks(EL / "data/maps/Route110_TrickHouseEnd/scripts.inc")
    names = {1: "AllNightToPlantTrees", 2: "AllNightToMakeMaze", 3: "AllNightToPreparePanels", 4: "AllNightToShoveBoulders", 5: "AllNightToMakeMechadolls",
             6: "AllNightToInstallDoors", 7: "AllNightSettingUpArrows"}
    scr = r"""%(P)s_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, %(P)s_OnTransition
	.byte 0

@ v3 Trick House: the Trick Master waits here after every puzzle, hands over its prize, then leaves for the next one.
@ He stays (and the level does not advance) if the bag has no room.  After the last puzzle he is gone for good and the Nugget under him is free.
%(P)s_OnTransition:
	setvar VAR_TEMP_4, 0
	goto_if_ge VAR_TRICK_HOUSE_LEVEL, 8, %(P)s_EventScript_AllDone
	clearflag FLAG_TRICK_HOUSE_MASTER_GONE
	setflag FLAG_HHID_TRICK_HOUSE_NUGGET
	end

%(P)s_EventScript_AllDone::
	setvar VAR_TEMP_4, 1
	setflag FLAG_TRICK_HOUSE_MASTER_GONE
	end

%(P)s_EventScript_TrickMaster::
	lock
	faceplayer
	setvar VAR_TEMP_4, 1
	msgbox %(P)s_Text_YouveMadeItToMe, MSGBOX_DEFAULT
""" % {"P": P}
    for lv in range(0, 7):
        scr += "	goto_if_eq VAR_TRICK_HOUSE_LEVEL, %d, %s_EventScript_CompletedPuzzle%d\n" % (lv, P, lv + 1)
    scr += "	goto %s_EventScript_CompletedPuzzle8\n	end\n\n" % P
    items = {1: "ITEM_RARE_CANDY", 2: "ITEM_TIMER_BALL", 3: "ITEM_HARD_STONE", 4: "ITEM_SMOKE_BALL", 5: "ITEM_TM12_TAUNT", 6: "ITEM_MAGNET", 7: "ITEM_PP_MAX"}
    for n in range(1, 8):
        scr += """%(P)s_EventScript_CompletedPuzzle%(n)d::
	msgbox %(P)s_Text_%(t)s, MSGBOX_DEFAULT
	msgbox %(P)s_Text_YouHaveEarnedThisReward, MSGBOX_DEFAULT
	giveitem %(i)s
	goto_if_eq VAR_RESULT, FALSE, %(P)s_EventScript_BagFull
	msgbox %(P)s_Text_MakeNewTricksToStumpYou, MSGBOX_DEFAULT
	closemessage
	call %(P)s_EventScript_TrickMasterExit
	release
	end

""" % {"P": P, "n": n, "t": names[n], "i": items[n]}
    scr += r"""%(P)s_EventScript_CompletedPuzzle8::
	msgbox %(P)s_Text_AllNightPolishingFloors, MSGBOX_DEFAULT
	msgbox %(P)s_Text_FountainOfIdeasRunDry, MSGBOX_DEFAULT
	msgbox %(P)s_Text_DefeatedMeEeveeReward, MSGBOX_DEFAULT
	goto_if_set FLAG_TRICK_HOUSE_PRIZE_EEVEE, %(P)s_EventScript_GiveKeepsake
	call %(P)s_EventScript_GiveEevee
	goto_if_eq VAR_RESULT, FALSE, %(P)s_EventScript_NoRoomForEevee
	setflag FLAG_TRICK_HOUSE_PRIZE_EEVEE
%(P)s_EventScript_GiveKeepsake::
	msgbox %(P)s_Text_OneMoreGift, MSGBOX_DEFAULT
	giveitem ITEM_STAR_PIECE
	goto_if_eq VAR_RESULT, FALSE, %(P)s_EventScript_NoRoomForKeepsake
	msgbox %(P)s_Text_LeavingOnJourney, MSGBOX_DEFAULT
	closemessage
	call %(P)s_EventScript_TrickMasterExit
	clearflag FLAG_HHID_TRICK_HOUSE_NUGGET
	release
	end

@ same gift pattern as JohtoGift_GiveMon (randomizer preview, nickname, PC box), but with a literal level: givemon's level is a byte, so a var operand
@ (VAR_TEMP_2) is truncated to its low byte
%(P)s_EventScript_GiveEevee::
	setvar VAR_TEMP_1, SPECIES_EEVEE
	copyvar VAR_0x8004, VAR_TEMP_1
	special Randomizer_PreviewGift
	givemon VAR_TEMP_1, 25
	copyvar VAR_0x8005, VAR_RESULT
	goto_if_eq VAR_0x8005, 2, %(P)s_EventScript_GiveEeveeNoRoom
	copyvar VAR_TEMP_1, VAR_0x8004
	bufferspeciesname STR_VAR_1, VAR_TEMP_1
	playfanfare MUS_LEVEL_UP
	message Text_PlayerObtainedTheMon
	waitmessage
	waitfanfare
	msgbox Text_GiveNicknameToThisMon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, %(P)s_EventScript_GiveEeveeDone
	goto_if_eq VAR_0x8005, 1, %(P)s_EventScript_GiveEeveeNamePC
	call EventScript_GetGiftMonPartySlot
	call EventScript_ChangePokemonNickname
	goto %(P)s_EventScript_GiveEeveeDone

%(P)s_EventScript_GiveEeveeNamePC::
	call EventScript_NameReceivedBoxMon
	goto %(P)s_EventScript_GiveEeveeDone

%(P)s_EventScript_GiveEeveeDone::
	goto_if_eq VAR_0x8005, 1, %(P)s_EventScript_GiveEeveeSentToPC
	setvar VAR_RESULT, TRUE
	return

%(P)s_EventScript_GiveEeveeSentToPC::
	call EventScript_TransferredToPC
	setvar VAR_RESULT, TRUE
	return

%(P)s_EventScript_GiveEeveeNoRoom::
	msgbox Text_NoMoreRoomForPokemon, MSGBOX_DEFAULT
	setvar VAR_RESULT, FALSE
	return

%(P)s_EventScript_NoRoomForEevee::
	msgbox %(P)s_Text_NoRoomForThis, MSGBOX_DEFAULT
	release
	end

%(P)s_EventScript_NoRoomForKeepsake::
	msgbox %(P)s_Text_NoRoomForThis, MSGBOX_DEFAULT
	release
	end

%(P)s_EventScript_BagFull::
	msgbox %(P)s_Text_NoRoomForThis, MSGBOX_DEFAULT
	release
	end

%(P)s_EventScript_TrickMasterExit::
	applymovement LOCALID_TRICK_MASTER, %(P)s_Movement_TrickMasterSpin
	waitmovement 0
	playse SE_M_EXPLOSION
	applymovement LOCALID_TRICK_MASTER, %(P)s_Movement_TrickMasterJumpAway
	waitmovement 0
	removeobject LOCALID_TRICK_MASTER
	setflag FLAG_TRICK_HOUSE_MASTER_GONE
	addvar VAR_TRICK_HOUSE_LEVEL, 1
	setvar VAR_TRICK_HOUSE_SCROLL, 0
	return

@ walking toward the exit before talking to him
%(P)s_EventScript_TrickMasterExitTrigger::
	lockall
	turnobject LOCALID_TRICK_MASTER, DIR_WEST
	playse SE_PIN
	applymovement LOCALID_TRICK_MASTER, Common_Movement_ExclamationMark
	waitmovement 0
	delay 20
	applymovement LOCALID_TRICK_MASTER, %(P)s_Movement_TrickMasterSurprise
	waitmovement 0
	playse SE_M_EXPLOSION
	msgbox %(P)s_Text_YoureIgnoringMe, MSGBOX_DEFAULT
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, %(P)s_Movement_KeepPlayerInRoom
	waitmovement 0
	delay 4
	turnobject LOCALID_TRICK_MASTER, DIR_EAST
	releaseall
	end

%(P)s_Movement_KeepPlayerInRoom:
	walk_down
	step_end

%(P)s_Movement_TrickMasterSurprise:
	jump_in_place_left
	step_end

%(P)s_Movement_TrickMasterSpin:
	face_up
	delay_4
	face_left
	delay_4
	face_down
	delay_4
	face_right
	delay_4
	step_end

%(P)s_Movement_TrickMasterJumpAway:
	face_up
	disable_anim
	slide_up
	slide_up
	slide_up
	slide_up
	slide_up
	slide_up
	step_end

""" % {"P": P}
    scr = ".set LOCALID_TRICK_MASTER, 1\n\n" + scr
    need = ["YouveMadeItToMe"] + list(names.values()) + ["YouHaveEarnedThisReward", "MakeNewTricksToStumpYou", "AllNightPolishingFloors", "FountainOfIdeasRunDry",
            "DefeatedMeEeveeReward", "LeavingOnJourney", "NoRoomForThis", "YoureIgnoringMe"]
    for k in need:
        scr += text_def("%s_Text_%s" % (P, k), texts["%s_Text_%s" % (P, k)]) + "\n"
    scr += text_def(P + "_Text_OneMoreGift", "Oh, you're still here? Wonderful!\\nActually, there is one more gift.\\pA keepsake for your achievements.\\nTake this STAR PIECE!$")
    (WT / "data/maps" / P / "scripts.inc").write_text(scr)
    mj = jload(WT / "data/maps" / P / "map.json")
    mj["object_events"] = [{"graphics_id": "OBJ_EVENT_GFX_MAN", "x": 4, "y": 5, "elevation": 3, "movement_type": "MOVEMENT_TYPE_FACE_RIGHT", "movement_range_x": 0,
                            "movement_range_y": 0, "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0",
                            "script": P + "_EventScript_TrickMaster", "flag": "FLAG_TRICK_HOUSE_MASTER_GONE", "type": "object"}]
    mj["coord_events"] = [{"type": "trigger", "x": 2, "y": 2, "elevation": 3, "var": "VAR_TEMP_4", "var_value": "0", "script": P + "_EventScript_TrickMasterExitTrigger"}]
    jsave(WT / "data/maps" / P / "map.json", mj)
    p1()


# ---------------------------------------------------------------------------------------------------------------- Puzzle 1 refresh
def p1():
    P = "Route110_TrickHousePuzzle1"
    f = WT / "data/maps" / P / "scripts.inc"
    s = f.read_text()
    s = s.replace("	goto_if_set FLAG_HREACH_TRICK1_OPEN, Route110_TrickHousePuzzle1_EventScript_OpenDoor\n", "	goto_if_eq VAR_TRICK_HOUSE_SCROLL, 1, Route110_TrickHousePuzzle1_EventScript_OpenDoor\n")
    s = s.replace("	goto_if_set FLAG_HREACH_TRICK1_OPEN, Route110_TrickHousePuzzle1_EventScript_ReadScrollAgain\n", "	goto_if_eq VAR_TRICK_HOUSE_SCROLL, 1, Route110_TrickHousePuzzle1_EventScript_ReadScrollAgain\n")
    s = s.replace("	setflag FLAG_HREACH_TRICK1_OPEN\n", "	setvar VAR_TRICK_HOUSE_SCROLL, 1\n")
    s = s.replace("setmetatile 13, 1, 670, FALSE", "setmetatile 13, 1, %d, FALSE" % STAIRS_ID)
    s = s.replace("@ v3-hoenn-reach: Emerald's scroll + door were dropped (the exit stairs stayed a wall). 670 = converted\n@ METATILE_TrickHousePuzzle_Stairs_Down (tools_hns/htrain/extend_tileset.py).",
                  "@ v3-hoenn-reach: Emerald's scroll + door were dropped (the exit stairs stayed a wall). %d = converted METATILE_TrickHousePuzzle_Stairs_Down\n@ (the tileset holds all of Emerald's metatiles in order since v3-trick-house: FR id = EL id + 128). VAR_TRICK_HOUSE_SCROLL replaces FLAG_HREACH_TRICK1_OPEN." % STAIRS_ID)
    f.write_text(s)


# ---------------------------------------------------------------------------------------------------------------- puzzle rooms
def conv_blocks(bl):
    return [(v & 0xFC00) | ((v & 0x3FF) + SHIFT if (v & 0x3FF) >= 512 else (v & 0x3FF)) for v in bl]


def mapname(n):
    return "Route110_TrickHousePuzzle%d" % n


def port(n):
    P = mapname(n)
    ej = jload(EL / "data/maps" / P / "map.json")
    L = {l["id"]: l for l in jload(EL / "data/layouts/layouts.json")["layouts"]}
    l = L[ej["layout"]]
    lid = "LAYOUT_ROUTE110_TRICK_HOUSE_PUZZLE%d" % n
    # ---- layout
    d = WT / "data/layouts" / P
    d.mkdir(parents=True, exist_ok=True)
    (d / "map.bin").write_bytes(b"".join(struct.pack("<H", v) for v in conv_blocks(blocks(EL / l["blockdata_filepath"]))))
    (d / "border.bin").write_bytes(b"".join(struct.pack("<H", v) for v in conv_blocks(blocks(EL / l["border_filepath"]))))
    lp = WT / "data/layouts/layouts.json"
    LJ = jload(lp)
    ent = {"id": lid, "name": P + "_Layout", "width": l["width"], "height": l["height"], "border_width": 2, "border_height": 2,
           "primary_tileset": "gTileset_HoennIntBuilding", "secondary_tileset": "gTileset_HoennIntTrickHousePuzzleBuilding",
           "border_filepath": "data/layouts/%s/border.bin" % P, "blockdata_filepath": "data/layouts/%s/map.bin" % P}
    for i, x in enumerate(LJ["layouts"]):
        if x.get("id") == lid:
            LJ["layouts"][i] = ent
            break
    else:
        LJ["layouts"].append(ent)
    jsave(lp, LJ)
    # ---- map groups (append to the last Hoenn interior group)
    gp = WT / "data/maps/map_groups.json"
    G = jload(gp)
    if not any(P in v for k, v in G.items() if k.startswith("gMapGroup")):
        G["gMapGroup_HoennInterior3"].append(P)
        jsave(gp, G)
    # ---- map json
    texts = el_text_blocks(EL / "data/maps" / P / "scripts.inc")
    m = {"id": MAP_CONST(n), "name": P, "layout": lid, "music": "MUS_HOENN_TRICK_HOUSE", "region_map_section": "MAPSEC_ROUTE_110", "requires_flash": False,
         "map_type": "MAP_TYPE_INDOOR", "allow_cycling": False, "allow_escaping": False, "allow_running": False, "show_map_name": False,
         "weather": "WEATHER_NONE", "floor_number": 0, "battle_scene": "MAP_BATTLE_SCENE_NORMAL"}
    objs = []
    for o in ej["object_events"]:
        g = o["graphics_id"].replace("OBJ_EVENT_GFX_", "")
        script = o["script"]
        fr = SPRITE.get(g, g)
        if g == "TRICK_HOUSE_STATUE":
            fr = "TRICK_HOUSE_STATUE"          # added by v3-trick-house (puzzle 7)
        gfx = "OBJ_EVENT_GFX_" + fr
        if script.endswith(tuple("_" + t.capitalize() for t in sum(PUZ_TRAINERS.values(), []))) or o["trainer_type"] == "TRAINER_TYPE_NORMAL":
            pass
        assert fr and (gfx in FR_GFX or fr == "TRICK_HOUSE_STATUE"), (P, g, fr)
        mov = o["movement_type"]
        assert mov in FR_MOV, mov
        flag = o["flag"]
        if flag.startswith("FLAG_ITEM_TRICK_HOUSE_PUZZLE"):
            assert flag in ITEM_FLAG_ALL, flag
        e = {"graphics_id": gfx, "x": o["x"], "y": o["y"], "elevation": o["elevation"], "movement_type": mov, "movement_range_x": o["movement_range_x"],
             "movement_range_y": o["movement_range_y"], "trainer_type": o["trainer_type"], "trainer_sight_or_berry_tree_id": o["trainer_sight_or_berry_tree_id"],
             "script": script, "flag": flag, "type": "object"}
        if script == "0x0":
            e["script"] = "Common_EventScript_NopReturn" if False else "0x0"
        objs.append(e)
    m["object_events"] = objs
    m["warp_events"] = [{"x": w["x"], "y": w["y"], "elevation": w["elevation"], "dest_map": w["dest_map"], "dest_warp_id": w["dest_warp_id"]} for w in ej["warp_events"]]
    m["coord_events"] = [{"type": "trigger", "x": c["x"], "y": c["y"], "elevation": c["elevation"], "var": c["var"], "var_value": c["var_value"], "script": c["script"]}
                         for c in ej["coord_events"]]
    m["bg_events"] = [{"type": "sign", "x": b["x"], "y": b["y"], "elevation": b["elevation"], "player_facing_dir": b["player_facing_dir"], "script": b["script"]}
                      for b in ej["bg_events"]]
    (WT / "data/maps" / P).mkdir(exist_ok=True)
    jsave(WT / "data/maps" / P / "map.json", m)
    # ---- scripts
    scr = build_scripts(n, P, texts, ej)
    (WT / "data/maps" / P / "scripts.inc").write_text(scr)
    inc = WT / "data/maps/hoenn_interior_map_scripts.inc"
    t = inc.read_text()
    line = '\t.include "data/maps/%s/scripts.inc"\n' % P
    if line not in t:
        anchor = '\t.include "data/maps/Route110_TrickHousePuzzle1/scripts.inc"\n'
        t = t.replace(anchor, anchor + line)
        inc.write_text(t)
    print("puzzle", n, "ported:", len(objs), "objects,", len(m["coord_events"]), "triggers")


ITEM_FLAG_ALL = {"FLAG_ITEM_TRICK_HOUSE_PUZZLE_%s" % k for k in ("2_WAVE_MAIL", "2_HARBOR_MAIL", "3_WOOD_MAIL", "3_SHADOW_MAIL", "4_MECH_MAIL", "6_GLITTER_MAIL",
                                                                   "7_TROPIC_MAIL", "8_BEAD_MAIL")}


def el_labels(path):
    """[(label, colons, body)] for every label of an EL scripts.inc, file order; the .set header lines come back as ('', '', text)"""
    out, cur = [], None
    for line in Path(path).read_text().splitlines(True):
        m = re.match(r"^(\w+)(::?)\s*$", line)
        if m:
            cur = [m.group(1), m.group(2), ""]
            out.append(cur)
        elif cur is not None:
            cur[2] += line
    return out


def build_scripts(n, P, texts, ej):
    labels = el_labels(EL / "data/maps" / P / "scripts.inc")
    t = (EL / "data/maps" / P / "scripts.inc").read_text()
    out = []
    pre = "".join(m.group(0) for m in re.finditer(r"^\.set \w+, \d+\n", t, re.M))
    ms = [x for x in dict((l[0], l) for l in labels)[P + "_MapScripts"][2].splitlines() if "map_script" in x]
    if n == 7:      # Emerald's puzzle 7 keeps a lot of unused R/S Mossdeep-gym switch script (flags FR does not have): only the four colour buttons are live
        ms = []
        labels = [l for l in labels if re.search(r"_EventScript_(Yellow|Blue|Green|Purple)Button$", l[0]) or "_Text_" in l[0]
                  or "trainerbattle_single" in l[2] or l[0].startswith(P + "_EventScript_Item")]
    has_onload = any("MAP_SCRIPT_ON_LOAD" in x for x in ms)
    if not has_onload:
        ms.append("\tmap_script MAP_SCRIPT_ON_LOAD, %s_OnLoadDoor" % P)
    out.append((pre + "\n" if pre else "") + "%s_MapScripts::\n%s\n\t.byte 0\n" % (P, "\n".join("\t" + x.strip() for x in ms)))
    out.append("""@ v3 Trick House: the scroll sign opens the exit stairs (Emerald's locked door script is dropped; see tools_hns/htrick/port_puzzles.py)
%s_EventScript_OpenDoor::
	setmetatile 13, 1, %d, FALSE
	return
""" % (P, STAIRS_ID))
    if not has_onload:
        out.append("%s_OnLoadDoor:\n\tgoto_if_eq VAR_TRICK_HOUSE_SCROLL, 1, %s_EventScript_OpenDoor\n\tend\n" % (P, P))
    out.append("""%(P)s_EventScript_Scroll::
	lockall
	goto_if_eq VAR_TRICK_HOUSE_SCROLL, 1, %(P)s_EventScript_ReadScrollAgain
	msgbox %(P)s_Text_WroteSecretCodeLockOpened, MSGBOX_DEFAULT
	setvar VAR_TRICK_HOUSE_SCROLL, 1
	call %(P)s_EventScript_OpenDoor
	special DrawWholeMapView
	playse SE_UNLOCK
	releaseall
	end

%(P)s_EventScript_ReadScrollAgain::
	msgbox %(P)s_Text_ScrollAgain, MSGBOX_DEFAULT
	releaseall
	end
""" % {"P": P})
    for lab, colons, body in labels:
        if lab.endswith("_MapScripts") or "_Text_" in lab or lab.endswith("EventScript_Scroll") or lab.endswith("EventScript_FoundScroll"):
            continue
        if "trainerbattle_single" in body or lab.startswith(P + "_EventScript_Item"):
            continue
        if has_onload and lab.endswith("_OnLoad"):
            body = body.replace("call_if_eq VAR_TRICK_HOUSE_PUZZLE_7_STATE_2, 1, ", "call_if_eq VAR_TRICK_HOUSE_PUZZLE_7_STATE_2, 1, ")
        out.append("%s%s\n%s" % (lab, colons, conv_body(n, P, body)))
    for o in ej["object_events"]:
        if o["script"].startswith(P + "_EventScript_Item"):
            body = "\n".join(el.labels()[o["script"]])
            it = re.search(r"(?:finditem|giveitem) (ITEM_\w+)", body).group(1)
            out.append("%s::\n\tfinditem %s\n\tend\n" % (o["script"], it))
    for name in PUZ_TRAINERS.get(n, []):
        lab = "%s_EventScript_%s" % (P, name.capitalize())
        out.append("""%s::
	trainerbattle_single TRAINER_HTRICK_%s, %s_Text_%sIntro, %s_Text_%sDefeat
	msgbox %s_Text_%sPostBattle, MSGBOX_AUTOCLOSE
	end
""" % (lab, name, P, name.capitalize(), P, name.capitalize(), P, name.capitalize()))
    s = subst_metatiles("\n".join(out))
    tx = [text_def(lab, texts[lab]) for lab in texts if lab.startswith(P + "_Text_")]
    tx.append(text_def(P + "_Text_ScrollAgain", "The secret code is written on\\nthe door. The lock is open.$"))
    return s + "\n" + "\n".join(tx)


def conv_body(n, P, body):
    b = body
    b = b.replace("Common_Movement_FacePlayer", "Common_Movement_FacePlayer")
    b = re.sub(r"warp (MAP_\w+), 0, 21", r"warp \1, 0", b)
    b = re.sub(r"setvar VAR_TEMP_8, LOCALID_MECHADOLL_(\d)", r"setvar VAR_TEMP_8, LOCALID_MECHADOLL_\1", b)
    b = re.sub(r"MULTI_MECHADOLL(\d)_Q(\d)", r"MULTICHOICE_TRICK_QUIZ\1_\2", b)
    return b


if __name__ == "__main__":
    for a in sys.argv[1:]:
        if a == "master":
            master()
        else:
            port(int(a))
