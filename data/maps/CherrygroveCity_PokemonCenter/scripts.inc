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

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ pcnpc BEGIN

CherrygroveCity_PokemonCenter_EventScript_Fisher::
	msgbox CherrygroveCity_PokemonCenter_Text_Fisher, MSGBOX_NPC
	end

CherrygroveCity_PokemonCenter_Text_Fisher:
	.string "It's great. I can store hundreds of\n"
	.string "POKéMON, and it's all free.$"

CherrygroveCity_PokemonCenter_EventScript_Gentleman::
	msgbox CherrygroveCity_PokemonCenter_Text_Gentleman, MSGBOX_NPC
	end

CherrygroveCity_PokemonCenter_Text_Gentleman:
	.string "That PC is free for any trainer to\n"
	.string "use.$"

CherrygroveCity_PokemonCenter_EventScript_Teacher::
	msgbox CherrygroveCity_PokemonCenter_Text_Teacher, MSGBOX_NPC
	end

CherrygroveCity_PokemonCenter_Text_Teacher:
	.string "If your POKéMON are hurt, the nurse\n"
	.string "will heal them for free.\p"
	.string "And you can store the ones you can't\n"
	.string "carry in any PC here.$"
@ pcnpc END
@ ---- v3-npc END ----
