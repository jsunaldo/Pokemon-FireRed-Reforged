SlateportCity_NameRatersHouse_MapScripts::
	.byte 0

SlateportCity_NameRatersHouse_EventScript_NameRater::
	lock
	faceplayer
	msgbox SlateportCity_NameRatersHouse_Text_NameRaterIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, SlateportCity_NameRatersHouse_EventScript_NameRater_Choose
	goto SlateportCity_NameRatersHouse_EventScript_NameRater_No
	end

SlateportCity_NameRatersHouse_EventScript_NameRater_No::
	msgbox SlateportCity_NameRatersHouse_Text_NameRaterBye
	release
	end

SlateportCity_NameRatersHouse_EventScript_NameRater_Choose::
	msgbox SlateportCity_NameRatersHouse_Text_NameRaterWhich
	special ChoosePartyMon
	waitstate
	goto_if_ge VAR_0x8004, PARTY_SIZE, SlateportCity_NameRatersHouse_EventScript_NameRater_No
	specialvar VAR_RESULT, GetPartyMonSpecies
	goto_if_eq VAR_RESULT, SPECIES_EGG, SlateportCity_NameRatersHouse_EventScript_NameRater_Egg
	special BufferMonNickname
	special IsMonOTIDNotPlayers
	goto_if_eq VAR_RESULT, TRUE, SlateportCity_NameRatersHouse_EventScript_NameRater_Perfect
	specialvar VAR_RESULT, IsMonOTNameNotPlayers
	special BufferMonNickname
	goto_if_eq VAR_RESULT, TRUE, SlateportCity_NameRatersHouse_EventScript_NameRater_Perfect
	msgbox SlateportCity_NameRatersHouse_Text_NameRaterBetter, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, SlateportCity_NameRatersHouse_EventScript_NameRater_No
	msgbox SlateportCity_NameRatersHouse_Text_NameRaterNewName
	call EventScript_ChangePokemonNickname
	specialvar VAR_RESULT, NameRaterWasNicknameChanged
	special BufferMonNickname
	goto_if_eq VAR_RESULT, TRUE, SlateportCity_NameRatersHouse_EventScript_NameRater_Changed
	msgbox SlateportCity_NameRatersHouse_Text_NameRaterSame
	release
	end

SlateportCity_NameRatersHouse_EventScript_NameRater_Changed::
	msgbox SlateportCity_NameRatersHouse_Text_NameRaterChanged
	release
	end

SlateportCity_NameRatersHouse_EventScript_NameRater_Egg::
	msgbox SlateportCity_NameRatersHouse_Text_NameRaterEgg
	release
	end

SlateportCity_NameRatersHouse_EventScript_NameRater_Perfect::
	msgbox SlateportCity_NameRatersHouse_Text_NameRaterPerfect
	release
	end

SlateportCity_NameRatersHouse_Text_NameRaterIntro:
	.string "Hi, hi! I'm the NAME RATER!\p"
	.string "A good nickname is a sign of love.\p"
	.string "Want me to rate a POKéMON's\n"
	.string "nickname?$"

SlateportCity_NameRatersHouse_Text_NameRaterBye:
	.string "Oh, I see.\p"
	.string "Come back if you change your mind.$"

SlateportCity_NameRatersHouse_Text_NameRaterWhich:
	.string "Which POKéMON's nickname should I\n"
	.string "rate?$"

SlateportCity_NameRatersHouse_Text_NameRaterBetter:
	.string "Hmm. That's an honest name.\p"
	.string "Shall I help you pick a nicer one?$"

SlateportCity_NameRatersHouse_Text_NameRaterNewName:
	.string "A new name, then!\p"
	.string "What shall it be?$"

SlateportCity_NameRatersHouse_Text_NameRaterSame:
	.string "The nickname is the same as before.\p"
	.string "It's a fine name, really.$"

SlateportCity_NameRatersHouse_Text_NameRaterChanged:
	.string "There! A brand new name.\p"
	.string "That's a better name than before!$"

SlateportCity_NameRatersHouse_Text_NameRaterEgg:
	.string "An EGG? It has no name yet.\p"
	.string "Come back after it hatches.$"

SlateportCity_NameRatersHouse_Text_NameRaterPerfect:
	.string "That's a truly impeccable name!\p"
	.string "Keep cherishing it.$"
