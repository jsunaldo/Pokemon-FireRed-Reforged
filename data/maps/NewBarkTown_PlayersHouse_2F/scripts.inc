NewBarkTown_PlayersHouse_2F_MapScripts::
	.byte 0

NewBarkTown_PlayersHouse_2F_EventScript_NES::
	msgbox NewBarkTown_PlayersHouse_2F_Text_NES, MSGBOX_SIGN
	end

NewBarkTown_PlayersHouse_2F_Text_NES:
    .string "An NES with a game still in it.\p"
    .string "GOLD must play this a lot.$"

NewBarkTown_PlayersHouse_2F_EventScript_PC::
	msgbox NewBarkTown_PlayersHouse_2F_Text_PC, MSGBOX_SIGN
	end

NewBarkTown_PlayersHouse_2F_Text_PC:
	.string "It's GOLD's PC.\n"
	.string "It's switched off.$"
