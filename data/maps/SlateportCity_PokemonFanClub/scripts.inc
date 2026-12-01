SlateportCity_PokemonFanClub_MapScripts::
	.byte 0

SlateportCity_PokemonFanClub_EventScript_Man::
	msgbox SlateportCity_PokemonFanClub_Text_PokemonDontLikeFainting, MSGBOX_NPC
	end

SlateportCity_PokemonFanClub_EventScript_Twin::
	msgbox SlateportCity_PokemonFanClub_Text_MonEnjoyedProtein, MSGBOX_NPC
	end

SlateportCity_PokemonFanClub_EventScript_NpcStub2::
	msgbox SlateportCity_PokemonFanClub_Text_NpcStub2, MSGBOX_NPC
	end

SlateportCity_PokemonFanClub_EventScript_SootheBellWoman::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_SLATEPORTCITY_POKEMONFANCLUB_SOOTHEBELLWOMAN, SlateportCity_PokemonFanClub_EventScript_SootheBellWoman_Done
	msgbox SlateportCity_PokemonFanClub_Text_SootheBellWomanIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_SOOTHE_BELL, 1
	goto_if_eq VAR_RESULT, FALSE, SlateportCity_PokemonFanClub_EventScript_SootheBellWoman_NoRoom
	giveitem ITEM_SOOTHE_BELL, 1
	setflag FLAG_HNPC_SLATEPORTCITY_POKEMONFANCLUB_SOOTHEBELLWOMAN
	release
	end

SlateportCity_PokemonFanClub_EventScript_SootheBellWoman_Done::
	msgbox SlateportCity_PokemonFanClub_Text_SootheBellWomanDone, MSGBOX_DEFAULT
	release
	end

SlateportCity_PokemonFanClub_EventScript_SootheBellWoman_NoRoom::
	msgbox SlateportCity_PokemonFanClub_Text_SootheBellWomanNoRoom, MSGBOX_DEFAULT
	release
	end

SlateportCity_PokemonFanClub_EventScript_Chairman::
	msgbox SlateportCity_PokemonFanClub_Text_Chairman, MSGBOX_NPC
	end

SlateportCity_PokemonFanClub_EventScript_NpcStub8::
	msgbox SlateportCity_PokemonFanClub_Text_NpcStub8, MSGBOX_NPC
	end

SlateportCity_PokemonFanClub_Text_PokemonDontLikeFainting:
	.string "If you keep letting a POKéMON faint\n"
	.string "in battle, it'll come to resent it.\p"
	.string "Soon, it will become less trusting\n"
	.string "of the TRAINER.\p"
	.string "In other words, it certainly won't\n"
	.string "like you very much.$"

SlateportCity_PokemonFanClub_Text_MonEnjoyedProtein:
	.string "Do POKéMON enjoy having items used\n"
	.string "on them?\p"
	.string "Mine acted really happy when I gave\n"
	.string "it some PROTEIN.$"

SlateportCity_PokemonFanClub_Text_NpcStub2:
	.string "I used to interview people for TV.\p"
	.string "Now I just enjoy a good chat about\n"
	.string "POKéMON.$"

SlateportCity_PokemonFanClub_Text_SootheBellWomanIntro:
	.string "Your POKéMON really adores you.\n"
	.string "A gift from the FAN CLUB!$"

SlateportCity_PokemonFanClub_Text_SootheBellWomanDone:
	.string "Treat your POKéMON with love and\n"
	.string "care, and they'll love you back.$"

SlateportCity_PokemonFanClub_Text_SootheBellWomanNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"

SlateportCity_PokemonFanClub_Text_Chairman:
	.string "I'm the CHAIRMAN of this FAN CLUB.\p"
	.string "With CONTESTS on hiatus, we just\n"
	.string "swap POKéMON stories.$"

SlateportCity_PokemonFanClub_Text_NpcStub8:
	.string "I once taught a very showy move.\p"
	.string "Strutting is good for the spirit!$"
