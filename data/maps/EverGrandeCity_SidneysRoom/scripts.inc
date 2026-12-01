EverGrandeCity_SidneysRoom_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, EverGrandeCity_SidneysRoom_OnLoad
	map_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, EverGrandeCity_SidneysRoom_OnWarp
	map_script MAP_SCRIPT_ON_FRAME_TABLE, EverGrandeCity_SidneysRoom_OnFrame
	.byte 0

EverGrandeCity_SidneysRoom_OnLoad:
	call_if_set FLAG_HLEAGUE_SIDNEY, EverGrandeCity_SidneysRoom_EventScript_SetExitDoorOpen
	call_if_eq VAR_HLEAGUE_STATE, 1, EverGrandeCity_SidneysRoom_EventScript_CloseEntryDoor
	end

EverGrandeCity_SidneysRoom_EventScript_SetExitDoorOpen::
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

EverGrandeCity_SidneysRoom_EventScript_CloseEntryDoor::
	setmetatile 5, 12, 947, TRUE
	setmetatile 6, 12, 947, TRUE
	setmetatile 7, 12, 947, TRUE
	setmetatile 5, 13, 948, TRUE
	setmetatile 6, 13, 948, TRUE
	setmetatile 7, 13, 948, TRUE
	return

EverGrandeCity_SidneysRoom_OnWarp:
	map_script_2 VAR_TEMP_1, 0, EverGrandeCity_SidneysRoom_EventScript_PlayerTurnNorth
	.2byte 0

EverGrandeCity_SidneysRoom_EventScript_PlayerTurnNorth::
	turnobject LOCALID_PLAYER, DIR_NORTH
	end

EverGrandeCity_SidneysRoom_OnFrame:
	map_script_2 VAR_HLEAGUE_STATE, 0, EverGrandeCity_SidneysRoom_EventScript_WalkInCloseDoor
	.2byte 0

EverGrandeCity_SidneysRoom_EventScript_WalkInCloseDoor::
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
	setvar VAR_HLEAGUE_STATE, 1
	releaseall
	end

EverGrandeCity_SidneysRoom_EventScript_Sidney::
	lock
	faceplayer
	goto_if_set FLAG_HLEAGUE_SIDNEY, EverGrandeCity_SidneysRoom_EventScript_PostBattleSpeech
	msgbox EverGrandeCity_SidneysRoom_Text_IntroSpeech, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_HLEAGUE_SIDNEY, EverGrandeCity_SidneysRoom_Text_Defeat
	goto EverGrandeCity_SidneysRoom_EventScript_Defeated
	end

EverGrandeCity_SidneysRoom_EventScript_PostBattleSpeech::
	msgbox EverGrandeCity_SidneysRoom_Text_PostBattleSpeech, MSGBOX_DEFAULT
	release
	end

EverGrandeCity_SidneysRoom_EventScript_Defeated::
	setflag FLAG_HLEAGUE_SIDNEY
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
	msgbox EverGrandeCity_SidneysRoom_Text_PostBattleSpeech, MSGBOX_DEFAULT
	release
	end

EverGrandeCity_SidneysRoom_Text_IntroSpeech:
	.string "Welcome, challenger!\n"
	.string "I'm SIDNEY of the ELITE FOUR.\p"
	.string "I like that look you're giving me.\n"
	.string "I guess you'll give me a good\l"
	.string "match. That's good! Looking real\l"
	.string "good!\p"
	.string "All right! You and me, let's enjoy\n"
	.string "a battle that can only be staged\l"
	.string "here in the POKéMON LEAGUE!$"

EverGrandeCity_SidneysRoom_Text_Defeat:
	.string "Well, how do you like that? I lost!\n"
	.string "Eh, it was fun, so it doesn't matter.$"

EverGrandeCity_SidneysRoom_Text_PostBattleSpeech:
	.string "Well, listen to what this loser has\n"
	.string "to say.\p"
	.string "You've got what it takes to go far.\n"
	.string "Now, go on to the next room and\l"
	.string "enjoy your next battle!$"
