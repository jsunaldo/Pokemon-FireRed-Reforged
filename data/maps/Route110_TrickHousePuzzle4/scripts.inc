Route110_TrickHousePuzzle4_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, Route110_TrickHousePuzzle4_OnLoadDoor
	.byte 0

@ v3 Trick House: the scroll sign opens the exit stairs (Emerald's locked door script is dropped; see tools_hns/htrick/port_puzzles.py)
Route110_TrickHousePuzzle4_EventScript_OpenDoor::
	setmetatile 13, 1, 651, FALSE
	return

Route110_TrickHousePuzzle4_OnLoadDoor:
	goto_if_eq VAR_TRICK_HOUSE_SCROLL, 1, Route110_TrickHousePuzzle4_EventScript_OpenDoor
	end

Route110_TrickHousePuzzle4_EventScript_Scroll::
	lockall
	goto_if_eq VAR_TRICK_HOUSE_SCROLL, 1, Route110_TrickHousePuzzle4_EventScript_ReadScrollAgain
	msgbox Route110_TrickHousePuzzle4_Text_WroteSecretCodeLockOpened, MSGBOX_DEFAULT
	setvar VAR_TRICK_HOUSE_SCROLL, 1
	call Route110_TrickHousePuzzle4_EventScript_OpenDoor
	special DrawWholeMapView
	playse SE_UNLOCK
	releaseall
	end

Route110_TrickHousePuzzle4_EventScript_ReadScrollAgain::
	msgbox Route110_TrickHousePuzzle4_Text_ScrollAgain, MSGBOX_DEFAULT
	releaseall
	end

Route110_TrickHousePuzzle4_EventScript_ItemMechMail::
	finditem ITEM_MECH_MAIL
	end

Route110_TrickHousePuzzle4_EventScript_Cora::
	trainerbattle_single TRAINER_HTRICK_CORA, Route110_TrickHousePuzzle4_Text_CoraIntro, Route110_TrickHousePuzzle4_Text_CoraDefeat
	msgbox Route110_TrickHousePuzzle4_Text_CoraPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_TrickHousePuzzle4_EventScript_Paula::
	trainerbattle_single TRAINER_HTRICK_PAULA, Route110_TrickHousePuzzle4_Text_PaulaIntro, Route110_TrickHousePuzzle4_Text_PaulaDefeat
	msgbox Route110_TrickHousePuzzle4_Text_PaulaPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_TrickHousePuzzle4_EventScript_Yuji::
	trainerbattle_single TRAINER_HTRICK_YUJI, Route110_TrickHousePuzzle4_Text_YujiIntro, Route110_TrickHousePuzzle4_Text_YujiDefeat
	msgbox Route110_TrickHousePuzzle4_Text_YujiPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_TrickHousePuzzle4_Text_WroteSecretCodeLockOpened:
	.string "{PLAYER} wrote down the secret code\n"
	.string "on the door.\p"
	.string "“TRICK MASTER is cool.”\n"
	.string "... ... ... ... ... ... ... ...\p"
	.string "The lock clicked open!$"

Route110_TrickHousePuzzle4_Text_CoraIntro:
	.string "It's too much bother to think this\n"
	.string "out. I only wanted to battle!$"

Route110_TrickHousePuzzle4_Text_CoraDefeat:
	.string "Even though I lost, I still like\n"
	.string "battling the best!$"

Route110_TrickHousePuzzle4_Text_CoraPostBattle:
	.string "Wouldn't you agree? You would go\n"
	.string "anywhere if TRAINERS were there.$"

Route110_TrickHousePuzzle4_Text_YujiIntro:
	.string "Heh! Boulders like this, I can\n"
	.string "fling them through the air!$"

Route110_TrickHousePuzzle4_Text_YujiDefeat:
	.string "I can make boulders fly, but I\n"
	.string "can't solve the puzzle...$"

Route110_TrickHousePuzzle4_Text_YujiPostBattle:
	.string "My head has been pounded too much!\n"
	.string "What if it made me dumber than!\l"
	.string "already am!?$"

Route110_TrickHousePuzzle4_Text_PaulaIntro:
	.string "The TRICK HOUSE is getting\n"
	.string "trickier, isn't it?$"

Route110_TrickHousePuzzle4_Text_PaulaDefeat:
	.string "Aaak!$"

Route110_TrickHousePuzzle4_Text_PaulaPostBattle:
	.string "Has anyone made it to the end?$"

Route110_TrickHousePuzzle4_Text_ScrollAgain:
	.string "The secret code is written on\n"
	.string "the door. The lock is open.$"
