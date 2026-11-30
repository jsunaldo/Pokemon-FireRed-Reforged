GoldenrodCity_House3_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
GoldenrodCity_House3_EventScript_PokefanM::
	msgbox GoldenrodCity_House3_Text_PokefanM, MSGBOX_NPC
	end

GoldenrodCity_House3_Text_PokefanM:
	.string "I keep losing in battles, and my\n"
	.string "POKéMON end up fainting.\p"
	.string "Maybe that's why my POKéMON don't\n"
	.string "like me much...$"

GoldenrodCity_House3_EventScript_Twin::
	msgbox GoldenrodCity_House3_Text_Twin, MSGBOX_NPC
	end

GoldenrodCity_House3_Text_Twin:
	.string "When I use an item on my POKéMON,\n"
	.string "it acts really glad!$"
@ ---- v3-npc END ----
