FourIsland_LoreleisHouse_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, FourIsland_LoreleisHouse_OnTransition
	.byte 0

FourIsland_LoreleisHouse_OnTransition::
	special UpdateLoreleiDollCollection
	@ v3 E4 round 2: Lorelei has left the League; from round 2 on she is home for rematches.
	special CheckE4Round2Era
	call_if_eq VAR_RESULT, TRUE, FourIsland_LoreleisHouse_EventScript_ShowLorelei
	end

FourIsland_LoreleisHouse_EventScript_Lorelei::
	lock
	faceplayer
	special CheckE4Round2Era
	goto_if_eq VAR_RESULT, TRUE, FourIsland_LoreleisHouse_EventScript_LoreleiRematch
	goto_if_set FLAG_TALKED_TO_LORELEI_AFTER_WAREHOUSE, FourIsland_LoreleisHouse_EventScript_Lorelei3
	goto_if_set FLAG_DEFEATED_ROCKETS_IN_WAREHOUSE, FourIsland_LoreleisHouse_EventScript_Lorelei2
	msgbox FourIsland_LoreleisHouse_Text_IfAnythingWereToHappenToIsland
	release
	end

FourIsland_LoreleisHouse_EventScript_Lorelei2::
	setflag FLAG_TALKED_TO_LORELEI_AFTER_WAREHOUSE
	msgbox FourIsland_LoreleisHouse_Text_IllReturnToLeagueInShortWhile
	release
	end

FourIsland_LoreleisHouse_EventScript_Lorelei3::
	msgbox FourIsland_LoreleisHouse_Text_WillDoWhatICanHereAndNow
	release
	end

FourIsland_LoreleisHouse_EventScript_Doll::
	lock
	msgbox FourIsland_LoreleisHouse_Text_StuffedMonDollsGalore
	release
	end

FourIsland_LoreleisHouse_EventScript_ShowLorelei::
	clearflag FLAG_HIDE_LORELEI_IN_HER_HOUSE
	return

@ ---- v3: LORELEI rematch at home. Ace = the current level cap. ----
FourIsland_LoreleisHouse_EventScript_LoreleiRematch::
	msgbox FourIsland_LoreleisHouse_Text_RematchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FourIsland_LoreleisHouse_EventScript_RematchNo
	goto_if_set FLAG_E4_ROUND2_CLEARED, FourIsland_LoreleisHouse_EventScript_Rematch3
	cleartrainerflag TRAINER_LORELEI_HOUSE
	trainerbattle_no_intro TRAINER_LORELEI_HOUSE, FourIsland_LoreleisHouse_Text_RematchDefeat
	msgbox FourIsland_LoreleisHouse_Text_RematchPost
	release
	end

FourIsland_LoreleisHouse_EventScript_Rematch3::
	cleartrainerflag TRAINER_LORELEI_HOUSE_R3
	trainerbattle_no_intro TRAINER_LORELEI_HOUSE_R3, FourIsland_LoreleisHouse_Text_RematchDefeat
	msgbox FourIsland_LoreleisHouse_Text_RematchPost
	release
	end

FourIsland_LoreleisHouse_EventScript_RematchNo::
	msgbox FourIsland_LoreleisHouse_Text_RematchNo
	release
	end
