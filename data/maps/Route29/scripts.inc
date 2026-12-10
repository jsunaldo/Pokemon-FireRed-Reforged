Route29_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
Route29_EventScript_OldMan::
	msgbox Route29_Text_OldMan, MSGBOX_NPC
	end

Route29_Text_OldMan:
	.string "POKéMON hide in the grass.\n"
	.string "Who knows when they'll pop out.\p"
	.string "If you want to learn more, go to\n"
	.string "the ACADEMY in VIOLET CITY!$"

Route29_EventScript_Youngster::
	msgbox Route29_Text_Youngster, MSGBOX_NPC
	end

Route29_Text_Youngster:
	.string "Yo. How are your POKéMON?\p"
	.string "If they're weak and not ready\n"
	.string "for battle, keep out of the grass.$"

Route29_EventScript_Girl::
	msgbox Route29_Text_Girl, MSGBOX_NPC
	end

Route29_Text_Girl:
	.string "I wanted to take a break, so I\n"
	.string "saved to record my progress.$"

Route29_EventScript_Lass::
	msgbox Route29_Text_Lass, MSGBOX_NPC
	end

Route29_Text_Lass:
	.string "See those ledges?\n"
	.string "It's scary to jump off them.\p"
	.string "But you can go to NEW BARK\n"
	.string "without walking through the grass.$"
@ ---- v3-npc END ----

Route29_EventScript_Sign::
	lock
	msgbox Route29_Text_Sign1, MSGBOX_SIGN
	closemessage
	release
	end

Route29_Text_Sign1:
	.string "ROUTE 29\p"
	.string "CHERRYGROVE CITY - NEW BARK TOWN$"
