Route37_MapScripts::
	.byte 0

Route37_EventScript_TwinAnn::
	trainerbattle_double TRAINER_JR_ANN_AND_ANNE, Route37_Text_TwinsAnnAndAnne1_Seen, Route37_Text_TwinsAnnAndAnne1_Beaten, JohtoCore_Text_NotEnoughMons
	msgbox Route37_Text_TwinsAnnAndAnne1_After, MSGBOX_AUTOCLOSE
	end

Route37_EventScript_TwinAnne::
	trainerbattle_double TRAINER_JR_ANN_AND_ANNE, Route37_Text_TwinsAnnAndAnne2_Seen, Route37_Text_TwinsAnnAndAnne2_Beaten, JohtoCore_Text_NotEnoughMons
	msgbox Route37_Text_TwinsAnnAndAnne2_After, MSGBOX_AUTOCLOSE
	end

Route37_EventScript_Greg::
	trainerbattle_single TRAINER_JR_GREG, Route37_Text_PsychicGreg_Seen, Route37_Text_PsychicGreg_Beaten
	msgbox Route37_Text_PsychicGreg_After, MSGBOX_AUTOCLOSE
	end

Route37_Text_TwinsAnnAndAnne1_Seen:
	.string "ANN: ANNE and I are in this\n"
	.string "together!$"

Route37_Text_TwinsAnnAndAnne1_Beaten:
	.string "ANN & ANNE: Nnn... A little too\n"
	.string "strong.$"

Route37_Text_TwinsAnnAndAnne1_After:
	.string "ANN: I can tell what my sister and\n"
	.string "my POKéMON are thinking.$"

Route37_Text_TwinsAnnAndAnne2_Seen:
	.string "ANNE: ANN and I are in this\n"
	.string "together!$"

Route37_Text_TwinsAnnAndAnne2_Beaten:
	.string "ANN & ANNE: Nnn... A little too\n"
	.string "strong.$"

Route37_Text_TwinsAnnAndAnne2_After:
	.string "ANNE: We share the same feelings as\n"
	.string "our POKéMON.$"

Route37_Text_PsychicGreg_Seen:
	.string "POKéMON can't do a thing if they are\n"
	.string "asleep.\p"
	.string "I'll show you how scary that is!$"

Route37_Text_PsychicGreg_Beaten:
	.string "I lost. That's pretty sad...$"

Route37_Text_PsychicGreg_After:
	.string "Putting POKéMON to sleep or paralyz-\n"
	.string "ing them are good battle techniques.$"

Route37_EventScript_Sign::
	lock
	msgbox Route37_Text_Sign, MSGBOX_SIGN
	closemessage
	release
	end

Route37_Text_Sign:
	.string "ROUTE 37$"

Route37_EventScript_SignNorth::
	msgbox Route37_Text_SignNorth, MSGBOX_SIGN
	end

Route37_Text_SignNorth:
	.string "ROUTE 37\n"
	.string "ECRUTEAK CITY AHEAD$"
