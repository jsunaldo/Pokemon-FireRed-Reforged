OldaleTown_MapScripts::
	.byte 0

OldaleTown_EventScript_Girl::
	msgbox OldaleTown_Text_SavingMyProgress, MSGBOX_NPC
	end

OldaleTown_EventScript_MartEmployee::
	msgbox OldaleTown_Text_MartEmployee, MSGBOX_NPC
	end

OldaleTown_EventScript_FootprintsMan::
	msgbox OldaleTown_Text_FootprintsMan, MSGBOX_NPC
	end

OldaleTown_EventScript_TownSign::
	msgbox OldaleTown_Text_TownSign, MSGBOX_SIGN
	end

OldaleTown_Text_SavingMyProgress:
	.string "I want to take a rest, so I'm saving my\n"
	.string "progress.$"

OldaleTown_Text_TownSign:
	.string "OLDALE TOWN\n"
	.string "“Where things start off scarce.”$"

OldaleTown_Text_MartEmployee:
	.string "Hi! I work at the POKéMON MART.\p"
	.string "We stock all sorts of useful items.\n"
	.string "Drop by anytime!$"

OldaleTown_Text_FootprintsMan:
	.string "I just discovered the footprints of\n"
	.string "a rare POKéMON!\p"
	.string "Wait until I finish sketching\n"
	.string "them, okay?$"
