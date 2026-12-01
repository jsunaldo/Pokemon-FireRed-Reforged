GraniteCave_B1F_MapScripts::
	.byte 0

GraniteCave_B1F_EventScript_Item0::
	finditem ITEM_POKE_BALL
	end

DewfordTown_EventScript_Daniel::
	trainerbattle_single TRAINER_HR_DANIEL, GraniteCaveB1F_Text_DanielIntro, GraniteCaveB1F_Text_DanielDefeated
	msgbox GraniteCaveB1F_Text_DanielPostBattle, MSGBOX_AUTOCLOSE
	end

GraniteCaveB1F_Text_DanielIntro:
	.string "The rugged path ahead tests both\n"
	.string "your strength and endurance!\p"
	.string "Are you ready to face the mountain?$"

GraniteCaveB1F_Text_DanielDefeated:
	.string "Whoo...\n"
	.string "You’re as solid as a boulder!$"

GraniteCaveB1F_Text_DanielPostBattle:
	.string "You’ve got the spirit of a true\n"
	.string "adventurer!\p"
	.string "Keep climbing, and you’ll reach the\n"
	.string "peak!$"
