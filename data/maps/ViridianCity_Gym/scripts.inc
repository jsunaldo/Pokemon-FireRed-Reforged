ViridianCity_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, ViridianCity_Gym_OnTransition
	.byte 0

@ v3 E4 round 2: once the game is cleared Giovanni has left for good and BLUE takes the gym (Gen 1-2 rematch tier).
ViridianCity_Gym_OnTransition::
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_GIOVANNI
	setvar VAR_OBJ_GFX_ID_1, OBJ_EVENT_GFX_RHYDON
	goto_if_unset FLAG_SYS_GAME_CLEAR, ViridianCity_Gym_OnTransitionEnd
	clearflag FLAG_HIDE_VIRIDIAN_GIOVANNI   @ Giovanni left after his loss; the same object is BLUE now
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_BLUE
	setvar VAR_OBJ_GFX_ID_1, OBJ_EVENT_GFX_ALAKAZAM
ViridianCity_Gym_OnTransitionEnd::
	end

ViridianCity_Gym_EventScript_Giovanni::
	goto_if_set FLAG_SYS_GAME_CLEAR, ViridianCity_Gym_EventScript_BlueLeader
	famechecker FAMECHECKER_GIOVANNI, FCPICKSTATE_COLORED, UpdatePickStateFromSpecialVar8005
	goto_if_set FLAG_DEFEATED_LEADER_GIOVANNI, ViridianCity_Gym_EventScript_GiovanniAfterBattle
	trainerbattle_single TRAINER_LEADER_GIOVANNI, ViridianCity_Gym_Text_GiovanniIntro, ViridianCity_Gym_Text_GiovanniDefeat, ViridianCity_Gym_EventScript_DefeatedGiovanni, NO_MUSIC
	goto ViridianCity_Gym_EventScript_GiovanniAfterBattle
	end

@ v3: vanilla again (Jason 2026-12-07) - after TM26, GIOVANNI says farewell and leaves the gym for good
@ (the Johto story needs him gone). Postgame the gym belongs to BLUE (ViridianCity_Gym_EventScript_BlueLeader).
ViridianCity_Gym_EventScript_GiovanniAfterBattle::
	goto_if_unset FLAG_GOT_TM26_FROM_GIOVANNI, ViridianCity_Gym_EventScript_GiveTM26
	msgbox ViridianCity_Gym_Text_GiovanniPostBattle
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_VIRIDIAN_GIOVANNI
	fadescreen FADE_FROM_BLACK
	release
	end

ViridianCity_Gym_EventScript_GiovanniRematch::
	msgbox ViridianCity_Gym_Text_GiovanniRematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, ViridianCity_Gym_EventScript_GiovanniRematchDeclined
@ Unreachable postgame (Giovanni has left); kept consistent with the other gyms: KANTO team (yes) or MIXED team (no), no flags set.
	message ViridianCity_Gym_Text_GiovanniRematchChoice
	waitmessage
	multichoice 0, 0, MULTICHOICE_REMATCH_TEAM, FALSE   @ KANTO / MIXED (Jason 2026-12-10)
	goto_if_eq VAR_RESULT, SCR_MENU_CANCEL, ViridianCity_Gym_EventScript_GiovanniRematchDeclined
	goto_if_eq VAR_RESULT, 1, ViridianCity_Gym_EventScript_GiovanniRematchMixed
	cleartrainerflag TRAINER_LEADER_GIOVANNI_REMATCH
	trainerbattle_no_intro TRAINER_LEADER_GIOVANNI_REMATCH, ViridianCity_Gym_Text_GiovanniRematchDefeat
	msgbox ViridianCity_Gym_Text_GiovanniRematchPost
	release
	end

ViridianCity_Gym_EventScript_GiovanniRematchDeclined::
	msgbox ViridianCity_Gym_Text_GiovanniRematchNo
	release
	end

ViridianCity_Gym_EventScript_GiovanniRematchMixed::
	cleartrainerflag TRAINER_LEADER_GIOVANNI_R3
	trainerbattle_no_intro TRAINER_LEADER_GIOVANNI_R3, ViridianCity_Gym_Text_GiovanniRematchDefeat
	msgbox ViridianCity_Gym_Text_GiovanniRematchPost
	release
	end

ViridianCity_Gym_EventScript_DefeatedGiovanni::
	famechecker FAMECHECKER_GIOVANNI, 3
	setflag FLAG_HIDE_MISC_KANTO_ROCKETS
	setflag FLAG_DEFEATED_LEADER_GIOVANNI
	setflag FLAG_BADGE08_GET
	setvar VAR_MAP_SCENE_ROUTE22, 3
	set_gym_trainers 8
	goto ViridianCity_Gym_EventScript_GiveTM26
	end

ViridianCity_Gym_EventScript_GiveTM26::
	msgbox ViridianCity_Gym_Text_ExplainEarthBadgeTakeThis
	checkitemspace ITEM_TM26
	goto_if_eq VAR_RESULT, FALSE, ViridianCity_Gym_EventScript_NoRoomForTM26
	giveitem_msg ViridianCity_Gym_Text_ReceivedTM26FromGiovanni, ITEM_TM26
	setflag FLAG_GOT_TM26_FROM_GIOVANNI
	msgbox ViridianCity_Gym_Text_ExplainTM26
	release
	end

ViridianCity_Gym_EventScript_NoRoomForTM26::
	msgbox ViridianCity_Gym_Text_YouDoNotHaveSpace
	release
	end

ViridianCity_Gym_EventScript_Jason::
	trainerbattle_single TRAINER_TAMER_JASON, ViridianCity_Gym_Text_JasonIntro, ViridianCity_Gym_Text_JasonDefeat
	msgbox ViridianCity_Gym_Text_JasonPostBattle, MSGBOX_AUTOCLOSE
	end

ViridianCity_Gym_EventScript_Cole::
	trainerbattle_single TRAINER_TAMER_COLE, ViridianCity_Gym_Text_ColeIntro, ViridianCity_Gym_Text_ColeDefeat
	msgbox ViridianCity_Gym_Text_ColePostBattle, MSGBOX_AUTOCLOSE
	end

ViridianCity_Gym_EventScript_Atsushi::
	trainerbattle_single TRAINER_BLACK_BELT_ATSUSHI, ViridianCity_Gym_Text_AtsushiIntro, ViridianCity_Gym_Text_AtsushiDefeat
	msgbox ViridianCity_Gym_Text_AtsushiPostBattle, MSGBOX_AUTOCLOSE
	end

ViridianCity_Gym_EventScript_Kiyo::
	trainerbattle_single TRAINER_BLACK_BELT_KIYO, ViridianCity_Gym_Text_KiyoIntro, ViridianCity_Gym_Text_KiyoDefeat
	msgbox ViridianCity_Gym_Text_KiyoPostBattle, MSGBOX_AUTOCLOSE
	end

ViridianCity_Gym_EventScript_Takashi::
	trainerbattle_single TRAINER_BLACK_BELT_TAKASHI, ViridianCity_Gym_Text_TakashiIntro, ViridianCity_Gym_Text_TakashiDefeat
	msgbox ViridianCity_Gym_Text_TakashiPostBattle, MSGBOX_AUTOCLOSE
	end

ViridianCity_Gym_EventScript_Samuel::
	trainerbattle_single TRAINER_COOLTRAINER_SAMUEL, ViridianCity_Gym_Text_SamuelIntro, ViridianCity_Gym_Text_SamuelDefeat
	msgbox ViridianCity_Gym_Text_SamuelPostBattle, MSGBOX_AUTOCLOSE
	end

ViridianCity_Gym_EventScript_Yuji::
	trainerbattle_single TRAINER_COOLTRAINER_YUJI, ViridianCity_Gym_Text_YujiIntro, ViridianCity_Gym_Text_YujiDefeat
	msgbox ViridianCity_Gym_Text_YujiPostBattle, MSGBOX_AUTOCLOSE
	end

ViridianCity_Gym_EventScript_Warren::
	trainerbattle_single TRAINER_COOLTRAINER_WARREN, ViridianCity_Gym_Text_WarrenIntro, ViridianCity_Gym_Text_WarrenDefeat
	msgbox ViridianCity_Gym_Text_WarrenPostBattle, MSGBOX_AUTOCLOSE
	end

ViridianCity_Gym_EventScript_GymGuy::
	lock
	faceplayer
	goto_if_set FLAG_DEFEATED_LEADER_GIOVANNI, ViridianCity_Gym_EventScript_GymGuyPostVictory
	msgbox ViridianCity_Gym_Text_GymGuyAdvice
	release
	end

ViridianCity_Gym_EventScript_GymGuyPostVictory::
	famechecker FAMECHECKER_GIOVANNI, 4
	msgbox ViridianCity_Gym_Text_GymGuyPostVictory
	release
	end

ViridianCity_Gym_EventScript_GymStatue::
	lockall
	goto_if_set FLAG_BADGE08_GET, ViridianCity_Gym_EventScript_GymStatuePostVictory
	msgbox ViridianCity_Gym_Text_GymStatue
	releaseall
	end

ViridianCity_Gym_EventScript_GymStatuePostVictory::
	msgbox ViridianCity_Gym_Text_GymStatuePlayerWon
	releaseall
	end

@ ---- v3: BLUE, Viridian Gym leader (rematch). Ace = the current level cap; Gen 1-2 team (Crystal Legacy), Gen 1-3 after E4 round 2. ----
ViridianCity_Gym_EventScript_BlueLeader::
	lock
	faceplayer
	msgbox ViridianCity_Gym_Text_BlueRematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, ViridianCity_Gym_EventScript_BlueRematchNo
	message ViridianCity_Gym_Text_BlueRematchChoice
	waitmessage
	multichoice 0, 0, MULTICHOICE_REMATCH_TEAM, FALSE   @ KANTO / MIXED (Jason 2026-12-10)
	goto_if_eq VAR_RESULT, SCR_MENU_CANCEL, ViridianCity_Gym_EventScript_BlueRematchNo
	goto_if_eq VAR_RESULT, 1, ViridianCity_Gym_EventScript_BlueRematchMixed
	cleartrainerflag TRAINER_BLUE_G12
	trainerbattle_no_intro TRAINER_BLUE_G12, ViridianCity_Gym_Text_BlueRematchDefeat
	msgbox ViridianCity_Gym_Text_BlueRematchPost
	release
	end

ViridianCity_Gym_EventScript_BlueRematchMixed::
	cleartrainerflag TRAINER_BLUE_R3
	trainerbattle_no_intro TRAINER_BLUE_R3, ViridianCity_Gym_Text_BlueRematchDefeat
	msgbox ViridianCity_Gym_Text_BlueRematchPost
	release
	end

ViridianCity_Gym_EventScript_BlueRematchNo::
	msgbox ViridianCity_Gym_Text_BlueRematchNo
	release
	end
