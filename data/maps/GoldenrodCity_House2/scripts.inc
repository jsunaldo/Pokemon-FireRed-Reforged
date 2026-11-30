GoldenrodCity_House2_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
GoldenrodCity_House2_EventScript_Man::
	msgbox GoldenrodCity_House2_Text_Man, MSGBOX_NPC
	end

GoldenrodCity_House2_Text_Man:
	.string "Once while I was battling, my\n"
	.string "POKéMON couldn't make any moves.\p"
	.string "The POWER POINTS, or PP, of its\n"
	.string "moves were all gone.$"

GoldenrodCity_House2_EventScript_Woman::
	msgbox GoldenrodCity_House2_Text_Woman, MSGBOX_NPC
	end

GoldenrodCity_House2_Text_Woman:
	.string "Sometimes, a healthy POKéMON may be\n"
	.string "unable to use its moves.\p"
	.string "If that happens, heal it at a\n"
	.string "POKéMON CENTER or use an item.$"
@ ---- v3-npc END ----
