@ v3 Hoenn Jirachi side quest, "Wish Maker" (branch v3-jirachi). Gate: FLAG_HOENN_LEAGUE_CLEARED. Stage in VAR_JIRACHI_STAGE
@ (see constants/flags_hoenn_jirachi.h):  0 -> Cozmo (Fallarbor, his house) -> 1 -> Verdanturf stagehand -> 2 -> BUTLER's show in
@ Lavaridge Town (battle, ace at the level cap) -> 3 -> JIRACHI Lv 90 at the Route 114 nook by Meteor Falls -> 4 (won or caught).
@ Fleeing the JIRACHI battle leaves it standing there (stage stays 3). The starry feel reuses SuicuneShimmerBlend, whole screen, mode 0.

@ ---------------------------------------------------------------- OnTransition: hide flags recomputed from the stage
HoennJirachi_OnTransition_CozmosHouse::
	setflag FLAG_JIRACHI_HIDE_COZMO
	goto_if_unset FLAG_HOENN_LEAGUE_CLEARED, HoennJirachi_EventScript_TransitionEnd
	clearflag FLAG_JIRACHI_HIDE_COZMO
	end

HoennJirachi_OnTransition_Verdanturf::
	setflag FLAG_JIRACHI_HIDE_STAGEHAND
	goto_if_eq VAR_JIRACHI_STAGE, 1, HoennJirachi_EventScript_ShowStagehand
	goto_if_eq VAR_JIRACHI_STAGE, 2, HoennJirachi_EventScript_ShowStagehand
	end

HoennJirachi_EventScript_ShowStagehand::
	clearflag FLAG_JIRACHI_HIDE_STAGEHAND
	end

HoennJirachi_OnTransition_Lavaridge::
	setflag FLAG_JIRACHI_HIDE_BUTLER
	setflag FLAG_JIRACHI_HIDE_FAN
	goto_if_ne VAR_JIRACHI_STAGE, 2, HoennJirachi_EventScript_TransitionEnd
	clearflag FLAG_JIRACHI_HIDE_BUTLER
	clearflag FLAG_JIRACHI_HIDE_FAN
	end

HoennJirachi_OnTransition_Route114::
	setflag FLAG_JIRACHI_HIDE_JIRACHI
	goto_if_ne VAR_JIRACHI_STAGE, 3, HoennJirachi_EventScript_TransitionEnd
	clearflag FLAG_JIRACHI_HIDE_JIRACHI
	end

HoennJirachi_EventScript_TransitionEnd::
	end

@ ---------------------------------------------------------------- shared: one white starlight pulse
HoennJirachi_EventScript_StarPulse::
	setvar VAR_0x8004, 0
	setvar VAR_0x8005, 0
	setvar VAR_0x8006, 9
	setvar VAR_0x8007, 2
	special SuicuneShimmerBlend
	delay 45
	setvar VAR_0x8005, 9
	setvar VAR_0x8006, 0
	setvar VAR_0x8007, 3
	special SuicuneShimmerBlend
	delay 40
	return

@ ---------------------------------------------------------------- Jirachi's entrance: starlit twinkle + two white pulses (short after a flee)
HoennJirachi_EventScript_ShineScene::
	goto_if_set FLAG_LSCENE_JIRACHI, HoennJirachi_EventScript_ShineSceneShort
	setflag FLAG_LSCENE_JIRACHI
	call LegendScene_Jirachi_Twinkle
	call HoennJirachi_EventScript_StarPulse
	call LegendScene_Jirachi_Twinkle
	call HoennJirachi_EventScript_StarPulse
	return

HoennJirachi_EventScript_ShineSceneShort::
	call LegendScene_Jirachi_Twinkle
	call HoennJirachi_EventScript_StarPulse
	return

@ ---------------------------------------------------------------- Stop 1: Prof. Cozmo, Fallarbor Town (his house)
HoennJirachi_EventScript_Cozmo::
	lock
	faceplayer
	goto_if_eq VAR_JIRACHI_STAGE, 4, HoennJirachi_EventScript_CozmoDone
	goto_if_eq VAR_JIRACHI_STAGE, 3, HoennJirachi_EventScript_CozmoHatched
	goto_if_ne VAR_JIRACHI_STAGE, 0, HoennJirachi_EventScript_CozmoRepeat
	msgbox HoennJirachi_Text_CozmoTip, MSGBOX_DEFAULT
	setvar VAR_JIRACHI_STAGE, 1
	release
	end

HoennJirachi_EventScript_CozmoRepeat::
	msgbox HoennJirachi_Text_CozmoRepeat, MSGBOX_DEFAULT
	release
	end

HoennJirachi_EventScript_CozmoHatched::
	msgbox HoennJirachi_Text_CozmoHatched, MSGBOX_DEFAULT
	release
	end

HoennJirachi_EventScript_CozmoDone::
	msgbox HoennJirachi_Text_CozmoDone, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------- Stop 2: stagehand, Verdanturf Town
HoennJirachi_EventScript_Stagehand::
	lock
	faceplayer
	goto_if_eq VAR_JIRACHI_STAGE, 2, HoennJirachi_EventScript_StagehandRepeat
	msgbox HoennJirachi_Text_StagehandMovedOn, MSGBOX_DEFAULT
	setvar VAR_JIRACHI_STAGE, 2
	release
	end

HoennJirachi_EventScript_StagehandRepeat::
	msgbox HoennJirachi_Text_StagehandRepeat, MSGBOX_DEFAULT
	release
	end

@ ---------------------------------------------------------------- Stop 3: BUTLER's last show, Lavaridge Town
HoennJirachi_EventScript_Fan::
	msgbox HoennJirachi_Text_Fan, MSGBOX_NPC
	end

HoennJirachi_EventScript_Butler::
	lock
	faceplayer
	msgbox HoennJirachi_Text_ButlerIntro, MSGBOX_DEFAULT
	cleartrainerflag TRAINER_BUTLER
	trainerbattle_no_intro TRAINER_BUTLER, HoennJirachi_Text_ButlerDefeat
	msgbox HoennJirachi_Text_ButlerAfter, MSGBOX_DEFAULT
	call HoennJirachi_EventScript_StarPulse
	playmoncry SPECIES_JIRACHI, CRY_MODE_ENCOUNTER
	msgbox HoennJirachi_Text_CocoonHatches, MSGBOX_DEFAULT
	waitmoncry
	msgbox HoennJirachi_Text_ButlerBye, MSGBOX_DEFAULT
	setvar VAR_JIRACHI_STAGE, 3
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_LAVARIDGE_TOWN_BUTLER
	removeobject LOCALID_LAVARIDGE_TOWN_FAN
	fadescreen FADE_FROM_BLACK
	release
	end

@ ---------------------------------------------------------------- Stop 4: JIRACHI, Route 114 nook by the Meteor Falls entrance
HoennJirachi_EventScript_Jirachi::
	goto_if_questlog EventScript_ReleaseEnd
	special QuestLog_CutRecording
	lock
	faceplayer
	call HoennJirachi_EventScript_ShineScene
	waitse
	playmoncry SPECIES_JIRACHI, CRY_MODE_ENCOUNTER
	message HoennJirachi_Text_JirachiWakes
	waitmessage
	waitmoncry
	delay 20
	playbgm MUS_ENCOUNTER_GYM_LEADER, 0
	waitbuttonpress
	setwildbattle SPECIES_JIRACHI, 90  @ 90 per Jason 2026-12-08
	setflag FLAG_SYS_SPECIAL_WILD_BATTLE
	special StartLegendaryBattle
	waitstate
	clearflag FLAG_SYS_SPECIAL_WILD_BATTLE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, HoennJirachi_EventScript_JirachiGone
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, HoennJirachi_EventScript_JirachiGone
	release
	end

HoennJirachi_EventScript_JirachiGone::
	setvar VAR_JIRACHI_STAGE, 4
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_ROUTE114_JIRACHI
	fadescreen FADE_FROM_BLACK
	release
	end

@ ---------------------------------------------------------------- text (36 characters per line at most)
HoennJirachi_Text_CozmoTip:
	.string "COZMO: Oh! The KANTO CHAMPION!\n"
	.string "Come, look through my telescope.\p"
	.string "A comet is passing over HOENN.\n"
	.string "Old books say a wish-granting\l"
	.string "POKéMON rides a comet like this.\p"
	.string "I hear a stage magician named\n"
	.string "BUTLER claims to hold its cocoon.\p"
	.string "He used to be with TEAM MAGMA!\n"
	.string "His show was in VERDANTURF TOWN.\l"
	.string "Please, go and see him for me.$"

HoennJirachi_Text_CozmoRepeat:
	.string "COZMO: BUTLER the magician...\n"
	.string "His show started in VERDANTURF\l"
	.string "TOWN. Ask around there.$"

HoennJirachi_Text_CozmoHatched:
	.string "COZMO: The cocoon hatched?!\p"
	.string "Hurry to ROUTE 114, by the\n"
	.string "entrance to METEOR FALLS.\p"
	.string "The comet's light lands there!$"

HoennJirachi_Text_CozmoDone:
	.string "COZMO: The comet has passed.\p"
	.string "Thank you, Champion. I will\n"
	.string "never forget that sky.$"

HoennJirachi_Text_StagehandMovedOn:
	.string "STAGEHAND: Sorry! The show packed\n"
	.string "up this morning.\p"
	.string "The boss, BUTLER, said this town\n"
	.string "was too small a crowd.\p"
	.string "He took everything to LAVARIDGE\n"
	.string "TOWN. Tonight is his last show.\p"
	.string "He wants a big finale. Better\n"
	.string "hurry if you want to see it!$"

HoennJirachi_Text_StagehandRepeat:
	.string "STAGEHAND: BUTLER's last show is\n"
	.string "in LAVARIDGE TOWN, tonight.$"

HoennJirachi_Text_Fan:
	.string "Wow, BUTLER's show is the best!\p"
	.string "He says a real cocoon will hatch\n"
	.string "on stage tonight!$"

HoennJirachi_Text_ButlerIntro:
	.string "BUTLER: Ladies and gentlemen!\n"
	.string "Behold BUTLER the Great!\p"
	.string "Hm? You are the KANTO CHAMPION.\n"
	.string "That old COZMO sent you, yes?\p"
	.string "I do hold a cocoon. It fell with\n"
	.string "the comet. A wish lives inside.\p"
	.string "I was TEAM MAGMA once. We chased\n"
	.string "the power of GROUDON and failed.\p"
	.string "One wish could bring it back!\n"
	.string "I will not hand the cocoon over.\p"
	.string "Stand back! The grand finale\n"
	.string "begins now!$"

HoennJirachi_Text_ButlerDefeat:
	.string "Impossible! My grand finale!$"

HoennJirachi_Text_ButlerAfter:
	.string "BUTLER: Of course. A Champion.\p"
	.string "I only wanted GROUDON's power\n"
	.string "back. But look at the cocoon!\p"
	.string "It is glowing. It is cracking\n"
	.string "open on its own!$"

HoennJirachi_Text_CocoonHatches:
	.string "The cocoon hatched in a burst of\n"
	.string "starlight!\p"
	.string "A tiny POKéMON darted into the\n"
	.string "sky toward METEOR FALLS!$"

HoennJirachi_Text_ButlerBye:
	.string "BUTLER: Go after it, Champion.\p"
	.string "I will stick to pulling rabbits\n"
	.string "out of hats. A man cannot wish\l"
	.string "for a volcano on a magician's pay!$"

HoennJirachi_Text_JirachiWakes:
	.string "Starlight gathers on a small,\n"
	.string "sleepy POKéMON. JIRACHI!$"
