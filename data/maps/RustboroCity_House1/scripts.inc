RustboroCity_House1_MapScripts::
	.byte 0

RustboroCity_House1_EventScript_Trader::
	lock
	faceplayer
	goto_if_set FLAG_HR2_TRADE_NUMEL, RustboroCity_House1_EventScript_TradeCompleted
	setvar VAR_0x8008, INGAME_TRADE_NUMEL
	call EventScript_GetInGameTradeSpeciesInfo
	msgbox RustboroCity_House1_Text_IllTradeIfYouWant, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, RustboroCity_House1_EventScript_DeclineTrade
	call EventScript_ChooseMonForInGameTrade
	goto_if_ge VAR_0x8004, PARTY_SIZE, RustboroCity_House1_EventScript_DeclineTrade
	call EventScript_GetInGameTradeSpecies
	goto_if_ne VAR_RESULT, VAR_0x8009, RustboroCity_House1_EventScript_NotRequestedMon
	call EventScript_DoInGameTrade
	msgbox RustboroCity_House1_Text_PleaseBeGoodToMyPokemon, MSGBOX_DEFAULT
	setflag FLAG_HR2_TRADE_NUMEL
	release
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

RustboroCity_House1_Text_IllTradeIfYouWant:
	.string "Oh, do you think my POKéMON is\n"
	.string "cool? Yeah, I think so too!\p"
	.string "But hey, if you're interested, I'd\n"
	.string "be willing to trade it with you.\p"
	.string "I'll trade you my {STR_VAR_2}\n"
	.string "for a {STR_VAR_1}, what do you\l"
	.string "say?$"

RustboroCity_House1_Text_PleaseBeGoodToMyPokemon:
	.string "Hehe… Take good care of\n"
	.string "{STR_VAR_2}, okay? It loves\l"
	.string "adventure!$"

RustboroCity_House1_EventScript_NotRequestedMon::
	bufferspeciesname STR_VAR_1, VAR_0x8009
	msgbox RustboroCity_House1_Text_DoesntLookLikeMonToMe, MSGBOX_DEFAULT
	release
	end

RustboroCity_House1_Text_DoesntLookLikeMonToMe:
	.string "Hmm? That doesn't seem like a\n"
	.string "{STR_VAR_1} to me…$"

RustboroCity_House1_EventScript_TradeCompleted::
	msgbox RustboroCity_House1_Text_AnyPokemonCanBeCute, MSGBOX_DEFAULT
	release
	end

RustboroCity_House1_Text_AnyPokemonCanBeCute:
	.string "You know, any POKéMON can be\n"
	.string "special if you show it love and\l"
	.string "patience.$"

RustboroCity_House1_EventScript_DeclineTrade::
	msgbox RustboroCity_House1_Text_YouDontWantToThatsOkay, MSGBOX_DEFAULT
	release
	end

RustboroCity_House1_Text_YouDontWantToThatsOkay:
	.string "Oh, that's fine if you don't want\n"
	.string "to. NUMEL will always be my little\l"
	.string "explorer.$"
