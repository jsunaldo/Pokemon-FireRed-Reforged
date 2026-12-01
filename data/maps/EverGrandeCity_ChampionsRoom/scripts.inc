EverGrandeCity_ChampionsRoom_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, EverGrandeCity_ChampionsRoom_OnLoad
	map_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, EverGrandeCity_ChampionsRoom_OnWarp
	map_script MAP_SCRIPT_ON_FRAME_TABLE, EverGrandeCity_ChampionsRoom_OnFrame
	.byte 0

EverGrandeCity_ChampionsRoom_OnLoad:
	call_if_set FLAG_HLEAGUE_STEVEN, EverGrandeCity_ChampionsRoom_EventScript_SetExitDoorOpen
	end

EverGrandeCity_ChampionsRoom_EventScript_SetExitDoorOpen::
	setmetatile 6, 1, 951, FALSE
	setmetatile 6, 2, 952, FALSE
	return

EverGrandeCity_ChampionsRoom_OnWarp:
	map_script_2 VAR_TEMP_1, 0, EverGrandeCity_ChampionsRoom_EventScript_PlayerTurnNorth
	.2byte 0

EverGrandeCity_ChampionsRoom_EventScript_PlayerTurnNorth::
	turnobject LOCALID_PLAYER, DIR_NORTH
	end

EverGrandeCity_ChampionsRoom_OnFrame:
	map_script_2 VAR_HLEAGUE_STATE, 4, EverGrandeCity_ChampionsRoom_EventScript_EnterRoom
	.2byte 0

EverGrandeCity_ChampionsRoom_EventScript_EnterRoom::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkUp4
	waitmovement 0
	delay 40
	applymovement LOCALID_PLAYER, HoennLeague_Movement_WalkUp2
	waitmovement 0
	setvar VAR_HLEAGUE_STATE, 5
	goto EverGrandeCity_ChampionsRoom_EventScript_Steven
	end

EverGrandeCity_ChampionsRoom_EventScript_Steven::
	lock
	faceplayer
	goto_if_set FLAG_HLEAGUE_STEVEN, EverGrandeCity_ChampionsRoom_EventScript_PostBattleSpeech
	msgbox EverGrandeCity_ChampionsRoom_Text_StevenIntroSpeech, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_HLEAGUE_STEVEN, EverGrandeCity_ChampionsRoom_Text_StevenDefeat
	goto EverGrandeCity_ChampionsRoom_EventScript_Defeated
	end

EverGrandeCity_ChampionsRoom_EventScript_PostBattleSpeech::
	msgbox EverGrandeCity_ChampionsRoom_Text_StevenPostBattleSpeech, MSGBOX_DEFAULT
	release
	end

EverGrandeCity_ChampionsRoom_EventScript_Defeated::
	setflag FLAG_HLEAGUE_STEVEN
	playse SE_DOOR
	setmetatile 6, 1, 951, FALSE
	setmetatile 6, 2, 952, FALSE
	special DrawWholeMapView
	msgbox EverGrandeCity_ChampionsRoom_Text_StevenPostBattleSpeech, MSGBOX_DEFAULT
	closemessage
	msgbox EverGrandeCity_ChampionsRoom_Text_StevenComeWithMe, MSGBOX_DEFAULT
	closemessage
	delay 30
	warp MAP_EVER_GRANDE_CITY_HALL_OF_FAME, 7, 16
	waitstate
	releaseall
	end

EverGrandeCity_ChampionsRoom_Text_StevenIntroSpeech:
	.string "STEVEN: Welcome, {PLAYER}.\p"
	.string "I was looking forward to seeing you\n"
	.string "here one day.\p"
	.string "You... What did you see on your\n"
	.string "journey with POKéMON?\p"
	.string "What did you feel, meeting so many\n"
	.string "other TRAINERS like you?\p"
	.string "What has awoken in you?\n"
	.string "I want you to hit me with it all!\p"
	.string "Now, bring it!$"

EverGrandeCity_ChampionsRoom_Text_StevenDefeat:
	.string "I, the CHAMPION, fall in defeat...\p"
	.string "Kudos to you, {PLAYER}!\p"
	.string "You are a truly noble POKéMON\n"
	.string "TRAINER!$"

EverGrandeCity_ChampionsRoom_Text_StevenPostBattleSpeech:
	.string "STEVEN: Congratulations!\p"
	.string "The feelings you have for your\n"
	.string "POKéMON...\p"
	.string "And the POKéMON that responded to\n"
	.string "those feelings with all their might...\p"
	.string "They came together as one, and created\n"
	.string "an even greater power.\p"
	.string "And thus, you were able to grasp\n"
	.string "victory today!\p"
	.string "You are rightfully the HOENN region's\n"
	.string "new...$"

EverGrandeCity_ChampionsRoom_Text_StevenComeWithMe:
	.string "STEVEN: {PLAYER}...\p"
	.string "No, the new CHAMPION!\p"
	.string "Come with me.$"
