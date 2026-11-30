Gate_Route31_VioletCity_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
Gate_Route31_VioletCity_EventScript_Policeman::
	msgbox Gate_Route31_VioletCity_Text_Policeman, MSGBOX_NPC
	end

Gate_Route31_VioletCity_Text_Policeman:
	.string "Hi there! Did you visit\n"
	.string "SPROUT TOWER?$"

Gate_Route31_VioletCity_EventScript_CooltrainerF::
	msgbox Gate_Route31_VioletCity_Text_CooltrainerF, MSGBOX_NPC
	end

Gate_Route31_VioletCity_Text_CooltrainerF:
	.string "I saw the cutest POKéMON out\n"
	.string "there.\p"
	.string "It looked a lot like PIKACHU!$"
@ ---- v3-npc END ----
