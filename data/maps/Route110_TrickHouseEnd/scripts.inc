.set LOCALID_TRICK_MASTER, 1

Route110_TrickHouseEnd_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Route110_TrickHouseEnd_OnTransition
	.byte 0

@ v3 Trick House: the Trick Master waits here after every puzzle, hands over its prize, then leaves for the next one.
@ He stays (and the level does not advance) if the bag has no room.  After the last puzzle he is gone for good and the Nugget under him is free.
Route110_TrickHouseEnd_OnTransition:
	setvar VAR_TEMP_4, 0
	goto_if_ge VAR_TRICK_HOUSE_LEVEL, 8, Route110_TrickHouseEnd_EventScript_AllDone
	clearflag FLAG_TRICK_HOUSE_MASTER_GONE
	setflag FLAG_HHID_TRICK_HOUSE_NUGGET
	end

Route110_TrickHouseEnd_EventScript_AllDone::
	setvar VAR_TEMP_4, 1
	setflag FLAG_TRICK_HOUSE_MASTER_GONE
	end

Route110_TrickHouseEnd_EventScript_TrickMaster::
	lock
	faceplayer
	setvar VAR_TEMP_4, 1
	msgbox Route110_TrickHouseEnd_Text_YouveMadeItToMe, MSGBOX_DEFAULT
	goto_if_eq VAR_TRICK_HOUSE_LEVEL, 0, Route110_TrickHouseEnd_EventScript_CompletedPuzzle1
	goto_if_eq VAR_TRICK_HOUSE_LEVEL, 1, Route110_TrickHouseEnd_EventScript_CompletedPuzzle2
	goto_if_eq VAR_TRICK_HOUSE_LEVEL, 2, Route110_TrickHouseEnd_EventScript_CompletedPuzzle3
	goto_if_eq VAR_TRICK_HOUSE_LEVEL, 3, Route110_TrickHouseEnd_EventScript_CompletedPuzzle4
	goto_if_eq VAR_TRICK_HOUSE_LEVEL, 4, Route110_TrickHouseEnd_EventScript_CompletedPuzzle5
	goto_if_eq VAR_TRICK_HOUSE_LEVEL, 5, Route110_TrickHouseEnd_EventScript_CompletedPuzzle6
	goto_if_eq VAR_TRICK_HOUSE_LEVEL, 6, Route110_TrickHouseEnd_EventScript_CompletedPuzzle7
	goto Route110_TrickHouseEnd_EventScript_CompletedPuzzle8
	end

Route110_TrickHouseEnd_EventScript_CompletedPuzzle1::
	msgbox Route110_TrickHouseEnd_Text_AllNightToPlantTrees, MSGBOX_DEFAULT
	msgbox Route110_TrickHouseEnd_Text_YouHaveEarnedThisReward, MSGBOX_DEFAULT
	giveitem ITEM_RARE_CANDY
	goto_if_eq VAR_RESULT, FALSE, Route110_TrickHouseEnd_EventScript_BagFull
	msgbox Route110_TrickHouseEnd_Text_MakeNewTricksToStumpYou, MSGBOX_DEFAULT
	closemessage
	call Route110_TrickHouseEnd_EventScript_TrickMasterExit
	release
	end

Route110_TrickHouseEnd_EventScript_CompletedPuzzle2::
	msgbox Route110_TrickHouseEnd_Text_AllNightToMakeMaze, MSGBOX_DEFAULT
	msgbox Route110_TrickHouseEnd_Text_YouHaveEarnedThisReward, MSGBOX_DEFAULT
	giveitem ITEM_TIMER_BALL
	goto_if_eq VAR_RESULT, FALSE, Route110_TrickHouseEnd_EventScript_BagFull
	msgbox Route110_TrickHouseEnd_Text_MakeNewTricksToStumpYou, MSGBOX_DEFAULT
	closemessage
	call Route110_TrickHouseEnd_EventScript_TrickMasterExit
	release
	end

Route110_TrickHouseEnd_EventScript_CompletedPuzzle3::
	msgbox Route110_TrickHouseEnd_Text_AllNightToPreparePanels, MSGBOX_DEFAULT
	msgbox Route110_TrickHouseEnd_Text_YouHaveEarnedThisReward, MSGBOX_DEFAULT
	giveitem ITEM_HARD_STONE
	goto_if_eq VAR_RESULT, FALSE, Route110_TrickHouseEnd_EventScript_BagFull
	msgbox Route110_TrickHouseEnd_Text_MakeNewTricksToStumpYou, MSGBOX_DEFAULT
	closemessage
	call Route110_TrickHouseEnd_EventScript_TrickMasterExit
	release
	end

Route110_TrickHouseEnd_EventScript_CompletedPuzzle4::
	msgbox Route110_TrickHouseEnd_Text_AllNightToShoveBoulders, MSGBOX_DEFAULT
	msgbox Route110_TrickHouseEnd_Text_YouHaveEarnedThisReward, MSGBOX_DEFAULT
	giveitem ITEM_SMOKE_BALL
	goto_if_eq VAR_RESULT, FALSE, Route110_TrickHouseEnd_EventScript_BagFull
	msgbox Route110_TrickHouseEnd_Text_MakeNewTricksToStumpYou, MSGBOX_DEFAULT
	closemessage
	call Route110_TrickHouseEnd_EventScript_TrickMasterExit
	release
	end

Route110_TrickHouseEnd_EventScript_CompletedPuzzle5::
	msgbox Route110_TrickHouseEnd_Text_AllNightToMakeMechadolls, MSGBOX_DEFAULT
	msgbox Route110_TrickHouseEnd_Text_YouHaveEarnedThisReward, MSGBOX_DEFAULT
	giveitem ITEM_TM12_TAUNT
	goto_if_eq VAR_RESULT, FALSE, Route110_TrickHouseEnd_EventScript_BagFull
	msgbox Route110_TrickHouseEnd_Text_MakeNewTricksToStumpYou, MSGBOX_DEFAULT
	closemessage
	call Route110_TrickHouseEnd_EventScript_TrickMasterExit
	release
	end

Route110_TrickHouseEnd_EventScript_CompletedPuzzle6::
	msgbox Route110_TrickHouseEnd_Text_AllNightToInstallDoors, MSGBOX_DEFAULT
	msgbox Route110_TrickHouseEnd_Text_YouHaveEarnedThisReward, MSGBOX_DEFAULT
	giveitem ITEM_MAGNET
	goto_if_eq VAR_RESULT, FALSE, Route110_TrickHouseEnd_EventScript_BagFull
	msgbox Route110_TrickHouseEnd_Text_MakeNewTricksToStumpYou, MSGBOX_DEFAULT
	closemessage
	call Route110_TrickHouseEnd_EventScript_TrickMasterExit
	release
	end

Route110_TrickHouseEnd_EventScript_CompletedPuzzle7::
	msgbox Route110_TrickHouseEnd_Text_AllNightSettingUpArrows, MSGBOX_DEFAULT
	msgbox Route110_TrickHouseEnd_Text_YouHaveEarnedThisReward, MSGBOX_DEFAULT
	giveitem ITEM_PP_MAX
	goto_if_eq VAR_RESULT, FALSE, Route110_TrickHouseEnd_EventScript_BagFull
	msgbox Route110_TrickHouseEnd_Text_MakeNewTricksToStumpYou, MSGBOX_DEFAULT
	closemessage
	call Route110_TrickHouseEnd_EventScript_TrickMasterExit
	release
	end

Route110_TrickHouseEnd_EventScript_CompletedPuzzle8::
	msgbox Route110_TrickHouseEnd_Text_AllNightPolishingFloors, MSGBOX_DEFAULT
	msgbox Route110_TrickHouseEnd_Text_FountainOfIdeasRunDry, MSGBOX_DEFAULT
	msgbox Route110_TrickHouseEnd_Text_DefeatedMeEeveeReward, MSGBOX_DEFAULT
	goto_if_set FLAG_TRICK_HOUSE_PRIZE_EEVEE, Route110_TrickHouseEnd_EventScript_GiveKeepsake
	call Route110_TrickHouseEnd_EventScript_GiveEevee
	goto_if_eq VAR_RESULT, FALSE, Route110_TrickHouseEnd_EventScript_NoRoomForEevee
	setflag FLAG_TRICK_HOUSE_PRIZE_EEVEE
Route110_TrickHouseEnd_EventScript_GiveKeepsake::
	msgbox Route110_TrickHouseEnd_Text_OneMoreGift, MSGBOX_DEFAULT
	giveitem ITEM_STAR_PIECE
	goto_if_eq VAR_RESULT, FALSE, Route110_TrickHouseEnd_EventScript_NoRoomForKeepsake
	msgbox Route110_TrickHouseEnd_Text_LeavingOnJourney, MSGBOX_DEFAULT
	closemessage
	call Route110_TrickHouseEnd_EventScript_TrickMasterExit
	clearflag FLAG_HHID_TRICK_HOUSE_NUGGET
	release
	end

@ same gift pattern as JohtoGift_GiveMon (randomizer preview, nickname, PC box), but with a literal level: givemon's level is a byte, so a var operand
@ (VAR_TEMP_2) is truncated to its low byte
Route110_TrickHouseEnd_EventScript_GiveEevee::
	setvar VAR_TEMP_1, SPECIES_EEVEE
	copyvar VAR_0x8004, VAR_TEMP_1
	special Randomizer_PreviewGift
	givemon VAR_TEMP_1, 25
	copyvar VAR_0x8005, VAR_RESULT
	goto_if_eq VAR_0x8005, 2, Route110_TrickHouseEnd_EventScript_GiveEeveeNoRoom
	copyvar VAR_TEMP_1, VAR_0x8004
	bufferspeciesname STR_VAR_1, VAR_TEMP_1
	playfanfare MUS_LEVEL_UP
	message Text_PlayerObtainedTheMon
	waitmessage
	waitfanfare
	msgbox Text_GiveNicknameToThisMon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Route110_TrickHouseEnd_EventScript_GiveEeveeDone
	goto_if_eq VAR_0x8005, 1, Route110_TrickHouseEnd_EventScript_GiveEeveeNamePC
	call EventScript_GetGiftMonPartySlot
	call EventScript_ChangePokemonNickname
	goto Route110_TrickHouseEnd_EventScript_GiveEeveeDone

Route110_TrickHouseEnd_EventScript_GiveEeveeNamePC::
	call EventScript_NameReceivedBoxMon
	goto Route110_TrickHouseEnd_EventScript_GiveEeveeDone

Route110_TrickHouseEnd_EventScript_GiveEeveeDone::
	goto_if_eq VAR_0x8005, 1, Route110_TrickHouseEnd_EventScript_GiveEeveeSentToPC
	setvar VAR_RESULT, TRUE
	return

Route110_TrickHouseEnd_EventScript_GiveEeveeSentToPC::
	call EventScript_TransferredToPC
	setvar VAR_RESULT, TRUE
	return

Route110_TrickHouseEnd_EventScript_GiveEeveeNoRoom::
	msgbox Text_NoMoreRoomForPokemon, MSGBOX_DEFAULT
	setvar VAR_RESULT, FALSE
	return

Route110_TrickHouseEnd_EventScript_NoRoomForEevee::
	msgbox Route110_TrickHouseEnd_Text_NoRoomForThis, MSGBOX_DEFAULT
	release
	end

Route110_TrickHouseEnd_EventScript_NoRoomForKeepsake::
	msgbox Route110_TrickHouseEnd_Text_NoRoomForThis, MSGBOX_DEFAULT
	release
	end

Route110_TrickHouseEnd_EventScript_BagFull::
	msgbox Route110_TrickHouseEnd_Text_NoRoomForThis, MSGBOX_DEFAULT
	release
	end

Route110_TrickHouseEnd_EventScript_TrickMasterExit::
	applymovement LOCALID_TRICK_MASTER, Route110_TrickHouseEnd_Movement_TrickMasterSpin
	waitmovement 0
	playse SE_M_EXPLOSION
	applymovement LOCALID_TRICK_MASTER, Route110_TrickHouseEnd_Movement_TrickMasterJumpAway
	waitmovement 0
	removeobject LOCALID_TRICK_MASTER
	setflag FLAG_TRICK_HOUSE_MASTER_GONE
	addvar VAR_TRICK_HOUSE_LEVEL, 1
	setvar VAR_TRICK_HOUSE_SCROLL, 0
	return

@ walking toward the exit before talking to him
Route110_TrickHouseEnd_EventScript_TrickMasterExitTrigger::
	lockall
	turnobject LOCALID_TRICK_MASTER, DIR_WEST
	playse SE_PIN
	applymovement LOCALID_TRICK_MASTER, Common_Movement_ExclamationMark
	waitmovement 0
	delay 20
	applymovement LOCALID_TRICK_MASTER, Route110_TrickHouseEnd_Movement_TrickMasterSurprise
	waitmovement 0
	playse SE_M_EXPLOSION
	msgbox Route110_TrickHouseEnd_Text_YoureIgnoringMe, MSGBOX_DEFAULT
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, Route110_TrickHouseEnd_Movement_KeepPlayerInRoom
	waitmovement 0
	delay 4
	turnobject LOCALID_TRICK_MASTER, DIR_EAST
	releaseall
	end

Route110_TrickHouseEnd_Movement_KeepPlayerInRoom:
	walk_down
	step_end

Route110_TrickHouseEnd_Movement_TrickMasterSurprise:
	jump_in_place_left
	step_end

Route110_TrickHouseEnd_Movement_TrickMasterSpin:
	face_up
	delay_4
	face_left
	delay_4
	face_down
	delay_4
	face_right
	delay_4
	step_end

Route110_TrickHouseEnd_Movement_TrickMasterJumpAway:
	face_up
	disable_anim
	slide_up
	slide_up
	slide_up
	slide_up
	slide_up
	slide_up
	step_end

Route110_TrickHouseEnd_Text_YouveMadeItToMe:
	.string "Aak!\n"
	.string "You've made it to me?\l"
	.string "Hmmm... You're sharp!$"

Route110_TrickHouseEnd_Text_AllNightToPlantTrees:
	.string "It took me all night to plant all\n"
	.string "those trees...\p"
	.string "You're almost my equal in\n"
	.string "greatness by one, two, three,\l"
	.string "four, five, six places!$"

Route110_TrickHouseEnd_Text_AllNightToMakeMaze:
	.string "It took me all night to make the\n"
	.string "maze...\p"
	.string "You're almost my equal in\n"
	.string "greatness by one, two, three,\l"
	.string "four, five places!$"

Route110_TrickHouseEnd_Text_AllNightToPreparePanels:
	.string "It took me all night to prepare\n"
	.string "the wall panels...\p"
	.string "You're almost my equal in\n"
	.string "greatness by one, two, three, four\l"
	.string "places!$"

Route110_TrickHouseEnd_Text_AllNightToShoveBoulders:
	.string "It took me all night to shove in\n"
	.string "those boulders...\p"
	.string "You're almost my equal in\n"
	.string "greatness by one, two, three\l"
	.string "places!$"

Route110_TrickHouseEnd_Text_AllNightToMakeMechadolls:
	.string "It took me all night to make\n"
	.string "MECHADOLLS and another to think up\l"
	.string "the quiz...\p"
	.string "You're almost my equal in\n"
	.string "greatness by one, two places!$"

Route110_TrickHouseEnd_Text_AllNightToInstallDoors:
	.string "It took me all night to install\n"
	.string "the doors...\p"
	.string "You're almost my equal in\n"
	.string "greatness!$"

Route110_TrickHouseEnd_Text_AllNightSettingUpArrows:
	.string "It took me all night setting up\n"
	.string "arrows...\p"
	.string "You're my equal in greatness!$"

Route110_TrickHouseEnd_Text_YouHaveEarnedThisReward:
	.string "Fine!\n"
	.string "You have earned this reward!$"

Route110_TrickHouseEnd_Text_MakeNewTricksToStumpYou:
	.string "Scrub that smug smirk from your\n"
	.string "face! It's much too early to think\l"
	.string "you've won!\p"
	.string "I'll make new tricks to stump you,\n"
	.string "I will. You may mock me only when\l"
	.string "you're done.\p"
	.string "Come back for the next exciting\n"
	.string "installment!$"

Route110_TrickHouseEnd_Text_AllNightPolishingFloors:
	.string "It took me all night polishing\n"
	.string "floors...\p"
	.string "You're above me in greatness!\n"
	.string "Possibly...$"

Route110_TrickHouseEnd_Text_FountainOfIdeasRunDry:
	.string "Wh-what should I do? My fountain\n"
	.string "of ideas for tricks has run dry...\p"
	.string "Perhaps it is time I toured the\n"
	.string "country on a quest to devise new\l"
	.string "tricks...$"

Route110_TrickHouseEnd_Text_DefeatedMeEeveeReward:
	.string "I hate to admit defeat, but you\n"
	.string "have bested me!\p"
	.string "Still, you must have been reeled\n"
	.string "in by my charisma for you to visit\l"
	.string "me again and again. Yes, you must\l"
	.string "have!\p"
	.string "But that has nothing to do with my\n"
	.string "losing!\p"
	.string "In recognition of the friendship\n"
	.string "between you, the driven, and the\l"
	.string "genius that is myself,\p"
	.string "I demand that you take this rare\n"
	.string "and cherished POKéMON.\p"
	.string "Take good care of it!$"

Route110_TrickHouseEnd_Text_LeavingOnJourney:
	.string "... ... ... ... ... ...\p"
	.string "I am leaving on a journey of\n"
	.string "discovery. A quest in search of\l"
	.string "new tricks.\p"
	.string "I wish that you will one day visit\n"
	.string "and entertain me again.\p"
	.string "And now, farewell!$"

Route110_TrickHouseEnd_Text_NoRoomForThis:
	.string "What? Have you no room for this?\n"
	.string "What manner of items do you carry?\p"
	.string "But fine, since you've reached me,\n"
	.string "your reward will be with me till\l"
	.string "later.$"

Route110_TrickHouseEnd_Text_YoureIgnoringMe:
	.string "Now, now! You're ignoring me now?\n"
	.string "Now that, I consider\l"
	.string "heartbreaking!$"

Route110_TrickHouseEnd_Text_OneMoreGift:
	.string "Oh, you're still here? Wonderful!\n"
	.string "Actually, there is one more gift.\p"
	.string "A keepsake for your achievements.\n"
	.string "Take this STAR PIECE!$"
