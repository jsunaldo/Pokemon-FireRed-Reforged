JohtoSafariGate_PokemonCenter_MapScripts::
	.byte 0

JohtoSafariGate_PokemonCenter_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end
