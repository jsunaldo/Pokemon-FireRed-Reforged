@ v3 Hoenn leader rematch tier (branch v3-hoenn-side). After FLAG_HOENN_LEAGUE_CLEARED each Hoenn leader offers a rematch with the same EL
@ team (own trainer id TRAINER_HREMATCH_*, own defeated flag) with the ace at the level cap. Winning sets FLAG_TIER_HOENN_n_G123 (2 trainer-card pips;
@ Hoenn has a single rematch tier, so it fills both pips). The fight can be repeated: the defeated flag is cleared before each battle.

HoennRematch_EventScript_Roxanne::
	msgbox HoennRematch_Text_RoxanneAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HoennRematch_EventScript_RoxanneNo
	cleartrainerflag TRAINER_HREMATCH_ROXANNE
	trainerbattle_single TRAINER_HREMATCH_ROXANNE, HoennRematch_Text_RoxanneIntro, HoennRematch_Text_RoxanneDefeat, HoennRematch_EventScript_RoxanneWon
	release
	end

@ the battle ends the script; this continuation runs after the win
HoennRematch_EventScript_RoxanneWon::
	setflag FLAG_TIER_HOENN_1_G123
	msgbox HoennRematch_Text_RoxannePost, MSGBOX_DEFAULT
	release
	end

HoennRematch_EventScript_RoxanneNo::
	msgbox HoennRematch_Text_RoxanneNo, MSGBOX_DEFAULT
	release
	end

HoennRematch_EventScript_Brawly::
	msgbox HoennRematch_Text_BrawlyAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HoennRematch_EventScript_BrawlyNo
	cleartrainerflag TRAINER_HREMATCH_BRAWLY
	trainerbattle_single TRAINER_HREMATCH_BRAWLY, HoennRematch_Text_BrawlyIntro, HoennRematch_Text_BrawlyDefeat, HoennRematch_EventScript_BrawlyWon
	release
	end

@ the battle ends the script; this continuation runs after the win
HoennRematch_EventScript_BrawlyWon::
	setflag FLAG_TIER_HOENN_2_G123
	msgbox HoennRematch_Text_BrawlyPost, MSGBOX_DEFAULT
	release
	end

HoennRematch_EventScript_BrawlyNo::
	msgbox HoennRematch_Text_BrawlyNo, MSGBOX_DEFAULT
	release
	end

HoennRematch_EventScript_Wattson::
	msgbox HoennRematch_Text_WattsonAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HoennRematch_EventScript_WattsonNo
	cleartrainerflag TRAINER_HREMATCH_WATTSON
	trainerbattle_single TRAINER_HREMATCH_WATTSON, HoennRematch_Text_WattsonIntro, HoennRematch_Text_WattsonDefeat, HoennRematch_EventScript_WattsonWon
	release
	end

@ the battle ends the script; this continuation runs after the win
HoennRematch_EventScript_WattsonWon::
	setflag FLAG_TIER_HOENN_3_G123
	msgbox HoennRematch_Text_WattsonPost, MSGBOX_DEFAULT
	release
	end

HoennRematch_EventScript_WattsonNo::
	msgbox HoennRematch_Text_WattsonNo, MSGBOX_DEFAULT
	release
	end

HoennRematch_EventScript_Flannery::
	msgbox HoennRematch_Text_FlanneryAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HoennRematch_EventScript_FlanneryNo
	cleartrainerflag TRAINER_HREMATCH_FLANNERY
	trainerbattle_single TRAINER_HREMATCH_FLANNERY, HoennRematch_Text_FlanneryIntro, HoennRematch_Text_FlanneryDefeat, HoennRematch_EventScript_FlanneryWon
	release
	end

@ the battle ends the script; this continuation runs after the win
HoennRematch_EventScript_FlanneryWon::
	setflag FLAG_TIER_HOENN_4_G123
	msgbox HoennRematch_Text_FlanneryPost, MSGBOX_DEFAULT
	release
	end

HoennRematch_EventScript_FlanneryNo::
	msgbox HoennRematch_Text_FlanneryNo, MSGBOX_DEFAULT
	release
	end

HoennRematch_EventScript_Norman::
	msgbox HoennRematch_Text_NormanAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HoennRematch_EventScript_NormanNo
	cleartrainerflag TRAINER_HREMATCH_NORMAN
	trainerbattle_single TRAINER_HREMATCH_NORMAN, HoennRematch_Text_NormanIntro, HoennRematch_Text_NormanDefeat, HoennRematch_EventScript_NormanWon
	release
	end

@ the battle ends the script; this continuation runs after the win
HoennRematch_EventScript_NormanWon::
	setflag FLAG_TIER_HOENN_5_G123
	msgbox HoennRematch_Text_NormanPost, MSGBOX_DEFAULT
	release
	end

HoennRematch_EventScript_NormanNo::
	msgbox HoennRematch_Text_NormanNo, MSGBOX_DEFAULT
	release
	end

HoennRematch_EventScript_Winona::
	msgbox HoennRematch_Text_WinonaAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HoennRematch_EventScript_WinonaNo
	cleartrainerflag TRAINER_HREMATCH_WINONA
	trainerbattle_single TRAINER_HREMATCH_WINONA, HoennRematch_Text_WinonaIntro, HoennRematch_Text_WinonaDefeat, HoennRematch_EventScript_WinonaWon
	release
	end

@ the battle ends the script; this continuation runs after the win
HoennRematch_EventScript_WinonaWon::
	setflag FLAG_TIER_HOENN_6_G123
	setflag FLAG_HR2_WINONA_REMATCH_WON
	msgbox HoennRematch_Text_WinonaPost, MSGBOX_DEFAULT
	goto_if_unset FLAG_HR2_GOT_WINONA_EGG, FortreeCity_Gym_EventScript_GiveRematchReward
	release
	end

HoennRematch_EventScript_WinonaNo::
	msgbox HoennRematch_Text_WinonaNo, MSGBOX_DEFAULT
	release
	end

HoennRematch_EventScript_TateLiza::
	msgbox HoennRematch_Text_TateLizaAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HoennRematch_EventScript_TateLizaNo
	cleartrainerflag TRAINER_HREMATCH_TATE_LIZA
	trainerbattle_double TRAINER_HREMATCH_TATE_LIZA, HoennRematch_Text_TateLizaIntro, HoennRematch_Text_TateLizaDefeat, HoennRematch_Text_TateLizaNeedTwoMons, HoennRematch_EventScript_TateLizaWon
	release
	end

@ the battle ends the script; this continuation runs after the win
HoennRematch_EventScript_TateLizaWon::
	setflag FLAG_TIER_HOENN_7_G123
	msgbox HoennRematch_Text_TateLizaPost, MSGBOX_DEFAULT
	release
	end

HoennRematch_EventScript_TateLizaNo::
	msgbox HoennRematch_Text_TateLizaNo, MSGBOX_DEFAULT
	release
	end

HoennRematch_EventScript_Wallace::
	msgbox HoennRematch_Text_WallaceAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, HoennRematch_EventScript_WallaceNo
	cleartrainerflag TRAINER_HREMATCH_WALLACE
	trainerbattle_single TRAINER_HREMATCH_WALLACE, HoennRematch_Text_WallaceIntro, HoennRematch_Text_WallaceDefeat, HoennRematch_EventScript_WallaceWon
	release
	end

@ the battle ends the script; this continuation runs after the win
HoennRematch_EventScript_WallaceWon::
	setflag FLAG_TIER_HOENN_8_G123
	msgbox HoennRematch_Text_WallacePost, MSGBOX_DEFAULT
	release
	end

HoennRematch_EventScript_WallaceNo::
	msgbox HoennRematch_Text_WallaceNo, MSGBOX_DEFAULT
	release
	end

HoennRematch_Text_RoxanneAsk::
	.string "ROXANNE: You cleared the HOENN\n"
	.string "LEAGUE! Then my lessons stuck.\p"
	.string "Will you battle me again, with\n"
	.string "everything I've learned since?$"

HoennRematch_Text_RoxanneIntro::
	.string "ROXANNE: Then class is back in\n"
	.string "session!$"

HoennRematch_Text_RoxanneDefeat::
	.string "I can't teach you anymore.\n"
	.string "You're the better TRAINER!$"

HoennRematch_Text_RoxannePost::
	.string "ROXANNE: Every battle teaches me\n"
	.string "something. Thank you!$"

HoennRematch_Text_RoxanneNo::
	.string "Come back whenever you are ready.$"

HoennRematch_Text_BrawlyAsk::
	.string "BRAWLY: Whoa, the HOENN CHAMPION\n"
	.string "in my gym!\p"
	.string "Let's ride one more wave. Ready\n"
	.string "for a real rematch?$"

HoennRematch_Text_BrawlyIntro::
	.string "BRAWLY: Here comes a big one!$"

HoennRematch_Text_BrawlyDefeat::
	.string "Wipeout! You rode it out!$"

HoennRematch_Text_BrawlyPost::
	.string "BRAWLY: Awesome! Come surf with\n"
	.string "me any time!$"

HoennRematch_Text_BrawlyNo::
	.string "Come back whenever you are ready.$"

HoennRematch_Text_WattsonAsk::
	.string "WATTSON: Wahahahah! The new HOENN\n"
	.string "CHAMPION! I've charged up the\l"
	.string "best team of my career!\p"
	.string "Would you like to try it out?$"

HoennRematch_Text_WattsonIntro::
	.string "WATTSON: Let's make some sparks!$"

HoennRematch_Text_WattsonDefeat::
	.string "Wahahah! Fully discharged!$"

HoennRematch_Text_WattsonPost::
	.string "WATTSON: Wahahah! Come back any\n"
	.string "time you need a jolt!$"

HoennRematch_Text_WattsonNo::
	.string "Come back whenever you are ready.$"

HoennRematch_Text_FlanneryAsk::
	.string "FLANNERY: You beat the whole HOENN\n"
	.string "LEAGUE? Burn me up!\p"
	.string "I've got a hotter team now. Will\n"
	.string "you battle me again?$"

HoennRematch_Text_FlanneryIntro::
	.string "FLANNERY: Turn up the heat!$"

HoennRematch_Text_FlanneryDefeat::
	.string "Hot! But you out-burned me!$"

HoennRematch_Text_FlanneryPost::
	.string "FLANNERY: Wow, you really are\n"
	.string "the CHAMPION!$"

HoennRematch_Text_FlanneryNo::
	.string "Come back whenever you are ready.$"

HoennRematch_Text_NormanAsk::
	.string "NORMAN: So you took the HOENN\n"
	.string "LEAGUE. Well done.\p"
	.string "As a leader I want to see how\n"
	.string "far you've come. Rematch?$"

HoennRematch_Text_NormanIntro::
	.string "NORMAN: I won't hold back.$"

HoennRematch_Text_NormanDefeat::
	.string "You've grown into a\n"
	.string "champion.$"

HoennRematch_Text_NormanPost::
	.string "NORMAN: Keep that spirit. HOENN\n"
	.string "is in good hands.$"

HoennRematch_Text_NormanNo::
	.string "Come back whenever you are ready.$"

HoennRematch_Text_WinonaAsk::
	.string "WINONA: The CHAMPION of HOENN\n"
	.string "returns to my gym!\p"
	.string "My flock has trained hard since.\n"
	.string "Shall we battle once more?$"

HoennRematch_Text_WinonaIntro::
	.string "WINONA: Spread your wings!$"

HoennRematch_Text_WinonaDefeat::
	.string "You soared past my flock again!$"

HoennRematch_Text_WinonaPost::
	.string "WINONA: Fly high, CHAMPION!$"

HoennRematch_Text_WinonaNo::
	.string "Come back whenever you are ready.$"

HoennRematch_Text_TateLizaAsk::
	.string "TATE: You cleared the HOENN LEAGUE!\p"
	.string "LIZA: Then let's show you our\n"
	.string "full bond. A rematch, if you dare!$"

HoennRematch_Text_TateLizaIntro::
	.string "TATE: The sun and moon unite!$"

HoennRematch_Text_TateLizaDefeat::
	.string "TATE: Our bond still lost!$"

HoennRematch_Text_TateLizaPost::
	.string "LIZA: We'll never forget this\n"
	.string "battle, CHAMPION!$"

HoennRematch_Text_TateLizaNo::
	.string "Come back whenever you are ready.$"

HoennRematch_Text_TateLizaNeedTwoMons::
	.string "TATE: You need two POKéMON that can\n"
	.string "battle for a double battle!$"

HoennRematch_Text_WallaceAsk::
	.string "WALLACE: The CHAMPION of this\n"
	.string "region, in my gym again.\p"
	.string "Let me show you a performance\n"
	.string "worth remembering. Rematch?$"

HoennRematch_Text_WallaceIntro::
	.string "WALLACE: Behold the grace of\n"
	.string "water!$"

HoennRematch_Text_WallaceDefeat::
	.string "Splendid! A flawless\n"
	.string "performance!$"

HoennRematch_Text_WallacePost::
	.string "WALLACE: You are a true artist\n"
	.string "of battle.$"

HoennRematch_Text_WallaceNo::
	.string "Come back whenever you are ready.$"
