Route109_SeashoreHouse_MapScripts::
	.byte 0

Route109_SeashoreHouse_EventScript_Owner::
	msgbox Route109_SeashoreHouse_Text_Owner, MSGBOX_NPC
	end

Route109_SeashoreHouse_EventScript_Dwayne::
	trainerbattle_single TRAINER_HR_DWAYNE, Route109_SeashoreHouse_Text_DwayneIntro, Route109_SeashoreHouse_Text_DwayneDefeated
	msgbox Route109_SeashoreHouse_Text_DwaynePostBattle, MSGBOX_AUTOCLOSE
	end

Route109_SeashoreHouse_EventScript_Simon::
	trainerbattle_single TRAINER_HR_SIMON, Route109_SeashoreHouse_Text_SimonIntro, Route109_SeashoreHouse_Text_SimonDefeated
	msgbox Route109_SeashoreHouse_Text_SimonPostBattle, MSGBOX_AUTOCLOSE
	end

Route109_SeashoreHouse_EventScript_Johanna::
	trainerbattle_single TRAINER_HR_JOHANNA, Route109_SeashoreHouse_Text_JohannaIntro, Route109_SeashoreHouse_Text_JohannaDefeated
	msgbox Route109_SeashoreHouse_Text_JohannaPostBattle, MSGBOX_AUTOCLOSE
	end

Route109_SeashoreHouse_Text_DwayneIntro:
	.string "If you're looking for a battle in\n"
	.string "the SEASHORE HOUSE, you'll find no\l"
	.string "hotter TRAINER than me, matey!$"

Route109_SeashoreHouse_Text_DwayneDefeated:
	.string "That was a hot battle!\n"
	.string "I can accept that loss, matey!$"

Route109_SeashoreHouse_Text_DwaynePostBattle:
	.string "Whenever I'm in SLATEPORT, I enjoy\n"
	.string "hot battles and ice-cold SODA POP!$"

Route109_SeashoreHouse_Text_SimonIntro:
	.string "I'm going to show you how great\n"
	.string "my POKéMON are, but don't cry!$"

Route109_SeashoreHouse_Text_SimonDefeated:
	.string "...I lost, but I won't cry...$"

Route109_SeashoreHouse_Text_SimonPostBattle:
	.string "If one of my POKéMON knew the move\n"
	.string "for carrying me across water on its\l"
	.string "back, I could get rid of this inner\l"
	.string "tube.$"

Route109_SeashoreHouse_Text_JohannaIntro:
	.string "Boring battles aren't worth the\n"
	.string "effort.\p"
	.string "Fiery hot battles are what toughen\n"
	.string "up TRAINERS and POKéMON!$"

Route109_SeashoreHouse_Text_JohannaDefeated:
	.string "That's hot!$"

Route109_SeashoreHouse_Text_JohannaPostBattle:
	.string "Whew, I'm all thirsty.\n"
	.string "Maybe I'll have a SODA POP.$"

Route109_SeashoreHouse_Text_Owner:
	.string "I'm the owner of the SEASHORE\n"
	.string "HOUSE.\p"
	.string "But you can call me MR. SEA!\p"
	.string "What I love above all is hot\n"
	.string "POKéMON battles.\p"
	.string "You carry the fire of a true\n"
	.string "CHAMPION!$"
