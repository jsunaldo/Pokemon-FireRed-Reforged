Route109_MapScripts::
	.byte 0

Route109_EventScript_SeashoreHouseGirl::
	msgbox Route109_Text_ChillAtMyPapasSpot, MSGBOX_NPC
	end

Route109_EventScript_Item9::
	finditem ITEM_PP_UP
	end

Route109_EventScript_SandCastleBoy::
	msgbox Route109_Text_SandCastleBoy, MSGBOX_NPC
	end

Route109_EventScript_SoftSandGirl::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_ROUTE109_SOFTSANDGIRL, Route109_EventScript_SoftSandGirl_Done
	msgbox Route109_Text_SoftSandGirlIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_SOFT_SAND, 1
	goto_if_eq VAR_RESULT, FALSE, Route109_EventScript_SoftSandGirl_NoRoom
	giveitem ITEM_SOFT_SAND, 1
	setflag FLAG_HNPC_ROUTE109_SOFTSANDGIRL
	release
	end

Route109_EventScript_SoftSandGirl_Done::
	msgbox Route109_Text_SoftSandGirlDone, MSGBOX_DEFAULT
	release
	end

Route109_EventScript_SoftSandGirl_NoRoom::
	msgbox Route109_Text_SoftSandGirlNoRoom, MSGBOX_DEFAULT
	release
	end

Route109_EventScript_Woman::
	msgbox Route109_Text_LittleKidsDartAround, MSGBOX_NPC
	end

Route109_EventScript_OldMan::
	msgbox Route109_Text_ZigzagoonPicksUpLitter, MSGBOX_NPC
	end

Route109_EventScript_Item22::
	finditem ITEM_POTION
	end

Route109_EventScript_SeashoreHouseSign::
	msgbox Route109_Text_SeashoreHouseSign, MSGBOX_SIGN
	end

Route109_EventScript_TrainerTipsSign::
	msgbox Route109_Text_TrainerTipsSign, MSGBOX_SIGN
	end

Route109_Text_ChillAtMyPapasSpot:
	.string "Yo, TRAINERS!\n"
	.string "Whether you're hot to trot,\l"
	.string "or cool cat not,\l"
	.string "chill at my papa's spot!$"

Route109_Text_LittleKidsDartAround:
	.string "Little kids can dart around so\n"
	.string "quickly…\p"
	.string "You don't dare take your eyes off\n"
	.string "them for an instant. It's very\l"
	.string "taxing.\p"
	.string "Mine are with my POKéMON, so they\n"
	.string "should be okay, but…$"

Route109_Text_ZigzagoonPicksUpLitter:
	.string "The water around these parts is\n"
	.string "clean.\p"
	.string "But, I get my ZIGZAGOON to pick up\n"
	.string "litter from the shoreline at times.\p"
	.string "Dirty water becomes rain and joins\n"
	.string "our rivers, which we drink from…\p"
	.string "If we pollute the sea, it all comes\n"
	.string "back to haunt us eventually.$"

Route109_Text_SeashoreHouseSign:
	.string "SEASHORE HOUSE\p"
	.string "“May hot battles rage on hot sands!\n"
	.string "The place for hot TRAINERS!”$"

Route109_Text_TrainerTipsSign:
	.string "TRAINER TIPS\p"
	.string "POKéMON at the same level can have\n"
	.string "very different stats.\p"
	.string "You can see the IVs and EVs that\n"
	.string "cause this difference by pressing A\l"
	.string "from the SUMMARY screen.$"

Route109_EventScript_David::
	trainerbattle_single TRAINER_HR_DAVID, Route109_Text_DavidIntro, Route109_Text_DavidDefeated
	msgbox Route109_Text_DavidPostBattle, MSGBOX_AUTOCLOSE
	end

Route109_EventScript_Alice::
	trainerbattle_single TRAINER_HR_ALICE, Route109_Text_AliceIntro, Route109_Text_AliceDefeated
	msgbox Route109_Text_AlicePostBattle, MSGBOX_AUTOCLOSE
	end

Route109_EventScript_Huey::
	trainerbattle_single TRAINER_HR_HUEY, Route109_Text_HueyIntro, Route109_Text_HueyDefeated
	msgbox Route109_Text_HueyPostBattle, MSGBOX_AUTOCLOSE
	end

Route109_EventScript_Edmond::
	trainerbattle_single TRAINER_HR_EDMOND, Route109_Text_EdmondIntro, Route109_Text_EdmondDefeated
	msgbox Route109_Text_EdmondPostBattle, MSGBOX_AUTOCLOSE
	end

Route109_EventScript_Ricky::
	trainerbattle_single TRAINER_HR_RICKY_1, Route109_Text_RickyIntro, Route109_Text_RickyDefeated
	msgbox Route109_Text_RickyPostBattle, MSGBOX_AUTOCLOSE
	end

Route109_EventScript_Lola::
	trainerbattle_single TRAINER_HR_LOLA_1, Route109_Text_LolaIntro, Route109_Text_LolaDefeated
	msgbox Route109_Text_LolaPostBattle, MSGBOX_AUTOCLOSE
	end

Route109_EventScript_Gwen::
	trainerbattle_single TRAINER_HR_GWEN, Route109_Text_GwenIntro, Route109_Text_GwenDefeated
	msgbox Route109_Text_GwenPostBattle, MSGBOX_AUTOCLOSE
	end

Route109_EventScript_Austina::
	trainerbattle_single TRAINER_HR_AUSTINA, Route109_Text_AustinaIntro, Route109_Text_AustinaDefeated
	msgbox Route109_Text_AustinaPostBattle, MSGBOX_AUTOCLOSE
	end

Route109_EventScript_Carter::
	trainerbattle_single TRAINER_HR_CARTER, Route109_Text_CarterIntro, Route109_Text_CarterDefeated
	msgbox Route109_Text_CarterPostBattle, MSGBOX_AUTOCLOSE
	end

Route109_EventScript_Mel::
	trainerbattle_double TRAINER_HR_MEL_AND_PAUL, Route109_Text_MelIntro, Route109_Text_MelDefeated, Route109_Text_MelNotEnoughPokemon
	msgbox Route109_Text_MelPostBattle, MSGBOX_AUTOCLOSE
	end

Route109_EventScript_Paul::
	trainerbattle_double TRAINER_HR_MEL_AND_PAUL, Route109_Text_PaulIntro, Route109_Text_PaulDefeated, Route109_Text_PaulNotEnoughPokemon
	msgbox Route109_Text_PaulPostBattle, MSGBOX_AUTOCLOSE
	end

Route109_EventScript_Hailey::
	trainerbattle_single TRAINER_HR_HAILEY, Route109_Text_HaileyIntro, Route109_Text_HaileyDefeated
	msgbox Route109_Text_HaileyPostBattle, MSGBOX_AUTOCLOSE
	end

Route109_EventScript_Chandler::
	trainerbattle_single TRAINER_HR_CHANDLER, Route109_Text_ChandlerIntro, Route109_Text_ChandlerDefeated
	msgbox Route109_Text_ChandlerPostBattle, MSGBOX_AUTOCLOSE
	end

Route109_EventScript_Elijah::
	trainerbattle_single TRAINER_HR_ELIJAH, Route109_Text_ElijahIntro, Route109_Text_ElijahDefeated
	msgbox Route109_Text_ElijahPostBattle, MSGBOX_AUTOCLOSE
	end

Route109_Text_DavidIntro:
	.string "Hiyah! Look at my chiseled abs!\n"
	.string "This is what you call “cut”!$"

Route109_Text_DavidDefeated:
	.string "Aiyah!\n"
	.string "Flubbed out!$"

Route109_Text_DavidPostBattle:
	.string "Hiyah!\p"
	.string "My sculpted abs have nothing to do\n"
	.string "with POKéMON battles!$"

Route109_Text_AliceIntro:
	.string "Are you properly protected against\n"
	.string "the sun?$"

Route109_Text_AliceDefeated:
	.string "Ouch, ouch, ouch!$"

Route109_Text_AlicePostBattle:
	.string "Cheeks are the most prone to\n"
	.string "burning!$"

Route109_Text_HueyIntro:
	.string "I've laid anchor in ports around\n"
	.string "the world, but SLATEPORT's the\l"
	.string "best.$"

Route109_Text_HueyDefeated:
	.string "You're the best!$"

Route109_Text_HueyPostBattle:
	.string "In the best port was the best\n"
	.string "TRAINER...$"

Route109_Text_EdmondIntro:
	.string "Urrrrppp...\n"
	.string "Battle? With me?$"

Route109_Text_EdmondDefeated:
	.string "Urp... Ooooooohhhhhh...\n"
	.string "Urrrrpppp...$"

Route109_Text_EdmondPostBattle:
	.string "I'm usually stronger than this!\n"
	.string "I'm just seasick as a dog!\p"
	.string "I'm a SAILOR, but...$"

Route109_Text_RickyIntro:
	.string "I'm thirsty... I could go for a\n"
	.string "SODA POP at the SEASHORE HOUSE...$"

Route109_Text_RickyDefeated:
	.string "Groan...$"

Route109_Text_RickyPostBattle:
	.string "I'm getting famished... My inner tube\n"
	.string "looks like a giant doughnut...$"

Route109_Text_LolaIntro:
	.string "Doesn't a beach umbrella look like\n"
	.string "a giant flower?$"

Route109_Text_LolaDefeated:
	.string "Mommy!$"

Route109_Text_LolaPostBattle:
	.string "If you look at the beach from the\n"
	.string "sky, it looks like a big flower\l"
	.string "garden!$"

Route109_Text_GwenIntro:
	.string "Hi, big TRAINER.\n"
	.string "Will you battle with me?$"

Route109_Text_GwenDefeated:
	.string "Oh, you're strong.$"

Route109_Text_GwenPostBattle:
	.string "How did you get to be so strong?$"

Route109_Text_AustinaIntro:
	.string "I can't swim without my inner tube,\n"
	.string "but I won't lose at POKéMON!$"

Route109_Text_AustinaDefeated:
	.string "Did I lose because I have an inner\n"
	.string "tube?$"

Route109_Text_AustinaPostBattle:
	.string "My inner tube is a fashion item.\n"
	.string "I can't be seen without it.$"

Route109_Text_CarterIntro:
	.string "Wahahah! This dude's going to catch\n"
	.string "himself a big one!$"

Route109_Text_CarterDefeated:
	.string "This dude just lost one...$"

Route109_Text_CarterPostBattle:
	.string "This dude thinks you're a big one.\n"
	.string "No, you're a big-one-to-be!$"

Route109_Text_MelIntro:
	.string "MEL: We're, like, totally in love.\n"
	.string "Our romance is heating up all of\l"
	.string "HOENN!$"

Route109_Text_MelDefeated:
	.string "MEL: We lost, and it's my fault!\n"
	.string "PAUL will hate me!$"

Route109_Text_MelPostBattle:
	.string "MEL: Um, PAUL, are you angry with\n"
	.string "me? Please don't be angry.$"

Route109_Text_MelNotEnoughPokemon:
	.string "MEL: We're, like, deeply and truly\n"
	.string "in love. That's why we make our\l"
	.string "POKéMON battle together.$"

Route109_Text_PaulIntro:
	.string "PAUL: Well, this is a mood-breaker.\p"
	.string "I wish you wouldn't disturb our\n"
	.string "precious time together.$"

Route109_Text_PaulDefeated:
	.string "PAUL: Well, I give up.$"

Route109_Text_PaulPostBattle:
	.string "PAUL: Well, don't tell anyone that\n"
	.string "we're here. This is just our\l"
	.string "private world of two!$"

Route109_Text_PaulNotEnoughPokemon:
	.string "PAUL: We're totally, deeply in\n"
	.string "love. That's why we make our\l"
	.string "POKéMON battle together.$"

Route109_Text_HaileyIntro:
	.string "I can't swim, so I'm pretending\n"
	.string "to swim.$"

Route109_Text_HaileyDefeated:
	.string "I thought so!\n"
	.string "I didn't think we could win.$"

Route109_Text_HaileyPostBattle:
	.string "When I learn how to swim, I think\n"
	.string "my POKéMON will become tougher.$"

Route109_Text_ChandlerIntro:
	.string "Tadaah! See?\n"
	.string "My inner tube's round!$"

Route109_Text_ChandlerDefeated:
	.string "Oh, oh!\n"
	.string "Too bad!$"

Route109_Text_ChandlerPostBattle:
	.string "After I showed you my round inner\n"
	.string "tube, too...$"

Route109_Text_ElijahIntro:
	.string "For a guy as macho as me, this kind\n"
	.string "of POKéMON is the perfect match!$"

Route109_Text_ElijahDefeated:
	.string "I'm cool even in defeat, hey?$"

Route109_Text_ElijahPostBattle:
	.string "For a guy as macho as me, a port\n"
	.string "is the perfect setting!\p"
	.string "I guess I'll head for SLATEPORT.$"

Route109_Text_SandCastleBoy:
	.string "Our sand castle's taking a long time\n"
	.string "to make.$"

Route109_Text_SoftSandGirlIntro:
	.string "You can have this! It's SOFT SAND.\n"
	.string "It powers up GROUND-type moves.$"

Route109_Text_SoftSandGirlDone:
	.string "We're going to make a huge castle!\n"
	.string "It'll take forever, though.$"

Route109_Text_SoftSandGirlNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"
