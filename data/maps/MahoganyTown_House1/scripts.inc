MahoganyTown_House1_MapScripts::
	.byte 0

MahoganyTown_House1_EventScript_BlackBelt::
	msgbox MahoganyRedGyaradosHouse_Text_BlackBelt, MSGBOX_NPC
	end

MahoganyRedGyaradosHouse_Text_BlackBelt:
    .string "I heard that a red GYARADOS\n"
    .string "appeared at the LAKE.\p"
    .string "I wonder what's going on over\n"
    .string "there…$"

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ emptysweep BEGIN

MahoganyTown_House1_EventScript_Teacher::
	msgbox MahoganyTown_House1_Text_Teacher, MSGBOX_NPC
	end

MahoganyTown_House1_Text_Teacher:
	.string "My favorite radio program? I'd say\n"
	.string "POKéMON MUSIC.$"
@ emptysweep END
@ ---- v3-npc END ----
