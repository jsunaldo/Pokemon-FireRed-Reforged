@ v3 Johto Safari gate lobby (branch v3-johto-safari). Modelled on the Fuchsia Safari entrance: the counter trigger at (9, 2) asks about
@ the SAFARI GAME (500 yen, 30 SAFARI BALLS, 600 steps). With the Johto stamp on the RANGER PASS it asks SAFARI GAME or FREE ROAM first.
@ FREE ROAM = no safari mode flag, no step counter, own balls, normal battles. Safari mode re-uses FLAG_SYS_SAFARI_MODE and the
@ Fuchsia entrance scene var (VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE 1/2/3); VAR_SAFARI_WHICH says which gate to return to.
@ BAOBA (Johto Safari Chief) offers the Johto warden battle after E4 round 2 (FLAG_E4_ROUND2_CLEARED).

JohtoSafariGate_Lobby_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, JohtoSafariGate_Lobby_OnFrame
	.byte 0

JohtoSafariGate_Lobby_OnFrame::
	map_script_2 VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE, 1, JohtoSafariGate_Lobby_EventScript_ExitWarpIn
	map_script_2 VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE, 2, JohtoSafariGate_Lobby_EventScript_ExitEarly
	map_script_2 VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE, 3, JohtoSafariGate_Lobby_EventScript_ExitWalkIn
	map_script_2 VAR_SAFARI_WHICH, 2, JohtoSafariGate_Lobby_EventScript_FreeRoamReturn
	.2byte 0

@ ---------------------------------------------------------------- exits
@ When the player runs out of balls mid-battle
JohtoSafariGate_Lobby_EventScript_ExitWalkIn::
	lockall
	textcolor NPC_TEXT_COLOR_MALE
	applymovement LOCALID_PLAYER, JohtoSafariGate_Lobby_Movement_ApproachCounter
	waitmovement 0
	msgbox JohtoSafariGate_Lobby_Text_CatchFairShareComeAgain
	closemessage
	applymovement LOCALID_PLAYER, JohtoSafariGate_Lobby_Movement_Exit
	waitmovement 0
	goto JohtoSafariGate_Lobby_EventScript_FinishExit
	end

@ When the player runs out of balls after a catch, or out of steps
JohtoSafariGate_Lobby_EventScript_ExitWarpIn::
	lockall
	textcolor NPC_TEXT_COLOR_MALE
	msgbox JohtoSafariGate_Lobby_Text_CatchFairShareComeAgain
	closemessage
	applymovement LOCALID_PLAYER, JohtoSafariGate_Lobby_Movement_Exit
	waitmovement 0
	goto JohtoSafariGate_Lobby_EventScript_FinishExit
	end

@ When the player walks back in with balls/steps remaining
JohtoSafariGate_Lobby_EventScript_ExitEarly::
	lockall
	textcolor NPC_TEXT_COLOR_MALE
	msgbox JohtoSafariGate_Lobby_Text_GoingToLeaveSafariZoneEarly, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, JohtoSafariGate_Lobby_EventScript_ReturnToSafariZone
	msgbox JohtoSafariGate_Lobby_Text_PleaseReturnSafariBalls
	closemessage
	applymovement LOCALID_PLAYER, JohtoSafariGate_Lobby_Movement_Exit
	waitmovement 0
	goto JohtoSafariGate_Lobby_EventScript_FinishExit
	end

JohtoSafariGate_Lobby_EventScript_FinishExit::
	special ExitSafariMode
	setvar VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE, 0
	setvar VAR_SAFARI_WHICH, 0
	releaseall
	end

JohtoSafariGate_Lobby_EventScript_ReturnToSafariZone::
	msgbox JohtoSafariGate_Lobby_Text_GoodLuck
	closemessage
	applymovement LOCALID_PLAYER, JohtoSafariGate_Lobby_Movement_ReEnter
	waitmovement 0
	warp MAP_JOHTO_SAFARI_ENTRANCE, 14, 9
	waitstate
	end

@ Back from FREE ROAM: clear the visit state and step the player out from under the counter trigger
JohtoSafariGate_Lobby_EventScript_FreeRoamReturn::
	lockall
	setvar VAR_SAFARI_WHICH, 0
	getplayerxy VAR_0x8004, VAR_0x8005
	goto_if_ge VAR_0x8005, 3, JohtoSafariGate_Lobby_EventScript_FreeRoamReturnDone
	applymovement LOCALID_PLAYER, JohtoSafariGate_Lobby_Movement_Exit
	waitmovement 0
JohtoSafariGate_Lobby_EventScript_FreeRoamReturnDone::
	releaseall
	end

JohtoSafariGate_Lobby_Movement_Exit::
	walk_down
	walk_down
	step_end

JohtoSafariGate_Lobby_Movement_ReEnter::
	walk_up
	step_end

JohtoSafariGate_Lobby_Movement_ApproachCounter::
	walk_down
	delay_8
	step_end

JohtoSafariGate_Lobby_Movement_ForceBack::
	walk_down
	step_end

JohtoSafariGate_Lobby_Movement_EnterZone::
	walk_up
	step_end

@ ---------------------------------------------------------------- entry
JohtoSafariGate_Lobby_EventScript_EntranceCounterTrigger::
	lockall
	textcolor NPC_TEXT_COLOR_MALE
	msgbox JohtoSafariGate_Lobby_Text_WelcomeToSafariZone
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	goto_if_set FLAG_RANGER_STAMP_JOHTO, JohtoSafariGate_Lobby_EventScript_AskMode
	goto JohtoSafariGate_Lobby_EventScript_AskSafariGame
	end

JohtoSafariGate_Lobby_EventScript_AskMode::
	message JohtoSafariGate_Lobby_Text_PassStampedChoose
	waitmessage
	multichoicedefault 0, 0, MULTICHOICE_SAFARI_MODE, 0, FALSE
	goto_if_eq VAR_RESULT, 0, JohtoSafariGate_Lobby_EventScript_AskSafariGame
	goto_if_eq VAR_RESULT, 1, JohtoSafariGate_Lobby_EventScript_FreeRoam
	msgbox JohtoSafariGate_Lobby_Text_OkayPleaseComeAgain
	goto JohtoSafariGate_Lobby_EventScript_ForcePlayerBack
	end

JohtoSafariGate_Lobby_EventScript_FreeRoam::
	msgbox JohtoSafariGate_Lobby_Text_FreeRoamGoRight
	closemessage
	applymovement LOCALID_PLAYER, JohtoSafariGate_Lobby_Movement_EnterZone
	waitmovement 0
	setvar VAR_SAFARI_WHICH, 2
	warp MAP_JOHTO_SAFARI_ENTRANCE, 14, 9
	waitstate
	end

JohtoSafariGate_Lobby_EventScript_AskSafariGame::
	showmoneybox 0, 0
	msgbox JohtoSafariGate_Lobby_Text_PlaySafariGameFor500, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, JohtoSafariGate_Lobby_EventScript_TryEnterSafariZone
	msgbox JohtoSafariGate_Lobby_Text_OkayPleaseComeAgain
	goto JohtoSafariGate_Lobby_EventScript_ForcePlayerBack
	end

JohtoSafariGate_Lobby_EventScript_TryEnterSafariZone::
	call JohtoSafariGate_Lobby_EventScript_CheckSpaceForMons
	checkmoney 500
	goto_if_eq VAR_RESULT, FALSE, JohtoSafariGate_Lobby_EventScript_NotEnoughMoney
	removemoney 500
	updatemoneybox
	msgbox JohtoSafariGate_Lobby_Text_ThatllBe500WeOnlyUseSpecialBalls
	textcolor NPC_TEXT_COLOR_NEUTRAL
	playfanfare MUS_LEVEL_UP
	message JohtoSafariGate_Lobby_Text_PlayerReceived30SafariBalls
	waitfanfare
	waitbuttonpress
	call EventScript_RestorePrevTextColor
	msgbox JohtoSafariGate_Lobby_Text_CallYouOnPAWhenYouRunOut
	closemessage
	hidemoneybox
	applymovement LOCALID_PLAYER, JohtoSafariGate_Lobby_Movement_EnterZone
	waitmovement 0
	special EnterSafariMode
	setvar VAR_SAFARI_WHICH, 1
	setvar VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE, 2
	warp MAP_JOHTO_SAFARI_ENTRANCE, 14, 9
	waitstate
	end

JohtoSafariGate_Lobby_EventScript_CheckSpaceForMons::
	getpartysize
	goto_if_ne VAR_RESULT, PARTY_SIZE, EventScript_Return
	specialvar VAR_RESULT, IsThereRoomInAnyBoxForMorePokemon
	goto_if_eq VAR_RESULT, TRUE, EventScript_Return
	msgbox SafariZone_Text_ExcuseMeYourPCBoxIsFull
	goto JohtoSafariGate_Lobby_EventScript_ForcePlayerBack
	end

JohtoSafariGate_Lobby_EventScript_NotEnoughMoney::
	msgbox JohtoSafariGate_Lobby_Text_OopsNotEnoughMoney
	goto JohtoSafariGate_Lobby_EventScript_ForcePlayerBack
	end

JohtoSafariGate_Lobby_EventScript_ForcePlayerBack::
	closemessage
	hidemoneybox
	applymovement LOCALID_PLAYER, JohtoSafariGate_Lobby_Movement_ForceBack
	waitmovement 0
	releaseall
	end

@ ---------------------------------------------------------------- attendants
JohtoSafariGate_Lobby_EventScript_WelcomeAttendant::
	msgbox JohtoSafariGate_Lobby_Text_WelcomeAttendant, MSGBOX_NPC
	end

JohtoSafariGate_Lobby_EventScript_InfoAttendant::
	lock
	faceplayer
	msgbox JohtoSafariGate_Lobby_Text_FirstTimeAtSafariZone, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, JohtoSafariGate_Lobby_EventScript_ExplainSafariZone
	msgbox JohtoSafariGate_Lobby_Text_SorryYoureARegularHere
	release
	end

JohtoSafariGate_Lobby_EventScript_ExplainSafariZone::
	msgbox JohtoSafariGate_Lobby_Text_ExplainSafariZone
	release
	end

@ ---------------------------------------------------------------- BAOBA, Johto Safari Chief (warden battle)
JohtoSafariGate_Lobby_EventScript_Baoba::
	lock
	faceplayer
	goto_if_set FLAG_RANGER_STAMP_JOHTO, JohtoSafariGate_Lobby_EventScript_BaobaDone
	goto_if_set FLAG_E4_ROUND2_CLEARED, JohtoSafariGate_Lobby_EventScript_BaobaOffer
	msgbox JohtoSafariGate_Lobby_Text_BaobaNotYet, MSGBOX_DEFAULT
	release
	end

JohtoSafariGate_Lobby_EventScript_BaobaOffer::
	msgbox JohtoSafariGate_Lobby_Text_BaobaOffer, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, JohtoSafariGate_Lobby_EventScript_BaobaDecline
	msgbox JohtoSafariGate_Lobby_Text_BaobaStart, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_WARDEN_BAOBA, JohtoSafariGate_Lobby_Text_BaobaDefeat
	setflag FLAG_RANGER_STAMP_JOHTO
	msgbox JohtoSafariGate_Lobby_Text_BaobaStamp, MSGBOX_DEFAULT
	checkitem ITEM_RANGER_PASS
	goto_if_eq VAR_RESULT, TRUE, JohtoSafariGate_Lobby_EventScript_BaobaStampOnly
	msgbox JohtoSafariGate_Lobby_Text_BaobaNoPass, MSGBOX_DEFAULT
	giveitem ITEM_RANGER_PASS
	msgbox JohtoSafariGate_Lobby_Text_BaobaFreeRoam, MSGBOX_DEFAULT
	release
	end

JohtoSafariGate_Lobby_EventScript_BaobaStampOnly::
	msgbox JohtoSafariGate_Lobby_Text_BaobaFreeRoam, MSGBOX_DEFAULT
	release
	end

JohtoSafariGate_Lobby_EventScript_BaobaDecline::
	msgbox JohtoSafariGate_Lobby_Text_BaobaDecline, MSGBOX_DEFAULT
	release
	end

JohtoSafariGate_Lobby_EventScript_BaobaDone::
	call EventScript_RegiveRangerPass   @ stamp set but pass missing (interrupted gift): hand it over again
	msgbox JohtoSafariGate_Lobby_Text_BaobaDone, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------- text
JohtoSafariGate_Lobby_Text_WelcomeToSafariZone::
	.string "Welcome to the JOHTO SAFARI ZONE!$"

JohtoSafariGate_Lobby_Text_PassStampedChoose::
	.string "Your RANGER PASS has the JOHTO\n"
	.string "stamp! SAFARI GAME or FREE ROAM?$"

JohtoSafariGate_Lobby_Text_FreeRoamGoRight::
	.string "FREE ROAM it is!\p"
	.string "No SAFARI BALLS and no step limit.\n"
	.string "Use your own POKé BALLS, and wild\l"
	.string "POKéMON battle the usual way.\p"
	.string "Walk back through here when you're\n"
	.string "done. Enjoy!$"

JohtoSafariGate_Lobby_Text_PlaySafariGameFor500::
	.string "For just ¥500, you can play the\n"
	.string "SAFARI GAME.\p"
	.string "You can roam the wide-open safari\n"
	.string "and catch what you like.\p"
	.string "Would you like to play?$"

JohtoSafariGate_Lobby_Text_ThatllBe500WeOnlyUseSpecialBalls::
	.string "That'll be ¥500, please!\p"
	.string "We only use a special kind of\n"
	.string "POKé BALLS here.$"

JohtoSafariGate_Lobby_Text_PlayerReceived30SafariBalls::
	.string "{PLAYER} received 30 SAFARI BALLS\n"
	.string "from the attendant.$"

JohtoSafariGate_Lobby_Text_CallYouOnPAWhenYouRunOut::
	.string "We'll call you on the PA when you\n"
	.string "run out of time or SAFARI BALLS.\p"
	.string "Well, I'll wish you the best of\n"
	.string "luck!$"

JohtoSafariGate_Lobby_Text_OkayPleaseComeAgain::
	.string "Okay.\n"
	.string "Please come again!$"

JohtoSafariGate_Lobby_Text_OopsNotEnoughMoney::
	.string "Oops!\n"
	.string "Not enough money!$"

JohtoSafariGate_Lobby_Text_GoingToLeaveSafariZoneEarly::
	.string "Are you going to leave the\n"
	.string "SAFARI ZONE early?$"

JohtoSafariGate_Lobby_Text_PleaseReturnSafariBalls::
	.string "Please return any SAFARI BALLS\n"
	.string "you may have left.$"

JohtoSafariGate_Lobby_Text_GoodLuck::
	.string "Good luck!$"

JohtoSafariGate_Lobby_Text_CatchFairShareComeAgain::
	.string "Did you catch your fair share?\n"
	.string "Come again!$"

JohtoSafariGate_Lobby_Text_WelcomeAttendant::
	.string "Walk up to the north door when\n"
	.string "you're ready for the SAFARI ZONE.$"

JohtoSafariGate_Lobby_Text_FirstTimeAtSafariZone::
	.string "Hi! Is it your first time here at\n"
	.string "the JOHTO SAFARI ZONE?$"

JohtoSafariGate_Lobby_Text_ExplainSafariZone::
	.string "The SAFARI ZONE is six wide areas:\n"
	.string "meadow, forest, lake, hills, desert\l"
	.string "and rocky shore.\p"
	.string "Each has its own POKéMON, even some\n"
	.string "rare ones.\p"
	.string "Use the supplied SAFARI BALLS to\n"
	.string "catch them. You can also throw BAIT\l"
	.string "or ROCKS first.\p"
	.string "The game ends when you run out of\n"
	.string "balls or after 600 steps.$"

JohtoSafariGate_Lobby_Text_SorryYoureARegularHere::
	.string "Sorry, you're a regular here!$"

JohtoSafariGate_Lobby_Text_BaobaNotYet::
	.string "BAOBA: I'm BAOBA, the chief of this\n"
	.string "SAFARI ZONE.\p"
	.string "So you're the CHAMPION of KANTO.\n"
	.string "I've heard about you.\p"
	.string "Come back once you've beaten the\n"
	.string "second-round ELITE FOUR at the\l"
	.string "INDIGO PLATEAU.\p"
	.string "Then I'll show you what real\n"
	.string "SAFARI POKéMON can do.$"

JohtoSafariGate_Lobby_Text_BaobaOffer::
	.string "BAOBA: So you beat LANCE and the\n"
	.string "second-round ELITE FOUR!\p"
	.string "That's the kind of TRAINER who\n"
	.string "earns a JOHTO stamp on a RANGER\l"
	.string "PASS.\p"
	.string "I've raised my team in this SAFARI\n"
	.string "ZONE for years. Battle me?$"

JohtoSafariGate_Lobby_Text_BaobaStart::
	.string "BAOBA: Let's see how you handle a\n"
	.string "team raised in the wild!$"

JohtoSafariGate_Lobby_Text_BaobaDefeat::
	.string "Wonderful! Wild-raised, and still\n"
	.string "no match for a CHAMPION!$"

JohtoSafariGate_Lobby_Text_BaobaStamp::
	.string "BAOBA: I'm honoured. Here, let me\n"
	.string "stamp your RANGER PASS.\p"
	.string "{PLAYER}'s RANGER PASS now carries\n"
	.string "the JOHTO stamp!$"

JohtoSafariGate_Lobby_Text_BaobaNoPass::
	.string "BAOBA: What, you don't have a PASS\n"
	.string "yet?\p"
	.string "No matter. I keep a spare. Take\n"
	.string "this one.$"

JohtoSafariGate_Lobby_Text_BaobaFreeRoam::
	.string "BAOBA: Show the stamp at the\n"
	.string "counter and you can choose FREE\l"
	.string "ROAM: no balls, no step limit,\l"
	.string "ordinary battles.$"

JohtoSafariGate_Lobby_Text_BaobaDecline::
	.string "BAOBA: Take your time. My team\n"
	.string "isn't going anywhere.$"

JohtoSafariGate_Lobby_Text_BaobaDone::
	.string "BAOBA: Show the JOHTO stamp at the\n"
	.string "counter and walk the SAFARI ZONE\l"
	.string "any way you like.$"
