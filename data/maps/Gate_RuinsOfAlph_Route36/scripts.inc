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

@ pcnpc BEGIN

Gate_RuinsOfAlph_Route36_EventScript_GateOfficer::
	msgbox Gate_RuinsOfAlph_Route36_Text_GateOfficer, MSGBOX_NPC
	end

Gate_RuinsOfAlph_Route36_Text_GateOfficer:
	.string "Don't you wonder who'd make\n"
	.string "something like this? And why?$"

Gate_RuinsOfAlph_Route36_EventScript_Gramps::
	lock
	faceplayer
	goto_if_set FLAG_JOHTO_SUDOWOODO_GONE, Gate_RuinsOfAlph_Route36_EventScript_Gramps_Alt
	msgbox Gate_RuinsOfAlph_Route36_Text_Gramps, MSGBOX_DEFAULT
	release
	end

Gate_RuinsOfAlph_Route36_EventScript_Gramps_Alt:
	msgbox Gate_RuinsOfAlph_Route36_Text_Gramps_Alt, MSGBOX_DEFAULT
	release
	end

Gate_RuinsOfAlph_Route36_Text_Gramps:
	.string "Did you see that strange tree in the\n"
	.string "road?\p"
	.string "That may explain why fewer people\n"
	.string "are visiting the RUINS OF ALPH.$"

Gate_RuinsOfAlph_Route36_Text_Gramps_Alt:
	.string "That strange tree in the road is\n"
	.string "gone.\p"
	.string "Now more people will come to see the\n"
	.string "RUINS OF ALPH again.$"
@ pcnpc END
@ ---- v3-npc END ----

