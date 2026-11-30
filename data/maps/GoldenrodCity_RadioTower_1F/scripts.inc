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
