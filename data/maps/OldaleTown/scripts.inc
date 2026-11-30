OldaleTown_MapScripts::
	.byte 0

OldaleTown_EventScript_Girl::
	msgbox OldaleTown_Text_SavingMyProgress, MSGBOX_NPC
	end

OldaleTown_EventScript_MartEmployee::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

OldaleTown_EventScript_FootprintsMan::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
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
