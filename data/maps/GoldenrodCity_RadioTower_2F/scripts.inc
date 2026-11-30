GoldenrodCity_RadioTower_2F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, GoldenrodCity_RadioTower_2F_OnTransition
	.byte 0

GoldenrodCity_RadioTower_2F_OnTransition::
	call EventScript_RadioTowerTakeoverFlags
	end

GoldenrodCity_RadioTower_2F_EventScript_GruntM::
	trainerbattle_single TRAINER_ROCKET_RT_2F_GRUNT_M, GoldenrodCity_RadioTower_2F_Text_GruntMSeen, GoldenrodCity_RadioTower_2F_Text_GruntMBeaten
	msgbox GoldenrodCity_RadioTower_2F_Text_GruntMAfter, MSGBOX_AUTOCLOSE
	end

GoldenrodCity_RadioTower_2F_EventScript_GruntF::
	trainerbattle_single TRAINER_ROCKET_RT_2F_GRUNT_F, GoldenrodCity_RadioTower_2F_Text_GruntFSeen, GoldenrodCity_RadioTower_2F_Text_GruntFBeaten
	msgbox GoldenrodCity_RadioTower_2F_Text_GruntFAfter, MSGBOX_AUTOCLOSE
	end

GoldenrodCity_RadioTower_2F_Text_GruntMSeen:
	.string "You came all the way up here? You\n"
	.string "are not getting past me. The RADIO\l"
	.string "TOWER is ours!$"

GoldenrodCity_RadioTower_2F_Text_GruntMBeaten:
	.string "My WEEZING and MUK could not do it!$"

GoldenrodCity_RadioTower_2F_Text_GruntMAfter:
	.string "The signal from MAHOGANY got cut\n"
	.string "off, but the boss is still going.$"

GoldenrodCity_RadioTower_2F_Text_GruntFSeen:
	.string "We are the new TEAM ROCKET! Hm? Not\n"
	.string "so new? Details!$"

GoldenrodCity_RadioTower_2F_Text_GruntFBeaten:
	.string "I lost... My ARBOK is embarrassed.$"

GoldenrodCity_RadioTower_2F_Text_GruntFAfter:
	.string "Ugh, whatever. The executives will\n"
	.string "take care of you upstairs.$"
