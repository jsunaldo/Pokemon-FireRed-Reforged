EverGrandeCity_DrakesRoom_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, EverGrandeCity_DrakesRoom_OnLoad
	map_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, EverGrandeCity_DrakesRoom_OnWarp
	map_script MAP_SCRIPT_ON_FRAME_TABLE, EverGrandeCity_DrakesRoom_OnFrame
	.byte 0

EverGrandeCity_DrakesRoom_OnLoad:
	call_if_set FLAG_HLEAGUE_DRAKE, EverGrandeCity_DrakesRoom_EventScript_SetExitDoorOpen
	call_if_eq VAR_HLEAGUE_STATE, 4, EverGrandeCity_DrakesRoom_EventScript_CloseEntryDoor
	end

EverGrandeCity_DrakesRoom_EventScript_SetExitDoorOpen::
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

EverGrandeCity_DrakesRoom_EventScript_CloseEntryDoor::
	setmetatile 5, 12, 947, TRUE
	setmetatile 6, 12, 947, TRUE
	setmetatile 7, 12, 947, TRUE
	setmetatile 5, 13, 948, TRUE
	setmetatile 6, 13, 948, TRUE
	setmetatile 7, 13, 948, TRUE
	return

EverGrandeCity_DrakesRoom_OnWarp:
	map_script_2 VAR_TEMP_1, 0, EverGrandeCity_DrakesRoom_EventScript_PlayerTurnNorth
	.2byte 0

EverGrandeCity_DrakesRoom_EventScript_PlayerTurnNorth::
	turnobject LOCALID_PLAYER, DIR_NORTH
	end

EverGrandeCity_DrakesRoom_OnFrame:
	map_script_2 VAR_HLEAGUE_STATE, 3, EverGrandeCity_DrakesRoom_EventScript_WalkInCloseDoor
	.2byte 0

EverGrandeCity_DrakesRoom_EventScript_WalkInCloseDoor::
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
	setvar VAR_HLEAGUE_STATE, 4
	releaseall
	end

EverGrandeCity_DrakesRoom_EventScript_Drake::
	lock
	faceplayer
	goto_if_set FLAG_HLEAGUE_DRAKE, EverGrandeCity_DrakesRoom_EventScript_PostBattleSpeech
	msgbox EverGrandeCity_DrakesRoom_Text_IntroSpeech, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_HLEAGUE_DRAKE, EverGrandeCity_DrakesRoom_Text_Defeat
	goto EverGrandeCity_DrakesRoom_EventScript_Defeated
	end

EverGrandeCity_DrakesRoom_EventScript_PostBattleSpeech::
	msgbox EverGrandeCity_DrakesRoom_Text_PostBattleSpeech, MSGBOX_DEFAULT
	release
	end

EverGrandeCity_DrakesRoom_EventScript_Defeated::
	setflag FLAG_HLEAGUE_DRAKE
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
	msgbox EverGrandeCity_DrakesRoom_Text_PostBattleSpeech, MSGBOX_DEFAULT
	release
	end

EverGrandeCity_DrakesRoom_Text_IntroSpeech:
	.string "I am the last of the POKéMON\n"
	.string "LEAGUE ELITE FOUR, DRAKE the\l"
	.string "DRAGON master!\p"
	.string "In their natural state, POKéMON are\n"
	.string "wild living things. They are free.\p"
	.string "At times, they hinder us.\n"
	.string "At times, they help us.\p"
	.string "For us to battle with POKéMON as\n"
	.string "partners, do you know what it takes?\p"
	.string "Do you know what is needed?\p"
	.string "If you don't, then you will never\n"
	.string "prevail over me!$"

EverGrandeCity_DrakesRoom_Text_Defeat:
	.string "Superb, it should be said.$"

EverGrandeCity_DrakesRoom_Text_PostBattleSpeech:
	.string "You deserve every credit for coming\n"
	.string "this far as a TRAINER of POKéMON.\p"
	.string "You do seem to know what is needed.\p"
	.string "Yes, what a TRAINER needs is a\n"
	.string "virtuous heart.\p"
	.string "POKéMON touch the good hearts of\n"
	.string "TRAINERS and learn good from wrong.\p"
	.string "They touch the good hearts of\n"
	.string "TRAINERS and grow strong.\p"
	.string "Go! Go onwards!\n"
	.string "The CHAMPION is waiting!$"
