CherrygroveCity_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, CherrygroveCity_PokemonCenter_OnTransition
	.byte 0

CherrygroveCity_PokemonCenter_OnTransition::
	setrespawn HEAL_LOCATION_JOHTO_CHERRYGROVE
	end

CherrygroveCity_PokemonCenter_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end

