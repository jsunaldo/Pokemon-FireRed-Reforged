IslandCave_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, IslandCave_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, HLeg_OnResume
	map_script MAP_SCRIPT_ON_LOAD, IslandCave_OnLoad
	map_script MAP_SCRIPT_ON_FRAME_TABLE, IslandCave_OnFrame
	.byte 0

IslandCave_OnTransition::
	call HLeg_Regice_OnTransition
	call IslandCave_EventScript_ClearSteps
	end

IslandCave_OnLoad::
	call_if_unset FLAG_HLEG_REGICE_DONE, IslandCave_EventScript_HideEntrance
	end

IslandCave_EventScript_HideEntrance::
	setmetatile 7, 19, METATILE_Hoenn_Cave_EntranceCover, TRUE
	setmetatile 8, 19, METATILE_Hoenn_Cave_EntranceCover, TRUE
	setmetatile 9, 19, METATILE_Hoenn_Cave_EntranceCover, TRUE
	setmetatile 7, 20, METATILE_Hoenn_Cave_SealedChamberBraille_Mid, TRUE
	setmetatile 8, 20, METATILE_Hoenn_Cave_SealedChamberBraille_Mid, TRUE
	setmetatile 9, 20, METATILE_Hoenn_Cave_SealedChamberBraille_Mid, TRUE
	return

IslandCave_EventScript_ClearSteps::
	setvar VAR_HLEG_REGICE_STEPS_1, 0
	setvar VAR_HLEG_REGICE_STEPS_2, 0
	setvar VAR_HLEG_REGICE_STEPS_3, 0
	setvar VAR_HLEG_REGICE_ACTIVE, 0
	return

IslandCave_EventScript_CaveEntranceMiddle::
	lockall
	goto_if_set FLAG_HLEG_REGICE_DONE, IslandCave_EventScript_BigHoleInWall
	msgbox HLeg_Braille_IslandCave_Braille_RunLapAroundWall, MSGBOX_DEFAULT
	call IslandCave_EventScript_ClearSteps
	setvar VAR_HLEG_REGICE_ACTIVE, 1
	releaseall
	end

IslandCave_EventScript_CaveEntranceSide::
	lockall
	msgbox HLeg_Braille_IslandCave_Braille_RunLapAroundWall, MSGBOX_DEFAULT
	goto_if_set FLAG_HLEG_REGICE_DONE, EventScript_ReleaseEnd
	call IslandCave_EventScript_ClearSteps
	setvar VAR_HLEG_REGICE_ACTIVE, 1
	releaseall
	end

IslandCave_OnFrame:
	map_script_2 VAR_HLEG_REGICE_ACTIVE, 1, IslandCave_EventScript_LapCheck
	.2byte 0

IslandCave_EventScript_LapCheck::
	specialvar VAR_RESULT, HLeg_RegiceStep
	goto_if_eq VAR_RESULT, 1, IslandCave_EventScript_LapDone
	goto_if_eq VAR_RESULT, 2, IslandCave_EventScript_LapFailed
	end

IslandCave_EventScript_LapFailed::
	call IslandCave_EventScript_ClearSteps
	end

IslandCave_EventScript_LapDone::
	lockall
	call IslandCave_EventScript_ClearSteps
	setmetatile 7, 19, METATILE_Hoenn_Cave_SealedChamberEntrance_TopLeft, FALSE
	setmetatile 8, 19, METATILE_Hoenn_Cave_SealedChamberEntrance_TopMid, FALSE
	setmetatile 9, 19, METATILE_Hoenn_Cave_SealedChamberEntrance_TopRight, FALSE
	setmetatile 7, 20, METATILE_Hoenn_Cave_SealedChamberEntrance_BottomLeft, TRUE
	setmetatile 8, 20, METATILE_Hoenn_Cave_SealedChamberEntrance_BottomMid, FALSE
	setmetatile 9, 20, METATILE_Hoenn_Cave_SealedChamberEntrance_BottomRight, TRUE
	special DrawWholeMapView
	playse SE_BANG
	setflag FLAG_HLEG_REGICE_DONE
	releaseall
	end

IslandCave_EventScript_BigHoleInWall::
	msgbox HLeg_Text_BigHole, MSGBOX_DEFAULT
	release
	end

