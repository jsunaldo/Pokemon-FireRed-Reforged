Route111_WinstrateFamilysHouse_MapScripts::
	.byte 0

Route111_WinstrateFamilysHouse_EventScript_Vivi::
	msgbox Route111_WinstrateFamilysHouse_Text_Vivi, MSGBOX_NPC
	end

Route111_WinstrateFamilysHouse_EventScript_Victor::
	msgbox Route111_WinstrateFamilysHouse_Text_Victor, MSGBOX_NPC
	end

Route111_WinstrateFamilysHouse_EventScript_Victoria::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_ROUTE111_WINSTRATEFAMILYSHOUSE_VICTORIA, Route111_WinstrateFamilysHouse_EventScript_Victoria_Done
	msgbox Route111_WinstrateFamilysHouse_Text_VictoriaIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_MACHO_BRACE, 1
	goto_if_eq VAR_RESULT, FALSE, Route111_WinstrateFamilysHouse_EventScript_Victoria_NoRoom
	giveitem ITEM_MACHO_BRACE, 1
	setflag FLAG_HNPC_ROUTE111_WINSTRATEFAMILYSHOUSE_VICTORIA
	release
	end

Route111_WinstrateFamilysHouse_EventScript_Victoria_Done::
	msgbox Route111_WinstrateFamilysHouse_Text_VictoriaDone, MSGBOX_DEFAULT
	release
	end

Route111_WinstrateFamilysHouse_EventScript_Victoria_NoRoom::
	msgbox Route111_WinstrateFamilysHouse_Text_VictoriaNoRoom, MSGBOX_DEFAULT
	release
	end

Route111_WinstrateFamilysHouse_EventScript_Vicky::
	msgbox Route111_WinstrateFamilysHouse_Text_Vicky, MSGBOX_NPC
	end

Route111_WinstrateFamilysHouse_Text_Vivi:
	.string "Mommy is stronger than Daddy.\p"
	.string "I'm stronger than Mommy.\p"
	.string "And Grandma's stronger than me!\p"
	.string "But my big brother is even stronger\n"
	.string "than Grandma.$"

Route111_WinstrateFamilysHouse_Text_Victor:
	.string "You're a masterful TRAINER.\p"
	.string "But, I should tell you--my son is\n"
	.string "stronger than most.\p"
	.string "He even took the POKéMON LEAGUE\n"
	.string "challenge, I'll have you know.$"

Route111_WinstrateFamilysHouse_Text_VictoriaIntro:
	.string "We use this MACHO BRACE to more\n"
	.string "effectively strengthen our POKéMON\l"
	.string "in training.\p"
	.string "Since you've beaten all of us here,\n"
	.string "I don't know if you need it, but we\l"
	.string "would like you to have our MACHO\l"
	.string "BRACE.$"

Route111_WinstrateFamilysHouse_Text_VictoriaDone:
	.string "We hope the MACHO BRACE helps your\n"
	.string "POKéMON train hard.$"

Route111_WinstrateFamilysHouse_Text_VictoriaNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"

Route111_WinstrateFamilysHouse_Text_Vicky:
	.string "You're strong, there's no doubt.\p"
	.string "But if you battled my grandson,\n"
	.string "you'd end up crying in frustration.\p"
	.string "He's much stronger than anyone our\n"
	.string "family knows.$"
