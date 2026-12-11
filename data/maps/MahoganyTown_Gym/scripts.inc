MahoganyTown_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, MahoganyTown_Gym_OnTransition
	.byte 0

@ Gym trainers count as beaten once the leader is (Crystal/Emerald). Run on the leader's win and on map entry for old saves.
MahoganyTown_Gym_ClearTrainers::
	settrainerflag TRAINER_JGYM_CLARISSA
	settrainerflag TRAINER_JGYM_BRAD
	settrainerflag TRAINER_JGYM_RONALD
	settrainerflag TRAINER_JGYM_DOUGLAS
	settrainerflag TRAINER_JGYM_ROXANNE
	return

MahoganyTown_Gym_OnTransition::
	call_if_set FLAG_BADGE_JOHTO_GLACIER, MahoganyTown_Gym_ClearTrainers
	end

MahoganyTown_Gym_EventScript_Pryce::
	trainerbattle_single TRAINER_JOHTO_LEADER_PRYCE, MahoganyTown_Gym_Text_PryceIntro, MahoganyTown_Gym_Text_PryceImpressed, MahoganyTown_Gym_EventScript_Defeated, NO_MUSIC
	goto_if_unset FLAG_JOHTO_GOT_TM_GLACIER, MahoganyTown_Gym_EventScript_GiveTM
	goto_if_set FLAG_E4_ROUND2_CLEARED, JohtoRematch_EventScript_Pryce
	msgbox MahoganyTown_Gym_Text_CherishPokemon
	release
	end

MahoganyTown_Gym_EventScript_Defeated::
	message MahoganyTown_Gym_Text_ReceivedBadge
	waitmessage
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	waitbuttonpress
	msgbox JohtoCore_Text_GlacierBadgeSpeech
	call MahoganyTown_Gym_ClearTrainers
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
	.string "That's the GLACIERBADGE, proof that\n"
	.string "you beat the MAHOGANY GYM.\p"
	.string "I also want you to have this.$"

JohtoCore_Text_ReceivedTMGlacier:
	.string "{PLAYER} received TM07 HAIL!$"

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

@ ---- sceneA: gym statues + guide (Crystal) ----
MahoganyTown_Gym_EventScript_Statue::
	goto_if_set FLAG_BADGE_JOHTO_GLACIER, MahoganyTown_Gym_EventScript_StatueWinner
	msgbox MahoganyTown_Gym_Text_Statue, MSGBOX_SIGN
	end

MahoganyTown_Gym_EventScript_StatueWinner::
	msgbox MahoganyTown_Gym_Text_StatueWinner, MSGBOX_SIGN
	end

MahoganyTown_Gym_Text_Statue:
	.string "MAHOGANY TOWN\n"
	.string "POKéMON GYM$"

MahoganyTown_Gym_Text_StatueWinner:
	.string "MAHOGANY TOWN\n"
	.string "POKéMON GYM\l"
	.string "LEADER: PRYCE\p"
	.string "WINNING TRAINERS:\n"
	.string "{PLAYER}$"

MahoganyTown_Gym_EventScript_GymGuide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE_JOHTO_GLACIER, MahoganyTown_Gym_EventScript_GymGuideWin
	msgbox MahoganyTown_Gym_Text_GymGuideAdvice, MSGBOX_DEFAULT
	release
	end

MahoganyTown_Gym_EventScript_GymGuideWin::
	msgbox MahoganyTown_Gym_Text_GymGuideWin, MSGBOX_DEFAULT
	release
	end

MahoganyTown_Gym_Text_GymGuideAdvice:
	.string "PRYCE is a veteran who has trained\n"
	.string "POKéMON for some 50 years.\p"
	.string "He's said to be good at freezing\n"
	.string "opponents with ice-type moves.\p"
	.string "That means you should melt him\n"
	.string "with your burning ambition!$"

MahoganyTown_Gym_Text_GymGuideWin:
	.string "PRYCE is something, but you're\n"
	.string "something else!\p"
	.string "That was a hot battle that bridged\n"
	.string "the generation gap!$"

