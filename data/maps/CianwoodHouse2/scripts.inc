CianwoodHouse2_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
CianwoodHouse2_EventScript_Twin::
	msgbox CianwoodHouse2_Text_Twin, MSGBOX_NPC
	end

CianwoodHouse2_Text_Twin:
	.string "I've heard that the whirlpools\n"
	.string "around the islands are caused by\l"
	.string "the sea creature.\p"
	.string "You might need a WHIRL PADDLE to\n"
	.string "get past them.$"

CianwoodHouse2_EventScript_Teacher::
	msgbox CianwoodHouse2_Text_Teacher, MSGBOX_NPC
	end

CianwoodHouse2_Text_Teacher:
	.string "You came from OLIVINE?\p"
	.string "Do you remember the four islands\n"
	.string "along the way?\p"
	.string "I heard that a mythical sea crea-\n"
	.string "ture is hiding in them.$"

@ pcnpc BEGIN

CianwoodHouse2_EventScript_Lass::
	msgbox CianwoodHouse2_Text_Lass, MSGBOX_NPC
	end

CianwoodHouse2_Text_Lass:
	.string "I heard that you can only see it if\n"
	.string "you have a SILVER WING.\p"
	.string "It must have the same scent as the\n"
	.string "creature.$"
@ pcnpc END
@ ---- v3-npc END ----

