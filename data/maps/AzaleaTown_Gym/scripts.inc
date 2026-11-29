AzaleaTown_Gym_MapScripts::
	.byte 0

AzaleaTown_Gym_EventScript_Bugsy::
	trainerbattle_single TRAINER_JOHTO_LEADER_BUGSY, AzaleaTown_Gym_Text_BugsyIntro, AzaleaTown_Gym_Text_BugsyBeaten, AzaleaTown_Gym_EventScript_Defeated, NO_MUSIC
	goto_if_unset FLAG_JOHTO_GOT_TM_HIVE, AzaleaTown_Gym_EventScript_GiveTM
	msgbox AzaleaTown_Gym_Text_BugsyAdvice
	release
	end

AzaleaTown_Gym_EventScript_Defeated::
	message AzaleaTown_Gym_Text_ReceivedHiveBadge
	waitmessage
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	msgbox JohtoCore_Text_HiveBadgeSpeech
	setflag FLAG_BADGE_JOHTO_HIVE
	goto AzaleaTown_Gym_EventScript_GiveTM
	end

AzaleaTown_Gym_EventScript_GiveTM::
	checkitemspace ITEM_TM09
	goto_if_eq VAR_RESULT, FALSE, AzaleaTown_Gym_EventScript_NoRoomForTM
	giveitem_msg JohtoCore_Text_ReceivedTMHive, ITEM_TM09
	setflag FLAG_JOHTO_GOT_TM_HIVE
	msgbox AzaleaTown_Gym_Text_FuryCutterSpeech
	release
	end

AzaleaTown_Gym_EventScript_NoRoomForTM::
	msgbox JohtoCore_Text_NoRoomForTM
	release
	end

AzaleaTown_Gym_EventScript_AmyAndMayA::
	trainerbattle_double TRAINER_JGYM_AMY_AND_MAY, AzaleaTown_Gym_Text_TwinsAmyMay1Seen, AzaleaTown_Gym_Text_TwinsAmyMay1Beaten, JohtoCore_Text_NotEnoughMons
	msgbox AzaleaTown_Gym_Text_TwinsAmyMay1After, MSGBOX_AUTOCLOSE
	end

AzaleaTown_Gym_EventScript_AmyAndMayB::
	trainerbattle_double TRAINER_JGYM_AMY_AND_MAY, AzaleaTown_Gym_Text_TwinsAmyMay2Seen, AzaleaTown_Gym_Text_TwinsAmyMay2Beaten, JohtoCore_Text_NotEnoughMons
	msgbox AzaleaTown_Gym_Text_TwinsAmyMay2After, MSGBOX_AUTOCLOSE
	end

AzaleaTown_Gym_EventScript_Benny::
	trainerbattle_single TRAINER_JGYM_BENNY, AzaleaTown_Gym_Text_BugCatcherBennySeen, AzaleaTown_Gym_Text_BugCatcherBennyBeaten
	msgbox AzaleaTown_Gym_Text_BugCatcherBennyAfter, MSGBOX_AUTOCLOSE
	end

AzaleaTown_Gym_EventScript_Josh::
	trainerbattle_single TRAINER_JGYM_JOSH, AzaleaTown_Gym_Text_BugCatcherJoshSeen, AzaleaTown_Gym_Text_BugCatcherJoshBeaten
	msgbox AzaleaTown_Gym_Text_BugCatcherJoshAfter, MSGBOX_AUTOCLOSE
	end

AzaleaTown_Gym_EventScript_Al::
	trainerbattle_single TRAINER_JGYM_AL, AzaleaTown_Gym_Text_BugCatcherAlSeen, AzaleaTown_Gym_Text_BugCatcherAlBeaten
	msgbox AzaleaTown_Gym_Text_BugCatcherAlAfter, MSGBOX_AUTOCLOSE
	end

AzaleaTown_Gym_Text_BugsyIntro:
	.string "I'm BUGSY!\p"
	.string "I never lose when it comes\n"
	.string "to bug POKéMON.\p"
	.string "My research is going to make me the\n"
	.string "authority on bug POKéMON!\p"
	.string "For example, did you know\n"
	.string "that the move CUT is\l"
	.string "actually a BUG-type move?\p"
	.string "Let me demonstrate all I've\n"
	.string "learned from my studies.$"

AzaleaTown_Gym_Text_BugsyBeaten:
	.string "Whoa, amazing! You're an\n"
	.string "expert on POKéMON!\p"
	.string "My research isn't complete\n"
	.string "yet.\p"
	.string "OK, you win. Take this\n"
	.string "BADGE.$"

AzaleaTown_Gym_Text_ReceivedHiveBadge:
	.string "{PLAYER} received HIVEBADGE.$"

AzaleaTown_Gym_Text_FuryCutterSpeech:
	.string "TM09 contains BULLET SEED.\p"
	.string "It shoots a torrent of seeds\n"
	.string "between 2 and 5 times every turn.\p"
	.string "So even though the power is 25, it\n"
	.string "is really between 50 and 125 power!\p"
	.string "Isn't that great?\n"
	.string "I discovered it!$"

AzaleaTown_Gym_Text_BugsyAdvice:
	.string "Bug POKéMON are deep. There are\n"
	.string "many mysteries to be explored.\p"
	.string "Study your favorites thoroughly.$"

JohtoCore_Text_NotEnoughMons:
	.string "You need two POKéMON to battle us!$"

JohtoCore_Text_HiveBadgeSpeech:
	.string "That's the HIVEBADGE, proof that you\n"
	.string "beat the AZALEA GYM.\p"
	.string "I also want you to have this.$"

JohtoCore_Text_ReceivedTMHive:
	.string "{PLAYER} received TM09 BULLET SEED!$"

JohtoCore_Text_NoRoomForTM:
	.string "Your BAG is full.\n"
	.string "Make room, then talk to me again\l"
	.string "and I'll give you the TM.$"

AzaleaTown_Gym_Text_TwinsAmyMay1Seen:
	.string "AMY: Hi! Are you challenging\n"
	.string "the LEADER? No way!$"

AzaleaTown_Gym_Text_TwinsAmyMay1Beaten:
	.string "AMY & MAY: Oh, double\n"
	.string "goodness!$"

AzaleaTown_Gym_Text_TwinsAmyMay1After:
	.string "AMY: You're really strong!\p"
	.string "But BUGSY's even stronger!\n"
	.string "His SCYTHER's CUT almost\l"
	.string "always makes critical hits!$"

AzaleaTown_Gym_Text_TwinsAmyMay2Seen:
	.string "MAY: You want to see the\n"
	.string "LEADER? Good luck!\p"
	.string "BUGSY is so strong!\n"
	.string "His SCYTHER's CUT always\l"
	.string "seems to crit!$"

AzaleaTown_Gym_Text_TwinsAmyMay2Beaten:
	.string "AMY & MAY: Oh, double\n"
	.string "goodness!$"

AzaleaTown_Gym_Text_TwinsAmyMay2After:
	.string "MAY: Our bug POKéMON lost!\n"
	.string "Oh, what a shame.\p"
	.string "BUGSY's won't lose though!\p"
	.string "His PINECO makes short work\n"
	.string "of ROCK-type POKéMON!$"

AzaleaTown_Gym_Text_BugCatcherBennySeen:
	.string "Bug POKéMON evolve young. So they\n"
	.string "get stronger that much faster.$"

AzaleaTown_Gym_Text_BugCatcherBennyBeaten:
	.string "Just evolving isn't enough!$"

AzaleaTown_Gym_Text_BugCatcherBennyAfter:
	.string "POKéMON become stronger\n"
	.string "if they evolve. Really!$"

AzaleaTown_Gym_Text_BugCatcherJoshSeen:
	.string "You saved all the SLOWPOKE?\n"
	.string "Whew, you're mighty!\p"
	.string "But my grown-up POKéMON are\n"
	.string "pretty tough too!$"

AzaleaTown_Gym_Text_BugCatcherJoshBeaten:
	.string "Urrgggh!$"

AzaleaTown_Gym_Text_BugCatcherJoshAfter:
	.string "I guess I should teach them\n"
	.string "better moves…$"

AzaleaTown_Gym_Text_BugCatcherAlSeen:
	.string "Bug POKéMON are cool and tough!\n"
	.string "I'll prove it to you!$"

AzaleaTown_Gym_Text_BugCatcherAlBeaten:
	.string "You proved how tough you are…$"

AzaleaTown_Gym_Text_BugCatcherAlAfter:
	.string "They're so cool, but most girls\n"
	.string "don't like bug POKéMON.\p"
	.string "I don't know why…$"
