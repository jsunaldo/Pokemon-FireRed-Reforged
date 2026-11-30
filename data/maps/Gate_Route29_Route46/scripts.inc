Gate_Route29_Route46_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
Gate_Route29_Route46_EventScript_Officer::
	msgbox Gate_Route29_Route46_Text_Officer, MSGBOX_NPC
	end

Gate_Route29_Route46_Text_Officer:
	.string "You can't climb ledges.\p"
	.string "But you can jump down from\n"
	.string "them to take a shortcut.$"

Gate_Route29_Route46_EventScript_Youngster::
	msgbox Gate_Route29_Route46_Text_Youngster, MSGBOX_NPC
	end

Gate_Route29_Route46_Text_Youngster:
	.string "Different kinds of POKéMON\n"
	.string "appear past here.\p"
	.string "If you want to catch them all,\n"
	.string "you have to look everywhere.$"
@ ---- v3-npc END ----
