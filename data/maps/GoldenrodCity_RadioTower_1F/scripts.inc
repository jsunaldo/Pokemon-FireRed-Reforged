GoldenrodCity_RadioTower_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, GoldenrodCity_RadioTower_1F_OnTransition
	.byte 0

GoldenrodCity_RadioTower_1F_OnTransition::
	call EventScript_RadioTowerTakeoverFlags
	end

GoldenrodCity_RadioTower_1F_EventScript_Grunt::
	trainerbattle_single TRAINER_ROCKET_RT_1F_GRUNT, GoldenrodCity_RadioTower_1F_Text_GruntSeen, GoldenrodCity_RadioTower_1F_Text_GruntBeaten
	msgbox GoldenrodCity_RadioTower_1F_Text_GruntAfter, MSGBOX_AUTOCLOSE
	end

GoldenrodCity_RadioTower_1F_Text_GruntSeen:
	.string "Stop right there! This RADIO TOWER\n"
	.string "belongs to TEAM ROCKET now!\p"
	.string "Nobody gets upstairs!$"

GoldenrodCity_RadioTower_1F_Text_GruntBeaten:
	.string "Ow! You busted my RATICATE!$"

GoldenrodCity_RadioTower_1F_Text_GruntAfter:
	.string "I thought TEAM ROCKET had\n"
	.string "disbanded. The boss says it was\l"
	.string "only a rest.\p"
	.string "Go on up if you can. You will not\n"
	.string "get far.$"

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ emptysweep BEGIN

GoldenrodCity_RadioTower_1F_EventScript_Receptionist::
	msgbox GoldenrodCity_RadioTower_1F_Text_Receptionist, MSGBOX_NPC
	end

GoldenrodCity_RadioTower_1F_Text_Receptionist:
	.string "Welcome!\p"
	.string "Hello. I'm sorry, but we're not\n"
	.string "offering any tours today.$"

GoldenrodCity_RadioTower_1F_EventScript_Lass::
	msgbox GoldenrodCity_RadioTower_1F_Text_Lass, MSGBOX_NPC
	end

GoldenrodCity_RadioTower_1F_Text_Lass:
	.string "BEN is a fabulous DJ.\p"
	.string "His sweet voice makes me melt!$"

GoldenrodCity_RadioTower_1F_EventScript_Youngster::
	msgbox GoldenrodCity_RadioTower_1F_Text_Youngster, MSGBOX_NPC
	end

GoldenrodCity_RadioTower_1F_Text_Youngster:
	.string "I love MARY, from POKéMON TALK.\p"
	.string "I only know what she sounds like,\n"
	.string "though.$"
@ emptysweep END
@ ---- v3-npc END ----

GoldenrodCity_RadioTower_1F_EventScript_Directory::
	msgbox GoldenrodCity_RadioTower_1F_Text_Directory, MSGBOX_SIGN
	end

GoldenrodCity_RadioTower_1F_Text_Directory:
	.string "1F RECEPTION\n"
	.string "2F SALES\p"
	.string "3F PERSONNEL\n"
	.string "4F PRODUCTION\p"
	.string "5F DIRECTOR'S OFFICE$"
