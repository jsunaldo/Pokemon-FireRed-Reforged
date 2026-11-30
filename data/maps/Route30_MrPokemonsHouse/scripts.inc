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
	lock
	faceplayer
	goto_if_set FLAG_JITEM_TRADED_RED_SCALE, Route30_MrPokemonsHouse_EventScript_MrPokemonDone
	checkitem ITEM_RED_SCALE
	goto_if_eq VAR_RESULT, FALSE, Route30_MrPokemonsHouse_EventScript_MrPokemonChat
	msgbox Route30_MrPokemonsHouse_Text_Offer, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Route30_MrPokemonsHouse_EventScript_MrPokemonDecline
	checkitemspace ITEM_LUCKY_EGG, 1
	goto_if_eq VAR_RESULT, FALSE, Route30_MrPokemonsHouse_EventScript_MrPokemonNoRoom
	removeitem ITEM_RED_SCALE
	giveitem ITEM_LUCKY_EGG
	setflag FLAG_JITEM_TRADED_RED_SCALE
	msgbox Route30_MrPokemonsHouse_Text_Traded, MSGBOX_DEFAULT
	release
	end

Route30_MrPokemonsHouse_EventScript_MrPokemonNoRoom::
	msgbox Route30_MrPokemonsHouse_Text_NoRoom, MSGBOX_DEFAULT
	release
	end

Route30_MrPokemonsHouse_EventScript_MrPokemonDecline::
	msgbox Route30_MrPokemonsHouse_Text_Decline, MSGBOX_DEFAULT
	release
	end

Route30_MrPokemonsHouse_EventScript_MrPokemonChat::
	msgbox Route30_MrPokemonsHouse_Text_MrPokemon, MSGBOX_DEFAULT
	release
	end

Route30_MrPokemonsHouse_EventScript_MrPokemonDone::
	msgbox Route30_MrPokemonsHouse_Text_Done, MSGBOX_DEFAULT
	release
	end

Route30_MrPokemonsHouse_Text_MrPokemon:
	.string "Life is delightful!\n"
	.string "Always, new discoveries to be made.\p"
	.string "I study POKéMON EGGS. I hear the\n"
	.string "KANTO CHAMPION is a fine trainer.\p"
	.string "I would love to see a rare red\n"
	.string "scale from the LAKE OF RAGE.$"

Route30_MrPokemonsHouse_Text_Offer:
	.string "Life is delightful!\n"
	.string "Is that a RED SCALE?\p"
	.string "The red GYARADOS of the LAKE OF\n"
	.string "RAGE! A wonderful find, CHAMPION.\p"
	.string "Trade it to me for my LUCKY EGG?$"

Route30_MrPokemonsHouse_Text_Traded:
	.string "Wonderful! Thank you!\p"
	.string "A POKéMON holding a LUCKY EGG\n"
	.string "gains extra experience.$"

Route30_MrPokemonsHouse_Text_NoRoom:
	.string "Your PACK is full. Make some\n"
	.string "room and come see me again.$"

Route30_MrPokemonsHouse_Text_Decline:
	.string "Oh, that is a pity. Come back if\n"
	.string "you change your mind.$"

Route30_MrPokemonsHouse_Text_Done:
	.string "That RED SCALE is a treasure for\n"
	.string "my research. Thank you again!$"
@ ---- v3-npc END ----
