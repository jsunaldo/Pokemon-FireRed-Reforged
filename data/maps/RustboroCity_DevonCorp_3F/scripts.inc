RustboroCity_DevonCorp_3F_MapScripts::
	.byte 0

RustboroCity_DevonCorp_3F_EventScript_MrStone::
	msgbox RustboroCity_DevonCorp_3F_Text_MrStone, MSGBOX_NPC
	end

RustboroCity_DevonCorp_3F_EventScript_RareRocksDisplay::
	msgbox RustboroCity_DevonCorp_3F_Text_RareRocksDisplay, MSGBOX_SIGN
	end

RustboroCity_DevonCorp_3F_Text_RareRocksDisplay:
	.string "It's a collection of rare rocks and\n"
	.string "stones assembled by the PRESIDENT.$"

RustboroCity_DevonCorp_3F_Text_MrStone:
	.string "MR. STONE: Thank you for everything\n"
	.string "you've done for DEVON.\p"
	.string "We'll never forget it.$"
