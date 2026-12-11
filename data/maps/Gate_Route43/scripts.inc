Gate_Route43_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ emptysweep BEGIN

Gate_Route43_EventScript_Officer::
	lock
	faceplayer
	goto_if_set FLAG_GOT_ROUTE43_GATE_TM, Gate_Route43_EventScript_Officer_Done
	msgbox Gate_Route43_Text_Officer_Found, MSGBOX_DEFAULT
	checkitemspace ITEM_TM36, 1
	goto_if_eq VAR_RESULT, FALSE, Gate_Route43_EventScript_Officer_NoRoom
	giveitem ITEM_TM36
	setflag FLAG_GOT_ROUTE43_GATE_TM
	release
	end

Gate_Route43_EventScript_Officer_NoRoom:
	msgbox Gate_Route43_Text_Officer_NoRoom, MSGBOX_DEFAULT
	release
	end

Gate_Route43_EventScript_Officer_Done:
	msgbox Gate_Route43_Text_Officer_Avoid, MSGBOX_DEFAULT
	release
	end

Gate_Route43_Text_Officer_Found:
	.string "I got chased from my post by these\n"
	.string "thugs in black.\p"
	.string "They left this behind.\p"
	.string "It makes me uncomfortable. Could you\n"
	.string "take it away?$"

Gate_Route43_Text_Officer_NoRoom:
	.string "Your BAG is full. Make some room and\n"
	.string "come back.$"

Gate_Route43_Text_Officer_Avoid:
	.string "Use this gate to avoid walking in\n"
	.string "the grass.$"
@ emptysweep END
@ ---- v3-npc END ----
