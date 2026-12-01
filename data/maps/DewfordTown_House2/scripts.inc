DewfordTown_House2_MapScripts::
	.byte 0

DewfordTown_House2_EventScript_Man::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_DEWFORDTOWN_HOUSE2_MAN, DewfordTown_House2_EventScript_Man_Done
	msgbox DewfordTown_House2_Text_ManIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_SILK_SCARF, 1
	goto_if_eq VAR_RESULT, FALSE, DewfordTown_House2_EventScript_Man_NoRoom
	giveitem ITEM_SILK_SCARF, 1
	setflag FLAG_HNPC_DEWFORDTOWN_HOUSE2_MAN
	release
	end

DewfordTown_House2_EventScript_Man_Done::
	msgbox DewfordTown_House2_Text_ManDone, MSGBOX_DEFAULT
	release
	end

DewfordTown_House2_EventScript_Man_NoRoom::
	msgbox DewfordTown_House2_Text_ManNoRoom, MSGBOX_DEFAULT
	release
	end

DewfordTown_House2_EventScript_Boy::
	msgbox DewfordTown_House2_Text_BrawlySoCool, MSGBOX_NPC
	end

DewfordTown_House2_Text_BrawlySoCool:
	.string "Wow, you bothered to cross the sea\n"
	.string "to visit DEWFORD?\p"
	.string "Did you maybe come here because you\n"
	.string "heard about BRAWLY?\p"
	.string "He's so cool…\n"
	.string "Everyone idolizes him.$"

DewfordTown_House2_Text_ManIntro:
	.string "Gorge your eyes on this!\p"
	.string "It's a SILK SCARF. It's right at\n"
	.string "the cutting edge of fashion, yeah!\p"
	.string "Oh, I can see your eyes twinkling!\n"
	.string "You appreciate my dazzling style!\p"
	.string "Oh, you're a delight!\n"
	.string "Here you go. I want you to have it!$"

DewfordTown_House2_Text_ManDone:
	.string "The SILK SCARF raises the power of\n"
	.string "NORMAL-type moves.\p"
	.string "It's a marvelous SCARF that will go\n"
	.string "with almost all POKéMON!$"

DewfordTown_House2_Text_ManNoRoom:
	.string "Oh, you don't have room?\p"
	.string "Now, listen tight, this SCARF is a\n"
	.string "must- have! Why, I would sell all\l"
	.string "my items in order to get it!$"
