PetalburgWoods_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Hoenn_OnTransition_HideTrainerStubs
	.byte 0

PetalburgWoods_EventScript_Item4::
	finditem ITEM_GREAT_BALL
	end

PetalburgWoods_EventScript_Item5::
	finditem ITEM_X_ATTACK
	end

PetalburgWoods_EventScript_Item6::
	finditem ITEM_ETHER
	end

PetalburgWoods_EventScript_Boy1::
	msgbox PetalburgWoods_Text_StayOutOfTallGrass, MSGBOX_NPC
	end

PetalburgWoods_EventScript_Boy2::
	msgbox PetalburgWoods_Text_HiddenItemsExplanation, MSGBOX_NPC
	end

PetalburgWoods_EventScript_Item11::
	finditem ITEM_PARALYZE_HEAL
	end

PetalburgWoods_EventScript_Girl::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

PetalburgWoods_EventScript_Sign1::
	msgbox PetalburgWoods_Text_TrainerTipsExperience, MSGBOX_SIGN
	end

PetalburgWoods_EventScript_Sign2::
	msgbox PetalburgWoods_Text_TrainerTipsPP, MSGBOX_SIGN
	end

PetalburgWoods_Text_StayOutOfTallGrass:
	.string "Yo, there!\n"
	.string "Your POKéMON doing okay?\p"
	.string "If your POKéMON are weak and you want\n"
	.string "to avoid battles, you should stay out\l"
	.string "of tall grass.$"

PetalburgWoods_Text_HiddenItemsExplanation:
	.string "Sometimes, there are things on the\n"
	.string "ground even if you can't see them.\p"
	.string "That's why I always check where I'm\n"
	.string "walking.$"

PetalburgWoods_Text_TrainerTipsExperience:
	.string "TRAINER TIPS\p"
	.string "Any POKéMON that appears even once\n"
	.string "in a battle is awarded EXP Points and EVs.\p"
	.string "If a POKéMON is too high level to earn\n"
	.string "EXP Points, it can't earn EVs either.$"

PetalburgWoods_Text_TrainerTipsPP:
	.string "TRAINER TIPS\p"
	.string "In battle, you can quickly check your\n"
	.string "moves' power and effects with the\l"
	.string "START Button.$"
