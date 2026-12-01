LittlerootTown_BrendansHouse_2F_MapScripts::
	.byte 0

LittlerootTown_BrendansHouse_2F_EventScript_SignStub0::
	msgbox LittlerootTown_BrendansHouse_2F_Text_SignStub0, MSGBOX_SIGN
	end

PlayersHouse_2F_EventScript_Notebook::
	msgbox PlayersHouse_2F_Text_Notebook, MSGBOX_SIGN
	end

LittlerootTown_BrendansHouse_2F_EventScript_SignStub2::
	msgbox LittlerootTown_BrendansHouse_2F_Text_SignStub2, MSGBOX_SIGN
	end

PlayersHouse_2F_EventScript_GameCube::
	msgbox PlayersHouse_2F_Text_ItsAGameCube, MSGBOX_SIGN
	end

PlayersHouse_2F_Text_Notebook:
	.string "{PLAYER} flipped open the\n"
	.string "notebook.\p"
	.string "A HOENN field journal.\p"
	.string "Notes on local POKéMON habitats,\n"
	.string "written in a neat hand.\p"
	.string "The remaining pages are blank.$"

PlayersHouse_2F_Text_ItsAGameCube:
	.string "It's a Nintendo GameCube.\p"
	.string "A Game Boy Advance is connected to\n"
	.string "serve as the Controller.$"

LittlerootTown_BrendansHouse_2F_Text_SignStub0:
	.string "A PC sits here, humming quietly.\p"
	.string "The screen saver shows a drifting\n"
	.string "WINGULL.$"

LittlerootTown_BrendansHouse_2F_Text_SignStub2:
	.string "It's a wall clock. It keeps good\n"
	.string "time.$"
