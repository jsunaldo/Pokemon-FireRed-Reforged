VioletCity_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, VioletCity_PokemonCenter_OnTransition
	.byte 0

VioletCity_PokemonCenter_OnTransition::
	setrespawn HEAL_LOCATION_JOHTO_VIOLET
	end

VioletCity_PokemonCenter_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ pcnpc BEGIN

VioletCity_PokemonCenter_EventScript_GameboyKid::
	msgbox VioletCity_PokemonCenter_Text_GameboyKid, MSGBOX_NPC
	end

VioletCity_PokemonCenter_Text_GameboyKid:
	.string "A guy named BILL made the POKéMON PC\n"
	.string "storage system.$"

VioletCity_PokemonCenter_EventScript_Gentleman::
	msgbox VioletCity_PokemonCenter_Text_Gentleman, MSGBOX_NPC
	end

VioletCity_PokemonCenter_Text_Gentleman:
	.string "It was around three years ago.\p"
	.string "TEAM ROCKET was up to no good with\n"
	.string "POKéMON.\p"
	.string "But justice prevailed. A young kid\n"
	.string "broke them up.$"

VioletCity_PokemonCenter_EventScript_Youngster::
	msgbox VioletCity_PokemonCenter_Text_Youngster, MSGBOX_NPC
	end

VioletCity_PokemonCenter_Text_Youngster:
	.string "POKéMON are smart. They won't obey a\n"
	.string "trainer they don't respect.\p"
	.string "Without the right GYM BADGES, they\n"
	.string "will just do as they please.$"
@ pcnpc END
@ ---- v3-npc END ----
