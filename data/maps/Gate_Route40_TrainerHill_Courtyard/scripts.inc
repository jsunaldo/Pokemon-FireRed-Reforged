Gate_Route40_TrainerHill_Courtyard_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ pcnpc BEGIN

Gate_Route40_TrainerHill_Courtyard_EventScript_Rocker::
	msgbox Gate_Route40_TrainerHill_Courtyard_Text_Rocker, MSGBOX_NPC
	end

Gate_Route40_TrainerHill_Courtyard_Text_Rocker:
	.string "Are you headed up to TRAINER HILL?\p"
	.string "The trainers up there are tough, so\n"
	.string "get your team in shape first.$"

Gate_Route40_TrainerHill_Courtyard_EventScript_Twin::
	msgbox Gate_Route40_TrainerHill_Courtyard_Text_Twin, MSGBOX_NPC
	end

Gate_Route40_TrainerHill_Courtyard_Text_Twin:
	.string "The levels of the POKéMON I want to\n"
	.string "use are all different.\p"
	.string "I have to go train them now!$"
@ pcnpc END
@ ---- v3-npc END ----
