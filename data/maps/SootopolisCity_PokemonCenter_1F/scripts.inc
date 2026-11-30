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
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

SootopolisCity_PokemonCenter_1F_EventScript_Woman::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

SootopolisCity_PokemonCenter_1F_EventScript_NpcStub3::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

