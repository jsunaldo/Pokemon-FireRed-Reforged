MauvilleCity_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, MauvilleCity_Gym_OnLoad
	map_script MAP_SCRIPT_ON_TRANSITION, MauvilleCity_Gym_OnTransition
	.byte 0

@ Gym trainers count as beaten once the leader is (Crystal/Emerald). Run on the leader's win and on map entry for old saves.
MauvilleCity_Gym_ClearTrainers::
	settrainerflag TRAINER_HG_SHAWN
	settrainerflag TRAINER_HG_VIVIAN
	settrainerflag TRAINER_HG_BEN
	settrainerflag TRAINER_HG_KIRK
	settrainerflag TRAINER_HG_ANGELO
	return

MauvilleCity_Gym_OnTransition::
	call_if_set FLAG_BADGE_HOENN_DYNAMO, MauvilleCity_Gym_ClearTrainers
	end

MauvilleCity_Gym_EventScript_Wattson::
	trainerbattle_single TRAINER_HLEADER_WATTSON, MauvilleCity_Gym_Text_WattsonIntro, MauvilleCity_Gym_Text_WattsonDefeat, MauvilleCity_Gym_EventScript_WattsonDefeated, NO_MUSIC
	goto_if_unset FLAG_HOENN_GOT_TM_DYNAMO, MauvilleCity_Gym_EventScript_GiveTM
	goto_if_set FLAG_HOENN_LEAGUE_CLEARED, HoennRematch_EventScript_Wattson
	msgbox MauvilleCity_Gym_Text_WattsonPostBattle, MSGBOX_DEFAULT
	release
	end

MauvilleCity_Gym_EventScript_WattsonDefeated::
	message MauvilleCity_Gym_Text_ReceivedDynamoBadge
	waitmessage
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	waitbuttonpress
	msgbox MauvilleCity_Gym_Text_ExplainDynamoBadgeTakeThis, MSGBOX_DEFAULT
	call MauvilleCity_Gym_ClearTrainers
	setflag FLAG_BADGE_HOENN_DYNAMO
	special MauvilleGymDeactivatePuzzle
	special DrawWholeMapView
	playse SE_UNLOCK
	goto MauvilleCity_Gym_EventScript_GiveTM
	end

MauvilleCity_Gym_EventScript_GiveTM::
	giveitem ITEM_TM34_SHOCK_WAVE
	goto_if_eq VAR_RESULT, FALSE, MauvilleCity_Gym_EventScript_TMBagFull
	msgbox MauvilleCity_Gym_Text_ExplainShockWave, MSGBOX_DEFAULT
	setflag FLAG_HOENN_GOT_TM_DYNAMO
	release
	end

MauvilleCity_Gym_EventScript_TMBagFull::
	release
	end

MauvilleCity_Gym_EventScript_GymGuide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE_HOENN_DYNAMO, MauvilleCity_Gym_EventScript_GymGuidePostVictory
	msgbox MauvilleCity_Gym_Text_GymGuideAdvice, MSGBOX_DEFAULT
	release
	end

MauvilleCity_Gym_EventScript_GymGuidePostVictory::
	msgbox MauvilleCity_Gym_Text_GymGuidePostVictory, MSGBOX_DEFAULT
	release
	end

MauvilleCity_Gym_EventScript_GymStatue::
	lockall
	goto_if_set FLAG_BADGE_HOENN_DYNAMO, MauvilleCity_Gym_EventScript_GymStatueCertified
	msgbox MauvilleCity_Gym_Text_GymStatue, MSGBOX_DEFAULT
	releaseall
	end

MauvilleCity_Gym_EventScript_GymStatueCertified::
	msgbox MauvilleCity_Gym_Text_GymStatueCertified, MSGBOX_DEFAULT
	releaseall
	end

MauvilleCity_Gym_OnLoad:
	goto_if_set FLAG_BADGE_HOENN_DYNAMO, MauvilleCity_Gym_EventScript_DeactivatePuzzle
	goto_if_eq VAR_HGYM_STATE, 1, MauvilleCity_Gym_EventScript_Switch1Pressed
	goto_if_eq VAR_HGYM_STATE, 2, MauvilleCity_Gym_EventScript_Switch2Pressed
	goto_if_eq VAR_HGYM_STATE, 3, MauvilleCity_Gym_EventScript_Switch3Pressed
	goto_if_eq VAR_HGYM_STATE, 4, MauvilleCity_Gym_EventScript_Switch4Pressed
	goto MauvilleCity_Gym_EventScript_UpdateBarriers
	end

MauvilleCity_Gym_EventScript_UpdateBarriers::
	goto_if_set FLAG_HGYM_MAUVILLE_ALT, MauvilleCity_Gym_EventScript_SetAltBarriers
	end

MauvilleCity_Gym_EventScript_SetAltBarriers::
	setmetatile 3, 11, 709, TRUE
	setmetatile 3, 12, 710, TRUE
	setmetatile 3, 13, 695, TRUE
	setmetatile 4, 10, 705, FALSE
	setmetatile 5, 10, 706, FALSE
	setmetatile 4, 11, 707, TRUE
	setmetatile 5, 11, 708, TRUE
	setmetatile 7, 10, 705, FALSE
	setmetatile 8, 10, 706, FALSE
	setmetatile 7, 11, 707, TRUE
	setmetatile 8, 11, 708, TRUE
	setmetatile 4, 13, 699, FALSE
	setmetatile 5, 13, 702, FALSE
	setmetatile 4, 14, 703, FALSE
	setmetatile 5, 14, 704, FALSE
	setmetatile 1, 10, 699, FALSE
	setmetatile 2, 10, 702, FALSE
	setmetatile 1, 11, 703, FALSE
	setmetatile 2, 11, 704, FALSE
	setmetatile 6, 8, 700, TRUE
	setmetatile 6, 9, 659, FALSE
	setmetatile 6, 10, 696, FALSE
	setmetatile 4, 6, 699, FALSE
	setmetatile 5, 6, 702, FALSE
	setmetatile 4, 7, 703, FALSE
	setmetatile 5, 7, 704, FALSE
	end

MauvilleCity_Gym_EventScript_Switch1Pressed::
	setvar VAR_0x8004, 0
	special MauvilleGymPressSwitch
	goto MauvilleCity_Gym_EventScript_UpdateBarriers
	end

MauvilleCity_Gym_EventScript_Switch2Pressed::
	setvar VAR_0x8004, 1
	special MauvilleGymPressSwitch
	goto MauvilleCity_Gym_EventScript_UpdateBarriers
	end

MauvilleCity_Gym_EventScript_Switch3Pressed::
	setvar VAR_0x8004, 2
	special MauvilleGymPressSwitch
	goto MauvilleCity_Gym_EventScript_UpdateBarriers
	end

MauvilleCity_Gym_EventScript_Switch4Pressed::
	setvar VAR_0x8004, 3
	special MauvilleGymPressSwitch
	goto MauvilleCity_Gym_EventScript_UpdateBarriers
	end

MauvilleCity_Gym_EventScript_DeactivatePuzzle::
	special MauvilleGymDeactivatePuzzle
	end

MauvilleCity_Gym_EventScript_Switch1::
	lockall
	goto_if_set FLAG_BADGE_HOENN_DYNAMO, MauvilleCity_Gym_EventScript_SwitchDoNothing
	goto_if_eq VAR_HGYM_STATE, 1, MauvilleCity_Gym_EventScript_SwitchDoNothing
	setvar VAR_HGYM_STATE, 1
	setvar VAR_0x8004, 0
	goto MauvilleCity_Gym_EventScript_PressFloorSwitch
	end

MauvilleCity_Gym_EventScript_Switch2::
	lockall
	goto_if_set FLAG_BADGE_HOENN_DYNAMO, MauvilleCity_Gym_EventScript_SwitchDoNothing
	goto_if_eq VAR_HGYM_STATE, 2, MauvilleCity_Gym_EventScript_SwitchDoNothing
	setvar VAR_HGYM_STATE, 2
	setvar VAR_0x8004, 1
	goto MauvilleCity_Gym_EventScript_PressFloorSwitch
	end

MauvilleCity_Gym_EventScript_Switch3::
	lockall
	goto_if_set FLAG_BADGE_HOENN_DYNAMO, MauvilleCity_Gym_EventScript_SwitchDoNothing
	goto_if_eq VAR_HGYM_STATE, 3, MauvilleCity_Gym_EventScript_SwitchDoNothing
	setvar VAR_HGYM_STATE, 3
	setvar VAR_0x8004, 2
	goto MauvilleCity_Gym_EventScript_PressFloorSwitch
	end

MauvilleCity_Gym_EventScript_Switch4::
	lockall
	goto_if_set FLAG_BADGE_HOENN_DYNAMO, MauvilleCity_Gym_EventScript_SwitchDoNothing
	goto_if_eq VAR_HGYM_STATE, 4, MauvilleCity_Gym_EventScript_SwitchDoNothing
	setvar VAR_HGYM_STATE, 4
	setvar VAR_0x8004, 3
	goto MauvilleCity_Gym_EventScript_PressFloorSwitch
	end

MauvilleCity_Gym_EventScript_PressFloorSwitch::
	special MauvilleGymSetDefaultBarriers
	special MauvilleGymPressSwitch
	special DrawWholeMapView
	playse SE_UNLOCK
	goto_if_set FLAG_HGYM_MAUVILLE_ALT, MauvilleCity_Gym_EventScript_ClearBarriersAltState
	goto_if_unset FLAG_HGYM_MAUVILLE_ALT, MauvilleCity_Gym_EventScript_SetBarriersAltState
	releaseall
	end

MauvilleCity_Gym_EventScript_SwitchDoNothing::
	releaseall
	end

MauvilleCity_Gym_EventScript_SetBarriersAltState::
	setflag FLAG_HGYM_MAUVILLE_ALT
	releaseall
	end

MauvilleCity_Gym_EventScript_ClearBarriersAltState::
	clearflag FLAG_HGYM_MAUVILLE_ALT
	releaseall
	end

MauvilleCity_Gym_EventScript_Shawn::
	trainerbattle_single TRAINER_HG_SHAWN, MauvilleCity_Gym_Text_ShawnIntro, MauvilleCity_Gym_Text_ShawnDefeat
	msgbox MauvilleCity_Gym_Text_ShawnPostBattle, MSGBOX_AUTOCLOSE
	end
MauvilleCity_Gym_EventScript_Vivian::
	trainerbattle_single TRAINER_HG_VIVIAN, MauvilleCity_Gym_Text_VivianIntro, MauvilleCity_Gym_Text_VivianDefeat
	msgbox MauvilleCity_Gym_Text_VivianPostBattle, MSGBOX_AUTOCLOSE
	end
MauvilleCity_Gym_EventScript_Ben::
	trainerbattle_single TRAINER_HG_BEN, MauvilleCity_Gym_Text_BenIntro, MauvilleCity_Gym_Text_BenDefeat
	msgbox MauvilleCity_Gym_Text_BenPostBattle, MSGBOX_AUTOCLOSE
	end
MauvilleCity_Gym_EventScript_Kirk::
	trainerbattle_single TRAINER_HG_KIRK, MauvilleCity_Gym_Text_KirkIntro, MauvilleCity_Gym_Text_KirkDefeat
	msgbox MauvilleCity_Gym_Text_KirkPostBattle, MSGBOX_AUTOCLOSE
	end
MauvilleCity_Gym_EventScript_Angelo::
	trainerbattle_single TRAINER_HG_ANGELO, MauvilleCity_Gym_Text_AngeloIntro, MauvilleCity_Gym_Text_AngeloDefeat
	msgbox MauvilleCity_Gym_Text_AngeloPostBattle, MSGBOX_AUTOCLOSE
	end
MauvilleCity_Gym_Text_ShawnIntro:
	.string "I trained under WATTSON!\n"
	.string "There ain't no way I'll lose easily!$"
MauvilleCity_Gym_Text_ShawnDefeat:
	.string "Unplugged and turned off...$"
MauvilleCity_Gym_Text_ShawnPostBattle:
	.string "WATTSON, our GYM LEADER, has been\n"
	.string "around for a long, long time.\p"
	.string "He was battling even before you were\n"
	.string "born, that tough coot.$"
MauvilleCity_Gym_Text_VivianIntro:
	.string "With my charm and my POKéMON's\n"
	.string "moves, you'll be shocked!$"
MauvilleCity_Gym_Text_VivianDefeat:
	.string "I'm shocked by your power!$"
MauvilleCity_Gym_Text_VivianPostBattle:
	.string "I've heard that MAUVILLE was\n"
	.string "founded by WATTSON.\p"
	.string "He was a TRAINER long before we\n"
	.string "became TRAINERS.\l"
	.string "He must know all sorts of things!$"
MauvilleCity_Gym_Text_BenIntro:
	.string "This GYM's got puzzles!\n"
	.string "Isn't it fun?$"
MauvilleCity_Gym_Text_BenDefeat:
	.string "It's no fun to lose...$"
MauvilleCity_Gym_Text_BenPostBattle:
	.string "WATTSON says he likes setting up\n"
	.string "little traps with switches.$"
MauvilleCity_Gym_Text_KirkIntro:
	.string "My electric soul, it'll shatter your\n"
	.string "dreams whole, whoa-yeahah!$"
MauvilleCity_Gym_Text_KirkDefeat:
	.string "That was plugged in, amped up,\n"
	.string "over-driven electric, man!$"
MauvilleCity_Gym_Text_KirkPostBattle:
	.string "POKéMON and rock, it's all about\n"
	.string "heart, whoa-yeah!$"
MauvilleCity_Gym_Text_AngeloIntro:
	.string "I love shiny things!$"
MauvilleCity_Gym_Text_AngeloDefeat:
	.string "Oh...\n"
	.string "My eyes are frazzled...$"
MauvilleCity_Gym_Text_AngeloPostBattle:
	.string "MAUVILLE GYM's WATTSON has a shiny\n"
	.string "forehead. It makes me happy!$"

MauvilleCity_Gym_Text_WattsonIntro:
	.string "I've given up on my plans to\n"
	.string "convert the city, I have.\p"
	.string "And so, I put my time into making\n"
	.string "door traps in my GYM.\p"
	.string "Oh? Now, what are you doing here?\p"
	.string "What's that? You say you've gotten\n"
	.string "past all my rigged doors?\p"
	.string "Wahahahah!\n"
	.string "Now, that is amusing!\p"
	.string "Then, I, WATTSON, the LEADER of\n"
	.string "MAUVILLE GYM, shall electrify you!$"

MauvilleCity_Gym_Text_WattsonDefeat:
	.string "Wahahahah!\n"
	.string "Fine, I lost!\p"
	.string "You ended up giving me a thrill!\n"
	.string "Take this BADGE!$"

MauvilleCity_Gym_Text_WattsonPostBattle:
	.string "I swell with optimism, seeing a\n"
	.string "promising young TRAINER like you!$"

MauvilleCity_Gym_Text_ReceivedDynamoBadge:
	.string "{PLAYER} received the DYNAMO\n"
	.string "BADGE from WATTSON.$"

MauvilleCity_Gym_Text_ExplainDynamoBadgeTakeThis:
	.string "Wahahahah! The DYNAMO BADGE is\n"
	.string "yours. You earned it!\p"
	.string "Hmm...\n"
	.string "You should take this, too!$"

MauvilleCity_Gym_Text_ExplainShockWave:
	.string "That TM34 there contains SHOCK WAVE.\p"
	.string "It's a trustworthy move that never\n"
	.string "misses! You can count on it!\p"
	.string "... ... ... ... ... ...$"

MauvilleCity_Gym_Text_GymGuideAdvice:
	.string "Hey, how's it going, KANTO\n"
	.string "CHAMPION?\p"
	.string "WATTSON, the LEADER of MAUVILLE\n"
	.string "GYM, uses ELECTRIC-type POKéMON.\p"
	.string "GROUND-types are your best bet\n"
	.string "to beat him, but be careful!\p"
	.string "WATTSON is very mindful of\n"
	.string "this weakness.\p"
	.string "It's rumored that he even bred a\n"
	.string "POKéMON to learn a magic\l"
	.string "WATER-move.\p"
	.string "Come to think of it, GRASS-type\n"
	.string "might be really useful for this\l"
	.string "fight!\p"
	.string "Listen! You can do this!$"

MauvilleCity_Gym_Text_GymGuidePostVictory:
	.string "Whoa, you're electrifying!\n"
	.string "You've powered the door open!$"

MauvilleCity_Gym_Text_GymStatue:
	.string "MAUVILLE CITY POKéMON GYM$"

MauvilleCity_Gym_Text_GymStatueCertified:
	.string "MAUVILLE CITY POKéMON GYM\p"
	.string "WATTSON'S CERTIFIED TRAINERS:\n"
	.string "{PLAYER}$"

