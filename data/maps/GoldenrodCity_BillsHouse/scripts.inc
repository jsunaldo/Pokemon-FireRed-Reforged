GoldenrodCity_BillsHouse_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ emptysweep BEGIN

GoldenrodCity_BillsHouse_EventScript_BillsMother::
	msgbox GoldenrodCity_BillsHouse_Text_BillsMother, MSGBOX_NPC
	end

GoldenrodCity_BillsHouse_Text_BillsMother:
	.string "My husband was once known as a\n"
	.string "POKéMANIAC.\p"
	.string "BILL must have taken after his\n"
	.string "father.$"

GoldenrodCity_BillsHouse_EventScript_BillsSister::
	msgbox GoldenrodCity_BillsHouse_Text_BillsSister, MSGBOX_NPC
	end

GoldenrodCity_BillsHouse_Text_BillsSister:
	.string "My big brother BILL made the PC\n"
	.string "POKéMON storage system.$"
@ emptysweep END
@ ---- v3-npc END ----
