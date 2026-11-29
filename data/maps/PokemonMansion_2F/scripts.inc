PokemonMansion_2F_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, PokemonMansion_2F_OnLoad
	.byte 0

PokemonMansion_2F_OnLoad::
	call_if_set FLAG_POKEMON_MANSION_SWITCH_STATE, PokemonMansion_EventScript_PressSwitch_2F
	end

PokemonMansion_2F_EventScript_Statue::
	lockall
	setvar VAR_0x8004, 1
	call PokemonMansion_EventScript_SecretSwitch
	playse SE_UNLOCK
	special DrawWholeMapView
	waitse
	releaseall
	end

PokemonMansion_2F_EventScript_DiaryJuly5th::
	msgbox PokemonMansion_1F_Text_NewMonDiscoveredInGuyanaJungle, MSGBOX_SIGN
	end

PokemonMansion_2F_EventScript_DiaryJuly10th::
	msgbox PokemonMansion_1F_Text_ChristenedDiscoveredMonMew, MSGBOX_SIGN
	end

PokemonMansion_2F_EventScript_Arnie::
	trainerbattle_single TRAINER_BURGLAR_ARNIE, PokemonMansion_1F_Text_ArnieIntro, PokemonMansion_1F_Text_ArnieDefeat
	msgbox PokemonMansion_1F_Text_ArniePostBattle, MSGBOX_AUTOCLOSE
	end

PokemonMansion_2F_EventScript_ProfOak::
	lock
	faceplayer
	msgbox PokemonMansion_2F_Text_OakChallenge
	call_if_eq VAR_STARTER_MON, 1, PokemonMansion_2F_EventScript_OakBattleSquirtle
	call_if_eq VAR_STARTER_MON, 0, PokemonMansion_2F_EventScript_OakBattleBulbasaur
	call_if_eq VAR_STARTER_MON, 2, PokemonMansion_2F_EventScript_OakBattleCharmander
	msgbox PokemonMansion_2F_Text_OakAfterBattle
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_HIDE_MANSION_OAK
	removeobject VAR_LAST_TALKED
	clearflag FLAG_HIDE_MANSION_MEW
	clearflag FLAG_HIDE_OAK_IN_HIS_LAB
	setflag FLAG_DEFEATED_MANSION_OAK
	fadescreen FADE_FROM_BLACK
	release
	end

@ Oak fields the two starters the player did NOT pick (VAR_STARTER_MON as the player's own pick: 0 Bulbasaur, 1 Squirtle, 2 Charmander).
PokemonMansion_2F_EventScript_OakBattleSquirtle::
	trainerbattle_no_intro TRAINER_PROF_OAK, PokemonMansion_2F_Text_OakDefeat
	return

PokemonMansion_2F_EventScript_OakBattleBulbasaur::
	trainerbattle_no_intro TRAINER_PROF_OAK_BULBASAUR, PokemonMansion_2F_Text_OakDefeat
	return

PokemonMansion_2F_EventScript_OakBattleCharmander::
	trainerbattle_no_intro TRAINER_PROF_OAK_CHARMANDER, PokemonMansion_2F_Text_OakDefeat
	return
