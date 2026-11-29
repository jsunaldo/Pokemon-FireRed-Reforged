GoldenrodCity_Gym_MapScripts::
	.byte 0

GoldenrodCity_Gym_EventScript_Whitney::
	trainerbattle_single TRAINER_JOHTO_LEADER_WHITNEY, GoldenrodCity_Gym_Text_WhitneyBefore, GoldenrodCity_Gym_Text_WhitneyShouldntBeSoSerious, GoldenrodCity_Gym_EventScript_Defeated, NO_MUSIC
	goto_if_unset FLAG_JOHTO_GOT_TM_PLAIN, GoldenrodCity_Gym_EventScript_GiveTM
	msgbox GoldenrodCity_Gym_Text_WhitneyGoodCry
	release
	end

GoldenrodCity_Gym_EventScript_Defeated::
	msgbox GoldenrodCity_Gym_Text_WhitneyYouMeanie
	message GoldenrodCity_Gym_Text_PlayerReceivedPlainBadge
	waitmessage
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	msgbox JohtoCore_Text_PlainBadgeSpeech
	setflag FLAG_BADGE_JOHTO_PLAIN
	goto GoldenrodCity_Gym_EventScript_GiveTM
	end

GoldenrodCity_Gym_EventScript_GiveTM::
	checkitemspace ITEM_TM45
	goto_if_eq VAR_RESULT, FALSE, GoldenrodCity_Gym_EventScript_NoRoomForTM
	giveitem_msg JohtoCore_Text_ReceivedTMPlain, ITEM_TM45
	setflag FLAG_JOHTO_GOT_TM_PLAIN
	msgbox GoldenrodCity_Gym_Text_WhitneyAttract
	release
	end

GoldenrodCity_Gym_EventScript_NoRoomForTM::
	msgbox JohtoCore_Text_NoRoomForTM
	release
	end

GoldenrodCity_Gym_EventScript_Carrie::
	trainerbattle_single TRAINER_JGYM_CARRIE, GoldenrodCity_Gym_Text_LassCarrieSeen, GoldenrodCity_Gym_Text_LassCarrieBeaten
	msgbox GoldenrodCity_Gym_Text_LassCarrieAfter, MSGBOX_AUTOCLOSE
	end

GoldenrodCity_Gym_EventScript_Victoria::
	trainerbattle_single TRAINER_JGYM_VICTORIA, GoldenrodCity_Gym_Text_BeautyVictoriaSeen, GoldenrodCity_Gym_Text_BeautyVictoriaBeaten
	msgbox GoldenrodCity_Gym_Text_BeautyVictoriaAfter, MSGBOX_AUTOCLOSE
	end

GoldenrodCity_Gym_EventScript_Samantha::
	trainerbattle_single TRAINER_JGYM_SAMANTHA, GoldenrodCity_Gym_Text_BeautySamanthaSeen, GoldenrodCity_Gym_Text_BeautySamanthaBeaten
	msgbox GoldenrodCity_Gym_Text_BeautySamanthaAfter, MSGBOX_AUTOCLOSE
	end

GoldenrodCity_Gym_EventScript_Bridget::
	trainerbattle_single TRAINER_JGYM_BRIDGET, GoldenrodCity_Gym_Text_LassBridgetSeen, GoldenrodCity_Gym_Text_LassBridgetBeaten
	msgbox GoldenrodCity_Gym_Text_LassBridgetAfter, MSGBOX_AUTOCLOSE
	end

GoldenrodCity_Gym_Text_WhitneyBefore:
	.string "Hi! I'm WHITNEY!\p"
	.string "Everyone was into POKéMON, so I got\n"
	.string "into it too!\p"
	.string "POKéMON are super-cute!\p"
	.string "You want to battle? I'm warning\n"
	.string "you- I'm good!$"

GoldenrodCity_Gym_Text_WhitneyShouldntBeSoSerious:
	.string "Sob…\p"
	.string "…Waaaaaaah! You're mean!\p"
	.string "You shouldn't be so serious! You…\n"
	.string "you child, you!$"

GoldenrodCity_Gym_Text_PlayerReceivedPlainBadge:
	.string "{PLAYER} received PLAINBADGE.$"

GoldenrodCity_Gym_Text_WhitneyAttract:
	.string "It's ATTRACT! It makes full use of a\n"
	.string "POKéMON's charm.\p"
	.string "Isn't it just perfect for a cutie\n"
	.string "like me?$"

GoldenrodCity_Gym_Text_WhitneyGoodCry:
	.string "Ah, that was a good cry!$"

GoldenrodCity_Gym_Text_WhitneyYouMeanie:
	.string "Waaaaah!\p"
	.string "Waaaaah!\p"
	.string "…Snivel, hic… …You meanie!$"

JohtoCore_Text_PlainBadgeSpeech:
	.string "That's the PLAINBADGE, proof that you\n"
	.string "beat the GOLDENROD GYM.\p"
	.string "I also want you to have this.$"

JohtoCore_Text_ReceivedTMPlain:
	.string "{PLAYER} received TM45 ATTRACT!$"

JohtoCore_Text_NoRoomForTM:
	.string "Your BAG is full.\n"
	.string "Make room, then talk to me again\l"
	.string "and I'll give you the TM.$"

GoldenrodCity_Gym_Text_LassCarrieSeen:
	.string "Don't let my POKéMON's cute looks\n"
	.string "fool you.\p"
	.string "They can whip you!$"

GoldenrodCity_Gym_Text_LassCarrieBeaten:
	.string "Darn… I thought you were weak…$"

GoldenrodCity_Gym_Text_LassCarrieAfter:
	.string "Do my POKéMON think I'm cute?$"

GoldenrodCity_Gym_Text_BeautyVictoriaSeen:
	.string "Oh, you are a cute little trainer!\p"
	.string "I like you, but I won't hold back!$"

GoldenrodCity_Gym_Text_BeautyVictoriaBeaten:
	.string "Let's see… Oops, it's over?$"

GoldenrodCity_Gym_Text_BeautyVictoriaAfter:
	.string "Wow, you must be good to beat me!\n"
	.string "Keep it up!$"

GoldenrodCity_Gym_Text_BeautySamanthaSeen:
	.string "Give it your best shot, or I'll take\n"
	.string "you down!$"

GoldenrodCity_Gym_Text_BeautySamanthaBeaten:
	.string "No! Oh, MEOWTH, I'm so sorry!$"

GoldenrodCity_Gym_Text_BeautySamanthaAfter:
	.string "I taught MEOWTH moves for taking on\n"
	.string "any type…$"

GoldenrodCity_Gym_Text_LassBridgetSeen:
	.string "I like cute POKéMON better than\n"
	.string "strong POKéMON.\p"
	.string "But I have strong and cute POKéMON!$"

GoldenrodCity_Gym_Text_LassBridgetBeaten:
	.string "Oh, no, no, no!$"

GoldenrodCity_Gym_Text_LassBridgetAfter:
	.string "I'm trying to beat WHITNEY, but…\n"
	.string "It's depressing.\p"
	.string "I'm okay! If I lose, I'll just try\n"
	.string "harder next time!$"
