AzaleaTown_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, AzaleaTown_PokemonCenter_OnTransition
	.byte 0

AzaleaTown_PokemonCenter_OnTransition::
	setrespawn HEAL_LOCATION_JOHTO_AZALEA
	end

AzaleaTown_PokemonCenter_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ pcnpc BEGIN

AzaleaTown_PokemonCenter_EventScript_Gentleman::
	msgbox AzaleaTown_PokemonCenter_Text_Gentleman, MSGBOX_NPC
	end

AzaleaTown_PokemonCenter_Text_Gentleman:
	.string "Back in my day, a POKéMON had to\n"
	.string "know CUT just to clear a bush.\p"
	.string "Now you just carry a MACHETE!\n"
	.string "Trainers have it easy these days.$"

AzaleaTown_PokemonCenter_EventScript_FishingGuru::
	msgbox AzaleaTown_PokemonCenter_Text_FishingGuru, MSGBOX_NPC
	end

AzaleaTown_PokemonCenter_Text_FishingGuru:
	.string "BILL's PC can store 30 POKéMON in\n"
	.string "each BOX, and there are 14 BOXES.\p"
	.string "That's plenty of room for a\n"
	.string "collector!$"

AzaleaTown_PokemonCenter_EventScript_PokefanF::
	msgbox AzaleaTown_PokemonCenter_Text_PokefanF, MSGBOX_NPC
	end

AzaleaTown_PokemonCenter_Text_PokefanF:
	.string "Do you know about APRICORNS?\p"
	.string "Crack one open, hollow it out and\n"
	.string "fit it with a special device. Then\l"
	.string "you can catch POKéMON with it.\p"
	.string "Before POKé BALLS were invented,\n"
	.string "everyone used APRICORNS.\p"
	.string "KURT in this town still makes BALLS\n"
	.string "by hand.$"
@ pcnpc END
@ ---- v3-npc END ----
