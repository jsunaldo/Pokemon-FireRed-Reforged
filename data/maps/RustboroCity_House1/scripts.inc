RustboroCity_House1_MapScripts::
	.byte 0

RustboroCity_House1_EventScript_Trader::
	msgbox RustboroCity_House1_Text_Trader, MSGBOX_NPC
	end

RustboroCity_House1_EventScript_Hiker::
	msgbox RustboroCity_House1_Text_AllSortsOfPlaces, MSGBOX_NPC
	end

RustboroCity_House1_Text_AllSortsOfPlaces:
	.string "In all sorts of places, there are all\n"
	.string "sorts of POKéMON and people.\p"
	.string "I find that fascinating, so I go to\n"
	.string "all sorts of places.$"

RustboroCity_House1_Text_Trader:
	.string "My NUMEL is my little explorer.\p"
	.string "We go everywhere together.$"
