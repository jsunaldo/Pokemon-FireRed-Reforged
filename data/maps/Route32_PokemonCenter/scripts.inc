Route32_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Route32_PokemonCenter_OnTransition
	.byte 0

Route32_PokemonCenter_OnTransition::
	setrespawn HEAL_LOCATION_JOHTO_ROUTE32
	end

Route32_PokemonCenter_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end

