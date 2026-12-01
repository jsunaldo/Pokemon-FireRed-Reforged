PacifidlogTown_MapScripts::
	.byte 0

PacifidlogTown_EventScript_Girl::
	msgbox PacifidlogTown_Text_FastRunningCurrent, MSGBOX_DEFAULT
	end

PacifidlogTown_EventScript_Fisherman::
	msgbox PacifidlogTown_Text_Fisherman, MSGBOX_NPC
	end

PacifidlogTown_EventScript_NinjaBoy::
	msgbox PacifidlogTown_Text_NeatHousesOnWater, MSGBOX_NPC
	end

PacifidlogTown_EventScript_TownSign::
	msgbox PacifidlogTown_Text_TownSign, MSGBOX_SIGN
	end

PacifidlogTown_Text_FastRunningCurrent:
	.string "The sea between PACIFIDLOG and\n"
	.string "SLATEPORT has a fast-running tide.\p"
	.string "If you take a RAFT out there, you\n"
	.string "could end up swept somewhere else.$"

PacifidlogTown_Text_NeatHousesOnWater:
	.string "See, isn't it neat?\n"
	.string "These houses are on water!\p"
	.string "I was born here!$"

PacifidlogTown_Text_TownSign:
	.string "PACIFIDLOG TOWN\p"
	.string "“Where the morning sun smiles upon\n"
	.string "the waters.”$"

PacifidlogTown_Text_Fisherman:
	.string "The SKY PILLAR?\p"
	.string "...Oh, you must mean that tall, tall\n"
	.string "tower a little further out.\p"
	.string "If you asked me, I wouldn't climb\n"
	.string "it. It's too scary to get up that\l"
	.string "high.\p"
	.string "Life at sea level in PACIFIDLOG,\n"
	.string "that suits me fine.$"
