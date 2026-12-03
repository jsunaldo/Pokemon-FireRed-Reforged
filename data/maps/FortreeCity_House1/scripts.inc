FortreeCity_House1_MapScripts::
	.byte 0

FortreeCity_House1_EventScript_Trader::
	lock
	faceplayer
	goto_if_set FLAG_HR2_TRADE_LOUDRED, FortreeCity_House1_EventScript_TradeCompleted
	setvar VAR_0x8008, INGAME_TRADE_LOUDRED
	call EventScript_GetInGameTradeSpeciesInfo
	msgbox FortreeCity_House1_Text_YouWillTradeWontYou, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FortreeCity_House1_EventScript_DeclineTrade
	call EventScript_ChooseMonForInGameTrade
	goto_if_ge VAR_0x8004, PARTY_SIZE, FortreeCity_House1_EventScript_DeclineTrade
	call EventScript_GetInGameTradeSpecies
	goto_if_ne VAR_RESULT, VAR_0x8009, FortreeCity_House1_EventScript_NotRequestedMon
	call EventScript_DoInGameTrade
	bufferspeciesname STR_VAR_1, VAR_0x8009
	msgbox FortreeCity_House1_Text_MonYouTakeCare, MSGBOX_DEFAULT
	setflag FLAG_HR2_TRADE_LOUDRED
	release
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

FortreeCity_House1_EventScript_DeclineTrade::
	msgbox FortreeCity_House1_Text_YouWontTradeMe, MSGBOX_DEFAULT
	release
	end

FortreeCity_House1_Text_YouWontTradeMe:
	.string "Oh, I see… Not interested in trading,\n"
	.string "huh? That’s okay, maybe another time!$"

FortreeCity_House1_Text_YouWillTradeWontYou:
	.string "Hey, listen up! I've been searching\n"
	.string "for a {STR_VAR_1} forever!\l"
	.string "I can’t rest until I have one!\p"
	.string "…Did you catch that?\n"
	.string "That’s the sound of pure determination!\p"
	.string "Now that you know, you'll trade\n"
	.string "your {STR_VAR_1} for my {STR_VAR_2},\l"
	.string "right?$"

FortreeCity_House1_EventScript_NotRequestedMon::
	bufferspeciesname STR_VAR_1, VAR_0x8009
	msgbox FortreeCity_House1_Text_ThisIsntAMon, MSGBOX_DEFAULT
	release
	end

FortreeCity_House1_Text_ThisIsntAMon:
	.string "Hmm, no, that’s not it.\n"
	.string "I need a real {STR_VAR_1}.$"

FortreeCity_House1_Text_MonYouTakeCare:
	.string "Wow! You really want to trade! I’ll make\n"
	.string "sure to keep this {STR_VAR_1} in top\l"
	.string "shape.\p"
	.string "You take good care of my {STR_VAR_2},\n"
	.string "okay?$"

FortreeCity_House1_EventScript_TradeCompleted::
	msgbox FortreeCity_House1_Text_GoingToMakeVolbeatStrong, MSGBOX_DEFAULT
	release
	end

FortreeCity_House1_Text_GoingToMakeVolbeatStrong:
	.string "My KECLEON is gonna be the strongest\n"
	.string "one around! I hope LOUDRED fits\l"
	.string "right into your team!$"
