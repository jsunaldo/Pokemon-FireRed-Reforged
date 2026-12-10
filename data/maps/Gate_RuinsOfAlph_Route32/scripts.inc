Gate_RuinsOfAlph_Route32_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
Gate_RuinsOfAlph_Route32_EventScript_Youngster::
	msgbox Gate_RuinsOfAlph_Route32_Text_Youngster, MSGBOX_NPC
	end

Gate_RuinsOfAlph_Route32_Text_Youngster:
	.string "There are drawings on stone\n"
	.string "panels.\p"
	.string "I tried moving them.\n"
	.string "I wonder what they are.$"

@ pcnpc BEGIN

Gate_RuinsOfAlph_Route32_EventScript_Officer::
	msgbox Gate_RuinsOfAlph_Route32_Text_Officer, MSGBOX_NPC
	end

Gate_RuinsOfAlph_Route32_Text_Officer:
	.string "RUINS OF ALPH\p"
	.string "A Look-and-Touch Tourist Site\p"
	.string "Try the sliding stone panels!$"

Gate_RuinsOfAlph_Route32_EventScript_PokefanM::
	msgbox Gate_RuinsOfAlph_Route32_Text_PokefanM, MSGBOX_NPC
	end

Gate_RuinsOfAlph_Route32_Text_PokefanM:
	.string "You're studying the RUINS?\p"
	.string "I see a scientist in the making.$"
@ pcnpc END
@ ---- v3-npc END ----

