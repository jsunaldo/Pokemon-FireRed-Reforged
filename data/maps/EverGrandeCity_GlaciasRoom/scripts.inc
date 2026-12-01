EverGrandeCity_GlaciasRoom_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, EverGrandeCity_GlaciasRoom_OnLoad
	map_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, EverGrandeCity_GlaciasRoom_OnWarp
	map_script MAP_SCRIPT_ON_FRAME_TABLE, EverGrandeCity_GlaciasRoom_OnFrame
	.byte 0

EverGrandeCity_GlaciasRoom_OnLoad:
	call_if_set FLAG_HLEAGUE_GLACIA, EverGrandeCity_GlaciasRoom_EventScript_SetExitDoorOpen
	call_if_eq VAR_HLEAGUE_STATE, 3, EverGrandeCity_GlaciasRoom_EventScript_CloseEntryDoor
	end

EverGrandeCity_GlaciasRoom_EventScript_SetExitDoorOpen::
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

EverGrandeCity_GlaciasRoom_EventScript_CloseEntryDoor::
	setmetatile 5, 12, 947, TRUE
	setmetatile 6, 12, 947, TRUE
	setmetatile 7, 12, 947, TRUE
	setmetatile 5, 13, 948, TRUE
	setmetatile 6, 13, 948, TRUE
	setmetatile 7, 13, 948, TRUE
	return

EverGrandeCity_GlaciasRoom_OnWarp:
	map_script_2 VAR_TEMP_1, 0, EverGrandeCity_GlaciasRoom_EventScript_PlayerTurnNorth
	.2byte 0

EverGrandeCity_GlaciasRoom_EventScript_PlayerTurnNorth::
	turnobject LOCALID_PLAYER, DIR_NORTH
	end

EverGrandeCity_GlaciasRoom_OnFrame:
	map_script_2 VAR_HLEAGUE_STATE, 2, EverGrandeCity_GlaciasRoom_EventScript_WalkInCloseDoor
	.2byte 0

EverGrandeCity_GlaciasRoom_EventScript_WalkInCloseDoor::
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
	setvar VAR_HLEAGUE_STATE, 3
	releaseall
	end

EverGrandeCity_GlaciasRoom_EventScript_Glacia::
	lock
	faceplayer
	goto_if_set FLAG_HLEAGUE_GLACIA, EverGrandeCity_GlaciasRoom_EventScript_PostBattleSpeech
	msgbox EverGrandeCity_GlaciasRoom_Text_IntroSpeech, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_HLEAGUE_GLACIA, EverGrandeCity_GlaciasRoom_Text_Defeat
	goto EverGrandeCity_GlaciasRoom_EventScript_Defeated
	end

EverGrandeCity_GlaciasRoom_EventScript_PostBattleSpeech::
	msgbox EverGrandeCity_GlaciasRoom_Text_PostBattleSpeech, MSGBOX_DEFAULT
	release
	end

EverGrandeCity_GlaciasRoom_EventScript_Defeated::
	setflag FLAG_HLEAGUE_GLACIA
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
	msgbox EverGrandeCity_GlaciasRoom_Text_PostBattleSpeech, MSGBOX_DEFAULT
	release
	end

EverGrandeCity_GlaciasRoom_Text_IntroSpeech:
	.string "Welcome, my name is GLACIA\n"
	.string "of the ELITE FOUR.\p"
	.string "I've traveled from afar to HOENN\n"
	.string "so that I may hone my ice skills.\p"
	.string "But all I have seen are challenges\n"
	.string "by weak TRAINERS and their\l"
	.string "POKéMON.\p"
	.string "What about you?\p"
	.string "It would please me to no end if I\n"
	.string "could go all out against you!$"

EverGrandeCity_GlaciasRoom_Text_Defeat:
	.string "You and your POKéMON...\n"
	.string "How hot your spirits burn!\p"
	.string "The all-consuming heat overwhelms.\p"
	.string "It's no surprise that my icy skills\n"
	.string "failed to harm you.$"

EverGrandeCity_GlaciasRoom_Text_PostBattleSpeech:
	.string "Advance to the next room.\p"
	.string "And there, confirm the truly fearsome\n"
	.string "side of the POKéMON LEAGUE.$"
