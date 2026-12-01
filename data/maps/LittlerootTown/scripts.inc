LittlerootTown_MapScripts::
	.byte 0

LittlerootTown_EventScript_Twin::
	msgbox LittlerootTown_Text_Twin, MSGBOX_NPC
	end

LittlerootTown_EventScript_Boy::
	msgbox LittlerootTown_Text_BirchSpendsDaysInLab, MSGBOX_NPC
	end

LittlerootTown_EventScript_TownSign::
	msgbox LittlerootTown_Text_TownSign, MSGBOX_SIGN
	end

LittlerootTown_EventScript_BirchsLabSign::
	msgbox LittlerootTown_Text_ProfBirchsLab, MSGBOX_SIGN
	end

LittlerootTown_EventScript_SignStub2::
	msgbox LittlerootTown_Text_SignStub2, MSGBOX_SIGN
	end

LittlerootTown_EventScript_SignStub3::
	msgbox LittlerootTown_Text_SignStub3, MSGBOX_SIGN
	end

LittlerootTown_Text_BirchSpendsDaysInLab:
	.string "PROF. BIRCH spends days in his LAB\n"
	.string "studying, then he'll suddenly go\l"
	.string "out in the wild to do more\l"
	.string "research…\p"
	.string "When does PROF. BIRCH spend time\n"
	.string "at home?$"

LittlerootTown_Text_TownSign:
	.string "LITTLEROOT TOWN “A town that can't\n"
	.string "be shaded any hue.”$"

LittlerootTown_Text_ProfBirchsLab:
	.string "PROF. BIRCH'S POKéMON LAB$"

LittlerootTown_Text_Twin:
	.string "Um, um, um!\p"
	.string "If you go in the grass, wild POKéMON\p"
	.string "will jump out!\p"
	.string "But you must know that already,\p"
	.string "you're a strong TRAINER!$"

LittlerootTown_Text_SignStub2:
	.string "PROF. BIRCH'S HOUSE$"

LittlerootTown_Text_SignStub3:
	.string "PROF. BIRCH'S HOUSE$"
