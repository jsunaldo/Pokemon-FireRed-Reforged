Route110_TrickHousePuzzle8_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, Route110_TrickHousePuzzle8_OnLoadDoor
	.byte 0

@ v3 Trick House: the scroll sign opens the exit stairs (Emerald's locked door script is dropped; see tools_hns/htrick/port_puzzles.py)
Route110_TrickHousePuzzle8_EventScript_OpenDoor::
	setmetatile 13, 1, 651, FALSE
	return

Route110_TrickHousePuzzle8_OnLoadDoor:
	goto_if_eq VAR_TRICK_HOUSE_SCROLL, 1, Route110_TrickHousePuzzle8_EventScript_OpenDoor
	end

Route110_TrickHousePuzzle8_EventScript_Scroll::
	lockall
	goto_if_eq VAR_TRICK_HOUSE_SCROLL, 1, Route110_TrickHousePuzzle8_EventScript_ReadScrollAgain
	msgbox Route110_TrickHousePuzzle8_Text_WroteSecretCodeLockOpened, MSGBOX_DEFAULT
	setvar VAR_TRICK_HOUSE_SCROLL, 1
	call Route110_TrickHousePuzzle8_EventScript_OpenDoor
	special DrawWholeMapView
	playse SE_UNLOCK
	releaseall
	end

Route110_TrickHousePuzzle8_EventScript_ReadScrollAgain::
	msgbox Route110_TrickHousePuzzle8_Text_ScrollAgain, MSGBOX_DEFAULT
	releaseall
	end

Route110_TrickHousePuzzle8_EventScript_ItemBeadMail::
	finditem ITEM_BEAD_MAIL
	end

Route110_TrickHousePuzzle8_EventScript_Vincent::
	trainerbattle_single TRAINER_HTRICK_VINCENT, Route110_TrickHousePuzzle8_Text_VincentIntro, Route110_TrickHousePuzzle8_Text_VincentDefeat
	msgbox Route110_TrickHousePuzzle8_Text_VincentPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_TrickHousePuzzle8_EventScript_Keira::
	trainerbattle_single TRAINER_HTRICK_KEIRA, Route110_TrickHousePuzzle8_Text_KeiraIntro, Route110_TrickHousePuzzle8_Text_KeiraDefeat
	msgbox Route110_TrickHousePuzzle8_Text_KeiraPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_TrickHousePuzzle8_EventScript_Leroy::
	trainerbattle_single TRAINER_HTRICK_LEROY, Route110_TrickHousePuzzle8_Text_LeroyIntro, Route110_TrickHousePuzzle8_Text_LeroyDefeat
	msgbox Route110_TrickHousePuzzle8_Text_LeroyPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_TrickHousePuzzle8_Text_WroteSecretCodeLockOpened:
	.string "{PLAYER} wrote down the secret code\n"
	.string "on the door.\p"
	.string "“TRICK MASTER I love.”\n"
	.string "... ... ... ... ... ... ... ...\p"
	.string "The lock clicked open!$"

Route110_TrickHousePuzzle8_Text_VincentIntro:
	.string "Not many TRAINERS have made it\n"
	.string "this far.$"

Route110_TrickHousePuzzle8_Text_VincentDefeat:
	.string "That must mean you're tough,\n"
	.string "too...$"

Route110_TrickHousePuzzle8_Text_VincentPostBattle:
	.string "You've beaten the POKéMON LEAGUE\n"
	.string "CHAMPION? That's too much!$"

Route110_TrickHousePuzzle8_Text_KeiraIntro:
	.string "Consider yourself lucky to be\n"
	.string "battling me!$"

Route110_TrickHousePuzzle8_Text_KeiraDefeat:
	.string "This isn't right!\n"
	.string "I can't lose!$"

Route110_TrickHousePuzzle8_Text_KeiraPostBattle:
	.string "It's a miracle that you beat me.\n"
	.string "You can brag about it.$"

Route110_TrickHousePuzzle8_Text_LeroyIntro:
	.string "You've been slugging through the\n"
	.string "TRICK HOUSE challenge, too.$"

Route110_TrickHousePuzzle8_Text_LeroyDefeat:
	.string "I see... You possess an\n"
	.string "extraordinary style.$"

Route110_TrickHousePuzzle8_Text_LeroyPostBattle:
	.string "Seeing someone like you should\n"
	.string "please the TRICK MASTER.$"

Route110_TrickHousePuzzle8_Text_ScrollAgain:
	.string "The secret code is written on\n"
	.string "the door. The lock is open.$"
