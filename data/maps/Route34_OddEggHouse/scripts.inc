Route34_OddEggHouse_MapScripts::
	.byte 0

@ One-time gift: Crystal's ODD EGG. ScriptGiveOddEgg picks one of PICHU / CLEFFA / IGGLYBUFF / SMOOCHUM / MAGBY / ELEKID / TYROGUE
@ (about 1 in 7 is shiny). Needs a free party slot; the flag is only set once the egg is in the party.
Route34_OddEggHouse_EventScript_Man::
	lock
	faceplayer
	goto_if_set FLAG_JOHTO_GOT_ODD_EGG, Route34_OddEggHouse_EventScript_Done
	msgbox Route34_OddEggHouse_Text_Intro, MSGBOX_DEFAULT
	getpartysize
	goto_if_eq VAR_RESULT, PARTY_SIZE, Route34_OddEggHouse_EventScript_Full
	specialvar VAR_RESULT, ScriptGiveOddEgg
	setflag FLAG_JOHTO_GOT_ODD_EGG
	textcolor NPC_TEXT_COLOR_NEUTRAL
	playfanfare MUS_LEVEL_UP
	message Route34_OddEggHouse_Text_Received
	waitmessage
	waitfanfare
	waitbuttonpress
	call EventScript_RestorePrevTextColor
	msgbox Route34_OddEggHouse_Text_Gave, MSGBOX_DEFAULT
	release
	end

Route34_OddEggHouse_EventScript_Full::
	msgbox Route34_OddEggHouse_Text_Full, MSGBOX_DEFAULT
	release
	end

Route34_OddEggHouse_EventScript_Done::
	msgbox Route34_OddEggHouse_Text_Done, MSGBOX_DEFAULT
	release
	end

Route34_OddEggHouse_Text_Intro:
	.string "I found this EGG and have no idea\n"
	.string "what's inside.\p"
	.string "And a Champion like you is just\n"
	.string "who I'd hand it to.$"

Route34_OddEggHouse_Text_Received:
	.string "{PLAYER} received the ODD EGG!$"

Route34_OddEggHouse_Text_Gave:
	.string "Keep it with you and keep\n"
	.string "walking. It'll hatch in time.$"

Route34_OddEggHouse_Text_Full:
	.string "Your party is full.\p"
	.string "Make room and come back, and\n"
	.string "the EGG is yours.$"

Route34_OddEggHouse_Text_Done:
	.string "Is the EGG doing all right?\p"
	.string "It was a lot happier once it\n"
	.string "was with you.$"
