Route26_MapScripts::
	.byte 0

Route26_EventScript_Richard::
	trainerbattle_single TRAINER_JR_RICHARD, Route26_Text_PsychicRichardSeen, Route26_Text_PsychicRichardBeaten
	msgbox Route26_Text_PsychicRichardAfter, MSGBOX_AUTOCLOSE
	end

Route26_EventScript_Gaven::
	trainerbattle_single TRAINER_JR_GAVEN, Route26_Text_CooltrainermGavenSeen, Route26_Text_CooltrainermGavenBeaten
	msgbox Route26_Text_CooltrainermGavenAfter, MSGBOX_AUTOCLOSE
	end

Route26_Text_PsychicRichardSeen:
	.string "Wow, look at all those BADGES!\n"
	.string "I'm impressed.\p"
	.string "But you're not satisfied by just\n"
	.string "collecting them, right?$"

Route26_Text_PsychicRichardBeaten:
	.string "Good battle!$"

Route26_Text_PsychicRichardAfter:
	.string "People and POKéMON grow from their\n"
	.string "experiences.\p"
	.string "Don't get lazy and complacent.$"

Route26_Text_CooltrainermGavenSeen:
	.string "By experiencing tough battles, you\n"
	.string "gain power.$"

Route26_Text_CooltrainermGavenBeaten:
	.string "Gaah! Life is even tougher!$"

Route26_Text_CooltrainermGavenAfter:
	.string "To get to POKéMON LEAGUE, you have\n"
	.string "to get through VICTORY ROAD.\p"
	.string "But VICTORY ROAD is tough.\p"
	.string "Practically nobody goes there!\p"
	.string "Then again, you look like you've\n"
	.string "already been through it.$"
