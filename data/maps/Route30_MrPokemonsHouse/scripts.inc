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

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
Route30_MrPokemonsHouse_EventScript_MrPokemon::
	msgbox Route30_MrPokemonsHouse_Text_MrPokemon, MSGBOX_NPC
	end

Route30_MrPokemonsHouse_Text_MrPokemon:
	.string "Life is delightful!\n"
	.string "Always, new discoveries to be made.\p"
	.string "PROF.OAK and I trade notes\n"
	.string "about POKéMON all the time.$"
@ ---- v3-npc END ----
