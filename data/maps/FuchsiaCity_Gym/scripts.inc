FuchsiaCity_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, FuchsiaCity_Gym_OnTransition
	.byte 0

@ v3 E4 round 2: after the game is cleared Koga has left for the Indigo Plateau and JANINE holds the gym (Gen 1-2 rematch tier).
FuchsiaCity_Gym_OnTransition::
	goto_if_unset FLAG_SYS_GAME_CLEAR, FuchsiaCity_Gym_OnTransitionEnd
	setflag FLAG_HIDE_FUCHSIA_KOGA
	setobjectxyperm LOCALID_FUCHSIA_GYM_JANINE, 7, 13
	setobjectmovementtype LOCALID_FUCHSIA_GYM_JANINE, MOVEMENT_TYPE_FACE_DOWN
FuchsiaCity_Gym_OnTransitionEnd::
	end

FuchsiaCity_Gym_EventScript_Koga::
	famechecker FAMECHECKER_KOGA, FCPICKSTATE_COLORED, UpdatePickStateFromSpecialVar8005
	goto_if_set FLAG_DEFEATED_KOGA, FuchsiaCity_Gym_EventScript_KogaAfterBattle
	@ FRLG Legacy: Koga's team scales to your badge count (flexible gym order).
	special GetPlayerGymBadgeCount
	goto_if_eq VAR_RESULT, 3, FuchsiaCity_Gym_EventScript_KogaBattleB3
	goto_if_eq VAR_RESULT, 5, FuchsiaCity_Gym_EventScript_KogaBattleB5
	goto_if_ge VAR_RESULT, 6, FuchsiaCity_Gym_EventScript_KogaBattleB6
	trainerbattle_single TRAINER_LEADER_KOGA, FuchsiaCity_Gym_Text_KogaIntro, FuchsiaCity_Gym_Text_KogaDefeat, FuchsiaCity_Gym_EventScript_DefeatedKoga, NO_MUSIC
	goto FuchsiaCity_Gym_EventScript_KogaAfterBattle
	end

FuchsiaCity_Gym_EventScript_KogaBattleB3::
	trainerbattle_single TRAINER_LEADER_KOGA_B3, FuchsiaCity_Gym_Text_KogaIntro, FuchsiaCity_Gym_Text_KogaDefeat, FuchsiaCity_Gym_EventScript_DefeatedKoga, NO_MUSIC
	goto FuchsiaCity_Gym_EventScript_KogaAfterBattle
	end

FuchsiaCity_Gym_EventScript_KogaBattleB5::
	trainerbattle_single TRAINER_LEADER_KOGA_B5, FuchsiaCity_Gym_Text_KogaIntro, FuchsiaCity_Gym_Text_KogaDefeat, FuchsiaCity_Gym_EventScript_DefeatedKoga, NO_MUSIC
	goto FuchsiaCity_Gym_EventScript_KogaAfterBattle
	end

FuchsiaCity_Gym_EventScript_KogaBattleB6::
	trainerbattle_single TRAINER_LEADER_KOGA_B6, FuchsiaCity_Gym_Text_KogaIntro, FuchsiaCity_Gym_Text_KogaDefeat, FuchsiaCity_Gym_EventScript_DefeatedKoga, NO_MUSIC
	goto FuchsiaCity_Gym_EventScript_KogaAfterBattle
	end

FuchsiaCity_Gym_EventScript_KogaAfterBattle::
	goto_if_unset FLAG_GOT_TM06_FROM_KOGA, FuchsiaCity_Gym_EventScript_GiveTM06
	goto_if_set FLAG_SYS_GAME_CLEAR, FuchsiaCity_Gym_EventScript_KogaRematch
	msgbox FuchsiaCity_Gym_Text_KogaPostBattle
	release
	end

FuchsiaCity_Gym_EventScript_DefeatedKoga::
	famechecker FAMECHECKER_KOGA, 1
	clearflag FLAG_HIDE_FAME_CHECKER_KOGA_JOURNAL
	setflag FLAG_DEFEATED_KOGA
	setflag FLAG_BADGE05_GET
	set_gym_trainers 5
	goto FuchsiaCity_Gym_EventScript_GiveTM06
	end

FuchsiaCity_Gym_EventScript_GiveTM06::
	msgbox FuchsiaCity_Gym_Text_KogaExplainSoulBadge
	checkitemspace ITEM_TM06
	goto_if_eq VAR_RESULT, FALSE, FuchsiaCity_Gym_EventScript_NoRoomForTM06
	giveitem_msg FuchsiaCity_Gym_Text_ReceivedTM06FromKoga, ITEM_TM06
	setflag FLAG_GOT_TM06_FROM_KOGA
	msgbox FuchsiaCity_Gym_Text_KogaExplainTM06
	release
	end

FuchsiaCity_Gym_EventScript_NoRoomForTM06::
	msgbox FuchsiaCity_Gym_Text_MakeSpaceForThis
	release
	end

FuchsiaCity_Gym_EventScript_Phil::
	trainerbattle_single TRAINER_TAMER_PHIL, FuchsiaCity_Gym_Text_PhilIntro, FuchsiaCity_Gym_Text_PhilDefeat
	msgbox FuchsiaCity_Gym_Text_PhilPostBattle, MSGBOX_AUTOCLOSE
	end

FuchsiaCity_Gym_EventScript_Edgar::
	trainerbattle_single TRAINER_TAMER_EDGAR, FuchsiaCity_Gym_Text_EdgarIntro, FuchsiaCity_Gym_Text_EdgarDefeat
	msgbox FuchsiaCity_Gym_Text_EdgarPostBattle, MSGBOX_AUTOCLOSE
	end

FuchsiaCity_Gym_EventScript_Kirk::
	trainerbattle_single TRAINER_JUGGLER_KIRK, FuchsiaCity_Gym_Text_KirkIntro, FuchsiaCity_Gym_Text_KirkDefeat
	famechecker FAMECHECKER_KOGA, 2
	msgbox FuchsiaCity_Gym_Text_KirkPostBattle, MSGBOX_AUTOCLOSE
	end

FuchsiaCity_Gym_EventScript_Shawn::
	trainerbattle_single TRAINER_JUGGLER_SHAWN, FuchsiaCity_Gym_Text_ShawnIntro, FuchsiaCity_Gym_Text_ShawnDefeat
	msgbox FuchsiaCity_Gym_Text_ShawnPostBattle, MSGBOX_AUTOCLOSE
	end

FuchsiaCity_Gym_EventScript_Kayden::
	trainerbattle_single TRAINER_JUGGLER_KAYDEN, FuchsiaCity_Gym_Text_KaydenIntro, FuchsiaCity_Gym_Text_KaydenDefeat
	msgbox FuchsiaCity_Gym_Text_KaydenPostBattle, MSGBOX_AUTOCLOSE
	end

FuchsiaCity_Gym_EventScript_Nate::
	trainerbattle_single TRAINER_JUGGLER_NATE, FuchsiaCity_Gym_Text_NateIntro, FuchsiaCity_Gym_Text_NateDefeat
	msgbox FuchsiaCity_Gym_Text_NatePostBattle, MSGBOX_AUTOCLOSE
	end

@ FRLG Legacy: Janine, KOGA's daughter — optional tribute battle (Yellow Legacy parity).
FuchsiaCity_Gym_EventScript_Janine::
	goto_if_set FLAG_SYS_GAME_CLEAR, FuchsiaCity_Gym_EventScript_JanineLeaderCheck
FuchsiaCity_Gym_EventScript_JanineTribute::
	trainerbattle_single TRAINER_JANINE, FuchsiaCity_Gym_Text_JanineIntro, FuchsiaCity_Gym_Text_JanineDefeat
	msgbox FuchsiaCity_Gym_Text_JaninePostBattle, MSGBOX_AUTOCLOSE
	end

FuchsiaCity_Gym_EventScript_GymGuy::
	lock
	faceplayer
	goto_if_set FLAG_DEFEATED_KOGA, FuchsiaCity_Gym_EventScript_GymGuyPostVictory
	msgbox FuchsiaCity_Gym_Text_GymGuyAdvice
	release
	end

FuchsiaCity_Gym_EventScript_GymGuyPostVictory::
	msgbox FuchsiaCity_Gym_Text_GymGuyPostVictory
	release
	end

FuchsiaCity_Gym_EventScript_GymStatue::
	lockall
	goto_if_set FLAG_BADGE05_GET, FuchsiaCity_Gym_EventScript_GymStatuePostVictory
	msgbox FuchsiaCity_Gym_Text_GymStatue
	releaseall
	end

FuchsiaCity_Gym_EventScript_GymStatuePostVictory::
	msgbox FuchsiaCity_Gym_Text_GymStatuePlayerWon
	releaseall
	end

FuchsiaCity_Gym_EventScript_KogaRematch::
	msgbox FuchsiaCity_Gym_Text_KogaRematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FuchsiaCity_Gym_EventScript_KogaRematchDeclined
@ Unreachable postgame (Koga has left); kept consistent with the other gyms: KANTO team (yes) or MIXED team (no), no flags set.
	message FuchsiaCity_Gym_Text_KogaRematchChoice
	waitmessage
	multichoice 0, 0, MULTICHOICE_REMATCH_TEAM, FALSE   @ KANTO / MIXED (Jason 2026-12-10)
	goto_if_eq VAR_RESULT, SCR_MENU_CANCEL, FuchsiaCity_Gym_EventScript_KogaRematchDeclined
	goto_if_eq VAR_RESULT, 1, FuchsiaCity_Gym_EventScript_KogaRematchMixed
	cleartrainerflag TRAINER_LEADER_KOGA_REMATCH
	trainerbattle_no_intro TRAINER_LEADER_KOGA_REMATCH, FuchsiaCity_Gym_Text_KogaRematchDefeat
	msgbox FuchsiaCity_Gym_Text_KogaRematchPost
	release
	end

FuchsiaCity_Gym_EventScript_KogaRematchDeclined::
	msgbox FuchsiaCity_Gym_Text_KogaRematchNo
	release
	end

FuchsiaCity_Gym_EventScript_KogaRematchMixed::
	cleartrainerflag TRAINER_LEADER_KOGA_R3
	trainerbattle_no_intro TRAINER_LEADER_KOGA_R3, FuchsiaCity_Gym_Text_KogaRematchDefeat
	msgbox FuchsiaCity_Gym_Text_KogaRematchPost
	release
	end

@ ---- v3: JANINE, Fuchsia Gym leader (rematch). Ace = the current level cap; Gen 1-2 team (Crystal Legacy), Gen 1-3 after E4 round 2. ----
FuchsiaCity_Gym_EventScript_JanineLeaderCheck::
	goto_if_defeated TRAINER_JANINE, FuchsiaCity_Gym_EventScript_JanineLeader
	goto FuchsiaCity_Gym_EventScript_JanineTribute

FuchsiaCity_Gym_EventScript_JanineLeader::
	lock
	faceplayer
	msgbox FuchsiaCity_Gym_Text_JanineRematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FuchsiaCity_Gym_EventScript_JanineRematchNo
	message FuchsiaCity_Gym_Text_JanineRematchChoice
	waitmessage
	multichoice 0, 0, MULTICHOICE_REMATCH_TEAM, FALSE   @ KANTO / MIXED (Jason 2026-12-10)
	goto_if_eq VAR_RESULT, SCR_MENU_CANCEL, FuchsiaCity_Gym_EventScript_JanineRematchNo
	goto_if_eq VAR_RESULT, 1, FuchsiaCity_Gym_EventScript_JanineRematchMixed
	cleartrainerflag TRAINER_JANINE_G12
	trainerbattle_no_intro TRAINER_JANINE_G12, FuchsiaCity_Gym_Text_JanineRematchDefeat
	msgbox FuchsiaCity_Gym_Text_JanineRematchPost
	release
	end

FuchsiaCity_Gym_EventScript_JanineRematchMixed::
	cleartrainerflag TRAINER_JANINE_R3
	trainerbattle_no_intro TRAINER_JANINE_R3, FuchsiaCity_Gym_Text_JanineRematchDefeat
	msgbox FuchsiaCity_Gym_Text_JanineRematchPost
	release
	end

FuchsiaCity_Gym_EventScript_JanineRematchNo::
	msgbox FuchsiaCity_Gym_Text_JanineRematchNo
	release
	end
