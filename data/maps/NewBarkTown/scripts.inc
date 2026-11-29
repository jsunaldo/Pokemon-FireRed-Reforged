NewBarkTown_MapScripts::
	.byte 0

NewBarkTown_EventScript_FatMan::
	msgbox NewBarkTown_Text_FatManState3, MSGBOX_NPC
	end

NewBarkTown_EventScript_Lass::
	msgbox NewBarkTown_Text_LassState5, MSGBOX_NPC
	end

NewBarkTown_EventScript_TownSign::
	msgbox NewBarkTown_Text_Sign, MSGBOX_SIGN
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

NewBarkTown_Text_FatManState3:
	.string "Yo, {PLAYER}!\p"
	.string "I hear PROF.ELM discovered\n"
	.string "some new POKéMON.$"

NewBarkTown_Text_LassState5:
	.string "Call your mom on your POKéGEAR\n"
	.string "to let her know how you're doing.$\p"

NewBarkTown_Text_Sign:
	.string "NEW BARK TOWN\p"
	.string "The Town Where the Winds of\n"
	.string "a New Beginning Blow$"

NewBarkTown_Text_PlayersHouse:
	.string "{PLAYER}'S HOUSE$"

NewBarkTown_Text_ElmsHouse:
	.string "PROF.ELM'S HOUSE$"

NewBarkTown_Text_LabSign:
	.string "PROF.ELM'S LAB$"
