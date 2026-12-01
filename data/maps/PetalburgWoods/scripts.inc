PetalburgWoods_MapScripts::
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
	lock
	faceplayer
	goto_if_set FLAG_HNPC_PETALBURGWOODS_GIRL, PetalburgWoods_EventScript_Girl_Done
	msgbox PetalburgWoods_Text_GirlIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_MIRACLE_SEED, 1
	goto_if_eq VAR_RESULT, FALSE, PetalburgWoods_EventScript_Girl_NoRoom
	giveitem ITEM_MIRACLE_SEED, 1
	setflag FLAG_HNPC_PETALBURGWOODS_GIRL
	release
	end

PetalburgWoods_EventScript_Girl_Done::
	msgbox PetalburgWoods_Text_GirlDone, MSGBOX_DEFAULT
	release
	end

PetalburgWoods_EventScript_Girl_NoRoom::
	msgbox PetalburgWoods_Text_GirlNoRoom, MSGBOX_DEFAULT
	release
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
	.string "If your POKéMON are weak and you\n"
	.string "want to avoid battles, you should\l"
	.string "stay out of tall grass.$"

PetalburgWoods_Text_HiddenItemsExplanation:
	.string "Sometimes, there are things on the\n"
	.string "ground even if you can't see them.\p"
	.string "That's why I always check where\n"
	.string "I'm walking.$"

PetalburgWoods_Text_TrainerTipsExperience:
	.string "TRAINER TIPS\p"
	.string "Any POKéMON that appears even once\n"
	.string "in a battle is awarded EXP Points\l"
	.string "and EVs.\p"
	.string "If a POKéMON is too high level to\n"
	.string "earn EXP Points, it can't earn EVs\l"
	.string "either.$"

PetalburgWoods_Text_TrainerTipsPP:
	.string "TRAINER TIPS\p"
	.string "In battle, you can quickly check\n"
	.string "your moves' power and effects with\l"
	.string "the START Button.$"

PetalburgWoods_EventScript_Lyle::
	trainerbattle_single TRAINER_HR_LYLE, PetalburgWoods_Text_GoBugPokemonTeam, PetalburgWoods_Text_ICouldntWin
	msgbox PetalburgWoods_Text_ImOutOfPokeBalls, MSGBOX_AUTOCLOSE
	end

PetalburgWoods_EventScript_James::
	trainerbattle_single TRAINER_HR_JAMES_1, PetalburgWoods_Text_InstantlyPopularWithBugPokemon, PetalburgWoods_Text_CantBePopularIfILose
	msgbox PetalburgWoods_Text_PeopleRespectYou, MSGBOX_AUTOCLOSE
	end

PetalburgWoods_Text_GoBugPokemonTeam:
	.string "I caught a whole bunch of POKéMON!\p"
	.string "Go, go, go!\n"
	.string "My BUG POKéMON team!$"

PetalburgWoods_Text_ICouldntWin:
	.string "I have all these POKéMON,\n"
	.string "but I couldn't win...$"

PetalburgWoods_Text_ImOutOfPokeBalls:
	.string "I caught a bunch of POKéMON.\n"
	.string "Now I'm out of POKé BALLS.$"

PetalburgWoods_Text_InstantlyPopularWithBugPokemon:
	.string "If you take BUG POKéMON to school,\n"
	.string "you get to be instantly popular!$"

PetalburgWoods_Text_CantBePopularIfILose:
	.string "I can't be popular if I lose.$"

PetalburgWoods_Text_PeopleRespectYou:
	.string "If you have a big BUG POKéMON,\n"
	.string "people respect you for it.$"

PetalburgWoods_Text_GirlIntro:
	.string "Oh, you have the look of a seasoned\n"
	.string "TRAINER! Here, a MIRACLE SEED. It\l"
	.string "boosts GRASS moves.$"

PetalburgWoods_Text_GirlDone:
	.string "Is the MIRACLE SEED working out?\n"
	.string "GRASS POKéMON love it.$"

PetalburgWoods_Text_GirlNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"
