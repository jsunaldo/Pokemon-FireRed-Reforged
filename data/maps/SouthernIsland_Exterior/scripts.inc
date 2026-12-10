SouthernIsland_Exterior_MapScripts::
	.byte 0

SouthernIsland_Exterior_EventScript_Sailor::
	lock
	faceplayer
	msgbox SouthernIsland_Exterior_Text_Back, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, SouthernIsland_Exterior_EventScript_Stay
	msgbox SouthernIsland_Exterior_Text_Cast, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	warp MAP_LILYCOVE_CITY_HARBOR, 255, 11, 13
	waitstate
	release
	end

SouthernIsland_Exterior_EventScript_Stay::
	msgbox SouthernIsland_Exterior_Text_Stay, MSGBOX_DEFAULT
	release
	end

SouthernIsland_Exterior_Text_Back:
	.string "Ready to head back to LILYCOVE?$"

SouthernIsland_Exterior_Text_Cast:
	.string "All aboard. Hold on tight!$"

SouthernIsland_Exterior_Text_Stay:
	.string "Take your time. I'll be here.$"

SouthernIsland_Exterior_EventScript_Sign::
	msgbox SouthernIsland_Exterior_Text_Sign, MSGBOX_SIGN
	end
