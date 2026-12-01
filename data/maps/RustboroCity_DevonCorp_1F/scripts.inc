RustboroCity_DevonCorp_1F_MapScripts::
	.byte 0

RustboroCity_DevonCorp_1F_EventScript_Employee::
	msgbox RustboroCity_DevonCorp_1F_Text_Employee, MSGBOX_NPC
	end

RustboroCity_DevonCorp_1F_EventScript_StairGuard::
	msgbox RustboroCity_DevonCorp_1F_Text_StairGuard, MSGBOX_NPC
	end

RustboroCity_DevonCorp_1F_EventScript_Greeter::
	msgbox RustboroCity_DevonCorp_1F_Text_Greeter, MSGBOX_NPC
	end

RustboroCity_DevonCorp_1F_EventScript_ProductsDisplay::
	msgbox RustboroCity_DevonCorp_1F_Text_ProductDisplay, MSGBOX_SIGN
	end

RustboroCity_DevonCorp_1F_EventScript_RocksMetalDisplay::
	msgbox RustboroCity_DevonCorp_1F_Text_RocksMetalDisplay, MSGBOX_SIGN
	end

RustboroCity_DevonCorp_1F_Text_ProductDisplay:
	.string "Prototypes and test products fill\n"
	.string "the glass display case.\p"
	.string "There's a panel with a description.\p"
	.string "“In addition to industrial products,\n"
	.string "DEVON now markets sundries and\l"
	.string "medicines for better lifestyles.\p"
	.string "“Recently, DEVON has begun marketing\n"
	.string "tools for POKéMON TRAINERS, such as\l"
	.string "POKé BALLS and other gear.”$"

RustboroCity_DevonCorp_1F_Text_RocksMetalDisplay:
	.string "Samples of rocks and metal are\n"
	.string "displayed in the glass case.\p"
	.string "There's a panel with some writing\n"
	.string "on it…\p"
	.string "“DEVON CORPORATION got its start as\n"
	.string "a producer of stones from quarries.\p"
	.string "“The company also produced iron from\n"
	.string "filings in the sand.\p"
	.string "“From that humble start as a\n"
	.string "producer of raw materials, DEVON\l"
	.string "developed.\p"
	.string "“DEVON is now a manufacturer of a\n"
	.string "wide range of industrial products.”$"

RustboroCity_DevonCorp_1F_Text_Employee:
	.string "Those RUNNING SHOES! One of our\n"
	.string "products!\p"
	.string "Thanks to you, our goods came home\n"
	.string "safe.$"

RustboroCity_DevonCorp_1F_Text_StairGuard:
	.string "You're always welcome upstairs.\p"
	.string "Thank you for all your help!$"

RustboroCity_DevonCorp_1F_Text_Greeter:
	.string "Hello and welcome to the DEVON\n"
	.string "CORPORATION.\p"
	.string "We're proud producers of items and\n"
	.string "medicine that enhance your life.$"
