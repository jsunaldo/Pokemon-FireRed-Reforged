Gate_RuinsOfAlph_Route36_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
Gate_RuinsOfAlph_Route36_EventScript_PokefanM::
	msgbox Gate_RuinsOfAlph_Route36_Text_PokefanM, MSGBOX_NPC
	end

Gate_RuinsOfAlph_Route36_Text_PokefanM:
	.string "Studying the RUINS, are you?\p"
	.string "You have a scholar's eyes.$"

Gate_RuinsOfAlph_Route36_EventScript_Youngster::
	msgbox Gate_RuinsOfAlph_Route36_Text_Youngster, MSGBOX_NPC
	end

Gate_RuinsOfAlph_Route36_Text_Youngster:
	.string "There are drawings on stone\n"
	.string "panels.\p"
	.string "I tried moving them.\n"
	.string "I wonder what they are.$"
@ ---- v3-npc END ----
