PokemonLeague_LoreleisRoom_MapScripts::
	map_script MAP_SCRIPT_ON_RESUME, PokemonLeague_LoreleisRoom_OnResume
	map_script MAP_SCRIPT_ON_LOAD, PokemonLeague_LoreleisRoom_OnLoad
	map_script MAP_SCRIPT_ON_TRANSITION, PokemonLeague_LoreleisRoom_OnTransition
	map_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, PokemonLeague_LoreleisRoom_OnWarp
	map_script MAP_SCRIPT_ON_FRAME_TABLE, PokemonLeague_LoreleisRoom_OnFrame
	.byte 0

PokemonLeague_LoreleisRoom_OnResume::
	setvar VAR_0x8004, 0
	call PokemonLeague_EventScript_DoLightingEffect
	end

PokemonLeague_LoreleisRoom_OnLoad::
	call_if_set FLAG_DEFEATED_LORELEI, PokemonLeague_LoreleisRoom_EventScript_SetDoorOpen
	call_if_set FLAG_E4_ROUND2_CLEARED, PokemonLeague_LoreleisRoom_EventScript_SetDoorOpen
	call_if_eq VAR_MAP_SCENE_POKEMON_LEAGUE, 1, PokemonLeague_LoreleisRoom_EventScript_CloseEntry
	end

PokemonLeague_LoreleisRoom_EventScript_CloseEntry::
	call PokemonLeague_EventScript_CloseEntry
	return

PokemonLeague_LoreleisRoom_EventScript_SetDoorOpen::
	call PokemonLeague_EventScript_SetDoorOpen
	return

PokemonLeague_LoreleisRoom_OnTransition::
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_LORELEI
	setvar VAR_OBJ_GFX_ID_1, OBJ_EVENT_GFX_LAPRAS   @ the leader's ace stands beside them
	special CheckE4Round2Era
	call_if_eq VAR_RESULT, TRUE, PokemonLeague_LoreleisRoom_EventScript_SetR2Gfx
	setworldmapflag FLAG_WORLD_MAP_POKEMON_LEAGUE_LORELEIS_ROOM
	end

PokemonLeague_LoreleisRoom_OnWarp::
	map_script_2 VAR_TEMP_1, 0, PokemonLeague_LoreleisRoom_EventScript_TurnPlayerNorth
	.2byte 0

PokemonLeague_LoreleisRoom_EventScript_TurnPlayerNorth::
	turnobject LOCALID_PLAYER, DIR_NORTH
	end

PokemonLeague_LoreleisRoom_OnFrame::
	map_script_2 VAR_MAP_SCENE_POKEMON_LEAGUE, 0, PokemonLeague_LoreleisRoom_EventScript_EnterRoom
	.2byte 0

PokemonLeague_LoreleisRoom_EventScript_EnterRoom::
	lockall
	call PokemonLeague_EventScript_EnterRoom
	setvar VAR_MAP_SCENE_POKEMON_LEAGUE, 1
	releaseall
	end

PokemonLeague_LoreleisRoom_EventScript_Lorelei::
	lock
	faceplayer
	special CheckE4Round2Era
	goto_if_eq VAR_RESULT, TRUE, PokemonLeague_LoreleisRoom_EventScript_Round2
	famechecker FAMECHECKER_LORELEI, FCPICKSTATE_COLORED, UpdatePickStateFromSpecialVar8005
	goto_if_set FLAG_DEFEATED_LORELEI, PokemonLeague_LoreleisRoom_EventScript_PostBattle
	goto_if_set FLAG_SYS_GAME_CLEAR, PokemonLeague_LoreleisRoom_EventScript_RematchGate
	famechecker FAMECHECKER_LORELEI, 0
	famechecker FAMECHECKER_LORELEI, 1
	call PokemonLeague_LoreleisRoom_EventScript_Intro
	setflag FLAG_TEMP_3
	setflag FLAG_TEMP_5
	call PokemonLeague_LoreleisRoom_EventScript_Battle
	clearflag FLAG_TEMP_5
	goto PokemonLeague_LoreleisRoom_EventScript_DefeatedLorelei
	end

@ FRLG Legacy: the post-game League only reopens once all eight KANTO GYM LEADERS
@ have been re-beaten in the current stage (tracked by the FLAG_KANTO_REMATCH_* set).
@ This single gate serves both the Elite ladder (after E4) and the Tier 3 endgame
@ (after Johto), since the tracking flags are cleared when the Johto circuit is cleared.
PokemonLeague_LoreleisRoom_EventScript_RematchGate::
	special CheckAllKantoGymsRematched
	goto_if_eq VAR_RESULT, FALSE, PokemonLeague_LoreleisRoom_EventScript_RematchLocked
	famechecker FAMECHECKER_LORELEI, 0
	famechecker FAMECHECKER_LORELEI, 1
	call PokemonLeague_LoreleisRoom_EventScript_RematchIntro
	setflag FLAG_TEMP_3
	setflag FLAG_TEMP_5
	call PokemonLeague_LoreleisRoom_EventScript_Rematch
	clearflag FLAG_TEMP_5
	goto PokemonLeague_LoreleisRoom_EventScript_DefeatedLorelei
	end

PokemonLeague_LoreleisRoom_EventScript_RematchLocked::
	msgbox PokemonLeague_LoreleisRoom_Text_RematchLocked
	closemessage
	fadescreen FADE_TO_BLACK
	warp MAP_INDIGO_PLATEAU_POKEMON_CENTER_1F, 4, 3   @ the room seals behind you: never leave the player stuck here
	waitstate
	release
	end

PokemonLeague_LoreleisRoom_EventScript_Intro::
	msgbox PokemonLeague_LoreleisRoom_Text_Intro
	return

PokemonLeague_LoreleisRoom_EventScript_RematchIntro::
	msgbox PokemonLeague_LoreleisRoom_Text_RematchIntro
	return

PokemonLeague_LoreleisRoom_EventScript_Battle::
	trainerbattle_no_intro TRAINER_ELITE_FOUR_LORELEI, PokemonLeague_LoreleisRoom_Text_Defeat
	return

PokemonLeague_LoreleisRoom_EventScript_Rematch::
	goto_if_set FLAG_E4_ROUND2_CLEARED, PokemonLeague_LoreleisRoom_EventScript_Rematch3
	trainerbattle_no_intro TRAINER_ELITE_FOUR_LORELEI_2, PokemonLeague_LoreleisRoom_Text_Defeat
	return

PokemonLeague_LoreleisRoom_EventScript_Rematch3::
	trainerbattle_no_intro TRAINER_ELITE_FOUR_LORELEI_R3, PokemonLeague_LoreleisRoom_Text_Defeat
	return

PokemonLeague_LoreleisRoom_EventScript_PostBattle::
	msgbox PokemonLeague_LoreleisRoom_Text_PostBattle
	release
	end

PokemonLeague_LoreleisRoom_EventScript_DefeatedLorelei::
	setflag FLAG_DEFEATED_LORELEI
	call PokemonLeague_EventScript_OpenDoor
	msgbox PokemonLeague_LoreleisRoom_Text_PostBattle
	release
	end

@ ---- v3 Elite Four round 2: WILL holds this room ----
PokemonLeague_LoreleisRoom_EventScript_SetR2Gfx::
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_E4_WILL
	setvar VAR_OBJ_GFX_ID_1, OBJ_EVENT_GFX_SLOWBRO   @ round 2 Will: SLOWBRO (no XATU overworld sprite)
	return

PokemonLeague_LoreleisRoom_EventScript_Round2::
	goto_if_set FLAG_E4_ROUND2_CLEARED, PokemonLeague_LoreleisRoom_EventScript_R2Cleared
	goto_if_set FLAG_DEFEATED_LORELEI, PokemonLeague_LoreleisRoom_EventScript_R2PostBattle
	msgbox PokemonLeague_LoreleisRoom_Text_R2Intro
	setflag FLAG_TEMP_3
	setflag FLAG_TEMP_5
	trainerbattle_no_intro TRAINER_E4R2_WILL, PokemonLeague_LoreleisRoom_Text_R2Defeat
	clearflag FLAG_TEMP_5
	setflag FLAG_DEFEATED_LORELEI
	call PokemonLeague_EventScript_OpenDoor
	msgbox PokemonLeague_LoreleisRoom_Text_R2PostBattle
	release
	end

PokemonLeague_LoreleisRoom_EventScript_R2PostBattle::
	msgbox PokemonLeague_LoreleisRoom_Text_R2PostBattle
	release
	end

PokemonLeague_LoreleisRoom_EventScript_R2Cleared::
	msgbox PokemonLeague_LoreleisRoom_Text_R2Cleared
	closemessage
	fadescreen FADE_TO_BLACK
	warp MAP_INDIGO_PLATEAU_POKEMON_CENTER_1F, 4, 3   @ the room seals behind you: never leave the player stuck here
	waitstate
	release
	end
