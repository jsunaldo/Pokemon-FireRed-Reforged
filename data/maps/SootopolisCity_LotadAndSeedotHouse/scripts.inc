SootopolisCity_LotadAndSeedotHouse_MapScripts::
	.byte 0

SootopolisCity_LotadAndSeedotHouse_EventScript_LotadBrother::
	msgbox SootopolisCity_LotadAndSeedotHouse_Text_LotadBrother, MSGBOX_NPC
	end

SootopolisCity_LotadAndSeedotHouse_EventScript_SeedotBrother::
	msgbox SootopolisCity_LotadAndSeedotHouse_Text_SeedotBrother, MSGBOX_NPC
	end

SootopolisCity_LotadAndSeedotHouse_EventScript_SignStub0::
	msgbox SootopolisCity_LotadAndSeedotHouse_Text_SignStub0, MSGBOX_SIGN
	end

SootopolisCity_LotadAndSeedotHouse_EventScript_SignStub1::
	msgbox SootopolisCity_LotadAndSeedotHouse_Text_SignStub1, MSGBOX_SIGN
	end

SootopolisCity_LotadAndSeedotHouse_Text_LotadBrother:
	.string "I love, I mean love, big LOTAD!\p"
	.string "My big brother says SEEDOT is\n"
	.string "bigger.\p"
	.string "But everyone knows LOTAD is bigger!$"

SootopolisCity_LotadAndSeedotHouse_Text_SeedotBrother:
	.string "I love big SEEDOT. The bigger the\n"
	.string "better.\p"
	.string "My little brother says LOTAD is\n"
	.string "bigger.\p"
	.string "That's silly! SEEDOT is bigger!$"

SootopolisCity_LotadAndSeedotHouse_Text_SignStub0:
	.string "SEEDOT SIZE RECORD\p"
	.string "The board is blank. Be the first!$"

SootopolisCity_LotadAndSeedotHouse_Text_SignStub1:
	.string "LOTAD SIZE RECORD\p"
	.string "The board is blank. Be the first!$"
