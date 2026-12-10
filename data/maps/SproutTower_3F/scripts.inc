SproutTower_3F_MapScripts::
	.byte 0

SproutTower_3F_EventScript_Painting::
	msgbox SproutTower_Text_3F_Painting, MSGBOX_AUTOCLOSE
	end

SproutTower_3F_EventScript_SageLi::
	trainerbattle_single TRAINER_JR_SAGE_LI, SproutTower_Text_SageLi_Seen, SproutTower_Text_SageLi_Beaten
	msgbox SproutTower_Text_SageLi_AfterBattle, MSGBOX_AUTOCLOSE
	end

SproutTower_Text_SageLi_Seen:
	.string "So good of you to come here!\p"
	.string "SPROUT TOWER is a place of\n"
	.string "training.\p"
	.string "People and POKéMON test their\n"
	.string "bonds to build a bright future\l"
	.string "together.\p"
	.string "I am the final test.\p"
	.string "Allow me to check the ties\n"
	.string "between your POKéMON and you!$"

SproutTower_Text_SageLi_Beaten:
	.string "Ah, excellent!$"

SproutTower_Text_SageLi_AfterBattle:
	.string "You and your POKéMON have\n"
	.string "strong ties. I have nothing\l"
	.string "more to test.\p"
	.string "I hope you learn and grow from\n"
	.string "your journey.$"

SproutTower_Text_3F_Painting:
	.string "It's a powerful painting of a\n"
	.string "BELLSPROUT.$"

SproutTower_3F_EventScript_SageNeal::
	trainerbattle_single TRAINER_JR_NEAL, SproutTower_Text_SageNeal_Seen, SproutTower_Text_SageNeal_Beaten
	msgbox SproutTower_Text_SageNeal_AfterBattle, MSGBOX_AUTOCLOSE
	end

SproutTower_3F_EventScript_SageJin::
	trainerbattle_single TRAINER_JR_JIN, SproutTower_Text_SageJin_Seen, SproutTower_Text_SageJin_Beaten
	msgbox SproutTower_Text_SageJin_AfterBattle, MSGBOX_AUTOCLOSE
	end

SproutTower_3F_EventScript_SageTroy::
	trainerbattle_single TRAINER_JR_TROY, SproutTower_Text_SageTroy_Seen, SproutTower_Text_SageTroy_Beaten
	msgbox SproutTower_Text_SageTroy_AfterBattle, MSGBOX_AUTOCLOSE
	end

SproutTower_Text_SageNeal_Seen:
	.string "The ELDER's light shines even\n"
	.string "in pitch-black darkness.$"

SproutTower_Text_SageNeal_Beaten:
	.string "It is my head that is bright!$"

SproutTower_Text_SageNeal_AfterBattle:
	.string "Let there be light on your\n"
	.string "journey.$"

SproutTower_Text_SageJin_Seen:
	.string "I train to find enlightenment\n"
	.string "in POKéMON!$"

SproutTower_Text_SageJin_Beaten:
	.string "My training is incomplete...$"

SproutTower_Text_SageJin_AfterBattle:
	.string "As POKéMON grow stronger,\n"
	.string "so does the trainer.\p"
	.string "No, wait. As the trainer\n"
	.string "grows stronger, so do the\l"
	.string "POKéMON.$"

SproutTower_Text_SageTroy_Seen:
	.string "Let me see how much you trust\n"
	.string "your POKéMON.$"

SproutTower_Text_SageTroy_Beaten:
	.string "Yes, your trust is real!$"

SproutTower_Text_SageTroy_AfterBattle:
	.string "It is not far to the ELDER.$"
