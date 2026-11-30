NewBarkTown_House1_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
NewBarkTown_House1_EventScript_Daughter::
	msgbox NewBarkTown_House1_Text_Daughter, MSGBOX_NPC
	end

NewBarkTown_House1_Text_Daughter:
	.string "PIKACHU is an evolved POKéMON.\p"
	.string "I was amazed by PROF.ELM's\n"
	.string "findings.\p"
	.string "He's so famous for his research\n"
	.string "on POKéMON evolution.\p"
	.string "I wish I could be a researcher\n"
	.string "like him.$"

NewBarkTown_House1_EventScript_Mother::
	msgbox NewBarkTown_House1_Text_Mother, MSGBOX_NPC
	end

NewBarkTown_House1_Text_Mother:
	.string "My daughter is adamant about\n"
	.string "becoming PROF.ELM's assistant.\p"
	.string "She really loves POKéMON!\p"
	.string "But then, so do I!$"
@ ---- v3-npc END ----
