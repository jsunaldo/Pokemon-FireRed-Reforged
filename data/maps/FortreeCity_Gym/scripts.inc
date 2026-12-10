FortreeCity_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, FortreeCity_Gym_OnTransition
	map_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, FortreeCity_Gym_OnWarp
	.byte 0

@ Gym trainers count as beaten once the leader is (Crystal/Emerald). Run on the leader's win and on map entry for old saves.
FortreeCity_Gym_ClearTrainers::
	settrainerflag TRAINER_HG_JARED
	settrainerflag TRAINER_HG_FLINT
	settrainerflag TRAINER_HG_ASHLEY
	settrainerflag TRAINER_HG_EDWARDO
	settrainerflag TRAINER_HG_HUMBERTO
	settrainerflag TRAINER_HG_DARIUS
	return

FortreeCity_Gym_OnTransition:
	call_if_set FLAG_BADGE_HOENN_FEATHER, FortreeCity_Gym_ClearTrainers
	special RotatingGate_InitPuzzle
	end

FortreeCity_Gym_OnWarp:
	map_script_2 VAR_TEMP_0, VAR_TEMP_0, FortreeCity_Gym_EventScript_InitRotatingGates
	.2byte 0

@ NOTE: this rotating gate puzzle makes use of VAR_TEMP_0 - VAR_TEMP_3
FortreeCity_Gym_EventScript_InitRotatingGates::
	special RotatingGate_InitPuzzleAndGraphics
	end

FortreeCity_Gym_EventScript_Winona::
	trainerbattle_single TRAINER_HLEADER_WINONA, FortreeCity_Gym_Text_WinonaIntro, FortreeCity_Gym_Text_WinonaDefeat, FortreeCity_Gym_EventScript_WinonaDefeated, NO_MUSIC
	goto_if_unset FLAG_HOENN_GOT_TM_FEATHER, FortreeCity_Gym_EventScript_GiveTM
	goto_if_set FLAG_HOENN_LEAGUE_CLEARED, FortreeCity_Gym_EventScript_WinonaPostLeague
	msgbox FortreeCity_Gym_Text_WinonaPostBattle, MSGBOX_DEFAULT
	release
	end

FortreeCity_Gym_EventScript_WinonaPostLeague::
	goto_if_unset FLAG_HR2_WINONA_REMATCH_WON, HoennRematch_EventScript_Winona
	goto_if_unset FLAG_HR2_GOT_WINONA_EGG, FortreeCity_Gym_EventScript_GiveRematchReward
	goto HoennRematch_EventScript_Winona
	end

FortreeCity_Gym_EventScript_WinonaDefeated::
	message FortreeCity_Gym_Text_ReceivedFeatherBadge
	waitmessage
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	waitbuttonpress
	msgbox FortreeCity_Gym_Text_ExplainFeatherBadgeTakeThis, MSGBOX_DEFAULT
	call FortreeCity_Gym_ClearTrainers
	setflag FLAG_BADGE_HOENN_FEATHER
	goto FortreeCity_Gym_EventScript_GiveTM
	end

FortreeCity_Gym_EventScript_GiveTM::
	giveitem ITEM_TM40_AERIAL_ACE
	goto_if_eq VAR_RESULT, FALSE, FortreeCity_Gym_EventScript_TMBagFull
	msgbox FortreeCity_Gym_Text_ExplainAerialAce, MSGBOX_DEFAULT
	setflag FLAG_HOENN_GOT_TM_FEATHER
	release
	end

FortreeCity_Gym_EventScript_TMBagFull::
	release
	end

FortreeCity_Gym_EventScript_GymGuide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE_HOENN_FEATHER, FortreeCity_Gym_EventScript_GymGuidePostVictory
	msgbox FortreeCity_Gym_Text_GymGuideAdvice, MSGBOX_DEFAULT
	release
	end

FortreeCity_Gym_EventScript_GymGuidePostVictory::
	msgbox FortreeCity_Gym_Text_GymGuidePostVictory, MSGBOX_DEFAULT
	release
	end

FortreeCity_Gym_EventScript_GymStatue::
	lockall
	goto_if_set FLAG_BADGE_HOENN_FEATHER, FortreeCity_Gym_EventScript_GymStatueCertified
	msgbox FortreeCity_Gym_Text_GymStatue, MSGBOX_DEFAULT
	releaseall
	end

FortreeCity_Gym_EventScript_GymStatueCertified::
	msgbox FortreeCity_Gym_Text_GymStatueCertified, MSGBOX_DEFAULT
	releaseall
	end


FortreeCity_Gym_EventScript_Jared::
	trainerbattle_single TRAINER_HG_JARED, FortreeCity_Gym_Text_JaredIntro, FortreeCity_Gym_Text_JaredDefeat
	msgbox FortreeCity_Gym_Text_JaredPostBattle, MSGBOX_AUTOCLOSE
	end
FortreeCity_Gym_EventScript_Flint::
	trainerbattle_single TRAINER_HG_FLINT, FortreeCity_Gym_Text_FlintIntro, FortreeCity_Gym_Text_FlintDefeat
	msgbox FortreeCity_Gym_Text_FlintPostBattle, MSGBOX_AUTOCLOSE
	end
FortreeCity_Gym_EventScript_Ashley::
	trainerbattle_single TRAINER_HG_ASHLEY, FortreeCity_Gym_Text_AshleyIntro, FortreeCity_Gym_Text_AshleyDefeat
	msgbox FortreeCity_Gym_Text_AshleyPostBattle, MSGBOX_AUTOCLOSE
	end
FortreeCity_Gym_EventScript_Edwardo::
	trainerbattle_single TRAINER_HG_EDWARDO, FortreeCity_Gym_Text_EdwardoIntro, FortreeCity_Gym_Text_EdwardoDefeat
	msgbox FortreeCity_Gym_Text_EdwardoPostBattle, MSGBOX_AUTOCLOSE
	end
FortreeCity_Gym_EventScript_Humberto::
	trainerbattle_single TRAINER_HG_HUMBERTO, FortreeCity_Gym_Text_HumbertoIntro, FortreeCity_Gym_Text_HumbertoDefeat
	msgbox FortreeCity_Gym_Text_HumbertoPostBattle, MSGBOX_AUTOCLOSE
	end
FortreeCity_Gym_EventScript_Darius::
	trainerbattle_single TRAINER_HG_DARIUS, FortreeCity_Gym_Text_DariusIntro, FortreeCity_Gym_Text_DariusDefeat
	msgbox FortreeCity_Gym_Text_DariusPostBattle, MSGBOX_AUTOCLOSE
	end
FortreeCity_Gym_Text_JaredIntro:
	.string "Behold the elegant battle style of\n"
	.string "BIRD POKéMON!$"
FortreeCity_Gym_Text_JaredDefeat:
	.string "You...\n"
	.string "You're strong...$"
FortreeCity_Gym_Text_JaredPostBattle:
	.string "A TRAINER has to be smart to keep\n"
	.string "up with unexpected turns of events.\p"
	.string "Do you have the smarts to get to\n"
	.string "our LEADER?$"
FortreeCity_Gym_Text_FlintIntro:
	.string "There's no need for WINONA, our GYM\n"
	.string "LEADER, to deal with you!\p"
	.string "I'm plenty good enough for you!$"
FortreeCity_Gym_Text_FlintDefeat:
	.string "WINONA, I...\n"
	.string "I lost!$"
FortreeCity_Gym_Text_FlintPostBattle:
	.string "WINONA is cute and she's strong.\n"
	.string "She's the ultimate LEADER!\p"
	.string "Blush...$"
FortreeCity_Gym_Text_AshleyIntro:
	.string "WINONA taught me personally!\n"
	.string "You can't beat me easily!$"
FortreeCity_Gym_Text_AshleyDefeat:
	.string "I was beaten...$"
FortreeCity_Gym_Text_AshleyPostBattle:
	.string "Thanks to WINONA, the people of\n"
	.string "FORTREE can live without fear.$"
FortreeCity_Gym_Text_EdwardoIntro:
	.string "The lovers of BIRD POKéMON aspire\n"
	.string "to join this GYM.\p"
	.string "As a member of the FORTREE GYM,\n"
	.string "I'm not allowed to lose!$"
FortreeCity_Gym_Text_EdwardoDefeat:
	.string "It was too much of a load for me\n"
	.string "to bear...$"
FortreeCity_Gym_Text_EdwardoPostBattle:
	.string "The world is huge, and there are\n"
	.string "countless tough TRAINERS.\p"
	.string "I'm going to keep training and make\n"
	.string "myself even stronger.$"
FortreeCity_Gym_Text_HumbertoIntro:
	.string "When WINONA takes to battle, her\n"
	.string "face shines with beautiful\l"
	.string "determination...\p"
	.string "I'm not letting you witness that\n"
	.string "lovely sight!$"
FortreeCity_Gym_Text_HumbertoDefeat:
	.string "Urk!\n"
	.string "I couldn't stop you.$"
FortreeCity_Gym_Text_HumbertoPostBattle:
	.string "You'd better watch it! Don't get\n"
	.string "distracted staring at WINONA or\l"
	.string "you'll go crashing down in a heap!$"
FortreeCity_Gym_Text_DariusIntro:
	.string "You'd better know that there are all\n"
	.string "sorts of FLYING-type POKéMON.\p"
	.string "You do know that, right?$"
FortreeCity_Gym_Text_DariusDefeat:
	.string "You seem to know your stuff!$"
FortreeCity_Gym_Text_DariusPostBattle:
	.string "Sure, you beat me all right. But\n"
	.string "you'd better watch it! Our LEADER\l"
	.string "WINONA's POKéMON are all business.$"

FortreeCity_Gym_Text_WinonaIntro:
	.string "I am WINONA. I am the LEADER of\n"
	.string "the FORTREE POKéMON GYM.\p"
	.string "I am one with FLYING POKéMON\n"
	.string "and have soared the skies...\p"
	.string "However grueling the battle, we have\n"
	.string "triumphed with grace...\p"
	.string "Witness the elegant choreography\n"
	.string "of FLYING POKéMON and I!$"

FortreeCity_Gym_Text_WinonaDefeat:
	.string "Never before have I seen a TRAINER\n"
	.string "command POKéMON with more grace\l"
	.string "than I...\p"
	.string "In recognition of your prowess,\n"
	.string "I present to you this GYM BADGE.$"

FortreeCity_Gym_Text_WinonaPostBattle:
	.string "Though I fell to you, I will remain\n"
	.string "devoted to FLYING POKéMON.$"

FortreeCity_Gym_Text_ReceivedFeatherBadge:
	.string "{PLAYER} received the FEATHER\n"
	.string "BADGE from WINONA.$"

FortreeCity_Gym_Text_ExplainFeatherBadgeTakeThis:
	.string "The FEATHER BADGE is yours. You\n"
	.string "and your POKéMON soared today.\p"
	.string "And this...\n"
	.string "This is a gift from me.$"

FortreeCity_Gym_Text_ExplainAerialAce:
	.string "TM40 contains AERIAL ACE.\p"
	.string "Its speed... No POKéMON should be\n"
	.string "able to avoid it.\p"
	.string "... ... ... ... ... ...$"

FortreeCity_Gym_Text_GymGuideAdvice:
	.string "Yo, how's it going, KANTO\n"
	.string "CHAMPION {PLAYER}?\p"
	.string "FORTREE GYM LEADER WINONA is\n"
	.string "a master of FLYING-type POKéMON.\p"
	.string "Nearly all of her team has\n"
	.string "a different partner type!\p"
	.string "Her GRASS-type flier carries\n"
	.string "EARTHQUAKE, so ELECTRIC and ROCK\l"
	.string "types beware!\p"
	.string "Watch out for her ace, too.\p"
	.string "It might look cute, but when\n"
	.string "that thing sets up...\p"
	.string "Ah, who am I kidding? You got this!$"

FortreeCity_Gym_Text_GymGuidePostVictory:
	.string "You did it!\n"
	.string "You've achieved liftoff!$"

FortreeCity_Gym_Text_GymStatue:
	.string "FORTREE CITY POKéMON GYM$"

FortreeCity_Gym_Text_GymStatueCertified:
	.string "FORTREE CITY POKéMON GYM\p"
	.string "WINONA'S CERTIFIED TRAINERS:\n"
	.string "{PLAYER}$"

FortreeCity_Gym_EventScript_GiveRematchReward::
	msgbox FortreeCity_Gym_Text_WinonaGiveRematchReward, MSGBOX_DEFAULT
	getpartysize
	goto_if_eq VAR_RESULT, PARTY_SIZE, FortreeCity_Gym_EventScript_NoRoom
	playfanfare MUS_OBTAIN_ITEM
	message LavaridgeTown_Text_ReceivedTheEgg
	waitfanfare
	waitbuttonpress
	giveegg SPECIES_TOGEPI
	msgbox FortreeCity_Gym_Text_GaveReward, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_HR2_GOT_WINONA_EGG
	release
	end

FortreeCity_Gym_EventScript_NoRoom::
	msgbox FortreeCity_Gym_Text_NoRoomForReward, MSGBOX_DEFAULT
	closemessage
	release
	end

FortreeCity_Gym_Text_WinonaGiveRematchReward:
	.string "Your performance in battle was\n"
	.string "truly breathtaking, {PLAYER}.\p"
	.string "To honor your graceful strength, I\n"
	.string "wish to present you with a most\l"
	.string "cherished gift.$"

FortreeCity_Gym_Text_NoRoomForReward:
	.string "Ah, it seems your party is full.\n"
	.string "Clear some space, and I shall keep\l"
	.string "this EGG safe for you until then.$"

FortreeCity_Gym_Text_GaveReward:
	.string "Please accept this TOGEPI EGG.\p"
	.string "It embodies the hope and wonder of\n"
	.string "new beginnings and the sky's\l"
	.string "limitless potential.$"
