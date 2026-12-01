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
	.string "{PLAYER} flipped open the notebook.\p"
	.string "ADVENTURE RULE NO. 1\n"
	.string "Open the MENU with START.\p"
	.string "ADVENTURE RULE NO. 2\n"
	.string "Record your progress with SAVE.\p"
	.string "The remaining pages are blank…$"

PlayersHouse_2F_Text_ItsAGameCube:
	.string "It's a Nintendo GameCube.\p"
	.string "A Game Boy Advance is connected to\n"
	.string "serve as the Controller.$"

LittlerootTown_BrendansHouse_2F_Text_SignStub0:
	.string "It's a PC. It's switched off.$"

LittlerootTown_BrendansHouse_2F_Text_SignStub2:
	.string "It's a wall clock. It keeps good\n"
	.string "time.$"
