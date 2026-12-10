GoldenrodCity_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, GoldenrodCity_PokemonCenter_OnTransition
	.byte 0

GoldenrodCity_PokemonCenter_OnTransition::
	setrespawn HEAL_LOCATION_JOHTO_GOLDENROD
	end

GoldenrodCity_PokemonCenter_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ pcnpc BEGIN

GoldenrodCity_PokemonCenter_EventScript_GameboyKid::
	msgbox GoldenrodCity_PokemonCenter_Text_GameboyKid, MSGBOX_NPC
	end

GoldenrodCity_PokemonCenter_Text_GameboyKid:
	.string "Don't spend your whole wallet at the\n"
	.string "GAME CORNER!\p"
	.string "Save some for the DEPT. STORE.$"

GoldenrodCity_PokemonCenter_EventScript_Lass::
	msgbox GoldenrodCity_PokemonCenter_Text_Lass, MSGBOX_NPC
	end

GoldenrodCity_PokemonCenter_Text_Lass:
	.string "A higher level POKéMON doesn't\n"
	.string "always win.\p"
	.string "After all, it may have a type\n"
	.string "disadvantage.\p"
	.string "I don't think there is a single\n"
	.string "POKéMON that is the toughest.$"

GoldenrodCity_PokemonCenter_EventScript_PokefanF::
	msgbox GoldenrodCity_PokemonCenter_Text_PokefanF, MSGBOX_NPC
	end

GoldenrodCity_PokemonCenter_Text_PokefanF:
	.string "Oh my, your pack looks so heavy!\p"
	.string "You should leave some POKéMON in the\n"
	.string "PC. It's free to use.$"
@ pcnpc END
@ ---- v3-npc END ----
