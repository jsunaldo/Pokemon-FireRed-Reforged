FortreeCity_House2_MapScripts::
	.byte 0

FortreeCity_House2_EventScript_HiddenPowerGiver::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_FORTREECITY_HOUSE2_HIDDENPOWERGIVER, FortreeCity_House2_EventScript_HiddenPowerGiver_Done
	msgbox FortreeCity_House2_Text_HiddenPowerGiverIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_TM10_HIDDEN_POWER, 1
	goto_if_eq VAR_RESULT, FALSE, FortreeCity_House2_EventScript_HiddenPowerGiver_NoRoom
	giveitem ITEM_TM10_HIDDEN_POWER, 1
	setflag FLAG_HNPC_FORTREECITY_HOUSE2_HIDDENPOWERGIVER
	release
	end

FortreeCity_House2_EventScript_HiddenPowerGiver_Done::
	msgbox FortreeCity_House2_Text_HiddenPowerGiverDone, MSGBOX_DEFAULT
	release
	end

FortreeCity_House2_EventScript_HiddenPowerGiver_NoRoom::
	msgbox FortreeCity_House2_Text_HiddenPowerGiverNoRoom, MSGBOX_DEFAULT
	release
	end

FortreeCity_House2_EventScript_NpcStub1::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_FORTREECITY_HOUSE2_NPCSTUB1, FortreeCity_House2_EventScript_NpcStub1_Taught
	msgbox FortreeCity_House2_Text_NpcStub1Intro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FortreeCity_House2_EventScript_NpcStub1_Declined
	call EventScript_CanOnlyBeLearnedOnce
	goto_if_eq VAR_RESULT, NO, FortreeCity_House2_EventScript_NpcStub1_Declined
	msgbox FortreeCity_House2_Text_NpcStub1Which
	setvar VAR_0x8005, MOVETUTOR_DREAM_EATER
	call EventScript_ChooseMoveTutorMon
	goto_if_eq VAR_RESULT, FALSE, FortreeCity_House2_EventScript_NpcStub1_Declined
	setflag FLAG_HNPC_FORTREECITY_HOUSE2_NPCSTUB1
	goto FortreeCity_House2_EventScript_NpcStub1_Taught
	end

FortreeCity_House2_EventScript_NpcStub1_Declined::
	msgbox FortreeCity_House2_Text_NpcStub1Declined
	release
	end

FortreeCity_House2_EventScript_NpcStub1_Taught::
	msgbox FortreeCity_House2_Text_NpcStub1Taught
	release
	end

FortreeCity_House2_Text_HiddenPowerGiverIntro:
	.string "Oh! Splendid!\n"
	.string "Your hidden power has awoken!\p"
	.string "Here, take this and awaken the\n"
	.string "hidden power of your POKéMON.$"

FortreeCity_House2_Text_HiddenPowerGiverDone:
	.string "HIDDEN POWER is a move that changes\n"
	.string "with the POKéMON.$"

FortreeCity_House2_Text_HiddenPowerGiverNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"

FortreeCity_House2_Text_NpcStub1Intro:
	.string "Zzz... Oh! Hello. I study dreams for\n"
	.string "a living.\p"
	.string "I can teach one POKéMON DREAM\n"
	.string "EATER.\p"
	.string "It only works on a sleeping foe,\n"
	.string "mind you.\p"
	.string "Interested?$"

FortreeCity_House2_Text_NpcStub1Which:
	.string "Which POKéMON should learn it?$"

FortreeCity_House2_Text_NpcStub1Declined:
	.string "A dream deferred is a dream kept.\n"
	.string "Come back whenever you like.$"

FortreeCity_House2_Text_NpcStub1Taught:
	.string "DREAM EATER feeds on a sleeper's\n"
	.string "dreams.\p"
	.string "Pair it with a move that puts foes\n"
	.string "to sleep.$"
