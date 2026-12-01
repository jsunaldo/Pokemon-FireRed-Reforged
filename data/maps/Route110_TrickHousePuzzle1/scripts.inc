Route110_TrickHousePuzzle1_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, Route110_TrickHousePuzzle1_OnLoad
	.byte 0

@ v3-hoenn-reach: Emerald's scroll + door were dropped (the exit stairs stayed a wall). 651 = converted METATILE_TrickHousePuzzle_Stairs_Down
@ (the tileset holds all of Emerald's metatiles in order since v3-trick-house: FR id = EL id + 128). VAR_TRICK_HOUSE_SCROLL replaces FLAG_HREACH_TRICK1_OPEN.
Route110_TrickHousePuzzle1_OnLoad:
	goto_if_eq VAR_TRICK_HOUSE_SCROLL, 1, Route110_TrickHousePuzzle1_EventScript_OpenDoor
	end

Route110_TrickHousePuzzle1_EventScript_OpenDoor::
	setmetatile 13, 1, 651, FALSE
	return

Route110_TrickHousePuzzle1_EventScript_Item12::
	finditem ITEM_ORANGE_MAIL
	end

Route110_TrickHousePuzzle1_EventScript_SignStub0::
	lockall
	goto_if_eq VAR_TRICK_HOUSE_SCROLL, 1, Route110_TrickHousePuzzle1_EventScript_ReadScrollAgain
	msgbox Route110_TrickHousePuzzle1_Text_WroteSecretCodeLockOpened, MSGBOX_DEFAULT
	setvar VAR_TRICK_HOUSE_SCROLL, 1
	call Route110_TrickHousePuzzle1_EventScript_OpenDoor
	special DrawWholeMapView
	playse SE_UNLOCK
	releaseall
	end

Route110_TrickHousePuzzle1_EventScript_ReadScrollAgain::
	msgbox Route110_TrickHousePuzzle1_Text_ScrollAgain, MSGBOX_DEFAULT
	releaseall
	end

Route110_TrickHousePuzzle1_Text_WroteSecretCodeLockOpened:
	.string "{PLAYER} wrote down the secret\n"
	.string "code on the door.\p"
	.string "“TRICK MASTER is fabulous.”\n"
	.string "… … … … … … … …\p"
	.string "The lock clicked open!$"

Route110_TrickHousePuzzle1_Text_ScrollAgain:
	.string "The secret code is written on\n"
	.string "the door. The lock is open.$"

Route110_TrickHousePuzzle1_EventScript_Sally::
	trainerbattle_single TRAINER_HR_SALLY, Route110_TrickHousePuzzle1_Text_SallyIntro, Route110_TrickHousePuzzle1_Text_SallyDefeat
	msgbox Route110_TrickHousePuzzle1_Text_SallyPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_TrickHousePuzzle1_EventScript_Eddie::
	trainerbattle_single TRAINER_HR_EDDIE, Route110_TrickHousePuzzle1_Text_EddieIntro, Route110_TrickHousePuzzle1_Text_EddieDefeat
	msgbox Route110_TrickHousePuzzle1_Text_EddiePostBattle, MSGBOX_AUTOCLOSE
	end

Route110_TrickHousePuzzle1_EventScript_Robin::
	trainerbattle_single TRAINER_HR_ROBIN, Route110_TrickHousePuzzle1_Text_RobinIntro, Route110_TrickHousePuzzle1_Text_RobinDefeat
	msgbox Route110_TrickHousePuzzle1_Text_RobinPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_TrickHousePuzzle1_Text_SallyIntro:
	.string "I'll hack and slash my way to\n"
	.string "victory with the MACHETE we just\l"
	.string "got!$"

Route110_TrickHousePuzzle1_Text_SallyDefeat:
	.string "Why are you so serious?$"

Route110_TrickHousePuzzle1_Text_SallyPostBattle:
	.string "I never get tired of hacking\n"
	.string "and slashing!$"

Route110_TrickHousePuzzle1_Text_EddieIntro:
	.string "I wandered into this weird house\n"
	.string "by accident...$"

Route110_TrickHousePuzzle1_Text_EddieDefeat:
	.string "And now I've lost...$"

Route110_TrickHousePuzzle1_Text_EddiePostBattle:
	.string "I lost my way, I lost a battle, and\n"
	.string "I'm now even more lost... I can't\l"
	.string "get out...$"

Route110_TrickHousePuzzle1_Text_RobinIntro:
	.string "Just who is the TRICK MASTER?$"

Route110_TrickHousePuzzle1_Text_RobinDefeat:
	.string "I lost while I was lost in thought!$"

Route110_TrickHousePuzzle1_Text_RobinPostBattle:
	.string "You're strong!\n"
	.string "Just who are you?$"

Route110_TrickHousePuzzle1_Text_SignStub0:
	.string "A scroll hangs on the wall.\p"
	.string "The writing is too faded to read.$"
