SproutTower_1F_MapScripts::
	.byte 0

SproutTower_1F_EventScript_SageChow::
	trainerbattle_single TRAINER_JR_CHOW, SproutTower_Text_SageChow_Seen, SproutTower_Text_SageChow_Beaten
	msgbox SproutTower_Text_SageChow_AfterBattle, MSGBOX_AUTOCLOSE
	end

SproutTower_Text_SageChow_Seen:
	.string "We stand guard in this tower.\p"
	.string "Here, we express our gratitude\n"
	.string "to honor all POKéMON.$"

SproutTower_Text_SageChow_Beaten:
	.string "Th-Thank you!$"

SproutTower_Text_SageChow_AfterBattle:
	.string "All living beings coexist\n"
	.string "through cooperation.\p"
	.string "We must always be thankful\n"
	.string "for this.$"

@ ---- v3-johto-items NPCs (tools_hns/items/specs) BEGIN ----
SproutTower_1F_EventScript_Teacher::
	msgbox SproutTower_1F_Text_Teacher, MSGBOX_NPC
	end

SproutTower_1F_Text_Teacher:
	.string "See the pillar shaking?\p"
	.string "People are training upstairs.$"

SproutTower_1F_EventScript_Sage2::
	msgbox SproutTower_1F_Text_Sage2, MSGBOX_NPC
	end

SproutTower_1F_Text_Sage2:
	.string "SPROUT TOWER was built long ago\n"
	.string "as a place for POKéMON training.$"

SproutTower_1F_EventScript_Sage1::
	msgbox SproutTower_1F_Text_Sage1, MSGBOX_NPC
	end

SproutTower_1F_Text_Sage1:
	.string "Climb to the top, and you will\n"
	.string "meet our elder.\p"
	.string "He is the final test.$"

SproutTower_1F_EventScript_Granny::
	msgbox SproutTower_1F_Text_Granny, MSGBOX_NPC
	end

SproutTower_1F_Text_Granny:
	.string "A BELLSPROUT over 100 feet\n"
	.string "tall.\p"
	.string "People say that it became the\n"
	.string "center pillar here.$"
@ ---- v3-johto-items NPCs END ----
