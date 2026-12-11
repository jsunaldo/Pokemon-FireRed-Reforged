AzaleaTown_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, AzaleaTown_Gym_OnTransition
	.byte 0

@ Gym trainers count as beaten once the leader is (Crystal/Emerald). Run on the leader's win and on map entry for old saves.
AzaleaTown_Gym_ClearTrainers::
	settrainerflag TRAINER_JGYM_AMY_AND_MAY
	settrainerflag TRAINER_JGYM_BENNY
	settrainerflag TRAINER_JGYM_JOSH
	settrainerflag TRAINER_JGYM_AL
	return

AzaleaTown_Gym_OnTransition::
	call_if_set FLAG_BADGE_JOHTO_HIVE, AzaleaTown_Gym_ClearTrainers
	end

AzaleaTown_Gym_EventScript_Bugsy::
	trainerbattle_single TRAINER_JOHTO_LEADER_BUGSY, AzaleaTown_Gym_Text_BugsyIntro, AzaleaTown_Gym_Text_BugsyBeaten, AzaleaTown_Gym_EventScript_Defeated, NO_MUSIC
	goto_if_unset FLAG_JOHTO_GOT_TM_HIVE, AzaleaTown_Gym_EventScript_GiveTM
	goto_if_set FLAG_E4_ROUND2_CLEARED, JohtoRematch_EventScript_Bugsy
	msgbox AzaleaTown_Gym_Text_BugsyAdvice
	release
	end

AzaleaTown_Gym_EventScript_Defeated::
	message AzaleaTown_Gym_Text_ReceivedHiveBadge
	waitmessage
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	waitbuttonpress
	msgbox JohtoCore_Text_HiveBadgeSpeech
	call AzaleaTown_Gym_ClearTrainers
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


@ Web rides (HnS): each pad launches the player over a pit along the web (no Ariados sprite; the player glides alone).
@ Pit = rows 13-21 and 29-37, web node rows 17 and 33; the landing pad is a trigger too (never re-fires: scripted arrival).
AzaleaTown_Gym_Movement_RideUpRight:
	jump_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	jump_up
	step_end

AzaleaTown_Gym_Movement_RideUpLeft2:
	jump_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	jump_up
	step_end

AzaleaTown_Gym_Movement_RideDownRight2:
	jump_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	jump_down
	step_end

AzaleaTown_Gym_Movement_RideDownLeft:
	jump_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	jump_down
	step_end

AzaleaTown_Gym_Movement_RideUpStraight:
	jump_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	jump_up
	step_end

AzaleaTown_Gym_Movement_RideDownStraight:
	jump_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	jump_down
	step_end

AzaleaTown_Gym_Movement_RideUpLeft:
	jump_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	jump_up
	step_end

AzaleaTown_Gym_Movement_RideDownRight:
	jump_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	jump_down
	step_end

AzaleaTown_Gym_EventScript_Pad_6_39::
	lockall
	playse SE_LEDGE
	applymovement OBJ_EVENT_ID_PLAYER, AzaleaTown_Gym_Movement_RideUpRight
	waitmovement 0
	releaseall
	end

AzaleaTown_Gym_EventScript_Pad_11_39::
	lockall
	playse SE_LEDGE
	applymovement OBJ_EVENT_ID_PLAYER, AzaleaTown_Gym_Movement_RideUpRight
	waitmovement 0
	releaseall
	end

AzaleaTown_Gym_EventScript_Pad_16_39::
	lockall
	playse SE_LEDGE
	applymovement OBJ_EVENT_ID_PLAYER, AzaleaTown_Gym_Movement_RideUpLeft2
	waitmovement 0
	releaseall
	end

AzaleaTown_Gym_EventScript_Pad_6_27::
	lockall
	playse SE_LEDGE
	applymovement OBJ_EVENT_ID_PLAYER, AzaleaTown_Gym_Movement_RideDownRight2
	waitmovement 0
	releaseall
	end

AzaleaTown_Gym_EventScript_Pad_11_27::
	lockall
	playse SE_LEDGE
	applymovement OBJ_EVENT_ID_PLAYER, AzaleaTown_Gym_Movement_RideDownLeft
	waitmovement 0
	releaseall
	end

AzaleaTown_Gym_EventScript_Pad_16_27::
	lockall
	playse SE_LEDGE
	applymovement OBJ_EVENT_ID_PLAYER, AzaleaTown_Gym_Movement_RideDownLeft
	waitmovement 0
	releaseall
	end

AzaleaTown_Gym_EventScript_Pad_6_23::
	lockall
	playse SE_LEDGE
	applymovement OBJ_EVENT_ID_PLAYER, AzaleaTown_Gym_Movement_RideUpStraight
	waitmovement 0
	releaseall
	end

AzaleaTown_Gym_EventScript_Pad_11_23::
	lockall
	playse SE_LEDGE
	applymovement OBJ_EVENT_ID_PLAYER, AzaleaTown_Gym_Movement_RideUpRight
	waitmovement 0
	releaseall
	end

AzaleaTown_Gym_EventScript_Pad_16_23::
	lockall
	playse SE_LEDGE
	applymovement OBJ_EVENT_ID_PLAYER, AzaleaTown_Gym_Movement_RideUpLeft
	waitmovement 0
	releaseall
	end

AzaleaTown_Gym_EventScript_Pad_6_11::
	lockall
	playse SE_LEDGE
	applymovement OBJ_EVENT_ID_PLAYER, AzaleaTown_Gym_Movement_RideDownStraight
	waitmovement 0
	releaseall
	end

AzaleaTown_Gym_EventScript_Pad_11_11::
	lockall
	playse SE_LEDGE
	applymovement OBJ_EVENT_ID_PLAYER, AzaleaTown_Gym_Movement_RideDownRight
	waitmovement 0
	releaseall
	end

AzaleaTown_Gym_EventScript_Pad_16_11::
	lockall
	playse SE_LEDGE
	applymovement OBJ_EVENT_ID_PLAYER, AzaleaTown_Gym_Movement_RideDownLeft
	waitmovement 0
	releaseall
	end

AzaleaTown_Gym_Text_BugsyIntro:
	.string "I'm BUGSY!\p"
	.string "I never lose when it comes\n"
	.string "to bug POKéMON.\p"
	.string "My research is going to make me the\n"
	.string "authority on bug POKéMON!\p"
	.string "For example, did you know\n"
	.string "that CUT is actually a\l"
	.string "BUG-type move?\p"
	.string "It lands critical hits more\n"
	.string "often than most moves, too!\p"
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
	.string "So even though the power is 15, it\n"
	.string "is really between 30 and 75 power!\p"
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
	.string "His FORRETRESS is a tough one\n"
	.string "to crack!$"

AzaleaTown_Gym_Text_BugCatcherBennySeen:
	.string "Bug POKéMON evolve young. So they\n"
	.string "get stronger that much faster.$"

AzaleaTown_Gym_Text_BugCatcherBennyBeaten:
	.string "Just evolving isn't enough!$"

AzaleaTown_Gym_Text_BugCatcherBennyAfter:
	.string "POKéMON become stronger\n"
	.string "if they evolve. Really!$"

AzaleaTown_Gym_Text_BugCatcherJoshSeen:
	.string "Whew, you look mighty!\p"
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

@ ---- sceneA: gym statues + guide (Crystal) ----
AzaleaTown_Gym_EventScript_Statue::
	goto_if_set FLAG_BADGE_JOHTO_HIVE, AzaleaTown_Gym_EventScript_StatueWinner
	msgbox AzaleaTown_Gym_Text_Statue, MSGBOX_SIGN
	end

AzaleaTown_Gym_EventScript_StatueWinner::
	msgbox AzaleaTown_Gym_Text_StatueWinner, MSGBOX_SIGN
	end

AzaleaTown_Gym_Text_Statue:
	.string "AZALEA TOWN\n"
	.string "POKéMON GYM$"

AzaleaTown_Gym_Text_StatueWinner:
	.string "AZALEA TOWN\n"
	.string "POKéMON GYM\l"
	.string "LEADER: BUGSY\p"
	.string "WINNING TRAINERS:\n"
	.string "{PLAYER}$"

AzaleaTown_Gym_EventScript_GymGuide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE_JOHTO_HIVE, AzaleaTown_Gym_EventScript_GymGuideWin
	msgbox AzaleaTown_Gym_Text_GymGuideAdvice, MSGBOX_DEFAULT
	release
	end

AzaleaTown_Gym_EventScript_GymGuideWin::
	msgbox AzaleaTown_Gym_Text_GymGuideWin, MSGBOX_DEFAULT
	release
	end

AzaleaTown_Gym_Text_GymGuideAdvice:
	.string "Yo, challenger!\p"
	.string "BUGSY's young, but his knowledge\n"
	.string "of bug POKéMON is for real.\p"
	.string "It's going to be tough without my\n"
	.string "advice.\p"
	.string "Let's see... Bug POKéMON don't\n"
	.string "like fire.\p"
	.string "Flying-type moves are\n"
	.string "super-effective too.$"

AzaleaTown_Gym_Text_GymGuideWin:
	.string "Well done! That was a great clash\n"
	.string "of talented young trainers.\p"
	.string "With people like you, the future\n"
	.string "of POKéMON is bright!$"

