RustboroCity_PokemonSchool_MapScripts::
	.byte 0

RustboroCity_PokemonSchool_EventScript_GameboyKid1::
	msgbox RustboroCity_PokemonSchool_Text_TradingRightNow, MSGBOX_NPC
	end

RustboroCity_PokemonSchool_EventScript_GameboyKid2::
	msgbox RustboroCity_PokemonSchool_Text_AlwaysWantedSeedot, MSGBOX_NPC
	end

RustboroCity_PokemonSchool_EventScript_RichBoy::
	msgbox RustboroCity_PokemonSchool_Text_PokemontCantUseManMadeItems, MSGBOX_NPC
	end

RustboroCity_PokemonSchool_EventScript_Lass::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

RustboroCity_PokemonSchool_EventScript_SchoolKidM::
	msgbox RustboroCity_PokemonSchool_Text_PokemonHealItselfWithBerry, MSGBOX_NPC
	end

RustboroCity_PokemonSchool_EventScript_Teacher::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

RustboroCity_PokemonSchool_EventScript_SignStub0::
	msgbox Hoenn_Text_SignStub, MSGBOX_SIGN
	end

RustboroCity_PokemonSchool_EventScript_SignStub1::
	msgbox Hoenn_Text_SignStub, MSGBOX_SIGN
	end

RustboroCity_PokemonSchool_EventScript_SignStub2::
	msgbox Hoenn_Text_SignStub, MSGBOX_SIGN
	end

RustboroCity_PokemonSchool_EventScript_SignStub3::
	msgbox Hoenn_Text_SignStub, MSGBOX_SIGN
	end

RustboroCity_PokemonSchool_EventScript_StudentNotebook::
	msgbox RustboroCity_PokemonSchool_Text_StudentsNotes, MSGBOX_SIGN
	end

RustboroCity_PokemonSchool_Text_TradingRightNow:
	.string "Wild SPOINK make me too dizzy to go to\n"
	.string "ROUTE 116, so I'm trading POKéMON with\l"
	.string "my friend right now.$"

RustboroCity_PokemonSchool_Text_AlwaysWantedSeedot:
	.string "I always wanted SEEDOT, but I\n"
	.string "can't go to ROUTE 103 alone.\l"
	.string "I'm finally getting one!$"

RustboroCity_PokemonSchool_Text_PokemontCantUseManMadeItems:
	.string "I hear some trainers used to trade\n"
	.string "POKéMON to evolve them, but nowadays\l"
	.string "using an item or leveling them up is all\l"
	.string "they need.$"

RustboroCity_PokemonSchool_Text_PokemonHealItselfWithBerry:
	.string "POKéMON moves deal damage based\n"
	.string "on the move's type…\p"
	.string "Some types are SPECIAL, while others\n"
	.string "are PHYSICAL…\p"
	.string "I still can't keep it all straight, I\n"
	.string "should write them down again…$"

RustboroCity_PokemonSchool_Text_StudentsNotes:
	.string "It's this student's notebook…\n"
	.string "NORMAL, BUG, FLYING, GROUND,\l"
	.string "ROCK, FIGHTING, POISON,\l"
	.string "STEEL are PHYSICAL.\p"
	.string "DARK-type uses PHYSICAL\n"
	.string "ATTACK too.\p"
	.string "FIRE, WATER, GRASS, ICE,\n"
	.string "ELECTRIC, PSYCHIC, DRAGON,\l"
	.string "are SPECIAL.\p"
	.string "GHOST-type moves are also\n"
	.string "used with SPECIAL ATTACK!\p"
	.string "Why do I always get that\n"
	.string "backwards!?\p"
	.string "It's so simple!$"
