GoldenrodCity_RadioTower_4F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, GoldenrodCity_RadioTower_4F_OnTransition
	.byte 0

GoldenrodCity_RadioTower_4F_OnTransition::
	call EventScript_RadioTowerTakeoverFlags
	end

GoldenrodCity_RadioTower_4F_EventScript_GruntM::
	trainerbattle_single TRAINER_ROCKET_RT_4F_GRUNT_M, GoldenrodCity_RadioTower_4F_Text_GruntMSeen, GoldenrodCity_RadioTower_4F_Text_GruntMBeaten
	msgbox GoldenrodCity_RadioTower_4F_Text_GruntMAfter, MSGBOX_AUTOCLOSE
	end

GoldenrodCity_RadioTower_4F_EventScript_Executive::
	trainerbattle_single TRAINER_ROCKET_RT_EXECUTIVE, GoldenrodCity_RadioTower_4F_Text_ExecutiveSeen, GoldenrodCity_RadioTower_4F_Text_ExecutiveBeaten
	msgbox GoldenrodCity_RadioTower_4F_Text_ExecutiveAfter, MSGBOX_AUTOCLOSE
	end

GoldenrodCity_RadioTower_4F_EventScript_GruntF::
	trainerbattle_single TRAINER_ROCKET_RT_4F_GRUNT_F, GoldenrodCity_RadioTower_4F_Text_GruntFSeen, GoldenrodCity_RadioTower_4F_Text_GruntFBeaten
	msgbox GoldenrodCity_RadioTower_4F_Text_GruntFAfter, MSGBOX_AUTOCLOSE
	end

GoldenrodCity_RadioTower_4F_Text_GruntMSeen:
	.string "This floor is off limits! Turn\n"
	.string "back!$"

GoldenrodCity_RadioTower_4F_Text_GruntMBeaten:
	.string "Wha...? I lost?$"

GoldenrodCity_RadioTower_4F_Text_GruntMAfter:
	.string "I only do what the executives tell\n"
	.string "me.$"

GoldenrodCity_RadioTower_4F_Text_ExecutiveSeen:
	.string "I am an EXECUTIVE of TEAM ROCKET.\n"
	.string "Someone who beat the GYM LEADERS\l"
	.string "and LANCE should know better than\l"
	.string "to barge in here.$"

GoldenrodCity_RadioTower_4F_Text_ExecutiveBeaten:
	.string "My plans... crushed!$"

GoldenrodCity_RadioTower_4F_Text_ExecutiveAfter:
	.string "ARCHER will not forgive this loss,\n"
	.string "but he will beat you himself.$"

GoldenrodCity_RadioTower_4F_Text_GruntFSeen:
	.string "The road to the studio is closed!\n"
	.string "Nobody goes through!$"

GoldenrodCity_RadioTower_4F_Text_GruntFBeaten:
	.string "I have no strength left...$"

GoldenrodCity_RadioTower_4F_Text_GruntFAfter:
	.string "You need a CARD KEY to open the\n"
	.string "stairs to the studio.$"

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ emptysweep BEGIN

GoldenrodCity_RadioTower_4F_EventScript_Fisher::
	msgbox GoldenrodCity_RadioTower_4F_Text_Fisher, MSGBOX_NPC
	end

GoldenrodCity_RadioTower_4F_Text_Fisher:
	.string "I listened to the radio while I was\n"
	.string "at the RUINS.\p"
	.string "I heard a strange broadcast there.$"

GoldenrodCity_RadioTower_4F_EventScript_DjMary::
	msgbox GoldenrodCity_RadioTower_4F_Text_DjMary, MSGBOX_NPC
	end

GoldenrodCity_RadioTower_4F_Text_DjMary:
	.string "MARY: Please tune in to me on PROF.\n"
	.string "OAK's POKéMON TALK show.$"

GoldenrodCity_RadioTower_4F_EventScript_Meowth::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_MEOWTH, CRY_MODE_NORMAL
	msgbox GoldenrodCity_RadioTower_4F_Text_Meowth, MSGBOX_DEFAULT
	waitmoncry
	release
	end

GoldenrodCity_RadioTower_4F_Text_Meowth:
	.string "MEOWTH: Meowth...$"
@ emptysweep END
@ ---- v3-npc END ----

GoldenrodCity_RadioTower_4F_EventScript_ProductionSign::
	msgbox GoldenrodCity_RadioTower_4F_Text_ProductionSign, MSGBOX_SIGN
	end

GoldenrodCity_RadioTower_4F_Text_ProductionSign:
	.string "4F PRODUCTION$"

GoldenrodCity_RadioTower_4F_EventScript_Studio2Sign::
	msgbox GoldenrodCity_RadioTower_4F_Text_Studio2Sign, MSGBOX_SIGN
	end

GoldenrodCity_RadioTower_4F_Text_Studio2Sign:
	.string "4F STUDIO 2$"
