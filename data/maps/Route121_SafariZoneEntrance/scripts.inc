@ v3 Hoenn Safari gate (branch v3-hoenn-side). Modelled on the Johto gate lobby and the Emerald Route 121 gate: the counter trigger at (8, 4)
@ asks about the SAFARI GAME (500 yen, 30 SAFARI BALLS, 600 steps). With the Hoenn stamp on the RANGER PASS it asks SAFARI GAME or FREE ROAM first.
@ FREE ROAM = no safari mode flag, no step counter, own balls, normal battles. Safari mode re-uses FLAG_SYS_SAFARI_MODE and the Fuchsia
@ entrance scene var (VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE 1/2/3); VAR_SAFARI_WHICH 3 = Hoenn Safari Game, 4 = Hoenn Free Roam.
@ REED (Hoenn Safari Chief) offers the Hoenn warden battle after the Hoenn League (FLAG_HOENN_LEAGUE_CLEARED); winning stamps the RANGER PASS.

Route121_SafariZoneEntrance_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Route121_SafariZoneEntrance_OnFrame
	.byte 0

Route121_SafariZoneEntrance_OnFrame::
	map_script_2 VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE, 1, Route121_SafariZoneEntrance_EventScript_ExitWarpIn
	map_script_2 VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE, 2, Route121_SafariZoneEntrance_EventScript_ExitEarly
	map_script_2 VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE, 3, Route121_SafariZoneEntrance_EventScript_ExitWarpIn
	map_script_2 VAR_SAFARI_WHICH, 4, Route121_SafariZoneEntrance_EventScript_FreeRoamReturn
	.2byte 0

@ ---------------------------------------------------------------- exits
@ Out of time, out of balls (after a catch or mid-battle), or retired: the player is warped in at (2, 4)
Route121_SafariZoneEntrance_EventScript_ExitWarpIn::
	lockall
	textcolor NPC_TEXT_COLOR_MALE
	msgbox Route121_SafariZoneEntrance_Text_CatchFairShareComeAgain
	closemessage
	applymovement LOCALID_PLAYER, Route121_SafariZoneEntrance_Movement_BackToCounter
	waitmovement 0
	goto Route121_SafariZoneEntrance_EventScript_FinishExit
	end

@ Walked back through the door with balls and steps left
Route121_SafariZoneEntrance_EventScript_ExitEarly::
	lockall
	textcolor NPC_TEXT_COLOR_MALE
	msgbox Route121_SafariZoneEntrance_Text_GoingToLeaveSafariZoneEarly, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Route121_SafariZoneEntrance_EventScript_ReturnToSafariZone
	msgbox Route121_SafariZoneEntrance_Text_PleaseReturnSafariBalls
	closemessage
	applymovement LOCALID_PLAYER, Route121_SafariZoneEntrance_Movement_BackToCounter
	waitmovement 0
	goto Route121_SafariZoneEntrance_EventScript_FinishExit
	end

Route121_SafariZoneEntrance_EventScript_FinishExit::
	special ExitSafariMode
	setvar VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE, 0
	setvar VAR_SAFARI_WHICH, 0
	releaseall
	end

Route121_SafariZoneEntrance_EventScript_ReturnToSafariZone::
	msgbox Route121_SafariZoneEntrance_Text_GoodLuck
	closemessage
	warp MAP_SAFARI_ZONE_SOUTH, 32, 33
	waitstate
	end

@ Back from FREE ROAM: clear the visit state and walk the player out from under the door
Route121_SafariZoneEntrance_EventScript_FreeRoamReturn::
	lockall
	setvar VAR_SAFARI_WHICH, 0
	applymovement LOCALID_PLAYER, Route121_SafariZoneEntrance_Movement_BackToCounter
	waitmovement 0
	releaseall
	end

Route121_SafariZoneEntrance_Movement_BackToCounter::
	walk_up
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	step_end

Route121_SafariZoneEntrance_Movement_BackAwayFromCounter::
	walk_right
	step_end

Route121_SafariZoneEntrance_Movement_EnterSafariZone::
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_down
	delay_16
	step_end

@ ---------------------------------------------------------------- entry
Route121_SafariZoneEntrance_EventScript_EntranceCounterTrigger::
	lockall
	textcolor NPC_TEXT_COLOR_MALE
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	msgbox Route121_SafariZoneEntrance_Text_WelcomeToSafariZone
	goto_if_set FLAG_RANGER_STAMP_HOENN, Route121_SafariZoneEntrance_EventScript_AskMode
	goto Route121_SafariZoneEntrance_EventScript_AskSafariGame
	end

Route121_SafariZoneEntrance_EventScript_AskMode::
	message Route121_SafariZoneEntrance_Text_PassStampedChoose
	waitmessage
	multichoicedefault 0, 0, MULTICHOICE_SAFARI_MODE, 0, FALSE
	goto_if_eq VAR_RESULT, 0, Route121_SafariZoneEntrance_EventScript_AskSafariGame
	goto_if_eq VAR_RESULT, 1, Route121_SafariZoneEntrance_EventScript_FreeRoam
	msgbox Route121_SafariZoneEntrance_Text_OkayPleaseComeAgain
	goto Route121_SafariZoneEntrance_EventScript_MovePlayerBackFromCounter
	end

Route121_SafariZoneEntrance_EventScript_FreeRoam::
	msgbox Route121_SafariZoneEntrance_Text_FreeRoamGoLeft
	closemessage
	applymovement LOCALID_PLAYER, Route121_SafariZoneEntrance_Movement_EnterSafariZone
	waitmovement 0
	setvar VAR_SAFARI_WHICH, 4
	warp MAP_SAFARI_ZONE_SOUTH, 32, 33
	waitstate
	end

Route121_SafariZoneEntrance_EventScript_AskSafariGame::
	showmoneybox 0, 0
	msgbox Route121_SafariZoneEntrance_Text_PlaySafariGameFor500, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, Route121_SafariZoneEntrance_EventScript_TryEnterSafariZone
	msgbox Route121_SafariZoneEntrance_Text_OkayPleaseComeAgain
	goto Route121_SafariZoneEntrance_EventScript_MovePlayerBackFromCounter
	end

Route121_SafariZoneEntrance_EventScript_TryEnterSafariZone::
	call Route121_SafariZoneEntrance_EventScript_CheckSpaceForMons
	checkmoney 500
	goto_if_eq VAR_RESULT, FALSE, Route121_SafariZoneEntrance_EventScript_NotEnoughMoney
	removemoney 500
	updatemoneybox
	msgbox Route121_SafariZoneEntrance_Text_ThatllBe500WeOnlyUseSpecialBalls
	textcolor NPC_TEXT_COLOR_NEUTRAL
	playfanfare MUS_LEVEL_UP
	message Route121_SafariZoneEntrance_Text_PlayerReceived30SafariBalls
	waitfanfare
	waitbuttonpress
	call EventScript_RestorePrevTextColor
	msgbox Route121_SafariZoneEntrance_Text_CallYouOnPAWhenYouRunOut
	closemessage
	hidemoneybox
	applymovement LOCALID_PLAYER, Route121_SafariZoneEntrance_Movement_EnterSafariZone
	waitmovement 0
	special EnterSafariMode
	setvar VAR_SAFARI_WHICH, 3
	setvar VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE, 2
	warp MAP_SAFARI_ZONE_SOUTH, 32, 33
	waitstate
	end

Route121_SafariZoneEntrance_EventScript_CheckSpaceForMons::
	getpartysize
	goto_if_ne VAR_RESULT, PARTY_SIZE, EventScript_Return
	specialvar VAR_RESULT, IsThereRoomInAnyBoxForMorePokemon
	goto_if_eq VAR_RESULT, TRUE, EventScript_Return
	msgbox SafariZone_Text_ExcuseMeYourPCBoxIsFull
	goto Route121_SafariZoneEntrance_EventScript_MovePlayerBackFromCounter
	end

Route121_SafariZoneEntrance_EventScript_NotEnoughMoney::
	msgbox Route121_SafariZoneEntrance_Text_OopsNotEnoughMoney
	goto Route121_SafariZoneEntrance_EventScript_MovePlayerBackFromCounter
	end

Route121_SafariZoneEntrance_EventScript_MovePlayerBackFromCounter::
	closemessage
	hidemoneybox
	applymovement LOCALID_PLAYER, Route121_SafariZoneEntrance_Movement_BackAwayFromCounter
	waitmovement 0
	releaseall
	end

@ ---------------------------------------------------------------- attendants
Route121_SafariZoneEntrance_EventScript_WelcomeAttendant::
	msgbox Route121_SafariZoneEntrance_Text_WelcomeAttendant, MSGBOX_NPC
	end

Route121_SafariZoneEntrance_EventScript_InfoAttendant::
	lock
	faceplayer
	msgbox Route121_SafariZoneEntrance_Text_FirstTimeAtSafariZone, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, Route121_SafariZoneEntrance_EventScript_ExplainSafariZone
	msgbox Route121_SafariZoneEntrance_Text_SorryYoureARegularHere
	release
	end

Route121_SafariZoneEntrance_EventScript_ExplainSafariZone::
	msgbox Route121_SafariZoneEntrance_Text_ExplainSafariZone
	release
	end

Route121_SafariZoneEntrance_EventScript_SignStub0::
	msgbox Route121_SafariZoneEntrance_Text_TrainerTip, MSGBOX_SIGN
	end

@ ---------------------------------------------------------------- REED, Hoenn Safari Chief (warden battle)
Route121_SafariZoneEntrance_EventScript_Reed::
	lock
	faceplayer
	goto_if_set FLAG_RANGER_STAMP_HOENN, Route121_SafariZoneEntrance_EventScript_ReedDone
	goto_if_set FLAG_HOENN_LEAGUE_CLEARED, Route121_SafariZoneEntrance_EventScript_ReedOffer
	msgbox Route121_SafariZoneEntrance_Text_ReedNotYet, MSGBOX_DEFAULT
	release
	end

Route121_SafariZoneEntrance_EventScript_ReedOffer::
	msgbox Route121_SafariZoneEntrance_Text_ReedOffer, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Route121_SafariZoneEntrance_EventScript_ReedDecline
	msgbox Route121_SafariZoneEntrance_Text_ReedStart, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_WARDEN_REED, Route121_SafariZoneEntrance_Text_ReedDefeat
	setflag FLAG_RANGER_STAMP_HOENN
	msgbox Route121_SafariZoneEntrance_Text_ReedStamp, MSGBOX_DEFAULT
	checkitem ITEM_RANGER_PASS
	goto_if_eq VAR_RESULT, TRUE, Route121_SafariZoneEntrance_EventScript_ReedStampOnly
	msgbox Route121_SafariZoneEntrance_Text_ReedNoPass, MSGBOX_DEFAULT
	giveitem ITEM_RANGER_PASS
	msgbox Route121_SafariZoneEntrance_Text_ReedFreeRoam, MSGBOX_DEFAULT
	release
	end

Route121_SafariZoneEntrance_EventScript_ReedStampOnly::
	msgbox Route121_SafariZoneEntrance_Text_ReedFreeRoam, MSGBOX_DEFAULT
	release
	end

Route121_SafariZoneEntrance_EventScript_ReedDecline::
	msgbox Route121_SafariZoneEntrance_Text_ReedDecline, MSGBOX_DEFAULT
	release
	end

Route121_SafariZoneEntrance_EventScript_ReedDone::
	call EventScript_RegiveRangerPass   @ stamp set but pass missing (interrupted gift): hand it over again
	msgbox Route121_SafariZoneEntrance_Text_ReedDone, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------- text
Route121_SafariZoneEntrance_Text_WelcomeToSafariZone::
	.string "Welcome to the HOENN SAFARI ZONE!$"

Route121_SafariZoneEntrance_Text_PassStampedChoose::
	.string "Your RANGER PASS has the HOENN\n"
	.string "stamp! SAFARI GAME or FREE ROAM?$"

Route121_SafariZoneEntrance_Text_FreeRoamGoLeft::
	.string "FREE ROAM it is!\p"
	.string "No SAFARI BALLS and no step limit.\n"
	.string "Use your own POKé BALLS, and wild\l"
	.string "POKéMON battle the usual way.\p"
	.string "Walk back through the door when\n"
	.string "you're done. Enjoy!$"

Route121_SafariZoneEntrance_Text_PlaySafariGameFor500::
	.string "For just ¥500, you can play the\n"
	.string "SAFARI GAME.\p"
	.string "You can roam the wide-open safari\n"
	.string "and catch what you like.\p"
	.string "Would you like to play?$"

Route121_SafariZoneEntrance_Text_ThatllBe500WeOnlyUseSpecialBalls::
	.string "That'll be ¥500, please!\p"
	.string "We only use a special kind of\n"
	.string "POKé BALLS here.$"

Route121_SafariZoneEntrance_Text_PlayerReceived30SafariBalls::
	.string "{PLAYER} received 30 SAFARI BALLS\n"
	.string "from the attendant.$"

Route121_SafariZoneEntrance_Text_CallYouOnPAWhenYouRunOut::
	.string "We'll call you on the PA when you\n"
	.string "run out of time or SAFARI BALLS.\p"
	.string "Well, I'll wish you the best of\n"
	.string "luck!$"

Route121_SafariZoneEntrance_Text_OkayPleaseComeAgain::
	.string "Okay.\n"
	.string "Please come again!$"

Route121_SafariZoneEntrance_Text_OopsNotEnoughMoney::
	.string "Oops!\n"
	.string "Not enough money!$"

Route121_SafariZoneEntrance_Text_GoingToLeaveSafariZoneEarly::
	.string "Are you going to leave the\n"
	.string "SAFARI ZONE early?$"

Route121_SafariZoneEntrance_Text_PleaseReturnSafariBalls::
	.string "Please return any SAFARI BALLS\n"
	.string "you may have left.$"

Route121_SafariZoneEntrance_Text_GoodLuck::
	.string "Good luck!$"

Route121_SafariZoneEntrance_Text_CatchFairShareComeAgain::
	.string "Did you catch your fair share?\n"
	.string "Come again!$"

Route121_SafariZoneEntrance_Text_WelcomeAttendant::
	.string "Walk up to the counter when\n"
	.string "you're ready for the SAFARI ZONE.$"

Route121_SafariZoneEntrance_Text_FirstTimeAtSafariZone::
	.string "Hi! Is it your first time here at\n"
	.string "the HOENN SAFARI ZONE?$"

Route121_SafariZoneEntrance_Text_ExplainSafariZone::
	.string "The SAFARI ZONE is six wide areas:\n"
	.string "meadow, marsh, forest, lake, hills\l"
	.string "and rocky highland.\p"
	.string "Each has its own POKéMON, even some\n"
	.string "rare ones.\p"
	.string "Use the supplied SAFARI BALLS to\n"
	.string "catch them. You can also throw BAIT\l"
	.string "or ROCKS first.\p"
	.string "The game ends when you run out of\n"
	.string "balls or after 600 steps.$"

Route121_SafariZoneEntrance_Text_SorryYoureARegularHere::
	.string "Sorry, you're a regular here!$"

Route121_SafariZoneEntrance_Text_TrainerTip::
	.string "TRAINER TIP\p"
	.string "Press START to check how many\n"
	.string "SAFARI BALLS and steps you have\l"
	.string "left.$"

Route121_SafariZoneEntrance_Text_ReedNotYet::
	.string "REED: I'm REED, the chief of this\n"
	.string "SAFARI ZONE.\p"
	.string "Word is a TRAINER from KANTO has\n"
	.string "been climbing the HOENN gyms.\p"
	.string "Come back once you're the HOENN\n"
	.string "LEAGUE CHAMPION. Then I'll show\l"
	.string "you what wild-raised POKéMON can do.$"

Route121_SafariZoneEntrance_Text_ReedOffer::
	.string "REED: You beat STEVEN and the\n"
	.string "HOENN ELITE FOUR!\p"
	.string "That earns a HOENN stamp on a\n"
	.string "RANGER PASS, if you can beat me.\p"
	.string "I've raised my team in this SAFARI\n"
	.string "ZONE for years. Battle me?$"

Route121_SafariZoneEntrance_Text_ReedStart::
	.string "REED: Let's see if your team can\n"
	.string "handle the wild!$"

Route121_SafariZoneEntrance_Text_ReedDefeat::
	.string "Magnificent! Even my best could\n"
	.string "not stop a CHAMPION!$"

Route121_SafariZoneEntrance_Text_ReedStamp::
	.string "REED: A fine battle. Hold out your\n"
	.string "RANGER PASS.\p"
	.string "{PLAYER}'s RANGER PASS now\n"
	.string "carries the HOENN stamp!$"

Route121_SafariZoneEntrance_Text_ReedNoPass::
	.string "REED: What, you don't have a PASS\n"
	.string "yet?\p"
	.string "No matter. I keep a spare. Take\n"
	.string "this one.$"

Route121_SafariZoneEntrance_Text_ReedFreeRoam::
	.string "REED: Show the stamp at the counter\n"
	.string "and you can choose FREE ROAM: no\l"
	.string "balls, no step limit, ordinary\l"
	.string "battles.$"

Route121_SafariZoneEntrance_Text_ReedDecline::
	.string "REED: Take your time. My team\n"
	.string "isn't going anywhere.$"

Route121_SafariZoneEntrance_Text_ReedDone::
	.string "REED: Show the HOENN stamp at the\n"
	.string "counter and walk the SAFARI ZONE\l"
	.string "any way you like.$"
