EcruteakCity_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, EcruteakCity_PokemonCenter_OnTransition
	.byte 0

EcruteakCity_PokemonCenter_OnTransition::
	setrespawn HEAL_LOCATION_JOHTO_ECRUTEAK
	end

EcruteakCity_PokemonCenter_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ pcnpc BEGIN

EcruteakCity_PokemonCenter_EventScript_PokefanM::
	msgbox EcruteakCity_PokemonCenter_Text_PokefanM, MSGBOX_NPC
	end

EcruteakCity_PokemonCenter_Text_PokefanM:
	.string "The way the KIMONO GIRLS dance is\n"
	.string "marvelous.\p"
	.string "Just like the way they use their\n"
	.string "POKéMON.$"

EcruteakCity_PokemonCenter_EventScript_CooltrainerF::
	msgbox EcruteakCity_PokemonCenter_Text_CooltrainerF, MSGBOX_NPC
	end

EcruteakCity_PokemonCenter_Text_CooltrainerF:
	.string "MORTY, the GYM LEADER, is soooo\n"
	.string "cool.\p"
	.string "His POKéMON are really tough too.$"

EcruteakCity_PokemonCenter_EventScript_GymGuide::
	lock
	faceplayer
	goto_if_ge VAR_ROCKET_ARC, 6, EcruteakCity_PokemonCenter_EventScript_GymGuide_Alt
	msgbox EcruteakCity_PokemonCenter_Text_GymGuide, MSGBOX_DEFAULT
	release
	end

EcruteakCity_PokemonCenter_EventScript_GymGuide_Alt:
	msgbox EcruteakCity_PokemonCenter_Text_GymGuide_Alt, MSGBOX_DEFAULT
	release
	end

EcruteakCity_PokemonCenter_Text_GymGuide:
	.string "LAKE OF RAGE...\p"
	.string "The appearance of a GYARADOS\n"
	.string "swarm...\p"
	.string "I smell a conspiracy. I know it!$"

EcruteakCity_PokemonCenter_Text_GymGuide_Alt:
	.string "I knew it! A conspiracy!\p"
	.string "TEAM ROCKET was behind those\n"
	.string "GYARADOS at LAKE OF RAGE all along!$"
@ pcnpc END
@ ---- v3-npc END ----
