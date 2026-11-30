SootopolisCity_PokemonCenter_1F_MapScripts::
	.byte 0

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

