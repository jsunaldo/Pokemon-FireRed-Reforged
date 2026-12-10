OlivineCity_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, OlivineCity_PokemonCenter_OnTransition
	.byte 0

OlivineCity_PokemonCenter_OnTransition::
	setrespawn HEAL_LOCATION_JOHTO_OLIVINE
	end

OlivineCity_PokemonCenter_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ pcnpc BEGIN

OlivineCity_PokemonCenter_EventScript_FishingGuru::
	lock
	faceplayer
	specialvar VAR_RESULT, GetLeadMonFriendship
	goto_if_lt VAR_RESULT, 2, OlivineCity_PokemonCenter_EventScript_FishingGuru_Low
	goto_if_lt VAR_RESULT, 4, OlivineCity_PokemonCenter_EventScript_FishingGuru_Mid
	msgbox OlivineCity_PokemonCenter_Text_FishingGuru_High, MSGBOX_DEFAULT
	release
	end

OlivineCity_PokemonCenter_EventScript_FishingGuru_Low:
	msgbox OlivineCity_PokemonCenter_Text_FishingGuru_Low, MSGBOX_DEFAULT
	release
	end

OlivineCity_PokemonCenter_EventScript_FishingGuru_Mid:
	msgbox OlivineCity_PokemonCenter_Text_FishingGuru_Mid, MSGBOX_DEFAULT
	release
	end

OlivineCity_PokemonCenter_Text_FishingGuru_Low:
	.string "You haven't tamed your POKéMON.\p"
	.string "If you aren't nice, it'll pout.$"

OlivineCity_PokemonCenter_Text_FishingGuru_Mid:
	.string "POKéMON get more friendly if you\n"
	.string "spend time with them.$"

OlivineCity_PokemonCenter_Text_FishingGuru_High:
	.string "Wow! You and your POKéMON are really\n"
	.string "close!$"

OlivineCity_PokemonCenter_EventScript_Fisher::
	msgbox OlivineCity_PokemonCenter_Text_Fisher, MSGBOX_NPC
	end

OlivineCity_PokemonCenter_Text_Fisher:
	.string "The OLIVINE CAFE next door is packed\n"
	.string "with SAILORS.\p"
	.string "Those guys sure can eat. The sea\n"
	.string "builds a big appetite!$"

OlivineCity_PokemonCenter_EventScript_Teacher::
	msgbox OlivineCity_PokemonCenter_Text_Teacher, MSGBOX_NPC
	end

OlivineCity_PokemonCenter_Text_Teacher:
	.string "There's a person in CIANWOOD CITY\n"
	.string "across the sea.\p"
	.string "I heard him bragging about his rare\n"
	.string "POKéMON.$"
@ pcnpc END
@ ---- v3-npc END ----
