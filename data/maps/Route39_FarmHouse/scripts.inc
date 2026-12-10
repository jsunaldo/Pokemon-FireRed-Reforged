Route39_FarmHouse_MapScripts::
	.byte 0

@ ---- Route 39 Moomoo quest (v3-moomoo): ported from Crystal Route39Farmhouse.asm ----
Route39_FarmHouse_EventScript_FarmerM::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	goto_if_set FLAG_HEALED_MOOMOO, Route39_FarmHouse_EventScript_SellMilk
	msgbox Route39_FarmHouse_Text_FarmerMSickCow, MSGBOX_DEFAULT
	setflag FLAG_TALKED_TO_FARMER_ABOUT_MOOMOO
	release
	end

Route39_FarmHouse_EventScript_SellMilk::
	checkitem ITEM_MOOMOO_MILK
	goto_if_eq VAR_RESULT, TRUE, Route39_FarmHouse_EventScript_Milking
	message Route39_FarmHouse_Text_FarmerMBuyMilk
	waitmessage
	showmoneybox 0, 0
	yesnobox 20, 8
	goto_if_eq VAR_RESULT, NO, Route39_FarmHouse_EventScript_NoSale
	checkmoney 500
	goto_if_eq VAR_RESULT, FALSE, Route39_FarmHouse_EventScript_NoMoney
	checkitemspace ITEM_MOOMOO_MILK, 1
	goto_if_eq VAR_RESULT, FALSE, Route39_FarmHouse_EventScript_NoRoom
	removemoney 500
	updatemoneybox
	additem ITEM_MOOMOO_MILK
	playse SE_SHOP
	msgbox Route39_FarmHouse_Text_FarmerMGotMilk, MSGBOX_DEFAULT
	putitemaway ITEM_MOOMOO_MILK
	goto Route39_FarmHouse_EventScript_SellEnd

Route39_FarmHouse_EventScript_NoMoney::
	msgbox Route39_FarmHouse_Text_FarmerMNoMoney, MSGBOX_DEFAULT
	goto Route39_FarmHouse_EventScript_SellEnd

Route39_FarmHouse_EventScript_NoRoom::
	msgbox Route39_FarmHouse_Text_FarmerMNoRoom, MSGBOX_DEFAULT
	goto Route39_FarmHouse_EventScript_SellEnd

Route39_FarmHouse_EventScript_NoSale::
	msgbox Route39_FarmHouse_Text_FarmerMNoSale, MSGBOX_DEFAULT
Route39_FarmHouse_EventScript_SellEnd::
	hidemoneybox
	release
	end

Route39_FarmHouse_EventScript_Milking::
	msgbox Route39_FarmHouse_Text_FarmerMMilking, MSGBOX_DEFAULT
	release
	end

Route39_FarmHouse_EventScript_FarmerF::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	goto_if_set FLAG_GOT_TM_FROM_MOOMOO_FARM, Route39_FarmHouse_EventScript_GotTM
	goto_if_set FLAG_HEALED_MOOMOO, Route39_FarmHouse_EventScript_GiveTM
	msgbox Route39_FarmHouse_Text_FarmerFInTrouble, MSGBOX_DEFAULT
	release
	end

Route39_FarmHouse_EventScript_GiveTM::
	msgbox Route39_FarmHouse_Text_FarmerFHealedMiltank, MSGBOX_DEFAULT
	giveitem ITEM_TM44
	goto_if_eq VAR_RESULT, FALSE, Route39_FarmHouse_EventScript_NoRoomForTM
	setflag FLAG_GOT_TM_FROM_MOOMOO_FARM
Route39_FarmHouse_EventScript_GotTM::
	msgbox Route39_FarmHouse_Text_FarmerFRestSpeech, MSGBOX_DEFAULT
Route39_FarmHouse_EventScript_NoRoomForTM::
	release
	end

Route39_FarmHouse_Text_FarmerMSickCow:
	.string "My MILTANK ain't givin' me milk\n"
	.string "n'more.\p"
	.string "This here FARM's got famous milk.\n"
	.string "Most everyone wants a drink.\p"
	.string "It'll give me lots o' milk if'n I\n"
	.string "feed it lots o' ORAN BERRIES,\l"
	.string "I reckon.$"

Route39_FarmHouse_Text_FarmerMBuyMilk:
	.string "How'd you like my MOOMOO MILK?\p"
	.string "It's my pride and joy, there.\p"
	.string "Give it to POKéMON to restore HP!\p"
	.string "I'll give it to ya fer just ¥500.$"

Route39_FarmHouse_Text_FarmerMGotMilk:
	.string "Here ya go!\n"
	.string "Drink up'n enjoy!$"

Route39_FarmHouse_Text_FarmerMNoMoney:
	.string "Sorry, there.\n"
	.string "No cash, no sale!$"

Route39_FarmHouse_Text_FarmerMNoRoom:
	.string "I reckon yer PACK's full.$"

Route39_FarmHouse_Text_FarmerMNoSale:
	.string "You don't want it?\n"
	.string "Come again, hear?$"

Route39_FarmHouse_Text_FarmerMMilking:
	.string "I best go do my milkin'.$"

Route39_FarmHouse_Text_FarmerFInTrouble:
	.string "Our milk even goes out to KANTO.\p"
	.string "So if our own MILTANK won't give\n"
	.string "us any milk, we're in trouble.$"

Route39_FarmHouse_Text_FarmerFHealedMiltank:
	.string "You fixed our MILTANK, hon.\n"
	.string "Now it gives MOOMOO MILK again.\p"
	.string "Here's somethin' fer your\n"
	.string "trouble.$"

Route39_FarmHouse_Text_FarmerFRestSpeech:
	.string "That there's REST.\p"
	.string "It restores all of a POKéMON's\n"
	.string "HP, but it puts it to sleep.\p"
	.string "You best think how you ought to\n"
	.string "use it, hon.$"
