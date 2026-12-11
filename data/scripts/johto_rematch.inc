@ v3 Johto gym leader rematches (branch v3-jrematch). After FLAG_E4_ROUND2_CLEARED (Lance beaten in Elite Four round 2) each Johto
@ leader offers a plain rematch question; YES fights the leader's ORIGINAL team (own trainer id TRAINER_JOHTO_LEADER_*_REMATCH, same party as the
@ first fight, ace at the level cap). No team choice. Winning sets FLAG_TIER_JOHTO_n_G123 (both trainer-card pips; Johto has one rematch tier).
@ The fight repeats: the defeated flag is cleared before each battle. Each gym script jumps here only after the first fight/badge/TM is done.
JohtoRematch_EventScript_Falkner::
	msgbox JohtoRematch_Text_FalknerAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, JohtoRematch_EventScript_FalknerNo
	cleartrainerflag TRAINER_JOHTO_LEADER_FALKNER_REMATCH
	trainerbattle_no_intro TRAINER_JOHTO_LEADER_FALKNER_REMATCH, JohtoRematch_Text_FalknerDefeat
	setflag FLAG_TIER_JOHTO_1_G123
	msgbox JohtoRematch_Text_FalknerPost
	release
	end

JohtoRematch_EventScript_FalknerNo::
	msgbox JohtoRematch_Text_FalknerNo
	release
	end

JohtoRematch_Text_FalknerAsk:
	.string "FALKNER: {PLAYER}! My bird\n"
	.string "POKéMON have been training.\p"
	.string "How about a rematch?$"

JohtoRematch_Text_FalknerDefeat:
	.string "…Darn! Your POKéMON are still\n"
	.string "stronger than my birds!$"

JohtoRematch_Text_FalknerPost:
	.string "That was a great battle,\n"
	.string "{PLAYER}.\p"
	.string "I'm going to train harder to\n"
	.string "become the greatest bird master!$"

JohtoRematch_Text_FalknerNo:
	.string "All right. My birds and I will\n"
	.string "keep training. Come back any time!$"

JohtoRematch_EventScript_Bugsy::
	msgbox JohtoRematch_Text_BugsyAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, JohtoRematch_EventScript_BugsyNo
	cleartrainerflag TRAINER_JOHTO_LEADER_BUGSY_REMATCH
	trainerbattle_no_intro TRAINER_JOHTO_LEADER_BUGSY_REMATCH, JohtoRematch_Text_BugsyDefeat
	setflag FLAG_TIER_JOHTO_2_G123
	msgbox JohtoRematch_Text_BugsyPost
	release
	end

JohtoRematch_EventScript_BugsyNo::
	msgbox JohtoRematch_Text_BugsyNo
	release
	end

JohtoRematch_Text_BugsyAsk:
	.string "BUGSY: {PLAYER}! My BUG POKéMON\n"
	.string "research has come a long way.\p"
	.string "How about a rematch?$"

JohtoRematch_Text_BugsyDefeat:
	.string "Whoa, you beat me again!\n"
	.string "I still have more to learn.$"

JohtoRematch_Text_BugsyPost:
	.string "Thanks for the battle, {PLAYER}.\p"
	.string "My research is coming along.\n"
	.string "Come back any time!$"

JohtoRematch_Text_BugsyNo:
	.string "Okay. I'll keep up my research.\n"
	.string "Come back any time!$"

JohtoRematch_EventScript_Whitney::
	msgbox JohtoRematch_Text_WhitneyAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, JohtoRematch_EventScript_WhitneyNo
	cleartrainerflag TRAINER_JOHTO_LEADER_WHITNEY_REMATCH
	trainerbattle_no_intro TRAINER_JOHTO_LEADER_WHITNEY_REMATCH, JohtoRematch_Text_WhitneyDefeat
	setflag FLAG_TIER_JOHTO_3_G123
	msgbox JohtoRematch_Text_WhitneyPost
	release
	end

JohtoRematch_EventScript_WhitneyNo::
	msgbox JohtoRematch_Text_WhitneyNo
	release
	end

JohtoRematch_Text_WhitneyAsk:
	.string "WHITNEY: Hi, {PLAYER}!\p"
	.string "Wanna have a rematch?$"

JohtoRematch_Text_WhitneyDefeat:
	.string "Aww… you beat me again!\n"
	.string "But I'm not going to cry!$"

JohtoRematch_Text_WhitneyPost:
	.string "That was fun, {PLAYER}!\p"
	.string "MILTANK and I will be ready if\n"
	.string "you want another round!$"

JohtoRematch_Text_WhitneyNo:
	.string "Okay… but come back soon,\n"
	.string "alright?$"

JohtoRematch_EventScript_Morty::
	goto_if_unset FLAG_BEASTS_RELEASED, JohtoRematch_EventScript_MortyAsk
	goto_if_set FLAG_BEASTS_FOUGHT_ENTEI, JohtoRematch_EventScript_MortyAsk
	goto BeastStory_MortyEntei   @ the Entei hint still comes first until Entei has been met

JohtoRematch_EventScript_MortyAsk::
	msgbox JohtoRematch_Text_MortyAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, JohtoRematch_EventScript_MortyNo
	cleartrainerflag TRAINER_JOHTO_LEADER_MORTY_REMATCH
	trainerbattle_no_intro TRAINER_JOHTO_LEADER_MORTY_REMATCH, JohtoRematch_Text_MortyDefeat
	setflag FLAG_TIER_JOHTO_4_G123
	msgbox JohtoRematch_Text_MortyPost
	release
	end

JohtoRematch_EventScript_MortyNo::
	msgbox JohtoRematch_Text_MortyNo
	release
	end

JohtoRematch_Text_MortyAsk:
	.string "MORTY: {PLAYER}. I sensed you\n"
	.string "coming.\p"
	.string "Would you care for a rematch?$"

JohtoRematch_Text_MortyDefeat:
	.string "I see… Your power has only\n"
	.string "grown.$"

JohtoRematch_Text_MortyPost:
	.string "A fine battle, {PLAYER}.\p"
	.string "My POKéMON and I will be here\n"
	.string "whenever you wish to challenge\l"
	.string "us again.$"

JohtoRematch_Text_MortyNo:
	.string "Very well. I will be here when\n"
	.string "you are ready.$"

JohtoRematch_EventScript_Chuck::
	msgbox JohtoRematch_Text_ChuckAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, JohtoRematch_EventScript_ChuckNo
	cleartrainerflag TRAINER_JOHTO_LEADER_CHUCK_REMATCH
	trainerbattle_no_intro TRAINER_JOHTO_LEADER_CHUCK_REMATCH, JohtoRematch_Text_ChuckDefeat
	setflag FLAG_TIER_JOHTO_5_G123
	msgbox JohtoRematch_Text_ChuckPost
	release
	end

JohtoRematch_EventScript_ChuckNo::
	msgbox JohtoRematch_Text_ChuckNo
	release
	end

JohtoRematch_Text_ChuckAsk:
	.string "CHUCK: {PLAYER}! My training\n"
	.string "never stops!\p"
	.string "How about a rematch?$"

JohtoRematch_Text_ChuckDefeat:
	.string "Wahahah! You beat me again!$"

JohtoRematch_Text_ChuckPost:
	.string "That was a great fight,\n"
	.string "{PLAYER}!\p"
	.string "I'll keep training. Come back\n"
	.string "any time!$"

JohtoRematch_Text_ChuckNo:
	.string "Hah! Fine! I'll keep training\n"
	.string "until you're ready!$"

JohtoRematch_EventScript_Jasmine::
	msgbox JohtoRematch_Text_JasmineAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, JohtoRematch_EventScript_JasmineNo
	cleartrainerflag TRAINER_JOHTO_LEADER_JASMINE_REMATCH
	trainerbattle_no_intro TRAINER_JOHTO_LEADER_JASMINE_REMATCH, JohtoRematch_Text_JasmineDefeat
	setflag FLAG_TIER_JOHTO_6_G123
	msgbox JohtoRematch_Text_JasminePost
	release
	end

JohtoRematch_EventScript_JasmineNo::
	msgbox JohtoRematch_Text_JasmineNo
	release
	end

JohtoRematch_Text_JasmineAsk:
	.string "JASMINE: …{PLAYER}.\p"
	.string "Um… would you like a rematch?$"

JohtoRematch_Text_JasmineDefeat:
	.string "…You are still a better\n"
	.string "trainer than me.$"

JohtoRematch_Text_JasminePost:
	.string "…Thank you for the battle.\p"
	.string "Um… please come back any time.$"

JohtoRematch_Text_JasmineNo:
	.string "…I understand.\n"
	.string "Um… I'll be here.$"

JohtoRematch_EventScript_Pryce::
	msgbox JohtoRematch_Text_PryceAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, JohtoRematch_EventScript_PryceNo
	cleartrainerflag TRAINER_JOHTO_LEADER_PRYCE_REMATCH
	trainerbattle_no_intro TRAINER_JOHTO_LEADER_PRYCE_REMATCH, JohtoRematch_Text_PryceDefeat
	setflag FLAG_TIER_JOHTO_7_G123
	msgbox JohtoRematch_Text_PrycePost
	release
	end

JohtoRematch_EventScript_PryceNo::
	msgbox JohtoRematch_Text_PryceNo
	release
	end

JohtoRematch_Text_PryceAsk:
	.string "PRYCE: Ah, {PLAYER}. It is good\n"
	.string "to see you again.\p"
	.string "Would you care for a rematch?$"

JohtoRematch_Text_PryceDefeat:
	.string "Ah… I am impressed once more.$"

JohtoRematch_Text_PrycePost:
	.string "Battling you has been a gift,\n"
	.string "{PLAYER}.\p"
	.string "You are welcome here any time.$"

JohtoRematch_Text_PryceNo:
	.string "Very well. I will be here when\n"
	.string "you wish to battle again.$"

JohtoRematch_EventScript_Clair::
	msgbox JohtoRematch_Text_ClairAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, JohtoRematch_EventScript_ClairNo
	cleartrainerflag TRAINER_JOHTO_LEADER_CLAIR_REMATCH
	trainerbattle_no_intro TRAINER_JOHTO_LEADER_CLAIR_REMATCH, JohtoRematch_Text_ClairDefeat
	setflag FLAG_TIER_JOHTO_8_G123
	msgbox JohtoRematch_Text_ClairPost
	release
	end

JohtoRematch_EventScript_ClairNo::
	msgbox JohtoRematch_Text_ClairNo
	release
	end

JohtoRematch_Text_ClairAsk:
	.string "CLAIR: {PLAYER}. You're back.\p"
	.string "How about a rematch?$"

JohtoRematch_Text_ClairDefeat:
	.string "I lost again? …You really are\n"
	.string "strong.$"

JohtoRematch_Text_ClairPost:
	.string "That was a good battle,\n"
	.string "{PLAYER}.\p"
	.string "Come back any time you want to\n"
	.string "take me on.$"

JohtoRematch_Text_ClairNo:
	.string "Hmph. Fine.\n"
	.string "The offer stands.$"

