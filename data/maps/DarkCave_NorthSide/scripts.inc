DarkCave_NorthSide_MapScripts::
	.byte 0

@ ---- v3-johto-items NPCs (tools_hns/items/specs) BEGIN ----
DarkCave_NorthSide_EventScript_Nerd::
	lock
	faceplayer
	goto_if_set FLAG_JGIFT_DARKCAVE_NERD, DarkCave_NorthSide_EventScript_Nerd_Done
	msgbox DarkCave_NorthSide_Text_Nerd_Intro, MSGBOX_DEFAULT
	checkitemspace ITEM_BLACK_GLASSES, 1
	goto_if_eq VAR_RESULT, FALSE, DarkCave_NorthSide_EventScript_Nerd_NoRoom
	giveitem ITEM_BLACK_GLASSES, 1
	setflag FLAG_JGIFT_DARKCAVE_NERD
	msgbox DarkCave_NorthSide_Text_Nerd_Done, MSGBOX_DEFAULT
	release
	end

DarkCave_NorthSide_EventScript_Nerd_NoRoom:
	msgbox DarkCave_NorthSide_Text_Nerd_NoRoom, MSGBOX_DEFAULT
	release
	end

DarkCave_NorthSide_EventScript_Nerd_Done:
	msgbox DarkCave_NorthSide_Text_Nerd_Done, MSGBOX_DEFAULT
	release
	end

DarkCave_NorthSide_Text_Nerd_Intro:
	.string "Whoa! You startled me there!\p"
	.string "I had my BLACKGLASSES on, so I\n"
	.string "didn't notice you at all.\p"
	.string "What am I doing here?\p"
	.string "Hey, don't you worry about it.\p"
	.string "I'll give you a pair of\n"
	.string "BLACKGLASSES, so forget you saw\l"
	.string "me, OK?$"

DarkCave_NorthSide_Text_Nerd_NoRoom:
	.string "Your BAG is full.\n"
	.string "Make some room, then come back.$"

DarkCave_NorthSide_Text_Nerd_Done:
	.string "BLACKGLASSES up the power of\n"
	.string "DARK-type moves.$"
@ ---- v3-johto-items NPCs END ----
