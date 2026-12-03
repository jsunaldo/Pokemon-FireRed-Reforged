PacifidlogTown_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, PacifidlogTown_PokemonCenter_1F_OnTransition
	.byte 0

PacifidlogTown_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_HOENN_PACIFIDLOG
	end

PacifidlogTown_PokemonCenter_1F_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end

PacifidlogTown_PokemonCenter_1F_EventScript_OldMan::
	msgbox PacifidlogTown_PokemonCenter_1F_Text_AncestorsLivedOnBoats, MSGBOX_NPC
	end

PacifidlogTown_PokemonCenter_1F_EventScript_Girl::
	msgbox PacifidlogTown_PokemonCenter_1F_Text_WhatColorTrainerCard, MSGBOX_NPC
	end

PacifidlogTown_PokemonCenter_1F_EventScript_Woman::
	msgbox PacifidlogTown_PokemonCenter_1F_Text_OnColonyOfCorsola, MSGBOX_NPC
	end

PacifidlogTown_PokemonCenter_1F_Text_AncestorsLivedOnBoats:
	.string "The ancestors of the people in\n"
	.string "PACIFIDLOG were said to have been\l"
	.string "born on boats and then lived and\l"
	.string "died aboard them.\p"
	.string "I understand that they lived that\n"
	.string "way because they were searching for\l"
	.string "something.$"

PacifidlogTown_PokemonCenter_1F_Text_WhatColorTrainerCard:
	.string "What color is your TRAINER CARD?\n"
	.string "Mine's copper!$"

PacifidlogTown_PokemonCenter_1F_Text_OnColonyOfCorsola:
	.string "PACIFIDLOG TOWN floats on top of\n"
	.string "a colony of CORSOLA.\p"
	.string "If I told you that, would you\n"
	.string "believe me?$"

PacifidlogTown_PokemonCenter_1F_Text_NpcStub4:
	.string "I teach nothing here these days.\p"
	.string "But I'll gladly talk about the old\n"
	.string "battles of this coast.$"

PacifidlogTown_PokemonCenter_1F_EventScript_ExplosionTutor::
	lock
	faceplayer
	goto_if_set FLAG_SYS_GAME_CLEAR, PacifidlogTown_PokemonCenter_1F_EventScript_ExplosionUnlimited
	goto_if_set FLAG_HR2_TUTOR_EXPLOSION, PacifidlogTown_PokemonCenter_1F_EventScript_ExplosionTaught
	msgbox MoveTutor_Text_ExplosionTeach, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, PacifidlogTown_PokemonCenter_1F_EventScript_ExplosionDeclined
	call EventScript_CanOnlyBeLearnedOnce
	goto_if_eq VAR_RESULT, NO, PacifidlogTown_PokemonCenter_1F_EventScript_ExplosionDeclined
	goto PacifidlogTown_PokemonCenter_1F_EventScript_ExplosionChoose
	end

PacifidlogTown_PokemonCenter_1F_EventScript_ExplosionUnlimited::
	msgbox MoveTutor_Text_ExplosionTeach, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, PacifidlogTown_PokemonCenter_1F_EventScript_ExplosionDeclined
	goto PacifidlogTown_PokemonCenter_1F_EventScript_ExplosionChoose
	end

PacifidlogTown_PokemonCenter_1F_EventScript_ExplosionChoose::
	msgbox MoveTutor_Text_ExplosionWhichMon, MSGBOX_DEFAULT
	setvar VAR_0x8005, MOVETUTOR_EXPLOSION
	call EventScript_ChooseMoveTutorMon
	goto_if_eq VAR_RESULT, FALSE, PacifidlogTown_PokemonCenter_1F_EventScript_ExplosionDeclined
	setflag FLAG_HR2_TUTOR_EXPLOSION
	goto PacifidlogTown_PokemonCenter_1F_EventScript_ExplosionTaught
	end

PacifidlogTown_PokemonCenter_1F_EventScript_ExplosionDeclined::
	msgbox MoveTutor_Text_ExplosionDeclined, MSGBOX_DEFAULT
	release
	end

PacifidlogTown_PokemonCenter_1F_EventScript_ExplosionTaught::
	msgbox MoveTutor_Text_ExplosionTaught, MSGBOX_DEFAULT
	release
	end

MoveTutor_Text_ExplosionTeach:
	.string "I don't intend to be going nowhere\n"
	.string "fast in the sticks like this forever.\p"
	.string "You watch me, I'll get out to the\n"
	.string "city and become a huge hit.\p"
	.string "Seriously, I'm going to cause a\n"
	.string "huge EXPLOSION of popularity!\p"
	.string "If you overheard that, I'll\n"
	.string "happily teach EXPLOSION to your\l"
	.string "POKéMON!$"

MoveTutor_Text_ExplosionDeclined:
	.string "Gaah! You're turning me down\n"
	.string "because I live in the country?$"

MoveTutor_Text_ExplosionWhichMon:
	.string "Fine! An EXPLOSION it is!\n"
	.string "Which POKéMON wants to blow up?$"

MoveTutor_Text_ExplosionTaught:
	.string "For a long time, I've taught\n"
	.string "POKéMON how to use EXPLOSION, but\l"
	.string "I've yet to ignite my own\n"
	.string "EXPLOSION…\p"
	.string "Maybe it's because deep down, I\n"
	.string "would rather stay here…$"
