Route39_FarmHouse_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
Route39_FarmHouse_EventScript_FarmerM::
	msgbox Route39_FarmHouse_Text_FarmerM, MSGBOX_NPC
	end

Route39_FarmHouse_Text_FarmerM:
	.string "This here FARM's got famous milk.\n"
	.string "Most everyone wants a drink.\p"
	.string "My MILTANK gives lots o' milk if'n\n"
	.string "I feed it lots o' BERRIES,\l"
	.string "I reckon.$"

Route39_FarmHouse_EventScript_FarmerF::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	goto_if_set FLAG_JNPC_ROUTE39FARM_FARMERF, Route39_FarmHouse_EventScript_FarmerFDone
	checkitemspace ITEM_MOOMOO_MILK, 1
	goto_if_eq VAR_RESULT, FALSE, Route39_FarmHouse_EventScript_FarmerFNoRoom
	msgbox Route39_FarmHouse_Text_FarmerFGift, MSGBOX_DEFAULT
	giveitem ITEM_MOOMOO_MILK, 1
	setflag FLAG_JNPC_ROUTE39FARM_FARMERF
Route39_FarmHouse_EventScript_FarmerFDone::
	msgbox Route39_FarmHouse_Text_FarmerFDone, MSGBOX_DEFAULT
	message Route39_FarmHouse_Text_FarmerFSell
	waitmessage
	pokemart Route39_FarmHouse_MilkShop
	msgbox Route39_FarmHouse_Text_FarmerFBye, MSGBOX_DEFAULT
	release
	end

	.align 2
Route39_FarmHouse_MilkShop::
	.2byte ITEM_MOOMOO_MILK
	.2byte ITEM_NONE
	release
	end

Route39_FarmHouse_EventScript_FarmerFNoRoom::
	msgbox Route39_FarmHouse_Text_FarmerFNoRoom, MSGBOX_DEFAULT
	release
	end

Route39_FarmHouse_Text_FarmerFGift:
	.string "Our milk even goes out to KANTO.\n"
	.string "So you must be the CHAMPION!\p"
	.string "Here, hon. Take a bottle of our\n"
	.string "MOOMOO MILK.$"

Route39_FarmHouse_Text_FarmerFDone:
	.string "Drink it when your POKéMON\n"
	.string "are worn out. Good for 'em!$"

Route39_FarmHouse_Text_FarmerFSell:
	.string "Want more? We sell MOOMOO MILK\n"
	.string "right here, hon.$"

Route39_FarmHouse_Text_FarmerFBye:
	.string "Come back anytime, hon.$"

Route39_FarmHouse_Text_FarmerFNoRoom:
	.string "Your PACK is full, hon.\n"
	.string "Make some room and come back.$"
@ ---- v3-npc END ----
