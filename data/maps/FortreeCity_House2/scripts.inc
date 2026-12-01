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
	msgbox FortreeCity_House2_Text_NpcStub1, MSGBOX_NPC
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

FortreeCity_House2_Text_NpcStub1:
	.string "Sleep is important for POKéMON.\p"
	.string "A good nap is the best medicine.$"
