Route30_MrPokemonsHouse_MapScripts::
	.byte 0

MrPokemonHouse_EventScript_Coins::
	msgbox MrPokemonHouse_Text_StrangeCoins, MSGBOX_SIGN
	end

MrPokemonHouse_EventScript_Magazine::
	msgbox MrPokemonHouse_Text_ForeignMagazines, MSGBOX_SIGN
	end

MrPokemonHouse_Text_StrangeCoins:
	.string "A whole pile of strange coins!\p"
	.string "Maybe they're from another\n"
	.string "country…$"

MrPokemonHouse_Text_ForeignMagazines:
	.string "It's packed with foreign\n"
	.string "magazines.\p"
	.string "Can't even read their titles…$"
