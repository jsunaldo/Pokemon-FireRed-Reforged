SealedChamber_OuterRoom_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SealedChamber_OuterRoom_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, SealedChamber_OuterRoom_OnLoad
	.byte 0

SealedChamber_OuterRoom_OnTransition::
	setflag FLAG_HLEG_SEALED_VISITED
	end

SealedChamber_OuterRoom_OnLoad::
	call_if_unset FLAG_HLEG_BRAILLE_DIG, SealedChamber_OuterRoom_EventScript_CloseInnerRoomEntrance
	end

SealedChamber_OuterRoom_EventScript_CloseInnerRoomEntrance::
	setmetatile 9, 1, METATILE_Hoenn_Cave_EntranceCover, TRUE
	setmetatile 10, 1, METATILE_Hoenn_Cave_EntranceCover, TRUE
	setmetatile 11, 1, METATILE_Hoenn_Cave_EntranceCover, TRUE
	setmetatile 9, 2, METATILE_Hoenn_Cave_SealedChamberBraille_Mid, TRUE
	setmetatile 10, 2, METATILE_Hoenn_Cave_SealedChamberBraille_Mid, TRUE
	setmetatile 11, 2, METATILE_Hoenn_Cave_SealedChamberBraille_Mid, TRUE
	return

SealedChamber_OuterRoom_EventScript_BrailleABC::
	lockall
	msgbox HLeg_Braille_SealedChamber_OuterRoom_Braille_ABC, MSGBOX_DEFAULT
	release
	end

SealedChamber_OuterRoom_EventScript_BrailleGHI::
	lockall
	msgbox HLeg_Braille_SealedChamber_OuterRoom_Braille_GHI, MSGBOX_DEFAULT
	release
	end

SealedChamber_OuterRoom_EventScript_BrailleMNO::
	lockall
	msgbox HLeg_Braille_SealedChamber_OuterRoom_Braille_MNO, MSGBOX_DEFAULT
	release
	end

SealedChamber_OuterRoom_EventScript_BrailleTUV::
	lockall
	msgbox HLeg_Braille_SealedChamber_OuterRoom_Braille_TUV, MSGBOX_DEFAULT
	release
	end

SealedChamber_OuterRoom_EventScript_BrailleDEF::
	lockall
	msgbox HLeg_Braille_SealedChamber_OuterRoom_Braille_DEF, MSGBOX_DEFAULT
	release
	end

SealedChamber_OuterRoom_EventScript_BrailleJKL::
	lockall
	msgbox HLeg_Braille_SealedChamber_OuterRoom_Braille_JKL, MSGBOX_DEFAULT
	release
	end

SealedChamber_OuterRoom_EventScript_BraillePQRS::
	lockall
	msgbox HLeg_Braille_SealedChamber_OuterRoom_Braille_PQRS, MSGBOX_DEFAULT
	release
	end

SealedChamber_OuterRoom_EventScript_BrailleWXYZ::
	lockall
	msgbox HLeg_Braille_SealedChamber_OuterRoom_Braille_WXYZ, MSGBOX_DEFAULT
	release
	end

SealedChamber_OuterRoom_EventScript_BraillePeriod::
	lockall
	msgbox HLeg_Braille_SealedChamber_OuterRoom_Braille_Period, MSGBOX_DEFAULT
	release
	end

SealedChamber_OuterRoom_EventScript_BrailleComma::
	lockall
	msgbox HLeg_Braille_SealedChamber_OuterRoom_Braille_Comma, MSGBOX_DEFAULT
	release
	end

SealedChamber_OuterRoom_EventScript_BrailleDigHere::
	lockall
	msgbox HLeg_Braille_SealedChamber_OuterRoom_Braille_DigHere, MSGBOX_DEFAULT
	release
	end

SealedChamber_OuterRoom_EventScript_InnerRoomEntranceWall::
	lockall
	goto_if_set FLAG_HLEG_BRAILLE_DIG, SealedChamber_OuterRoom_EventScript_HoleInWall
	msgbox HLeg_Braille_SealedChamber_OuterRoom_Braille_DigHere, MSGBOX_DEFAULT
	releaseall
	end

SealedChamber_OuterRoom_EventScript_HoleInWall::
	msgbox HLeg_Text_BigHole, MSGBOX_DEFAULT
	release
	end

SealedChamber_OuterRoom_EventScript_DigSpot::
	lockall
	goto_if_set FLAG_HLEG_BRAILLE_DIG, EventScript_ReleaseEnd
	checkpartymove MOVE_DIG
	goto_if_eq VAR_RESULT, PARTY_SIZE, EventScript_ReleaseEnd
	bufferspeciesname STR_VAR_1, VAR_0x8004
	msgbox SealedChamber_OuterRoom_EventScript_DigSpot_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_ReleaseEnd
	playse SE_M_ROCK_THROW
	delay 30
	setmetatile 9, 1, METATILE_Hoenn_Cave_SealedChamberEntrance_TopLeft, FALSE
	setmetatile 10, 1, METATILE_Hoenn_Cave_SealedChamberEntrance_TopMid, FALSE
	setmetatile 11, 1, METATILE_Hoenn_Cave_SealedChamberEntrance_TopRight, FALSE
	setmetatile 9, 2, METATILE_Hoenn_Cave_SealedChamberEntrance_BottomLeft, TRUE
	setmetatile 10, 2, METATILE_Hoenn_Cave_SealedChamberEntrance_BottomMid, FALSE
	setmetatile 11, 2, METATILE_Hoenn_Cave_SealedChamberEntrance_BottomRight, TRUE
	special DrawWholeMapView
	playse SE_BANG
	setflag FLAG_HLEG_BRAILLE_DIG
	releaseall
	end

SealedChamber_OuterRoom_EventScript_DigSpot_Text:
	.string "The wall here sounds hollow.\p"
	.string "Have {STR_VAR_1} use DIG here?$"

SealedChamber_OuterRoom_EventScript_ShaftSign::
	lockall
	msgbox SealedChamber_OuterRoom_Text_Shaft, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EventScript_ReleaseEnd
	warp MAP_ROUTE134, 255, 26, 28
	waitstate
	releaseall
	end

SealedChamber_OuterRoom_Text_Shaft:
	.string "A narrow shaft climbs up toward\n"
	.string "daylight.\p"
	.string "Climb it?$"

