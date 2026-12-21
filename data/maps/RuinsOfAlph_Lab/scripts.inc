RuinsOfAlph_Lab_MapScripts::
	.byte 0

@ ---- v3-johto-items NPCs (tools_hns/items/specs) BEGIN ----
RuinsOfAlph_Lab_EventScript_Scientist2::
	msgbox RuinsOfAlph_Lab_Text_Scientist2, MSGBOX_NPC
	end

RuinsOfAlph_Lab_Text_Scientist2:
	.string "There are odd patterns drawn on\n"
	.string "the walls of the RUINS.\p"
	.string "They must be the keys for\n"
	.string "unraveling the RUINS' mystery.$"

RuinsOfAlph_Lab_EventScript_Scientist1::
	msgbox RuinsOfAlph_Lab_Text_Scientist1, MSGBOX_NPC
	end

RuinsOfAlph_Lab_Text_Scientist1:
	.string "The RUINS are about 1500 years old.\p"
	.string "But it's not known why they were\n"
	.string "built, or by whom.$"
@ ---- v3-johto-items NPCs END ----

RuinsOfAlph_Lab_EventScript_Machine::
	msgbox RuinsOfAlph_Lab_Text_Machine, MSGBOX_SIGN
	end

RuinsOfAlph_Lab_Text_Machine:
	.string "A machine for dating fragments\n"
	.string "from the RUINS.$"

RuinsOfAlph_Lab_EventScript_Printer::
	msgbox RuinsOfAlph_Lab_Text_Printer, MSGBOX_SIGN
	end

RuinsOfAlph_Lab_Text_Printer:
	.string "It's printing out copies of\n"
	.string "UNOWN letters.$"

RuinsOfAlph_Lab_EventScript_PC::
	msgbox RuinsOfAlph_Lab_Text_PC, MSGBOX_SIGN
	end

RuinsOfAlph_Lab_Text_PC:
	.string "Notes on the RUINS fill\n"
	.string "the screen.$"
