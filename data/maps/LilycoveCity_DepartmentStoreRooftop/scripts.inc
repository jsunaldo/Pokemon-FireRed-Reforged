LilycoveCity_DepartmentStoreRooftop_MapScripts::
	.byte 0

LilycoveCity_DepartmentStoreRooftop_EventScript_Man::
	msgbox LilycoveCity_DepartmentStoreRooftop_Text_Man, MSGBOX_NPC
	end

LilycoveCity_DepartmentStoreRooftop_EventScript_ThirstyMan::
	msgbox LilycoveCity_DepartmentStoreRooftop_Text_BoneDryThirsty, MSGBOX_NPC
	end

LilycoveCity_DepartmentStoreRooftop_EventScript_NpcStub3::
	msgbox LilycoveCity_DepartmentStoreRooftop_Text_NpcStub3, MSGBOX_NPC
	end

LilycoveCity_DepartmentStoreRooftop_EventScript_SignStub0::
	msgbox LilycoveCity_DepartmentStoreRooftop_Text_SignStub0, MSGBOX_SIGN
	end

LilycoveCity_DepartmentStoreRooftop_EventScript_SignStub1::
	msgbox LilycoveCity_DepartmentStoreRooftop_Text_SignStub1, MSGBOX_SIGN
	end

LilycoveCity_DepartmentStoreRooftop_Text_BoneDryThirsty:
	.string "Ohh… I'm bone-dry thirsty!$"

LilycoveCity_DepartmentStoreRooftop_Text_Man:
	.string "Yes! I've been waiting a long time\n"
	.string "for this clear-out sale.\p"
	.string "They have items that you can only\n"
	.string "get here. I'm going to load up, that\l"
	.string "I am!$"

LilycoveCity_DepartmentStoreRooftop_Text_NpcStub3:
	.string "I like to relax on the rooftop.\p"
	.string "The breeze here is great.$"

LilycoveCity_DepartmentStoreRooftop_Text_SignStub0:
	.string "It's a VENDING MACHINE.\p"
	.string "It's sold out of everything.$"

LilycoveCity_DepartmentStoreRooftop_Text_SignStub1:
	.string "It's a VENDING MACHINE.\p"
	.string "It's out of order right now.$"
