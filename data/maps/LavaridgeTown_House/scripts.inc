LavaridgeTown_House_MapScripts::
	.byte 0

LavaridgeTown_House_EventScript_OldMan::
	msgbox LavaridgeTown_House_Text_WifeWarmingEggInHotSprings, MSGBOX_NPC
	end

LavaridgeTown_House_EventScript_NpcStub2::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_LAVARIDGETOWN_HOUSE_NPCSTUB2, LavaridgeTown_House_EventScript_NpcStub2_Taught
	msgbox LavaridgeTown_House_Text_NpcStub2Intro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, LavaridgeTown_House_EventScript_NpcStub2_Declined
	call EventScript_CanOnlyBeLearnedOnce
	goto_if_eq VAR_RESULT, NO, LavaridgeTown_House_EventScript_NpcStub2_Declined
	msgbox LavaridgeTown_House_Text_NpcStub2Which
	setvar VAR_0x8005, MOVETUTOR_MIMIC
	call EventScript_ChooseMoveTutorMon
	goto_if_eq VAR_RESULT, FALSE, LavaridgeTown_House_EventScript_NpcStub2_Declined
	setflag FLAG_HNPC_LAVARIDGETOWN_HOUSE_NPCSTUB2
	goto LavaridgeTown_House_EventScript_NpcStub2_Taught
	end

LavaridgeTown_House_EventScript_NpcStub2_Declined::
	msgbox LavaridgeTown_House_Text_NpcStub2Declined
	release
	end

LavaridgeTown_House_EventScript_NpcStub2_Taught::
	msgbox LavaridgeTown_House_Text_NpcStub2Taught
	release
	end

LavaridgeTown_House_Text_WifeWarmingEggInHotSprings:
	.string "My wife's warming an EGG in the hot\n"
	.string "springs. This is what she told me.\p"
	.string "She left two POKéMON with the DAY\n"
	.string "CARE. And they discovered that\l"
	.string "EGG!$"

LavaridgeTown_House_Text_NpcStub2Intro:
	.string "Heehee! I copy everything I see.\p"
	.string "I can teach one POKéMON to MIMIC\n"
	.string "too.\p"
	.string "It copies the last move its foe\n"
	.string "used.\p"
	.string "Want to try?$"

LavaridgeTown_House_Text_NpcStub2Which:
	.string "Which POKéMON should learn it?$"

LavaridgeTown_House_Text_NpcStub2Declined:
	.string "Aww. Okay! Come back and I'll copy\n"
	.string "that frown.$"

LavaridgeTown_House_Text_NpcStub2Taught:
	.string "MIMIC works best when you're the\n"
	.string "second to move.\p"
	.string "Watch the foe, then borrow its best\n"
	.string "trick.$"
