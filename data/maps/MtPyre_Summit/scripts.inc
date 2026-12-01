MtPyre_Summit_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, MtPyre_Summit_OnTransition
	.byte 0

MtPyre_Summit_EventScript_OldMan::
	msgbox MtPyre_Summit_Text_OldMan, MSGBOX_NPC
	end

MtPyre_Summit_EventScript_OldLady::
	msgbox MtPyre_Summit_Text_OldLady, MSGBOX_NPC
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
	.string "Show me you'll treat the ORBS\l"
	.string "right!$"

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

MtPyre_Summit_Text_OldMan:
	.string "It happened long, long ago...\p"
	.string "The world was wracked by a ferocious\n"
	.string "clash between the POKéMON of the\l"
	.string "land and the POKéMON of the sea...\p"
	.string "The POKéMON of the land raised\n"
	.string "mountains and created continents...\p"
	.string "The POKéMON of the sea raised huge\n"
	.string "waves and carved out oceans...\p"
	.string "Their fierce duel raged without end.\p"
	.string "The world was engulfed in massive\n"
	.string "fires and vicious storms.\p"
	.string "It was then that the POKéMON of\n"
	.string "the sky descended from a storm.\p"
	.string "The POKéMON, shining a vivid green,\n"
	.string "becalmed the two enraged POKéMON.\p"
	.string "Then, its duty done, the green\n"
	.string "POKéMON flew off into the wild blue\l"
	.string "yonder...$"

MtPyre_Summit_Text_OldLady:
	.string "The two men who took the ORBS came\n"
	.string "back to return them on their own.\p"
	.string "Those men... Perhaps they are not so\n"
	.string "evil after all...$"
