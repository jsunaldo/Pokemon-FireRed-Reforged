MossdeepCity_House1_MapScripts::
	.byte 0

MossdeepCity_House1_EventScript_BlackBelt::
	msgbox MossdeepCity_House1_Text_BlackBelt, MSGBOX_NPC
	end

MossdeepCity_House1_EventScript_Woman::
	msgbox MossdeepCity_House1_Text_HusbandCanTellPokeblockMonLikes, MSGBOX_NPC
	end

MossdeepCity_House1_Text_HusbandCanTellPokeblockMonLikes:
	.string "My husband can tell what kind of\n"
	.string "{POKEBLOCK}S a POKéMON likes at a\l"
	.string "glance.$"

MossdeepCity_House1_Text_BlackBelt:
	.string "I've been training my POKéMON on the\n"
	.string "beach all morning.\p"
	.string "Strong bonds make strong fighters!$"
