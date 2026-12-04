@ np1 nostalgia pack A: story replacements for Emerald scenes. Hand-written (no generator). Branch np1.
@   1. Birch and the Zigzagoon, again (Route 101)        Emerald scene; the player saves Birch with their own party (Lv 3 ZIGZAGOON), Birch thanks them in his lab and gifts a Lv 5 starter; one time only
@   2. Ex-grunts with new jobs (Slateport Harbor, Mt. Chimney Cable Car Station, Lavaridge Town hot springs)
@   3. Reformed admins: Matt (Slateport Harbor), Tabitha (Lavaridge hot springs), Courtney (Meteor Falls), after the Hoenn League
@   4. Mauville storyteller (Mauville Pokemon Center 1F)
@   5. Lilycove Trainer Fan Club (champion fans before the Hoenn League, the player's fans after)
@ The player is the Kanto Champion from Pallet Town: no line implies Littleroot or Emerald's story as lived by the player.

@ ---------------------------------------------------------------- 1. Birch and the Zigzagoon (Route 101)
@ Pending when the lab tag battle was won (FLAG_HCAST_LAB_DONE) and the scene has not been played (FLAG_NP1_R101_DONE).
@ VAR_NP1_ROUTE101_STATE: 0 idle, 1 pending (OnTransition), 2 running (exit blockers), 4 won: Birch's lab runs the thank-you scene.
@ Re-set to 1 on every entry while pending, so a whiteout or reset mid-scene just re-arms the scene.
Route101_OnTransition::
	goto_if_set FLAG_NP1_R101_DONE, NP1_Route101_Idle
	goto_if_unset FLAG_HCAST_LAB_DONE, NP1_Route101_Idle
	setvar VAR_NP1_ROUTE101_STATE, 1
	setobjectxyperm LOCALID_NP1_R101_BIRCH, 9, 13
	setobjectxyperm LOCALID_NP1_R101_ZIGZAGOON, 10, 13
	clearflag FLAG_NP1_HIDE_R101_BIRCH
	clearflag FLAG_NP1_HIDE_R101_ZIGZAGOON
	end

NP1_Route101_Idle::
	setvar VAR_NP1_ROUTE101_STATE, 0
	setflag FLAG_NP1_HIDE_R101_BIRCH
	setflag FLAG_NP1_HIDE_R101_ZIGZAGOON
	end

Route101_EventScript_StartBirchRescue::
	lockall
	msgbox Route101_Text_HelpMe, MSGBOX_DEFAULT
	closemessage
	setobjectxy LOCALID_NP1_R101_BIRCH, 0, 15
	setobjectxy LOCALID_NP1_R101_ZIGZAGOON, 0, 16
	applymovement LOCALID_PLAYER, Route101_Movement_EnterScene
	applymovement LOCALID_NP1_R101_BIRCH, Route101_Movement_BirchRunAway1
	applymovement LOCALID_NP1_R101_ZIGZAGOON, Route101_Movement_ZigzagoonChase1
	waitmovement 0
	applymovement LOCALID_NP1_R101_ZIGZAGOON, Route101_Movement_ZigzagoonChaseInCircles
	applymovement LOCALID_NP1_R101_BIRCH, Route101_Movement_BirchRunInCircles
	waitmovement 0
	applymovement LOCALID_NP1_R101_BIRCH, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	applymovement LOCALID_NP1_R101_ZIGZAGOON, Route101_Movement_ZigzagoonFaceBirch
	applymovement LOCALID_NP1_R101_BIRCH, Route101_Movement_BirchFaceZigzagoon
	waitmovement 0
	msgbox Route101_Text_PleaseHelp, MSGBOX_DEFAULT
	closemessage
	setvar VAR_NP1_ROUTE101_STATE, 2
	goto Route101_EventScript_ZigzagoonBattle
	end

@ Scripted wild battle with the player's OWN party. Won or caught: the scene moves on. Ran / it fled / drew: Birch calls out and the
@ battle restarts whenever the player talks to Birch or the ZIGZAGOON (the exit blockers keep them on the scene meanwhile).
@ Whiteout: the engine warps to the POKéMON CENTER; the scene stays pending (state is re-set to 1 on the next entry, DONE unset).
Route101_EventScript_ZigzagoonBattle::
	setwildbattle SPECIES_ZIGZAGOON, 3
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, Route101_EventScript_BirchSaved
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, Route101_EventScript_BirchSaved
	msgbox Route101_Text_DontLeaveMe, MSGBOX_DEFAULT
	closemessage
	releaseall
	end

Route101_EventScript_BirchTalk::
	lock
	faceplayer
	msgbox Route101_Text_DontLeaveMe, MSGBOX_DEFAULT
	closemessage
	goto Route101_EventScript_ZigzagoonBattle
	end

Route101_EventScript_ZigzagoonTalk::
	lock
	goto Route101_EventScript_ZigzagoonBattle
	end

Route101_EventScript_BirchSaved::
	removeobject LOCALID_NP1_R101_ZIGZAGOON
	msgbox Route101_Text_ThankYou, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_NP1_R101_BIRCH
	setvar VAR_NP1_ROUTE101_STATE, 4
	warp MAP_LITTLEROOT_TOWN_PROFESSOR_BIRCHS_LAB, 6, 5
	waitstate
	end

Route101_EventScript_PreventExitSouth::
	lockall
	msgbox Route101_Text_DontLeaveMe, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Route101_Movement_PreventExitSouth
	waitmovement 0
	releaseall
	end

Route101_EventScript_PreventExitWest::
	lockall
	msgbox Route101_Text_DontLeaveMe, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Route101_Movement_PreventExitWest
	waitmovement 0
	releaseall
	end

Route101_EventScript_PreventExitNorth::
	lockall
	msgbox Route101_Text_DontLeaveMe, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Route101_Movement_PreventExitNorth
	waitmovement 0
	releaseall
	end

Route101_Movement_PreventExitSouth:
	walk_up
	step_end

Route101_Movement_PreventExitWest:
	walk_right
	step_end

Route101_Movement_PreventExitNorth:
	walk_down
	step_end

Route101_Movement_ZigzagoonChaseInCircles:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_down
	walk_fast_down
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_up
	walk_fast_up
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_down
	walk_fast_down
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_up
	walk_fast_up
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_down
	walk_fast_down
	walk_fast_left
	walk_fast_left
	step_end

Route101_Movement_ZigzagoonChase1:
	walk_fast_up
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_up
	step_end

Route101_Movement_ZigzagoonFaceBirch:
	walk_in_place_fast_left
	walk_in_place_fast_left
	walk_in_place_fast_left
	walk_in_place_fast_left
	step_end

Route101_Movement_EnterScene:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_in_place_faster_left
	step_end

Route101_Movement_BirchRunInCircles:
	walk_fast_up
	walk_fast_up
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_down
	walk_fast_down
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_up
	walk_fast_up
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_down
	walk_fast_down
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_up
	walk_fast_up
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_down
	walk_fast_down
	walk_fast_left
	walk_fast_left
	walk_fast_left
	step_end

Route101_Movement_BirchRunAway1:
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_up
	walk_fast_up
	step_end

Route101_Movement_BirchFaceZigzagoon:
	walk_in_place_fast_right
	walk_in_place_fast_right
	walk_in_place_fast_right
	walk_in_place_fast_right
	step_end

Route101_Text_HelpMe:
	.string "H-help me!$"

Route101_Text_PleaseHelp:
	.string "PROF. BIRCH: Hello! You over\n"
	.string "there! {PLAYER}?!\p"
	.string "Not again! Why is it always this\n"
	.string "route?!\p"
	.string "Please, help! Your POKéMON, quick!$"

Route101_Text_DontLeaveMe:
	.string "Wh-Where are you going?!\n"
	.string "Don't leave me like this!$"

Route101_Text_ThankYou:
	.string "PROF. BIRCH: Whew…\n"
	.string "Thank you, {PLAYER}!\p"
	.string "Come back to my LAB with me. I\n"
	.string "can't thank you properly out here.$"

@ ---------------------------------------------------------------- 1b. Birch's lab: the thank-you and the starter gift
@ Frame script of the lab (state 4, set by Route101_EventScript_BirchSaved just before the warp). The player arrives at (6,5), right
@ under Birch (6,4). FLAG_NP1_R101_DONE is set here, after the warp, so the Route 101 trigger can never fire again.
@ FLAG_NP1_STARTER_OWED stays set until the starter is actually received (party or box); Birch's normal talk re-offers it meanwhile.
NP1_Lab_ThankYouScene::
	lockall
	setvar VAR_NP1_ROUTE101_STATE, 0
	setflag FLAG_NP1_R101_DONE
	setflag FLAG_NP1_STARTER_OWED
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	turnobject LOCALID_HCAST_BIRCH, DIR_SOUTH
	message NP1_Lab_Text_Thanks
	waitmessage
	goto NP1_Lab_StarterMenu
	end

NP1_Lab_ReofferStarter::
	message NP1_Lab_Text_Reoffer
	waitmessage
NP1_Lab_StarterMenu::
	multichoice 0, 0, MULTICHOICE_NP1_STARTERS, FALSE
	switch VAR_RESULT
	case 0, NP1_Lab_PickTreecko
	case 1, NP1_Lab_PickTorchic
	case 2, NP1_Lab_PickMudkip
	goto NP1_Lab_StarterMenuAgain
	end

NP1_Lab_StarterMenuAgain::
	message NP1_Lab_Text_PickAgain
	waitmessage
	goto NP1_Lab_StarterMenu
	end

NP1_Lab_PickTreecko::
	setvar VAR_TEMP_2, SPECIES_TREECKO
	goto NP1_Lab_ConfirmStarter

NP1_Lab_PickTorchic::
	setvar VAR_TEMP_2, SPECIES_TORCHIC
	goto NP1_Lab_ConfirmStarter

NP1_Lab_PickMudkip::
	setvar VAR_TEMP_2, SPECIES_MUDKIP
	goto NP1_Lab_ConfirmStarter

@ VAR_TEMP_2 = vanilla species (what givemon wants), VAR_TEMP_1 = species the randomizer will really hand over
NP1_Lab_ConfirmStarter::
	copyvar VAR_0x8004, VAR_TEMP_2
	special Randomizer_PreviewGift
	copyvar VAR_TEMP_1, VAR_0x8004
	showmonpic VAR_TEMP_1, 10, 3
	msgbox NP1_Lab_Text_TakeThisOne, MSGBOX_YESNO
	hidemonpic
	goto_if_eq VAR_RESULT, NO, NP1_Lab_StarterMenuAgain
	givemon VAR_TEMP_2, 5
	copyvar VAR_0x8005, VAR_RESULT
	goto_if_eq VAR_0x8005, 2, NP1_Lab_NoRoomForStarter
	clearflag FLAG_NP1_STARTER_OWED
	bufferspeciesname STR_VAR_1, VAR_TEMP_1
	playfanfare MUS_LEVEL_UP
	message Text_PlayerObtainedTheMon
	waitmessage
	waitfanfare
	waitbuttonpress
	msgbox Text_GiveNicknameToThisMon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, NP1_Lab_StarterNamed
	goto_if_eq VAR_0x8005, 1, NP1_Lab_NameStarterInBox
	call EventScript_GetGiftMonPartySlot
	call EventScript_ChangePokemonNickname
	goto NP1_Lab_StarterNamed

NP1_Lab_NameStarterInBox::
	call EventScript_NameReceivedBoxMon
NP1_Lab_StarterNamed::
	goto_if_eq VAR_0x8005, 1, NP1_Lab_StarterSentToPC
	goto NP1_Lab_StarterDone

NP1_Lab_StarterSentToPC::
	call EventScript_TransferredToPC
NP1_Lab_StarterDone::
	msgbox NP1_Lab_Text_AfterReceiving, MSGBOX_DEFAULT
	closemessage
	turnobject LOCALID_HCAST_BIRCH, DIR_SOUTH
	releaseall
	end

NP1_Lab_NoRoomForStarter::
	msgbox NP1_Lab_Text_NoRoom, MSGBOX_DEFAULT
	closemessage
	turnobject LOCALID_HCAST_BIRCH, DIR_SOUTH
	releaseall
	end

NP1_Lab_Text_Thanks:
	.string "PROF. BIRCH: That's twice now a\n"
	.string "TRAINER has saved me on that\l"
	.string "route!\p"
	.string "The first was BRENDAN. And now a\n"
	.string "CHAMPION from KANTO, no less!\p"
	.string "I was in the grass studying wild\n"
	.string "POKéMON again. Old habits, I\l"
	.string "suppose.\p"
	.string "Please, let me thank you properly.\p"
	.string "These are the POKéMON I give to\n"
	.string "new TRAINERS here in HOENN.\p"
	.string "Pick whichever one you like.\n"
	.string "You've earned it.$"

NP1_Lab_Text_PickAgain:
	.string "Pick whichever one you like.$"

NP1_Lab_Text_TakeThisOne:
	.string "Take this one?$"

NP1_Lab_Text_AfterReceiving:
	.string "PROF. BIRCH: Raise it well,\n"
	.string "{PLAYER}.\p"
	.string "Even a CHAMPION can learn something\n"
	.string "from a POKéMON at its very start.$"

NP1_Lab_Text_NoRoom:
	.string "PROF. BIRCH: Oh dear, your BOXES\n"
	.string "are completely full!\p"
	.string "Make some room at a POKéMON\n"
	.string "CENTER, then come see me. I'll\l"
	.string "keep it safe.$"

NP1_Lab_Text_Reoffer:
	.string "PROF. BIRCH: Ah, {PLAYER}! Have\n"
	.string "you made some room?\p"
	.string "Pick whichever one you like.$"

@ ---------------------------------------------------------------- Hide-flag helpers (admins, after the Hoenn League)
@ Each map's OnTransition calls one of these (hidden unless FLAG_HOENN_LEAGUE_CLEARED).
NP1_EventScript_ShowMattIfLeagueCleared::
	setflag FLAG_NP1_HIDE_MATT
	goto_if_unset FLAG_HOENN_LEAGUE_CLEARED, EventScript_Return
	clearflag FLAG_NP1_HIDE_MATT
	return

NP1_EventScript_ShowTabithaIfLeagueCleared::
	setflag FLAG_NP1_HIDE_TABITHA
	goto_if_unset FLAG_HOENN_LEAGUE_CLEARED, EventScript_Return
	clearflag FLAG_NP1_HIDE_TABITHA
	return

NP1_EventScript_ShowCourtneyIfLeagueCleared::
	setflag FLAG_NP1_HIDE_COURTNEY
	goto_if_unset FLAG_HOENN_LEAGUE_CLEARED, EventScript_Return
	clearflag FLAG_NP1_HIDE_COURTNEY
	return

SlateportCity_Harbor_OnTransition::
	call NP1_EventScript_ShowMattIfLeagueCleared
	end

NP1_OnTransition_Lavaridge::
	call NP1_EventScript_ShowTabithaIfLeagueCleared
	goto HoennJirachi_OnTransition_Lavaridge

MeteorFalls_1F_1R_OnTransition::
	call NP1_EventScript_ShowCourtneyIfLeagueCleared
	end

@ ---------------------------------------------------------------- 2. Ex-grunts with new jobs
@ Battle ones: talk, YES/NO, trainerbattle_no_intro. Teams: Emerald Legacy grunt teams (route-scaled).
SlateportCity_Harbor_EventScript_AquaGrunt1::
	lock
	faceplayer
	goto_if_defeated TRAINER_NP1_GRUNT_AQUA_1, SlateportCity_Harbor_EventScript_AquaGrunt1Done
	msgbox SlateportCity_Harbor_Text_AquaGrunt1Intro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, SlateportCity_Harbor_EventScript_AquaGrunt1Decline
	trainerbattle_no_intro TRAINER_NP1_GRUNT_AQUA_1, SlateportCity_Harbor_Text_AquaGrunt1Defeat
SlateportCity_Harbor_EventScript_AquaGrunt1Done::
	msgbox SlateportCity_Harbor_Text_AquaGrunt1After, MSGBOX_DEFAULT
	release
	end

SlateportCity_Harbor_EventScript_AquaGrunt1Decline::
	msgbox SlateportCity_Harbor_Text_AquaGrunt1Decline, MSGBOX_DEFAULT
	release
	end

SlateportCity_Harbor_EventScript_AquaGrunt2::
	lock
	faceplayer
	goto_if_defeated TRAINER_NP1_GRUNT_AQUA_2, SlateportCity_Harbor_EventScript_AquaGrunt2Done
	msgbox SlateportCity_Harbor_Text_AquaGrunt2Intro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, SlateportCity_Harbor_EventScript_AquaGrunt2Decline
	trainerbattle_no_intro TRAINER_NP1_GRUNT_AQUA_2, SlateportCity_Harbor_Text_AquaGrunt2Defeat
SlateportCity_Harbor_EventScript_AquaGrunt2Done::
	msgbox SlateportCity_Harbor_Text_AquaGrunt2After, MSGBOX_DEFAULT
	release
	end

SlateportCity_Harbor_EventScript_AquaGrunt2Decline::
	msgbox SlateportCity_Harbor_Text_AquaGrunt2Decline, MSGBOX_DEFAULT
	release
	end

SlateportCity_Harbor_EventScript_AquaGrunt3::
	msgbox SlateportCity_Harbor_Text_AquaGrunt3, MSGBOX_NPC
	end

MtChimney_CableCarStation_EventScript_MagmaGrunt2::
	lock
	faceplayer
	goto_if_defeated TRAINER_NP1_GRUNT_MAGMA_2, MtChimney_CableCarStation_EventScript_MagmaGrunt2Done
	msgbox MtChimney_CableCarStation_Text_MagmaGrunt2Intro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MtChimney_CableCarStation_EventScript_MagmaGrunt2Decline
	trainerbattle_no_intro TRAINER_NP1_GRUNT_MAGMA_2, MtChimney_CableCarStation_Text_MagmaGrunt2Defeat
MtChimney_CableCarStation_EventScript_MagmaGrunt2Done::
	msgbox MtChimney_CableCarStation_Text_MagmaGrunt2After, MSGBOX_DEFAULT
	release
	end

MtChimney_CableCarStation_EventScript_MagmaGrunt2Decline::
	msgbox MtChimney_CableCarStation_Text_MagmaGrunt2Decline, MSGBOX_DEFAULT
	release
	end

MtChimney_CableCarStation_EventScript_MagmaGrunt3::
	msgbox MtChimney_CableCarStation_Text_MagmaGrunt3, MSGBOX_NPC
	end

LavaridgeTown_EventScript_MagmaGrunt1::
	lock
	faceplayer
	goto_if_defeated TRAINER_NP1_GRUNT_MAGMA_1, LavaridgeTown_EventScript_MagmaGrunt1Done
	msgbox LavaridgeTown_Text_MagmaGrunt1Intro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, LavaridgeTown_EventScript_MagmaGrunt1Decline
	trainerbattle_no_intro TRAINER_NP1_GRUNT_MAGMA_1, LavaridgeTown_Text_MagmaGrunt1Defeat
LavaridgeTown_EventScript_MagmaGrunt1Done::
	msgbox LavaridgeTown_Text_MagmaGrunt1After, MSGBOX_DEFAULT
	release
	end

LavaridgeTown_EventScript_MagmaGrunt1Decline::
	msgbox LavaridgeTown_Text_MagmaGrunt1Decline, MSGBOX_DEFAULT
	release
	end

SlateportCity_Harbor_Text_AquaGrunt1Intro:
	.string "Hey, you're {PLAYER}, the KANTO\n"
	.string "CHAMPION!\p"
	.string "I used to wear the TEAM AQUA\n"
	.string "bandana. Now I haul cargo here at\l"
	.string "the harbor.\p"
	.string "For old times' sake, how about a\n"
	.string "battle? Just like the old days!$"

SlateportCity_Harbor_Text_AquaGrunt1Decline:
	.string "Ha ha, fair enough.\n"
	.string "Maybe next time.$"

SlateportCity_Harbor_Text_AquaGrunt1Defeat:
	.string "Ha ha! Just like the old days,\n"
	.string "I lost!$"

SlateportCity_Harbor_Text_AquaGrunt1After:
	.string "Honest work beats big schemes.\p"
	.string "The sea is big enough as it is.\n"
	.string "Nobody needs to flood the world.$"

SlateportCity_Harbor_Text_AquaGrunt2Intro:
	.string "I know that face. KANTO CHAMPION,\n"
	.string "right?\p"
	.string "I left TEAM AQUA when it fell\n"
	.string "apart. These days I tie up the\l"
	.string "ferry ropes.\p"
	.string "My WAILMER and ZUBAT miss a good\n"
	.string "fight, though. Will you oblige?$"

SlateportCity_Harbor_Text_AquaGrunt2Decline:
	.string "Oh, all right.\n"
	.string "The offer stands.$"

SlateportCity_Harbor_Text_AquaGrunt2Defeat:
	.string "Whoa! My poor WAILMER got\n"
	.string "bowled over!$"

SlateportCity_Harbor_Text_AquaGrunt2After:
	.string "That felt good.\p"
	.string "Better than hauling ropes. Okay,\n"
	.string "not better. But close!$"

SlateportCity_Harbor_Text_AquaGrunt3:
	.string "Back when I wore the bandana, I\n"
	.string "never once got to enjoy the sea.\p"
	.string "Now I watch the boats come in all\n"
	.string "day. Turns out that's all I\l"
	.string "ever wanted.$"

MtChimney_CableCarStation_Text_MagmaGrunt2Intro:
	.string "Hey! You're the KANTO CHAMPION!\p"
	.string "I used to be in TEAM MAGMA. Now I\n"
	.string "grease the gears of the CABLE CAR.\p"
	.string "Before I hang the old uniform up\n"
	.string "for good, how about a battle? For\l"
	.string "old times' sake!$"

MtChimney_CableCarStation_Text_MagmaGrunt2Decline:
	.string "No problem. I've got gears to\n"
	.string "oil anyway.$"

MtChimney_CableCarStation_Text_MagmaGrunt2Defeat:
	.string "Oof! Burned out!$"

MtChimney_CableCarStation_Text_MagmaGrunt2After:
	.string "Thanks for the battle.\p"
	.string "It's quieter up on the mountain\n"
	.string "now. I don't miss the shouting.$"

MtChimney_CableCarStation_Text_MagmaGrunt3:
	.string "Turns out I'm better at fixing\n"
	.string "cable cars than digging up\l"
	.string "volcanoes.\p"
	.string "The ride up MT. CHIMNEY is safe\n"
	.string "now. I check the cables myself.$"

LavaridgeTown_Text_MagmaGrunt1Intro:
	.string "Aaah… Oh! Ahem!\p"
	.string "You caught me soaking, {PLAYER}.\n"
	.string "I'm retired from TEAM MAGMA, you\l"
	.string "know. These hot springs are my\l"
	.string "pension.\p"
	.string "But my NUMEL and ZANGOOSE could\n"
	.string "use some exercise. For old\l"
	.string "times' sake?$"

LavaridgeTown_Text_MagmaGrunt1Decline:
	.string "Fine, fine. Back into the water\n"
	.string "for me.$"

LavaridgeTown_Text_MagmaGrunt1Defeat:
	.string "Hot! Too hot! I need to cool off!$"

LavaridgeTown_Text_MagmaGrunt1After:
	.string "Aaah… Nothing like a loss and a\n"
	.string "hot spring.\p"
	.string "I'd recommend the springs to\n"
	.string "anyone. Even a CHAMPION.$"

@ ---------------------------------------------------------------- 3. Reformed admins (after the Hoenn League)
@ One-time battles (trainer flag). Teams: Emerald Legacy admin teams, ace at GetProgressLevelCap().
SlateportCity_Harbor_EventScript_Matt::
	lock
	faceplayer
	goto_if_defeated TRAINER_NP1_MATT, SlateportCity_Harbor_EventScript_MattDone
	msgbox SlateportCity_Harbor_Text_MattIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, SlateportCity_Harbor_EventScript_MattDecline
	trainerbattle_no_intro TRAINER_NP1_MATT, SlateportCity_Harbor_Text_MattDefeat
SlateportCity_Harbor_EventScript_MattDone::
	msgbox SlateportCity_Harbor_Text_MattAfter, MSGBOX_DEFAULT
	release
	end

SlateportCity_Harbor_EventScript_MattDecline::
	msgbox SlateportCity_Harbor_Text_MattDecline, MSGBOX_DEFAULT
	release
	end

LavaridgeTown_EventScript_Tabitha::
	lock
	faceplayer
	goto_if_defeated TRAINER_NP1_TABITHA, LavaridgeTown_EventScript_TabithaDone
	msgbox LavaridgeTown_Text_TabithaIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, LavaridgeTown_EventScript_TabithaDecline
	trainerbattle_no_intro TRAINER_NP1_TABITHA, LavaridgeTown_Text_TabithaDefeat
LavaridgeTown_EventScript_TabithaDone::
	msgbox LavaridgeTown_Text_TabithaAfter, MSGBOX_DEFAULT
	release
	end

LavaridgeTown_EventScript_TabithaDecline::
	msgbox LavaridgeTown_Text_TabithaDecline, MSGBOX_DEFAULT
	release
	end

MeteorFalls_1F_1R_EventScript_Courtney::
	lock
	faceplayer
	goto_if_defeated TRAINER_NP1_COURTNEY, MeteorFalls_1F_1R_EventScript_CourtneyDone
	msgbox MeteorFalls_1F_1R_Text_CourtneyIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MeteorFalls_1F_1R_EventScript_CourtneyDecline
	trainerbattle_no_intro TRAINER_NP1_COURTNEY, MeteorFalls_1F_1R_Text_CourtneyDefeat
MeteorFalls_1F_1R_EventScript_CourtneyDone::
	msgbox MeteorFalls_1F_1R_Text_CourtneyAfter, MSGBOX_DEFAULT
	release
	end

MeteorFalls_1F_1R_EventScript_CourtneyDecline::
	msgbox MeteorFalls_1F_1R_Text_CourtneyDecline, MSGBOX_DEFAULT
	release
	end

SlateportCity_Harbor_Text_MattIntro:
	.string "Hehehe! Look who it is!\p"
	.string "The KANTO CHAMPION, here in HOENN.\n"
	.string "I heard, {PLAYER}.\p"
	.string "After TEAM AQUA broke up, I took a\n"
	.string "job on these docks. Honest sweat\l"
	.string "feels better than scheming.\p"
	.string "But my team never retired. Battle\n"
	.string "me, {PLAYER}!$"

SlateportCity_Harbor_Text_MattDecline:
	.string "Hehehe! Take your time.\n"
	.string "I'm not going anywhere.$"

SlateportCity_Harbor_Text_MattDefeat:
	.string "Hehehe… That's a CHAMPION\n"
	.string "for you!$"

SlateportCity_Harbor_Text_MattAfter:
	.string "No hard feelings.\p"
	.string "If you're ever down at the docks,\n"
	.string "lunch is on me. Hehehe!$"

LavaridgeTown_Text_TabithaIntro:
	.string "Hehehe! So the KANTO CHAMPION\n"
	.string "finds me at last!\p"
	.string "These hot springs are the finest\n"
	.string "reward for a former TEAM MAGMA\l"
	.string "man.\p"
	.string "But I've kept my team in shape.\n"
	.string "How about a battle, {PLAYER}?$"

LavaridgeTown_Text_TabithaDecline:
	.string "Hehehe! Of course.\n"
	.string "The water is too good to leave.$"

LavaridgeTown_Text_TabithaDefeat:
	.string "Hehehe… Hahaha! Splendid!\n"
	.string "Absolutely splendid!$"

LavaridgeTown_Text_TabithaAfter:
	.string "Hehehe. Retirement suits me.\p"
	.string "Come back to the springs any time,\n"
	.string "{PLAYER}.$"

MeteorFalls_1F_1R_Text_CourtneyIntro:
	.string "Ahahahaha! Observation complete.\p"
	.string "You are {PLAYER}, the KANTO\n"
	.string "CHAMPION. Arrival in HOENN\l"
	.string "confirmed.\p"
	.string "TEAM MAGMA is no more. I now study\n"
	.string "the rocks of METEOR FALLS.\l"
	.string "Peacefully.\p"
	.string "But a battle is requested.\n"
	.string "Initiating!$"

MeteorFalls_1F_1R_Text_CourtneyDecline:
	.string "…Understood.\n"
	.string "Standing by for your return.$"

MeteorFalls_1F_1R_Text_CourtneyDefeat:
	.string "…Affirmative. Defeat confirmed.$"

MeteorFalls_1F_1R_Text_CourtneyAfter:
	.string "Ahahahaha! Data recorded.\p"
	.string "The meteor rocks here are\n"
	.string "fascinating. Please visit again.$"

@ ---------------------------------------------------------------- 4. Mauville storyteller
@ Fixed tales, one per talk, rotating: 0 Brendan, 1 the Champion, 2 (after the Hoenn League) the player's own tale.
MauvilleCity_PokemonCenter_1F_EventScript_Storyteller::
	lock
	faceplayer
	msgbox MauvilleCity_PokemonCenter_1F_Text_WillYouHearMyTale, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MauvilleCity_PokemonCenter_1F_EventScript_DeclineStoryteller
	goto_if_unset FLAG_HOENN_LEAGUE_CLEARED, MauvilleCity_PokemonCenter_1F_EventScript_TwoTales
	goto_if_lt VAR_NP1_OLDMAN_TALE, 3, MauvilleCity_PokemonCenter_1F_EventScript_PickTale
	setvar VAR_NP1_OLDMAN_TALE, 0
	goto MauvilleCity_PokemonCenter_1F_EventScript_PickTale

MauvilleCity_PokemonCenter_1F_EventScript_TwoTales::
	goto_if_lt VAR_NP1_OLDMAN_TALE, 2, MauvilleCity_PokemonCenter_1F_EventScript_PickTale
	setvar VAR_NP1_OLDMAN_TALE, 0
MauvilleCity_PokemonCenter_1F_EventScript_PickTale::
	goto_if_eq VAR_NP1_OLDMAN_TALE, 0, MauvilleCity_PokemonCenter_1F_EventScript_TaleBrendan
	goto_if_eq VAR_NP1_OLDMAN_TALE, 1, MauvilleCity_PokemonCenter_1F_EventScript_TaleChampion
	goto MauvilleCity_PokemonCenter_1F_EventScript_TalePlayer

MauvilleCity_PokemonCenter_1F_EventScript_TaleBrendan::
	msgbox MauvilleCity_PokemonCenter_1F_Text_TaleBrendan, MSGBOX_DEFAULT
	goto MauvilleCity_PokemonCenter_1F_EventScript_TaleEndsOther

MauvilleCity_PokemonCenter_1F_EventScript_TaleChampion::
	msgbox MauvilleCity_PokemonCenter_1F_Text_TaleChampion, MSGBOX_DEFAULT
	goto MauvilleCity_PokemonCenter_1F_EventScript_TaleEndsOther

MauvilleCity_PokemonCenter_1F_EventScript_TaleEndsOther::
	msgbox MauvilleCity_PokemonCenter_1F_Text_CouldThereBeOtherLegends, MSGBOX_DEFAULT
	addvar VAR_NP1_OLDMAN_TALE, 1
	release
	end

MauvilleCity_PokemonCenter_1F_EventScript_TalePlayer::
	msgbox MauvilleCity_PokemonCenter_1F_Text_TalePlayer, MSGBOX_DEFAULT
	msgbox MauvilleCity_PokemonCenter_1F_Text_NewLegend, MSGBOX_DEFAULT
	setvar VAR_NP1_OLDMAN_TALE, 0
	release
	end

MauvilleCity_PokemonCenter_1F_EventScript_DeclineStoryteller::
	msgbox MauvilleCity_PokemonCenter_1F_Text_StorytellerFeelingTheBlues, MSGBOX_DEFAULT
	release
	end

MauvilleCity_PokemonCenter_1F_Text_WillYouHearMyTale:
	.string "I'm the STORYTELLER.\n"
	.string "I'll tell you tales of legendary\l"
	.string "TRAINERS.\p"
	.string "Will you hear my tale?$"

MauvilleCity_PokemonCenter_1F_Text_StorytellerFeelingTheBlues:
	.string "Oh…\n"
	.string "You've left me feeling the blues…$"

MauvilleCity_PokemonCenter_1F_Text_TaleBrendan:
	.string "Then lend me your ear.\p"
	.string "This is the tale of BRENDAN of\n"
	.string "LITTLEROOT TOWN.\p"
	.string "When GROUDON and KYOGRE awoke, the\n"
	.string "very sky went mad.\p"
	.string "Yet one young TRAINER climbed the\n"
	.string "SKY PILLAR, and stood before the\l"
	.string "mighty RAYQUAZA.\p"
	.string "And the green dragon was calmed.\n"
	.string "It flew forth to quiet the two\l"
	.string "giants of land and sea.\p"
	.string "BRENDAN of LITTLEROOT…\n"
	.string "A legend of HOENN, truly!$"

MauvilleCity_PokemonCenter_1F_Text_TaleChampion:
	.string "Then lend me your ear.\p"
	.string "This is the tale of STEVEN, the\n"
	.string "CHAMPION of HOENN.\p"
	.string "He loved nothing so much as stones.\n"
	.string "Caves, tunnels, the deep dark\l"
	.string "places of the earth…\p"
	.string "Yet when he climbed the stairs of\n"
	.string "EVER GRANDE CITY, no TRAINER in\l"
	.string "all of HOENN could stop him.\p"
	.string "The ELITE FOUR fell, one by one,\n"
	.string "before his steel POKéMON.\p"
	.string "And at the end, STEVEN took his\n"
	.string "seat as the CHAMPION.\p"
	.string "Hard as steel, calm as stone…\n"
	.string "That is a legend indeed!$"

MauvilleCity_PokemonCenter_1F_Text_TalePlayer:
	.string "Ah! This tale is brand new!\p"
	.string "It is the tale of {PLAYER}, the\n"
	.string "CHAMPION of far-off KANTO.\p"
	.string "{PLAYER} crossed the sea to HOENN\n"
	.string "and walked the long road to EVER\l"
	.string "GRANDE CITY.\p"
	.string "The ELITE FOUR fell…\n"
	.string "And then {PLAYER} stood before\l"
	.string "STEVEN, the HOENN CHAMPION…\p"
	.string "And beat him, too!\p"
	.string "Two regions, two CHAMPIONS…\n"
	.string "{PLAYER}'s name now rests in the\l"
	.string "HALL OF FAME of HOENN!$"

MauvilleCity_PokemonCenter_1F_Text_NewLegend:
	.string "That is indeed magnificent!\n"
	.string "It's the birth of a new legend!$"

MauvilleCity_PokemonCenter_1F_Text_CouldThereBeOtherLegends:
	.string "It gets me thinking, could there be\n"
	.string "other TRAINERS with more impressive\l"
	.string "legends awaiting discovery?$"

@ ---------------------------------------------------------------- 5. Lilycove Trainer Fan Club
@ Before FLAG_HOENN_LEAGUE_CLEARED: the members are fans of the HOENN CHAMPION (STEVEN).
@ After: they are the player's fans. Every line is Emerald's (the "favourite trainer" form with STEVEN spelled out).
LilycoveCity_PokemonTrainerFanClub_EventScript_Lass::
	lock
	faceplayer
	goto_if_set FLAG_HOENN_LEAGUE_CLEARED, LilycoveCity_PokemonTrainerFanClub_EventScript_LassFan
	msgbox LilycoveCity_PokemonTrainerFanClub_Text_LassStevenFan, MSGBOX_DEFAULT
	release
	end

LilycoveCity_PokemonTrainerFanClub_EventScript_LassFan::
	msgbox LilycoveCity_PokemonTrainerFanClub_Text_ImPullingForYou, MSGBOX_DEFAULT
	release
	end

LilycoveCity_PokemonTrainerFanClub_EventScript_Man::
	lock
	faceplayer
	goto_if_set FLAG_HOENN_LEAGUE_CLEARED, LilycoveCity_PokemonTrainerFanClub_EventScript_ManFan
	msgbox LilycoveCity_PokemonTrainerFanClub_Text_ManStevenFan, MSGBOX_DEFAULT
	release
	end

LilycoveCity_PokemonTrainerFanClub_EventScript_ManFan::
	msgbox LilycoveCity_PokemonTrainerFanClub_Text_YoureOneWeWantToWin, MSGBOX_DEFAULT
	release
	end

LilycoveCity_PokemonTrainerFanClub_EventScript_PokefanM::
	lock
	faceplayer
	goto_if_set FLAG_HOENN_LEAGUE_CLEARED, LilycoveCity_PokemonTrainerFanClub_EventScript_PokefanMFan
	msgbox LilycoveCity_PokemonTrainerFanClub_Text_WeDiscussStrongestTrainers, MSGBOX_DEFAULT
	release
	end

LilycoveCity_PokemonTrainerFanClub_EventScript_PokefanMFan::
	msgbox LilycoveCity_PokemonTrainerFanClub_Text_YouveSurpassedUs, MSGBOX_DEFAULT
	release
	end

LilycoveCity_PokemonTrainerFanClub_EventScript_LittleGirl::
	lock
	faceplayer
	goto_if_set FLAG_HOENN_LEAGUE_CLEARED, LilycoveCity_PokemonTrainerFanClub_EventScript_LittleGirlFan
	msgbox LilycoveCity_PokemonTrainerFanClub_Text_LittleGirlStevenFan, MSGBOX_DEFAULT
	release
	end

LilycoveCity_PokemonTrainerFanClub_EventScript_LittleGirlFan::
	msgbox LilycoveCity_PokemonTrainerFanClub_Text_OhWoweeItsPlayer, MSGBOX_DEFAULT
	release
	end

LilycoveCity_PokemonTrainerFanClub_EventScript_NinjaBoy::
	lock
	faceplayer
	goto_if_set FLAG_HOENN_LEAGUE_CLEARED, LilycoveCity_PokemonTrainerFanClub_EventScript_NinjaBoyFan
	msgbox LilycoveCity_PokemonTrainerFanClub_Text_NinjaBoyStevenFan, MSGBOX_DEFAULT
	release
	end

LilycoveCity_PokemonTrainerFanClub_EventScript_NinjaBoyFan::
	msgbox LilycoveCity_PokemonTrainerFanClub_Text_WantToBeStrongLikeYou, MSGBOX_DEFAULT
	release
	end

LilycoveCity_PokemonTrainerFanClub_EventScript_Boy::
	lock
	faceplayer
	goto_if_set FLAG_HOENN_LEAGUE_CLEARED, LilycoveCity_PokemonTrainerFanClub_EventScript_BoyFan
	msgbox LilycoveCity_PokemonTrainerFanClub_Text_BoyStevenFan, MSGBOX_DEFAULT
	release
	end

LilycoveCity_PokemonTrainerFanClub_EventScript_BoyFan::
	msgbox LilycoveCity_PokemonTrainerFanClub_Text_YoureAmazingAfterAll, MSGBOX_DEFAULT
	release
	end

LilycoveCity_PokemonTrainerFanClub_EventScript_Woman::
	lock
	faceplayer
	goto_if_set FLAG_HOENN_LEAGUE_CLEARED, LilycoveCity_PokemonTrainerFanClub_EventScript_WomanFan
	msgbox LilycoveCity_PokemonTrainerFanClub_Text_WomanStevenFan, MSGBOX_DEFAULT
	release
	end

LilycoveCity_PokemonTrainerFanClub_EventScript_WomanFan::
	msgbox LilycoveCity_PokemonTrainerFanClub_Text_YouChangedMyMind, MSGBOX_DEFAULT
	release
	end

LilycoveCity_PokemonTrainerFanClub_EventScript_ExpertF::
	lock
	faceplayer
	goto_if_set FLAG_HOENN_LEAGUE_CLEARED, LilycoveCity_PokemonTrainerFanClub_EventScript_ExpertFFan
	msgbox LilycoveCity_PokemonTrainerFanClub_Text_HaventRealizedPotential, MSGBOX_DEFAULT
	release
	end

LilycoveCity_PokemonTrainerFanClub_EventScript_ExpertFFan::
	msgbox LilycoveCity_PokemonTrainerFanClub_Text_YouImpressive, MSGBOX_DEFAULT
	release
	end

@ ---- before the Hoenn League: Champion STEVEN fans (Emerald's "favourite trainer" lines with the name filled in)
LilycoveCity_PokemonTrainerFanClub_Text_LassStevenFan:
	.string "I can't help it, I can only get to\n"
	.string "like STEVEN…$"

LilycoveCity_PokemonTrainerFanClub_Text_ManStevenFan:
	.string "I hate to say this, but the TRAINER\n"
	.string "everybody's talking about is\l"
	.string "STEVEN, no question about it!\p"
	.string "That TRAINER's power…\n"
	.string "It's out of the ordinary.$"

LilycoveCity_PokemonTrainerFanClub_Text_WeDiscussStrongestTrainers:
	.string "Everyone here, we're all huge fans\n"
	.string "of POKéMON battles.\p"
	.string "We discuss who we consider to be\n"
	.string "the strongest of all TRAINERS.\p"
	.string "And now the KANTO CHAMPION walks\n"
	.string "into our club!\p"
	.string "Beat the HOENN LEAGUE, and we\n"
	.string "might even become your fans!$"

LilycoveCity_PokemonTrainerFanClub_Text_LittleGirlStevenFan:
	.string "STEVEN is really cool…\p"
	.string "Everyone thinks so, right, right?$"

LilycoveCity_PokemonTrainerFanClub_Text_NinjaBoyStevenFan:
	.string "STEVEN is so wickedly cool…\n"
	.string "I want to shake hands with my hero.$"

LilycoveCity_PokemonTrainerFanClub_Text_BoyStevenFan:
	.string "You're the KANTO CHAMPION,\n"
	.string "I know.\p"
	.string "But here in HOENN, I think STEVEN\n"
	.string "is number one right now.\p"
	.string "That's just my opinion.\n"
	.string "Don't worry about it too much.$"

LilycoveCity_PokemonTrainerFanClub_Text_WomanStevenFan:
	.string "Among the recently hot TRAINERS,\n"
	.string "STEVEN is the standout.\p"
	.string "That toughness, it's simply not\n"
	.string "normal.\p"
	.string "A CHAMPION from KANTO, you say?\n"
	.string "Well, STEVEN is in a class of\l"
	.string "his own.$"

LilycoveCity_PokemonTrainerFanClub_Text_HaventRealizedPotential:
	.string "Yes, I see a CHAMPION's strength\n"
	.string "in your eyes.\p"
	.string "But!\p"
	.string "HOENN has yet to see what you\n"
	.string "can really do.$"

@ ---- after the Hoenn League: the player's fans (Emerald's "you're our favourite" lines)
LilycoveCity_PokemonTrainerFanClub_Text_ImPullingForYou:
	.string "Oh!\n"
	.string "{PLAYER}!\p"
	.string "Go for it!\n"
	.string "I'm pulling for you!$"

LilycoveCity_PokemonTrainerFanClub_Text_YoureOneWeWantToWin:
	.string "Yo, {PLAYER}!\n"
	.string "You're the one we want to win!$"

@ Emerald: "You've surpassed your own father in every regard!" The father line would imply Norman, so it is made general.
LilycoveCity_PokemonTrainerFanClub_Text_YouveSurpassedUs:
	.string "You've surpassed all of us in every\n"
	.string "regard!\p"
	.string "I'm telling you, so there's no\n"
	.string "question about it at all!$"

LilycoveCity_PokemonTrainerFanClub_Text_OhWoweeItsPlayer:
	.string "Oh, woweee! It's {PLAYER}!\n"
	.string "For real, too!\p"
	.string "Please, shake my hand, shake my\n"
	.string "hand!$"

LilycoveCity_PokemonTrainerFanClub_Text_WantToBeStrongLikeYou:
	.string "Whoa! It's {PLAYER}!\n"
	.string "Wicked!\p"
	.string "When I grow up, I want to be strong\n"
	.string "like you, {PLAYER}!$"

LilycoveCity_PokemonTrainerFanClub_Text_YoureAmazingAfterAll:
	.string "{PLAYER}!\n"
	.string "You are amazing after all!\p"
	.string "Ever since I set eyes on you,\n"
	.string "I knew that you were great.\p"
	.string "It looks like my eyes didn't\n"
	.string "deceive me.$"

LilycoveCity_PokemonTrainerFanClub_Text_YouChangedMyMind:
	.string "You've changed my mind!\n"
	.string "You are strong, aren't you?\p"
	.string "I'd like you to tell me how you\n"
	.string "managed to get so strong!$"

LilycoveCity_PokemonTrainerFanClub_Text_YouImpressive:
	.string "You…\p"
	.string "Impressive!$"
