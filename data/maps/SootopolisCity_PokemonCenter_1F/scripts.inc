SootopolisCity_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SootopolisCity_PokemonCenter_1F_OnTransition
	.byte 0

SootopolisCity_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_HOENN_SOOTOPOLIS
	end

SootopolisCity_PokemonCenter_1F_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end

SootopolisCity_PokemonCenter_1F_EventScript_Gentleman::
	msgbox SootopolisCity_PokemonCenter_1F_Text_Gentleman, MSGBOX_NPC
	end

SootopolisCity_PokemonCenter_1F_EventScript_Woman::
	msgbox SootopolisCity_PokemonCenter_1F_Text_Woman, MSGBOX_NPC
	end

SootopolisCity_PokemonCenter_1F_EventScript_NpcStub3::
	msgbox SootopolisCity_PokemonCenter_1F_Text_NpcStub3, MSGBOX_NPC
	end

SootopolisCity_PokemonCenter_1F_Text_Gentleman:
	.string "WALLACE is the leader of this town's\n"
	.string "GYM, and he's one of the toughest\l"
	.string "TRAINERS in the whole HOENN region.$"

SootopolisCity_PokemonCenter_1F_Text_Woman:
	.string "Whenever, wherever, and whatever\n"
	.string "happens, I will always be friends\l"
	.string "with POKéMON.\p"
	.string "Because it's fun to be with\n"
	.string "POKéMON!$"

SootopolisCity_PokemonCenter_1F_Text_NpcStub3:
	.string "I once taught a ferocious move.\p"
	.string "Strength and spirit go together!$"
