Route110_TrickHousePuzzle3_MapScripts::
	map_script MAP_SCRIPT_ON_RESUME, Route110_TrickHousePuzzle3_OnResume
	map_script MAP_SCRIPT_ON_TRANSITION, Route110_TrickHousePuzzle3_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, Route110_TrickHousePuzzle3_OnLoadDoor
	.byte 0

@ v3 Trick House: the scroll sign opens the exit stairs (Emerald's locked door script is dropped; see tools_hns/htrick/port_puzzles.py)
Route110_TrickHousePuzzle3_EventScript_OpenDoor::
	setmetatile 13, 1, 651, FALSE
	return

Route110_TrickHousePuzzle3_OnLoadDoor:
	goto_if_eq VAR_TRICK_HOUSE_SCROLL, 1, Route110_TrickHousePuzzle3_EventScript_OpenDoor
	end

Route110_TrickHousePuzzle3_EventScript_Scroll::
	lockall
	goto_if_eq VAR_TRICK_HOUSE_SCROLL, 1, Route110_TrickHousePuzzle3_EventScript_ReadScrollAgain
	msgbox Route110_TrickHousePuzzle3_Text_WroteSecretCodeLockOpened, MSGBOX_DEFAULT
	setvar VAR_TRICK_HOUSE_SCROLL, 1
	call Route110_TrickHousePuzzle3_EventScript_OpenDoor
	special DrawWholeMapView
	playse SE_UNLOCK
	releaseall
	end

Route110_TrickHousePuzzle3_EventScript_ReadScrollAgain::
	msgbox Route110_TrickHousePuzzle3_Text_ScrollAgain, MSGBOX_DEFAULT
	releaseall
	end

Route110_TrickHousePuzzle3_OnResume:
	call Route110_TrickHousePuzzle3_EventScript_UpdateButtonMetatiles
	call_if_eq VAR_TEMP_9, 0, Route110_TrickHousePuzzle3_EventScript_SetDoorsState0
	call_if_eq VAR_TEMP_9, 1, Route110_TrickHousePuzzle3_EventScript_SetDoorsState1
	end


Route110_TrickHousePuzzle3_OnTransition:
	setvar VAR_TEMP_1, 0
	setvar VAR_TEMP_2, 0
	setvar VAR_TEMP_3, 0
	setvar VAR_TEMP_4, 0
	setvar VAR_TEMP_8, 0
	setvar VAR_TEMP_9, 0
	end


Route110_TrickHousePuzzle3_EventScript_UpdateButtonMetatiles::
	setmetatile 4, 14, 728, FALSE
	setmetatile 3, 11, 728, FALSE
	setmetatile 12, 5, 728, FALSE
	setmetatile 8, 2, 728, FALSE
	call_if_eq VAR_TEMP_8, 1, Route110_TrickHousePuzzle3_EventScript_PressedButton1Metatile
	call_if_eq VAR_TEMP_8, 2, Route110_TrickHousePuzzle3_EventScript_PressedButton2Metatile
	call_if_eq VAR_TEMP_8, 3, Route110_TrickHousePuzzle3_EventScript_PressedButton3Metatile
	call_if_eq VAR_TEMP_8, 4, Route110_TrickHousePuzzle3_EventScript_PressedButton4Metatile
	return


Route110_TrickHousePuzzle3_EventScript_PressedButton1Metatile::
	setmetatile 4, 14, 729, FALSE
	return


Route110_TrickHousePuzzle3_EventScript_PressedButton2Metatile::
	setmetatile 3, 11, 729, FALSE
	return


Route110_TrickHousePuzzle3_EventScript_PressedButton3Metatile::
	setmetatile 12, 5, 729, FALSE
	return


Route110_TrickHousePuzzle3_EventScript_PressedButton4Metatile::
	setmetatile 8, 2, 729, FALSE
	return


Route110_TrickHousePuzzle3_EventScript_SetDoorsState0::
	setmetatile 1, 6, 715, FALSE
	setmetatile 2, 6, 716, FALSE
	setmetatile 1, 7, 723, FALSE
	setmetatile 2, 7, 724, FALSE
	setmetatile 1, 9, 715, FALSE
	setmetatile 2, 9, 716, FALSE
	setmetatile 1, 10, 723, FALSE
	setmetatile 2, 10, 724, FALSE
	setmetatile 4, 15, 715, FALSE
	setmetatile 5, 15, 716, FALSE
	setmetatile 4, 16, 723, FALSE
	setmetatile 5, 16, 724, FALSE
	setmetatile 13, 9, 715, FALSE
	setmetatile 14, 9, 716, FALSE
	setmetatile 13, 10, 723, FALSE
	setmetatile 14, 10, 724, FALSE
	setmetatile 13, 15, 715, FALSE
	setmetatile 14, 15, 716, FALSE
	setmetatile 13, 16, 723, FALSE
	setmetatile 14, 16, 724, FALSE
	setmetatile 3, 7, 717, TRUE
	setmetatile 3, 8, 725, FALSE
	setmetatile 3, 13, 717, TRUE
	setmetatile 3, 14, 725, FALSE
	setmetatile 6, 4, 717, TRUE
	setmetatile 6, 5, 725, FALSE
	setmetatile 9, 16, 717, TRUE
	setmetatile 9, 17, 725, FALSE
	setmetatile 12, 7, 717, TRUE
	setmetatile 12, 8, 725, FALSE
	setmetatile 1, 3, 696, FALSE
	setmetatile 2, 3, 697, FALSE
	setmetatile 1, 4, 704, TRUE
	setmetatile 2, 4, 705, TRUE
	setmetatile 1, 12, 696, FALSE
	setmetatile 2, 12, 697, FALSE
	setmetatile 1, 13, 704, TRUE
	setmetatile 2, 13, 705, TRUE
	setmetatile 4, 6, 696, FALSE
	setmetatile 5, 6, 697, FALSE
	setmetatile 4, 7, 704, TRUE
	setmetatile 5, 7, 705, TRUE
	setmetatile 4, 12, 696, FALSE
	setmetatile 5, 12, 697, FALSE
	setmetatile 4, 13, 704, TRUE
	setmetatile 5, 13, 705, TRUE
	setmetatile 4, 18, 696, FALSE
	setmetatile 5, 18, 697, FALSE
	setmetatile 4, 19, 704, TRUE
	setmetatile 5, 19, 705, TRUE
	setmetatile 7, 9, 696, FALSE
	setmetatile 8, 9, 697, FALSE
	setmetatile 7, 10, 704, TRUE
	setmetatile 8, 10, 705, TRUE
	setmetatile 10, 6, 696, FALSE
	setmetatile 11, 6, 697, FALSE
	setmetatile 10, 7, 704, TRUE
	setmetatile 11, 7, 705, TRUE
	setmetatile 10, 12, 696, FALSE
	setmetatile 11, 12, 697, FALSE
	setmetatile 10, 13, 704, TRUE
	setmetatile 11, 13, 705, TRUE
	setmetatile 10, 18, 696, FALSE
	setmetatile 11, 18, 697, FALSE
	setmetatile 10, 19, 704, TRUE
	setmetatile 11, 19, 705, TRUE
	setmetatile 13, 3, 696, FALSE
	setmetatile 14, 3, 697, FALSE
	setmetatile 13, 4, 704, TRUE
	setmetatile 14, 4, 705, TRUE
	setmetatile 3, 16, 698, TRUE
	setmetatile 3, 17, 706, TRUE
	setmetatile 9, 4, 698, TRUE
	setmetatile 9, 5, 706, TRUE
	return


Route110_TrickHousePuzzle3_EventScript_SetDoorsState1::
	setmetatile 1, 6, 699, FALSE
	setmetatile 2, 6, 700, FALSE
	setmetatile 1, 7, 707, TRUE
	setmetatile 2, 7, 708, TRUE
	setmetatile 1, 9, 699, FALSE
	setmetatile 2, 9, 700, FALSE
	setmetatile 1, 10, 707, TRUE
	setmetatile 2, 10, 708, TRUE
	setmetatile 4, 15, 699, FALSE
	setmetatile 5, 15, 700, FALSE
	setmetatile 4, 16, 707, TRUE
	setmetatile 5, 16, 708, TRUE
	setmetatile 13, 9, 699, FALSE
	setmetatile 14, 9, 700, FALSE
	setmetatile 13, 10, 707, TRUE
	setmetatile 14, 10, 708, TRUE
	setmetatile 13, 15, 699, FALSE
	setmetatile 14, 15, 700, FALSE
	setmetatile 13, 16, 707, TRUE
	setmetatile 14, 16, 708, TRUE
	setmetatile 3, 7, 701, TRUE
	setmetatile 3, 8, 709, TRUE
	setmetatile 3, 13, 701, TRUE
	setmetatile 3, 14, 709, TRUE
	setmetatile 6, 4, 701, TRUE
	setmetatile 6, 5, 709, TRUE
	setmetatile 9, 16, 701, TRUE
	setmetatile 9, 17, 709, TRUE
	setmetatile 12, 7, 701, TRUE
	setmetatile 12, 8, 709, TRUE
	setmetatile 1, 3, 712, FALSE
	setmetatile 2, 3, 713, FALSE
	setmetatile 1, 4, 720, FALSE
	setmetatile 2, 4, 721, FALSE
	setmetatile 1, 12, 712, FALSE
	setmetatile 2, 12, 713, FALSE
	setmetatile 1, 13, 720, FALSE
	setmetatile 2, 13, 721, FALSE
	setmetatile 4, 6, 712, FALSE
	setmetatile 5, 6, 713, FALSE
	setmetatile 4, 7, 720, FALSE
	setmetatile 5, 7, 721, FALSE
	setmetatile 4, 12, 712, FALSE
	setmetatile 5, 12, 713, FALSE
	setmetatile 4, 13, 720, FALSE
	setmetatile 5, 13, 721, FALSE
	setmetatile 4, 18, 712, FALSE
	setmetatile 5, 18, 713, FALSE
	setmetatile 4, 19, 720, FALSE
	setmetatile 5, 19, 721, FALSE
	setmetatile 7, 9, 712, FALSE
	setmetatile 8, 9, 713, FALSE
	setmetatile 7, 10, 720, FALSE
	setmetatile 8, 10, 721, FALSE
	setmetatile 10, 6, 712, FALSE
	setmetatile 11, 6, 713, FALSE
	setmetatile 10, 7, 720, FALSE
	setmetatile 11, 7, 721, FALSE
	setmetatile 10, 12, 712, FALSE
	setmetatile 11, 12, 713, FALSE
	setmetatile 10, 13, 720, FALSE
	setmetatile 11, 13, 721, FALSE
	setmetatile 10, 18, 712, FALSE
	setmetatile 11, 18, 713, FALSE
	setmetatile 10, 19, 720, FALSE
	setmetatile 11, 19, 721, FALSE
	setmetatile 13, 3, 712, FALSE
	setmetatile 14, 3, 713, FALSE
	setmetatile 13, 4, 720, FALSE
	setmetatile 14, 4, 721, FALSE
	setmetatile 3, 16, 714, TRUE
	setmetatile 3, 17, 722, FALSE
	setmetatile 9, 4, 714, TRUE
	setmetatile 9, 5, 722, FALSE
	return


Route110_TrickHousePuzzle3_EventScript_Button1::
	lockall
	setvar VAR_TEMP_8, 1
	goto Route110_TrickHousePuzzle3_EventScript_PressButton
	end


Route110_TrickHousePuzzle3_EventScript_Button2::
	lockall
	setvar VAR_TEMP_8, 2
	goto Route110_TrickHousePuzzle3_EventScript_PressButton
	end


Route110_TrickHousePuzzle3_EventScript_Button3::
	lockall
	setvar VAR_TEMP_8, 3
	goto Route110_TrickHousePuzzle3_EventScript_PressButton
	end


Route110_TrickHousePuzzle3_EventScript_Button4::
	lockall
	setvar VAR_TEMP_8, 4
	goto Route110_TrickHousePuzzle3_EventScript_PressButton
	end


Route110_TrickHousePuzzle3_EventScript_PressButton::
	call Route110_TrickHousePuzzle3_EventScript_SetButton
	playse SE_PIN
	call Route110_TrickHousePuzzle3_EventScript_UpdateButtonMetatiles
	goto Route110_TrickHousePuzzle3_EventScript_AlternateDoors
	end


Route110_TrickHousePuzzle3_EventScript_SetButton::
	setvar VAR_TEMP_1, 0
	setvar VAR_TEMP_2, 0
	setvar VAR_TEMP_3, 0
	setvar VAR_TEMP_4, 0
	call_if_eq VAR_TEMP_8, 1, Route110_TrickHousePuzzle3_EventScript_SetButton1
	call_if_eq VAR_TEMP_8, 2, Route110_TrickHousePuzzle3_EventScript_SetButton2
	call_if_eq VAR_TEMP_8, 3, Route110_TrickHousePuzzle3_EventScript_SetButton3
	call_if_eq VAR_TEMP_8, 4, Route110_TrickHousePuzzle3_EventScript_SetButton4
	return


Route110_TrickHousePuzzle3_EventScript_SetButton1::
	setvar VAR_TEMP_1, 1
	return


Route110_TrickHousePuzzle3_EventScript_SetButton2::
	setvar VAR_TEMP_2, 1
	return


Route110_TrickHousePuzzle3_EventScript_SetButton3::
	setvar VAR_TEMP_3, 1
	return


Route110_TrickHousePuzzle3_EventScript_SetButton4::
	setvar VAR_TEMP_4, 1
	return


Route110_TrickHousePuzzle3_EventScript_AlternateDoors::
	call_if_eq VAR_TEMP_9, 1, Route110_TrickHousePuzzle3_EventScript_SetDoorsState0
	call_if_eq VAR_TEMP_9, 0, Route110_TrickHousePuzzle3_EventScript_SetDoorsState1
	special DrawWholeMapView
	goto_if_eq VAR_TEMP_9, 1, Route110_TrickHousePuzzle3_EventScript_ClearAltDoorState
	goto_if_eq VAR_TEMP_9, 0, Route110_TrickHousePuzzle3_EventScript_SetAltDoorState
	end


Route110_TrickHousePuzzle3_EventScript_ClearAltDoorState::
	setvar VAR_TEMP_9, 0
	releaseall
	end


Route110_TrickHousePuzzle3_EventScript_SetAltDoorState::
	setvar VAR_TEMP_9, 1
	releaseall
	end


Route110_TrickHousePuzzle3_EventScript_ItemWoodMail::
	finditem ITEM_WOOD_MAIL
	end

Route110_TrickHousePuzzle3_EventScript_ItemShadowMail::
	finditem ITEM_SHADOW_MAIL
	end

Route110_TrickHousePuzzle3_EventScript_Justin::
	trainerbattle_single TRAINER_HTRICK_JUSTIN, Route110_TrickHousePuzzle3_Text_JustinIntro, Route110_TrickHousePuzzle3_Text_JustinDefeat
	msgbox Route110_TrickHousePuzzle3_Text_JustinPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_TrickHousePuzzle3_EventScript_Martha::
	trainerbattle_single TRAINER_HTRICK_MARTHA, Route110_TrickHousePuzzle3_Text_MarthaIntro, Route110_TrickHousePuzzle3_Text_MarthaDefeat
	msgbox Route110_TrickHousePuzzle3_Text_MarthaPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_TrickHousePuzzle3_EventScript_Alan::
	trainerbattle_single TRAINER_HTRICK_ALAN, Route110_TrickHousePuzzle3_Text_AlanIntro, Route110_TrickHousePuzzle3_Text_AlanDefeat
	msgbox Route110_TrickHousePuzzle3_Text_AlanPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_TrickHousePuzzle3_Text_WroteSecretCodeLockOpened:
	.string "{PLAYER} wrote down the secret code\n"
	.string "on the door.\p"
	.string "“TRICK MASTER is coveted.”\n"
	.string "... ... ... ... ... ... ... ...\p"
	.string "The lock clicked open!$"

Route110_TrickHousePuzzle3_Text_JustinIntro:
	.string "I keep coming back to this same\n"
	.string "place!$"

Route110_TrickHousePuzzle3_Text_JustinDefeat:
	.string "I'm already having trouble, and\n"
	.string "then you have to beat me? It's not\l"
	.string "fair!$"

Route110_TrickHousePuzzle3_Text_JustinPostBattle:
	.string "It's full of doors here! It's too\n"
	.string "small and dark in here! Help!$"

Route110_TrickHousePuzzle3_Text_MarthaIntro:
	.string "I don't know what's going on here.\n"
	.string "I'm starting to feel sad...$"

Route110_TrickHousePuzzle3_Text_MarthaDefeat:
	.string "You... You're awful!$"

Route110_TrickHousePuzzle3_Text_MarthaPostBattle:
	.string "I know I'm weak!\n"
	.string "And, I have no sense of direction!$"

Route110_TrickHousePuzzle3_Text_AlanIntro:
	.string "I don't get it. What would anyone\n"
	.string "want with a house this bizarre?$"

Route110_TrickHousePuzzle3_Text_AlanDefeat:
	.string "I don't get it.\n"
	.string "How did I lose?$"

Route110_TrickHousePuzzle3_Text_AlanPostBattle:
	.string "I don't get it.\n"
	.string "How many traps are in this house?\p"
	.string "You may be the one to solve that.$"

Route110_TrickHousePuzzle3_Text_ScrollAgain:
	.string "The secret code is written on\n"
	.string "the door. The lock is open.$"
