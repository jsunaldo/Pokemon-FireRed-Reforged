MahoganyTown_Gym_MapScripts::
	.byte 0

MahoganyTown_Gym_EventScript_Pryce::
	trainerbattle_single TRAINER_JOHTO_LEADER_PRYCE, MahoganyTown_Gym_Text_PryceIntro, MahoganyTown_Gym_Text_PryceImpressed, MahoganyTown_Gym_EventScript_Defeated, NO_MUSIC
	goto_if_unset FLAG_JOHTO_GOT_TM_GLACIER, MahoganyTown_Gym_EventScript_GiveTM
	msgbox MahoganyTown_Gym_Text_CherishPokemon
	release
	end

MahoganyTown_Gym_EventScript_Defeated::
	message MahoganyTown_Gym_Text_ReceivedBadge
	waitmessage
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	msgbox JohtoCore_Text_GlacierBadgeSpeech
	setflag FLAG_BADGE_JOHTO_GLACIER
	goto MahoganyTown_Gym_EventScript_GiveTM
	end

MahoganyTown_Gym_EventScript_GiveTM::
	checkitemspace ITEM_TM07
	goto_if_eq VAR_RESULT, FALSE, MahoganyTown_Gym_EventScript_NoRoomForTM
	giveitem_msg JohtoCore_Text_ReceivedTMGlacier, ITEM_TM07
	setflag FLAG_JOHTO_GOT_TM_GLACIER
	msgbox MahoganyTown_Gym_Text_HailSpeech
	release
	end

MahoganyTown_Gym_EventScript_NoRoomForTM::
	msgbox JohtoCore_Text_NoRoomForTM
	release
	end

MahoganyTown_Gym_EventScript_Clarissa::
	trainerbattle_single TRAINER_JGYM_CLARISSA, MahoganyTown_Gym_Text_SkierClarissaSeen, MahoganyTown_Gym_Text_SkierClarissaBeaten
	msgbox MahoganyTown_Gym_Text_SkierClarissaAfter, MSGBOX_AUTOCLOSE
	end

MahoganyTown_Gym_EventScript_Brad::
	trainerbattle_single TRAINER_JGYM_BRAD, MahoganyTown_Gym_Text_BoarderBradSeen, MahoganyTown_Gym_Text_BoarderBradBeaten
	msgbox MahoganyTown_Gym_Text_BoarderBradAfter, MSGBOX_AUTOCLOSE
	end

MahoganyTown_Gym_EventScript_Ronald::
	trainerbattle_single TRAINER_JGYM_RONALD, MahoganyTown_Gym_Text_BoarderRonaldSeen, MahoganyTown_Gym_Text_BoarderRonaldBeaten
	msgbox MahoganyTown_Gym_Text_BoarderRonaldAfter, MSGBOX_AUTOCLOSE
	end

MahoganyTown_Gym_EventScript_Douglas::
	trainerbattle_single TRAINER_JGYM_DOUGLAS, MahoganyTown_Gym_Text_BoarderDouglasSeen, MahoganyTown_Gym_Text_BoarderDouglasBeaten
	msgbox MahoganyTown_Gym_Text_BoarderDouglasAfter, MSGBOX_AUTOCLOSE
	end

MahoganyTown_Gym_EventScript_Roxanne::
	trainerbattle_single TRAINER_JGYM_ROXANNE, MahoganyTown_Gym_Text_SkierRoxanneSeen, MahoganyTown_Gym_Text_SkierRoxanneBeaten
	msgbox MahoganyTown_Gym_Text_SkierRoxanneAfter, MSGBOX_AUTOCLOSE
	end

MahoganyTown_Gym_Text_PryceIntro:
	.string "POKéMON have many experiences\n"
	.string "in their lives, just like we do.\p"
	.string "I, too, have seen and suffered\n"
	.string "much in my life.\p"
	.string "Since I am your elder, let me\n"
	.string "show you what I mean.\p"
	.string "I have been with POKéMON since\n"
	.string "before you were born.\p"
	.string "I do not lose easily.\p"
	.string "I, PRYCE--the winter trainer--\n"
	.string "shall demonstrate my power!$"

MahoganyTown_Gym_Text_PryceImpressed:
	.string "Ah, I am impressed by your\n"
	.string "prowess.\p"
	.string "With your strong will, I know you\n"
	.string "will overcome all life's obstacles.\p"
	.string "You are worthy of this BADGE!$"

MahoganyTown_Gym_Text_ReceivedBadge:
	.string "{PLAYER} received GLACIERBADGE.$"

MahoganyTown_Gym_Text_HailSpeech:
	.string "That TM contains HAIL.\p"
	.string "It inflicts damage every\n"
	.string "turn for 5 turns.\p"
	.string "It demonstrates the harshness\n"
	.string "of winter.$"

MahoganyTown_Gym_Text_CherishPokemon:
	.string "When the ice and snow melt,\n"
	.string "spring arrives.\p"
	.string "You and your POKéMON will be\n"
	.string "together for many years to come.\p"
	.string "Cherish your time together!$"

JohtoCore_Text_GlacierBadgeSpeech:
	.string "That's the GLACIERBADGE, proof that you\n"
	.string "beat the MAHOGANY GYM.\p"
	.string "I also want you to have this.$"

JohtoCore_Text_ReceivedTMGlacier:
	.string "{PLAYER} received TM07 HAIL!$"

JohtoCore_Text_NoRoomForTM:
	.string "Your BAG is full.\n"
	.string "Make room, then talk to me again\l"
	.string "and I'll give you the TM.$"

MahoganyTown_Gym_Text_SkierClarissaSeen:
	.string "Check out my parallel turn!$"

MahoganyTown_Gym_Text_SkierClarissaBeaten:
	.string "No! You made me wipe out!$"

MahoganyTown_Gym_Text_SkierClarissaAfter:
	.string "I shouldn't have been bragging\n"
	.string "about my skiing…$"

MahoganyTown_Gym_Text_BoarderBradSeen:
	.string "This GYM has a slippery floor.\p"
	.string "It's fun, isn't it?\p"
	.string "But hey--we're not playing\n"
	.string "games here!$"

MahoganyTown_Gym_Text_BoarderBradBeaten:
	.string "Do you see how serious we are?$"

MahoganyTown_Gym_Text_BoarderBradAfter:
	.string "This GYM is great.\n"
	.string "I love boarding with my\l"
	.string "POKéMON!$"

MahoganyTown_Gym_Text_BoarderRonaldSeen:
	.string "I'll freeze your POKéMON,\n"
	.string "so you can't do a thing!$"

MahoganyTown_Gym_Text_BoarderRonaldBeaten:
	.string "Darn. I couldn't do a thing.$"

MahoganyTown_Gym_Text_BoarderRonaldAfter:
	.string "I think there's a move a\n"
	.string "POKéMON can use while it's\l"
	.string "frozen.$"

MahoganyTown_Gym_Text_BoarderDouglasSeen:
	.string "I know PRYCE's secret.$"

MahoganyTown_Gym_Text_BoarderDouglasBeaten:
	.string "OK. I'll tell you PRYCE's secret.$"

MahoganyTown_Gym_Text_BoarderDouglasAfter:
	.string "The secret behind PRYCE's power…\p"
	.string "He meditates under a waterfall\n"
	.string "daily to strengthen his mind\l"
	.string "and body.$"

MahoganyTown_Gym_Text_SkierRoxanneSeen:
	.string "To get to PRYCE, our GYM LEADER,\n"
	.string "you need to think before you skate.$"

MahoganyTown_Gym_Text_SkierRoxanneBeaten:
	.string "I wouldn't lose to you in skiing!$"

MahoganyTown_Gym_Text_SkierRoxanneAfter:
	.string "If you don't skate with precision,\n"
	.string "you won't get far in this GYM.$"
