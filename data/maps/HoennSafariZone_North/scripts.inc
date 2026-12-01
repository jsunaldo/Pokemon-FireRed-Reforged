HoennSafariZone_North_MapScripts::
	.byte 0

HoennSafariZone_North_EventScript_Fisherman::
	msgbox HoennSafariZone_North_Text_Fisherman, MSGBOX_NPC
	end

HoennSafariZone_North_EventScript_Man::
	msgbox HoennSafariZone_North_Text_Man, MSGBOX_NPC
	end

HoennSafariZone_North_EventScript_Item8::
	finditem ITEM_CALCIUM
	end


HoennSafariZone_North_Text_Fisherman::
	.string "Nothing bites up here, but the\n"
	.string "view is worth the climb.$"

HoennSafariZone_North_Text_Man::
	.string "Ancient POKéMON sleep inside the\n"
	.string "rocks. Smash them to find out.$"
