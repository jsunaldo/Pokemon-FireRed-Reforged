DewfordTown_MapScripts::
	.byte 0

DewfordTown_EventScript_Woman::
	msgbox DewfordTown_Text_TinyIslandCommunity, MSGBOX_NPC
	end

DewfordTown_EventScript_OldRodFisherman::
	msgbox DewfordTown_Text_OldRodFisherman, MSGBOX_NPC
	end

DewfordTown_EventScript_TrendyPhraseBoy::
	msgbox DewfordTown_Text_TrendyPhraseBoy, MSGBOX_NPC
	end

DewfordTown_EventScript_TownSign::
	msgbox DewfordTown_Text_TownSign, MSGBOX_SIGN
	end

DewfordTown_EventScript_GymSign::
	msgbox DewfordTown_Text_GymSign, MSGBOX_SIGN
	end

DewfordTown_EventScript_HallSign::
	msgbox DewfordTown_Text_HallSign, MSGBOX_SIGN
	end

DewfordTown_Text_TinyIslandCommunity:
	.string "DEWFORD is a tiny island community.\n"
	.string "If something gets trendy here,\l"
	.string "everyone picks up on it right away.$"

DewfordTown_Text_TownSign:
	.string "DEWFORD TOWN\n"
	.string "“A tiny island in the blue sea.”$"

DewfordTown_Text_GymSign:
	.string "DEWFORD TOWN POKéMON GYM\n"
	.string "LEADER: BRAWLY\l"
	.string "“A big wave in fighting!”$"

DewfordTown_Text_HallSign:
	.string "DEWFORD HALL\n"
	.string "“Everyone's information exchange!”$"

DewfordTown_Text_OldRodFisherman:
	.string "This is a renowned fishing spot.\p"
	.string "Face the water and use your ROD,\n"
	.string "then wait for a bite.\p"
	.string "Bigger catches need well-timed\n"
	.string "pulls.$"

DewfordTown_Text_TrendyPhraseBoy:
	.string "I used to coin a new catchphrase\n"
	.string "every week and the whole island\l"
	.string "repeated it.\p"
	.string "Now the island just repeats the tide\n"
	.string "tables. Tough crowd.$"
