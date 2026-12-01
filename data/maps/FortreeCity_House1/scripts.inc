FortreeCity_House1_MapScripts::
	.byte 0

FortreeCity_House1_EventScript_Trader::
	msgbox FortreeCity_House1_Text_Trader, MSGBOX_NPC
	end

FortreeCity_House1_EventScript_ExpertF::
	msgbox FortreeCity_House1_Text_TradingMemoriesWithOthers, MSGBOX_NPC
	end

FortreeCity_House1_Text_TradingMemoriesWithOthers:
	.string "Trading POKéMON with others…\p"
	.string "It's as if you're trading your own\n"
	.string "memories with other people.$"

FortreeCity_House1_Text_Trader:
	.string "I used to swap POKéMON with every\n"
	.string "traveler who passed through.\p"
	.string "These days I trade stories instead,\n"
	.string "and they last longer.$"
