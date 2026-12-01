Route114_FossilManiacsHouse_MapScripts::
	.byte 0

Route114_FossilManiacsHouse_EventScript_FossilManiacsBrother::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_ROUTE114_FOSSILMANIACSHOUSE_FOSSILMANIACSBROTHER, Route114_FossilManiacsHouse_EventScript_FossilManiacsBrother_Done
	msgbox Route114_FossilManiacsHouse_Text_FossilManiacsBrotherIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_TM28_DIG, 1
	goto_if_eq VAR_RESULT, FALSE, Route114_FossilManiacsHouse_EventScript_FossilManiacsBrother_NoRoom
	giveitem ITEM_TM28_DIG, 1
	setflag FLAG_HNPC_ROUTE114_FOSSILMANIACSHOUSE_FOSSILMANIACSBROTHER
	release
	end

Route114_FossilManiacsHouse_EventScript_FossilManiacsBrother_Done::
	msgbox Route114_FossilManiacsHouse_Text_FossilManiacsBrotherDone, MSGBOX_DEFAULT
	release
	end

Route114_FossilManiacsHouse_EventScript_FossilManiacsBrother_NoRoom::
	msgbox Route114_FossilManiacsHouse_Text_FossilManiacsBrotherNoRoom, MSGBOX_DEFAULT
	release
	end

Route114_FossilManiacsHouse_EventScript_RockDisplay::
	msgbox Route114_FossilManiacsHouse_Text_RocksFillDisplayCase, MSGBOX_SIGN
	end

Route114_FossilManiacsHouse_EventScript_Bookshelf::
	msgbox Route114_FossilManiacsHouse_Text_CrammedWithBooks, MSGBOX_SIGN
	end

Route114_FossilManiacsHouse_Text_RocksFillDisplayCase:
	.string "Rocks in peculiar shapes fill\n"
	.string "the display case…$"

Route114_FossilManiacsHouse_Text_CrammedWithBooks:
	.string "THE COMPOSITION OF STRATA…\n"
	.string "HOW RAIN SHAPES THE LAND…\l"
	.string "STONES, SOIL, AND ROCK…\p"
	.string "It's crammed with books.$"

Route114_FossilManiacsHouse_Text_FossilManiacsBrotherIntro:
	.string "My big brother's the FOSSIL\n"
	.string "MANIAC... He's a nice guy who loves\l"
	.string "FOSSILS...\p"
	.string "He loves digging holes, too...\n"
	.string "He dug this hole by himself...\p"
	.string "You can have this, so you can DIG\n"
	.string "holes just like my big brother...$"

Route114_FossilManiacsHouse_Text_FossilManiacsBrotherDone:
	.string "My big brother dug that hole all by\n"
	.string "himself...$"

Route114_FossilManiacsHouse_Text_FossilManiacsBrotherNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"
