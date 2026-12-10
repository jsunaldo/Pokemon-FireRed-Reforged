Gate_IlexForest_Route34_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ pcnpc BEGIN

Gate_IlexForest_Route34_EventScript_Lass::
	msgbox Gate_IlexForest_Route34_Text_Lass, MSGBOX_NPC
	end

Gate_IlexForest_Route34_Text_Lass:
	.string "Did you see the shrine honoring the\n"
	.string "protector?\p"
	.string "It watches over the FOREST from\n"
	.string "across time.\p"
	.string "I think that it must be a GRASS-type\n"
	.string "POKéMON.$"
@ pcnpc END

@ emptysweep BEGIN

Gate_IlexForest_Route34_EventScript_Teacher::
	msgbox Gate_IlexForest_Route34_Text_Teacher, MSGBOX_NPC
	end

Gate_IlexForest_Route34_Text_Teacher:
	.string "Oh, honey. You're making a POKéDEX?\p"
	.string "It must be hard if POKéMON won't\n"
	.string "appear. Be patient, and try a\l"
	.string "different patch of grass.$"
@ emptysweep END
@ ---- v3-npc END ----

