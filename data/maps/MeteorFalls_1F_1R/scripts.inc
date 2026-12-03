MeteorFalls_1F_1R_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, MeteorFalls_1F_1R_OnLoad
	map_script MAP_SCRIPT_ON_TRANSITION, MeteorFalls_1F_1R_OnTransition
	.byte 0

@ v3-hoenn-reach: Emerald's OnLoad was dropped, so Steven's Cave mouth stayed a wall. Ids 690/696/697/698 are the converted
@ METATILE_MeteorFalls_CaveEntrance_Top/Left/Bottom/Right already in this tileset (tools_hns/htrain/extend_tileset.py).
MeteorFalls_1F_1R_OnLoad:
	call_if_set FLAG_SYS_GAME_CLEAR, MeteorFalls_1F_1R_EventScript_OpenStevensCave
	end

MeteorFalls_1F_1R_EventScript_OpenStevensCave::
	setmetatile 4, 1, 690, TRUE
	setmetatile 3, 2, 696, TRUE
	setmetatile 4, 2, 697, FALSE
	setmetatile 5, 2, 698, TRUE
	return

MeteorFalls_1F_1R_EventScript_Item0::
	finditem ITEM_TM23_IRON_TAIL
	end

MeteorFalls_1F_1R_EventScript_Item1::
	finditem ITEM_MOON_STONE
	end

MeteorFalls_1F_1R_EventScript_Item2::
	finditem ITEM_SUN_STONE
	end

MeteorFalls_1F_1R_EventScript_Item3::
	finditem ITEM_PP_UP
	end

MeteorFalls_1F_1R_EventScript_SignStub0::
	msgbox MeteorFalls_1F_1R_Text_SignStub0, MSGBOX_SIGN
	end

MeteorFalls_1F_1R_Text_SignStub0:
	.string "METEOR FALLS\p"
	.string "Watch your step on the wet rocks.$"
