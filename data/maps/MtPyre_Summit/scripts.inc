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
	.string "You're caught in the middle now!\p"
	.string "TEAM MAGMA and TEAM AQUA both want\n"
	.string "this place, and I won't give it up!$"

MtPyre_Summit_Text_Grunt2Defeat:
	.string "I should’ve let TEAM MAGMA wear you\n"
	.string "down first...$"

MtPyre_Summit_Text_Grunt2PostBattle:
	.string "You don't know anything!\n"
	.string "So why are you messing with us?$"

MtPyre_Summit_Text_Grunt1Intro:
	.string "TEAM AQUA?! They're up here, too!\p"
	.string "I won't let them near the ORBS\n"
	.string "again!$"

MtPyre_Summit_Text_Grunt1Defeat:
	.string "Ugh... I thought you were just another\n"
	.string "TEAM AQUA goon...$"

MtPyre_Summit_Text_Grunt1PostBattle:
	.string "Yeah, you’re tough...\n"
	.string "But TEAM MAGMA won’t give up!$"

MtPyre_Summit_EventScript_BusyAquaGrunt::
	msgbox MtPyre_Summit_Text_AquaGruntOnGuard, MSGBOX_NPC
	end

MtPyre_Summit_Text_AquaGruntOnGuard:
	.string "I'm on guard duty. I can't talk now.\p"
	.string "Please don't disturb the ORBS here.$"
