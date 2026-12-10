MtSilver_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, MtSilver_PokemonCenter_OnTransition
	.byte 0

MtSilver_PokemonCenter_OnTransition::
	setrespawn HEAL_LOCATION_JOHTO_MT_SILVER
	end

MtSilver_PokemonCenter_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end

@ ---- v3-johto-items NPCs (tools_hns/items/specs) BEGIN ----
MtSilver_PokemonCenter_EventScript_Meara::
	msgbox MtSilver_PokemonCenter_Text_Meara, MSGBOX_NPC
	end

MtSilver_PokemonCenter_Text_Meara:
	.string "I'm a researcher from the PEWTER\n"
	.string "CITY museum.\p"
	.string "An unusual amount of artifacts have\n"
	.string "been discovered in this area, so\l"
	.string "I've come here to investigate.\p"
	.string "There are no records of a\n"
	.string "civilization around the mountain,\l"
	.string "but the artifacts are almost\l"
	.string "certainly man-made.\p"
	.string "It is really quite mysterious.$"
@ ---- v3-johto-items NPCs END ----

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ pcnpc BEGIN

MtSilver_PokemonCenter_EventScript_Granny::
	msgbox MtSilver_PokemonCenter_Text_Granny, MSGBOX_NPC
	end

MtSilver_PokemonCenter_Text_Granny:
	.string "Trainers who seek power climb MT.\n"
	.string "SILVER despite its many dangers.\p"
	.string "With their trusted POKéMON, they\n"
	.string "must feel they can go anywhere.$"
@ pcnpc END
@ ---- v3-npc END ----
