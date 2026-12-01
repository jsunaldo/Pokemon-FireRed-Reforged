GraniteCave_B2F_MapScripts::
	.byte 0

GraniteCave_B2F_EventScript_Item0::
	finditem ITEM_REPEL
	end

GraniteCave_B2F_EventScript_Item1::
	finditem ITEM_RARE_CANDY
	end

DewfordTown_EventScript_Tobin::
	trainerbattle_single TRAINER_HR_TOBIN, GraniteCaveB2F_Text_TobinIntro, GraniteCaveB2F_Text_TobinDefeated
	msgbox GraniteCaveB2F_Text_TobinPostBattle, MSGBOX_AUTOCLOSE
	end

GraniteCaveB2F_Text_TobinIntro:
	.string "GRANITE CAVE’s secrets are for those\n"
	.string "who dare to dig deep!\p"
	.string "Let’s see how far you can go!$"

GraniteCaveB2F_Text_TobinDefeated:
	.string "Whoa... The earth shook beneath me!\n"
	.string "You're unstoppable!$"

GraniteCaveB2F_Text_TobinPostBattle:
	.string "Not bad, kid! You’ve got the\n"
	.string "makings of a true spelunker!$"
