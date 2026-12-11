EcruteakCity_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, EcruteakCity_Gym_OnTransition
	.byte 0

@ Gym trainers count as beaten once the leader is (Crystal/Emerald). Run on the leader's win and on map entry for old saves.
EcruteakCity_Gym_ClearTrainers::
	settrainerflag TRAINER_JGYM_JEFFREY
	settrainerflag TRAINER_JGYM_MARTHA
	settrainerflag TRAINER_JGYM_PING
	settrainerflag TRAINER_JGYM_GRACE
	return

EcruteakCity_Gym_OnTransition::
	call_if_set FLAG_BADGE_JOHTO_FOG, EcruteakCity_Gym_ClearTrainers
	end

@ Invisible floor (HnS): the walkable path is the unmarked tiles; every tile beside it is a pit (a coord event on each),
@ and falling returns the player to the entrance, like HnS's warp-to-warp-1 pits and Crystal's invisible floor.
EcruteakCity_Gym_EventScript_Pit::
	lockall
	playse SE_FALL
	delay 20
	warpsilent MAP_ECRUTEAK_CITY_GYM, 10, 43
	waitstate
	end

EcruteakCity_Gym_EventScript_Morty::
	trainerbattle_single TRAINER_JOHTO_LEADER_MORTY, MortyIntroText, MortyWinLossText, EcruteakCity_Gym_EventScript_Defeated, NO_MUSIC
	goto_if_unset FLAG_JOHTO_GOT_TM_FOG, EcruteakCity_Gym_EventScript_GiveTM
	goto_if_set FLAG_E4_ROUND2_CLEARED, JohtoRematch_EventScript_Morty
	goto_if_set FLAG_BEASTS_RELEASED, BeastStory_MortyEntei
	msgbox MortyFightDoneText
	release
	end

EcruteakCity_Gym_EventScript_Defeated::
	message Text_ReceivedFogBadge
	waitmessage
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	waitbuttonpress
	msgbox JohtoCore_Text_FogBadgeSpeech
	call EcruteakCity_Gym_ClearTrainers
	setflag FLAG_BADGE_JOHTO_FOG
	goto EcruteakCity_Gym_EventScript_GiveTM
	end

EcruteakCity_Gym_EventScript_GiveTM::
	checkitemspace ITEM_TM30
	goto_if_eq VAR_RESULT, FALSE, EcruteakCity_Gym_EventScript_NoRoomForTM
	giveitem_msg JohtoCore_Text_ReceivedTMFog, ITEM_TM30
	setflag FLAG_JOHTO_GOT_TM_FOG
	msgbox MortyText_ShadowBallSpeech
	goto_if_set FLAG_BEASTS_RELEASED, BeastStory_MortyEntei
	release
	end

EcruteakCity_Gym_EventScript_NoRoomForTM::
	msgbox JohtoCore_Text_NoRoomForTM
	release
	end

EcruteakCity_Gym_EventScript_Jeffrey::
	trainerbattle_single TRAINER_JGYM_JEFFREY, SageJeffreySeenText, SageJeffreyBeatenText
	msgbox SageJeffreyAfterBattleText, MSGBOX_AUTOCLOSE
	end

EcruteakCity_Gym_EventScript_Martha::
	trainerbattle_single TRAINER_JGYM_MARTHA, MediumMarthaSeenText, MediumMarthaBeatenText
	msgbox MediumMarthaAfterBattleText, MSGBOX_AUTOCLOSE
	end

EcruteakCity_Gym_EventScript_Ping::
	trainerbattle_single TRAINER_JGYM_PING, SagePingSeenText, SagePingBeatenText
	msgbox SagePingAfterBattleText, MSGBOX_AUTOCLOSE
	end

EcruteakCity_Gym_EventScript_Grace::
	trainerbattle_single TRAINER_JGYM_GRACE, MediumGraceSeenText, MediumGraceBeatenText
	msgbox MediumGraceAfterBattleText, MSGBOX_AUTOCLOSE
	end

MortyIntroText:
	.string "Good of you to have come.\p"
	.string "Here in ECRUTEAK, POKéMON have\n"
	.string "always been revered.\p"
	.string "It's said that a rainbow-colored\n"
	.string "POKéMON will come down to\l"
	.string "appear before a true Trainer.\p"
	.string "I believed that tale, so I've\n"
	.string "trained here in secret.\p"
	.string "As a result, I can now see what\n"
	.string "others cannot.\p"
	.string "Just a bit more...\p"
	.string "With a little more, I could see\n"
	.string "a future where I meet the\l"
	.string "rainbow-colored POKéMON.\p"
	.string "You're going to help me reach\n"
	.string "that level!$"

MortyWinLossText:
	.string "I'm not good enough yet...\p"
	.string "All right. This BADGE is yours.$"

Text_ReceivedFogBadge:
	.string "{PLAYER} received the FOGBADGE.$"

MortyText_ShadowBallSpeech:
	.string "That's SHADOW BALL.\n"
	.string "It causes damage and may\l"
	.string "lower SP. DEF.\p"
	.string "Use it if it suits you.$"

MortyFightDoneText:
	.string "I see...\p"
	.string "Your journey has taken you to\n"
	.string "far-off places.\p"
	.string "You've witnessed more than I\n"
	.string "ever have.\p"
	.string "I envy you for that...$"

JohtoCore_Text_FogBadgeSpeech:
	.string "That's the FOGBADGE, proof that you\n"
	.string "beat the ECRUTEAK GYM.\p"
	.string "I also want you to have this.$"

JohtoCore_Text_ReceivedTMFog:
	.string "{PLAYER} received TM30 SHADOW BALL!$"

SageJeffreySeenText:
	.string "I spent the spring with my\n"
	.string "POKéMON.\p"
	.string "Then summer, fall, and winter...\p"
	.string "Then spring came again.\n"
	.string "We've been together a long time.$"

SageJeffreyBeatenText:
	.string "Wins and losses--I've known\n"
	.string "them both.$"

SageJeffreyAfterBattleText:
	.string "Where did POKéMON come from?$"

MediumMarthaSeenText:
	.string "I shall win!$"

MediumMarthaBeatenText:
	.string "I... I... I lost!$"

MediumMarthaAfterBattleText:
	.string "The one who wants to win the\n"
	.string "most is the one who will!$"

SagePingSeenText:
	.string "Can you inflict any damage\n"
	.string "on our POKéMON?$"

SagePingBeatenText:
	.string "Ah! Well done!$"

SagePingAfterBattleText:
	.string "We use GHOST-type POKéMON.\p"
	.string "No NORMAL-type attacks can\n"
	.string "harm them!$"

MediumGraceSeenText:
	.string "Stumped by our dark corridors?\n"
	.string "Defeat me if you want a hint!$"

MediumGraceBeatenText:
	.string "Wha-what?$"

MediumGraceAfterBattleText:
	.string "Fine. I'll tell you the secret\n"
	.string "of the shadows.\p"
	.string "The path is right in front of\n"
	.string "your eyes!$"

@ ---- sceneA: gym statues + guide (Crystal) ----
EcruteakCity_Gym_EventScript_Statue::
	goto_if_set FLAG_BADGE_JOHTO_FOG, EcruteakCity_Gym_EventScript_StatueWinner
	msgbox EcruteakCity_Gym_Text_Statue, MSGBOX_SIGN
	end

EcruteakCity_Gym_EventScript_StatueWinner::
	msgbox EcruteakCity_Gym_Text_StatueWinner, MSGBOX_SIGN
	end

EcruteakCity_Gym_Text_Statue:
	.string "ECRUTEAK CITY\n"
	.string "POKéMON GYM$"

EcruteakCity_Gym_Text_StatueWinner:
	.string "ECRUTEAK CITY\n"
	.string "POKéMON GYM\l"
	.string "LEADER: MORTY\p"
	.string "WINNING TRAINERS:\n"
	.string "{PLAYER}$"

EcruteakCity_Gym_EventScript_GymGuide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE_JOHTO_FOG, EcruteakCity_Gym_EventScript_GymGuideWin
	msgbox EcruteakCity_Gym_Text_GymGuideAdvice, MSGBOX_DEFAULT
	release
	end

EcruteakCity_Gym_EventScript_GymGuideWin::
	msgbox EcruteakCity_Gym_Text_GymGuideWin, MSGBOX_DEFAULT
	release
	end

EcruteakCity_Gym_Text_GymGuideAdvice:
	.string "The trainers here have secret\n"
	.string "motives.\p"
	.string "If you win, they may tell you some\n"
	.string "deep secrets about ECRUTEAK.$"

EcruteakCity_Gym_Text_GymGuideWin:
	.string "Whew, {PLAYER}. You did great!\p"
	.string "I was cowering in the corner out\n"
	.string "of pure terror!$"

