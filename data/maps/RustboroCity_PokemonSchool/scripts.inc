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
	msgbox RustboroCity_PokemonSchool_Text_Lass, MSGBOX_NPC
	end

RustboroCity_PokemonSchool_EventScript_SchoolKidM::
	msgbox RustboroCity_PokemonSchool_Text_PokemonHealItselfWithBerry, MSGBOX_NPC
	end

RustboroCity_PokemonSchool_EventScript_Teacher::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_RUSTBOROCITY_POKEMONSCHOOL_TEACHER, RustboroCity_PokemonSchool_EventScript_Teacher_Done
	msgbox RustboroCity_PokemonSchool_Text_TeacherIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_QUICK_CLAW, 1
	goto_if_eq VAR_RESULT, FALSE, RustboroCity_PokemonSchool_EventScript_Teacher_NoRoom
	giveitem ITEM_QUICK_CLAW, 1
	setflag FLAG_HNPC_RUSTBOROCITY_POKEMONSCHOOL_TEACHER
	release
	end

RustboroCity_PokemonSchool_EventScript_Teacher_Done::
	msgbox RustboroCity_PokemonSchool_Text_TeacherDone, MSGBOX_DEFAULT
	release
	end

RustboroCity_PokemonSchool_EventScript_Teacher_NoRoom::
	msgbox RustboroCity_PokemonSchool_Text_TeacherNoRoom, MSGBOX_DEFAULT
	release
	end

RustboroCity_PokemonSchool_EventScript_SignStub0::
	msgbox RustboroCity_PokemonSchool_Text_SignStub0, MSGBOX_SIGN
	end

RustboroCity_PokemonSchool_EventScript_SignStub1::
	msgbox RustboroCity_PokemonSchool_Text_SignStub1, MSGBOX_SIGN
	end

RustboroCity_PokemonSchool_EventScript_SignStub2::
	msgbox RustboroCity_PokemonSchool_Text_SignStub2, MSGBOX_SIGN
	end

RustboroCity_PokemonSchool_EventScript_SignStub3::
	msgbox RustboroCity_PokemonSchool_Text_SignStub3, MSGBOX_SIGN
	end

RustboroCity_PokemonSchool_EventScript_StudentNotebook::
	msgbox RustboroCity_PokemonSchool_Text_StudentsNotes, MSGBOX_SIGN
	end

RustboroCity_PokemonSchool_Text_TradingRightNow:
	.string "Wild SPOINK make me too dizzy to\n"
	.string "go to ROUTE 116, so I'm trading\l"
	.string "POKéMON with my friend right now.$"

RustboroCity_PokemonSchool_Text_AlwaysWantedSeedot:
	.string "I always wanted SEEDOT, but I\n"
	.string "can't go to ROUTE 103 alone.\l"
	.string "I'm finally getting one!$"

RustboroCity_PokemonSchool_Text_PokemontCantUseManMadeItems:
	.string "I hear some trainers used to trade\n"
	.string "POKéMON to evolve them, but\l"
	.string "nowadays using an item or leveling\l"
	.string "them up is all they need.$"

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

RustboroCity_PokemonSchool_Text_Lass:
	.string "Abilities are so cool!\p"
	.string "POKéMON with PICKUP can find all\n"
	.string "sorts of rare items, even a RARE\l"
	.string "CANDY.\p"
	.string "MAGMA ARMOR is so hot, it evaporates\n"
	.string "WATER attacks and reduces their\l"
	.string "damage.\p"
	.string "STENCH smells so bad that the\n"
	.string "opponent might miss you, while\l"
	.string "ILLUMINATE makes it easier to see\l"
	.string "and ignore accuracy loss!$"

RustboroCity_PokemonSchool_Text_TeacherIntro:
	.string "Class is in session. Pay attention!\n"
	.string "Take this QUICK CLAW as a keepsake.$"

RustboroCity_PokemonSchool_Text_TeacherDone:
	.string "Students who don't study get a\n"
	.string "little\l"
	.string "taste of my QUICK CLAW.$"

RustboroCity_PokemonSchool_Text_TeacherNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"

RustboroCity_PokemonSchool_Text_SignStub0:
	.string "POISON\p"
	.string "A poisoned POKéMON loses HP as it\n"
	.string "walks and in battle.\p"
	.string "An ANTIDOTE cures it.$"

RustboroCity_PokemonSchool_Text_SignStub1:
	.string "PARALYSIS\p"
	.string "A paralyzed POKéMON may be unable\n"
	.string "to move, and its SPEED drops.\p"
	.string "A PARALYZ HEAL cures it.$"

RustboroCity_PokemonSchool_Text_SignStub2:
	.string "SLEEP\p"
	.string "A sleeping POKéMON can't act until\n"
	.string "it\l"
	.string "wakes up.\p"
	.string "An AWAKENING wakes it at once.$"

RustboroCity_PokemonSchool_Text_SignStub3:
	.string "BURN AND FREEZE\p"
	.string "A burned POKéMON loses HP and its\n"
	.string "attack weakens.\p"
	.string "A frozen one can't move until it\n"
	.string "thaws.$"
