NewBarkTown_MapScripts::
	.byte 0

NewBarkTown_EventScript_Door::
	msgbox NewBarkTown_Text_Door, MSGBOX_SIGN
	end

NewBarkTown_EventScript_PlayersHouseMailbox::
	msgbox NewBarkTown_Text_PlayersHouse, MSGBOX_SIGN
	end

NewBarkTown_EventScript_ElmsHouseMailbox::
	msgbox NewBarkTown_Text_ElmsHouse, MSGBOX_SIGN
	end

NewBarkTown_EventScript_LabSign::
	msgbox NewBarkTown_Text_LabSign, MSGBOX_SIGN
	end

NewBarkTown_Text_Door:
	.string "The door is locked.$"

NewBarkTown_Text_PlayersHouse:
	.string "{PLAYER}'s HOUSE$"

NewBarkTown_Text_ElmsHouse:
	.string "ELM'S HOUSE$"

NewBarkTown_Text_LabSign:
	.string "ELM POKéMON LAB$"

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
NewBarkTown_EventScript_FatMan::
	msgbox NewBarkTown_Text_FatMan, MSGBOX_NPC
	end

NewBarkTown_Text_FatMan:
	.string "Yo! That's PROF.ELM's LAB over\n"
	.string "there.\p"
	.string "He's famous for his research\n"
	.string "on POKéMON evolution.$"

NewBarkTown_EventScript_Lass::
	msgbox NewBarkTown_Text_Lass, MSGBOX_NPC
	end

NewBarkTown_Text_Lass:
	.string "NEW BARK TOWN is a quiet place.\p"
	.string "Wild POKéMON jump out of the\n"
	.string "grass on the way to the next\l"
	.string "town, but a trainer as strong\l"
	.string "as you shouldn't worry.$"
@ ---- v3-npc END ----

NewBarkTown_EventScript_TownSign::
	msgbox NewBarkTown_Text_Sign, MSGBOX_SIGN
	closemessage
	end

NewBarkTown_Text_Sign:
	.string "NEW BARK TOWN\p"
	.string "The Town Where the Winds of\n"
	.string "a New Beginning Blow$"
