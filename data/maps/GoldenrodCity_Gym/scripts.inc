GoldenrodCity_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, GoldenrodCity_Gym_OnTransition
	.byte 0

@ Gym trainers count as beaten once the leader is (Crystal/Emerald). Run on the leader's win and on map entry for old saves.
GoldenrodCity_Gym_ClearTrainers::
	settrainerflag TRAINER_JGYM_CARRIE
	settrainerflag TRAINER_JGYM_VICTORIA
	settrainerflag TRAINER_JGYM_SAMANTHA
	settrainerflag TRAINER_JGYM_BRIDGET
	return

GoldenrodCity_Gym_OnTransition::
	call_if_set FLAG_BADGE_JOHTO_PLAIN, GoldenrodCity_Gym_ClearTrainers
	end

GoldenrodCity_Gym_EventScript_Whitney::
	trainerbattle_single TRAINER_JOHTO_LEADER_WHITNEY, GoldenrodCity_Gym_Text_WhitneyBefore, GoldenrodCity_Gym_Text_WhitneyShouldntBeSoSerious, GoldenrodCity_Gym_EventScript_Defeated, NO_MUSIC
	goto_if_set FLAG_WHITNEY_CRYING, GoldenrodCity_Gym_EventScript_WhitneyStoppedCrying
	goto_if_unset FLAG_JOHTO_GOT_TM_PLAIN, GoldenrodCity_Gym_EventScript_GiveTM
	goto_if_set FLAG_E4_ROUND2_CLEARED, JohtoRematch_EventScript_Whitney
	msgbox GoldenrodCity_Gym_Text_WhitneyGoodCry
	release
	end

@ Crystal: she cries when she loses, Bridget says she'll stop soon, and the badge only comes when you talk to her again
GoldenrodCity_Gym_EventScript_Defeated::
	msgbox GoldenrodCity_Gym_Text_WhitneyYouMeanie
	setflag FLAG_WHITNEY_CRYING
	closemessage
	applymovement 5, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement 5, GoldenrodCity_Gym_Movement_BridgetWalksUp
	waitmovement 0
	applymovement OBJ_EVENT_ID_PLAYER, GoldenrodCity_Gym_Movement_PlayerFaceBridget
	waitmovement 0
	msgbox GoldenrodCity_Gym_Text_BridgetWhitneyCries
	closemessage
	applymovement 5, GoldenrodCity_Gym_Movement_BridgetWalksAway
	waitmovement 0
	release
	end

GoldenrodCity_Gym_EventScript_WhitneyStoppedCrying::
	msgbox GoldenrodCity_Gym_Text_WhitneyWhatDoYouWant
	message GoldenrodCity_Gym_Text_PlayerReceivedPlainBadge
	waitmessage
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	waitbuttonpress
	msgbox JohtoCore_Text_PlainBadgeSpeech
	call GoldenrodCity_Gym_ClearTrainers
	setflag FLAG_BADGE_JOHTO_PLAIN
	clearflag FLAG_WHITNEY_CRYING
	goto GoldenrodCity_Gym_EventScript_GiveTM
	end

GoldenrodCity_Gym_Movement_BridgetWalksUp:
	walk_up
	walk_up
	face_left
	step_end

GoldenrodCity_Gym_Movement_PlayerFaceBridget:
	face_right
	step_end

GoldenrodCity_Gym_Movement_BridgetWalksAway:
	walk_down
	walk_down
	face_left
	step_end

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

GoldenrodCity_Gym_Text_WhitneyWhatDoYouWant:
	.string "…Sniff…\p"
	.string "What? What do you want? A BADGE?\p"
	.string "Oh, right. I forgot. Here's\n"
	.string "PLAINBADGE.$"

GoldenrodCity_Gym_Text_BridgetWhitneyCries:
	.string "Oh, no. You made WHITNEY cry.\p"
	.string "It's OK. She'll stop soon.\n"
	.string "She always cries when she loses.$"

GoldenrodCity_Gym_Text_WhitneyGoodCry:
	.string "Ah, that was a good cry!$"

GoldenrodCity_Gym_Text_WhitneyYouMeanie:
	.string "Waaaaah!\p"
	.string "Waaaaah!\p"
	.string "…Snivel, hic… …You meanie!$"

JohtoCore_Text_PlainBadgeSpeech:
	.string "That's the PLAINBADGE, proof that\n"
	.string "you beat the GOLDENROD GYM.\p"
	.string "I also want you to have this.$"

JohtoCore_Text_ReceivedTMPlain:
	.string "{PLAYER} received TM45 ATTRACT!$"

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

@ ---- sceneA: gym statues + guide (Crystal) ----
GoldenrodCity_Gym_EventScript_Statue::
	goto_if_set FLAG_BADGE_JOHTO_PLAIN, GoldenrodCity_Gym_EventScript_StatueWinner
	msgbox GoldenrodCity_Gym_Text_Statue, MSGBOX_SIGN
	end

GoldenrodCity_Gym_EventScript_StatueWinner::
	msgbox GoldenrodCity_Gym_Text_StatueWinner, MSGBOX_SIGN
	end

GoldenrodCity_Gym_Text_Statue:
	.string "GOLDENROD CITY\n"
	.string "POKéMON GYM$"

GoldenrodCity_Gym_Text_StatueWinner:
	.string "GOLDENROD CITY\n"
	.string "POKéMON GYM\l"
	.string "LEADER: WHITNEY\p"
	.string "WINNING TRAINERS:\n"
	.string "{PLAYER}$"

GoldenrodCity_Gym_EventScript_GymGuide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE_JOHTO_PLAIN, GoldenrodCity_Gym_EventScript_GymGuideWin
	msgbox GoldenrodCity_Gym_Text_GymGuideAdvice, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_Gym_EventScript_GymGuideWin::
	msgbox GoldenrodCity_Gym_Text_GymGuideWin, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_Gym_Text_GymGuideAdvice:
	.string "Yo! CHAMP in making!\p"
	.string "This GYM is home to normal-type\n"
	.string "POKéMON trainers.\p"
	.string "I recommend you use fighting-type\n"
	.string "POKéMON.$"

GoldenrodCity_Gym_Text_GymGuideWin:
	.string "You won? Great! I was busy\n"
	.string "admiring the ladies here.$"

