VioletCity_TrainerSchool_MapScripts::
	.byte 0

VioletCity_TrainerSchool_EventScript_Twin::
	msgbox VioletCity_TrainerSchool_Text_Twin, MSGBOX_NPC
	end

VioletCity_TrainerSchool_Text_Twin:
	.string "I'm studying types for the big\n"
	.string "exam at the TRAINER SCHOOL.\p"
	.string "FIRE beats GRASS, GRASS beats\n"
	.string "WATER, and WATER beats FIRE.\p"
	.string "Our teacher says a good trainer\n"
	.string "knows the chart by heart.$"

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
VioletCity_TrainerSchool_EventScript_Girl::
	msgbox VioletCity_TrainerSchool_Text_Girl, MSGBOX_NPC
	end

VioletCity_TrainerSchool_Text_Girl:
	.string "Opponents in JOHTO use teams\n"
	.string "with good type coverage.\p"
	.string "Even a CHAMPION should study\n"
	.string "their matchups.$"

VioletCity_TrainerSchool_EventScript_Earl::
	msgbox VioletCity_TrainerSchool_Text_Earl, MSGBOX_NPC
	end

VioletCity_TrainerSchool_Text_Earl:
	.string "EARL, I am!\p"
	.string "Wonderful are POKéMON, yes!\p"
	.string "Study hard at this ACADEMY,\n"
	.string "the students do!$"
@ ---- v3-npc END ----

VioletCity_TrainerSchool_EventScript_Blackboard::
	msgbox VioletCity_TrainerSchool_Text_Blackboard, MSGBOX_SIGN
	end

VioletCity_TrainerSchool_Text_Blackboard:
	.string "The blackboard describes POKéMON\n"
	.string "status problems.\p"
	.string "POISON: HP keeps dropping, even\n"
	.string "after battle. Use an ANTIDOTE.\p"
	.string "PARALYSIS: Slows a POKéMON and may\n"
	.string "stop it moving. Use a PARLYZ HEAL.\p"
	.string "SLEEP: The POKéMON can't attack.\n"
	.string "Wake it with an AWAKENING.\p"
	.string "BURN: HP keeps dropping and attack\n"
	.string "falls. Use a BURN HEAL.\p"
	.string "FREEZE: The POKéMON can't move.\n"
	.string "Thaw it with an ICE HEAL.$"
