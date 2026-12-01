SootopolisCity_MapScripts::
	.byte 0

SootopolisCity_EventScript_CaveOfOriginExpert::
	msgbox SootopolisCity_Text_CaveOfOriginExpert, MSGBOX_NPC
	end

SootopolisCity_EventScript_Kiri::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_SOOTOPOLISCITY_KIRI, SootopolisCity_EventScript_Kiri_Done
	msgbox SootopolisCity_Text_KiriIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_FIGY_BERRY, 1
	goto_if_eq VAR_RESULT, FALSE, SootopolisCity_EventScript_Kiri_NoRoom
	giveitem ITEM_FIGY_BERRY, 1
	setflag FLAG_HNPC_SOOTOPOLISCITY_KIRI
	release
	end

SootopolisCity_EventScript_Kiri_Done::
	msgbox SootopolisCity_Text_KiriDone, MSGBOX_DEFAULT
	release
	end

SootopolisCity_EventScript_Kiri_NoRoom::
	msgbox SootopolisCity_Text_KiriNoRoom, MSGBOX_DEFAULT
	release
	end

SootopolisCity_EventScript_NinjaBoy::
	msgbox SootopolisCity_Text_NinjaBoy, MSGBOX_NPC
	end

SootopolisCity_EventScript_Boy1::
	msgbox SootopolisCity_Text_Boy1, MSGBOX_NPC
	end

SootopolisCity_EventScript_Woman1::
	msgbox SootopolisCity_Text_Woman1, MSGBOX_NPC
	end

SootopolisCity_EventScript_SignStub0::
	msgbox SootopolisCity_Text_SignStub0, MSGBOX_SIGN
	end

SootopolisCity_EventScript_CitySign::
	msgbox SootopolisCity_Text_CitySign, MSGBOX_SIGN
	end

SootopolisCity_Text_CitySign:
	.string "SOOTOPOLIS CITY\p"
	.string "“The mystical city where history\n"
	.string "slumbers.”$"

SootopolisCity_Text_CaveOfOriginExpert:
	.string "This is the CAVE OF ORIGIN...\p"
	.string "With the passing of the crisis,\n"
	.string "the cave, too, shall sleep...$"

SootopolisCity_Text_KiriIntro:
	.string "My name's KIRI. I love BERRIES!\n"
	.string "Here, have a FIGY BERRY.$"

SootopolisCity_Text_KiriDone:
	.string "I hope you enjoy that BERRY.$"

SootopolisCity_Text_KiriNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"

SootopolisCity_Text_NinjaBoy:
	.string "I... I've never been out of this\n"
	.string "city.\p"
	.string "I wonder what the world is like on\n"
	.string "the other side of this round sky?$"

SootopolisCity_Text_Boy1:
	.string "Swimming in the sea. Climbing up and\n"
	.string "down stairs all the time...\p"
	.string "If you live in this town, you end up\n"
	.string "getting physically fit.$"

SootopolisCity_Text_Woman1:
	.string "A circle of a night sky framed by\n"
	.string "the crater of a volcano...\p"
	.string "And in that ring, stars flicker and\n"
	.string "blink as if they were alive...\l"
	.string "It's my favorite scenery.$"

SootopolisCity_Text_SignStub0:
	.string "SOOTOPOLIS CITY POKéMON GYM\n"
	.string "LEADER: WALLACE\p"
	.string "“Artist, and lover of WATER.”$"
