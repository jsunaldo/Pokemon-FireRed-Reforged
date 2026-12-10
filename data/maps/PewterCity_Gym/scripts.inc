PewterCity_Gym_MapScripts::
	.byte 0

PewterCity_Gym_EventScript_Brock::
	famechecker FAMECHECKER_BROCK, FCPICKSTATE_COLORED, UpdatePickStateFromSpecialVar8005
	trainerbattle_single TRAINER_LEADER_BROCK, PewterCity_Gym_Text_BrockIntro, PewterCity_Gym_Text_BrockDefeat, PewterCity_Gym_EventScript_DefeatedBrock, NO_MUSIC
	goto_if_unset FLAG_GOT_TM39_FROM_BROCK, PewterCity_Gym_EventScript_GiveTM39
	goto_if_set FLAG_SYS_GAME_CLEAR, PewterCity_Gym_EventScript_BrockRematch
	msgbox PewterCity_Gym_Text_BrockPostBattle
	release
	end

PewterCity_Gym_EventScript_DefeatedBrock::
	famechecker FAMECHECKER_BROCK, 1
	setflag FLAG_DEFEATED_BROCK
	setflag FLAG_BADGE01_GET
	setvar VAR_MAP_SCENE_PEWTER_CITY, 1
	setflag FLAG_HIDE_PEWTER_CITY_GYM_GUIDE
	clearflag FLAG_HIDE_PEWTER_CITY_RUNNING_SHOES_GUY
	call_if_set FLAG_SYS_B_DASH, PewterCity_Gym_EventScript_SkipShoesAide
	set_gym_trainers 1
	goto PewterCity_Gym_EventScript_GiveTM39
	end

PewterCity_Gym_EventScript_GiveTM39::
	msgbox PewterCity_Gym_Text_TakeThisWithYou
	checkitemspace ITEM_TM39
	goto_if_eq VAR_RESULT, FALSE, PewterCity_Gym_EventScript_NoRoomForTM39
	giveitem_msg PewterCity_Gym_Text_ReceivedTM39FromBrock, ITEM_TM39
	setflag FLAG_GOT_TM39_FROM_BROCK
	msgbox PewterCity_Gym_Text_ExplainTM39
	release
	end

PewterCity_Gym_EventScript_NoRoomForTM39::
	msgbox PewterCity_Gym_Text_DontHaveRoomForThis
	release
	end

PewterCity_Gym_EventScript_Liam::
	trainerbattle_single TRAINER_CAMPER_LIAM, PewterCity_Gym_Text_LiamIntro, PewterCity_Gym_Text_LiamDefeat
	msgbox PewterCity_Gym_Text_LiamPostBattle, MSGBOX_AUTOCLOSE
	end

PewterCity_Gym_EventScript_GymGuy::
	lock
	faceplayer
	goto_if_set FLAG_DEFEATED_BROCK, PewterCity_Gym_EventScript_GymGuyPostVictory
	msgbox PewterCity_Gym_Text_LetMeTakeYouToTheTop, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, PewterCity_Gym_EventScript_GymGuyTakeMeToTop
	goto_if_eq VAR_RESULT, NO, PewterCity_Gym_EventScript_GymGuyDontTakeMeToTop
	end

PewterCity_Gym_EventScript_GymGuyPostVictory::
	msgbox PewterCity_Gym_Text_YoureChampMaterial
	msgbox PewterCity_Gym_Text_LeadersMatchYourBadges
	release
	end

PewterCity_Gym_EventScript_GymGuyTakeMeToTop::
	msgbox PewterCity_Gym_Text_LetsGetHappening
	goto PewterCity_Gym_EventScript_GymGuyAdvice
	end

PewterCity_Gym_EventScript_GymGuyDontTakeMeToTop::
	msgbox PewterCity_Gym_Text_ItsFreeLetsGetHappening
	goto PewterCity_Gym_EventScript_GymGuyAdvice
	end

PewterCity_Gym_EventScript_GymGuyAdvice::
	msgbox PewterCity_Gym_Text_LeadersMatchYourBadges
	msgbox PewterCity_Gym_Text_TryDifferentPartyOrders
	release
	end

PewterCity_Gym_EventScript_GymStatue::
	lockall
	goto_if_set FLAG_BADGE01_GET, PewterCity_Gym_EventScript_GymStatuePostVictory
	msgbox PewterCity_Gym_Text_GymStatue
	releaseall
	end

PewterCity_Gym_EventScript_GymStatuePostVictory::
	msgbox PewterCity_Gym_Text_GymStatuePlayerWon
	releaseall
	end

PewterCity_Gym_EventScript_BrockRematch::
	msgbox PewterCity_Gym_Text_BrockRematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, PewterCity_Gym_EventScript_BrockRematchDeclined
@ Jason 2026-12-09: rematch any time after the first Champion win; every time ask KANTO team (yes) or MIXED team (no).
@ Both scale to the current level cap. Nothing here gates the League or sets a flag another system reads.
	message PewterCity_Gym_Text_BrockRematchChoice
	waitmessage
	multichoice 0, 0, MULTICHOICE_REMATCH_TEAM, FALSE   @ KANTO / MIXED (Jason 2026-12-10)
	goto_if_eq VAR_RESULT, SCR_MENU_CANCEL, PewterCity_Gym_EventScript_BrockRematchDeclined
	goto_if_eq VAR_RESULT, 1, PewterCity_Gym_EventScript_BrockRematchMixed
	cleartrainerflag TRAINER_LEADER_BROCK_REMATCH
	trainerbattle_no_intro TRAINER_LEADER_BROCK_REMATCH, PewterCity_Gym_Text_BrockRematchDefeat
	msgbox PewterCity_Gym_Text_BrockRematchPost
	release
	end

PewterCity_Gym_EventScript_BrockRematchDeclined::
	msgbox PewterCity_Gym_Text_BrockRematchNo
	release
	end

PewterCity_Gym_EventScript_BrockRematchMixed::
	cleartrainerflag TRAINER_LEADER_BROCK_R3
	trainerbattle_no_intro TRAINER_LEADER_BROCK_R3, PewterCity_Gym_Text_BrockRematchDefeat
	msgbox PewterCity_Gym_Text_BrockRematchPost
	release
	end

@ v3: Mom gives the RUNNING SHOES in Pallet Town, so Oak's aide only comes to Pewter for saves without them.
PewterCity_Gym_EventScript_SkipShoesAide::
	setvar VAR_MAP_SCENE_PEWTER_CITY, 2
	setflag FLAG_HIDE_PEWTER_CITY_RUNNING_SHOES_GUY
	return
