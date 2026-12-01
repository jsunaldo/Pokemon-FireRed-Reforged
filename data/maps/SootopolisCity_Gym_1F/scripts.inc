SootopolisCity_Gym_1F_MapScripts::
	.byte 0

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
	msgbox SootopolisCity_Gym_1F_Text_ExplainRainBadgeTakeThis, MSGBOX_DEFAULT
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
	.string "Having the RAIN BADGE shall assure\n"
	.string "you the full obedience of all your\l"
	.string "POKéMON to your every command.\p"
	.string "The RAIN BADGE also allows the use\n"
	.string "of the ASCENDER to scale walls of\l"
	.string "cascading water.\p"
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

