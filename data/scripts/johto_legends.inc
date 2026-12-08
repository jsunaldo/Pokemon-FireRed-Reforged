@ v3 Johto legendaries (branch v3-legends).
@ Ho-Oh (Tin Tower roof, Lv 65) and Lugia (Whirl Islands chamber, Lv 65; Crystal Legacy has 60, +5 for the 2026-12-07 ladder) follow Crystal Legacy: each appears only for a player
@ holding the matching wing, is a one-time static battle, and never returns once defeated or caught. Fleeing leaves it there
@ (same pattern as Mewtwo / Moltres). Celebi follows Heart & Soul: GS BALL -> Kurt -> Ilex Forest shrine (Lv 40).
@ Every encounter goes through setwildbattle + StartLegendaryBattle, so the randomizer's RCAT_STATIC hook applies.
@ Gate: FLAG_LEGENDS_JOHTO_LEAGUE_CLEARED (constants/legends.h) is the only "league cleared" check used here.

@ ---------------------------------------------------------------------------------------------------------------------
@ Ho-Oh: TinTower_RoofDay
@ ---------------------------------------------------------------------------------------------------------------------

Legends_TinTowerRoof_OnTransition::
	setflag FLAG_LEGENDS_HIDE_HOOH
	call_if_unset FLAG_LEGENDS_FOUGHT_HOOH, Legends_HoOh_TryShow
	end

Legends_HoOh_TryShow::
	checkitem ITEM_RAINBOW_WING
	goto_if_eq VAR_RESULT, FALSE, EventScript_Return
	clearflag FLAG_LEGENDS_HIDE_HOOH
	return

Legends_TinTowerRoof_OnResume::
	call_if_set FLAG_SYS_SPECIAL_WILD_BATTLE, Legends_HoOh_TryRemove
	end

Legends_HoOh_TryRemove::
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_CAUGHT, EventScript_Return
	removeobject VAR_LAST_TALKED
	return

Legends_HoOh::
	goto_if_questlog EventScript_ReleaseEnd
	special QuestLog_CutRecording
	lock
	faceplayer
	call LegendScene_HoOh
	faceplayer
	setwildbattle SPECIES_HO_OH, LEGENDS_HOOH_LEVEL
	waitse
	playmoncry SPECIES_HO_OH, CRY_MODE_ENCOUNTER
	message Legends_Text_HoOhCry
	waitmessage
	waitmoncry
	delay 20
	playbgm MUS_ENCOUNTER_GYM_LEADER, 0
	waitbuttonpress
	setflag FLAG_SYS_SPECIAL_WILD_BATTLE
	special StartLegendaryBattle
	waitstate
	clearflag FLAG_SYS_SPECIAL_WILD_BATTLE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, Legends_HoOh_Defeated
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, Legends_HoOh_Ran
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, Legends_HoOh_Ran
	setflag FLAG_LEGENDS_FOUGHT_HOOH
	release
	end

Legends_HoOh_Defeated::
	setflag FLAG_LEGENDS_FOUGHT_HOOH
	goto EventScript_RemoveStaticMon
	end

Legends_HoOh_Ran::
	setvar VAR_0x8004, SPECIES_HO_OH
	goto EventScript_MonFlewAway
	end

@ ---------------------------------------------------------------------------------------------------------------------
@ Lugia: WhirlIslands_LugiaChamber
@ ---------------------------------------------------------------------------------------------------------------------

Legends_LugiaChamber_OnTransition::
	setflag FLAG_LEGENDS_HIDE_LUGIA
	call_if_unset FLAG_LEGENDS_FOUGHT_LUGIA, Legends_Lugia_TryShow
	end

Legends_Lugia_TryShow::
	checkitem ITEM_SILVER_WING
	goto_if_eq VAR_RESULT, FALSE, EventScript_Return
	clearflag FLAG_LEGENDS_HIDE_LUGIA
	return

Legends_LugiaChamber_OnResume::
	call_if_set FLAG_SYS_SPECIAL_WILD_BATTLE, Legends_Lugia_TryRemove
	end

Legends_Lugia_TryRemove::
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_CAUGHT, EventScript_Return
	removeobject VAR_LAST_TALKED
	return

Legends_Lugia::
	goto_if_questlog EventScript_ReleaseEnd
	special QuestLog_CutRecording
	lock
	faceplayer
	call LegendScene_Lugia
	faceplayer
	setwildbattle SPECIES_LUGIA, LEGENDS_LUGIA_LEVEL
	waitse
	playmoncry SPECIES_LUGIA, CRY_MODE_ENCOUNTER
	message Legends_Text_LugiaCry
	waitmessage
	waitmoncry
	delay 20
	playbgm MUS_ENCOUNTER_GYM_LEADER, 0
	waitbuttonpress
	setflag FLAG_SYS_SPECIAL_WILD_BATTLE
	special StartLegendaryBattle
	waitstate
	clearflag FLAG_SYS_SPECIAL_WILD_BATTLE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, Legends_Lugia_Defeated
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, Legends_Lugia_Ran
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, Legends_Lugia_Ran
	setflag FLAG_LEGENDS_FOUGHT_LUGIA
	release
	end

Legends_Lugia_Defeated::
	setflag FLAG_LEGENDS_FOUGHT_LUGIA
	goto EventScript_RemoveStaticMon
	end

Legends_Lugia_Ran::
	setvar VAR_0x8004, SPECIES_LUGIA
	goto EventScript_MonFlewAway
	end

@ ---------------------------------------------------------------------------------------------------------------------
@ The wings (Crystal Legacy): Tin Tower 1F sage gives the RAINBOW WING, the Pewter old man the SILVER WING.
@ Both wait for the Johto league (gate macro).
@ ---------------------------------------------------------------------------------------------------------------------

Legends_TinTowerSage::
	lock
	faceplayer
	goto_if_set FLAG_LEGENDS_GOT_RAINBOW_WING, Legends_TinTowerSage_Again
	goto_if_unset FLAG_LEGENDS_JOHTO_LEAGUE_CLEARED, Legends_TinTowerSage_NotYet
	msgbox Legends_Text_SageGive, MSGBOX_DEFAULT
	giveitem ITEM_RAINBOW_WING
	goto_if_eq VAR_RESULT, FALSE, EventScript_BagIsFull
	setflag FLAG_LEGENDS_GOT_RAINBOW_WING
	msgbox Legends_Text_SageAfter, MSGBOX_DEFAULT
	release
	end

Legends_TinTowerSage_Again::
	msgbox Legends_Text_SageAfter, MSGBOX_DEFAULT
	release
	end

Legends_TinTowerSage_NotYet::
	msgbox Legends_Text_SageNotYet, MSGBOX_DEFAULT
	release
	end

Legends_PewterOldMan::
	lock
	faceplayer
	goto_if_set FLAG_LEGENDS_GOT_SILVER_WING, Legends_PewterOldMan_Again
	goto_if_unset FLAG_LEGENDS_JOHTO_LEAGUE_CLEARED, Legends_PewterOldMan_NotYet
	msgbox Legends_Text_OldManGive, MSGBOX_DEFAULT
	giveitem ITEM_SILVER_WING
	goto_if_eq VAR_RESULT, FALSE, EventScript_BagIsFull
	setflag FLAG_LEGENDS_GOT_SILVER_WING
	msgbox Legends_Text_OldManAfter, MSGBOX_DEFAULT
	release
	end

Legends_PewterOldMan_Again::
	msgbox Legends_Text_OldManAfter, MSGBOX_DEFAULT
	release
	end

Legends_PewterOldMan_NotYet::
	msgbox Legends_Text_OldManNotYet, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------------------------------------------------------------
@ Celebi / GS BALL (Heart & Soul flow)
@   VAR_LEGENDS_GS_STATE: 0 nothing, 1 GS BALL received, 2 Kurt studied it (shrine is live), 3 finished (Celebi caught/defeated)
@ ---------------------------------------------------------------------------------------------------------------------

@ Goldenrod Pokecenter receptionist
Legends_GoldenrodGSBall::
	lock
	faceplayer
	goto_if_set FLAG_LEGENDS_GOT_GS_BALL, Legends_GoldenrodGSBall_Again
	goto_if_unset FLAG_LEGENDS_JOHTO_LEAGUE_CLEARED, Legends_GoldenrodGSBall_NotYet
	msgbox Legends_Text_ReceptionistGive, MSGBOX_DEFAULT
	giveitem ITEM_GS_BALL
	goto_if_eq VAR_RESULT, FALSE, EventScript_BagIsFull
	setflag FLAG_LEGENDS_GOT_GS_BALL
	setvar VAR_LEGENDS_GS_STATE, 1
	msgbox Legends_Text_ReceptionistAfter, MSGBOX_DEFAULT
	release
	end

Legends_GoldenrodGSBall_Again::
	msgbox Legends_Text_ReceptionistAgain, MSGBOX_DEFAULT
	release
	end

Legends_GoldenrodGSBall_NotYet::
	msgbox Legends_Text_ReceptionistNotYet, MSGBOX_DEFAULT
	release
	end

@ Kurt's house. Called from Kurt's own script (caller has already done lock + faceplayer).
@ VAR_RESULT = TRUE when this handled the conversation, FALSE to fall back to Kurt's normal talk.
Legends_Kurt_GSBall::
	goto_if_set FLAG_LEGENDS_CELEBI_DONE, Legends_Kurt_NotHandled
	goto_if_eq VAR_LEGENDS_GS_STATE, 1, Legends_Kurt_Study
	goto_if_eq VAR_LEGENDS_GS_STATE, 2, Legends_Kurt_Reminder
Legends_Kurt_NotHandled::
	setvar VAR_RESULT, FALSE
	return

Legends_Kurt_Study::
	checkitem ITEM_GS_BALL
	goto_if_eq VAR_RESULT, FALSE, Legends_Kurt_NotHandled
	msgbox Legends_Text_KurtWhatIsThat, MSGBOX_DEFAULT
	closemessage
	removeitem ITEM_GS_BALL
	playse SE_BANG
	delay 30
	playse SE_BANG
	delay 30
	msgbox Legends_Text_KurtShaking, MSGBOX_DEFAULT
	closemessage
	playse SE_M_PETAL_DANCE
	waitse
	applymovement LOCALID_RA_KURT, Common_Movement_ExclamationMark
	applymovement OBJ_EVENT_ID_PLAYER, Common_Movement_ExclamationMark
	waitmovement 0
	giveitem ITEM_GS_BALL
	msgbox Legends_Text_KurtGoForest, MSGBOX_DEFAULT
	setvar VAR_LEGENDS_GS_STATE, 2
	setvar VAR_RESULT, TRUE
	return

Legends_Kurt_Reminder::
	msgbox Legends_Text_KurtReminder, MSGBOX_DEFAULT
	setvar VAR_RESULT, TRUE
	return

@ Ilex Forest
Legends_IlexForest_OnTransition::
	setflag FLAG_LEGENDS_HIDE_CELEBI
	end

Legends_IlexShrine::
	lock
	goto_if_set FLAG_LEGENDS_CELEBI_DONE, Legends_IlexShrine_Plain
	goto_if_ne VAR_LEGENDS_GS_STATE, 2, Legends_IlexShrine_Plain
	checkitem ITEM_GS_BALL
	goto_if_eq VAR_RESULT, FALSE, Legends_IlexShrine_Plain
	msgbox Legends_Text_ShrineHole, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Legends_IlexShrine_Cancel
	msgbox Legends_Text_ShrineInsert, MSGBOX_DEFAULT
	closemessage
	clearflag FLAG_LEGENDS_HIDE_CELEBI
	addobject LOCALID_LEGENDS_CELEBI
	call LegendScene_Celebi
	playse SE_M_PETAL_DANCE
	applymovement LOCALID_LEGENDS_CELEBI, Legends_Movement_CelebiFlutter
	waitmovement 0
	playmoncry SPECIES_CELEBI, CRY_MODE_ENCOUNTER
	waitmoncry
	delay 20
	setvar VAR_LAST_TALKED, LOCALID_LEGENDS_CELEBI
	setwildbattle SPECIES_CELEBI, LEGENDS_CELEBI_LEVEL
	setflag FLAG_LEGENDS_HIDE_CELEBI
	playbgm MUS_ENCOUNTER_GYM_LEADER, 0
	special StartLegendaryBattle
	waitstate
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, Legends_IlexShrine_Ran
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, Legends_IlexShrine_Ran
	setflag FLAG_LEGENDS_CELEBI_DONE
	setvar VAR_LEGENDS_GS_STATE, 3
	goto EventScript_RemoveStaticMon
	end

Legends_IlexShrine_Ran::
	setvar VAR_0x8004, SPECIES_CELEBI
	goto EventScript_MonFlewAway
	end

Legends_IlexShrine_Plain::
	msgbox Legends_Text_Shrine, MSGBOX_DEFAULT
	release
	end

Legends_IlexShrine_Cancel::
	release
	end

Legends_Movement_CelebiFlutter:
	walk_in_place_fast_down
	walk_in_place_fast_down
	walk_in_place_fast_down
	delay_16
	face_down
	step_end

@ ---------------------------------------------------------------------------------------------------------------------
@ Text
@ ---------------------------------------------------------------------------------------------------------------------

Legends_Text_HoOhCry:
	.string "Shaoooh!$"

Legends_Text_LugiaCry:
	.string "Gyaaas!$"

Legends_Text_SageGive:
	.string "You have come far, trainer.\p"
	.string "TIN TOWER's guardian has been\n"
	.string "waiting for one such as you.\p"
	.string "This will help you meet it.\n"
	.string "Take it.$"

Legends_Text_SageAfter:
	.string "Climb to the top of TIN TOWER.\n"
	.string "Now, go.$"

Legends_Text_SageNotYet:
	.string "TIN TOWER's guardian shows itself\n"
	.string "only to those who have proven\l"
	.string "themselves against the strongest.$"

Legends_Text_OldManGive:
	.string "Ah, you are the one who beat the\n"
	.string "JOHTO LEAGUE.\p"
	.string "You remind me so much of what I\n"
	.string "was like as a young man.\p"
	.string "Here. I want you to have this\n"
	.string "item I found in JOHTO.$"

Legends_Text_OldManAfter:
	.string "Going to new, unknown places and\n"
	.string "seeing new people…\p"
	.string "Those are the joys of travel.$"

Legends_Text_OldManNotYet:
	.string "I like to watch young trainers set\n"
	.string "off for faraway places.\p"
	.string "Come back and tell me about your\n"
	.string "journey one day.$"

Legends_Text_ReceptionistGive:
	.string "{PLAYER}, isn't it?\p"
	.string "Congratulations!\p"
	.string "As a special deal, a GS BALL has\n"
	.string "been sent just for you!\p"
	.string "Please accept it!$"

Legends_Text_ReceptionistAfter:
	.string "It looks like no ordinary BALL.\p"
	.string "KURT in AZALEA TOWN makes BALLS.\n"
	.string "Perhaps he can tell you more.$"

Legends_Text_ReceptionistAgain:
	.string "Please do come again!$"

Legends_Text_ReceptionistNotYet:
	.string "Welcome to the GOLDENROD\n"
	.string "POKéMON CENTER!\p"
	.string "Please take good care of your\n"
	.string "POKéMON.$"

Legends_Text_KurtWhatIsThat:
	.string "KURT: Wh-what is that?\p"
	.string "I've never seen one before.\p"
	.string "It looks like a POKé BALL, but it\n"
	.string "appears to be something else.\p"
	.string "Let me check it for you.$"

Legends_Text_KurtShaking:
	.string "KURT: {PLAYER}!\p"
	.string "This BALL started to shake while\n"
	.string "I was checking it.\p"
	.string "There must be something to this!$"

Legends_Text_KurtGoForest:
	.string "KURT: {PLAYER}, here's your GS BALL\n"
	.string "back!\p"
	.string "ILEX FOREST is restless!\n"
	.string "Could you go see why?\p"
	.string "There is an old SHRINE deep in\n"
	.string "the forest.$"

Legends_Text_KurtReminder:
	.string "KURT: Did you check the SHRINE in\n"
	.string "ILEX FOREST yet?\p"
	.string "It sounds very restless.$"

Legends_Text_Shrine:
	.string "ILEX FOREST SHRINE…\p"
	.string "It's in honor of the forest's\n"
	.string "protector…$"

Legends_Text_ShrineHole:
	.string "ILEX FOREST SHRINE…\p"
	.string "It's in honor of the forest's\n"
	.string "protector…\p"
	.string "Oh? What is this?\p"
	.string "It's a hole. It looks like the\n"
	.string "GS BALL would fit inside it.\p"
	.string "Want to put the GS BALL here?$"

Legends_Text_ShrineInsert:
	.string "{PLAYER} put in the GS BALL.$"
