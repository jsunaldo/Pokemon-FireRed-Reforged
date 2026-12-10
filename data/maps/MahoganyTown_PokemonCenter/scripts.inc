MahoganyTown_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, MahoganyTown_PokemonCenter_OnTransition
	.byte 0

MahoganyTown_PokemonCenter_OnTransition::
	setrespawn HEAL_LOCATION_JOHTO_MAHOGANY
	end

MahoganyTown_PokemonCenter_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end

MahoganyTown_PokemonCenter_EventScript_Hiker::
	lock
	faceplayer
	goto_if_ge VAR_ROCKET_ARC, 6, MahoganyTown_PokemonCenter_EventScript_HikerDisbanded
	msgbox MahoganyTown_PokemonCenter_Text_PokefanM, MSGBOX_DEFAULT
	release
	end

MahoganyTown_PokemonCenter_EventScript_HikerDisbanded::
	msgbox MahoganyTown_PokemonCenter_Text_PokefanMDisbanded, MSGBOX_DEFAULT
	release
	end

MahoganyTown_PokemonCenter_EventScript_Boy::
	msgbox MahoganyTown_PokemonCenter_Text_Youngster, MSGBOX_NPC
	end

MahoganyTown_PokemonCenter_EventScript_Girl::
	msgbox MahoganyTown_PokemonCenter_Text_CooltrainerF, MSGBOX_NPC
	end

MahoganyTown_PokemonCenter_Text_PokefanM:
    .string "What's this? TEAM ROCKET has come\n"
    .string "back?\p"
    .string "I saw some men in black at LAKE OF\n"
    .string "RAGE…$"

MahoganyTown_PokemonCenter_Text_PokefanMDisbanded:
    .string "TEAM ROCKET really is finished this\n"
    .string "time, I hear.\p"
    .string "Those men in black at LAKE OF RAGE\n"
    .string "are gone, too.$"

MahoganyTown_PokemonCenter_Text_Youngster:
    .string "I stop my POKéMON from evolving too\n"
    .string "early.\p"
    .string "I make them learn certain moves\n"
    .string "before I let them evolve.$"

MahoganyTown_PokemonCenter_Text_CooltrainerF:
    .string "POKéMON do become stronger when\n"
    .string "they evolve,\p"
    .string "but they also learn moves more\n"
    .string "slowly.$"
