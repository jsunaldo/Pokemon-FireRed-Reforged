DesertRuins_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, DesertRuins_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, HLeg_OnResume
	map_script MAP_SCRIPT_ON_LOAD, DesertRuins_OnLoad
	.byte 0

DesertRuins_OnTransition::
	call HLeg_Regirock_OnTransition
	end

DesertRuins_OnLoad::
	call_if_unset FLAG_HLEG_REGIROCK_DONE, DesertRuins_EventScript_HideEntrance
	end

DesertRuins_EventScript_HideEntrance::
	setmetatile 7, 19, METATILE_Hoenn_Cave_EntranceCover, TRUE
	setmetatile 8, 19, METATILE_Hoenn_Cave_EntranceCover, TRUE
	setmetatile 9, 19, METATILE_Hoenn_Cave_EntranceCover, TRUE
	setmetatile 7, 20, METATILE_Hoenn_Cave_SealedChamberBraille_Mid, TRUE
	setmetatile 8, 20, METATILE_Hoenn_Cave_SealedChamberBraille_Mid, TRUE
	setmetatile 9, 20, METATILE_Hoenn_Cave_SealedChamberBraille_Mid, TRUE
	return

DesertRuins_EventScript_CaveEntranceMiddle::
	lockall
	goto_if_set FLAG_HLEG_REGIROCK_DONE, DesertRuins_EventScript_BigHoleInWall
	msgbox HLeg_Braille_DesertRuins_Braille_UseRockSmash, MSGBOX_DEFAULT
	releaseall
	end

DesertRuins_EventScript_CaveEntranceSide::
	lockall
	msgbox HLeg_Braille_DesertRuins_Braille_UseRockSmash, MSGBOX_DEFAULT
	releaseall
	end

DesertRuins_EventScript_PuzzleSpot::
	lockall
	goto_if_set FLAG_HLEG_REGIROCK_DONE, EventScript_ReleaseEnd
	checkpartymove MOVE_ROCK_SMASH
	goto_if_eq VAR_RESULT, PARTY_SIZE, EventScript_ReleaseEnd
	bufferspeciesname STR_VAR_1, VAR_0x8004
	msgbox DesertRuins_EventScript_PuzzleSpot_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_ReleaseEnd
	playse SE_M_ROCK_THROW
	delay 30
	setmetatile 7, 19, METATILE_Hoenn_Cave_SealedChamberEntrance_TopLeft, FALSE
	setmetatile 8, 19, METATILE_Hoenn_Cave_SealedChamberEntrance_TopMid, FALSE
	setmetatile 9, 19, METATILE_Hoenn_Cave_SealedChamberEntrance_TopRight, FALSE
	setmetatile 7, 20, METATILE_Hoenn_Cave_SealedChamberEntrance_BottomLeft, TRUE
	setmetatile 8, 20, METATILE_Hoenn_Cave_SealedChamberEntrance_BottomMid, FALSE
	setmetatile 9, 20, METATILE_Hoenn_Cave_SealedChamberEntrance_BottomRight, TRUE
	special DrawWholeMapView
	playse SE_BANG
	setflag FLAG_HLEG_REGIROCK_DONE
	releaseall
	end

DesertRuins_EventScript_PuzzleSpot_Text:
	.string "The wall here looks fragile.\p"
	.string "Have {STR_VAR_1} use ROCK SMASH\n"
	.string "here?$"

DesertRuins_EventScript_BigHoleInWall::
	msgbox HLeg_Text_BigHole, MSGBOX_DEFAULT
	release
	end

