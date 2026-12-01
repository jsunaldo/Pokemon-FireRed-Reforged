MtPyre_Summit_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, MtPyre_Summit_OnTransition
	.byte 0

MtPyre_Summit_EventScript_OldMan::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

MtPyre_Summit_EventScript_OldLady::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

MtPyre_Summit_EventScript_Grunt2::
	trainerbattle_single TRAINER_HR_GRUNT_MT_PYRE_2, MtPyre_Summit_Text_Grunt2Intro, MtPyre_Summit_Text_Grunt2Defeat
	msgbox MtPyre_Summit_Text_Grunt2PostBattle, MSGBOX_AUTOCLOSE
	end

MtPyre_Summit_EventScript_Grunt1::
	trainerbattle_single TRAINER_HR_GRUNT_MT_PYRE_1, MtPyre_Summit_Text_Grunt1Intro, MtPyre_Summit_Text_Grunt1Defeat
	msgbox MtPyre_Summit_Text_Grunt1PostBattle, MSGBOX_AUTOCLOSE
	end

MtPyre_Summit_Text_Grunt2Intro:
	.string "I was TEAM AQUA once. I helped\n"
	.string "wake KYOGRE, and I'm not proud.\p"
	.string "I stay up here to make up for it.\n"
	.string "Show me you'll treat the ORBS right!$"

MtPyre_Summit_Text_Grunt2Defeat:
	.string "I see. The ORBS are in good hands\n"
	.string "with a TRAINER like you.$"

MtPyre_Summit_Text_Grunt2PostBattle:
	.string "I'm sorry for all the trouble we\n"
	.string "caused. I'll keep watch here as\l"
	.string "long as it takes.$"

MtPyre_Summit_Text_Grunt1Intro:
	.string "TEAM MAGMA is gone. I know that.\n"
	.string "But I still guard these ORBS out\l"
	.string "of habit. Let me test you first!$"

MtPyre_Summit_Text_Grunt1Defeat:
	.string "You really are the KANTO CHAMPION.\n"
	.string "I can't argue with that.$"

MtPyre_Summit_Text_Grunt1PostBattle:
	.string "I wore the MAGMA red for so long.\n"
	.string "Standing guard here is all I have\l"
	.string "left of it. The ORBS are safe.$"

MtPyre_Summit_EventScript_BusyAquaGrunt::
	msgbox MtPyre_Summit_Text_AquaGruntOnGuard, MSGBOX_NPC
	end

MtPyre_Summit_Text_AquaGruntOnGuard:
	.string "I used to be TEAM AQUA. Now I just\n"
	.string "watch over the ORBS.\p"
	.string "Please don't disturb them.$"
