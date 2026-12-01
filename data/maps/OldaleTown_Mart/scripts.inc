OldaleTown_Mart_MapScripts::
	.byte 0

OldaleTown_Mart_EventScript_Clerk0::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart OldaleTown_Mart_Mart_Items0
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
OldaleTown_Mart_Mart_Items0::
	.2byte ITEM_POKE_BALL
	.2byte ITEM_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_POISON_BARB
	.2byte ITEM_NONE
	release
	end

OldaleTown_Mart_EventScript_Woman::
	msgbox OldaleTown_Mart_Text_Woman, MSGBOX_NPC
	end

OldaleTown_Mart_EventScript_Boy::
	msgbox OldaleTown_Mart_Text_RestoreHPWithPotion, MSGBOX_NPC
	end

OldaleTown_Mart_Text_RestoreHPWithPotion:
	.string "If a POKéMON gets hurt and loses\n"
	.string "its HP and faints, it won't be able\l"
	.string "to battle.\p"
	.string "To prevent your POKéMON from\n"
	.string "fainting, restore its HP with a\l"
	.string "POTION.$"

OldaleTown_Mart_Text_Woman:
	.string "POKé BALLS are my favorite thing to\n"
	.string "stock up on.\p"
	.string "You can never have too many!$"
