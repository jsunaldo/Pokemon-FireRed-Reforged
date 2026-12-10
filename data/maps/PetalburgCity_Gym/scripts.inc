PetalburgCity_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, PetalburgCity_Gym_OnLoad
	map_script MAP_SCRIPT_ON_TRANSITION, PetalburgCity_Gym_OnTransition
	.byte 0

@ Gym trainers count as beaten once the leader is (Crystal/Emerald). Run on the leader's win and on map entry for old saves.
PetalburgCity_Gym_ClearTrainers::
	settrainerflag TRAINER_HG_MARY
	settrainerflag TRAINER_HG_RANDALL
	settrainerflag TRAINER_HG_PARKER
	settrainerflag TRAINER_HG_ALEXIA
	settrainerflag TRAINER_HG_GEORGE
	settrainerflag TRAINER_HG_JODY
	settrainerflag TRAINER_HG_BERKE
	return

PetalburgCity_Gym_OnTransition::
	call_if_set FLAG_BADGE_HOENN_BALANCE, PetalburgCity_Gym_ClearTrainers
	end

PetalburgCity_Gym_EventScript_Norman::
	trainerbattle_single TRAINER_HLEADER_NORMAN, PetalburgCity_Gym_Text_NormanIntro, PetalburgCity_Gym_Text_NormanDefeat, PetalburgCity_Gym_EventScript_NormanDefeated, NO_MUSIC
	goto_if_unset FLAG_HOENN_GOT_TM_BALANCE, PetalburgCity_Gym_EventScript_GiveTM
	goto_if_set FLAG_HOENN_LEAGUE_CLEARED, HoennRematch_EventScript_Norman
	msgbox PetalburgCity_Gym_Text_NormanPostBattle, MSGBOX_DEFAULT
	release
	end

PetalburgCity_Gym_EventScript_NormanDefeated::
	message PetalburgCity_Gym_Text_ReceivedBalanceBadge
	waitmessage
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	waitbuttonpress
	msgbox PetalburgCity_Gym_Text_ExplainBalanceBadgeTakeThis, MSGBOX_DEFAULT
	call PetalburgCity_Gym_ClearTrainers
	setflag FLAG_BADGE_HOENN_BALANCE
	goto PetalburgCity_Gym_EventScript_GiveTM
	end

PetalburgCity_Gym_EventScript_GiveTM::
	giveitem ITEM_TM42_FACADE
	goto_if_eq VAR_RESULT, FALSE, PetalburgCity_Gym_EventScript_TMBagFull
	msgbox PetalburgCity_Gym_Text_ExplainFacade, MSGBOX_DEFAULT
	setflag FLAG_HOENN_GOT_TM_BALANCE
	release
	end

PetalburgCity_Gym_EventScript_TMBagFull::
	release
	end

PetalburgCity_Gym_EventScript_GymGuide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE_HOENN_BALANCE, PetalburgCity_Gym_EventScript_GymGuidePostVictory
	msgbox PetalburgCity_Gym_Text_GymGuideAdvice, MSGBOX_DEFAULT
	release
	end

PetalburgCity_Gym_EventScript_GymGuidePostVictory::
	msgbox PetalburgCity_Gym_Text_GymGuidePostVictory, MSGBOX_DEFAULT
	release
	end

PetalburgCity_Gym_EventScript_GymStatue::
	lockall
	goto_if_set FLAG_BADGE_HOENN_BALANCE, PetalburgCity_Gym_EventScript_GymStatueCertified
	msgbox PetalburgCity_Gym_Text_GymStatue, MSGBOX_DEFAULT
	releaseall
	end

PetalburgCity_Gym_EventScript_GymStatueCertified::
	msgbox PetalburgCity_Gym_Text_GymStatueCertified, MSGBOX_DEFAULT
	releaseall
	end

PetalburgCity_Gym_EventScript_SetEntranceRoomDoorMetatiles::
	setmetatile 6, 85, 775, FALSE
	setmetatile 7, 85, 776, FALSE
	setmetatile 1, 98, 775, FALSE
	setmetatile 2, 98, 776, FALSE
	return

PetalburgCity_Gym_EventScript_SetSpeedRoomDoorMetatiles::
	setmetatile 6, 46, 775, FALSE
	setmetatile 7, 46, 776, FALSE
	setmetatile 1, 59, 775, FALSE
	setmetatile 2, 59, 776, FALSE
	return

PetalburgCity_Gym_EventScript_SetAccuracyRoomDoorMetatiles::
	setmetatile 6, 59, 775, FALSE
	setmetatile 7, 59, 776, FALSE
	setmetatile 1, 72, 775, FALSE
	setmetatile 2, 72, 776, FALSE
	return

PetalburgCity_Gym_EventScript_SetConfusionRoomDoorMetatiles::
	setmetatile 1, 20, 775, FALSE
	setmetatile 2, 20, 776, FALSE
	return

PetalburgCity_Gym_EventScript_SetDefenseRoomDoorMetatiles::
	setmetatile 6, 20, 775, FALSE
	setmetatile 7, 20, 776, FALSE
	setmetatile 1, 33, 775, FALSE
	setmetatile 2, 33, 776, FALSE
	return

PetalburgCity_Gym_EventScript_SetRecoveryRoomDoorMetatiles::
	setmetatile 6, 33, 775, FALSE
	setmetatile 7, 33, 776, FALSE
	return

PetalburgCity_Gym_EventScript_SetStrengthRoomDoorMetatiles::
	setmetatile 1, 7, 775, FALSE
	setmetatile 2, 7, 776, FALSE
	return

PetalburgCity_Gym_EventScript_SetOHKORoomDoorMetatiles::
	setmetatile 6, 7, 775, FALSE
	setmetatile 7, 7, 776, FALSE
	return

PetalburgCity_Gym_EventScript_OpenSpeedRoomDoors::
	call PetalburgCity_Gym_EventScript_SetSpeedRoomDoorMetatiles
	special DrawWholeMapView
	playse SE_UNLOCK
	release
	end

PetalburgCity_Gym_EventScript_OpenAccuracyRoomDoors::
	call PetalburgCity_Gym_EventScript_SetAccuracyRoomDoorMetatiles
	special DrawWholeMapView
	playse SE_UNLOCK
	release
	end

PetalburgCity_Gym_EventScript_OpenConfusionRoomDoors::
	call PetalburgCity_Gym_EventScript_SetConfusionRoomDoorMetatiles
	special DrawWholeMapView
	playse SE_UNLOCK
	release
	end

PetalburgCity_Gym_EventScript_OpenDefenseRoomDoors::
	call PetalburgCity_Gym_EventScript_SetDefenseRoomDoorMetatiles
	special DrawWholeMapView
	playse SE_UNLOCK
	release
	end

PetalburgCity_Gym_EventScript_OpenRecoveryRoomDoors::
	call PetalburgCity_Gym_EventScript_SetRecoveryRoomDoorMetatiles
	special DrawWholeMapView
	playse SE_UNLOCK
	release
	end

PetalburgCity_Gym_EventScript_OpenStrengthRoomDoors::
	call PetalburgCity_Gym_EventScript_SetStrengthRoomDoorMetatiles
	special DrawWholeMapView
	playse SE_UNLOCK
	release
	end

PetalburgCity_Gym_EventScript_OpenOHKORoomDoors::
	call PetalburgCity_Gym_EventScript_SetOHKORoomDoorMetatiles
	special DrawWholeMapView
	playse SE_UNLOCK
	release
	end

PetalburgCity_Gym_OnLoad:
	call PetalburgCity_Gym_EventScript_SetEntranceRoomDoorMetatiles
	call_if_set 5216, PetalburgCity_Gym_EventScript_SetSpeedRoomDoorMetatiles
	call_if_set 5215, PetalburgCity_Gym_EventScript_SetAccuracyRoomDoorMetatiles
	call_if_set 5217, PetalburgCity_Gym_EventScript_SetConfusionRoomDoorMetatiles
	call_if_set 5218, PetalburgCity_Gym_EventScript_SetDefenseRoomDoorMetatiles
	call_if_set 5219, PetalburgCity_Gym_EventScript_SetRecoveryRoomDoorMetatiles
	call_if_set 5220, PetalburgCity_Gym_EventScript_SetStrengthRoomDoorMetatiles
	call_if_set 5221, PetalburgCity_Gym_EventScript_SetOHKORoomDoorMetatiles
	end

PetalburgCity_Gym_EventScript_DoorLocked::
	msgbox PetalburgCity_Gym_Text_DoorAppearsLocked, MSGBOX_DEFAULT
	releaseall
	end

PetalburgCity_Gym_EventScript_EnterRoom::
	closemessage
	delay 30
	warpdoor MAP_PETALBURG_CITY_GYM, VAR_0x8008, VAR_0x8009
	waitstate
	releaseall
	end

PetalburgCity_Gym_EventScript_DontEnterRoom::
	releaseall
	end

PetalburgCity_Gym_EventScript_SpeedRoomDoor::
	lockall
	setvar VAR_0x8008, 7
	setvar VAR_0x8009, 85
	msgbox PetalburgCity_Gym_Text_EnterSpeedRoom, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, PetalburgCity_Gym_EventScript_EnterRoom
	goto_if_eq VAR_RESULT, NO, PetalburgCity_Gym_EventScript_DontEnterRoom
	end

PetalburgCity_Gym_EventScript_AccuracyRoomDoor::
	lockall
	setvar VAR_0x8008, 1
	setvar VAR_0x8009, 98
	msgbox PetalburgCity_Gym_Text_EnterAccuracyRoom, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, PetalburgCity_Gym_EventScript_EnterRoom
	goto_if_eq VAR_RESULT, NO, PetalburgCity_Gym_EventScript_DontEnterRoom
	end

PetalburgCity_Gym_EventScript_ConfusionRoomDoor::
	lockall
	goto_if_unset 5216, PetalburgCity_Gym_EventScript_DoorLocked
	setvar VAR_0x8008, 7
	setvar VAR_0x8009, 46
	msgbox PetalburgCity_Gym_Text_EnterConfusionRoom, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, PetalburgCity_Gym_EventScript_EnterRoom
	goto_if_eq VAR_RESULT, NO, PetalburgCity_Gym_EventScript_DontEnterRoom
	end

PetalburgCity_Gym_EventScript_LeftDefenseRoomDoor::
	lockall
	goto_if_unset 5216, PetalburgCity_Gym_EventScript_DoorLocked
	setvar VAR_0x8008, 1
	setvar VAR_0x8009, 59
	msgbox PetalburgCity_Gym_Text_EnterDefenseRoom, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, PetalburgCity_Gym_EventScript_EnterRoom
	goto_if_eq VAR_RESULT, NO, PetalburgCity_Gym_EventScript_DontEnterRoom
	end

PetalburgCity_Gym_EventScript_RightDefenseRoomDoor::
	lockall
	goto_if_unset 5215, PetalburgCity_Gym_EventScript_DoorLocked
	setvar VAR_0x8008, 7
	setvar VAR_0x8009, 59
	msgbox PetalburgCity_Gym_Text_EnterDefenseRoom, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, PetalburgCity_Gym_EventScript_EnterRoom
	goto_if_eq VAR_RESULT, NO, PetalburgCity_Gym_EventScript_DontEnterRoom
	end

PetalburgCity_Gym_EventScript_RecoveryRoomDoor::
	lockall
	goto_if_unset 5215, PetalburgCity_Gym_EventScript_DoorLocked
	setvar VAR_0x8008, 1
	setvar VAR_0x8009, 72
	msgbox PetalburgCity_Gym_Text_EnterRecoveryRoom, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, PetalburgCity_Gym_EventScript_EnterRoom
	goto_if_eq VAR_RESULT, NO, PetalburgCity_Gym_EventScript_DontEnterRoom
	end

PetalburgCity_Gym_EventScript_LeftStrengthRoomDoor::
	lockall
	goto_if_unset 5217, PetalburgCity_Gym_EventScript_DoorLocked
	setvar VAR_0x8008, 1
	setvar VAR_0x8009, 20
	msgbox PetalburgCity_Gym_Text_EnterStrengthRoom, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, PetalburgCity_Gym_EventScript_EnterRoom
	goto_if_eq VAR_RESULT, NO, PetalburgCity_Gym_EventScript_DontEnterRoom
	end

PetalburgCity_Gym_EventScript_RightStrengthRoomDoor::
	lockall
	goto_if_unset 5218, PetalburgCity_Gym_EventScript_DoorLocked
	setvar VAR_0x8008, 7
	setvar VAR_0x8009, 20
	msgbox PetalburgCity_Gym_Text_EnterStrengthRoom, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, PetalburgCity_Gym_EventScript_EnterRoom
	goto_if_eq VAR_RESULT, NO, PetalburgCity_Gym_EventScript_DontEnterRoom
	end

PetalburgCity_Gym_EventScript_LeftOHKORoomDoor::
	lockall
	goto_if_unset 5218, PetalburgCity_Gym_EventScript_DoorLocked
	setvar VAR_0x8008, 1
	setvar VAR_0x8009, 33
	msgbox PetalburgCity_Gym_Text_EnterOHKORoom, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, PetalburgCity_Gym_EventScript_EnterRoom
	goto_if_eq VAR_RESULT, NO, PetalburgCity_Gym_EventScript_DontEnterRoom
	end

PetalburgCity_Gym_EventScript_RightOHKORoomDoor::
	lockall
	goto_if_unset 5219, PetalburgCity_Gym_EventScript_DoorLocked
	setvar VAR_0x8008, 7
	setvar VAR_0x8009, 33
	msgbox PetalburgCity_Gym_Text_EnterOHKORoom, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, PetalburgCity_Gym_EventScript_EnterRoom
	goto_if_eq VAR_RESULT, NO, PetalburgCity_Gym_EventScript_DontEnterRoom
	end

PetalburgCity_Gym_EventScript_LeftGymLeadersRoomDoor::
	lockall
	goto_if_unset 5220, PetalburgCity_Gym_EventScript_DoorLocked
	setvar VAR_0x8008, 1
	setvar VAR_0x8009, 7
	msgbox PetalburgCity_Gym_Text_EnterGymLeadersRoom, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, PetalburgCity_Gym_EventScript_EnterRoom
	goto_if_eq VAR_RESULT, NO, PetalburgCity_Gym_EventScript_DontEnterRoom
	end

PetalburgCity_Gym_EventScript_RightGymLeadersRoomDoor::
	lockall
	goto_if_unset 5221, PetalburgCity_Gym_EventScript_DoorLocked
	setvar VAR_0x8008, 7
	setvar VAR_0x8009, 7
	msgbox PetalburgCity_Gym_Text_EnterGymLeadersRoom, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, PetalburgCity_Gym_EventScript_EnterRoom
	goto_if_eq VAR_RESULT, NO, PetalburgCity_Gym_EventScript_DontEnterRoom
	end

PetalburgCity_Gym_EventScript_Mary::
	trainerbattle_single TRAINER_HG_MARY, PetalburgCity_Gym_Text_MaryIntro, PetalburgCity_Gym_Text_MaryDefeat, PetalburgCity_Gym_EventScript_OpenAccuracyRoomDoors
	msgbox PetalburgCity_Gym_Text_MaryPostBattle, MSGBOX_AUTOCLOSE
	end
PetalburgCity_Gym_EventScript_Randall::
	trainerbattle_single TRAINER_HG_RANDALL, PetalburgCity_Gym_Text_RandallIntro, PetalburgCity_Gym_Text_RandallDefeat, PetalburgCity_Gym_EventScript_OpenSpeedRoomDoors
	msgbox PetalburgCity_Gym_Text_RandallPostBattle, MSGBOX_AUTOCLOSE
	end
PetalburgCity_Gym_EventScript_Parker::
	trainerbattle_single TRAINER_HG_PARKER, PetalburgCity_Gym_Text_ParkerIntro, PetalburgCity_Gym_Text_ParkerDefeat, PetalburgCity_Gym_EventScript_OpenConfusionRoomDoors
	msgbox PetalburgCity_Gym_Text_ParkerPostBattle, MSGBOX_AUTOCLOSE
	end
PetalburgCity_Gym_EventScript_Alexia::
	trainerbattle_single TRAINER_HG_ALEXIA, PetalburgCity_Gym_Text_AlexiaIntro, PetalburgCity_Gym_Text_AlexiaDefeat, PetalburgCity_Gym_EventScript_OpenDefenseRoomDoors
	msgbox PetalburgCity_Gym_Text_AlexiaPostBattle, MSGBOX_AUTOCLOSE
	end
PetalburgCity_Gym_EventScript_George::
	trainerbattle_single TRAINER_HG_GEORGE, PetalburgCity_Gym_Text_GeorgeIntro, PetalburgCity_Gym_Text_GeorgeDefeat, PetalburgCity_Gym_EventScript_OpenRecoveryRoomDoors
	msgbox PetalburgCity_Gym_Text_GeorgePostBattle, MSGBOX_AUTOCLOSE
	end
PetalburgCity_Gym_EventScript_Jody::
	trainerbattle_single TRAINER_HG_JODY, PetalburgCity_Gym_Text_JodyIntro, PetalburgCity_Gym_Text_JodyDefeat, PetalburgCity_Gym_EventScript_OpenStrengthRoomDoors
	msgbox PetalburgCity_Gym_Text_JodyPostBattle, MSGBOX_AUTOCLOSE
	end
PetalburgCity_Gym_EventScript_Berke::
	trainerbattle_single TRAINER_HG_BERKE, PetalburgCity_Gym_Text_BerkeIntro, PetalburgCity_Gym_Text_BerkeDefeat, PetalburgCity_Gym_EventScript_OpenOHKORoomDoors
	msgbox PetalburgCity_Gym_Text_BerkePostBattle, MSGBOX_AUTOCLOSE
	end
PetalburgCity_Gym_Text_MaryIntro:
	.string "Giggle...\n"
	.string "This is the ACCURACY ROOM.\p"
	.string "It's pretty nasty when every attack\n"
	.string "lands without fail.$"
PetalburgCity_Gym_Text_MaryDefeat:
	.string "You were a cut above me...$"
PetalburgCity_Gym_Text_MaryPostBattle:
	.string "There are some even stronger\n"
	.string "TRAINERS waiting for you.\p"
	.string "The left is the DEFENSE ROOM, and\n"
	.string "the right is the RECOVERY ROOM.\p"
	.string "Your POKéMON's ATTACK power will be\n"
	.string "on trial either way.$"
PetalburgCity_Gym_Text_RandallIntro:
	.string "The ability to attack before the\n"
	.string "opponent...\p"
	.string "Just that alone puts me at a great\n"
	.string "advantage, don't you agree?$"
PetalburgCity_Gym_Text_RandallDefeat:
	.string "That was a magnificent battle!$"
PetalburgCity_Gym_Text_RandallPostBattle:
	.string "Go on to the next room where a new\n"
	.string "challenge awaits you.\p"
	.string "At the left is the CONFUSION ROOM.\p"
	.string "The right door leads to the DEFENSE\n"
	.string "ROOM.$"
PetalburgCity_Gym_Text_ParkerIntro:
	.string "This is the CONFUSION ROOM.\p"
	.string "Let me see how well bonded you are\n"
	.string "with your POKéMON!$"
PetalburgCity_Gym_Text_ParkerDefeat:
	.string "I couldn't confuse your team\n"
	.string "enough... You share a strong bond\l"
	.string "together.$"
PetalburgCity_Gym_Text_ParkerPostBattle:
	.string "The next room is the STRENGTH ROOM.\n"
	.string "Can you withstand brute force?$"
PetalburgCity_Gym_Text_AlexiaIntro:
	.string "The higher the DEFENSE, the more\n"
	.string "reckless I can be in attack.$"
PetalburgCity_Gym_Text_AlexiaDefeat:
	.string "Our defenses weren't enough...$"
PetalburgCity_Gym_Text_AlexiaPostBattle:
	.string "I think you've taught me a valuable\n"
	.string "lesson here.\p"
	.string "Now, go on! The left door goes to\n"
	.string "the STRENGTH ROOM.\p"
	.string "The right door opens to\n"
	.string "the ONE-HIT KO ROOM.\p"
	.string "Both of them have TRAINERS who are\n"
	.string "skilled at offense.$"
PetalburgCity_Gym_Text_GeorgeIntro:
	.string "Just when you think you're going to\n"
	.string "win, your opponent restores HP...\p"
	.string "Can you just imagine how awful that\n"
	.string "must feel?\p"
	.string "I'll show you exactly how awful it\n"
	.string "feels!$"
PetalburgCity_Gym_Text_GeorgeDefeat:
	.string "I couldn't restore HP enough...\n"
	.string "What ATTACK power...$"
PetalburgCity_Gym_Text_GeorgePostBattle:
	.string "I should have expected no less from\n"
	.string "our LEADER's kid.\p"
	.string "No, wait! A TRAINER's abilities are\n"
	.string "earned only through effort.\p"
	.string "I lost because my own efforts\n"
	.string "weren't enough.\p"
	.string "Go on! The ONE-HIT KO ROOM is next.$"
PetalburgCity_Gym_Text_JodyIntro:
	.string "Our GYM LEADER told us to go all\n"
	.string "out and beat you.\p"
	.string "Even if you happen to be the\n"
	.string "LEADER's kid!$"
PetalburgCity_Gym_Text_JodyDefeat:
	.string "But... I went all out!$"
PetalburgCity_Gym_Text_JodyPostBattle:
	.string "The way you use your POKéMON...\n"
	.string "It's very impressive.\p"
	.string "Go on through! The GYM LEADER,\n"
	.string "NORMAN, is waiting!$"
PetalburgCity_Gym_Text_BerkeIntro:
	.string "I'm not going to take it easy just\n"
	.string "because you're our LEADER's kid.\p"
	.string "I'll show you how horrid it is for\n"
	.string "a POKéMON to take a critical hit!$"
PetalburgCity_Gym_Text_BerkeDefeat:
	.string "Your power...\n"
	.string "You're the real deal.$"
PetalburgCity_Gym_Text_BerkePostBattle:
	.string "NORMAN really is strong.\n"
	.string "He's a TRAINER worth my respect.\p"
	.string "And, I sense the same glow coming\n"
	.string "from you.\p"
	.string "I hope that you'll stage a terrific\n"
	.string "battle with him!$"

PetalburgCity_Gym_Text_NormanIntro:
	.string "NORMAN: Hm... So you made it all\n"
	.string "the way here, {PLAYER}.\p"
	.string "I've heard about the CHAMPION who\n"
	.string "crossed the sea to challenge HOENN.\p"
	.string "But a battle is a battle!\n"
	.string "I will do everything in my power as\l"
	.string "a GYM LEADER to win.\p"
	.string "{PLAYER}, you'd better give it\n"
	.string "your best shot!$"

PetalburgCity_Gym_Text_NormanDefeat:
	.string "...\p"
	.string "I... I can't...\p"
	.string "I can't believe it. {PLAYER}...\p"
	.string "I lost to {PLAYER}?\p"
	.string "But, rules are rules!\n"
	.string "Here, take this.$"

PetalburgCity_Gym_Text_NormanPostBattle:
	.string "NORMAN: {PLAYER}, how are things\n"
	.string "going?\p"
	.string "The world of POKéMON is deep.\p"
	.string "I honestly think that no amount of\n"
	.string "training would ever be enough.$"

PetalburgCity_Gym_Text_ReceivedBalanceBadge:
	.string "{PLAYER} received the BALANCE\n"
	.string "BADGE from NORMAN!$"

PetalburgCity_Gym_Text_ExplainBalanceBadgeTakeThis:
	.string "NORMAN: That BADGE is proof that\n"
	.string "you beat me fair and square.\p"
	.string "This is my gift to you.\n"
	.string "I'm sure you can use it correctly.$"

PetalburgCity_Gym_Text_ExplainFacade:
	.string "NORMAN: TM42 contains FACADE.\p"
	.string "It doubles the power of moves if\n"
	.string "the POKéMON is poisoned, paralyzed,\l"
	.string "or burned.\p"
	.string "It might be able to turn a bad\n"
	.string "situation into an advantage.$"

PetalburgCity_Gym_Text_GymGuideAdvice:
	.string "Well {PLAYER}, it must be\n"
	.string "great to have made it here.\p"
	.string "As you know, NORMAN uses\n"
	.string "NORMAL-type POKéMON!\p"
	.string "They may not have super effective\n"
	.string "match-ups, but they're still super!\p"
	.string "His SLAKING always threatens a\n"
	.string "sweep, and BLISSEY soaks up the\l"
	.string "hits meant for it.\p"
	.string "The doors in this GYM open when you\n"
	.string "beat the awaiting TRAINERS.\p"
	.string "Whoops! The doors in this room are\n"
	.string "already open, so don't attack me!\p"
	.string "Once you make it to NORMAN...\n"
	.string "Well, watch out for his ace!$"

PetalburgCity_Gym_Text_GymGuidePostVictory:
	.string "{PLAYER}! Whoa! You've beaten\n"
	.string "NORMAN!\p"
	.string "Like, whoa!\n"
	.string "What a stunning turn of events!$"

PetalburgCity_Gym_Text_GymStatue:
	.string "PETALBURG CITY POKéMON GYM$"

PetalburgCity_Gym_Text_GymStatueCertified:
	.string "PETALBURG CITY POKéMON GYM\p"
	.string "NORMAN'S CERTIFIED TRAINERS:\n"
	.string "{PLAYER}$"

PetalburgCity_Gym_Text_DoorAppearsLocked:
	.string "This door appears to be locked\n"
	.string "right now...$"
PetalburgCity_Gym_Text_EnterSpeedRoom:
	.string "“SPEED ROOM,” the sign says.\p"
	.string "Do you want to go through?$"
PetalburgCity_Gym_Text_EnterAccuracyRoom:
	.string "“ACCURACY ROOM,” the sign says.\p"
	.string "Do you want to go through?$"
PetalburgCity_Gym_Text_EnterConfusionRoom:
	.string "“CONFUSION ROOM,” the sign says.\p"
	.string "Do you want to go through?$"
PetalburgCity_Gym_Text_EnterDefenseRoom:
	.string "“DEFENSE ROOM,” the sign says.\p"
	.string "Do you want to go through?$"
PetalburgCity_Gym_Text_EnterRecoveryRoom:
	.string "“RECOVERY ROOM,” the sign says.\p"
	.string "Do you want to go through?$"
PetalburgCity_Gym_Text_EnterStrengthRoom:
	.string "“STRENGTH ROOM,” the sign says.\p"
	.string "Do you want to go through?$"
PetalburgCity_Gym_Text_EnterOHKORoom:
	.string "“ONE-HIT KO ROOM,” the sign says.\p"
	.string "Do you want to go through?$"
PetalburgCity_Gym_Text_EnterGymLeadersRoom:
	.string "“GYM LEADER'S ROOM\p"
	.string "“See for yourself what POKéMON await\n"
	.string "you!” the sign says.\p"
	.string "Do you want to go through?$"
