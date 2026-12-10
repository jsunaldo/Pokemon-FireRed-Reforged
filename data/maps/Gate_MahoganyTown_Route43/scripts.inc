Gate_MahoganyTown_Route43_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ emptysweep BEGIN

Gate_MahoganyTown_Route43_EventScript_Officer::
	lock
	faceplayer
	goto_if_ge VAR_ROCKET_ARC, 3, Gate_MahoganyTown_Route43_EventScript_Officer_Alt
	msgbox Gate_MahoganyTown_Route43_Text_Officer, MSGBOX_DEFAULT
	release
	end

Gate_MahoganyTown_Route43_EventScript_Officer_Alt:
	msgbox Gate_MahoganyTown_Route43_Text_Officer_Alt, MSGBOX_DEFAULT
	release
	end

Gate_MahoganyTown_Route43_Text_Officer:
	.string "Only people headed up to LAKE OF\n"
	.string "RAGE have been through here lately.$"

Gate_MahoganyTown_Route43_Text_Officer_Alt:
	.string "Nobody goes up to LAKE OF RAGE these\n"
	.string "days.$"
@ emptysweep END
@ ---- v3-npc END ----
