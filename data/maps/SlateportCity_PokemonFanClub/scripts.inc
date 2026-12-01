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
	lock
	faceplayer
	goto_if_set FLAG_HNPC_SLATEPORTCITY_POKEMONFANCLUB_NPCSTUB8, SlateportCity_PokemonFanClub_EventScript_NpcStub8_Taught
	msgbox SlateportCity_PokemonFanClub_Text_NpcStub8Intro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, SlateportCity_PokemonFanClub_EventScript_NpcStub8_Declined
	call EventScript_CanOnlyBeLearnedOnce
	goto_if_eq VAR_RESULT, NO, SlateportCity_PokemonFanClub_EventScript_NpcStub8_Declined
	msgbox SlateportCity_PokemonFanClub_Text_NpcStub8Which
	setvar VAR_0x8005, MOVETUTOR_METRONOME
	call EventScript_ChooseMoveTutorMon
	goto_if_eq VAR_RESULT, FALSE, SlateportCity_PokemonFanClub_EventScript_NpcStub8_Declined
	setflag FLAG_HNPC_SLATEPORTCITY_POKEMONFANCLUB_NPCSTUB8
	goto SlateportCity_PokemonFanClub_EventScript_NpcStub8_Taught
	end

SlateportCity_PokemonFanClub_EventScript_NpcStub8_Declined::
	msgbox SlateportCity_PokemonFanClub_Text_NpcStub8Declined
	release
	end

SlateportCity_PokemonFanClub_EventScript_NpcStub8_Taught::
	msgbox SlateportCity_PokemonFanClub_Text_NpcStub8Taught
	release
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

SlateportCity_PokemonFanClub_Text_NpcStub8Intro:
	.string "I once taught a very showy move.\p"
	.string "I can teach one POKéMON METRONOME.\p"
	.string "It wags a finger and calls a random\n"
	.string "move.\p"
	.string "Care to try?$"

SlateportCity_PokemonFanClub_Text_NpcStub8Which:
	.string "Which POKéMON should learn it?$"

SlateportCity_PokemonFanClub_Text_NpcStub8Declined:
	.string "Suit yourself! The show can wait.$"

SlateportCity_PokemonFanClub_Text_NpcStub8Taught:
	.string "METRONOME is all about showmanship.\p"
	.string "You never know what move you'll get.\n"
	.string "That's the fun!$"
