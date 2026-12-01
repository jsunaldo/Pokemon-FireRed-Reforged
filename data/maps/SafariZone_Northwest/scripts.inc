SafariZone_Northwest_MapScripts::
	.byte 0

SafariZone_Northwest_EventScript_Man::
	msgbox SafariZone_Northwest_Text_Man, MSGBOX_NPC
	end

SafariZone_Northwest_EventScript_Item1::
	finditem ITEM_TM22_SOLAR_BEAM
	end


SafariZone_Northwest_Text_Man::
	.string "A plain little FEEBAS hides in\n"
	.string "this lake. Try fishing!$"
