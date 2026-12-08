AncientTomb_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, AncientTomb_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, HLeg_OnResume
	map_script MAP_SCRIPT_ON_LOAD, AncientTomb_OnLoad
	.byte 0

AncientTomb_OnTransition::
	call HLeg_Registeel_OnTransition
	end

AncientTomb_OnLoad::
	call_if_unset FLAG_HLEG_REGISTEEL_DONE, AncientTomb_EventScript_HideEntrance
	end

AncientTomb_EventScript_HideEntrance::
	setmetatile 7, 19, METATILE_Hoenn_Cave_EntranceCover, TRUE
	setmetatile 8, 19, METATILE_Hoenn_Cave_EntranceCover, TRUE
	setmetatile 9, 19, METATILE_Hoenn_Cave_EntranceCover, TRUE
	setmetatile 7, 20, METATILE_Hoenn_Cave_SealedChamberBraille_Mid, TRUE
	setmetatile 8, 20, METATILE_Hoenn_Cave_SealedChamberBraille_Mid, TRUE
	setmetatile 9, 20, METATILE_Hoenn_Cave_SealedChamberBraille_Mid, TRUE
	return

AncientTomb_EventScript_CaveEntranceMiddle::
	lockall
	goto_if_set FLAG_HLEG_REGISTEEL_DONE, AncientTomb_EventScript_BigHoleInWall
	msgbox HLeg_Braille_AncientTomb_Braille_ShineInTheMiddle, MSGBOX_DEFAULT
	releaseall
	end

AncientTomb_EventScript_CaveEntranceSide::
	lockall
	msgbox HLeg_Braille_AncientTomb_Braille_ShineInTheMiddle, MSGBOX_DEFAULT
	releaseall
	end

AncientTomb_EventScript_PuzzleSpot::
	lockall
	goto_if_set FLAG_HLEG_REGISTEEL_DONE, EventScript_ReleaseEnd
	checkpartymove MOVE_FLASH
	goto_if_eq VAR_RESULT, PARTY_SIZE, EventScript_ReleaseEnd
	bufferspeciesname STR_VAR_1, VAR_0x8004
	msgbox AncientTomb_EventScript_PuzzleSpot_Text, MSGBOX_YESNO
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
	setflag FLAG_HLEG_REGISTEEL_DONE
	releaseall
	end

AncientTomb_EventScript_PuzzleSpot_Text:
	.string "Something in the middle of the room\n"
	.string "glows faintly.\p"
	.string "Have {STR_VAR_1} use FLASH here?$"

AncientTomb_EventScript_BigHoleInWall::
	msgbox HLeg_Text_BigHole, MSGBOX_DEFAULT
	release
	end

