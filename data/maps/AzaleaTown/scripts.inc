AzaleaTown_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, AzaleaTown_OnTransition
	.byte 0

AzaleaTown_EventScript_Gramps::
	lock
	faceplayer
	msgbox AzaleaTown_Text_Gramps, MSGBOX_DEFAULT
	release
	end

AzaleaTown_EventScript_Youngster::
	lock
	faceplayer
	msgbox AzaleaTown_Text_Youngster, MSGBOX_DEFAULT
	release
	end

AzaleaTown_EventScript_Lass::
	lock
	faceplayer
	msgbox AzaleaTown_Text_Lass, MSGBOX_DEFAULT
	release
	end

AzaleaTown_Text_Gramps:
	.string "Folks say TEAM ROCKET fell apart,\n"
	.string "yet a pack of them showed up and\l"
	.string "raided our SLOWPOKE WELL.\p"
	.string "A trainer named GOLD stopped them.\n"
	.string "The SLOWPOKE are back to napping.$"

AzaleaTown_Text_Youngster:
	.string "The ROCKETs were all over town the\n"
	.string "other day, and they were mean!\p"
	.string "Then GOLD went into the WELL and\n"
	.string "they were gone in no time!\p"
	.string "I want to be a trainer like GOLD\n"
	.string "someday.$"

AzaleaTown_Text_Lass:
	.string "TEAM ROCKET disbanded not long ago,\n"
	.string "so we never thought we would see\l"
	.string "them again.\p"
	.string "Thanks to GOLD, they never got the\n"
	.string "SLOWPOKE TAILs they were after.$"
