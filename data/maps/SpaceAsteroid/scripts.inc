SpaceAsteroid_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SpaceAsteroid_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, SpaceAsteroid_OnResume
	.byte 0

SpaceAsteroid_OnTransition::
	call_if_set FLAG_SPACE_FOUGHT_DEOXYS, SpaceAsteroid_EventScript_HideDeoxys
	end

SpaceAsteroid_EventScript_HideDeoxys::
	setflag FLAG_SPACE_HIDE_DEOXYS
	return

SpaceAsteroid_OnResume::
	call_if_set FLAG_SYS_SPECIAL_WILD_BATTLE, SpaceAsteroid_EventScript_TryRemoveDeoxys
	end

SpaceAsteroid_EventScript_TryRemoveDeoxys::
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_CAUGHT, EventScript_Return
	removeobject VAR_LAST_TALKED
	return

SpaceAsteroid_EventScript_Deoxys::
	goto_if_questlog EventScript_ReleaseEnd
	special QuestLog_CutRecording
	lock
	faceplayer
	call LegendScene_Deoxys
	faceplayer
	setwildbattle SPECIES_DEOXYS, LEGENDS_DEOXYS_LEVEL
	waitse
	playmoncry SPECIES_DEOXYS, CRY_MODE_ENCOUNTER
	message SpaceAsteroid_Text_DeoxysCry
	waitmessage
	waitmoncry
	delay 20
	playbgm MUS_ENCOUNTER_DEOXYS, 0
	waitbuttonpress
	setflag FLAG_SYS_SPECIAL_WILD_BATTLE
	special StartLegendaryBattle
	waitstate
	clearflag FLAG_SYS_SPECIAL_WILD_BATTLE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, SpaceAsteroid_EventScript_DeoxysDefeated
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, SpaceAsteroid_EventScript_DeoxysStays
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, SpaceAsteroid_EventScript_DeoxysStays
	setflag FLAG_SPACE_FOUGHT_DEOXYS
	release
	end

SpaceAsteroid_EventScript_DeoxysDefeated::
	setflag FLAG_SPACE_FOUGHT_DEOXYS
	setvar VAR_0x8004, SPECIES_DEOXYS
	goto EventScript_MonFlewAway
	end

SpaceAsteroid_EventScript_DeoxysStays::
	msgbox SpaceAsteroid_Text_DeoxysStays
	release
	end

SpaceAsteroid_EventScript_Stone::
	msgbox SpaceAsteroid_Text_Stone, MSGBOX_SIGN
	end

SpaceAsteroid_EventScript_ItemStarPiece::
	finditem ITEM_STAR_PIECE
	end

SpaceAsteroid_EventScript_Capsule::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	msgbox SpaceAsteroid_Text_CapsuleAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, SpaceAsteroid_EventScript_CapsuleStay
	msgbox SpaceAsteroid_Text_CapsuleLiftoff
	closemessage
	playse SE_M_HYPER_BEAM
	setvar VAR_0x8004, 2
	setvar VAR_0x8005, 2
	setvar VAR_0x8006, 12
	setvar VAR_0x8007, 3
	special ShakeScreen
	delay 40
	fadescreenspeed FADE_TO_WHITE, 6
	playse SE_M_TELEPORT
	waitse
	warpsilent MAP_MOSSDEEP_CITY_SPACE_CENTER_1F, 7, 3
	waitstate
	release
	end

SpaceAsteroid_EventScript_CapsuleStay::
	release
	end
