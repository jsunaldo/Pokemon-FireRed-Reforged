LilycoveCity_DepartmentStoreRooftop_MapScripts::
	.byte 0

LilycoveCity_DepartmentStoreRooftop_EventScript_Man::
	msgbox LilycoveCity_DepartmentStoreRooftop_Text_Man, MSGBOX_NPC
	end

LilycoveCity_DepartmentStoreRooftop_EventScript_ThirstyMan::
	msgbox LilycoveCity_DepartmentStoreRooftop_Text_BoneDryThirsty, MSGBOX_NPC
	end

LilycoveCity_DepartmentStoreRooftop_EventScript_SignStub0::
	msgbox LilycoveCity_DepartmentStoreRooftop_Text_SignStub0, MSGBOX_SIGN
	end

LilycoveCity_DepartmentStoreRooftop_EventScript_SignStub1::
	msgbox LilycoveCity_DepartmentStoreRooftop_Text_SignStub1, MSGBOX_SIGN
	end

LilycoveCity_DepartmentStoreRooftop_Text_BoneDryThirsty:
	.string "Ohh… I'm bone-dry thirsty!$"

LilycoveCity_DepartmentStoreRooftop_Text_Man:
	.string "Yes! I've been waiting a long time\n"
	.string "for this clear-out sale.\p"
	.string "They have items that you can only\n"
	.string "get here. I'm going to load up,\l"
	.string "that I am!$"

LilycoveCity_DepartmentStoreRooftop_Text_NpcStub3:
	.string "The rooftop is my favorite spot.\p"
	.string "You can see the whole harbor from\n"
	.string "here.\p"
	.string "The breeze helps me think.$"

LilycoveCity_DepartmentStoreRooftop_Text_SignStub0:
	.string "It's a VENDING MACHINE.\p"
	.string "Every slot is sold out.$"

LilycoveCity_DepartmentStoreRooftop_Text_SignStub1:
	.string "It's a VENDING MACHINE.\p"
	.string "An OUT OF ORDER sign is taped on.$"

LilycoveCity_DepartmentStoreRooftop_EventScript_SubstituteTutor::
	lock
	faceplayer
	goto_if_set FLAG_SYS_GAME_CLEAR, LilycoveCity_DepartmentStoreRooftop_EventScript_SubstituteUnlimited
	goto_if_set FLAG_HR2_TUTOR_SUBSTITUTE, LilycoveCity_DepartmentStoreRooftop_EventScript_SubstituteTaught
	msgbox MoveTutor_Text_SubstituteTeach, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, LilycoveCity_DepartmentStoreRooftop_EventScript_SubstituteDeclined
	call EventScript_CanOnlyBeLearnedOnce
	goto_if_eq VAR_RESULT, NO, LilycoveCity_DepartmentStoreRooftop_EventScript_SubstituteDeclined
	goto LilycoveCity_DepartmentStoreRooftop_EventScript_SubstituteChoose
	end

LilycoveCity_DepartmentStoreRooftop_EventScript_SubstituteUnlimited::
	msgbox MoveTutor_Text_SubstituteTeach, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, LilycoveCity_DepartmentStoreRooftop_EventScript_SubstituteDeclined
	goto LilycoveCity_DepartmentStoreRooftop_EventScript_SubstituteChoose
	end

LilycoveCity_DepartmentStoreRooftop_EventScript_SubstituteChoose::
	msgbox MoveTutor_Text_SubstituteWhichMon, MSGBOX_DEFAULT
	setvar VAR_0x8005, MOVETUTOR_SUBSTITUTE
	call EventScript_ChooseMoveTutorMon
	goto_if_eq VAR_RESULT, FALSE, LilycoveCity_DepartmentStoreRooftop_EventScript_SubstituteDeclined
	setflag FLAG_HR2_TUTOR_SUBSTITUTE
	goto LilycoveCity_DepartmentStoreRooftop_EventScript_SubstituteTaught
	end

LilycoveCity_DepartmentStoreRooftop_EventScript_SubstituteDeclined::
	msgbox MoveTutor_Text_SubstituteDeclined, MSGBOX_DEFAULT
	release
	end

LilycoveCity_DepartmentStoreRooftop_EventScript_SubstituteTaught::
	msgbox MoveTutor_Text_SubstituteTaught, MSGBOX_DEFAULT
	release
	end

MoveTutor_Text_SubstituteTeach:
	.string "When I see the wide world from up\n"
	.string "here on the roof…\p"
	.string "I think about how nice it would be\n"
	.string "if there were more than just one me\l"
	.string "so I could enjoy all sorts of lives.\p"
	.string "Of course it's not possible.\n"
	.string "Giggle…\p"
	.string "I know! Would you be interested in\n"
	.string "having a POKéMON learn SUBSTITUTE?$"

MoveTutor_Text_SubstituteDeclined:
	.string "Oh, no?\p"
	.string "A POKéMON can make a copy of\n"
	.string "itself using it, you know.$"

MoveTutor_Text_SubstituteWhichMon:
	.string "Giggle…\n"
	.string "Which POKéMON do you want me to\l"
	.string "teach SUBSTITUTE?$"

MoveTutor_Text_SubstituteTaught:
	.string "We human beings should enjoy our\n"
	.string "own lives to the utmost!\p"
	.string "I hope you'll get that way, too!$"
