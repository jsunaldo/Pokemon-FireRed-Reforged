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

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ emptysweep BEGIN

GoldenrodCity_RadioTower_2F_EventScript_SuperNerd::
	msgbox GoldenrodCity_RadioTower_2F_Text_SuperNerd, MSGBOX_NPC
	end

GoldenrodCity_RadioTower_2F_Text_SuperNerd:
	.string "Radio waves from this tower reach\n"
	.string "all of JOHTO.\p"
	.string "Tune in!$"

GoldenrodCity_RadioTower_2F_EventScript_Teacher::
	msgbox GoldenrodCity_RadioTower_2F_Text_Teacher, MSGBOX_NPC
	end

GoldenrodCity_RadioTower_2F_Text_Teacher:
	.string "Lullabies on the radio may make\n"
	.string "POKéMON sleep.$"

GoldenrodCity_RadioTower_2F_EventScript_Jigglypuff::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_JIGGLYPUFF, CRY_MODE_NORMAL
	msgbox GoldenrodCity_RadioTower_2F_Text_Jigglypuff, MSGBOX_DEFAULT
	waitmoncry
	release
	end

GoldenrodCity_RadioTower_2F_Text_Jigglypuff:
	.string "JIGGLYPUFF: Jiggly...$"
@ emptysweep END
@ ---- v3-npc END ----

GoldenrodCity_RadioTower_2F_EventScript_OakTalkSign::
	msgbox GoldenrodCity_RadioTower_2F_Text_OakTalkSign, MSGBOX_SIGN
	end

GoldenrodCity_RadioTower_2F_Text_OakTalkSign:
	.string "PROF.OAK'S POKéMON TALK\p"
	.string "The Hottest Show on the Air!$"

GoldenrodCity_RadioTower_2F_EventScript_SalesSign::
	msgbox GoldenrodCity_RadioTower_2F_Text_SalesSign, MSGBOX_SIGN
	end

GoldenrodCity_RadioTower_2F_Text_SalesSign:
	.string "2F SALES$"
