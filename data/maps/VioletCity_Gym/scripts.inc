VioletCity_Gym_MapScripts::
	.byte 0

VioletCity_Gym_EventScript_Falkner::
	trainerbattle_single TRAINER_JOHTO_LEADER_FALKNER, VioletGym_Text_Falkner_Intro, VioletGym_Text_Falkner_WinLoss, VioletCity_Gym_EventScript_Defeated, NO_MUSIC
	goto_if_unset FLAG_JOHTO_GOT_TM_ZEPHYR, VioletCity_Gym_EventScript_GiveTM
	msgbox VioletGym_Text_Falkner_AfterFight
	release
	end

VioletCity_Gym_EventScript_Defeated::
	message VioletGym_Text_ReceivedZephyrBadge
	waitmessage
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	msgbox JohtoCore_Text_ZephyrBadgeSpeech
	setflag FLAG_BADGE_JOHTO_ZEPHYR
	goto VioletCity_Gym_EventScript_GiveTM
	end

VioletCity_Gym_EventScript_GiveTM::
	checkitemspace ITEM_TM32
	goto_if_eq VAR_RESULT, FALSE, VioletCity_Gym_EventScript_NoRoomForTM
	giveitem_msg JohtoCore_Text_ReceivedTMZephyr, ITEM_TM32
	setflag FLAG_JOHTO_GOT_TM_ZEPHYR
	msgbox VioletGym_Text_Falkner_TMExplain
	release
	end

VioletCity_Gym_EventScript_NoRoomForTM::
	msgbox JohtoCore_Text_NoRoomForTM
	release
	end

VioletCity_Gym_EventScript_Abe::
	trainerbattle_single TRAINER_JGYM_ABE, VioletGym_Text_BirdKeeperAbe_Seen, VioletGym_Text_BirdKeeperAbe_Beaten
	msgbox VioletGym_Text_BirdKeeperAbe_After, MSGBOX_AUTOCLOSE
	end

VioletCity_Gym_EventScript_Rod::
	trainerbattle_single TRAINER_JGYM_ROD, VioletGym_Text_BirdKeeperRod_Seen, VioletGym_Text_BirdKeeperRod_Beaten
	msgbox VioletGym_Text_BirdKeeperRod_After, MSGBOX_AUTOCLOSE
	end

VioletGym_Text_Falkner_Intro:
	.string "I'm FALKNER, the VIOLET POKéMON\n"
	.string "GYM leader!\p"
	.string "People say you can clip\n"
	.string "FLYING-type POKéMON's wings\p"
	.string "with a jolt of electricity…\n"
	.string "I won't allow such insults to bird\l"
	.string "POKéMON!\p"
	.string "I'll show you the real power\n"
	.string "of the magnificent bird POKéMON!$"

VioletGym_Text_Falkner_WinLoss:
	.string "…Darn! My dad's cherished bird\n"
	.string "POKéMON…\p"
	.string "All right. Take this.\p"
	.string "It's the official POKéMON LEAGUE\n"
	.string "ZEPHYRBADGE.$"

VioletGym_Text_ReceivedZephyrBadge:
	.string "{PLAYER} received ZEPHYRBADGE.$"

VioletGym_Text_Falkner_TMExplain:
	.string "By using a TM, a POKéMON will\n"
	.string "instantly learn a new move.\p"
	.string "TM32 contains DOUBLE TEAM.\p"
	.string "It increase a POKéMON's evasion.\p"
	.string "In other words, your POKéMON\n"
	.string "will be harder to hit.$"

VioletGym_Text_Falkner_AfterFight:
	.string "There are POKéMON GYMS in cities\n"
	.string "and towns ahead.\p"
	.string "You should test your skills at\n"
	.string "these GYMS.\p"
	.string "I'm going to train harder to\n"
	.string "become the greatest bird master!$"

JohtoCore_Text_ZephyrBadgeSpeech:
	.string "That's the ZEPHYRBADGE, proof that you\n"
	.string "beat the VIOLET GYM.\p"
	.string "I also want you to have this.$"

JohtoCore_Text_ReceivedTMZephyr:
	.string "{PLAYER} received TM32 DOUBLE TEAM!$"

JohtoCore_Text_NoRoomForTM:
	.string "Your BAG is full.\n"
	.string "Make room, then talk to me again\l"
	.string "and I'll give you the TM.$"

VioletGym_Text_BirdKeeperAbe_Seen:
	.string "Let me see if you are good\n"
	.string "enough to face FALKNER!$"

VioletGym_Text_BirdKeeperAbe_Beaten:
	.string "This can't be true!$"

VioletGym_Text_BirdKeeperAbe_After:
	.string "This is pathetic, losing to some\n"
	.string "rookie trainer…$"

VioletGym_Text_BirdKeeperRod_Seen:
	.string "The keyword is guts!\p"
	.string "Those here are training night and\n"
	.string "day to become bird POKéMON masters.\p"
	.string "Come on!$"

VioletGym_Text_BirdKeeperRod_Beaten:
	.string "Gaaah!$"

VioletGym_Text_BirdKeeperRod_After:
	.string "FALKNER's skills are for real!\p"
	.string "Don't get cocky just because\n"
	.string "you beat me!$"
