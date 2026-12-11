OlivineCity_Gym_MapScripts::
	.byte 0

OlivineCity_Gym_EventScript_Jasmine::
	trainerbattle_single TRAINER_JOHTO_LEADER_JASMINE, JohtoCore_Text_JasmineIntro, OlivineCity_Gym_Text_JasmineBetterTrainer, OlivineCity_Gym_EventScript_Defeated, NO_MUSIC
	goto_if_unset FLAG_JOHTO_GOT_TM_MINERAL, OlivineCity_Gym_EventScript_GiveTM
	goto_if_set FLAG_E4_ROUND2_CLEARED, JohtoRematch_EventScript_Jasmine
	msgbox OlivineCity_Gym_Text_JasmineGoodLuck
	release
	end

OlivineCity_Gym_EventScript_Defeated::
	message OlivineCity_Gym_Text_ReceivedMineralBadge
	waitmessage
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	waitbuttonpress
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
	.string "I mostly use the STEEL type.\p"
	.string "…Do you know about the STEEL type?\p"
	.string "It's a type that was only recently\n"
	.string "discovered.\p"
	.string "…Um… May I begin?$"

JohtoCore_Text_MineralBadgeSpeech:
	.string "That's the MINERALBADGE, proof that\n"
	.string "you beat the OLIVINE GYM.\p"
	.string "I also want you to have this.$"

JohtoCore_Text_ReceivedTMMineral:
	.string "{PLAYER} received TM23 IRON TAIL!$"

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
OlivineCity_Gym_EventScript_Lass::
	msgbox OlivineCity_Gym_Text_Lass, MSGBOX_NPC
	end

OlivineCity_Gym_Text_Lass:
	.string "Giggle... A CHAMPION from KANTO!\p"
	.string "JASMINE is gentle, but her STEEL\n"
	.string "POKéMON are tough. Good luck!$"

OlivineCity_Gym_EventScript_Gent::
	msgbox OlivineCity_Gym_Text_Gent, MSGBOX_NPC
	end

OlivineCity_Gym_Text_Gent:
	.string "I knew you'd come here.\p"
	.string "JASMINE is a GYM LEADER. Battle\n"
	.string "is battle, even for a CHAMPION.\p"
	.string "Go for it!$"
@ ---- v3-npc END ----

@ ---- sceneA: gym statues + guide (Crystal) ----
OlivineCity_Gym_EventScript_Statue::
	goto_if_set FLAG_BADGE_JOHTO_MINERAL, OlivineCity_Gym_EventScript_StatueWinner
	msgbox OlivineCity_Gym_Text_Statue, MSGBOX_SIGN
	end

OlivineCity_Gym_EventScript_StatueWinner::
	msgbox OlivineCity_Gym_Text_StatueWinner, MSGBOX_SIGN
	end

OlivineCity_Gym_Text_Statue:
	.string "OLIVINE CITY\n"
	.string "POKéMON GYM$"

OlivineCity_Gym_Text_StatueWinner:
	.string "OLIVINE CITY\n"
	.string "POKéMON GYM\l"
	.string "LEADER: JASMINE\p"
	.string "WINNING TRAINERS:\n"
	.string "{PLAYER}$"

OlivineCity_Gym_EventScript_GymGuide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE_JOHTO_MINERAL, OlivineCity_Gym_EventScript_GymGuideWin
	msgbox OlivineCity_Gym_Text_GymGuideAdvice, MSGBOX_DEFAULT
	release
	end

OlivineCity_Gym_EventScript_GymGuideWin::
	msgbox OlivineCity_Gym_Text_GymGuideWin, MSGBOX_DEFAULT
	release
	end

OlivineCity_Gym_Text_GymGuideAdvice:
	.string "JASMINE uses the newly discovered\n"
	.string "steel-type.\p"
	.string "I don't know very much about it.$"

OlivineCity_Gym_Text_GymGuideWin:
	.string "That was awesome.\p"
	.string "The steel-type, huh?\p"
	.string "That was a close encounter of an\n"
	.string "unknown kind!$"

