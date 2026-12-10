LakeOfRage_House1_MapScripts::
	.byte 0


LakeOfRage_House1_EventScript_HiddenPowerGuy::
	lock
	faceplayer
	goto_if_set FLAG_GOT_HIDDEN_POWER_TM, LakeOfRage_House1_EventScript_HiddenPowerGuyAfter
	msgbox LakeOfRage_House1_Text_Intro, MSGBOX_DEFAULT
	checkitemspace ITEM_TM10_HIDDEN_POWER
	goto_if_eq VAR_RESULT, FALSE, LakeOfRage_House1_EventScript_NoRoom
	giveitem ITEM_TM10_HIDDEN_POWER
	setflag FLAG_GOT_HIDDEN_POWER_TM
	msgbox LakeOfRage_House1_Text_Explanation, MSGBOX_DEFAULT
	release
	end

LakeOfRage_House1_EventScript_NoRoom::
	msgbox LakeOfRage_House1_Text_NoRoom, MSGBOX_DEFAULT
	release
	end

LakeOfRage_House1_EventScript_HiddenPowerGuyAfter::
	msgbox LakeOfRage_House1_Text_Meditating, MSGBOX_DEFAULT
	release
	end

LakeOfRage_House1_Text_Intro:
	.string "…You have strayed far…\p"
	.string "Here I have meditated. Inside me,\n"
	.string "a new power has been awakened.\p"
	.string "Let me share my power with your\n"
	.string "POKéMON. Take this, child.$"

LakeOfRage_House1_Text_Explanation:
	.string "Do you see it? It is HIDDEN POWER!\p"
	.string "It draws out the power of POKéMON\n"
	.string "for attacking.\p"
	.string "Remember this: its type and power\n"
	.string "depend on the POKéMON using it.$"

LakeOfRage_House1_Text_NoRoom:
	.string "…Your BAG is full.\p"
	.string "Make room, child, and return.$"

LakeOfRage_House1_Text_Meditating:
	.string "I am meditating…$"
