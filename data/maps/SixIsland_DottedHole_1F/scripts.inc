SixIsland_DottedHole_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SixIsland_DottedHole_1F_OnTransition
	.byte 0

SixIsland_DottedHole_1F_OnTransition::
	setworldmapflag FLAG_WORLD_MAP_SIX_ISLAND_DOTTED_HOLE_1F
	end

SixIsland_DottedHole_B1F_EventScript_BrailleUp::
	lockall
	braillemessage Braille_Text_Up
	waitbuttonpress
	msgbox SixIsland_DottedHole_1F_Text_BrailleUp, MSGBOX_DEFAULT
	releaseall
	end

SixIsland_DottedHole_B4F_EventScript_BrailleDown::
	lockall
	braillemessage Braille_Text_Down
	waitbuttonpress
	msgbox SixIsland_DottedHole_1F_Text_BrailleDown, MSGBOX_DEFAULT
	releaseall
	end

SixIsland_DottedHole_B3F_EventScript_BrailleRight::
	lockall
	braillemessage Braille_Text_Right
	waitbuttonpress
	msgbox SixIsland_DottedHole_1F_Text_BrailleRight, MSGBOX_DEFAULT
	releaseall
	end

SixIsland_DottedHole_B2F_EventScript_BrailleLeft::
	lockall
	braillemessage Braille_Text_Left
	waitbuttonpress
	msgbox SixIsland_DottedHole_1F_Text_BrailleLeft, MSGBOX_DEFAULT
	releaseall
	end

SixIsland_DottedHole_1F_Text_BrailleUp:
	.string "The BRAILLE reads:\n"
	.string "UP$"

SixIsland_DottedHole_1F_Text_BrailleDown:
	.string "The BRAILLE reads:\n"
	.string "DOWN$"

SixIsland_DottedHole_1F_Text_BrailleRight:
	.string "The BRAILLE reads:\n"
	.string "RIGHT$"

SixIsland_DottedHole_1F_Text_BrailleLeft:
	.string "The BRAILLE reads:\n"
	.string "LEFT$"
