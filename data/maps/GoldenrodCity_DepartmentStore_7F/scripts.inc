GoldenrodCity_DepartmentStore_7F_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
GoldenrodCity_DepartmentStore_7F_EventScript_Nerd::
	msgbox GoldenrodCity_DepartmentStore_7F_Text_Nerd, MSGBOX_NPC
	end

GoldenrodCity_DepartmentStore_7F_Text_Nerd:
	.string "Will you quit bothering me?$"

GoldenrodCity_DepartmentStore_7F_EventScript_PokefanF::
	msgbox GoldenrodCity_DepartmentStore_7F_Text_PokefanF, MSGBOX_NPC
	end

GoldenrodCity_DepartmentStore_7F_Text_PokefanF:
	.string "Whew, I'm tired.\p"
	.string "I sometimes come up to the rooftop\n"
	.string "to take a break from shopping.$"

GoldenrodCity_DepartmentStore_7F_EventScript_PokefanM::
	msgbox GoldenrodCity_DepartmentStore_7F_Text_PokefanM, MSGBOX_NPC
	end

GoldenrodCity_DepartmentStore_7F_Text_PokefanM:
	.string "There's something I really want,\n"
	.string "but I don't have the cash for it.\p"
	.string "Maybe I'll sell off the BERRIES I've\n"
	.string "collected...$"

GoldenrodCity_DepartmentStore_7F_EventScript_Bugcatcher::
	msgbox GoldenrodCity_DepartmentStore_7F_Text_Bugcatcher, MSGBOX_NPC
	end

GoldenrodCity_DepartmentStore_7F_Text_Bugcatcher:
	.string "My POKéMON always get paralyzed or\n"
	.string "poisoned when the chips are down.\p"
	.string "So I came to buy some FULL HEAL.\n"
	.string "I wonder if there's any left?$"
@ ---- v3-npc END ----
