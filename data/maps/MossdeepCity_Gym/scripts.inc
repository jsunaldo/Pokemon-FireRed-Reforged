MossdeepCity_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, MossdeepCity_Gym_OnTransition
	.byte 0

@ Gym trainers count as beaten once the leader is (Crystal/Emerald). Run on the leader's win and on map entry for old saves.
MossdeepCity_Gym_ClearTrainers::
	settrainerflag TRAINER_HG_PRESTON
	settrainerflag TRAINER_HG_BLAKE
	settrainerflag TRAINER_HG_MAURA
	settrainerflag TRAINER_HG_SAMANTHA
	settrainerflag TRAINER_HG_VIRGIL
	settrainerflag TRAINER_HG_HANNAH
	settrainerflag TRAINER_HG_NATE
	settrainerflag TRAINER_HG_SYLVIA
	settrainerflag TRAINER_HG_CLIFFORD
	settrainerflag TRAINER_HG_MACEY
	settrainerflag TRAINER_HG_KATHLEEN
	settrainerflag TRAINER_HG_NICHOLAS
	return

MossdeepCity_Gym_OnTransition::
	call_if_set FLAG_BADGE_HOENN_MIND, MossdeepCity_Gym_ClearTrainers
	end

MossdeepCity_Gym_EventScript_TateAndLiza::
	trainerbattle_double TRAINER_HLEADER_TATE_LIZA, MossdeepCity_Gym_Text_TateAndLizaIntro, MossdeepCity_Gym_Text_TateAndLizaDefeat, MossdeepCity_Gym_Text_TateAndLizaNeedTwoMons, MossdeepCity_Gym_EventScript_TateAndLizaDefeated, NO_MUSIC
	goto_if_unset FLAG_HOENN_GOT_TM_MIND, MossdeepCity_Gym_EventScript_GiveTM
	goto_if_set FLAG_HOENN_LEAGUE_CLEARED, HoennRematch_EventScript_TateLiza
	msgbox MossdeepCity_Gym_Text_TateAndLizaPostBattle, MSGBOX_DEFAULT
	release
	end

MossdeepCity_Gym_EventScript_TateAndLizaDefeated::
	message MossdeepCity_Gym_Text_ReceivedMindBadge
	waitmessage
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	waitbuttonpress
	msgbox MossdeepCity_Gym_Text_ExplainMindBadgeTakeThis, MSGBOX_DEFAULT
	call MossdeepCity_Gym_ClearTrainers
	setflag FLAG_BADGE_HOENN_MIND
	goto MossdeepCity_Gym_EventScript_GiveTM
	end

MossdeepCity_Gym_EventScript_GiveTM::
	giveitem ITEM_TM04_CALM_MIND
	goto_if_eq VAR_RESULT, FALSE, MossdeepCity_Gym_EventScript_TMBagFull
	msgbox MossdeepCity_Gym_Text_ExplainCalmMind, MSGBOX_DEFAULT
	setflag FLAG_HOENN_GOT_TM_MIND
	release
	end

MossdeepCity_Gym_EventScript_TMBagFull::
	release
	end

MossdeepCity_Gym_EventScript_GymGuide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE_HOENN_MIND, MossdeepCity_Gym_EventScript_GymGuidePostVictory
	msgbox MossdeepCity_Gym_Text_GymGuideAdvice, MSGBOX_DEFAULT
	release
	end

MossdeepCity_Gym_EventScript_GymGuidePostVictory::
	msgbox MossdeepCity_Gym_Text_GymGuidePostVictory, MSGBOX_DEFAULT
	release
	end

MossdeepCity_Gym_EventScript_GymStatue::
	lockall
	goto_if_set FLAG_BADGE_HOENN_MIND, MossdeepCity_Gym_EventScript_GymStatueCertified
	msgbox MossdeepCity_Gym_Text_GymStatue, MSGBOX_DEFAULT
	releaseall
	end

MossdeepCity_Gym_EventScript_GymStatueCertified::
	msgbox MossdeepCity_Gym_Text_GymStatueCertified, MSGBOX_DEFAULT
	releaseall
	end


MossdeepCity_Gym_EventScript_Preston::
	trainerbattle_single TRAINER_HG_PRESTON, MossdeepCity_Gym_Text_PrestonIntro, MossdeepCity_Gym_Text_PrestonDefeat
	msgbox MossdeepCity_Gym_Text_PrestonPostBattle, MSGBOX_AUTOCLOSE
	end
MossdeepCity_Gym_EventScript_Blake::
	trainerbattle_single TRAINER_HG_BLAKE, MossdeepCity_Gym_Text_BlakeIntro, MossdeepCity_Gym_Text_BlakeDefeat
	msgbox MossdeepCity_Gym_Text_BlakePostBattle, MSGBOX_AUTOCLOSE
	end
MossdeepCity_Gym_EventScript_Maura::
	trainerbattle_single TRAINER_HG_MAURA, MossdeepCity_Gym_Text_MauraIntro, MossdeepCity_Gym_Text_MauraDefeat
	msgbox MossdeepCity_Gym_Text_MauraPostBattle, MSGBOX_AUTOCLOSE
	end
MossdeepCity_Gym_EventScript_Samantha::
	trainerbattle_single TRAINER_HG_SAMANTHA, MossdeepCity_Gym_Text_SamanthaIntro, MossdeepCity_Gym_Text_SamanthaDefeat
	msgbox MossdeepCity_Gym_Text_SamanthaPostBattle, MSGBOX_AUTOCLOSE
	end
MossdeepCity_Gym_EventScript_Virgil::
	trainerbattle_single TRAINER_HG_VIRGIL, MossdeepCity_Gym_Text_VirgilIntro, MossdeepCity_Gym_Text_VirgilDefeat
	msgbox MossdeepCity_Gym_Text_VirgilPostBattle, MSGBOX_AUTOCLOSE
	end
MossdeepCity_Gym_EventScript_Hannah::
	trainerbattle_single TRAINER_HG_HANNAH, MossdeepCity_Gym_Text_HannahIntro, MossdeepCity_Gym_Text_HannahDefeat
	msgbox MossdeepCity_Gym_Text_HannahPostBattle, MSGBOX_AUTOCLOSE
	end
MossdeepCity_Gym_EventScript_Nate::
	trainerbattle_single TRAINER_HG_NATE, MossdeepCity_Gym_Text_NateIntro, MossdeepCity_Gym_Text_NateDefeat
	msgbox MossdeepCity_Gym_Text_NatePostBattle, MSGBOX_AUTOCLOSE
	end
MossdeepCity_Gym_EventScript_Sylvia::
	trainerbattle_single TRAINER_HG_SYLVIA, MossdeepCity_Gym_Text_SylviaIntro, MossdeepCity_Gym_Text_SylviaDefeat
	msgbox MossdeepCity_Gym_Text_SylviaPostBattle, MSGBOX_AUTOCLOSE
	end
MossdeepCity_Gym_EventScript_Clifford::
	trainerbattle_single TRAINER_HG_CLIFFORD, MossdeepCity_Gym_Text_CliffordIntro, MossdeepCity_Gym_Text_CliffordDefeat
	msgbox MossdeepCity_Gym_Text_CliffordPostBattle, MSGBOX_AUTOCLOSE
	end
MossdeepCity_Gym_EventScript_Macey::
	trainerbattle_single TRAINER_HG_MACEY, MossdeepCity_Gym_Text_MaceyIntro, MossdeepCity_Gym_Text_MaceyDefeat
	msgbox MossdeepCity_Gym_Text_MaceyPostBattle, MSGBOX_AUTOCLOSE
	end
MossdeepCity_Gym_EventScript_Kathleen::
	trainerbattle_single TRAINER_HG_KATHLEEN, MossdeepCity_Gym_Text_KathleenIntro, MossdeepCity_Gym_Text_KathleenDefeat
	msgbox MossdeepCity_Gym_Text_KathleenPostBattle, MSGBOX_AUTOCLOSE
	end
MossdeepCity_Gym_EventScript_Nicholas::
	trainerbattle_single TRAINER_HG_NICHOLAS, MossdeepCity_Gym_Text_NicholasIntro, MossdeepCity_Gym_Text_NicholasDefeat
	msgbox MossdeepCity_Gym_Text_NicholasPostBattle, MSGBOX_AUTOCLOSE
	end
MossdeepCity_Gym_Text_PrestonIntro:
	.string "Battles hinge on the strength of\n"
	.string "your spirit! The weak-spirited will\l"
	.string "never win!$"
MossdeepCity_Gym_Text_PrestonDefeat:
	.string "I lost!\n"
	.string "I must temper my spirit again!$"
MossdeepCity_Gym_Text_PrestonPostBattle:
	.string "The indecisive lose.\n"
	.string "That's my warning to you.$"
MossdeepCity_Gym_Text_BlakeIntro:
	.string "Fufufufu... Watch me levitate a POKé\n"
	.string "BALL telekinetically!\p"
	.string "Wrooooooooaaaar!\n"
	.string "... ... ... ... ... ... ...\p"
	.string "Sometimes, I'm out of sync...$"
MossdeepCity_Gym_Text_BlakeDefeat:
	.string "My POKéMON battling skills are out\n"
	.string "of sync, too!$"
MossdeepCity_Gym_Text_BlakePostBattle:
	.string "A POKé BALL was too heavy to lift\n"
	.string "psychically. But this dust bunny...\p"
	.string "Whoooooooooooooooh!\n"
	.string "... ... ... ... ... ...\p"
	.string "No, I'm not cheating!\n"
	.string "I didn't blow on it! Honestly!$"
MossdeepCity_Gym_Text_MauraIntro:
	.string "The roads you have traveled...\n"
	.string "What you have experienced...\p"
	.string "Come at me with everything you've\n"
	.string "learned!$"
MossdeepCity_Gym_Text_MauraDefeat:
	.string "You've traveled a path of\n"
	.string "greatness!$"
MossdeepCity_Gym_Text_MauraPostBattle:
	.string "A bright future awaits those who\n"
	.string "have worked diligently.\p"
	.string "For those who lazed idly, there is\n"
	.string "only despair at the end.\p"
	.string "What goes around comes around...$"
MossdeepCity_Gym_Text_SamanthaIntro:
	.string "I see it...\n"
	.string "I see your future...\p"
	.string "If you can beat me, I will tell you\n"
	.string "your future!$"
MossdeepCity_Gym_Text_SamanthaDefeat:
	.string "I surrender!$"
MossdeepCity_Gym_Text_SamanthaPostBattle:
	.string "You will wage a terrifically intense\n"
	.string "battle with our GYM LEADERS...\p"
	.string "The result...\n"
	.string "You won't hear it from me!$"
MossdeepCity_Gym_Text_VirgilIntro:
	.string "Let me see your talent!$"
MossdeepCity_Gym_Text_VirgilDefeat:
	.string "You possess spectacular talent!$"
MossdeepCity_Gym_Text_VirgilPostBattle:
	.string "If there are prodigies in the world,\n"
	.string "then our GYM LEADERS are them!\p"
	.string "However, you may be even more\n"
	.string "talented than them...$"
MossdeepCity_Gym_Text_HannahIntro:
	.string "When you lose to me, don't be too\n"
	.string "hard on yourself.\p"
	.string "It's not that you're weak--I'm just\n"
	.string "too strong!$"
MossdeepCity_Gym_Text_HannahDefeat:
	.string "You're just too strong!$"
MossdeepCity_Gym_Text_HannahPostBattle:
	.string "I'm not going to get down on myself\n"
	.string "for losing. I just need to train\l"
	.string "harder.\p"
	.string "Positive thinking--that's my strong\n"
	.string "point!$"
MossdeepCity_Gym_Text_NateIntro:
	.string "Hohoho.\p"
	.string "You need me to show you how\n"
	.string "tenacious the PSYCHIC type can be.$"
MossdeepCity_Gym_Text_NateDefeat:
	.string "Oh! My, my!\n"
	.string "Your battle style is fantastic!$"
MossdeepCity_Gym_Text_NatePostBattle:
	.string "I... I don't let defeat rattle m-me,\n"
	.string "however b-badly.$"
MossdeepCity_Gym_Text_SylviaIntro:
	.string "Even at the risk of life, I will win\n"
	.string "this battle!$"
MossdeepCity_Gym_Text_SylviaDefeat:
	.string "What you do...\n"
	.string "It horrifies me...$"
MossdeepCity_Gym_Text_SylviaPostBattle:
	.string "How dare you beat me...\p"
	.string "It won't be my fault if something\n"
	.string "horrible befalls you...$"
MossdeepCity_Gym_Text_CliffordIntro:
	.string "I may be past my prime, but I\n"
	.string "suggest you not patronize me.$"
MossdeepCity_Gym_Text_CliffordDefeat:
	.string "Ah, you overflow with the power\n"
	.string "of youth!$"
MossdeepCity_Gym_Text_CliffordPostBattle:
	.string "It seems that I could not overcome\n"
	.string "your youthful energy.$"
MossdeepCity_Gym_Text_MaceyIntro:
	.string "You're not getting through to the\n"
	.string "end! Not if I can help it!$"
MossdeepCity_Gym_Text_MaceyDefeat:
	.string "How could you be so ludicrously\n"
	.string "strong?$"
MossdeepCity_Gym_Text_MaceyPostBattle:
	.string "Humph! You may be strong, but\n"
	.string "you're not suitable for the\l"
	.string "PSYCHIC type!\p"
	.string "The way you battle is somehow\n"
	.string "brutal!$"
MossdeepCity_Gym_Text_KathleenIntro:
	.string "Let me show you a perfectly awful,\n"
	.string "horrifying time!$"
MossdeepCity_Gym_Text_KathleenDefeat:
	.string "N-nooooo!$"
MossdeepCity_Gym_Text_KathleenPostBattle:
	.string "Your vitality is contagious!\n"
	.string "Get away from me quickly!$"
MossdeepCity_Gym_Text_NicholasIntro:
	.string "Wroooar! Have a taste of my super\n"
	.string "POKéMON hard-battling power!$"
MossdeepCity_Gym_Text_NicholasDefeat:
	.string "Oh!\n"
	.string "Done in!$"
MossdeepCity_Gym_Text_NicholasPostBattle:
	.string "All right! I think I'll develop a\n"
	.string "special invincible POKéMON power\l"
	.string "next.$"

MossdeepCity_Gym_Text_TateAndLizaIntro:
	.string "TATE: Hehehe... Were you surprised?\p"
	.string "LIZA: Fufufu... Were you surprised?\p"
	.string "TATE: That there are two GYM\n"
	.string "LEADERS? LIZA: That there are two\l"
	.string "GYM LEADERS?\p"
	.string "TATE: We're twins!\n"
	.string "LIZA: We're twins!\p"
	.string "TATE: We don't need to talk\n"
	.string "because... LIZA: We can each\l"
	.string "determine what...\p"
	.string "TATE: The other is thinking...\n"
	.string "LIZA: All in our minds!\p"
	.string "TATE: This combination of ours...\n"
	.string "LIZA: Can you beat it?$"

MossdeepCity_Gym_Text_TateAndLizaDefeat:
	.string "TATE: What?! Our combination...\n"
	.string "LIZA: Was shattered!\p"
	.string "TATE: It can't be helped. You've\n"
	.string "won... LIZA: So, in recognition,\l"
	.string "take this.$"

MossdeepCity_Gym_Text_TateAndLizaPostBattle:
	.string "TATE: Looks like the bond between\n"
	.string "you and your POKéMON is far\l"
	.string "stronger than the bond that we\l"
	.string "share as twins.\p"
	.string "LIZA: You will become even stronger!\n"
	.string "We've battled you, so we know.$"

MossdeepCity_Gym_Text_ReceivedMindBadge:
	.string "{PLAYER} received the MIND BADGE\n"
	.string "from TATE and LIZA.$"

MossdeepCity_Gym_Text_ExplainMindBadgeTakeThis:
	.string "TATE: The MIND BADGE is proof that\n"
	.string "you beat both of us.\p"
	.string "LIZA: It also shows that you're\n"
	.string "in harmony with your POKéMON.\p"
	.string "TATE: You should also take this,\n"
	.string "too.$"

MossdeepCity_Gym_Text_ExplainCalmMind:
	.string "TATE: That TM04 contains...\n"
	.string "LIZA: CALM MIND!\p"
	.string "TATE: It raises SP. ATK and...\n"
	.string "LIZA: It raises SP. DEF!\p"
	.string "TATE: It's a move that's perfect...\n"
	.string "LIZA: For PSYCHIC POKéMON!\p"
	.string "... ... ... ... ... ...$"

MossdeepCity_Gym_Text_GymGuideAdvice:
	.string "Ready for lucky number seven,\n"
	.string "KANTO CHAMPION {PLAYER}?\p"
	.string "The GYM LEADERS here mostly use\n"
	.string "PSYCHIC-type POKéMON.\p"
	.string "You heard that right, you'll be\n"
	.string "facing two trainers in a\l"
	.string "double battle format today!\p"
	.string "With three teammates each,\n"
	.string "these two are the real deal.\p"
	.string "They'll come at you with an\n"
	.string "outstanding combination of attacks.\p"
	.string "To win, you'll need to create a\n"
	.string "strategy different from the singles\l"
	.string "format you're used to battling in.\p"
	.string "Go for it!$"

MossdeepCity_Gym_Text_GymGuidePostVictory:
	.string "Wow, you're astounding!\n"
	.string "You're one great TRAINER!$"

MossdeepCity_Gym_Text_GymStatue:
	.string "MOSSDEEP CITY POKéMON GYM$"

MossdeepCity_Gym_Text_GymStatueCertified:
	.string "MOSSDEEP CITY POKéMON GYM\p"
	.string "LIZA AND TATE'S CERTIFIED\n"
	.string "TRAINERS: {PLAYER}$"

MossdeepCity_Gym_Text_TateAndLizaNeedTwoMons:
	.string "TATE: Hehehe... Were you surprised?\p"
	.string "LIZA: That there are two GYM\n"
	.string "LEADERS?\p"
	.string "TATE: Oops, you have only one...\n"
	.string "LIZA: POKéMON that can battle.\p"
	.string "TATE: We can't battle that way!\p"
	.string "LIZA: If you want to challenge us,\n"
	.string "bring some more POKéMON.$"

MossdeepCity_Gym_EventScript_YellowFloorSwitch::
	playse SE_SWITCH
	waitse
	playse SE_REPEL
	initrotatingtilepuzzle FALSE
	moverotatingtileobjects 0
	waitmovement 0
	turnrotatingtileobjects
	waitmovement 0
	freerotatingtilepuzzle
	end

MossdeepCity_Gym_EventScript_BlueFloorSwitch::
	playse SE_SWITCH
	waitse
	playse SE_REPEL
	initrotatingtilepuzzle FALSE
	moverotatingtileobjects 1
	waitmovement 0
	turnrotatingtileobjects
	waitmovement 0
	freerotatingtilepuzzle
	end

MossdeepCity_Gym_EventScript_GreenFloorSwitch::
	playse SE_SWITCH
	waitse
	playse SE_REPEL
	initrotatingtilepuzzle FALSE
	moverotatingtileobjects 2
	waitmovement 0
	turnrotatingtileobjects
	waitmovement 0
	freerotatingtilepuzzle
	end

MossdeepCity_Gym_EventScript_PurpleFloorSwitch::
	playse SE_SWITCH
	waitse
	playse SE_REPEL
	initrotatingtilepuzzle FALSE
	moverotatingtileobjects 3
	waitmovement 0
	turnrotatingtileobjects
	waitmovement 0
	freerotatingtilepuzzle
	end

MossdeepCity_Gym_EventScript_RedFloorSwitch::
	playse SE_SWITCH
	waitse
	playse SE_REPEL
	initrotatingtilepuzzle FALSE
	moverotatingtileobjects 4
	waitmovement 0
	turnrotatingtileobjects
	waitmovement 0
	freerotatingtilepuzzle
	end

MossdeepCity_Gym_EventScript_WarpToEntrance::
	lockall
	warp MAP_MOSSDEEP_CITY_GYM, 255, 7, 30
	waitstate
	releaseall
	end
