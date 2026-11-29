OlivineCity_Gym_MapScripts::
	.byte 0

OlivineCity_Gym_EventScript_Jasmine::
	trainerbattle_single TRAINER_JOHTO_LEADER_JASMINE, JohtoCore_Text_JasmineIntro, OlivineCity_Gym_Text_JasmineBetterTrainer, OlivineCity_Gym_EventScript_Defeated, NO_MUSIC
	goto_if_unset FLAG_JOHTO_GOT_TM_MINERAL, OlivineCity_Gym_EventScript_GiveTM
	msgbox OlivineCity_Gym_Text_JasmineGoodLuck
	release
	end

OlivineCity_Gym_EventScript_Defeated::
	message OlivineCity_Gym_Text_ReceivedMineralBadge
	waitmessage
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	msgbox JohtoCore_Text_MineralBadgeSpeech
	setflag FLAG_BADGE_JOHTO_MINERAL
	goto OlivineCity_Gym_EventScript_GiveTM
	end

OlivineCity_Gym_EventScript_GiveTM::
	checkitemspace ITEM_TM23
	goto_if_eq VAR_RESULT, FALSE, OlivineCity_Gym_EventScript_NoRoomForTM
	giveitem_msg JohtoCore_Text_ReceivedTMMineral, ITEM_TM23
	setflag FLAG_JOHTO_GOT_TM_MINERAL
	msgbox OlivineCity_Gym_Text_JasmineIronTailSpeech
	release
	end

OlivineCity_Gym_EventScript_NoRoomForTM::
	msgbox JohtoCore_Text_NoRoomForTM
	release
	end

OlivineCity_Gym_Text_JasmineBetterTrainer:
	.string "…You are a better trainer than me,\n"
	.string "in both skill and kindness.\p"
	.string "In accordance with LEAGUE rules,\n"
	.string "I confer upon you this BADGE.$"

OlivineCity_Gym_Text_ReceivedMineralBadge:
	.string "{PLAYER} received MINERALBADGE.$"

OlivineCity_Gym_Text_JasmineIronTailSpeech:
	.string "…You could use that TM to teach\n"
	.string "IRON TAIL.$"

OlivineCity_Gym_Text_JasmineGoodLuck:
	.string "Um… I don't know how to say this,\n"
	.string "but good luck…$"

JohtoCore_Text_JasmineIntro:
	.string "…Welcome to the OLIVINE GYM.\p"
	.string "I am JASMINE, a GYM LEADER.\n"
	.string "I use the STEEL type.\p"
	.string "…Do you know about the STEEL type?\p"
	.string "It's a type that was only recently\n"
	.string "discovered.\p"
	.string "…Um… May I begin?$"

JohtoCore_Text_MineralBadgeSpeech:
	.string "That's the MINERALBADGE, proof that you\n"
	.string "beat the OLIVINE GYM.\p"
	.string "I also want you to have this.$"

JohtoCore_Text_ReceivedTMMineral:
	.string "{PLAYER} received TM23 IRON TAIL!$"

JohtoCore_Text_NoRoomForTM:
	.string "Your BAG is full.\n"
	.string "Make room, then talk to me again\l"
	.string "and I'll give you the TM.$"
