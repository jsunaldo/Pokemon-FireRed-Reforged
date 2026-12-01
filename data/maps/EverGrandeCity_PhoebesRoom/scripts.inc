EverGrandeCity_PhoebesRoom_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, EverGrandeCity_PhoebesRoom_OnLoad
	map_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, EverGrandeCity_PhoebesRoom_OnWarp
	map_script MAP_SCRIPT_ON_FRAME_TABLE, EverGrandeCity_PhoebesRoom_OnFrame
	.byte 0

EverGrandeCity_PhoebesRoom_OnLoad:
	call_if_set FLAG_HLEAGUE_PHOEBE, EverGrandeCity_PhoebesRoom_EventScript_SetExitDoorOpen
	call_if_eq VAR_HLEAGUE_STATE, 2, EverGrandeCity_PhoebesRoom_EventScript_CloseEntryDoor
	end

EverGrandeCity_PhoebesRoom_EventScript_SetExitDoorOpen::
	setmetatile 6, 1, 942, FALSE
	setmetatile 6, 2, 943, FALSE
	setmetatile 0, 2, 950, TRUE
	setmetatile 1, 2, 949, TRUE
	setmetatile 2, 2, 950, TRUE
	setmetatile 3, 2, 949, TRUE
	setmetatile 4, 2, 950, TRUE
	setmetatile 8, 2, 949, TRUE
	setmetatile 9, 2, 950, TRUE
	setmetatile 10, 2, 949, TRUE
	setmetatile 11, 2, 950, TRUE
	setmetatile 12, 2, 949, TRUE
	return

EverGrandeCity_PhoebesRoom_EventScript_CloseEntryDoor::
	setmetatile 5, 12, 947, TRUE
	setmetatile 6, 12, 947, TRUE
	setmetatile 7, 12, 947, TRUE
	setmetatile 5, 13, 948, TRUE
	setmetatile 6, 13, 948, TRUE
	setmetatile 7, 13, 948, TRUE
	return

EverGrandeCity_PhoebesRoom_OnWarp:
	map_script_2 VAR_TEMP_1, 0, EverGrandeCity_PhoebesRoom_EventScript_PlayerTurnNorth
	.2byte 0

EverGrandeCity_PhoebesRoom_EventScript_PlayerTurnNorth::
	turnobject LOCALID_PLAYER, DIR_NORTH
	end

EverGrandeCity_PhoebesRoom_OnFrame:
	map_script_2 VAR_HLEAGUE_STATE, 1, EverGrandeCity_PhoebesRoom_EventScript_WalkInCloseDoor
	.2byte 0

EverGrandeCity_PhoebesRoom_EventScript_WalkInCloseDoor::
	lockall
	applymovement LOCALID_PLAYER, HoennLeague_Movement_WalkUp6
	waitmovement 0
	playse SE_TRUCK_DOOR
	setmetatile 5, 12, 947, TRUE
	setmetatile 6, 12, 947, TRUE
	setmetatile 7, 12, 947, TRUE
	setmetatile 5, 13, 948, TRUE
	setmetatile 6, 13, 948, TRUE
	setmetatile 7, 13, 948, TRUE
	special DrawWholeMapView
	setvar VAR_HLEAGUE_STATE, 2
	releaseall
	end

EverGrandeCity_PhoebesRoom_EventScript_Phoebe::
	lock
	faceplayer
	goto_if_set FLAG_HLEAGUE_PHOEBE, EverGrandeCity_PhoebesRoom_EventScript_PostBattleSpeech
	msgbox EverGrandeCity_PhoebesRoom_Text_IntroSpeech, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_HLEAGUE_PHOEBE, EverGrandeCity_PhoebesRoom_Text_Defeat
	goto EverGrandeCity_PhoebesRoom_EventScript_Defeated
	end

EverGrandeCity_PhoebesRoom_EventScript_PostBattleSpeech::
	msgbox EverGrandeCity_PhoebesRoom_Text_PostBattleSpeech, MSGBOX_DEFAULT
	release
	end

EverGrandeCity_PhoebesRoom_EventScript_Defeated::
	setflag FLAG_HLEAGUE_PHOEBE
	applymovement LOCALID_PLAYER, Common_Movement_Delay32
	waitmovement 0
	playse SE_DOOR
	setmetatile 6, 1, 942, FALSE
	setmetatile 6, 2, 943, FALSE
	setmetatile 0, 2, 950, TRUE
	setmetatile 1, 2, 949, TRUE
	setmetatile 2, 2, 950, TRUE
	setmetatile 3, 2, 949, TRUE
	setmetatile 4, 2, 950, TRUE
	setmetatile 8, 2, 949, TRUE
	setmetatile 9, 2, 950, TRUE
	setmetatile 10, 2, 949, TRUE
	setmetatile 11, 2, 950, TRUE
	setmetatile 12, 2, 949, TRUE
	special DrawWholeMapView
	msgbox EverGrandeCity_PhoebesRoom_Text_PostBattleSpeech, MSGBOX_DEFAULT
	release
	end

EverGrandeCity_PhoebesRoom_Text_IntroSpeech:
	.string "Ahahaha!\p"
	.string "I'm PHOEBE of the ELITE FOUR.\n"
	.string "I did my training on MT. PYRE.\p"
	.string "While I trained, I gained the ability\n"
	.string "to commune with GHOST-type POKéMON.\p"
	.string "Yes, the bond I developed with\n"
	.string "POKéMON is extremely tight.\p"
	.string "So, come on, just try and see if\n"
	.string "you can even inflict damage on my\l"
	.string "POKéMON!$"

EverGrandeCity_PhoebesRoom_Text_Defeat:
	.string "Oh, darn.\n"
	.string "I've gone and lost.$"

EverGrandeCity_PhoebesRoom_Text_PostBattleSpeech:
	.string "There's a definite bond between you\n"
	.string "and your POKéMON, too.\p"
	.string "I didn't recognize it, so it's only\n"
	.string "natural that I lost.\p"
	.string "Yup, I'd like to see how far your\n"
	.string "bond will carry you.\p"
	.string "Go ahead, move on to the next room.$"
