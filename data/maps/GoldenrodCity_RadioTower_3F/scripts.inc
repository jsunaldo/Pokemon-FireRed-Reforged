GoldenrodCity_RadioTower_3F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, GoldenrodCity_RadioTower_3F_OnTransition
	.byte 0

GoldenrodCity_RadioTower_3F_OnTransition::
	call EventScript_RadioTowerTakeoverFlags
	end

GoldenrodCity_RadioTower_3F_EventScript_GruntA::
	trainerbattle_single TRAINER_ROCKET_RT_3F_GRUNT_A, GoldenrodCity_RadioTower_3F_Text_GruntASeen, GoldenrodCity_RadioTower_3F_Text_GruntABeaten
	msgbox GoldenrodCity_RadioTower_3F_Text_GruntAAfter, MSGBOX_AUTOCLOSE
	end

GoldenrodCity_RadioTower_3F_EventScript_GruntB::
	trainerbattle_single TRAINER_ROCKET_RT_3F_GRUNT_B, GoldenrodCity_RadioTower_3F_Text_GruntBSeen, GoldenrodCity_RadioTower_3F_Text_GruntBBeaten
	msgbox GoldenrodCity_RadioTower_3F_Text_GruntBAfter, MSGBOX_AUTOCLOSE
	end

GoldenrodCity_RadioTower_3F_Text_GruntASeen:
	.string "Hey, kid! You are in a restricted\n"
	.string "area!$"

GoldenrodCity_RadioTower_3F_Text_GruntABeaten:
	.string "Hmm... I lost.$"

GoldenrodCity_RadioTower_3F_Text_GruntAAfter:
	.string "There is a card key lock on the\n"
	.string "east stairs. Whoever sits in the\l"
	.string "office upstairs has the key.$"

GoldenrodCity_RadioTower_3F_Text_GruntBSeen:
	.string "The east stairs go to the studio.\n"
	.string "No civilians allowed!$"

GoldenrodCity_RadioTower_3F_Text_GruntBBeaten:
	.string "I should not have messed with\n"
	.string "you...$"

GoldenrodCity_RadioTower_3F_Text_GruntBAfter:
	.string "The office stairs are in the west.\n"
	.string "The man up there is acting as the\l"
	.string "DIRECTOR.$"

@ Card-key lock on the east stairs (coord trigger below the stairs, VAR_ROCKET_ARC == 3): shut until the fake DIRECTOR gives up the CARD KEY.
RA_GoldenrodCity_RadioTower_3F_EventScript_CardReader::
	lockall
	playse SE_PC_ON
	msgbox GoldenrodCity_RadioTower_3F_Text_CardReaderLocked, MSGBOX_DEFAULT
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, GoldenrodCity_RadioTower_3F_Movement_StepBack
	waitmovement 0
	releaseall
	end

GoldenrodCity_RadioTower_3F_Movement_StepBack:
	walk_down
	step_end

GoldenrodCity_RadioTower_3F_Text_CardReaderLocked:
	.string "A card reader holds the stairs\n"
	.string "shut.\p"
	.string "It needs a CARD KEY.$"

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ emptysweep BEGIN

GoldenrodCity_RadioTower_3F_EventScript_SuperNerd::
	msgbox GoldenrodCity_RadioTower_3F_Text_SuperNerd, MSGBOX_NPC
	end

GoldenrodCity_RadioTower_3F_Text_SuperNerd:
	.string "We have recordings of the cries of\n"
	.string "all POKéMON that have been found.\p"
	.string "We must have about 200 kinds.$"

GoldenrodCity_RadioTower_3F_EventScript_GymGuide::
	msgbox GoldenrodCity_RadioTower_3F_Text_GymGuide, MSGBOX_NPC
	end

GoldenrodCity_RadioTower_3F_Text_GymGuide:
	.string "To trainers, POKéMON are their\n"
	.string "beloved partners.\p"
	.string "It was terrible how TEAM ROCKET\n"
	.string "tried to control POKéMON.$"
@ emptysweep END
@ ---- v3-npc END ----

GoldenrodCity_RadioTower_3F_EventScript_PersonnelSign::
	msgbox GoldenrodCity_RadioTower_3F_Text_PersonnelSign, MSGBOX_SIGN
	end

GoldenrodCity_RadioTower_3F_Text_PersonnelSign:
	.string "3F PERSONNEL$"

GoldenrodCity_RadioTower_3F_EventScript_PokemonMusicSign::
	msgbox GoldenrodCity_RadioTower_3F_Text_PokemonMusicSign, MSGBOX_SIGN
	end

GoldenrodCity_RadioTower_3F_Text_PokemonMusicSign:
	.string "POKéMON MUSIC with Host DJ BEN$"
