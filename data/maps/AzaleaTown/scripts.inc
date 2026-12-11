AzaleaTown_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, AzaleaTown_OnTransition
	.byte 0

AzaleaTown_EventScript_Gramps::
	lock
	faceplayer
	goto_if_defeated TRAINER_ROCKET2_WELL_LEADER, AzaleaTown_EventScript_GrampsCleared
	goto_if_set FLAG_DEFEATED_ROCKETS_IN_WAREHOUSE, AzaleaTown_EventScript_GrampsLate
	msgbox AzaleaTown_Text_Gramps, MSGBOX_DEFAULT
	release
	end

@ after the FIVE ISLAND warehouse is cleared, the fled Rockets hide in the WELL again
@ the fled Rockets were beaten and left the WELL for good
AzaleaTown_EventScript_GrampsCleared::
	msgbox AzaleaTown_Text_GrampsCleared, MSGBOX_DEFAULT
	release
	end

AzaleaTown_EventScript_GrampsLate::
	msgbox AzaleaTown_Text_GrampsLate, MSGBOX_DEFAULT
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
	goto_if_defeated TRAINER_ROCKET2_WELL_LEADER, AzaleaTown_EventScript_LassCleared
	goto_if_set FLAG_DEFEATED_ROCKETS_IN_WAREHOUSE, AzaleaTown_EventScript_LassLate
	msgbox AzaleaTown_Text_Lass, MSGBOX_DEFAULT
	release
	end

AzaleaTown_EventScript_LassCleared::
	msgbox AzaleaTown_Text_LassCleared, MSGBOX_DEFAULT
	release
	end

AzaleaTown_EventScript_LassLate::
	msgbox AzaleaTown_Text_LassLate, MSGBOX_DEFAULT
	release
	end

AzaleaTown_Text_Gramps:
	.string "Folks say TEAM ROCKET fell apart,\n"
	.string "yet a pack of them showed up and\l"
	.string "raided our SLOWPOKE WELL.\p"
	.string "A trainer named GOLD stopped them.\n"
	.string "The SLOWPOKE are back to napping.$"

AzaleaTown_Text_GrampsLate:
	.string "GOLD drove TEAM ROCKET out of our\n"
	.string "SLOWPOKE WELL once.\p"
	.string "Now I hear some of them have crept\n"
	.string "back down there.\p"
	.string "The SLOWPOKE can't nap in peace.$"

AzaleaTown_Text_GrampsCleared:
	.string "A few ROCKETs crept back down into\n"
	.string "our SLOWPOKE WELL, but a trainer\l"
	.string "ran them off for good.\p"
	.string "Not a single one is left down there.\n"
	.string "The SLOWPOKE are napping in peace.$"

AzaleaTown_Text_LassCleared:
	.string "TEAM ROCKET is out of the SLOWPOKE\n"
	.string "WELL again. All of them, this time!\p"
	.string "GOLD stopped them once, and you\n"
	.string "finished the job. Thank you!$"

AzaleaTown_Text_LassLate:
	.string "TEAM ROCKET disbanded not long ago,\n"
	.string "but some of them are hiding in the\l"
	.string "SLOWPOKE WELL again.\p"
	.string "GOLD stopped them once. Somebody\n"
	.string "has to do it again!$"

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

AzaleaTown_EventScript_GymSign::
	lock
	msgbox AzaleaTown_Text_GymSign, MSGBOX_SIGN
	closemessage
	release
	end

AzaleaTown_Text_GymSign:
	.string "AZALEA TOWN\n"
	.string "POKéMON GYM\l"
	.string "LEADER: BUGSY\p"
	.string "The Walking Bug POKéMON\n"
	.string "Encyclopedia$"

AzaleaTown_EventScript_KurtSign::
	lock
	msgbox AzaleaTown_Text_KurtsHouseSign, MSGBOX_SIGN
	closemessage
	release
	end

AzaleaTown_Text_KurtsHouseSign:
	.string "KURT'S HOUSE$"

AzaleaTown_EventScript_IlexSign::
	lock
	msgbox AzaleaTown_Text_IlexForestSign, MSGBOX_SIGN
	closemessage
	release
	end

AzaleaTown_Text_IlexForestSign:
	.string "ILEX FOREST\p"
	.string "Enter through the gate.$"

AzaleaTown_EventScript_KilnSign::
	lock
	msgbox AzaleaTown_Text_CharcoalKilnSign, MSGBOX_SIGN
	closemessage
	release
	end

AzaleaTown_Text_CharcoalKilnSign:
	.string "CHARCOAL KILN$"

AzaleaTown_EventScript_WellSign::
	lock
	msgbox AzaleaTown_Text_SlowpokeWellSign, MSGBOX_SIGN
	closemessage
	release
	end

AzaleaTown_Text_SlowpokeWellSign:
	.string "SLOWPOKE WELL\p"
	.string "Also known as the RAINMAKER WELL.\p"
	.string "Locals believe that a SLOWPOKE's\n"
	.string "yawn summons rain.\p"
	.string "Records show that a SLOWPOKE's\n"
	.string "yawn ended a drought 400 years ago.$"

AzaleaTown_EventScript_AzaleaSign::
	lock
	msgbox AzaleaTown_Text_Sign, MSGBOX_SIGN
	closemessage
	release
	end

AzaleaTown_Text_Sign:
	.string "AZALEA TOWN\n"
	.string "Where People and POKéMON Live in\l"
	.string "Happy Harmony$"
