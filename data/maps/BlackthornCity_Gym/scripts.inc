BlackthornCity_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, BlackthornCity_Gym_OnLoad
	map_script MAP_SCRIPT_ON_TRANSITION, BlackthornCity_Gym_OnTransition
	.byte 0

@ Gym trainers count as beaten once the leader is (Crystal/Emerald). Run on the leader's win and on map entry for old saves.
BlackthornCity_Gym_ClearTrainers::
	settrainerflag TRAINER_JGYM_MIKE
	settrainerflag TRAINER_JGYM_PAUL
	settrainerflag TRAINER_JGYM_LOLA
	settrainerflag TRAINER_JGYM_FRAN
	settrainerflag TRAINER_JGYM_CODY
	return

BlackthornCity_Gym_OnTransition::
	call_if_set FLAG_BADGE_JOHTO_RISING, BlackthornCity_Gym_ClearTrainers
	end

@ Lava bridges (HnS): four trigger rows each build the next bridge across the lava (setmetatile); progress is kept in
@ FLAG_BLACKTHORN_BRIDGE_1..4 and rebuilt on map load.  Lava is non-collision at elevation 2, platforms are elevation 3,
@ bridge cells are elevation 0, so the player cannot step onto lava until a bridge exists.
BlackthornCity_Gym_OnLoad::
	call_if_set FLAG_BLACKTHORN_BRIDGE_1, BlackthornCity_Gym_BuildBridge1
	call_if_set FLAG_BLACKTHORN_BRIDGE_2, BlackthornCity_Gym_BuildBridge2
	call_if_set FLAG_BLACKTHORN_BRIDGE_3, BlackthornCity_Gym_BuildBridge3
	call_if_set FLAG_BLACKTHORN_BRIDGE_4, BlackthornCity_Gym_BuildBridge4
	end

BlackthornCity_Gym_EventScript_TriggerBridge1::
	lockall
	goto_if_set FLAG_BLACKTHORN_BRIDGE_1, BlackthornCity_Gym_EventScript_BridgeDone
	call BlackthornCity_Gym_BuildBridge1
	playse SE_BANG
	special DrawWholeMapView
	setflag FLAG_BLACKTHORN_BRIDGE_1
	releaseall
	end

BlackthornCity_Gym_BuildBridge1::
	setmetatile 19, 47, 0x35A, FALSE
	setmetatile 19, 48, 0x35A, FALSE
	setmetatile 19, 49, 0x35A, FALSE
	setmetatile 19, 50, 0x35A, FALSE
	setmetatile 19, 51, 0x35A, FALSE
	setmetatile 19, 52, 0x35A, FALSE
	setmetatile 19, 53, 0x35A, FALSE
	setmetatile 19, 54, 0x35A, FALSE
	setmetatile 20, 47, 0x35A, FALSE
	setmetatile 20, 48, 0x35A, FALSE
	setmetatile 20, 49, 0x35A, FALSE
	setmetatile 20, 50, 0x35A, FALSE
	setmetatile 20, 51, 0x35A, FALSE
	setmetatile 20, 52, 0x35A, FALSE
	setmetatile 20, 53, 0x35A, FALSE
	setmetatile 20, 54, 0x35A, FALSE
	setmetatile 21, 47, 0x35A, FALSE
	setmetatile 21, 48, 0x35A, FALSE
	setmetatile 21, 49, 0x35A, FALSE
	setmetatile 21, 50, 0x35A, FALSE
	setmetatile 21, 51, 0x35A, FALSE
	setmetatile 21, 52, 0x35A, FALSE
	setmetatile 21, 53, 0x35A, FALSE
	setmetatile 21, 54, 0x35A, FALSE
	return

BlackthornCity_Gym_EventScript_TriggerBridge2::
	lockall
	goto_if_set FLAG_BLACKTHORN_BRIDGE_2, BlackthornCity_Gym_EventScript_BridgeDone
	call BlackthornCity_Gym_BuildBridge2
	playse SE_BANG
	special DrawWholeMapView
	setflag FLAG_BLACKTHORN_BRIDGE_2
	releaseall
	end

BlackthornCity_Gym_BuildBridge2::
	setmetatile 17, 35, 0x35A, FALSE
	setmetatile 17, 36, 0x35A, FALSE
	setmetatile 17, 37, 0x35A, FALSE
	setmetatile 17, 38, 0x35A, FALSE
	setmetatile 17, 39, 0x35A, FALSE
	setmetatile 17, 40, 0x35A, FALSE
	setmetatile 18, 35, 0x35A, FALSE
	setmetatile 18, 36, 0x35A, FALSE
	setmetatile 18, 37, 0x35A, FALSE
	setmetatile 18, 38, 0x35A, FALSE
	setmetatile 18, 39, 0x35A, FALSE
	setmetatile 18, 40, 0x35A, FALSE
	setmetatile 19, 35, 0x35A, FALSE
	setmetatile 19, 36, 0x35A, FALSE
	setmetatile 19, 37, 0x35A, FALSE
	setmetatile 19, 38, 0x35A, FALSE
	setmetatile 19, 39, 0x35A, FALSE
	setmetatile 19, 40, 0x35A, FALSE
	setmetatile 20, 32, 0x359, FALSE
	setmetatile 21, 32, 0x359, FALSE
	setmetatile 22, 32, 0x359, FALSE
	setmetatile 20, 35, 0x361, TRUE
	setmetatile 21, 35, 0x361, TRUE
	setmetatile 22, 35, 0x361, TRUE
	setmetatile 20, 33, 0x35A, FALSE
	setmetatile 20, 34, 0x35A, FALSE
	setmetatile 21, 33, 0x35A, FALSE
	setmetatile 21, 34, 0x35A, FALSE
	setmetatile 22, 33, 0x35A, FALSE
	setmetatile 22, 34, 0x35A, FALSE
	return

BlackthornCity_Gym_EventScript_TriggerBridge3::
	lockall
	goto_if_set FLAG_BLACKTHORN_BRIDGE_3, BlackthornCity_Gym_EventScript_BridgeDone
	call BlackthornCity_Gym_BuildBridge3
	playse SE_BANG
	special DrawWholeMapView
	setflag FLAG_BLACKTHORN_BRIDGE_3
	releaseall
	end

BlackthornCity_Gym_BuildBridge3::
	setmetatile 17, 26, 0x359, FALSE
	setmetatile 18, 26, 0x359, FALSE
	setmetatile 19, 26, 0x359, FALSE
	setmetatile 20, 26, 0x359, FALSE
	setmetatile 21, 26, 0x359, FALSE
	setmetatile 22, 26, 0x359, FALSE
	setmetatile 23, 26, 0x359, FALSE
	setmetatile 17, 29, 0x361, TRUE
	setmetatile 18, 29, 0x361, TRUE
	setmetatile 19, 29, 0x361, TRUE
	setmetatile 20, 29, 0x361, TRUE
	setmetatile 21, 29, 0x361, TRUE
	setmetatile 22, 29, 0x361, TRUE
	setmetatile 23, 29, 0x361, TRUE
	setmetatile 17, 27, 0x35A, FALSE
	setmetatile 17, 28, 0x35A, FALSE
	setmetatile 18, 27, 0x35A, FALSE
	setmetatile 18, 28, 0x35A, FALSE
	setmetatile 19, 27, 0x35A, FALSE
	setmetatile 19, 28, 0x35A, FALSE
	setmetatile 20, 27, 0x35A, FALSE
	setmetatile 20, 28, 0x35A, FALSE
	setmetatile 21, 27, 0x35A, FALSE
	setmetatile 21, 28, 0x35A, FALSE
	setmetatile 22, 27, 0x35A, FALSE
	setmetatile 22, 28, 0x35A, FALSE
	setmetatile 23, 27, 0x35A, FALSE
	setmetatile 23, 28, 0x35A, FALSE
	return

BlackthornCity_Gym_EventScript_TriggerBridge4::
	lockall
	goto_if_set FLAG_BLACKTHORN_BRIDGE_4, BlackthornCity_Gym_EventScript_BridgeDone
	call BlackthornCity_Gym_BuildBridge4
	playse SE_BANG
	special DrawWholeMapView
	setflag FLAG_BLACKTHORN_BRIDGE_4
	releaseall
	end

BlackthornCity_Gym_BuildBridge4::
	setmetatile 19, 11, 0x35A, FALSE
	setmetatile 19, 12, 0x35A, FALSE
	setmetatile 19, 13, 0x35A, FALSE
	setmetatile 19, 14, 0x35A, FALSE
	setmetatile 19, 15, 0x35A, FALSE
	setmetatile 20, 11, 0x35A, FALSE
	setmetatile 20, 12, 0x35A, FALSE
	setmetatile 20, 13, 0x35A, FALSE
	setmetatile 20, 14, 0x35A, FALSE
	setmetatile 20, 15, 0x35A, FALSE
	setmetatile 21, 11, 0x35A, FALSE
	setmetatile 21, 12, 0x35A, FALSE
	setmetatile 21, 13, 0x35A, FALSE
	setmetatile 21, 14, 0x35A, FALSE
	setmetatile 21, 15, 0x35A, FALSE
	return

BlackthornCity_Gym_EventScript_BridgeDone::
	releaseall
	end

BlackthornCity_Gym_EventScript_Clair::
	trainerbattle_single TRAINER_JOHTO_LEADER_CLAIR, BlackthornGym_Text_ClairIntroText, BlackthornGym_Text_ClairWinText, BlackthornCity_Gym_EventScript_Defeated, NO_MUSIC
	goto_if_unset FLAG_JOHTO_GOT_TM_RISING, BlackthornCity_Gym_EventScript_GiveTM
	goto_if_set FLAG_E4_ROUND2_CLEARED, JohtoRematch_EventScript_Clair
	msgbox BlackthornGym_Text_ClairText_League
	release
	end

BlackthornCity_Gym_EventScript_Defeated::
	msgbox DragonsDen_Shrine_Text_HereRisingBadge
	message DragonsDen_Shrine_Text_PlayerReceivedRisingBadge
	waitmessage
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	waitbuttonpress
	msgbox JohtoCore_Text_RisingBadgeSpeech
	call BlackthornCity_Gym_ClearTrainers
	setflag FLAG_BADGE_JOHTO_RISING
	goto BlackthornCity_Gym_EventScript_GiveTM
	end

BlackthornCity_Gym_EventScript_GiveTM::
	checkitemspace ITEM_TM02
	goto_if_eq VAR_RESULT, FALSE, BlackthornCity_Gym_EventScript_NoRoomForTM
	giveitem_msg JohtoCore_Text_ReceivedTMRising, ITEM_TM02
	setflag FLAG_JOHTO_GOT_TM_RISING
	msgbox DragonsDen_Cavern_Text_ClairDescribeDragonclaw
	release
	end

BlackthornCity_Gym_EventScript_NoRoomForTM::
	msgbox JohtoCore_Text_NoRoomForTM
	release
	end

BlackthornCity_Gym_EventScript_Mike::
	trainerbattle_single TRAINER_JGYM_MIKE, BlackthornGym_Text_CooltrainermMikeSeenText, BlackthornGym_Text_CooltrainermMikeBeatenText
	msgbox BlackthornGym_Text_CooltrainermMikeAfterBattleText, MSGBOX_AUTOCLOSE
	end

BlackthornCity_Gym_EventScript_Paul::
	trainerbattle_single TRAINER_JGYM_PAUL, BlackthornGym_Text_CooltrainermPaulSeenText, BlackthornGym_Text_CooltrainermPaulBeatenText
	msgbox BlackthornGym_Text_CooltrainermPaulAfterBattleText, MSGBOX_AUTOCLOSE
	end

BlackthornCity_Gym_EventScript_Lola::
	trainerbattle_single TRAINER_JGYM_LOLA, BlackthornGym_Text_CooltrainerfLolaSeenText, BlackthornGym_Text_CooltrainerfLolaBeatenText
	msgbox BlackthornGym_Text_CooltrainerfLolaAfterBattleText, MSGBOX_AUTOCLOSE
	end

BlackthornCity_Gym_EventScript_Fran::
	trainerbattle_single TRAINER_JGYM_FRAN, BlackthornGym_Text_CooltrainerfFranSeenText, BlackthornGym_Text_CooltrainerfFranBeatenText
	msgbox BlackthornGym_Text_CooltrainerfFranAfterBattleText, MSGBOX_AUTOCLOSE
	end

BlackthornCity_Gym_EventScript_Cody::
	trainerbattle_single TRAINER_JGYM_CODY, BlackthornGym_Text_CooltrainermCodySeenText, BlackthornGym_Text_CooltrainermCodyBeatenText
	msgbox BlackthornGym_Text_CooltrainermCodyAfterBattleText, MSGBOX_AUTOCLOSE
	end

BlackthornGym_Text_ClairIntroText:
	.string "I am CLAIR.\p"
	.string "The world's best dragon master.\p"
	.string "I can hold my own against even the\n"
	.string "POKéMON LEAGUE's ELITE FOUR.\p"
	.string "Do you still want to take me on?\p"
	.string "…Fine. Let's do it!\p"
	.string "As a GYM LEADER, I will use my full\n"
	.string "power against any opponent!$"

BlackthornGym_Text_ClairWinText:
	.string "I lost?\p"
	.string "I don't believe it. There must be\n"
	.string "some mistake…$"

DragonsDen_Shrine_Text_PlayerReceivedRisingBadge:
	.string "{PLAYER} received RISINGBADGE.$"

DragonsDen_Cavern_Text_ClairDescribeDragonclaw:
	.string "That contains DRAGON CLAW.\p"
	.string "No, it doesn't have anything to\n"
	.string "do with my nails.\p"
	.string "If you don't want it, you don't\n"
	.string "have to take it.$"

BlackthornGym_Text_ClairText_League:
	.string "What's the matter?\p"
	.string "Aren't you headed back to the\n"
	.string "POKéMON LEAGUE?\p"
	.string "I know you've been before. You're\n"
	.string "KANTO's CHAMPION, after all.\p"
	.string "That's exactly why I wanted to\n"
	.string "face you.\p"
	.string "Don't you dare lose at the POKéMON\n"
	.string "LEAGUE!\p"
	.string "If you do, I'll feel even worse\n"
	.string "about having lost to you!\p"
	.string "Give it everything you've got.$"

DragonsDen_Shrine_Text_HereRisingBadge:
	.string "Here, this is the RISINGBADGE…\p"
	.string "Hurry up! Take it!$"

JohtoCore_Text_RisingBadgeSpeech:
	.string "That's the RISINGBADGE, proof that\n"
	.string "you beat the BLACKTHORN GYM.\p"
	.string "I also want you to have this.$"

JohtoCore_Text_ReceivedTMRising:
	.string "{PLAYER} received TM02 DRAGON CLAW!$"

BlackthornGym_Text_CooltrainermMikeSeenText:
	.string "My chance of losing? Not even one\n"
	.string "percent!$"

BlackthornGym_Text_CooltrainermMikeBeatenText:
	.string "That's odd.$"

BlackthornGym_Text_CooltrainermMikeAfterBattleText:
	.string "I know my short-comings now.\p"
	.string "Thanks for showing me!$"

BlackthornGym_Text_CooltrainermPaulSeenText:
	.string "Your first battle against dragons?\p"
	.string "I'll show you how tough they are!$"

BlackthornGym_Text_CooltrainermPaulBeatenText:
	.string "My dragon POKéMON lost?$"

BlackthornGym_Text_CooltrainermPaulAfterBattleText:
	.string "LANCE told you that he'd like to\n"
	.string "see you again?\p"
	.string "Not a chance!$"

BlackthornGym_Text_CooltrainerfLolaSeenText:
	.string "Dragons are sacred POKéMON.\p"
	.string "They are full of life energy.\p"
	.string "If you're not serious, you won't\n"
	.string "be able to beat them.$"

BlackthornGym_Text_CooltrainerfLolaBeatenText:
	.string "Way to go!$"

BlackthornGym_Text_CooltrainerfLolaAfterBattleText:
	.string "Dragons are weak against DRAGON-\n"
	.string "type moves.$"

BlackthornGym_Text_CooltrainerfFranSeenText:
	.string "I can't allow a nameless trainer\n"
	.string "past me!\p"
	.string "CLAIR would be livid if I did!$"

BlackthornGym_Text_CooltrainerfFranBeatenText:
	.string "Awww… I lost…$"

BlackthornGym_Text_CooltrainerfFranAfterBattleText:
	.string "Uh-oh… CLAIR is going to be mad…$"

BlackthornGym_Text_CooltrainermCodySeenText:
	.string "I just got access to use DRAGON-\n"
	.string "type POKéMON!$"

BlackthornGym_Text_CooltrainermCodyBeatenText:
	.string "Rats! If only I had a DRAGONITE!$"

BlackthornGym_Text_CooltrainermCodyAfterBattleText:
	.string "Members of our dragon-user clan\n"
	.string "can use dragon POKéMON only after\l"
	.string "our MASTER allows it.$"

@ ---- sceneA: gym statues + guide (Crystal) ----
BlackthornCity_Gym_EventScript_Statue::
	goto_if_set FLAG_BADGE_JOHTO_RISING, BlackthornCity_Gym_EventScript_StatueWinner
	msgbox BlackthornCity_Gym_Text_Statue, MSGBOX_SIGN
	end

BlackthornCity_Gym_EventScript_StatueWinner::
	msgbox BlackthornCity_Gym_Text_StatueWinner, MSGBOX_SIGN
	end

BlackthornCity_Gym_Text_Statue:
	.string "BLACKTHORN CITY\n"
	.string "POKéMON GYM$"

BlackthornCity_Gym_Text_StatueWinner:
	.string "BLACKTHORN CITY\n"
	.string "POKéMON GYM\l"
	.string "LEADER: CLAIR\p"
	.string "WINNING TRAINERS:\n"
	.string "{PLAYER}$"

BlackthornCity_Gym_EventScript_GymGuide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE_JOHTO_RISING, BlackthornCity_Gym_EventScript_GymGuideWin
	msgbox BlackthornCity_Gym_Text_GymGuideAdvice, MSGBOX_DEFAULT
	release
	end

BlackthornCity_Gym_EventScript_GymGuideWin::
	msgbox BlackthornCity_Gym_Text_GymGuideWin, MSGBOX_DEFAULT
	release
	end

BlackthornCity_Gym_Text_GymGuideAdvice:
	.string "Yo! CHAMP in making!\p"
	.string "It's been a long journey, but we\n"
	.string "are almost done! Count on me!\p"
	.string "CLAIR uses the mythical and sacred\n"
	.string "dragon-type POKéMON.\p"
	.string "You can't damage them very easily.\p"
	.string "But you know, they're supposed to\n"
	.string "be weak against ice-type moves.$"

BlackthornCity_Gym_Text_GymGuideWin:
	.string "You were great to beat CLAIR!\p"
	.string "All that's left is the POKéMON\n"
	.string "LEAGUE challenge.\p"
	.string "You're on the way to becoming the\n"
	.string "POKéMON CHAMPION!$"

