SootopolisCity_Gym_1F_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, SootopolisCity_Gym_1F_OnFrame
	map_script MAP_SCRIPT_ON_RESUME, SootopolisCity_Gym_1F_OnResume
	map_script MAP_SCRIPT_ON_LOAD, SootopolisCity_Gym_1F_OnLoad
	map_script MAP_SCRIPT_ON_TRANSITION, SootopolisCity_Gym_1F_OnTransition
	.byte 0

@ Gym trainers count as beaten once the leader is (Crystal/Emerald). Run on the leader's win and on map entry for old saves.
SootopolisCity_Gym_1F_ClearTrainers::
	settrainerflag TRAINER_HG_JUAN
	settrainerflag TRAINER_HG_ANDREA
	settrainerflag TRAINER_HG_CONNIE
	settrainerflag TRAINER_HG_BRIANNA
	settrainerflag TRAINER_HG_BRIDGET
	settrainerflag TRAINER_HG_TIFFANY
	settrainerflag TRAINER_HG_BETHANY
	settrainerflag TRAINER_HG_CRISSY
	settrainerflag TRAINER_HG_OLIVIA
	settrainerflag TRAINER_HG_DAPHNE
	settrainerflag TRAINER_HG_ANNIKA
	return

SootopolisCity_Gym_1F_OnTransition:
	call_if_set FLAG_BADGE_HOENN_RAIN, SootopolisCity_Gym_1F_ClearTrainers
	setvar VAR_ICE_STEP_COUNT, 1
	end

SootopolisCity_Gym_1F_OnResume:
	setstepcallback STEP_CB_SOOTOPOLIS_ICE
	end

SootopolisCity_Gym_1F_OnLoad:
	call SootopolisCity_Gym_1F_EventScript_CheckSetStairMetatiles
	special SetSootopolisGymCrackedIceMetatiles
	end

SootopolisCity_Gym_1F_EventScript_CheckSetStairMetatiles::
	goto_if_lt VAR_ICE_STEP_COUNT, 8, SootopolisCity_Gym_1F_EventScript_StopCheckingStairs  @ all stairs still ice
	goto_if_lt VAR_ICE_STEP_COUNT, 28, SootopolisCity_Gym_1F_EventScript_OpenFirstStairs
	goto_if_lt VAR_ICE_STEP_COUNT, 67, SootopolisCity_Gym_1F_EventScript_OpenFirstAndSecondStairs
	setmetatile 8, 4, 644, FALSE
	setmetatile 8, 5, 644, FALSE
SootopolisCity_Gym_1F_EventScript_OpenFirstAndSecondStairs::
	setmetatile 8, 10, 644, FALSE
	setmetatile 8, 11, 644, FALSE
SootopolisCity_Gym_1F_EventScript_OpenFirstStairs::
	setmetatile 8, 15, 644, FALSE
	setmetatile 8, 16, 644, FALSE
SootopolisCity_Gym_1F_EventScript_StopCheckingStairs::
	return

SootopolisCity_Gym_1F_OnFrame:
	map_script_2 VAR_ICE_STEP_COUNT, 8, SootopolisCity_Gym_1F_EventScript_UnlockFirstStairs
	map_script_2 VAR_ICE_STEP_COUNT, 28, SootopolisCity_Gym_1F_EventScript_UnlockSecondStairs
	map_script_2 VAR_ICE_STEP_COUNT, 67, SootopolisCity_Gym_1F_EventScript_UnlockThirdStairs
	map_script_2 VAR_ICE_STEP_COUNT, 0, SootopolisCity_Gym_1F_EventScript_FallThroughIce
	.2byte 0

SootopolisCity_Gym_1F_EventScript_UnlockFirstStairs::
	addvar VAR_ICE_STEP_COUNT, 1
	delay 40
	playse SE_ICE_STAIRS
	call SootopolisCity_Gym_1F_EventScript_CheckSetStairMetatiles
	special DrawWholeMapView
	end

SootopolisCity_Gym_1F_EventScript_UnlockSecondStairs::
	addvar VAR_ICE_STEP_COUNT, 1
	delay 40
	playse SE_ICE_STAIRS
	call SootopolisCity_Gym_1F_EventScript_CheckSetStairMetatiles
	special DrawWholeMapView
	end

SootopolisCity_Gym_1F_EventScript_UnlockThirdStairs::
	addvar VAR_ICE_STEP_COUNT, 1
	delay 40
	playse SE_ICE_STAIRS
	call SootopolisCity_Gym_1F_EventScript_CheckSetStairMetatiles
	special DrawWholeMapView
	end

SootopolisCity_Gym_1F_EventScript_FallThroughIce::
	lockall
	delay 20
	applymovement OBJ_EVENT_ID_PLAYER, SootopolisCity_Gym_1F_Movement_FallThroughIce
	waitmovement 0
	playse SE_FALL
	delay 60
	warphole MAP_SOOTOPOLIS_CITY_GYM_B1F
	waitstate
	end

SootopolisCity_Gym_1F_Movement_FallThroughIce:
	set_invisible
	step_end

SootopolisCity_Gym_1F_EventScript_Wallace::
	trainerbattle_single TRAINER_HLEADER_WALLACE, SootopolisCity_Gym_1F_Text_WallaceIntro, SootopolisCity_Gym_1F_Text_WallaceDefeat, SootopolisCity_Gym_1F_EventScript_WallaceDefeated, NO_MUSIC
	goto_if_unset FLAG_HOENN_GOT_TM_RAIN, SootopolisCity_Gym_1F_EventScript_GiveTM
	goto_if_set FLAG_HOENN_LEAGUE_CLEARED, HoennRematch_EventScript_Wallace
	msgbox SootopolisCity_Gym_1F_Text_WallacePostBattle, MSGBOX_DEFAULT
	release
	end

SootopolisCity_Gym_1F_EventScript_WallaceDefeated::
	message SootopolisCity_Gym_1F_Text_ReceivedRainBadgeWallace
	waitmessage
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	waitbuttonpress
	msgbox SootopolisCity_Gym_1F_Text_ExplainRainBadgeTakeThis, MSGBOX_DEFAULT
	call SootopolisCity_Gym_1F_ClearTrainers
	setflag FLAG_BADGE_HOENN_RAIN
	goto SootopolisCity_Gym_1F_EventScript_GiveTM
	end

SootopolisCity_Gym_1F_EventScript_GiveTM::
	giveitem ITEM_TM03_WATER_PULSE
	goto_if_eq VAR_RESULT, FALSE, SootopolisCity_Gym_1F_EventScript_TMBagFull
	msgbox SootopolisCity_Gym_1F_Text_ExplainWaterPulse, MSGBOX_DEFAULT
	setflag FLAG_HOENN_GOT_TM_RAIN
	release
	end

SootopolisCity_Gym_1F_EventScript_TMBagFull::
	release
	end

SootopolisCity_Gym_1F_EventScript_GymGuide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE_HOENN_RAIN, SootopolisCity_Gym_1F_EventScript_GymGuidePostVictory
	msgbox SootopolisCity_Gym_1F_Text_GymGuideAdvice, MSGBOX_DEFAULT
	release
	end

SootopolisCity_Gym_1F_EventScript_GymGuidePostVictory::
	msgbox SootopolisCity_Gym_1F_Text_GymGuidePostVictory, MSGBOX_DEFAULT
	release
	end

SootopolisCity_Gym_1F_EventScript_GymStatue::
	lockall
	goto_if_set FLAG_BADGE_HOENN_RAIN, SootopolisCity_Gym_1F_EventScript_GymStatueCertified
	msgbox SootopolisCity_Gym_1F_Text_GymStatue, MSGBOX_DEFAULT
	releaseall
	end

SootopolisCity_Gym_1F_EventScript_GymStatueCertified::
	msgbox SootopolisCity_Gym_1F_Text_GymStatueWallaceCertified, MSGBOX_DEFAULT
	releaseall
	end

SootopolisCity_Gym_1F_EventScript_Juan::
	trainerbattle_single TRAINER_HG_JUAN, SootopolisCity_Gym_1F_Text_JuanIntro, SootopolisCity_Gym_1F_Text_JuanDefeat
	msgbox SootopolisCity_Gym_1F_Text_JuanPostBattle, MSGBOX_AUTOCLOSE
	end


SootopolisCity_Gym_1F_Text_WallaceIntro:
	.string "Allow me to formally introduce\n"
	.string "myself.\p"
	.string "I am WALLACE.\n"
	.string "The GYM LEADER of SOOTOPOLIS.\p"
	.string "There's something about you...\n"
	.string "A difference in your demeanor.\p"
	.string "Now, show me. Show me the power you\n"
	.string "wield with your POKéMON.\p"
	.string "And I, in turn, shall present you\n"
	.string "with a performance of illusions in\l"
	.string "water by me and my POKéMON!$"

SootopolisCity_Gym_1F_Text_WallaceDefeat:
	.string "Bravo.\p"
	.string "I realize now your authenticity and\n"
	.string "magnificence as a POKéMON TRAINER.\p"
	.string "I find much joy in having met you\n"
	.string "and your POKéMON.\p"
	.string "You have proven yourself worthy of\n"
	.string "the RAIN BADGE. Accept it.$"

SootopolisCity_Gym_1F_Text_WallacePostBattle:
	.string "WALLACE: Wonderful!\n"
	.string "Your battle was a work of art.\p"
	.string "The TRAINERS who have gathered all\n"
	.string "the GYM BADGES of HOENN should make\l"
	.string "way to the ultimate destination.\p"
	.string "The POKéMON LEAGUE.\p"
	.string "Travel to the easternmost reaches\n"
	.string "of HOENN, to the island EVER GRANDE.\p"
	.string "There, you shall find the POKéMON\n"
	.string "LEAGUE.$"

SootopolisCity_Gym_1F_Text_ReceivedRainBadgeWallace:
	.string "{PLAYER} received the RAIN BADGE\n"
	.string "from WALLACE.$"

SootopolisCity_Gym_1F_Text_ExplainRainBadgeTakeThis:
	.string "The RAIN BADGE is yours. Wear it\n"
	.string "with the grace you showed here.\p"
	.string "And, so that you never forget the\n"
	.string "battle we shared, take this...$"

SootopolisCity_Gym_1F_Text_ExplainWaterPulse:
	.string "The TECHNICAL MACHINE I handed you\n"
	.string "contains WATER PULSE.\p"
	.string "In use, it will occasionally confuse\n"
	.string "the target with ultrasonic waves.\p"
	.string "... ... ... ... ... ...$"

SootopolisCity_Gym_1F_Text_GymGuideAdvice:
	.string "Yo! CHAMP-in-making! I can't\n"
	.string "believe how far you've come!\p"
	.string "Are you ready to finish this out?\p"
	.string "SOOTOPOLIS's GYM LEADER WALLACE is\n"
	.string "a master of WATER-type POKéMON\l"
	.string "and all things beautiful.\p"
	.string "You've battled WATER-types before,\n"
	.string "but WALLACE is on another level.\p"
	.string "Watching WALLACE fight, there's a\n"
	.string "grace that few other trainers\l"
	.string "possess.\p"
	.string "Many believe him to be as strong\n"
	.string "as those in the ELITE FOUR.\p"
	.string "Some even say...\n"
	.string "Ah, it doesn't matter.\p"
	.string "{PLAYER}!\n"
	.string "I know you can do this!$"

SootopolisCity_Gym_1F_Text_GymGuidePostVictory:
	.string "Yow! You've beaten WALLACE, who\n"
	.string "is supposedly the best in HOENN!\p"
	.string "{PLAYER}! It's been an honor!\p"
	.string "It's time for you to take on the\n"
	.string "POKéMON LEAGUE challenge!\p"
	.string "I can't come with you, but just\n"
	.string "know I'll be rooting for you!$"

SootopolisCity_Gym_1F_Text_GymStatue:
	.string "SOOTOPOLIS CITY POKéMON GYM$"

SootopolisCity_Gym_1F_Text_GymStatueWallaceCertified:
	.string "SOOTOPOLIS CITY POKéMON GYM\p"
	.string "WALLACE'S CERTIFIED TRAINERS:\n"
	.string "{PLAYER}$"

SootopolisCity_Gym_1F_Text_JuanIntro:
	.string "Let me ask you.\n"
	.string "Did you know?\l"
	.string "Ah, I should not be so coy.\p"
	.string "It was I who taught WALLACE\n"
	.string "everything there is to know about\l"
	.string "POKéMON.\p"
	.string "I stand in his GYM to test those\n"
	.string "who would face him.\p"
	.string "Ah, but enough chatter.\n"
	.string "Let us begin our match, shall we?\p"
	.string "Please, you shall bear witness to\n"
	.string "our artistry.\p"
	.string "A grand illusion of water sculpted\n"
	.string "by POKéMON and myself!$"

SootopolisCity_Gym_1F_Text_JuanDefeat:
	.string "Ahahaha, excellent!\n"
	.string "Very well, you are the winner.\p"
	.string "From you, I sense the brilliant shine\n"
	.string "of skill that will overcome all.\p"
	.string "Go on. WALLACE awaits you.$"

SootopolisCity_Gym_1F_Text_JuanPostBattle:
	.string "WALLACE has surpassed his teacher.\p"
	.string "Go on to him, and show him an\n"
	.string "elegant battle.$"

