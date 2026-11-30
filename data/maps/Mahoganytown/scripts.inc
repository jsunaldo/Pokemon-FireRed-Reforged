Mahoganytown_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
MahoganyTown_EventScript_Gramps::
	msgbox MahoganyTown_Text_GrampsClearedRocketHideout, MSGBOX_NPC
	end

MahoganyTown_Text_GrampsClearedRocketHideout:
	.string "MAGIKARP have returned to LAKE\n"
	.string "OF RAGE.\p"
	.string "That should be good news for the\n"
	.string "anglers there.$"

MahoganyTown_EventScript_Lass::
	msgbox MahoganyTown_Text_Lass, MSGBOX_NPC
	end

MahoganyTown_Text_Lass:
	.string "Visit Grandma's shop. She sells\n"
	.string "stuff that nobody else has.$"
@ ---- v3-npc END ----
