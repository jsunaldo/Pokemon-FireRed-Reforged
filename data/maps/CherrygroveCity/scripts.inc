CherrygroveCity_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
CherrygroveCity_EventScript_Fisherman::
	lock
	faceplayer
	goto_if_set FLAG_JNPC_CHERRYGROVE_FISHERMAN, CherrygroveCity_EventScript_Fisherman_Done
	msgbox CherrygroveCity_Text_Fisherman_Intro, MSGBOX_DEFAULT
	checkitemspace ITEM_MYSTIC_WATER, 1
	goto_if_eq VAR_RESULT, FALSE, CherrygroveCity_EventScript_Fisherman_NoRoom
	giveitem ITEM_MYSTIC_WATER, 1
	setflag FLAG_JNPC_CHERRYGROVE_FISHERMAN
	release
	end

CherrygroveCity_EventScript_Fisherman_NoRoom:
	msgbox CherrygroveCity_Text_Fisherman_NoRoomText, MSGBOX_DEFAULT
	release
	end

CherrygroveCity_EventScript_Fisherman_Done:
	msgbox CherrygroveCity_Text_Fisherman_After, MSGBOX_DEFAULT
	release
	end

CherrygroveCity_Text_Fisherman_Intro:
	.string "A POKéMON I caught had an\n"
	.string "item.\p"
	.string "I think it's MYSTIC WATER.\p"
	.string "I don't need it, so you take it.$"

CherrygroveCity_Text_Fisherman_NoRoomText:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you've made\n"
	.string "room and I'll give it to you.$"

CherrygroveCity_Text_Fisherman_After:
	.string "Back to fishing for me, then.$"

CherrygroveCity_EventScript_Boy::
	msgbox CherrygroveCity_Text_Boy, MSGBOX_NPC
	end

CherrygroveCity_Text_Boy:
	.string "I battled the trainers on the\n"
	.string "road.\p"
	.string "My POKéMON lost. They're a\n"
	.string "mess! I must take them to a\l"
	.string "POKéMON CENTER.$"

CherrygroveCity_EventScript_Lass::
	msgbox CherrygroveCity_Text_Lass, MSGBOX_NPC
	end

CherrygroveCity_Text_Lass:
	.string "When you're with POKéMON,\n"
	.string "going anywhere is fun.$"
@ ---- v3-npc END ----

CherryGroveCity_EventScript_Sign::
	lock
	msgbox CherrygroveCity_Text_CitySign, MSGBOX_SIGN
	closemessage
	release
	end	

CherrygroveCity_Text_CitySign:
	.string "CHERRYGROVE CITY\p"
	.string "The City of Cute, Fragrant\n"
	.string "Flowers$"

CherrygroveCity_EventScript_GuideGentSign::
	msgbox CherrygroveCity_Text_GuideGentSign, MSGBOX_SIGN
	end

CherrygroveCity_Text_GuideGentSign:
	.string "GUIDE GENT'S HOUSE$"
